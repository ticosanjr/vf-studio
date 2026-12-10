"""FastMCP server for selective Kdenlive captions."""

from __future__ import annotations

import argparse
import importlib.util
import inspect
import json
from collections.abc import Callable
from dataclasses import asdict
from functools import wraps
from pathlib import Path
from typing import Any, Literal

from fastmcp import FastMCP
from vf_core import __version__ as vf_core_version
from vf_core.ffmpeg import CoreMediaError, find_ffmpeg, find_ffprobe
from vf_core.melt import find_melt
from vf_core.nvenc import probe_nvenc

from . import __version__
from .pipeline import (
    generate_captions_project,
    render_captions_kdenlive,
)
from .presets import list_presets, preset_fonts_status

mcp = FastMCP("vf-captions", version=__version__)

_FIX_HINTS = {
    "missing_caption_input": (
        "Informe job_state_path (modo 2b) ou video_path (mp4 avulso)."
    ),
    "unknown_caption_preset": (
        "Use auto, yt_clean, yt_bold_karaoke, yt_minimal_box, "
        "short_opus_yellow, short_opus_green ou short_clean_white."
    ),
    "overlapping_caption_ranges": (
        "Envie ranges sem sobreposição, ordenados por start_sec."
    ),
    "empty_ass_events": (
        "Ajuste os ranges/preset: nenhuma palavra caiu nas faixas."
    ),
    "transcript_not_found": (
        "Rode cut_plan (2b) ou forneça edited_transcript.json/"
        "allow_fallback_asr=True."
    ),
    "asr_dependency_missing": (
        "Instale vf-captions[asr]/vf-core[asr] ou forneça o transcript."
    ),
    "invalid_transcript_schema": (
        "Regere o edited_transcript.json ou confira schema_version."
    ),
    "melt_not_found": (
        "Instale Kdenlive ou defina VF_MELT_PATH para render opt-in."
    ),
    "output_file_locked": (
        "Feche o arquivo no player/editor e tente novamente."
    ),
    "validation_error": "Revise os parâmetros da tool e os caminhos.",
    "media_error": "Confira FFmpeg/ffprobe, mídia e caminhos informados.",
}


def _error_code(exc: Exception) -> str:
    if isinstance(exc, CoreMediaError):
        if exc.code in {"melt_not_found", "output_file_locked"}:
            return exc.code
        return "media_error"
    if isinstance(exc, FileNotFoundError):
        if "transcript_not_found" in str(exc):
            return "transcript_not_found"
        return "media_error"
    if isinstance(exc, PermissionError):
        return "output_file_locked"
    message = str(exc)
    for code in (
        "missing_caption_input",
        "unknown_caption_preset",
        "overlapping_caption_ranges",
        "empty_ass_events",
        "transcript_not_found",
        "asr_dependency_missing",
        "invalid_transcript_schema",
        "melt_not_found",
        "output_file_locked",
        "validation_error",
        "media_error",
    ):
        if code in message:
            return code
    if isinstance(exc, (ValueError, TypeError)):
        return "validation_error"
    return "media_error"


def _tool_error(fn: Callable[..., Any], exc: Exception) -> dict[str, Any]:
    code = _error_code(exc)
    return {
        "ok": False,
        "error_code": code,
        "message": f"{type(exc).__name__}: {exc}",
        "fix_hint": _FIX_HINTS.get(code, _FIX_HINTS["media_error"]),
    }


def tool_guard(fn: Callable[..., Any]) -> Callable[..., Any]:
    signature = inspect.signature(fn)

    @wraps(fn)
    def guarded(*args: Any, **kwargs: Any) -> dict[str, Any]:
        try:
            return fn(*args, **kwargs)
        except Exception as exc:
            return _tool_error(fn, exc)

    guarded.__signature__ = signature  # type: ignore[attr-defined]
    return guarded


def _health_payload() -> dict[str, Any]:
    ffmpeg: str | None = None
    ffprobe: str | None = None
    nvenc_payload: dict[str, object] | None = None
    try:
        ffmpeg = find_ffmpeg()
    except CoreMediaError:
        pass
    try:
        ffprobe = find_ffprobe()
    except CoreMediaError:
        pass
    try:
        nvenc_payload = asdict(probe_nvenc())
    except CoreMediaError:
        pass
    melt = find_melt()
    return {
        "ok": bool(ffmpeg and ffprobe),
        "version": __version__,
        "vf_core_version": vf_core_version,
        "ffmpeg": ffmpeg,
        "ffprobe": ffprobe,
        "melt_path": str(melt) if melt is not None else None,
        "melt_ok": melt is not None,
        "nvenc": nvenc_payload,
        "preset_fonts_status": preset_fonts_status(),
        "asr_available": (
            importlib.util.find_spec("faster_whisper") is not None
        ),
    }


