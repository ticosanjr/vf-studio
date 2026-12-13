"""Shared per-video cache (``_vf_cache/``) reused across projects.

One Whisper/decupagem/scene-map/dialogue analysis per source
video, keyed by a deterministic fingerprint of the file bytes, so
every format/project derived from the same video reuses the same
verified base instead of re-running the expensive stages.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
from pathlib import Path
from typing import Any

from .contracts import JobState, write_json_atomic

_FINGERPRINT_CHUNK = 65536


def compute_video_fingerprint(video_path: Path) -> str:
    """SHA-256 of size + mtime_ns + first/last 64 KiB of ``video_path``."""
    path = Path(video_path).expanduser()
    if not path.is_file():
        raise FileNotFoundError(f"video_not_found: {path}")
    stat = path.stat()
    digest = hashlib.sha256()
    digest.update(str(stat.st_size).encode("utf-8"))
    digest.update(b"|")
    digest.update(str(stat.st_mtime_ns).encode("utf-8"))
    digest.update(b"|")
    if stat.st_size <= 2 * _FINGERPRINT_CHUNK:
        digest.update(path.read_bytes())
    else:
        with path.open("rb") as handle:
            digest.update(handle.read(_FINGERPRINT_CHUNK))
            handle.seek(stat.st_size - _FINGERPRINT_CHUNK)
            digest.update(handle.read(_FINGERPRINT_CHUNK))
    return digest.hexdigest()


def video_cache_dir_name(video_path: Path, fingerprint: str) -> str:
    stem = Path(video_path).stem or "video"
    return f"{stem}_{fingerprint[:12]}"


def resolve_video_cache_dir(video_path: Path) -> Path:
    """``$VF_STUDIO_VIDEO_CACHE_DIR/<stem>_<fp12>`` or beside the video."""
    video = Path(video_path).expanduser()
    fingerprint = compute_video_fingerprint(video)
    name = video_cache_dir_name(video, fingerprint)
    env_value = os.environ.get("VF_STUDIO_VIDEO_CACHE_DIR", "").strip()
    if env_value:
        return Path(env_value).expanduser() / name
    return video.resolve().parent / "_vf_cache" / name


def video_cache_index_path(cache_dir: Path) -> Path:
    return Path(cache_dir) / "cache_index.json"


def read_video_cache_index(cache_dir: Path) -> dict[str, Any]:
    path = video_cache_index_path(Path(cache_dir))
    if not path.is_file():
        return {}
    try:
        payload = json.loads(path.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError, json.JSONDecodeError):
        return {}
    return payload if isinstance(payload, dict) else {}


def update_video_cache_index(
    cache_dir: Path, updates: dict[str, Any]
) -> dict[str, Any]:
    """Merge ``updates`` into ``cache_index.json`` atomically."""
    cache = Path(cache_dir)
    cache.mkdir(parents=True, exist_ok=True)
    index = read_video_cache_index(cache)
    index.update(updates)
    write_json_atomic(video_cache_index_path(cache), index)
    return index


def record_base_export(
    cache_dir: Path,
    *,
    video_fingerprint: str,
    aggressiveness: str,
    cut_mode: str,
    verify_passed: bool,
    base_export_dir: Path,
) -> dict[str, Any]:
    """Append/replace the verified base entry for a decupagem key."""
    cache = Path(cache_dir)
    index = read_video_cache_index(cache)
    bases = [
        item
        for item in index.get("bases", [])
        if isinstance(item, dict)
        and not (
            item.get("video_fingerprint") == video_fingerprint
            and item.get("aggressiveness") == aggressiveness
            and item.get("cut_mode") == cut_mode
        )
    ]
    bases.append(
        {
            "video_fingerprint": video_fingerprint,
            "aggressiveness": aggressiveness,
            "cut_mode": cut_mode,
            "verify_passed": bool(verify_passed),
            "base_export": str(Path(base_export_dir).resolve()),
        }
    )
    return update_video_cache_index(cache, {"bases": bases})


def audio_cache_path(video_path: Path, cache_key: str) -> Path:
    """Deterministic WAV cache slot for a dialogue fingerprint key."""
    safe_key = re.sub(r"[^A-Za-z0-9_-]", "-", str(cache_key)).strip("-_")
    if not safe_key:
        safe_key = hashlib.sha256(
            str(cache_key).encode("utf-8")
        ).hexdigest()[:16]
    return (
        resolve_video_cache_dir(video_path)
        / "audio_cache"
        / f"{safe_key}.wav"
    )


def _find_verified_base(
    cache_dir: Path,
    fingerprint: str,
    aggressiveness: str,
    cut_mode: str,
) -> Path | None:
    index = read_video_cache_index(cache_dir)
    for entry in index.get("bases", []):
        if not isinstance(entry, dict):
            continue
        if entry.get("video_fingerprint") != fingerprint:
            continue
        if entry.get("aggressiveness") != aggressiveness:
            continue
        if entry.get("cut_mode") != cut_mode:
            continue
        if entry.get("verify_passed") is not True:
            continue
        base_export = Path(str(entry.get("base_export") or ""))
        if not base_export.is_absolute():
            base_export = cache_dir / base_export
        if (
            (base_export / "base_timeline.json").is_file()
            and (base_export / "edited_transcript.json").is_file()
        ):
            return base_export
    return None


def clone_cached_base_job(
    video_path: Path,
    output_dir: Path,
    *,
    channel_profile: str = "default",
    hide_v1: bool | None = None,
    aggressiveness: str = "tight",
    cut_mode: str = "hard",
) -> dict[str, Any]:
    """Clone a verified cached decupagem into ``output_dir/_dados/``.

    Returns a cache-miss payload (never raises for a miss) when no
    verified base exists for the current video fingerprint; an
    edited source file changes the fingerprint and therefore
    misses instead of reusing a stale transcript.
    """
    from .profiles import load_channel_profile
    from .workspace import ensure_project_layout

    video = Path(video_path).expanduser().resolve()
    fingerprint = compute_video_fingerprint(video)
    cache_dir = resolve_video_cache_dir(video)
    base_export = _find_verified_base(
        cache_dir, fingerprint, aggressiveness, cut_mode
    )
    if base_export is None:
        return {
            "ok": False,
            "hit": False,
            "reason": "cache_miss",
            "cache_dir": str(cache_dir),
            "video_fingerprint": fingerprint,
        }
    output = Path(output_dir).expanduser().resolve()
    layout = ensure_project_layout(output)
    copied: dict[str, Path] = {}
    for name in (
        "base_timeline.json",
        "edited_transcript.json",
        "source_transcript.json",
        "edited_audio_envelope.json",
        "scene_map.json",
    ):
        source = base_export / name
        if source.is_file():
            target = layout.state_dir / name
            shutil.copyfile(source, target)
            copied[name] = target
    script_source = base_export / "edited_script.txt"
    if script_source.is_file():
        shutil.copyfile(
            script_source, layout.relatorios_dir / "edited_script.txt"
        )
    profile_name = channel_profile or "default"
    try:
        profile = load_channel_profile(profile_name)
        resolved_hide_v1 = (
            profile.hide_v1 if hide_v1 is None else bool(hide_v1)
        )
    except ValueError:
        profile_name = "default"
        resolved_hide_v1 = False if hide_v1 is None else bool(hide_v1)
    stem = video.stem or "video"
    job = JobState(
        job_id=f"{stem}_clone",
        project_dir=str(output),
        source_video=str(video),
        base_video=str(video),
        base_timeline_path="_dados/state/base_timeline.json",
        edited_transcript_path=(
            "_dados/state/edited_transcript.json"
        ),
        source_transcript_path=(
            "_dados/state/source_transcript.json"
            if "source_transcript.json" in copied
            else ""
        ),
        audio_envelope_path=(
            "_dados/state/edited_audio_envelope.json"
            if "edited_audio_envelope.json" in copied
            else ""
        ),
        scene_map_path=(
            "_dados/state/scene_map.json"
            if "scene_map.json" in copied
            else ""
        ),
        channel_profile=profile_name,
        hide_v1=resolved_hide_v1,
        layout_version=2,
        video_fingerprint=fingerprint,
        completed_stages=["cut"],
        manifests={},
    )
    job_path = layout.state_dir / f"{stem}_job_state.json"
    write_json_atomic(job_path, job)
    return {
        "ok": True,
        "hit": True,
        "job_state_path": str(job_path),
        "base_timeline_path": str(
            copied.get("base_timeline.json", layout.state_dir)
        ),
        "edited_transcript_path": str(
            copied.get("edited_transcript.json", layout.state_dir)
        ),
        "scene_map_path": str(copied.get("scene_map.json", "")),
        "video_fingerprint": fingerprint,
        "cache_dir": str(cache_dir),
    }