def run_self_check() -> dict[str, Any]:
    """Return the health payload used by installers and setup_local."""
    return _health_payload()


@tool_guard
def captions_health_impl(work_dir: str = "") -> dict[str, Any]:
    """Report FFmpeg, melt, NVENC, fonts, ASR and package versions."""
    return _health_payload()


@mcp.tool
def captions_health(work_dir: str = "") -> dict[str, Any]:
    """Report FFmpeg, melt, NVENC, fonts, ASR and package versions."""
    return captions_health_impl(work_dir)


@tool_guard
def captions_presets_impl(
    orientation: Literal["all", "16:9", "9:16"] = "all",
) -> dict[str, Any]:
    """List the six caption presets, optionally filtered by orientation."""
    presets = list_presets(orientation)
    return {
        "ok": True,
        "orientation": orientation,
        "presets": [
            preset.model_dump(mode="json") for preset in presets
        ],
    }


@mcp.tool
def captions_presets(
    orientation: Literal["all", "16:9", "9:16"] = "all",
) -> dict[str, Any]:
    """List the six caption presets, optionally filtered by orientation."""
    return captions_presets_impl(orientation)


@tool_guard
def captions_generate_impl(
    output_dir: str,
    job_state_path: str = "",
    video_path: str = "",
    transcript_path: str = "",
    preset: str = "auto",
    ranges: list[dict[str, Any]] | None = None,
    highlight_mode: Literal["active_word", "karaoke_fill"] = "active_word",
    max_words_per_line: int = 0,
    max_lines: int = 0,
    uppercase: bool | None = None,
    language: str = "pt",
    glossary: list[str] | None = None,
    allow_fallback_asr: bool = True,
    project_name: str = "",
) -> dict[str, Any]:
    """Generate a Kdenlive-first caption project without intermediate MP4."""
    result = generate_captions_project(
        output_dir=Path(output_dir),
        job_state_path=(
            Path(job_state_path) if job_state_path else None
        ),
        video_path=Path(video_path) if video_path else None,
        transcript_path=(
            Path(transcript_path) if transcript_path else None
        ),
        preset=preset,
        ranges=ranges or (),
        highlight_mode=highlight_mode,
        max_words_per_line=max_words_per_line,
        max_lines=max_lines,
        uppercase=uppercase,
        language=language,
        glossary=glossary or (),
        allow_fallback_asr=allow_fallback_asr,
        project_name=project_name,
    )
    return {"ok": True, **result.model_dump()}


@mcp.tool
def captions_generate(
    output_dir: str,
    job_state_path: str = "",
    video_path: str = "",
    transcript_path: str = "",
    preset: str = "auto",
    ranges: list[dict[str, Any]] | None = None,
    highlight_mode: Literal["active_word", "karaoke_fill"] = "active_word",
    max_words_per_line: int = 0,
    max_lines: int = 0,
    uppercase: bool | None = None,
    language: str = "pt",
    glossary: list[str] | None = None,
    allow_fallback_asr: bool = True,
    project_name: str = "",
) -> dict[str, Any]:
    """Generate a Kdenlive-first caption project without intermediate MP4."""
    return captions_generate_impl(
        output_dir,
        job_state_path,
        video_path,
        transcript_path,
        preset,
        ranges,
        highlight_mode,
        max_words_per_line,
        max_lines,
        uppercase,
        language,
        glossary,
        allow_fallback_asr,
        project_name,
    )


@tool_guard
def captions_render_impl(
    kdenlive_path: str,
    output_mp4_path: str = "",
    mode: Literal["preview", "final"] = "final",
    use_nvenc: bool = True,
    auto_suffix_if_locked: bool = True,
) -> dict[str, Any]:
    """Render a caption .kdenlive to MP4 explicitly via melt."""
    result = render_captions_kdenlive(
        Path(kdenlive_path),
        Path(output_mp4_path) if output_mp4_path else None,
        mode=mode,
        use_nvenc=use_nvenc,
        auto_suffix_if_locked=auto_suffix_if_locked,
    )
    return {"ok": True, **result.model_dump()}


@mcp.tool
def captions_render(
    kdenlive_path: str,
    output_mp4_path: str = "",
    mode: Literal["preview", "final"] = "final",
    use_nvenc: bool = True,
    auto_suffix_if_locked: bool = True,
) -> dict[str, Any]:
    """Render a caption .kdenlive to MP4 explicitly via melt."""
    return captions_render_impl(
        kdenlive_path,
        output_mp4_path,
        mode,
        use_nvenc,
        auto_suffix_if_locked,
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="vf-captions-mcp")
    parser.add_argument(
        "--check",
        action="store_true",
        help="print the health JSON and exit",
    )
    args = parser.parse_args(argv)
    if args.check:
        payload = run_self_check()
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0 if payload["ok"] else 1
    mcp.run()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
