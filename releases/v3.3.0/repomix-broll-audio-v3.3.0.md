This file is a merged representation of a subset of the codebase, containing specifically included files and files not matching ignore patterns, combined into a single document by Repomix.

# File Summary

## Purpose
This file contains a packed representation of a subset of the repository's contents that is considered the most important context.
It is designed to be easily consumable by AI systems for analysis, code review,
or other automated processes.

## File Format
The content is organized as follows:
1. This summary section
2. Repository information
3. Directory structure
4. Repository files (if enabled)
5. Multiple file entries, each consisting of:
  a. A header with the file path (## File: path/to/file)
  b. The full contents of the file in a code block

## Usage Guidelines
- This file should be treated as read-only. Any changes should be made to the
  original repository files, not this packed version.
- When processing this file, use the file path to distinguish
  between different files in the repository.
- Be aware that this file may contain sensitive information. Handle it with
  the same level of security as you would the original repository.
- Pay special attention to the Repository Description. These contain important context and guidelines specific to this project.

## Notes
- Some files may have been excluded based on .gitignore rules and Repomix's configuration
- Binary files are not included in this packed representation. Please refer to the Repository Structure section for a complete list of file paths, including binary files
- Only files matching these patterns are included: vf-broll/src/**/*.py, vf-audio/src/**/*.py
- Files matching these patterns are excluded: releases/**, .venv/**
- Files matching patterns in .gitignore are excluded
- Files matching default ignore patterns are excluded
- Files are sorted by Git change count (files with more changes are at the bottom)

# User Provided Header
# vf-studio — repomix b-roll + audio (src completo dos dois pacotes)

# Directory Structure
```
vf-audio/
  src/
    vf_audio/
      __init__.py
      cli.py
      cues.py
      dialogue.py
      ducking.py
      mcp_server.py
      models.py
      pipeline.py
      providers.py
      setup_local.py
vf-broll/
  src/
    vf_broll/
      __init__.py
      cli.py
      mcp_server.py
      models.py
      motion.py
      pipeline.py
      providers.py
      setup_local.py
      slot_selector.py
```

# Files

## File: vf-broll/src/vf_broll/motion.py
```python
"""Deterministic Ken Burns keyframes for the MLT qtblend filter."""

from __future__ import annotations

from typing import Any

from .models import KenBurnsMotion


def build_ken_burns_keyframes(
    motion: KenBurnsMotion,
    *,
    canvas_width: int,
    canvas_height: int,
    duration_frames: int,
    zoom_factor: float = 1.06,
    fps: int = 30,
) -> list[dict[str, Any]]:
    """Return qtblend ``rect`` keyframes covering the whole canvas."""
    if canvas_width <= 0 or canvas_height <= 0:
        raise ValueError("invalid_canvas")
    if duration_frames <= 0:
        raise ValueError("invalid_duration_frames")
    if zoom_factor < 1.0:
        raise ValueError("invalid_zoom_factor")

    scaled_width = int(round(canvas_width * zoom_factor))
    scaled_height = int(round(canvas_height * zoom_factor))
    dx = scaled_width - canvas_width
    dy = scaled_height - canvas_height
    end_offset = max(1, duration_frames - 1)
    center_x = -dx // 2
    center_y = -dy // 2

    def keyframe(
        frame_offset: int,
        x: int,
        y: int,
        width: int,
        height: int,
        opacity: float = 1.0,
    ) -> dict[str, Any]:
        return {
            "frame_offset": frame_offset,
            "x": int(x),
            "y": int(y),
            "width": int(width),
            "height": int(height),
            "opacity": float(opacity),
            "rotation": 0.0,
        }

    if motion == "static":
        return [
            keyframe(
                0,
                0,
                0,
                canvas_width,
                canvas_height,
            )
        ]
    if motion == "zoom_in":
        return [
            keyframe(
                0,
                0,
                0,
                canvas_width,
                canvas_height,
            ),
            keyframe(
                end_offset,
                center_x,
                center_y,
                scaled_width,
                scaled_height,
            ),
        ]
    if motion == "zoom_out":
        return [
            keyframe(
                0,
                center_x,
                center_y,
                scaled_width,
                scaled_height,
            ),
            keyframe(
                end_offset,
                0,
                0,
                canvas_width,
                canvas_height,
            ),
        ]
    if motion == "pan_left":
        return [
            keyframe(
                0,
                0,
                center_y,
                scaled_width,
                scaled_height,
            ),
            keyframe(
                end_offset,
                -dx,
                center_y,
                scaled_width,
                scaled_height,
            ),
        ]
    if motion == "pan_right":
        return [
            keyframe(
                0,
                -dx,
                center_y,
                scaled_width,
                scaled_height,
            ),
            keyframe(
                end_offset,
                0,
                center_y,
                scaled_width,
                scaled_height,
            ),
        ]
    if motion in {"tilt_up", "tilt_down"}:
        tilt_scale = max(float(zoom_factor), 1.12)
        tilt_w = int(round(canvas_width * tilt_scale))
        tilt_h = int(round(canvas_height * tilt_scale))
        tilt_dx = tilt_w - canvas_width
        tilt_dy = tilt_h - canvas_height
        tilt_x = -tilt_dx // 2
        if motion == "tilt_up":
            return [
                keyframe(0, tilt_x, 0, tilt_w, tilt_h),
                keyframe(end_offset, tilt_x, -tilt_dy, tilt_w, tilt_h),
            ]
        return [
            keyframe(0, tilt_x, -tilt_dy, tilt_w, tilt_h),
            keyframe(end_offset, tilt_x, 0, tilt_w, tilt_h),
        ]
    if motion == "diagonal_kb":
        start_scale = 1.04
        end_scale = min(float(zoom_factor) + 0.04, 1.18)
        start_w = int(round(canvas_width * start_scale))
        start_h = int(round(canvas_height * start_scale))
        end_w = int(round(canvas_width * end_scale))
        end_h = int(round(canvas_height * end_scale))
        return [
            keyframe(0, 0, 0, start_w, start_h),
            keyframe(
                end_offset,
                -(end_w - canvas_width),
                -(end_h - canvas_height),
                end_w,
                end_h,
            ),
        ]
    if motion in {"slide_in_right", "slide_in_bottom"}:
        safe_fps = max(1, int(fps))
        frame_enter = min(
            max(1, int(round(0.30 * safe_fps))), end_offset
        )
        if motion == "slide_in_right":
            start = keyframe(
                0,
                canvas_width,
                0,
                canvas_width,
                canvas_height,
                opacity=0.0,
            )
        else:
            start = keyframe(
                0,
                0,
                canvas_height,
                canvas_width,
                canvas_height,
                opacity=0.0,
            )
        entered = keyframe(
            frame_enter,
            0,
            0,
            canvas_width,
            canvas_height,
            opacity=1.0,
        )
        frames = [start, entered]
        if frame_enter < end_offset:
            frames.append(
                keyframe(
                    end_offset,
                    0,
                    0,
                    canvas_width,
                    canvas_height,
                    opacity=1.0,
                )
            )
        return frames
    raise ValueError("unknown_ken_burns_motion")
```

## File: vf-audio/src/vf_audio/setup_local.py
```python
"""Register vf-audio in a local OpenCode workspace, never globally."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from vf_core.setup_local import (
    SetupError,
    build_mcp_uv_command,
    default_global_config_dirs,
    find_package_guide,
    find_package_project_root,
    mcp_setup_cli,
    register_mcp_package,
)

from . import __version__
from .mcp_server import run_self_check

__all__ = [
    "SetupError",
    "main",
    "run",
    "run_self_check",
]

_SERVER_NAME = "vf-audio"
_GUIDE_FILENAME = "VF_AUDIO_GUIDE.md"


def _global_config_dirs() -> list[Path]:
    return default_global_config_dirs()


def _project_root() -> Path | None:
    return find_package_project_root(Path(__file__), "vf-audio")


def _mcp_command() -> list[str]:
    return build_mcp_uv_command(_project_root(), "vf-audio-mcp")


def _guide_source() -> Path:
    return find_package_guide(Path(__file__))


def run(
    target_dir: str | Path,
    *,
    create: bool = False,
    self_check: bool = True,
) -> dict[str, Any]:
    """Register the vf-audio MCP server in ``target_dir/opencode.json``."""
    return register_mcp_package(
        target_dir,
        create=create,
        self_check=self_check,
        server_name=_SERVER_NAME,
        version=__version__,
        global_config_dirs_fn=_global_config_dirs,
        mcp_command_fn=_mcp_command,
        guide_source_fn=_guide_source,
        run_self_check_fn=run_self_check,
        guide_filename=_GUIDE_FILENAME,
        preserve_bom=False,
    )


def main(argv: list[str] | None = None) -> int:
    return mcp_setup_cli(
        argv,
        prog=f"{_SERVER_NAME}-setup-local",
        register_fn=run,
    )


if __name__ == "__main__":
    raise SystemExit(main())
```

## File: vf-broll/src/vf_broll/setup_local.py
```python
"""Register vf-broll in a local OpenCode workspace, never globally."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from vf_core.setup_local import (
    SetupError,
    build_mcp_uv_command,
    default_global_config_dirs,
    find_package_guide,
    find_package_project_root,
    mcp_setup_cli,
    register_mcp_package,
)

from . import __version__
from .mcp_server import run_self_check

__all__ = [
    "SetupError",
    "main",
    "run",
    "run_self_check",
]

_SERVER_NAME = "vf-broll"
_GUIDE_FILENAME = "VF_BROLL_GUIDE.md"


def _global_config_dirs() -> list[Path]:
    return default_global_config_dirs()


def _project_root() -> Path | None:
    return find_package_project_root(Path(__file__), "vf-broll")


def _mcp_command() -> list[str]:
    return build_mcp_uv_command(_project_root(), "vf-broll-mcp")


def _guide_source() -> Path:
    return find_package_guide(Path(__file__))


def run(
    target_dir: str | Path,
    *,
    create: bool = False,
    self_check: bool = True,
) -> dict[str, Any]:
    """Register the vf-broll MCP server in ``target_dir/opencode.json``."""
    return register_mcp_package(
        target_dir,
        create=create,
        self_check=self_check,
        server_name=_SERVER_NAME,
        version=__version__,
        global_config_dirs_fn=_global_config_dirs,
        mcp_command_fn=_mcp_command,
        guide_source_fn=_guide_source,
        run_self_check_fn=run_self_check,
        guide_filename=_GUIDE_FILENAME,
        preserve_bom=False,
    )


def main(argv: list[str] | None = None) -> int:
    return mcp_setup_cli(
        argv,
        prog=f"{_SERVER_NAME}-setup-local",
        register_fn=run,
    )


if __name__ == "__main__":
    raise SystemExit(main())
```

## File: vf-audio/src/vf_audio/cues.py
```python
"""Deterministic music-bed and SFX cue suggestion from timeline signals."""

from __future__ import annotations

import json
import re
from collections.abc import Sequence
from pathlib import Path
from typing import Any

from vf_core.contracts import EditedSentence, EditedTranscript, StageManifest
from vf_core.envelope import BaseTimeline
from vf_core.timeline_occupancy import TimelineOccupancy, subtract_windows

from .models import AudioCueSuggestion, SfxCategory

_NUMBER_RE = re.compile(r"\d")
_EDITORIAL_TERMS = {
    "mas",
    "porem",
    "porém",
    "contudo",
    "entretanto",
    "however",
    "but",
    "atencao",
    "atenção",
    "importante",
    "segredo",
    "erro",
    "verdade",
    "cuidado",
    "incrivel",
    "incrível",
    "surpreendente",
}


BASIC_SFX_CATEGORIES: tuple[SfxCategory, ...] = (
    "whoosh",
    "click",
    "pop",
    "hit",
)

SFX_TAXONOMY: dict[SfxCategory, dict[str, Any]] = {
    "whoosh": {
        "gain_db": -18.0,
        "queries": ["whoosh", "swoosh", "swish"],
    },
    "riser": {
        "gain_db": -18.0,
        "queries": ["riser", "swell", "sweep"],
    },
    "hit": {
        "gain_db": -14.0,
        "queries": ["impact", "boom", "hit"],
    },
    "click": {
        "gain_db": -20.0,
        "queries": ["click", "mouse click", "button"],
    },
    "pop": {
        "gain_db": -18.0,
        "queries": ["pop", "bubble", "blip"],
    },
    "typewriter": {
        "gain_db": -20.0,
        "queries": ["keyboard", "typing", "typewriter"],
    },
    "shutter": {
        "gain_db": -18.0,
        "queries": ["shutter", "camera click"],
    },
    "sub_drop": {
        "gain_db": -16.0,
        "queries": ["bass drop", "sub drop", "boom"],
    },
    "ding": {
        "gain_db": -18.0,
        "queries": ["bell", "chime", "ding"],
    },
    "glitch": {
        "gain_db": -18.0,
        "queries": ["glitch", "static"],
    },
    "ambience": {
        "gain_db": -28.0,
        "queries": ["room tone", "ambience"],
    },
}

def _motion_visual_anchors(
    motion_manifest: StageManifest | None,
    *,
    basic_only: bool = True,
) -> list[tuple[float, float, SfxCategory, str, list[str]]]:
    """SFX anchors on real screen changes from the motion manifest."""
    if motion_manifest is None:
        return []
    anchors: list[tuple[float, float, SfxCategory, str, list[str]]] = []
    last_end: float | None = None
    for asset in motion_manifest.assets:
        if not asset.approved:
            continue
        meta = asset.meta or {}
        start = float(asset.start_sec)
        template = str(meta.get("template") or "")
        if "corners" in meta:
            category: SfxCategory = "whoosh" if basic_only else "shutter"
            reason = "motion_perspective"
        elif template == "kpi_counter":
            category = "hit"
            reason = "motion_kpi"
        elif meta.get("text_behind"):
            category = "pop"
            reason = "motion_graphic"
        else:
            category = "click"
            reason = "motion_graphic"
        anchors.append((start, 4.0, category, reason, ["motion"]))
        end_sec = float(asset.end_sec)
        last_end = end_sec if last_end is None else max(last_end, end_sec)
    fx_items = (motion_manifest.meta or {}).get("v1_camera_fx")
    if isinstance(fx_items, list):
        for item in fx_items:
            if not isinstance(item, dict):
                continue
            effect = str(item.get("effect") or "")
            if "punch" in effect or "snap" in effect:
                anchors.append(
                    (
                        float(item.get("start_sec") or 0.0),
                        4.0,
                        "whoosh",
                        "motion_camera_fx",
                        ["camera_fx"],
                    )
                )
    if last_end is not None:
        anchors.append(
            (
                last_end,
                3.0,
                "hit" if basic_only else "sub_drop",
                "motion_block_end",
                ["motion"],
            )
        )
    return anchors


def _sentence_text(sentence: EditedSentence) -> str:
    return sentence.text.strip() or " ".join(
        word.word for word in sentence.words
    )


def _captions_plan_anchors(
    captions_plan_path: Path | None,
) -> list[tuple[float, float, str, str, list[str]]]:
    if captions_plan_path is None:
        return []
    try:
        payload = json.loads(
            Path(captions_plan_path).read_text(encoding="utf-8-sig")
        )
    except (OSError, ValueError):
        return []
    if not isinstance(payload, dict):
        return []
    anchors: list[tuple[float, float, SfxCategory, str, list[str]]] = []
    moments = payload.get("selected_moments")
    if isinstance(moments, list):
        for moment in moments:
            if not isinstance(moment, dict) or not moment.get("is_hook"):
                continue
            try:
                start = float(moment.get("start_sec", -1.0))
            except (TypeError, ValueError):
                continue
            if start >= 0:
                anchors.append(
                    (
                        start,
                        5.0,
                        "whoosh",
                        "captions_hook",
                        ["hook", "captions"],
                    )
                )
    if not anchors:
        chunks = payload.get("chunks")
        if isinstance(chunks, list) and chunks:
            first = chunks[0]
            if isinstance(first, dict):
                try:
                    start = float(first.get("start_sec", -1.0))
                except (TypeError, ValueError):
                    start = -1.0
                if start >= 0:
                    anchors.append(
                        (
                            start,
                            3.0,
                            "whoosh",
                            "captions_start",
                            ["captions"],
                        )
                    )
    return anchors


def _v3_suppression_windows(
    motion_manifest: StageManifest | None,
) -> list[tuple[float, float]]:
    """Approved V3 (z 15..25) windows that suppress B-roll."""
    if motion_manifest is None:
        return []
    windows: list[tuple[float, float]] = []
    for asset in motion_manifest.assets:
        if not asset.approved:
            continue
        if not (15 <= int(asset.z_hint) <= 25):
            continue
        if (asset.meta or {}).get("allow_broll_overlap") is True:
            continue
        windows.append((float(asset.start_sec), float(asset.end_sec)))
    return sorted(windows)


def _free_segment_start(
    start: float,
    end: float,
    windows: Sequence[tuple[float, float]],
) -> float | None:
    """Start of the largest free segment >= 2.0 s, or None."""
    segments: list[tuple[float, float]] = [(start, end)]
    for win_start, win_end in windows:
        remaining: list[tuple[float, float]] = []
        for seg_start, seg_end in segments:
            if win_end <= seg_start or win_start >= seg_end:
                remaining.append((seg_start, seg_end))
                continue
            if win_start > seg_start:
                remaining.append((seg_start, min(win_start, seg_end)))
            if win_end < seg_end:
                remaining.append((max(win_end, seg_start), seg_end))
        segments = remaining
        if not segments:
            break
    kept = [seg for seg in segments if seg[1] - seg[0] >= 2.0]
    if not kept:
        return None
    return max(kept, key=lambda seg: seg[1] - seg[0])[0]


def suggest_audio_cues(
    transcript: EditedTranscript,
    *,
    base_timeline: BaseTimeline | None = None,
    broll_manifest: StageManifest | None = None,
    motion_manifest: StageManifest | None = None,
    captions_plan_path: Path | None = None,
    max_sfx: int = 10,
    min_sfx_gap_sec: float = 6.0,
    basic_only: bool = True,
    occupancy: TimelineOccupancy | None = None,
    hide_v1: bool = False,
) -> list[AudioCueSuggestion]:
    """Suggest one music bed plus spaced SFX cues from timeline signals.

    With ``basic_only=True`` (default) SFX use only whoosh/click/pop/
    hit. When B-roll/motion manifests contain approved events, cues
    land exclusively on real visual-change anchors (never invented
    midpoints) and events before 0.5 s are ignored unless a V2/V3
    overlay actually starts there.
    """
    if min_sfx_gap_sec < 0:
        raise ValueError("invalid_min_gap")
    duration = float(transcript.edited_duration_sec)
    if duration <= 0:
        return []
    music = AudioCueSuggestion(
        start_sec=0.0,
        end_sec=duration,
        kind="music",
        suggested_queries=[
            "ambient instrumental",
            "electronic instrumental",
            "piano instrumental",
        ],
        reason="background_bed",
        score=10.0,
        signals=["background_music"],
        category="ambience",
        gain_db=-18.0,
    )
    effective_max_sfx = max_sfx
    last_broll_end: float | None = None
    if hide_v1:
        proportional = max(4, min(16, int(duration // 45)))
        effective_max_sfx = (
            min(max_sfx, proportional) if max_sfx > 0 else proportional
        )
        if broll_manifest is not None:
            ends = [
                float(asset.end_sec)
                for asset in broll_manifest.assets
                if asset.approved
            ]
            last_broll_end = max(ends) if ends else None
    if max_sfx <= 0 and not hide_v1:
        return [music]
    if hide_v1 and effective_max_sfx <= 0:
        return [music]

    anchors: list[tuple[float, float, SfxCategory, str, list[str]]] = []
    sentences = sorted(
        transcript.sentences,
        key=lambda item: item.edited_start_sec,
    )
    if sentences:
        anchors.append(
            (
                sentences[0].edited_start_sec,
                5.0,
                "whoosh",
                "hook_start",
                ["hook"],
            )
        )
    for sentence in sentences:
        text = _sentence_text(sentence)
        start = float(sentence.edited_start_sec)
        if _NUMBER_RE.search(text):
            anchors.append(
                (
                    start,
                    3.0,
                    "hit",
                    "metric_moment",
                    ["metric"],
                )
            )
        tokens = {
            token.casefold().strip(".,;:!?()[]{}\"'")
            for token in text.split()
        }
        if tokens.intersection(_EDITORIAL_TERMS) or "?" in text or "!" in text:
            anchors.append(
                (
                    start,
                    3.0,
                    "pop" if basic_only else "ding",
                    "editorial_turn",
                    ["editorial_turn"],
                )
            )
    if occupancy is not None:
        v3_windows = occupancy.intervals(tracks=("V3",))
        if motion_manifest is not None:
            allowed_windows = [
                (float(asset.start_sec), float(asset.end_sec))
                for asset in motion_manifest.assets
                if asset.approved
                and 15 <= int(asset.z_hint) <= 25
                and (asset.meta or {}).get("allow_broll_overlap") is True
            ]
            if allowed_windows:
                v3_windows = subtract_windows(v3_windows, allowed_windows)
    else:
        v3_windows = _v3_suppression_windows(motion_manifest)
    if broll_manifest is not None:
        for asset in broll_manifest.assets:
            if not asset.approved:
                continue
            anchor_start = _free_segment_start(
                float(asset.start_sec), float(asset.end_sec), v3_windows
            )
            if anchor_start is None:
                continue
            anchors.append(
                (
                    float(anchor_start),
                    4.0,
                    "whoosh",
                    "broll_transition",
                    ["broll"],
                )
            )
    anchors.extend(_motion_visual_anchors(motion_manifest, basic_only=basic_only))
    anchors.extend(_captions_plan_anchors(captions_plan_path))
    if base_timeline is not None:
        video_track = next(
            (
                track
                for track in base_timeline.tracks
                if track.kind == "video"
            ),
            None,
        )
        if video_track is not None:
            fps_num = base_timeline.profile.fps_num
            fps_den = base_timeline.profile.fps_den
            for clip in sorted(
                video_track.clips,
                key=lambda item: item.timeline_in_frame,
            ):
                moment = clip.timeline_in_frame * fps_den / fps_num
                if moment > 0:
                    anchors.append(
                        (
                            float(moment),
                            2.0,
                            "whoosh",
                            "cut_transition",
                            ["cut"],
                        )
                    )

    # Uniform distribution: one cue per equal bucket across the whole
    # timeline, so late buckets are never starved by dense early anchors.
    # With visual manifests present, buckets without a real anchor
    # stay empty: SFX only where the screen actually changes.
    visual_starts: set[float] = set()
    has_visual_events = False
    for manifest in (broll_manifest, motion_manifest):
        if manifest is None:
            continue
        for asset in manifest.assets:
            if asset.approved:
                has_visual_events = True
                visual_starts.add(round(float(asset.start_sec), 6))
    _visual_reasons = {
        "broll_transition",
        "motion_kpi",
        "motion_graphic",
        "motion_perspective",
        "motion_camera_fx",
        "motion_block_end",
        "cut_transition",
    }
    valid_anchors = [
        anchor
        for anchor in anchors
        if 0 <= anchor[0] < duration
        and (
            anchor[0] >= 0.5
            or round(float(anchor[0]), 6) in visual_starts
        )
        and (not has_visual_events or anchor[3] in _visual_reasons)
    ]
    accepted: list[tuple[float, float, SfxCategory, str, list[str]]] = []
    fallback_categories: tuple[SfxCategory, ...] = (
        BASIC_SFX_CATEGORIES
        if basic_only
        else ("whoosh", "click", "ding", "hit")
    )
    for bucket in range(effective_max_sfx):
        bucket_start = duration * bucket / effective_max_sfx
        bucket_end = duration * (bucket + 1) / effective_max_sfx
        in_bucket = [
            anchor
            for anchor in valid_anchors
            if bucket_start <= anchor[0] < bucket_end
            or (bucket == effective_max_sfx - 1 and anchor[0] == bucket_end)
        ]
        def _bucket_rank(item: tuple) -> int:
            reason = str(item[3])
            if reason.startswith("motion_"):
                return 0
            if reason == "broll_transition":
                return 1
            return 2

        in_bucket.sort(
            key=lambda item: (-item[1], _bucket_rank(item), item[0])
        )
        chosen: tuple[float, float, SfxCategory, str, list[str]] | None = None
        for anchor in in_bucket:
            if accepted and (
                anchor[0] - accepted[-1][0] < min_sfx_gap_sec
            ):
                continue
            chosen = anchor
            break
        if chosen is None and has_visual_events:
            continue
        if chosen is None:
            midpoint = (bucket_start + bucket_end) / 2.0
            if accepted:
                midpoint = max(
                    midpoint,
                    accepted[-1][0] + min_sfx_gap_sec,
                )
            if midpoint >= bucket_end or midpoint >= duration:
                continue
            chosen = (
                midpoint,
                1.0,
                fallback_categories[
                    bucket % len(fallback_categories)
                ],
                "uniform_distribution",
                ["uniform"],
            )
        accepted.append(chosen)

    sfx_cues = [
        AudioCueSuggestion(
            start_sec=start,
            end_sec=min(duration, start + 1.5),
            kind="sfx",
            suggested_queries=list(
                SFX_TAXONOMY[category]["queries"]
            ),
            reason=reason,
            score=score,
            signals=signals,
            category=category,
            gain_db=float(SFX_TAXONOMY[category]["gain_db"]),
        )
        for start, score, category, reason, signals in sorted(
            accepted,
            key=lambda item: item[0],
        )
    ]
    if hide_v1 and last_broll_end is not None:
        sfx_cues = [
            cue for cue in sfx_cues if cue.start_sec <= last_broll_end
        ]
    return [music, *sfx_cues]
```

## File: vf-audio/src/vf_audio/dialogue.py
```python
"""Dialogue loudness measurement for mode 2b without rendering video."""

from __future__ import annotations

import hashlib
import json
import math
import shutil
import tempfile
import time
import wave
from pathlib import Path
from typing import Any
from uuid import uuid4

from vf_core.audio import measure_loudness, normalize_loudness_2pass
from vf_core.envelope import BaseTimeline
from vf_core.ffmpeg import (
    CoreMediaError,
    build_filter_complex_args,
    find_ffmpeg,
    probe_media,
    run_ffmpeg_safe,
)
from vf_core.kdenlive import KdenliveClipItem
from vf_core.progress import TaskProgress, compute_task_timeout
from vf_core.video_cache import (
    audio_cache_path,
    compute_video_fingerprint,
    is_shared_cache_disabled,
)
from vf_core.workspace import write_text_atomic


def _skipped_result() -> dict[str, Any]:
    return {
        "measured_lufs": None,
        "true_peak_dbtp": None,
        "dialogue_gain_db": 0.0,
        "skipped": True,
    }


def _extract_segment(
    ffmpeg: str,
    source: Path,
    dest: Path,
    *,
    start_sec: float,
    duration_sec: float,
    channels: int = 1,
    timeout: float = 120.0,
) -> None:
    run_ffmpeg_safe(
        [
            ffmpeg,
            "-y",
            "-ss",
            f"{max(0.0, start_sec):.6f}",
            "-t",
            f"{max(0.0, duration_sec):.6f}",
            "-i",
            str(source),
            "-vn",
            "-ac",
            str(channels),
            "-ar",
            "48000",
            "-c:a",
            "pcm_s16le",
            str(dest),
        ],
        timeout=float(timeout),
        stage="vf_audio_dialogue_extract",
    )


def _concat_segments(
    ffmpeg: str,
    parts: list[Path],
    dest: Path,
    work_dir: Path,
    *,
    timeout: float = 120.0,
) -> Path:
    if len(parts) == 1:
        return parts[0]
    list_path = work_dir / "concat.txt"
    lines = [
        "file '" + part.name.replace("'", "'\\''") + "'"
        for part in parts
    ]
    list_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    run_ffmpeg_safe(
        [
            ffmpeg,
            "-y",
            "-f",
            "concat",
            "-safe",
            "0",
            "-i",
            str(list_path),
            "-c:a",
            "pcm_s16le",
            str(dest),
        ],
        timeout=float(timeout),
        stage="vf_audio_dialogue_concat",
    )
    return dest


def _extract_batch(
    ffmpeg: str,
    source: Path,
    batch: list[KdenliveClipItem],
    dest: Path,
    *,
    fps_num: int,
    fps_den: int,
    work_dir: Path,
    timeout: float = 600.0,
) -> Path:
    """Extract up to 16 A1 clips (with internal silences) in one spawn."""
    inputs: list[str] = [ffmpeg, "-y", "-i", str(source)]
    segments: list[tuple[int, float | None, float]] = []
    cursor_frame = batch[0].timeline_in_frame
    gap_input = 1
    for gap_position, clip in enumerate(batch):
        gap_frames = clip.timeline_in_frame - cursor_frame
        if gap_frames > 0:
            gap_sec = gap_frames * fps_den / fps_num
            silence_path = work_dir / f"batchgap{gap_position}.wav"
            _write_silence(silence_path, duration_sec=gap_sec)
            inputs += ["-i", str(silence_path)]
            segments.append((gap_input, None, gap_sec))
            gap_input += 1
        start_sec = clip.source_in_frame * fps_den / fps_num
        end_sec = start_sec + clip.duration_frames * fps_den / fps_num
        segments.append((0, start_sec, end_sec))
        cursor_frame = clip.timeline_in_frame + clip.duration_frames
    graph_parts: list[str] = []
    for index, (input_index, start_sec, end_sec) in enumerate(segments):
        if start_sec is None:
            graph_parts.append(
                f"[{input_index}:a]asetpts=PTS-STARTPTS[a{index}]"
            )
        else:
            graph_parts.append(
                f"[0:a]atrim=start={start_sec:.6f}:end={end_sec:.6f},"
                f"asetpts=PTS-STARTPTS[a{index}]"
            )
    graph_parts.append(
        "".join(f"[a{index}]" for index in range(len(segments)))
        + f"concat=n={len(segments)}:v=0:a=1[out]"
    )
    command = [
        *inputs,
        *build_filter_complex_args(
            ";".join(graph_parts),
            work_dir,
            f"filter_{dest.stem}.txt",
        ),
        "-map",
        "[out]",
        "-ac",
        "2",
        "-ar",
        "48000",
        "-c:a",
        "pcm_s16le",
        str(dest),
    ]
    run_ffmpeg_safe(
        command,
        timeout=float(timeout),
        stage="vf_audio_dialogue_batch_extract",
    )
    return dest


def _extract_segments_batch(
    ffmpeg: str,
    source: Path,
    segments: list[tuple[float, float]],
    dest: Path,
    work_dir: Path,
) -> Path:
    """Extract up to 16 (start, duration) slices in one ffmpeg spawn."""
    graph_parts: list[str] = []
    for index, (start_sec, duration_sec) in enumerate(segments):
        graph_parts.append(
            f"[0:a]atrim=start={max(0.0, start_sec):.6f}:"
            f"end={max(0.0, start_sec) + max(0.0, duration_sec):.6f},"
            f"asetpts=PTS-STARTPTS[a{index}]"
        )
    graph_parts.append(
        "".join(f"[a{i}]" for i in range(len(segments)))
        + f"concat=n={len(segments)}:v=0:a=1[out]"
    )
    run_ffmpeg_safe(
        [
            ffmpeg,
            "-y",
            "-i",
            str(source),
            *build_filter_complex_args(
                ";".join(graph_parts),
                work_dir,
                f"filter_{dest.stem}.txt",
            ),
            "-map",
            "[out]",
            "-ac",
            "1",
            "-ar",
            "48000",
            "-c:a",
            "pcm_s16le",
            str(dest),
        ],
        timeout=600.0,
        stage="vf_audio_dialogue_batch_extract",
    )
    return dest

def measure_dialogue_gain_db(
    base_timeline: BaseTimeline,
    *,
    target_lufs: float = -16.0,
    true_peak_cap_dbtp: float = -1.5,
    max_sample_sec: float = 90.0,
) -> dict[str, Any]:
    """Measure A1 dialogue loudness and return a safe clamped gain."""
    audio_track = next(
        (track for track in base_timeline.tracks if track.kind == "audio"),
        None,
    )
    if audio_track is None or not audio_track.clips:
        return _skipped_result()
    if max_sample_sec <= 0:
        return _skipped_result()
    source = Path(base_timeline.source_video).expanduser()
    if not source.is_absolute():
        source = (Path.cwd() / source).resolve()
    if not source.is_file():
        return _skipped_result()
    try:
        probe = probe_media(source)
    except CoreMediaError:
        return _skipped_result()
    if not probe.has_audio:
        return _skipped_result()

    profile = base_timeline.profile
    segments: list[tuple[float, float]] = []
    remaining = float(max_sample_sec)
    for clip in audio_track.clips:
        if remaining <= 0:
            break
        take_frames = min(
            clip.duration_frames,
            max(
                1,
                int(round(remaining * profile.fps_num / profile.fps_den)),
            ),
        )
        take_sec = take_frames * profile.fps_den / profile.fps_num
        start_sec = (
            clip.source_in_frame * profile.fps_den / profile.fps_num
        )
        segments.append((start_sec, take_sec))
        remaining -= take_sec
    if not segments:
        return _skipped_result()

    try:
        ffmpeg = find_ffmpeg()
        with tempfile.TemporaryDirectory(
            prefix="vf_audio_dialogue_"
        ) as raw_dir:
            work_dir = Path(raw_dir)
            parts: list[Path] = []
            for group_start in range(0, len(segments), 16):
                group = segments[group_start : group_start + 16]
                part = work_dir / f"group{group_start // 16}.wav"
                _extract_segments_batch(
                    ffmpeg, source, group, part, work_dir
                )
                parts.append(part)
            combined = _concat_segments(
                ffmpeg,
                parts,
                work_dir / "combined.wav",
                work_dir,
            )
            measured_lufs, true_peak_dbtp = measure_loudness(combined)
    except (CoreMediaError, OSError):
        return _skipped_result()

    if not (math.isfinite(measured_lufs) and math.isfinite(true_peak_dbtp)):
        return _skipped_result()
    raw_gain = target_lufs - measured_lufs
    peak_headroom = true_peak_cap_dbtp - true_peak_dbtp
    applied_gain_db = round(
        max(-12.0, min(18.0, raw_gain, peak_headroom)),
        2,
    )
    return {
        "measured_lufs": round(measured_lufs, 2),
        "true_peak_dbtp": round(true_peak_dbtp, 2),
        "dialogue_gain_db": applied_gain_db,
        "skipped": False,
        "target_lufs": target_lufs,
        "sampled_sec": round(
            sum(duration for _start, duration in segments),
            3,
        ),
    }


def _write_silence(dest: Path, *, duration_sec: float) -> None:
    total_samples = max(0, int(round(duration_sec * 48000)))
    chunk_seconds = 1.0
    chunk = b"\x00\x00" * int(48000 * chunk_seconds * 2)
    with wave.open(str(dest), "wb") as handle:
        handle.setnchannels(2)
        handle.setsampwidth(2)
        handle.setframerate(48000)
        remaining = total_samples
        while remaining > 0:
            take = min(remaining, 48000)
            frames_to_write = chunk if take == 48000 else b"\x00\x00" * take * 2
            handle.writeframes(frames_to_write)
            remaining -= take


def build_normalized_dialogue_wav(
    base_timeline: BaseTimeline,
    dest_wav_path: Path,
    *,
    target_lufs: float = -16.0,
    true_peak_dbtp: float = -1.5,
    timeout_sec: float | None = None,
    voice_polish: str = "clean",
) -> dict[str, Any]:
    """Stitch the full A1 audio in frame sync and normalize it.

    Every A1 clip is extracted (audio only, stereo 48 kHz) at its exact
    source position, gaps become exact silence, the parts are
    concatenated and normalized with the two-pass loudnorm to
    ``target_lufs`` / ``true_peak_dbtp`` written atomically to dest.
    """
    audio_track = next(
        (track for track in base_timeline.tracks if track.kind == "audio"),
        None,
    )
    if audio_track is None or not audio_track.clips:
        raise ValueError("dialogue_track_missing")
    source = Path(base_timeline.source_video).expanduser()
    if not source.is_absolute():
        source = (Path.cwd() / source).resolve()
    if not source.is_file():
        raise FileNotFoundError("audio_asset_missing")
    try:
        source_probe = probe_media(source)
    except CoreMediaError as exc:
        raise ValueError("invalid_dialogue_audio") from exc
    if not source_probe.has_audio:
        raise ValueError("dialogue_audio_missing")

    profile = base_timeline.profile
    clips = sorted(
        audio_track.clips,
        key=lambda clip: clip.timeline_in_frame,
    )
    expected_frames = max(
        clip.timeline_in_frame + clip.duration_frames for clip in clips
    )
    expected_duration = (
        expected_frames * profile.fps_den / profile.fps_num
    )
    dest = Path(dest_wav_path).expanduser()
    if dest.suffix.lower() != ".wav":
        dest = dest.with_suffix(".wav")
    dest.parent.mkdir(parents=True, exist_ok=True)
    _cache_path: Path | None = None
    if not is_shared_cache_disabled():
        try:
            _fingerprint = compute_video_fingerprint(source)
            _timeline_key = hashlib.sha256(
                json.dumps(
                    [
                        [
                            [
                                clip.timeline_in_frame,
                                clip.source_in_frame,
                                clip.duration_frames,
                            ]
                            for clip in clips
                        ],
                        voice_polish,
                        float(target_lufs),
                        float(true_peak_dbtp),
                        _fingerprint,
                    ],
                    ensure_ascii=False,
                ).encode("utf-8")
            ).hexdigest()
            _cache_path = audio_cache_path(
                source, f"dialogue_{_timeline_key[:24]}"
            )
        except Exception:  # noqa: BLE001 - cache is best-effort
            _cache_path = None
    if _cache_path is not None and _cache_path.is_file():
        try:
            _cached_probe = probe_media(_cache_path)
        except CoreMediaError:
            _cached_probe = None
        if (
            _cached_probe is not None
            and _cached_probe.has_audio
            and abs(_cached_probe.duration_sec - expected_duration) <= 0.15
        ):
            shutil.copy2(_cache_path, dest)
            _sidecar = _cache_path.with_suffix(".json")
            _measured: float | None = None
            _measured_tp: float | None = None
            if _sidecar.is_file():
                try:
                    _meta = json.loads(
                        _sidecar.read_text(encoding="utf-8-sig")
                    )
                    _measured = _meta.get("measured_lufs")
                    _measured_tp = _meta.get("true_peak_dbtp")
                except (OSError, ValueError, json.JSONDecodeError):
                    _measured = None
            if _measured is None:
                try:
                    _measured, _measured_tp = measure_loudness(dest)
                except CoreMediaError:
                    _measured, _measured_tp = None, None
            _final_probe = probe_media(dest)
            return {
                "path": str(dest.resolve()),
                "duration_sec": _final_probe.duration_sec,
                "expected_duration_sec": round(expected_duration, 3),
                "sample_rate": _final_probe.sample_rate,
                "channels": _final_probe.channels,
                "measured_lufs": _measured,
                "true_peak_dbtp": _measured_tp,
                "target_lufs": target_lufs,
                "voice_polish": voice_polish,
            }
    total_timeout = (
        float(timeout_sec)
        if timeout_sec is not None
        else compute_task_timeout(
            expected_duration,
            base_sec=120.0,
            per_unit_sec=2.0,
            max_sec=1800.0,
        )
    )
    deadline = time.monotonic() + total_timeout
    progress = TaskProgress(
        dest.parent,
        "dialogue_normalize",
        len(clips),
    )
    progress.update(0, "dialogue_normalize_start")

    def _remaining() -> float:
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            raise TimeoutError("dialogue_normalize_timeout")
        return remaining

    temporary = dest.with_name(
        f"{dest.stem}.tmp.{uuid4().hex}.wav"
    )
    try:
        ffmpeg = find_ffmpeg()
        with tempfile.TemporaryDirectory(
            prefix="vf_audio_dialogue_norm_"
        ) as raw_dir:
            work_dir = Path(raw_dir)
            parts: list[Path] = []
            cursor_frame = 0
            batch_start = 0
            while batch_start < len(clips):
                _remaining()
                progress.update(
                    batch_start,
                    f"extracting clips {batch_start + 1}-"
                    f"{min(len(clips), batch_start + 16)} of {len(clips)}",
                )
                batch = clips[batch_start : batch_start + 16]
                gap_frames = batch[0].timeline_in_frame - cursor_frame
                if gap_frames > 0:
                    silence = work_dir / f"silence{batch_start}.wav"
                    _write_silence(
                        silence,
                        duration_sec=(
                            gap_frames
                            * profile.fps_den
                            / profile.fps_num
                        ),
                    )
                    parts.append(silence)
                if len(batch) == 1:
                    clip = batch[0]
                    part = work_dir / f"part{batch_start}.wav"
                    _extract_segment(
                        ffmpeg,
                        source,
                        part,
                        start_sec=(
                            clip.source_in_frame
                            * profile.fps_den
                            / profile.fps_num
                        ),
                        duration_sec=(
                            clip.duration_frames
                            * profile.fps_den
                            / profile.fps_num
                        ),
                        channels=2,
                        timeout=_remaining(),
                    )
                else:
                    part = _extract_batch(
                        ffmpeg,
                        source,
                        batch,
                        work_dir / f"batch{batch_start}.wav",
                        fps_num=profile.fps_num,
                        fps_den=profile.fps_den,
                        work_dir=work_dir,
                        timeout=_remaining(),
                    )
                parts.append(part)
                cursor_frame = (
                    batch[-1].timeline_in_frame
                    + batch[-1].duration_frames
                )
                batch_start += len(batch)
            _remaining()
            progress.update(len(clips), "normalizing dialogue")
            stitched = _concat_segments(
                ffmpeg,
                parts,
                work_dir / "stitched.wav",
                work_dir,
                timeout=_remaining(),
            )
            _remaining()
            polish_graphs = {
                "clean": (
                    "highpass=f=80,"
                    "acompressor=threshold=-20dB:ratio=2.0:"
                    "attack=12:release=120:makeup=1"
                ),
                "broadcast": (
                    "highpass=f=85,afftdn=nf=-25,"
                    "acompressor=threshold=-18dB:ratio=2.5:"
                    "attack=10:release=110:makeup=2,"
                    "alimiter=limit=-1.5dB"
                ),
            }
            polish_graph = ""
            if voice_polish != "off":
                if voice_polish not in polish_graphs:
                    raise ValueError("invalid_voice_polish")
                polish_graph = polish_graphs[voice_polish]
            # Fused polish+loudnorm via the shared core implementation:
            # the polish graph runs inside both loudnorm passes as
            # pre_filter (no intermediate polished.wav round-trip and
            # no manual loudnorm stderr JSON parsing here).
            normalize_loudness_2pass(
                stitched,
                temporary,
                target_lufs=float(target_lufs),
                true_peak_dbtp=float(true_peak_dbtp),
                sample_rate=48000,
                pre_filter=polish_graph,
            )
        probe = probe_media(temporary)
        if not probe.has_audio or probe.duration_sec <= 0:
            raise ValueError("invalid_dialogue_audio")
        if abs(probe.duration_sec - expected_duration) > 0.25:
            raise ValueError("dialogue_wav_duration_mismatch")
        temporary.replace(dest)
        if _cache_path is not None:
            _cache_path.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(dest, _cache_path)
            _measured_final, _tp_final = measure_loudness(dest)
            write_text_atomic(
                _cache_path.with_suffix(".json"),
                json.dumps(
                    {
                        "measured_lufs": round(float(_measured_final), 2),
                        "true_peak_dbtp": round(float(_tp_final), 2),
                    },
                    ensure_ascii=False,
                    indent=2,
                )
                + "\n",
            )
        progress.done("dialogue_normalize_done")
    except CoreMediaError as exc:
        raise ValueError("invalid_dialogue_audio") from exc
    finally:
        temporary.unlink(missing_ok=True)
    final_probe = probe_media(dest)
    try:
        measured_lufs, measured_tp = measure_loudness(dest)
    except CoreMediaError:
        measured_lufs, measured_tp = None, None
    return {
        "path": str(dest.resolve()),
        "duration_sec": final_probe.duration_sec,
        "expected_duration_sec": round(expected_duration, 3),
        "sample_rate": final_probe.sample_rate,
        "channels": final_probe.channels,
        "measured_lufs": (
            round(measured_lufs, 2)
            if measured_lufs is not None and math.isfinite(measured_lufs)
            else None
        ),
        "true_peak_dbtp": (
            round(measured_tp, 2)
            if measured_tp is not None and math.isfinite(measured_tp)
            else None
        ),
        "target_lufs": target_lufs,
        "voice_polish": voice_polish,
    }
```

## File: vf-audio/src/vf_audio/models.py
```python
"""Pydantic contracts for vf-audio."""

from __future__ import annotations

from typing import Any, Literal

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    model_validator,
)

AudioKind = Literal["music", "sfx"]
VoicePolishPreset = Literal["off", "clean", "broadcast"]
DuckingMode = Literal["standard", "tight_adaptive"]
SfxCategory = Literal[
    "whoosh",
    "riser",
    "hit",
    "click",
    "pop",
    "typewriter",
    "shutter",
    "sub_drop",
    "ding",
    "glitch",
    "ambience",
]
AudioProvider = Literal[
    "approved",
    "local",
    "freesound",
    "jamendo",
    "coverr",
    "openverse",
    "wikimedia",
    "archive",
]
DialogueNormMode = Literal["auto", "track_gain", "normalized_wav"]


class AudioCandidate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    candidate_id: str = Field(min_length=1)
    kind: AudioKind
    provider: AudioProvider
    title: str = ""
    creator: str = ""
    license: str = "unknown"
    license_version: str = ""
    license_safe: bool
    attribution_required: bool = False
    source_url: str = ""
    download_url: str = ""
    local_path: str = ""
    duration_sec: float = Field(default=0.0, ge=0.0)
    sample_rate: int = Field(default=0, ge=0)
    channels: int = Field(default=0, ge=0)
    query: str = ""


class MusicPlacement(BaseModel):
    model_config = ConfigDict(extra="forbid")

    asset_id: str = Field(
        default="", pattern=r"^[a-zA-Z0-9_-]{0,64}$"
    )
    candidate_id: str = ""
    local_path: str = ""
    start_sec: float = Field(default=0.0, ge=0.0)
    end_sec: float = Field(default=0.0, ge=0.0)
    loop: bool = True
    base_gain_db: float = Field(default=-18.0, ge=-48.0, le=0.0)
    duck_gain_db: float = Field(default=-30.0, ge=-54.0, le=-6.0)
    fade_in_sec: float = Field(default=1.0, ge=0.0, le=5.0)
    fade_out_sec: float = Field(default=1.5, ge=0.0, le=8.0)
    approved: bool = True
    title: str = ""
    provider: str = "local"
    creator: str = ""
    license: str = "local_curated"
    license_version: str = ""
    source_url: str = ""

    @model_validator(mode="after")
    def _check_bounds(self) -> MusicPlacement:
        if not self.local_path and not self.candidate_id:
            raise ValueError("missing_audio_path")
        if self.end_sec != 0.0 and self.end_sec <= self.start_sec:
            raise ValueError("placement_invalid_bounds")
        if self.duck_gain_db > self.base_gain_db:
            raise ValueError("duck_gain_db_must_not_exceed_base_gain_db")
        return self


class SfxPlacement(BaseModel):
    model_config = ConfigDict(extra="forbid")

    asset_id: str = Field(pattern=r"^[a-zA-Z0-9_-]{1,64}$")
    candidate_id: str = ""
    local_path: str = ""
    at_sec: float = Field(ge=0.0)

    @model_validator(mode="before")
    @classmethod
    def _apply_aliases(cls, data: Any) -> Any:
        if not isinstance(data, dict):
            return data
        merged = dict(data)
        if "start_sec" in merged:
            if "at_sec" not in merged:
                merged["at_sec"] = merged.pop("start_sec")
            else:
                merged.pop("start_sec")
        if "max_duration_sec" not in merged:
            if "duration_sec" in merged:
                merged["max_duration_sec"] = merged.pop("duration_sec")
            elif "end_sec" in merged:
                merged["max_duration_sec"] = float(merged["end_sec"]) - float(
                    merged.get("at_sec") or 0.0
                )
        else:
            merged.pop("duration_sec", None)
        merged.pop("end_sec", None)
        return merged

    @model_validator(mode="after")
    def _check_path(self) -> SfxPlacement:
        if not self.local_path and not self.candidate_id:
            raise ValueError("missing_audio_path")
        return self
    max_duration_sec: float = Field(default=2.5, gt=0.05, le=15.0)
    category: SfxCategory = "whoosh"
    align_peak: bool = True
    gain_db: float = Field(default=-18.0, ge=-48.0, le=6.0)
    fade_in_sec: float = Field(default=0.01, ge=0.0, le=0.5)
    fade_out_sec: float = Field(default=0.08, ge=0.0, le=1.0)
    approved: bool = True
    reason: str = ""
    title: str = ""
    provider: str = "local"
    creator: str = ""
    license: str = "local_curated"
    license_version: str = ""
    source_url: str = ""


class AudioCueSuggestion(BaseModel):
    model_config = ConfigDict(extra="forbid")

    start_sec: float = Field(ge=0.0)
    end_sec: float = Field(gt=0.0)
    kind: AudioKind
    suggested_queries: list[str] = Field(
        default_factory=list,
        min_length=1,
        max_length=3,
    )
    reason: str = ""
    score: float = 0.0
    signals: list[str] = Field(default_factory=list)
    category: SfxCategory = "whoosh"
    gain_db: float = -18.0

    @model_validator(mode="after")
    def _check_bounds(self) -> AudioCueSuggestion:
        if self.end_sec <= self.start_sec:
            raise ValueError("cue_invalid_bounds")
        return self


class AudioApplyResult(BaseModel):
    model_config = ConfigDict(extra="forbid")

    output_dir: str = ""
    kdenlive_path: str = ""
    manifest_path: str = ""
    review_html_path: str = ""
    job_state_path: str = ""
    music_count: int = Field(default=0, ge=0)
    sfx_count: int = Field(default=0, ge=0)
    approved_count: int = Field(default=0, ge=0)
    dialogue_gain_db: float | None = None
    measured_lufs: float | None = None
    true_peak_dbtp: float | None = None
    effective_lufs: float | None = None
    target_reached: bool = True
    dialogue_mode_used: str = ""
    dialogue_wav_path: str = ""
    warnings: list[str] = Field(default_factory=list)
    voice_polish: VoicePolishPreset = "clean"
    ducking_mode: DuckingMode = "tight_adaptive"
```

## File: vf-audio/src/vf_audio/cli.py
```python
"""Command line interface for vf-audio."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from vf_core.env import configure_clean_cli

configure_clean_cli()

from .mcp_server import (  # noqa: E402
    audio_apply_impl,
    audio_cleanup_unused_impl,
    audio_health_impl,
    audio_render_impl,
    audio_search_impl,
    audio_suggest_cues_impl,
)
from .pipeline import replay_audio_project  # noqa: E402


def _print(payload: dict[str, Any]) -> int:
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return 0 if payload.get("ok") is True else 1


def _read_items(raw: str) -> list[dict[str, Any]]:
    if not raw:
        return []
    path = Path(raw).expanduser()
    if path.is_file():
        payload = json.loads(path.read_text(encoding="utf-8-sig"))
    else:
        payload = json.loads(raw)
    if not isinstance(payload, list):
        raise ValueError("items must be a JSON list")
    return payload


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="vf-audio")
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("health")

    cues_parser = subparsers.add_parser("suggest-cues")
    cues_parser.add_argument("--job-state", default="")
    cues_parser.add_argument("--video", default="")
    cues_parser.add_argument("--transcript", default="")
    cues_parser.add_argument("--max-sfx", type=int, default=10)
    cues_parser.add_argument("--min-gap", type=float, default=6.0)
    cues_parser.add_argument(
        "--basic",
        action=argparse.BooleanOptionalAction,
        default=True,
        dest="basic_only",
    )

    search_parser = subparsers.add_parser("search")
    search_parser.add_argument("--query", required=True)
    search_parser.add_argument("--output-dir", required=True)
    search_parser.add_argument(
        "--kind",
        choices=("music", "sfx"),
        default="music",
    )
    search_parser.add_argument("--limit", type=int, default=5)
    search_parser.add_argument(
        "--min-duration",
        type=float,
        default=None,
        dest="min_duration_sec",
        help="default: 60 s música / 0 s SFX",
    )
    search_parser.add_argument(
        "--max-duration",
        type=float,
        default=None,
        dest="max_duration_sec",
        help="teto de duração-fonte de SFX (default 3.5 s)",
    )
    search_parser.add_argument("--shared-cache-dir", default="")
    search_parser.add_argument(
        "--source-mode",
        choices=("auto", "approved_only", "online_only"),
        default="auto",
    )
    search_parser.add_argument("--approved-dir", default="")
    search_parser.add_argument("--local-audio-dir", default="")
    search_parser.add_argument(
        "--prefer-local",
        action=argparse.BooleanOptionalAction,
        default=True,
    )
    search_parser.add_argument(
        "--allow-attribution",
        action="store_true",
    )
    search_parser.add_argument("--providers", default="")
    search_parser.add_argument(
        "--allow-vocals",
        action=argparse.BooleanOptionalAction,
        default=False,
    )
    search_parser.add_argument(
        "--no-cache", action="store_true"
    )

    apply_parser = subparsers.add_parser("apply")
    apply_parser.add_argument("--output-dir", required=True)
    apply_parser.add_argument(
        "--music",
        default="",
        help="JSON file or literal list of music placements",
    )
    apply_parser.add_argument(
        "--sfx",
        default="",
        help="JSON file or literal list of SFX placements",
    )
    apply_parser.add_argument("--job-state", default="")
    apply_parser.add_argument("--video", default="")
    apply_parser.add_argument("--transcript", default="")
    apply_parser.add_argument(
        "--normalize-dialogue",
        action=argparse.BooleanOptionalAction,
        default=True,
    )
    apply_parser.add_argument(
        "--target-lufs",
        type=float,
        default=-16.0,
    )
    apply_parser.add_argument(
        "--dialogue-mode",
        choices=("auto", "track_gain", "normalized_wav"),
        default="auto",
    )
    apply_parser.add_argument(
        "--gain-override",
        type=float,
        default=None,
    )
    apply_parser.add_argument(
        "--review",
        action=argparse.BooleanOptionalAction,
        default=True,
        dest="generate_review_html",
    )
    apply_parser.add_argument("--project-name", default="")
    apply_parser.add_argument("--music-tracks", default="")
    apply_parser.add_argument(
        "--crossfade", type=float, default=2.0, dest="crossfade_sec"
    )
    apply_parser.add_argument(
        "--voice-polish", default=None, dest="voice_polish"
    )
    apply_parser.add_argument(
        "--ducking-mode", default=None, dest="ducking_mode"
    )

    replay_parser = subparsers.add_parser("replay")
    replay_parser.add_argument("job_state")

    cleanup_parser = subparsers.add_parser("cleanup-unused")
    cleanup_parser.add_argument("--output-dir", required=True)

    render_parser = subparsers.add_parser("render")
    render_parser.add_argument("kdenlive_path")
    render_parser.add_argument("output_mp4", nargs="?", default="")
    render_parser.add_argument(
        "--mode",
        choices=("preview", "final"),
        default="final",
    )
    render_parser.add_argument("--cpu", action="store_true")
    render_parser.add_argument(
        "--no-auto-suffix",
        action="store_true",
    )

    args = parser.parse_args(argv)
    if args.command == "health":
        return _print(audio_health_impl(""))
    if args.command == "suggest-cues":
        return _print(
            audio_suggest_cues_impl(
                job_state_path=args.job_state,
                video_path=args.video,
                transcript_path=args.transcript,
                max_sfx=args.max_sfx,
                min_sfx_gap_sec=args.min_gap,
                basic_only=args.basic_only,
            )
        )
    if args.command == "search":
        providers = [
            item.strip()
            for item in args.providers.split(",")
            if item.strip()
        ]
        return _print(
            audio_search_impl(
                query=args.query,
                output_dir=args.output_dir,
                kind=args.kind,
                limit=args.limit,
                local_audio_dir=args.local_audio_dir,
                prefer_local=args.prefer_local,
                allow_attribution=args.allow_attribution,
                providers=providers or None,
                allow_vocals=args.allow_vocals,
                use_cache=not args.no_cache,
                min_duration_sec=args.min_duration_sec,
                max_duration_sec=args.max_duration_sec,
                shared_cache_dir=args.shared_cache_dir,
                source_mode=args.source_mode,
                approved_dir=args.approved_dir,
            )
        )
    if args.command == "apply":
        try:
            music = _read_items(args.music)
            music_tracks = (
                _read_items(args.music_tracks)
                if args.music_tracks
                else None
            )
            sfx = _read_items(args.sfx)
        except (OSError, ValueError, json.JSONDecodeError) as exc:
            return _print(
                {
                    "ok": False,
                    "error_code": "validation_error",
                    "message": str(exc),
                    "fix_hint": "Use um arquivo JSON com uma lista.",
                }
            )
        return _print(
            audio_apply_impl(
                output_dir=args.output_dir,
                job_state_path=args.job_state,
                video_path=args.video,
                transcript_path=args.transcript,
                music=music,
                music_tracks=music_tracks,
                crossfade_sec=args.crossfade_sec,
                sfx=sfx,
                voice_polish=args.voice_polish,
                ducking_mode=args.ducking_mode,
                normalize_dialogue=args.normalize_dialogue,
                dialogue_target_lufs=args.target_lufs,
                dialogue_mode=args.dialogue_mode,
                dialogue_gain_db_override=args.gain_override,
                generate_review_html=args.generate_review_html,
                project_name=args.project_name,
            )
        )
    if args.command == "replay":
        try:
            replayed = replay_audio_project(Path(args.job_state))
        except ValueError as exc:
            return _print(
                {
                    "ok": False,
                    "error_code": str(exc),
                    "fix_hint": (
                        "Rode audio_apply uma vez para gravar o "
                        "replay_spec em manifests/audio.json."
                    ),
                }
            )
        return _print({"ok": True, **replayed.model_dump(mode="json")})
    if args.command == "cleanup-unused":
        return _print(
            audio_cleanup_unused_impl(output_dir=args.output_dir)
        )
    if args.command == "render":
        return _print(
            audio_render_impl(
                kdenlive_path=args.kdenlive_path,
                output_mp4_path=args.output_mp4,
                mode=args.mode,
                use_nvenc=not args.cpu,
                auto_suffix_if_locked=not args.no_auto_suffix,
            )
        )
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
```

## File: vf-audio/src/vf_audio/ducking.py
```python
"""Speech intervals, smooth ducking keyframes and music loop segments."""

from __future__ import annotations

import math
from collections.abc import Sequence
from pathlib import Path

import numpy as np
from vf_core.audio import read_wav_mono_float32
from vf_core.contracts import AudioEnvelope, EditedTranscript


def build_speech_intervals(
    transcript: EditedTranscript,
    *,
    merge_pause_sec: float = 0.40,
    audio_envelope: AudioEnvelope | None = None,
) -> list[tuple[float, float]]:
    """Merge sentence bounds separated by pauses below the threshold.

    With a non-empty ``audio_envelope``, speech spans come from the
    edited RMS bins (real pauses at/below noise floor + 6 dB);
    the transcript is only the fallback when the envelope is absent.
    """
    if audio_envelope is not None and audio_envelope.rms_db_10ms:
        derived = _speech_intervals_from_envelope(
            audio_envelope,
            clip_start_sec=0.0,
            clip_end_sec=max(
                float(transcript.edited_duration_sec),
                len(audio_envelope.rms_db_10ms)
                * max(1, int(audio_envelope.hop_ms))
                / 1000.0,
            ),
        )
        if derived:
            return derived
    sentences = sorted(
        transcript.sentences,
        key=lambda item: item.edited_start_sec,
    )
    intervals: list[tuple[float, float]] = []
    for sentence in sentences:
        start = float(sentence.edited_start_sec)
        end = float(sentence.edited_end_sec)
        if end <= start:
            continue
        if intervals and start - intervals[-1][1] < merge_pause_sec:
            previous_start, previous_end = intervals[-1]
            intervals[-1] = (previous_start, max(previous_end, end))
        else:
            intervals.append((start, end))
    return intervals


def _merge_relative_intervals(
    intervals: Sequence[tuple[float, float]],
    *,
    clip_duration_sec: float,
) -> list[tuple[float, float]]:
    merged: list[tuple[float, float]] = []
    for start, end in sorted(intervals):
        clipped_start = max(0.0, start)
        clipped_end = min(clip_duration_sec, end)
        if clipped_end <= clipped_start:
            continue
        if merged and clipped_start <= merged[-1][1]:
            merged[-1] = (
                merged[-1][0],
                max(merged[-1][1], clipped_end),
            )
        else:
            merged.append((clipped_start, clipped_end))
    return merged


def analyze_sfx_envelope(wav_path: Path) -> tuple[float, float]:
    """Return (leading_silence_sec, peak_offset_after_trim_sec).

    RMS 10 ms bins over the mono signal; silence floor is the 10th
    percentile + 8 dB. Silent input (peak <= -70 dBFS) returns
    ``(0.0, 0.0)``. Peak offset is measured from the trim point
    ``max(0, leading - 0.015)``.
    """
    try:
        audio, sample_rate = read_wav_mono_float32(wav_path)
    except Exception:  # noqa: BLE001 - envelope is best-effort
        return 0.0, 0.0
    audio = np.asarray(audio, dtype=np.float64).reshape(-1)
    if audio.size == 0 or sample_rate <= 0:
        return 0.0, 0.0
    bin_len = max(1, int(round(sample_rate * 0.010)))
    usable = (audio.size // bin_len) * bin_len
    if usable <= 0:
        return 0.0, 0.0
    frames = audio[:usable].reshape(-1, bin_len)
    rms = np.sqrt(np.mean(frames * frames, axis=1))
    db = np.maximum(20.0 * np.log10(np.maximum(rms, 1e-9)), -120.0)
    if float(db.max()) <= -70.0:
        return 0.0, 0.0
    floor_db = float(np.percentile(db, 10))
    threshold_db = floor_db + 8.0
    bin_sec = bin_len / float(sample_rate)
    active = [i for i, value in enumerate(db) if value > threshold_db]
    if not active:
        return 0.0, 0.0
    leading = active[0] * bin_sec
    peak_bin = int(np.argmax(db))
    trim_start = max(0.0, leading - 0.015)
    peak_offset = max(0.0, peak_bin * bin_sec - trim_start)
    return round(float(leading), 6), round(float(peak_offset), 6)

def _speech_intervals_from_envelope(
    envelope: AudioEnvelope,
    *,
    clip_start_sec: float,
    clip_end_sec: float,
) -> list[tuple[float, float]]:
    """Speech spans from edited RMS bins above the noise floor."""
    hop_sec = max(1, int(envelope.hop_ms)) / 1000.0
    # Real pauses: bins at/below noise floor + 6 dB for >= 0.55 s
    # split speech (shorter blips are merged back below).
    threshold = float(envelope.noise_floor_db) + 6.0
    raw: list[tuple[float, float]] = []
    start: float | None = None
    prev_end = 0.0
    for index, db in enumerate(envelope.rms_db_10ms):
        bin_start = index * hop_sec
        bin_end = bin_start + hop_sec
        if float(db) > threshold:
            if start is None:
                start = bin_start
            prev_end = bin_end
        elif start is not None:
            raw.append((start, prev_end))
            start = None
    if start is not None:
        raw.append((start, prev_end))
    merged: list[tuple[float, float]] = []
    for seg_start, seg_end in raw:
        seg_start = max(seg_start, clip_start_sec)
        seg_end = min(seg_end, clip_end_sec)
        if seg_end <= seg_start:
            continue
        # Pauses shorter than 0.90 s stay ducked (no pumping):
        # base gain only returns after a real >= 0.90 s pause.
        if merged and seg_start - merged[-1][1] < 0.90:
            merged[-1] = (merged[-1][0], max(merged[-1][1], seg_end))
        else:
            merged.append((seg_start, seg_end))
    if merged and 0.0 < clip_end_sec - merged[-1][1] < 0.50:
        # No rise into base gain in the last 0.50 s (fadeout zone).
        merged[-1] = (merged[-1][0], float(clip_end_sec))
    return merged


def build_ducking_keyframes(
    clip_timeline_start_sec: float,
    clip_duration_sec: float,
    speech_intervals: Sequence[tuple[float, float]],
    *,
    fps_num: int,
    fps_den: int,
    base_gain_db: float = -18.0,
    duck_gain_db: float = -30.0,
    ramp_down_sec: float = 0.18,
    ramp_up_sec: float = 0.45,
    ducking_mode: str = "standard",
    breath_points_sec: Sequence[float] = (),
    audio_envelope: AudioEnvelope | None = None,
) -> list[dict[str, object]]:
    """Build strictly increasing MLT volume keyframes for one clip."""
    if fps_num <= 0 or fps_den <= 0:
        raise ValueError("invalid_fps")
    if clip_duration_sec <= 0:
        return []
    duration_frames = max(
        1,
        int(round(clip_duration_sec * fps_num / fps_den)),
    )
    effective_intervals = speech_intervals
    if audio_envelope is not None and audio_envelope.rms_db_10ms:
        envelope_intervals = _speech_intervals_from_envelope(
            audio_envelope,
            clip_start_sec=clip_timeline_start_sec,
            clip_end_sec=clip_timeline_start_sec + clip_duration_sec,
        )
        if envelope_intervals:
            effective_intervals = envelope_intervals
    relative = [
        (start - clip_timeline_start_sec, end - clip_timeline_start_sec)
        for start, end in effective_intervals
    ]
    intervals = _merge_relative_intervals(
        relative,
        clip_duration_sec=clip_duration_sec,
    )
    # Unified anti-pumping (envelope and sentence paths alike):
    # pauses shorter than 0.90 s stay ducked, so the bed only
    # returns to base gain after a real >= 0.90 s pause (leaving a
    # >= 0.25 s plateau after the ramps).
    merged_unified: list[tuple[float, float]] = []
    for start, end in intervals:
        if merged_unified and start - merged_unified[-1][1] < 0.90:
            prev_start, prev_end = merged_unified[-1]
            merged_unified[-1] = (prev_start, max(prev_end, end))
        else:
            merged_unified.append((start, end))
    intervals = merged_unified
    if intervals and clip_duration_sec - intervals[-1][1] < 0.50:
        # Never rise inside the final 0.50 s (fadeout zone).
        intervals[-1] = (intervals[-1][0], clip_duration_sec)
    points: list[tuple[float, float]] = []

    envelope_lo = min(float(base_gain_db), float(duck_gain_db))
    envelope_hi = max(float(base_gain_db), float(duck_gain_db))

    def add(moment: float, db: float) -> None:
        clamped = max(0.0, min(clip_duration_sec, moment))
        bounded_db = max(envelope_lo, min(envelope_hi, float(db)))
        points.append((clamped, bounded_db))

    if not intervals:
        add(0.0, base_gain_db)
    else:
        initial_db = (
            duck_gain_db
            if intervals[0][0] <= ramp_down_sec
            else base_gain_db
        )
        add(0.0, initial_db)
        for index, (start, end) in enumerate(intervals):
            if not (index == 0 and start <= ramp_down_sec):
                add(start - ramp_down_sec, base_gain_db)
                add(start, duck_gain_db)
            add(end, duck_gain_db)
            up_end = end + ramp_up_sec
            if index + 1 < len(intervals):
                up_end = min(
                    up_end,
                    intervals[index + 1][0] - ramp_down_sec,
                )
            up_end = min(up_end, clip_duration_sec)
            if up_end > end:
                add(up_end, base_gain_db)

    if ducking_mode == "tight_adaptive":
        elevated = min(float(base_gain_db), float(duck_gain_db) + 4.5)
        boundaries = [
            edge for iv_start, iv_end in intervals
            for edge in (iv_start, iv_end)
        ]
        for breath in breath_points_sec:
            rel = float(breath) - clip_timeline_start_sec
            if not (0.0 <= rel < clip_duration_sec):
                continue
            if not any(
                iv_start <= rel < iv_end for iv_start, iv_end in intervals
            ):
                continue
            # No breath envelope near a pause transition: the
            # natural ramp already handles those edges smoothly.
            if any(abs(rel - edge) <= 1.5 for edge in boundaries):
                continue
            # Symmetric smooth envelope: ramp in 0.35 s, plateau
            # 0.40 s at the elevated level, ramp out 0.35 s.
            add(rel - 0.35, duck_gain_db)
            add(rel, elevated)
            add(rel + 0.40, elevated)
            add(rel + 0.75, duck_gain_db)

    keyframes: list[dict[str, object]] = []
    for moment, db in sorted(points, key=lambda item: item[0]):
        frame_offset = min(
            duration_frames - 1,
            max(0, int(round(moment * fps_num / fps_den))),
        )
        entry: dict[str, object] = {
            "frame_offset": frame_offset,
            "db": round(float(db), 2),
        }
        if keyframes and keyframes[-1]["frame_offset"] == frame_offset:
            keyframes[-1] = entry
        else:
            keyframes.append(entry)
    return keyframes


def build_looped_music_segments(
    start_sec: float,
    end_sec: float,
    track_duration_sec: float,
    *,
    loop: bool = True,
    loop_fade_sec: float = 0.40,
    fps_num: int | None = None,
    fps_den: int | None = None,
) -> list[tuple[float, float, float, float]]:
    """Split a music bed into consecutive non-overlapping segments.

    With an fps given, the usable loop length is floored to whole
    frames (``floor(duration * fps) / fps``) so segment durations
    rounded to frames never exceed the prepared asset.
    """
    if track_duration_sec <= 0.2:
        raise ValueError("audio_track_too_short")
    if end_sec <= start_sec:
        return []
    total = end_sec - start_sec
    fade = max(0.0, loop_fade_sec)
    effective_duration = track_duration_sec
    if fps_num and fps_den and fps_num > 0 and fps_den > 0:
        fps = fps_num / fps_den
        usable_frames = math.floor(track_duration_sec * fps)
        effective_duration = max(0.2, usable_frames / fps)
    if not loop:
        return [(start_sec, start_sec + min(effective_duration, total), 0.0, 0.0)]
    if effective_duration >= total:
        return [(start_sec, end_sec, 0.0, 0.0)]
    segments: list[tuple[float, float, float, float]] = []
    cursor = start_sec
    index = 0
    while cursor < end_sec - 1e-9:
        segment_end = min(end_sec, cursor + effective_duration)
        segment_duration = segment_end - cursor
        effective_fade = min(fade, segment_duration)
        fade_in = effective_fade if index > 0 else 0.0
        fade_out = (
            effective_fade if segment_end < end_sec else 0.0
        )
        segments.append((cursor, segment_end, fade_in, fade_out))
        cursor = segment_end
        index += 1
    return segments


def build_playlist_music_segments(
    track_durations_sec: Sequence[float],
    total_start_sec: float,
    total_end_sec: float,
    *,
    crossfade_sec: float = 2.0,
    fps_num: int | None = None,
    fps_den: int | None = None,
) -> list[tuple[int, float, float, float, float]]:
    """Alternate >=2 tracks across a window with crossfade joints.

    Returns ``(track_index, seg_start, seg_end, fade_in, fade_out)``
    tuples: strictly sequential, non-overlapping; the joint between
    tracks gets ``crossfade_sec / 2`` fade-out + fade-in. Within a
    track span the audio loops at its (frame-floored) duration.
    """
    durations = [max(0.21, float(d)) for d in track_durations_sec]
    if not durations or total_end_sec <= total_start_sec:
        return []
    total = total_end_sec - total_start_sec
    span = total / len(durations)
    half_fade = max(0.0, float(crossfade_sec)) / 2.0
    segments: list[tuple[int, float, float, float, float]] = []
    for track_index, duration in enumerate(durations):
        span_start = total_start_sec + track_index * span
        span_end = total_end_sec if track_index == len(durations) - 1 else span_start + span
        effective = duration
        if fps_num and fps_den and fps_num > 0 and fps_den > 0:
            fps = fps_num / fps_den
            effective = max(0.2, math.floor(duration * fps) / fps)
        cursor = span_start
        while cursor < span_end - 1e-9:
            seg_end = min(span_end, cursor + effective)
            fade_in = half_fade if (
                track_index > 0 and cursor == span_start
            ) else 0.0
            fade_out = half_fade if (
                track_index < len(durations) - 1 and seg_end >= span_end
            ) else 0.0
            segments.append(
                (track_index, cursor, seg_end, fade_in, fade_out)
            )
            cursor = seg_end
    return segments
```

## File: vf-broll/src/vf_broll/models.py
```python
"""Pydantic contracts for vf-broll."""

from __future__ import annotations

from typing import Any, Literal

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    model_validator,
)

FitMode = Literal["auto", "cover", "blur_bg", "custom_bg"]
KenBurnsMotion = Literal[
    "zoom_in",
    "zoom_out",
    "pan_left",
    "pan_right",
    "tilt_up",
    "tilt_down",
    "diagonal_kb",
    "slide_in_right",
    "slide_in_bottom",
    "static",
]
BrollKind = Literal["video", "image"]
BrollProvider = Literal[
    "approved",
    "pexels",
    "pixabay",
    "unsplash",
    "coverr",
    "openverse",
    "wikimedia",
    "archive",
    "nasa",
    "local",
]


class BrollCandidate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    candidate_id: str = Field(min_length=1)
    kind: BrollKind
    provider: BrollProvider
    title: str = ""
    creator: str = ""
    license: str = "unknown"
    license_version: str = ""
    relevance_score: float = Field(default=0.0, ge=0.0, le=1.0)
    attribution_required: bool = False
    download_location: str = ""
    source_url: str = ""
    download_url: str = ""
    local_path: str = ""
    width: int = Field(default=0, ge=0)
    height: int = Field(default=0, ge=0)
    duration_sec: float = Field(default=0.0, ge=0.0)
    query: str = ""


class BrollSlotSuggestion(BaseModel):
    model_config = ConfigDict(extra="forbid")

    start_sec: float = Field(ge=0.0)
    end_sec: float = Field(gt=0.0)
    spoken_context: str = ""
    suggested_queries: list[str] = Field(
        default_factory=list,
        min_length=1,
        max_length=3,
    )
    recommended_kind: BrollKind = "video"
    suggested_motion: KenBurnsMotion = "zoom_in"
    score: float = 0.0
    signals: list[str] = Field(default_factory=list)
    anchor_word: str = ""
    anchor_word_sec: float = 0.0
    covered_text: str = ""
    transition: Literal["auto", "fade", "cut"] = "auto"

    @model_validator(mode="after")
    def _check_bounds(self) -> BrollSlotSuggestion:
        if self.end_sec <= self.start_sec:
            raise ValueError("slot_invalid_bounds")
        return self


class BrollPlacement(BaseModel):
    model_config = ConfigDict(extra="forbid")

    asset_id: str = Field(
        default="", pattern=r"^[a-zA-Z0-9_-]{0,64}$"
    )
    candidate_id: str = ""
    local_path: str = ""
    kind: BrollKind = "video"
    start_sec: float = Field(default=0.0, ge=0.0)
    end_sec: float = Field(default=0.0, ge=0.0)
    source_in_sec: float = Field(default=0.0, ge=0.0)
    motion: KenBurnsMotion = "zoom_in"
    zoom_factor: float = Field(default=1.06, ge=1.0, le=1.18)
    fade_in_sec: float = Field(default=0.20, ge=0.0, le=1.0)
    fade_out_sec: float = Field(default=0.20, ge=0.0, le=1.0)
    transition: Literal["auto", "fade", "cut"] = "auto"
    z_hint: int = Field(default=10, ge=1, le=35)
    approved: bool = True
    spoken_context: str = ""
    title: str = ""
    provider: str = "local"
    creator: str = ""
    license: str = "unknown"
    license_version: str = ""
    source_url: str = ""
    fit_mode: FitMode = "auto"
    background_image_path: str = ""
    anchor_word: str = ""
    anchor_word_sec: float | None = None
    covered_text: str = ""
    query: str = ""
    anchor_phrase: str = ""
    duration_sec: float | None = Field(default=None, gt=0.0)
    alternatives: list[dict[str, Any]] = Field(default_factory=list)

    @model_validator(mode="after")
    def _check_bounds(self) -> BrollPlacement:
        if self.anchor_phrase:
            # Bounds are resolved at apply time via locate_phrase;
            # explicit bounds, when given, must still be valid.
            if self.end_sec and self.end_sec <= self.start_sec:
                raise ValueError("placement_invalid_bounds")
        elif self.end_sec <= self.start_sec:
            raise ValueError("placement_invalid_bounds")
        if not self.local_path and not self.candidate_id:
            raise ValueError("missing_broll_local_path")
        return self


class BrollApplyResult(BaseModel):
    model_config = ConfigDict(extra="forbid")

    output_dir: str = ""
    kdenlive_path: str = ""
    manifest_path: str = ""
    review_html_path: str = ""
    job_state_path: str = ""
    placement_count: int = Field(default=0, ge=0)
    approved_count: int = Field(default=0, ge=0)
    warnings: list[str] = Field(default_factory=list)
    duplicate_sources: list[str] = Field(default_factory=list)
```

## File: vf-audio/src/vf_audio/providers.py
```python
"""Free music/SFX provider cascade with keyless fallbacks and WAV prep."""

from __future__ import annotations

import hashlib
import html
import json
import os
import re
import shutil
import time
import unicodedata
from collections.abc import Sequence
from pathlib import Path
from typing import Any
from urllib.parse import quote
from uuid import uuid4

import httpx
import numpy as np
from vf_core.approved_media import (
    ApprovedSourceMode,
    list_approved_media,
)
from vf_core.audio import normalize_loudness_2pass, read_wav_mono_float32
from vf_core.env import load_workspace_env
from vf_core.ffmpeg import (
    CoreMediaError,
    MediaProbe,
    find_ffmpeg,
    probe_media,
    run_ffmpeg_safe,
)
from vf_core.progress import compute_task_timeout
from vf_core.video_cache import (
    is_shared_cache_disabled,
    resolve_shared_media_pool,
)
from vf_core.workspace import SearchCache, resolve_shared_cache_dir

from .cues import SFX_TAXONOMY
from .models import AudioCandidate, AudioKind, AudioProvider

USER_AGENT = (
    "VFStudio/2.0 (https://github.com/ticosanjr/vf-studio; "
    "contact@bernardes.ai) httpx"
)
HTTP_TIMEOUT_SEC = 20.0
MAX_SFX_DURATION_SEC = 45.0
SFX_MAX_SOURCE_DURATION_SEC = 3.5
SFX_TRIM_FALLBACK_MAX_SEC = 12.0
_SFX_REJECT_TERMS = (
    "laser",
    "alien",
    "horror",
    "scream",
    "monster",
    "siren",
    "alarm",
    "explosion",
    "gun",
    "laugh",
    "voice",
    "speech",
    "pack",
    "collection",
    "compilation",
    "loop",
    "ambience",
    "music",
    "song",
    "melody",
)
SFX_TRIM_MAX_SEC = 2.5
MIN_MUSIC_DURATION_SEC = 10.0
RETRY_STATUS_CODES = frozenset({429, 500, 502, 503, 504})
RETRY_DELAYS = (0.4, 1.2)
_VOCAL_BLOCKLIST = frozenset(
    {
        "vocal",
        "vocals",
        "vocalist",
        "lyrics",
        "lyric",
        "singing",
        "singer",
        "choir",
        "rap",
        "spoken",
        "voice",
        "acapella",
    }
)
_SFX_WEATHER_BLOCKLIST = ("wind", "snow", "rain", "storm", "sonification")
_WHOOSH_SYNONYMS = {
    "whoosh": ("swoosh", "swish"),
    "swoosh": ("whoosh", "swish"),
    "swish": ("whoosh", "swoosh"),
}
_SFX_SPEECH_BLOCKLIST = (
    "lingua libre",
    "ll-q",
    "pronunciation",
    "pronounced",
    "spoken",
    "speech",
    "voice",
    "vocal",
    "saying",
    "en-us-",
    "en-uk-",
    "fr-",
    "pt-",
    "es-",
    "de-",
)
AUDIO_EXTENSIONS = {".mp3", ".ogg", ".wav", ".flac", ".m4a"}
OPENVERSE_AUDIO_API = "https://api.openverse.org/v1/audio/"
WIKIMEDIA_API = "https://commons.wikimedia.org/w/api.php"


def providers_status() -> dict[str, Any]:
    """Report optional API keys and keyless/local provider availability."""
    load_workspace_env()
    return {
        "freesound": {
            "configured": bool(os.environ.get("FREESOUND_API_KEY")),
            "requires_key": True,
        },
        "jamendo": {
            "configured": bool(os.environ.get("JAMENDO_CLIENT_ID")),
            "requires_key": True,
        },
        "openverse": {
            "configured": True,
            "requires_key": False,
        },
        "wikimedia": {
            "configured": True,
            "requires_key": False,
        },
        "local": {
            "configured": True,
            "requires_key": False,
        },
        "archive": {
            "configured": True,
            "requires_key": False,
        },
        "coverr": {
            "configured": bool(os.environ.get("COVERR_API_KEY")),
            "requires_key": True,
        },
    }


def _classify_license(
    raw: object,
    *,
    allow_attribution: bool,
) -> tuple[str, bool, bool] | None:
    text = " ".join(str(raw or "").upper().split())
    if not text:
        return None
    if text == "LOCAL_CURATED":
        return ("local_curated", True, False)
    if (
        "/ZERO/" in text
        or "PUBLICDOMAIN" in text
        or "PUBLIC DOMAIN" in text
    ):
        label = "Public Domain" if "PUBLIC DOMAIN" in text else "CC0"
        return (label, True, False)
    if "NC" in text or "ND" in text:
        return None
    slug_match = re.search(r"/LICENSES/([A-Z0-9-]+)", text)
    if slug_match:
        slug = slug_match.group(1)
        if slug in {"BY", "BY-SA"}:
            if allow_attribution:
                return (f"CC-{slug}", True, True)
            return None
    if (
        text in {"CC0", "PDM"}
        or text.startswith("PUBLIC DOMAIN")
        or "CC0" in text
        or "CREATIVE COMMONS 0" in text
        or "CREATIVE COMMONS ZERO" in text
        or "CC PDM" in text
    ):
        label = "Public Domain" if "PUBLIC DOMAIN" in text else "CC0"
        return (label, True, False)
    if (
        "CC-BY-SA" in text
        or "CC BY-SA" in text
        or text == "BY-SA"
    ):
        if allow_attribution:
            return ("CC-BY-SA", True, True)
        return None
    if (
        "CC-BY" in text
        or "CC BY" in text
        or text == "BY"
    ):
        if allow_attribution:
            return ("CC-BY", True, True)
        return None
    return None


def _duration_acceptable(kind: AudioKind, duration_sec: float) -> bool:
    if kind == "music":
        return duration_sec >= MIN_MUSIC_DURATION_SEC
    if duration_sec <= 0:
        return True
    return duration_sec <= MAX_SFX_DURATION_SEC


def _is_speech_blocked(
    *fields: str,
) -> bool:
    folded = " ".join(str(field or "") for field in fields).casefold()
    if not folded.strip():
        return False
    return any(term in folded for term in _SFX_SPEECH_BLOCKLIST)


def _is_rejected_sfx(*fields: str) -> bool:
    folded = " ".join(str(field or "") for field in fields).casefold()
    if not folded.strip():
        return False
    return any(term in folded for term in _SFX_REJECT_TERMS)


def _online_candidate(
    *,
    candidate_id: str,
    kind: AudioKind,
    provider: AudioProvider,
    title: str,
    raw_license: object,
    source_url: str,
    download_url: str,
    duration_sec: float,
    sample_rate: int,
    channels: int,
    query: str,
    allow_attribution: bool,
    creator: str = "",
    license_version: str = "",
) -> AudioCandidate | None:
    classified = _classify_license(
        raw_license,
        allow_attribution=allow_attribution,
    )
    if classified is None:
        return None
    if not _duration_acceptable(kind, duration_sec):
        return None
    if kind == "sfx" and _is_speech_blocked(
        title,
        source_url,
        download_url,
        creator,
    ):
        return None
    license_label, license_safe, attribution = classified
    return AudioCandidate(
        candidate_id=candidate_id,
        kind=kind,
        provider=provider,
        title=title,
        creator=creator,
        license=license_label,
        license_version=license_version,
        license_safe=license_safe,
        attribution_required=attribution,
        source_url=_clean_source_url(source_url),
        download_url=download_url,
        duration_sec=max(0.0, duration_sec),
        sample_rate=max(0, sample_rate),
        channels=max(0, channels),
        query=query,
    )


def _build_client(
    transport: httpx.BaseTransport | None = None,
) -> httpx.Client:
    return httpx.Client(
        headers={
            "User-Agent": USER_AGENT,
            "Api-User-Agent": USER_AGENT,
        },
        timeout=HTTP_TIMEOUT_SEC,
        follow_redirects=True,
        transport=transport,
    )


def _request_with_retry(
    client: httpx.Client,
    url: str,
    *,
    params: dict[str, Any] | None = None,
    headers: dict[str, str] | None = None,
    retry_delays: Sequence[float] | None = None,
    timeout: float | None = None,
) -> httpx.Response:
    delays = list(RETRY_DELAYS if retry_delays is None else retry_delays)
    while True:
        try:
            request_kwargs: dict[str, Any] = {
                "params": params,
                "headers": headers,
            }
            if timeout is not None:
                request_kwargs["timeout"] = timeout
            response = client.get(url, **request_kwargs)
        except httpx.TimeoutException:
            if not delays:
                raise
            time.sleep(delays.pop(0))
            continue
        if response.status_code in RETRY_STATUS_CODES and delays:
            time.sleep(delays.pop(0))
            continue
        return response


def _get_json(
    client: httpx.Client,
    url: str,
    *,
    params: dict[str, Any] | None = None,
    headers: dict[str, str] | None = None,
    retry_delays: Sequence[float] | None = None,
) -> Any:
    response = _request_with_retry(
        client,
        url,
        params=params,
        headers=headers,
        retry_delays=retry_delays,
    )
    response.raise_for_status()
    return response.json()


def _clean_source_url(value: object) -> str:
    text = str(value or "").strip()
    if not text or "..." in text:
        return ""
    if any(character.isspace() for character in text):
        return ""
    if not text.startswith(("http://", "https://")):
        return ""
    return text


def _license_version_from_text(raw: object) -> str:
    match = re.search(r"(\d+\.\d+)", str(raw or ""))
    return match.group(1) if match else ""


def _clean_creator(raw: object) -> str:
    if isinstance(raw, (list, tuple)):
        raw = ", ".join(str(item) for item in raw if str(item).strip())
    text = re.sub(r"<[^>]+>", " ", str(raw or ""))
    text = " ".join(html.unescape(text).split())
    return text or "Unknown"


def _is_vocal_title(title: str) -> bool:
    folded = unicodedata.normalize("NFKD", title.casefold())
    folded = "".join(
        character
        for character in folded
        if not unicodedata.combining(character)
    )
    tokens = set(re.findall(r"[a-z0-9]+", folded))
    if tokens & _VOCAL_BLOCKLIST:
        return True
    return any(
        phrase in folded
        for phrase in ("hip hop vocal", "feat.", "ft.", "feat ", "ft ")
    )


def _safe_stem(value: str) -> str:
    stem = re.sub(r"[^a-zA-Z0-9_-]+", "-", value).strip("-_")
    return (stem or "audio")[:60]


def _freesound_candidates(
    client: httpx.Client,
    query: str,
    kind: AudioKind,
    limit: int,
    *,
    allow_attribution: bool,
) -> list[AudioCandidate]:
    key = os.environ.get("FREESOUND_API_KEY", "")
    if not key:
        return []
    payload = _get_json(
        client,
        "https://freesound.org/apiv2/search/text/",
        params={
            "query": query,
            "token": key,
            "page_size": max(1, limit),
            "fields": "id,name,duration,license,previews,url,username",
        },
    )
    candidates: list[AudioCandidate] = []
    for item in (payload.get("results") or [])[:limit]:
        previews = item.get("previews") or {}
        download_url = previews.get("preview-hq-mp3")
        if not download_url:
            continue
        candidate = _online_candidate(
            candidate_id=f"freesound-{item.get('id')}",
            kind=kind,
            provider="freesound",
            title=str(item.get("name") or query),
            raw_license=item.get("license"),
            source_url=str(item.get("url") or ""),
            download_url=str(download_url),
            duration_sec=float(item.get("duration") or 0.0),
            sample_rate=0,
            channels=0,
            query=query,
            allow_attribution=allow_attribution,
            creator=_clean_creator(item.get("username")),
            license_version=_license_version_from_text(
                item.get("license")
            ),
        )
        if candidate is not None:
            candidates.append(candidate)
    return candidates


def _jamendo_candidates(
    client: httpx.Client,
    query: str,
    kind: AudioKind,
    limit: int,
    *,
    allow_attribution: bool,
) -> list[AudioCandidate]:
    client_id = os.environ.get("JAMENDO_CLIENT_ID", "")
    if not client_id:
        return []
    payload = _get_json(
        client,
        "https://api.jamendo.com/v3.0/tracks/",
        params={
            "client_id": client_id,
            "format": "json",
            "limit": max(1, limit),
            "search": query,
            "audioformat": "mp32",
        },
    )
    candidates: list[AudioCandidate] = []
    for item in (payload.get("results") or [])[:limit]:
        allowed = item.get("audiodownload_allowed")
        if allowed in {True, "true", "1"} and item.get("audiodownload"):
            download_url = str(item["audiodownload"])
        else:
            download_url = str(item.get("audio") or "")
        if not download_url:
            continue
        raw_license = (
            item.get("license")
            or item.get("license_ccurl")
            or item.get("license_cc_url")
            or ""
        )
        candidate = _online_candidate(
            candidate_id=f"jamendo-{item.get('id')}",
            kind=kind,
            provider="jamendo",
            title=str(item.get("name") or query),
            raw_license=raw_license,
            source_url=str(item.get("shareurl") or item.get("url") or ""),
            download_url=download_url,
            duration_sec=float(item.get("duration") or 0.0),
            sample_rate=0,
            channels=0,
            query=query,
            allow_attribution=allow_attribution,
            creator=_clean_creator(
                item.get("artist_displayname")
                or item.get("artist_name")
            ),
            license_version=_license_version_from_text(raw_license),
        )
        if candidate is not None:
            candidates.append(candidate)
    return candidates


def _openverse_candidates(
    client: httpx.Client,
    query: str,
    kind: AudioKind,
    limit: int,
    *,
    allow_attribution: bool,
) -> list[AudioCandidate]:
    payload = _get_json(
        client,
        OPENVERSE_AUDIO_API,
        params={"q": query, "page_size": max(1, limit)},
    )
    candidates: list[AudioCandidate] = []
    for item in (payload.get("results") or [])[:limit]:
        download_url = item.get("url")
        if not download_url:
            continue
        candidate = _online_candidate(
            candidate_id=f"openverse-{item.get('id')}",
            kind=kind,
            provider="openverse",
            title=str(item.get("title") or query),
            raw_license=item.get("license"),
            source_url=str(item.get("foreign_landing_url") or ""),
            download_url=str(download_url),
            duration_sec=float(item.get("duration") or 0.0),
            sample_rate=int(item.get("sample_rate") or 0),
            channels=int(item.get("channels") or 0),
            query=query,
            allow_attribution=allow_attribution,
            creator=_clean_creator(item.get("creator")),
            license_version=str(
                item.get("license_version")
                or _license_version_from_text(item.get("license"))
                or ""
            ),
        )
        if candidate is not None:
            candidates.append(candidate)
    return candidates


def _wikimedia_candidates(
    client: httpx.Client,
    query: str,
    kind: AudioKind,
    limit: int,
    *,
    allow_attribution: bool,
) -> list[AudioCandidate]:
    payload = _get_json(
        client,
        WIKIMEDIA_API,
        params={
            "action": "query",
            "format": "json",
            "generator": "search",
            "gsrnamespace": 6,
            "gsrsearch": f"{query} filetype:audio",
            "gsrlimit": max(1, limit),
            "prop": "imageinfo",
            "iiprop": "url|size|mime|extmetadata",
            "iilimit": 1,
        },
    )
    pages = (payload.get("query") or {}).get("pages") or {}
    candidates: list[AudioCandidate] = []
    for page in pages.values():
        infos = page.get("imageinfo") or []
        if not infos:
            continue
        info = infos[0]
        mime = str(info.get("mime") or "")
        download_url = info.get("url")
        if not mime.startswith("audio/") or not download_url:
            continue
        metadata = info.get("extmetadata") or {}
        raw_license = (
            metadata.get("LicenseShortName") or {}
        ).get("value")
        candidate = _online_candidate(
            candidate_id=f"wikimedia-{page.get('pageid')}",
            kind=kind,
            provider="wikimedia",
            title=str(page.get("title") or query),
            raw_license=raw_license,
            source_url=str(info.get("descriptionurl") or ""),
            download_url=str(download_url),
            duration_sec=float(info.get("duration") or 0.0),
            sample_rate=0,
            channels=0,
            query=query,
            allow_attribution=allow_attribution,
            creator=_clean_creator(
                (metadata.get("Artist") or {}).get("value")
                or (metadata.get("Credit") or {}).get("value")
            ),
            license_version=_license_version_from_text(raw_license),
        )
        if candidate is not None:
            candidates.append(candidate)
    return candidates


def _parse_ia_duration(raw: object) -> float:
    if isinstance(raw, bool) or raw is None:
        return 0.0
    if isinstance(raw, (int, float)):
        return float(raw)
    text = str(raw).strip()
    if not text:
        return 0.0
    if ":" in text:
        total = 0.0
        for part in text.split(":"):
            try:
                total = total * 60.0 + float(part)
            except ValueError:
                return 0.0
        return total
    try:
        return float(text)
    except ValueError:
        return 0.0


def _archive_candidates(
    client: httpx.Client,
    query: str,
    kind: AudioKind,
    limit: int,
    *,
    allow_attribution: bool,
) -> list[AudioCandidate]:
    payload = _get_json(
        client,
        "https://archive.org/advancedsearch.php",
        params={
            "q": f"{query} AND mediatype:audio",
            "fl[]": ["identifier", "title", "license", "duration"],
            "rows": max(1, limit),
            "page": "1",
            "output": "json",
        },
    )
    docs = ((payload.get("response") or {}).get("docs") or [])[:limit]
    candidates: list[AudioCandidate] = []
    for doc in docs:
        identifier = str(doc.get("identifier") or "")
        if not identifier:
            continue
        metadata_payload = _get_json(
            client,
            f"https://archive.org/metadata/{quote(identifier, safe='')}",
        )
        metadata = metadata_payload.get("metadata") or {}
        files = metadata_payload.get("files") or []
        audio_files = [
            entry
            for entry in files
            if str(entry.get("name") or "")
            .lower()
            .rsplit(".", 1)[-1]
            in {"mp3", "ogg", "wav", "flac", "m4a"}
        ]
        if not audio_files:
            continue

        def _size(entry: dict[str, Any]) -> int:
            try:
                return int(entry.get("size") or 0)
            except (TypeError, ValueError):
                return 0

        mp3_files = [
            entry
            for entry in audio_files
            if str(entry.get("name") or "").lower().endswith(".mp3")
        ]
        pool = mp3_files or audio_files
        chosen = max(pool, key=_size)
        filename = str(chosen.get("name") or "")
        if not filename:
            continue
        download_url = (
            "https://archive.org/download/"
            f"{quote(identifier, safe='')}/{quote(filename, safe='')}"
        )
        raw_license = (
            metadata.get("license") or doc.get("license") or ""
        )
        duration_sec = _parse_ia_duration(
            metadata.get("duration") or doc.get("duration")
        )
        candidate = _online_candidate(
            candidate_id=f"archive-{identifier}",
            kind=kind,
            provider="archive",
            title=str(
                metadata.get("title") or doc.get("title") or query
            ),
            raw_license=raw_license,
            creator=_clean_creator(
                metadata.get("creator") or doc.get("creator")
            ),
            license_version=_license_version_from_text(raw_license),
            source_url=(
                f"https://archive.org/details/{quote(identifier, safe='')}"
            ),
            download_url=download_url,
            duration_sec=duration_sec,
            sample_rate=0,
            channels=0,
            query=query,
            allow_attribution=allow_attribution,
        )
        if candidate is not None:
            candidates.append(candidate)
    return candidates


def _local_candidates(
    query: str,
    kind: AudioKind,
    limit: int,
    local_audio_dir: Path | str | None,
) -> list[AudioCandidate]:
    if not local_audio_dir:
        return []
    root = Path(local_audio_dir).expanduser()
    if not root.is_dir():
        return []
    collected: list[AudioCandidate] = []
    for path in sorted(root.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in AUDIO_EXTENSIONS:
            continue
        parent_name = path.parent.name.casefold()
        if parent_name in {"music", "sfx"} and parent_name != kind:
            continue
        try:
            probe = probe_media(path)
        except CoreMediaError:
            continue
        if not probe.has_audio or probe.duration_sec <= 0:
            continue
        if not _duration_acceptable(kind, probe.duration_sec):
            continue
        if kind == "sfx" and _is_speech_blocked(
            path.name,
            str(path),
        ):
            continue
        collected.append(
            AudioCandidate(
                candidate_id=_safe_stem(f"local-{path.stem}"),
                kind=kind,
                provider="local",
                title=path.stem,
                license="local_curated",
                license_safe=True,
                attribution_required=False,
                source_url=str(path.resolve()),
                download_url=str(path.resolve()),
                local_path=str(path.resolve()),
                duration_sec=probe.duration_sec,
                sample_rate=probe.sample_rate,
                channels=probe.channels,
                query=query,
            )
        )
    tokens = [
        token.casefold()
        for token in re.findall(r"[A-Za-zÀ-ÿ0-9]+", query)
        if len(token) >= 2 or token.isdigit()
    ]
    matching = [
        candidate
        for candidate in collected
        if any(
            token in Path(candidate.local_path).stem.casefold()
            for token in tokens
        )
    ]
    pool = matching if matching else collected
    return pool[:limit]


def _convert_to_wav(
    source: Path,
    dest: Path,
    *,
    timeout: float = 180.0,
) -> None:
    ffmpeg = find_ffmpeg()
    run_ffmpeg_safe(
        [
            ffmpeg,
            "-y",
            "-i",
            str(source),
            "-vn",
            "-ac",
            "2",
            "-ar",
            "48000",
            "-c:a",
            "pcm_s16le",
            str(dest),
        ],
        timeout=float(timeout),
        stage="vf_audio_prepare_wav",
    )


def _first_burst_onset_sec(
    audio: np.ndarray,
    sample_rate: int,
) -> float | None:
    """First 10 ms frame ≥ noise floor (10th pct) + 12 dB, in seconds."""
    if audio.size == 0 or sample_rate <= 0:
        return None
    frame = max(1, int(round(sample_rate * 0.010)))
    usable = (audio.size // frame) * frame
    if usable <= 0:
        return None
    frames = audio[:usable].astype(np.float64).reshape(-1, frame)
    rms = np.sqrt(np.mean(frames * frames, axis=1))
    db = np.maximum(20.0 * np.log10(np.maximum(rms, 1e-9)), -80.0)
    floor_db = float(np.percentile(db, 10))
    hits = np.flatnonzero(db >= floor_db + 12.0)
    if hits.size == 0:
        return None
    return float(hits[0]) * frame / float(sample_rate)


def _trim_sfx_burst(
    source_wav: Path,
    dest_wav: Path,
    *,
    trim_sfx_max_sec: float = SFX_TRIM_MAX_SEC,
    timeout: float = 120.0,
) -> None:
    """Cut the first burst ([onset−0,05, onset+trim]) with 0,08 s fade-out."""
    audio, sample_rate = read_wav_mono_float32(source_wav)
    onset = _first_burst_onset_sec(audio, sample_rate)
    if onset is None:
        raise ValueError("sfx_pure_silence")
    start_sec = max(0.0, onset - 0.05)
    end_sec = onset + float(trim_sfx_max_sec)
    duration_sec = max(0.05, end_sec - start_sec)
    fade_start = max(0.0, duration_sec - 0.08)
    ffmpeg = find_ffmpeg()
    run_ffmpeg_safe(
        [
            ffmpeg,
            "-y",
            "-ss",
            f"{start_sec:.6f}",
            "-i",
            str(source_wav),
            "-t",
            f"{duration_sec:.6f}",
            "-vn",
            "-af",
            f"afade=t=out:st={fade_start:.6f}:d=0.080000",
            "-ac",
            "2",
            "-ar",
            "48000",
            "-c:a",
            "pcm_s16le",
            str(dest_wav),
        ],
        timeout=float(timeout),
        stage="vf_audio_sfx_trim",
    )


def prepare_audio_wav(
    source_path: Path,
    dest_wav_path: Path,
    *,
    target_lufs: float | None = None,
    kind: AudioKind | None = None,
    trim_sfx_max_sec: float = SFX_TRIM_MAX_SEC,
    timeout_sec: float | None = None,
) -> tuple[Path, MediaProbe]:
    """Convert valid audio to atomic PCM16 48 kHz stereo WAV.

    Long SFX (15–45 s) with ``kind="sfx"`` are trimmed to the first
    RMS burst (≤ ``trim_sfx_max_sec``); pure-silence SFX are rejected.
    """
    source = Path(source_path).expanduser()
    if not source.is_file():
        raise FileNotFoundError("audio_asset_missing")
    dest = Path(dest_wav_path).expanduser()
    if dest.suffix.lower() != ".wav":
        dest = dest.with_suffix(".wav")
    dest.parent.mkdir(parents=True, exist_ok=True)
    if timeout_sec is None:
        try:
            source_duration = float(probe_media(source).duration_sec)
        except CoreMediaError:
            source_duration = 60.0
        timeout_sec = compute_task_timeout(
            source_duration,
            base_sec=120.0,
            per_unit_sec=1.0,
            max_sec=600.0,
        )
    temporary = dest.with_name(
        f"{dest.stem}.tmp.{uuid4().hex}.wav"
    )
    try:
        if target_lufs is not None:
            intermediate = dest.with_name(
                f"{dest.stem}.norm.{uuid4().hex}.wav"
            )
            try:
                normalize_loudness_2pass(
                    source,
                    intermediate,
                    target_lufs=float(target_lufs),
                    true_peak_dbtp=-1.5,
                    sample_rate=48000,
                )
                _convert_to_wav(
                    intermediate,
                    temporary,
                    timeout=float(timeout_sec),
                )
            finally:
                intermediate.unlink(missing_ok=True)
        else:
            _convert_to_wav(
                source,
                temporary,
                timeout=float(timeout_sec),
            )
        probe = probe_media(temporary)
        if not probe.has_audio or probe.duration_sec <= 0:
            raise ValueError("invalid_audio_asset")
        if (
            kind == "sfx"
            and 15.0 < probe.duration_sec <= MAX_SFX_DURATION_SEC
        ):
            trimmed = dest.with_name(
                f"{dest.stem}.trim.{uuid4().hex}.wav"
            )
            try:
                _trim_sfx_burst(
                    temporary,
                    trimmed,
                    trim_sfx_max_sec=float(trim_sfx_max_sec),
                    timeout=float(timeout_sec),
                )
                trimmed.replace(temporary)
            finally:
                trimmed.unlink(missing_ok=True)
        temporary.replace(dest)
        return dest.resolve(), probe_media(dest)
    except CoreMediaError as exc:
        raise ValueError("invalid_audio_asset") from exc
    finally:
        temporary.unlink(missing_ok=True)


def _audio_suffix(url: str) -> str:
    suffix = Path(url.split("?", 1)[0]).suffix.lower()
    return suffix if suffix in AUDIO_EXTENSIONS else ".mp3"


def _shared_downloads_dir(
    output_dir: Path,
    shared_cache_dir: str | Path | None,
) -> Path | None:
    """Shared downloads dir when a shared cache is active."""
    if shared_cache_dir is None and not os.environ.get(
        "VF_STUDIO_CACHE_DIR", ""
    ).strip():
        if is_shared_cache_disabled():
            return None
        return resolve_shared_media_pool("audio")
    return (
        resolve_shared_cache_dir(output_dir, shared_cache_dir)
        / "downloads"
    )


def _cached_download(
    downloads_dir: Path | None,
    safe_id: str,
) -> Path | None:
    """First non-empty cached download for ``safe_id``, if any."""
    if downloads_dir is None or not downloads_dir.is_dir():
        return None
    for candidate in sorted(downloads_dir.glob(f"{safe_id}.*")):
        try:
            if candidate.is_file() and candidate.stat().st_size > 0:
                return candidate
        except OSError:
            continue
    return None


def _store_in_download_cache(
    downloads_dir: Path | None,
    safe_id: str,
    prepared_wav: Path,
) -> None:
    if downloads_dir is None:
        return
    downloads_dir.mkdir(parents=True, exist_ok=True)
    dest = downloads_dir / f"{safe_id}.wav"
    temporary = downloads_dir / f".{safe_id}.{uuid4().hex}.tmp"
    try:
        shutil.copyfile(prepared_wav, temporary)
        os.replace(temporary, dest)
    finally:
        temporary.unlink(missing_ok=True)

def _download_prepared(
    candidate: AudioCandidate,
    output_dir: Path,
    client: httpx.Client,
    *,
    downloads_dir: Path | None = None,
) -> AudioCandidate:
    pool_dir = Path(output_dir) / "audio_pool"
    pool_dir.mkdir(parents=True, exist_ok=True)
    stem = _safe_stem(candidate.candidate_id)
    dest = pool_dir / f"{stem}.wav"
    cached = _cached_download(downloads_dir, stem)
    if cached is not None:
        try:
            shutil.copyfile(cached, dest)
            probe = probe_media(dest)
        except (OSError, CoreMediaError):
            dest.unlink(missing_ok=True)
        else:
            if (
                candidate.kind == "sfx"
                and probe.duration_sec > MAX_SFX_DURATION_SEC
            ):
                dest.unlink(missing_ok=True)
            elif (
                candidate.kind == "music"
                and probe.duration_sec < MIN_MUSIC_DURATION_SEC
            ):
                dest.unlink(missing_ok=True)
            else:
                return candidate.model_copy(
                    update={
                        "local_path": str(dest.resolve()),
                        "duration_sec": probe.duration_sec,
                        "sample_rate": probe.sample_rate,
                        "channels": probe.channels,
                    }
                )
    raw_temp = pool_dir / (
        f".{stem}.tmp.{uuid4().hex}{_audio_suffix(candidate.download_url)}"
    )
    download_timeout = compute_task_timeout(
        1,
        base_sec=30.0,
        per_unit_sec=30.0,
        max_sec=120.0,
    )
    try:
        response = _request_with_retry(
            client,
            candidate.download_url,
            timeout=download_timeout,
        )
        response.raise_for_status()
        raw_temp.write_bytes(response.content)
        _prepared, probe = prepare_audio_wav(
            raw_temp,
            dest,
            kind=candidate.kind,
        )
        if (
            candidate.kind == "music"
            and probe.duration_sec < MIN_MUSIC_DURATION_SEC
        ):
            raise ValueError("asset_below_min_duration")
        if (
            candidate.kind == "sfx"
            and probe.duration_sec > MAX_SFX_DURATION_SEC
        ):
            raise ValueError("asset_above_max_duration")
        validated = candidate.model_copy(
            update={
                "local_path": str(dest.resolve()),
                "duration_sec": probe.duration_sec,
                "sample_rate": probe.sample_rate,
                "channels": probe.channels,
            }
        )
        _store_in_download_cache(downloads_dir, stem, dest)
        return validated
    except Exception:
        dest.unlink(missing_ok=True)
        raise
    finally:
        raw_temp.unlink(missing_ok=True)


_VOCAL_TERMS = _VOCAL_BLOCKLIST


_COVERR_MUSIC_UNAVAILABLE = False


def _set_coverr_music_unavailable() -> None:
    global _COVERR_MUSIC_UNAVAILABLE
    _COVERR_MUSIC_UNAVAILABLE = True


def _coverr_music_candidates(
    client: httpx.Client,
    query: str,
    limit: int,
    *,
    allow_attribution: bool,
    allow_vocals: bool = False,
) -> list[AudioCandidate]:
    key = os.environ.get("COVERR_API_KEY", "")
    if not key:
        return []
    payload = _get_json(
        client,
        "https://coverr.co/api/music",
        params={"query": query, "page_size": max(1, limit)},
        headers={"Authorization": f"Bearer {key}"},
    )
    if isinstance(payload, list):
        items = payload
    elif isinstance(payload, dict):
        items = (
            payload.get("music")
            or payload.get("tracks")
            or payload.get("results")
            or payload.get("hits")
            or []
        )
    else:
        items = []
    candidates: list[AudioCandidate] = []
    for item in list(items)[:limit]:
        if not isinstance(item, dict):
            continue
        title = str(item.get("title") or item.get("name") or query)
        tags = item.get("tags") or []
        tag_text = (
            " ".join(str(tag) for tag in tags)
            if isinstance(tags, list)
            else str(tags)
        )
        description = str(item.get("description") or "")
        if not allow_vocals and _is_vocal_title(
            f"{title} {tag_text} {description}"
        ):
            continue
        download_url = ""
        for field in (
            "download_url",
            "audio_url",
            "mp3_url",
            "file_url",
            "url",
        ):
            value = item.get(field)
            if isinstance(value, str) and value.startswith(
                ("http://", "https://")
            ):
                download_url = value
                break
        if not download_url:
            continue
        creator_raw = (
            item.get("creator")
            or item.get("author")
            or (item.get("user") or {}).get("name")
            if isinstance(item.get("user"), dict)
            else item.get("creator") or item.get("author")
        )
        raw_license = item.get("license") or "CC0"
        candidate = _online_candidate(
            candidate_id=f"coverr-{item.get('id')}",
            kind="music",
            provider="coverr",
            title=title,
            raw_license=raw_license,
            source_url=str(
                item.get("page_url") or item.get("url") or ""
            ),
            download_url=download_url,
            duration_sec=_parse_ia_duration(item.get("duration")),
            sample_rate=0,
            channels=0,
            query=query,
            allow_attribution=allow_attribution,
            creator=_clean_creator(creator_raw or "Coverr"),
            license_version=_license_version_from_text(raw_license),
        )
        if candidate is None:
            continue
        candidates.append(
            candidate.model_copy(
                update={
                    "license": "Coverr",
                    "attribution_required": True,
                }
            )
        )
    return candidates


def _provider_order(
    kind: AudioKind,
    providers: Sequence[str] | None,
    *,
    prefer_local: bool,
) -> list[str]:
    if kind == "sfx":
        default = [
            "local",
            "freesound",
            "openverse",
            "wikimedia",
            "archive",
        ]
        if not prefer_local:
            default = [
                "freesound",
                "openverse",
                "wikimedia",
                "archive",
                "local",
            ]
    else:
        default = [
            "freesound",
            "jamendo",
            "coverr",
            "openverse",
            "wikimedia",
            "archive",
            "local",
        ]
        if prefer_local:
            default = ["local", *default]
    if providers is None:
        return default
    ordered: list[str] = []
    for name in providers:
        if name in default and name not in ordered:
            ordered.append(name)
    return ordered


def _persist_audio_catalog(
    output_dir: Path,
    candidates: Sequence[AudioCandidate],
) -> None:
    catalog_path = Path(output_dir) / "audio_catalog.json"
    catalog: dict[str, Any] = {}
    if catalog_path.is_file():
        try:
            existing = json.loads(
                catalog_path.read_text(encoding="utf-8-sig")
            )
        except (OSError, ValueError):
            existing = None
        if isinstance(existing, dict):
            catalog = existing
    for candidate in candidates:
        catalog[candidate.candidate_id] = {
            "candidate_id": candidate.candidate_id,
            "local_path": candidate.local_path,
            "kind": candidate.kind,
            "provider": candidate.provider,
            "title": candidate.title,
            "creator": candidate.creator,
            "license": candidate.license,
            "license_version": candidate.license_version,
            "license_safe": candidate.license_safe,
            "attribution_required": candidate.attribution_required,
            "source_url": candidate.source_url,
            "download_url": candidate.download_url,
            "duration_sec": candidate.duration_sec,
            "needs_peak_trim": bool(
                candidate.kind == "sfx"
                and candidate.duration_sec > SFX_MAX_SOURCE_DURATION_SEC
            ),
            "sample_rate": candidate.sample_rate,
            "channels": candidate.channels,
        }
    if not catalog:
        return
    catalog_path.parent.mkdir(parents=True, exist_ok=True)
    temporary = catalog_path.with_name(
        f".{catalog_path.name}.tmp.{uuid4().hex}"
    )
    try:
        temporary.write_text(
            json.dumps(catalog, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        temporary.replace(catalog_path)
    finally:
        temporary.unlink(missing_ok=True)


def _norm(value: str) -> str:
    return value.casefold()


def cleanup_unused_audio_pool(output_dir: Path) -> dict[str, Any]:
    """Delete ``audio_pool/`` files not referenced by the audio manifest.

    Fails closed when ``manifests/audio.json`` is missing. The pool
    catalog JSON is never removed.
    """
    output = Path(output_dir)
    manifest_path = next(
        (
            candidate
            for candidate in (
                output / "_dados" / "manifests" / "audio.json",
                output / "manifests" / "audio.json",
            )
            if candidate.is_file()
        ),
        output / "manifests" / "audio.json",
    )
    if not manifest_path.is_file():
        raise FileNotFoundError("audio_manifest_missing")
    payload = json.loads(manifest_path.read_text(encoding="utf-8-sig"))
    referenced_paths: set[str] = set()
    referenced_names: set[str] = set()

    def _add_reference(raw: object) -> None:
        if not isinstance(raw, str) or not raw:
            return
        resolved = Path(raw).expanduser()
        if not resolved.is_absolute():
            resolved = output / resolved
        referenced_paths.add(str(resolved.resolve()))
        referenced_names.add(Path(raw).name)

    assets = payload.get("assets") if isinstance(payload, dict) else None
    if isinstance(assets, list):
        for asset in assets:
            if isinstance(asset, dict):
                _add_reference(asset.get("path"))
    from vf_core.workspace import collect_referenced_media_paths

    _shared_paths, _shared_names = collect_referenced_media_paths(
        output
    )
    referenced_paths |= {_norm(p) for p in _shared_paths}
    referenced_names |= {_norm(n) for n in _shared_names}
    meta = payload.get("meta") if isinstance(payload, dict) else None
    if isinstance(meta, dict):
        _add_reference(meta.get("dialogue_wav_path"))
    pool_dir = output / "audio_pool"
    removed: list[str] = []
    _pool_dirs = [pool_dir, output / "_dados" / "assets" / "audio"]
    for _pool in _pool_dirs:
          if not _pool.is_dir():
            continue
          for candidate in sorted(_pool.iterdir()):
                if not candidate.is_file():
                    continue
                if candidate.name == "audio_catalog.json":
                    continue
                if _norm(str(candidate.resolve())) in referenced_paths:
                    continue
                if _norm(candidate.name) in referenced_names:
                    continue
                candidate.unlink()
                removed.append(candidate.name)
    return {
        "ok": True,
        "pool_dir": str(pool_dir.resolve()),
        "removed": removed,
        "removed_count": len(removed),
        "retention_reason": (
            "pool_originals_removed_processed_assets_kept"
        ),
    }


def _approved_audio_candidates(
    query: str,
    kind: AudioKind,
    limit: int,
    *,
    approved_dir: str | Path | None,
    search_from: Path,
) -> list[AudioCandidate]:
    """Ranked candidates from the approved-media folder."""
    files = list_approved_media(
        kind,
        explicit_dir=approved_dir,
        search_from=search_from,
    )
    tokens = [
        token.casefold()
        for token in re.findall(r"[A-Za-zÀ-ÿ0-9]+", query)
        if len(token) >= 2 or token.isdigit()
    ]

    def _score(path: Path) -> int:
        haystack = f"{path.parent.name} {path.stem}".casefold()
        return sum(1 for token in tokens if token in haystack)

    ranked = sorted(files, key=lambda p: (-_score(p), str(p)))
    candidates: list[AudioCandidate] = []
    for path in ranked:
        if len(candidates) >= limit:
            break
        try:
            probe = probe_media(path)
        except CoreMediaError:
            continue
        if not probe.has_audio or probe.duration_sec <= 0:
            continue
        if kind == "sfx" and _is_speech_blocked(
            path.name, str(path)
        ):
            continue
        suffix_hash = hashlib.sha1(
            str(path.resolve()).encode("utf-8")
        ).hexdigest()[:6]
        candidates.append(
            AudioCandidate(
                candidate_id=_safe_stem(
                    f"approved-{path.stem}-{suffix_hash}"
                ),
                kind=kind,
                provider="approved",
                title=path.stem,
                creator="Unknown",
                license="local_curated",
                license_safe=True,
                attribution_required=False,
                source_url=str(path.resolve()),
                download_url=str(path.resolve()),
                local_path=str(path.resolve()),
                duration_sec=probe.duration_sec,
                sample_rate=probe.sample_rate,
                channels=probe.channels,
                query=query,
            )
        )
    return candidates


def search_audio(
    query: str,
    output_dir: Path,
    *,
    kind: AudioKind = "music",
    limit: int = 5,
    local_audio_dir: Path | str | None = None,
    prefer_local: bool = True,
    allow_attribution: bool = False,
    providers: Sequence[str] | None = None,
    transport: httpx.BaseTransport | None = None,
    allow_vocals: bool = False,
    use_cache: bool = True,
    min_duration_sec: float | None = None,
    max_duration_sec: float | None = None,
    shared_cache_dir: str | Path | None = None,
    source_mode: ApprovedSourceMode = "auto",
    approved_dir: str | Path | None = None,
) -> tuple[list[AudioCandidate], list[str]]:
    """Cascade free providers, download valid audio and return warnings."""
    load_workspace_env()
    query = query.strip()
    if not query:
        raise ValueError("missing_audio_query")
    if kind not in {"music", "sfx"}:
        raise ValueError("invalid_kind")
    if limit <= 0:
        return [], []
    resolved_min_duration = (
        float(min_duration_sec)
        if min_duration_sec is not None
        else (60.0 if kind == "music" else 0.0)
    )
    sfx_max_duration = (
        float(max_duration_sec)
        if max_duration_sec is not None
        else SFX_MAX_SOURCE_DURATION_SEC
    )
    order = _provider_order(
        kind,
        providers,
        prefer_local=prefer_local,
    )
    output = Path(output_dir)
    results: list[AudioCandidate] = []
    warnings: list[str] = []
    if source_mode != "online_only":
        _approved = _approved_audio_candidates(
            query,
            kind,
            limit,
            approved_dir=approved_dir,
            search_from=output,
        )
        if _approved:
            results = _approved[:limit]
            _persist_audio_catalog(output, results)
            return results, warnings
        if source_mode == "approved_only":
            warnings.append("approved_audio_dir_empty")
            return [], warnings
    if kind == "sfx" and providers and "coverr" in providers:
        warnings.append("coverr_supports_music_only")
    cache = (
        SearchCache(
            resolve_shared_cache_dir(output, shared_cache_dir),
            ttl_sec=86400.0,
        )
        if use_cache
        else None
    )
    sfx_long_filtered = {"value": False}
    deferred_sfx: list[tuple[str, AudioCandidate, str]] = []
    cache_key = "|".join(
        [
            kind,
            ",".join(providers or []),
            f"attr={allow_attribution}",
            f"vocals={allow_vocals}",
            f"prefer={prefer_local}",
            f"limit={limit}",
            f"local={local_audio_dir}",
            f"mindur={resolved_min_duration}",
            f"maxdur={sfx_max_duration if kind == 'sfx' else '' }",
            f"mode={source_mode}",
            query,
        ]
    )
    if cache is not None:
        cached_items = cache.get("audio", cache_key)
        if cached_items is not None:
            restored: list[AudioCandidate] = []
            cache_valid = True
            for raw_item in cached_items:
                try:
                    restored_candidate = (
                        AudioCandidate.model_validate(raw_item)
                    )
                except Exception:  # noqa: BLE001 - stale cache refetches
                    cache_valid = False
                    break
                if not restored_candidate.local_path or not Path(
                    restored_candidate.local_path
                ).is_file():
                    cache_valid = False
                    break
                restored.append(restored_candidate)
            if cache_valid and restored:
                return restored[:limit], []

    def collect(effective_query: str, client: httpx.Client) -> None:
        provider_query = effective_query
        if (
            kind == "music"
            and not allow_vocals
            and "instrumental" not in effective_query.casefold()
        ):
            provider_query = f"{effective_query} instrumental"
        for provider in order:
            if len(results) >= limit:
                break
            remaining = limit - len(results)
            try:
                if provider == "local":
                    candidates = _local_candidates(
                        effective_query,
                        kind,
                        remaining,
                        local_audio_dir,
                    )
                elif provider == "freesound":
                    candidates = _freesound_candidates(
                        client,
                        provider_query,
                        kind,
                        remaining,
                        allow_attribution=allow_attribution,
                    )
                elif provider == "coverr":
                    if _COVERR_MUSIC_UNAVAILABLE:
                        candidates = []
                    else:
                        try:
                            candidates = _coverr_music_candidates(
                                client,
                                provider_query,
                                remaining,
                                allow_attribution=allow_attribution,
                                allow_vocals=allow_vocals,
                            )
                        except httpx.HTTPStatusError as exc:
                            status = (
                                exc.response.status_code
                                if exc.response is not None
                                else 0
                            )
                            if status in {401, 403}:
                                warnings.append("coverr_auth_error")
                                candidates = []
                            elif status in {404, 410}:
                                _set_coverr_music_unavailable()
                                warnings.append(
                                    "coverr_music_endpoint_unavailable"
                                )
                                candidates = []
                            else:
                                raise
                elif provider == "jamendo":
                    candidates = _jamendo_candidates(
                        client,
                        provider_query,
                        kind,
                        remaining,
                        allow_attribution=allow_attribution,
                    )
                elif provider == "openverse":
                    candidates = _openverse_candidates(
                        client,
                        provider_query,
                        kind,
                        remaining,
                        allow_attribution=allow_attribution,
                    )
                elif provider == "archive":
                    candidates = _archive_candidates(
                        client,
                        provider_query,
                        kind,
                        remaining,
                        allow_attribution=allow_attribution,
                    )
                else:
                    candidates = _wikimedia_candidates(
                        client,
                        provider_query,
                        kind,
                        remaining,
                        allow_attribution=allow_attribution,
                    )
            except (
                httpx.HTTPError,
                AttributeError,
                KeyError,
                TypeError,
                ValueError,
            ) as exc:
                warnings.append(
                    f"{provider}: {type(exc).__name__}: {exc}"
                )
                continue
            for candidate in candidates:
                if len(results) >= limit:
                    break
                if (
                    kind == "music"
                    and not allow_vocals
                    and _is_vocal_title(candidate.title)
                ):
                    continue
                if kind == "sfx" and _is_rejected_sfx(
                    candidate.title,
                    candidate.source_url,
                    candidate.download_url,
                    candidate.creator,
                    candidate.local_path,
                ):
                    continue
                if (
                    kind == "sfx"
                    and candidate.duration_sec > sfx_max_duration
                    and candidate.duration_sec > 0
                ):
                    if (
                        candidate.duration_sec
                        <= SFX_TRIM_FALLBACK_MAX_SEC
                    ):
                        deferred_sfx.append(
                            (provider, candidate, effective_query)
                        )
                    else:
                        sfx_long_filtered["value"] = True
                    continue
                if kind == "sfx" and _is_speech_blocked(
                    candidate.title,
                    candidate.source_url,
                    candidate.download_url,
                    candidate.creator,
                    candidate.local_path,
                ):
                    continue
                if kind == "sfx" and any(
                    family in effective_query.casefold()
                    for family in _WHOOSH_SYNONYMS
                ) and any(
                    term in candidate.title.casefold()
                    for term in _SFX_WEATHER_BLOCKLIST
                ):
                    continue
                if provider == "local":
                    results.append(candidate)
                    continue
                try:
                    validated = _download_prepared(
                        candidate,
                        output,
                        client,
                        downloads_dir=_shared_downloads_dir(
                            output, shared_cache_dir
                        ),
                    )
                except (
                    httpx.HTTPError,
                    OSError,
                    ValueError,
                ) as exc:
                    warnings.append(
                        f"{provider}: {type(exc).__name__}: {exc}"
                    )
                    continue
                if (
                    kind == "sfx"
                    and validated.duration_sec > sfx_max_duration
                    and validated.duration_sec
                    > SFX_TRIM_FALLBACK_MAX_SEC
                ):
                    sfx_long_filtered["value"] = True
                    Path(validated.local_path).unlink(missing_ok=True)
                    continue
                if validated.query != effective_query:
                    validated = validated.model_copy(
                        update={"query": effective_query}
                    )
                results.append(validated)

    with _build_client(transport) as client:
        collect(query, client)
        if kind == "sfx" and not results:
            tokens = [
                token
                for token in re.findall(r"[A-Za-zÀ-ÿ0-9]+", query)
                if len(token) >= 2 or token.isdigit()
            ]
            known = {
                token
                for token in tokens
                if token.casefold()
                in {"whoosh", "click", "pop", "bell", "chime"}
            }
            fallback_tokens = list(known) or tokens[:1]
            family_token = next(
                (
                    token
                    for token in tokens
                    if token.casefold() in _WHOOSH_SYNONYMS
                ),
                None,
            )
            if family_token is not None:
                for synonym in _WHOOSH_SYNONYMS[
                    family_token.casefold()
                ]:
                    if synonym.casefold() not in {
                        item.casefold() for item in fallback_tokens
                    }:
                        fallback_tokens.append(synonym)
            for token in fallback_tokens:
                if token.casefold() == query.casefold():
                    continue
                before = len(results)
                collect(token, client)
                for index in range(before, len(results)):
                    results[index] = results[index].model_copy(
                        update={"query": query}
                    )
                if results:
                    break
        if kind == "sfx" and not results:
            folded_query = query.casefold()
            matched: list[str] = []
            for category, spec in SFX_TAXONOMY.items():
                terms = [category, *spec["queries"]]
                if any(
                    term.casefold() in folded_query for term in terms
                ):
                    matched.append(category)
            for category in matched:
                for short_query in SFX_TAXONOMY[category]["queries"]:
                    if short_query.casefold() == folded_query:
                        continue
                    before = len(results)
                    collect(short_query, client)
                    for index in range(before, len(results)):
                        results[index] = results[index].model_copy(
                            update={"query": query}
                        )
                    if results:
                        break
                if results:
                    break
    if kind == "sfx" and deferred_sfx and len(results) < limit:
        _trim_warned = False
        for _provider, _cand, _eff_query in deferred_sfx:
            if len(results) >= limit:
                break
            if _provider == "local":
                results.append(_cand)
                if not _trim_warned:
                    warnings.append(
                        "sfx_long_candidate_will_trim_to_peak"
                    )
                    _trim_warned = True
                continue
            try:
                with _build_client(transport) as _client:
                    _validated = _download_prepared(
                        _cand,
                        output,
                        _client,
                        downloads_dir=_shared_downloads_dir(
                            output, shared_cache_dir
                        ),
                    )
            except (
                httpx.HTTPError,
                OSError,
                ValueError,
            ) as _exc:
                warnings.append(
                    f"{_provider}: {type(_exc).__name__}: {_exc}"
                )
                continue
            if _validated.duration_sec > SFX_TRIM_FALLBACK_MAX_SEC:
                Path(_validated.local_path).unlink(missing_ok=True)
                continue
            if _validated.query != _eff_query:
                _validated = _validated.model_copy(
                    update={"query": _eff_query}
                )
            results.append(_validated)
            if not _trim_warned:
                warnings.append("sfx_long_candidate_will_trim_to_peak")
                _trim_warned = True
    if kind == "music" and results and resolved_min_duration > 0:
        long_tracks = [
            c
            for c in results
            if c.duration_sec >= resolved_min_duration
        ]
        if long_tracks:
            results = long_tracks
        else:
            results = sorted(
                results, key=lambda c: -c.duration_sec
            )
            warnings.append("music_short_track_fallback")
    if cache is not None and results:
        cache.set(
            "audio",
            cache_key,
            [
                candidate.model_dump(mode="json")
                for candidate in results
            ],
        )
    if kind == "sfx" and not results and sfx_long_filtered["value"]:
        warnings.append("sfx_candidates_exceeded_max_duration")
    if not results:
        warnings.append(f"audio_search_no_results: {query}")
    _persist_audio_catalog(output, results)
    return results, warnings
```

## File: vf-audio/src/vf_audio/mcp_server.py
```python
"""FastMCP server for free music/SFX and Kdenlive audio projects."""

from __future__ import annotations

import argparse
import inspect
import json
from collections.abc import Callable
from dataclasses import asdict
from functools import wraps
from pathlib import Path
from typing import Any, Literal

from fastmcp import FastMCP
from vf_core import __version__ as vf_core_version
from vf_core.approved_media import (
    list_approved_media,
    resolve_approved_dir,
)
from vf_core.contracts import (
    EditedTranscript,
    JobState,
    StageManifest,
    read_json_model,
)
from vf_core.env import configure_clean_cli
from vf_core.envelope import BaseTimeline, base_timeline_from_video
from vf_core.ffmpeg import CoreMediaError, find_ffmpeg, find_ffprobe
from vf_core.mcp_common import resolve_job_profile
from vf_core.melt import find_melt
from vf_core.nvenc import probe_nvenc
from vf_core.timeline_occupancy import load_timeline_occupancy
from vf_core.transcript import resolve_transcript

from . import __version__
from .cues import suggest_audio_cues
from .models import MusicPlacement, SfxPlacement
from .pipeline import apply_audio_project, render_audio_kdenlive
from .providers import cleanup_unused_audio_pool, providers_status, search_audio

mcp = FastMCP("vf-audio", version=__version__)

_FIX_HINTS = {
    "missing_audio_input": (
        "Informe job_state_path (modo 2b) ou video_path (mp4 avulso)."
    ),
    "empty_audio_plan": (
        "Envie music/sfx ou mantenha normalize_dialogue=True."
    ),
    "audio_asset_missing": (
        "Confira local_path: o arquivo precisa existir antes do apply."
    ),
    "audio_manifest_missing": (
        "Rode audio_apply antes de limpar o pool: falta "
        "manifests/audio.json no output_dir."
    ),
    "audio_candidate_not_found": (
        "Busque com audio_search antes e envie um candidate_id "
        "presente em audio_catalog.json, ou informe local_path."
    ),
    "sfx_out_of_bounds": "Use at_sec menor que a duração editada do vídeo.",
    "music_out_of_bounds": (
        "Use start_sec menor que a duração editada do vídeo."
    ),
    "audio_track_too_short": "Use uma faixa de áudio com mais de 0,2 s.",
    "missing_audio_query": "Informe uma query curta para a busca.",
    "invalid_kind": "Use kind music ou sfx.",
    "transcript_not_found": (
        "Rode cut_plan (2b) ou forneça edited_transcript.json/"
        "transcript_path."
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
        if "audio_asset_missing" in str(exc):
            return "audio_asset_missing"
        if "audio_manifest_missing" in str(exc):
            return "audio_manifest_missing"
        return "media_error"
    if isinstance(exc, PermissionError):
        return "output_file_locked"
    message = str(exc)
    for code in (
        "missing_audio_input",
        "empty_audio_plan",
        "audio_asset_missing",
        "audio_candidate_not_found",
        "audio_manifest_missing",
        "sfx_out_of_bounds",
        "music_out_of_bounds",
        "audio_track_too_short",
        "missing_audio_query",
        "invalid_kind",
        "transcript_not_found",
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


def _approved_media_health() -> dict[str, Any]:
    return {
        "sfx_dir": str(resolve_approved_dir("sfx")),
        "sfx_count": len(list_approved_media("sfx")),
        "music_dir": str(resolve_approved_dir("music")),
        "music_count": len(list_approved_media("music")),
    }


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
    provider_status = providers_status()
    keyed = [
        name
        for name in ("freesound", "jamendo", "coverr")
        if provider_status[name]["configured"]
    ]
    keyless = [
        name
        for name in ("openverse", "wikimedia", "archive", "local")
        if provider_status[name]["configured"]
    ]
    capability_summary = {
        "keyed_providers": keyed,
        "keyless_providers": keyless,
        "degraded_keyless": not keyed,
        "hint": (
            "Sem FREESOUND/JAMENDO/COVERR configurados: a busca usa "
            "apenas provedores keyless/locais (openverse/wikimedia/"
            "archive), com menor cobertura de SFX/música curada."
            if not keyed
            else "Provedores com chave configurados."
        ),
    }
    return {
        "ok": bool(ffmpeg and ffprobe),
        "version": __version__,
        "vf_core_version": vf_core_version,
        "ffmpeg": ffmpeg,
        "ffprobe": ffprobe,
        "melt_path": str(melt) if melt is not None else None,
        "melt_ok": melt is not None,
        "nvenc": nvenc_payload,
        "providers": provider_status,
        "capability_summary": capability_summary,
        "approved_media": _approved_media_health(),
    }


def run_self_check() -> dict[str, Any]:
    """Return the health payload used by installers and setup_local."""
    return _health_payload()


def _resolve_from(base: Path, raw: str) -> Path:
    path = Path(raw).expanduser()
    return path if path.is_absolute() else base / path


def _load_transcript(
    job_state_path: str,
    video_path: str,
    transcript_path: str,
) -> tuple[EditedTranscript, JobState | None, Path | None]:
    if not job_state_path and not video_path:
        raise ValueError("missing_audio_input")
    if job_state_path:
        job_path = Path(job_state_path).expanduser()
        job = read_json_model(job_path, JobState)
        raw = transcript_path or job.edited_transcript_path
        if not raw:
            raise FileNotFoundError("transcript_not_found")
        path = _resolve_from(job_path.parent, raw)
        if not path.is_file():
            raise FileNotFoundError("transcript_not_found")
        try:
            transcript = read_json_model(path, EditedTranscript)
        except ValueError as exc:
            raise ValueError("invalid_transcript_schema") from exc
        return transcript, job, job_path
    video = Path(video_path).expanduser().resolve()
    transcript, _ = resolve_transcript(
        video,
        transcript_path=(
            Path(transcript_path) if transcript_path else None
        ),
        work_dir=video.parent,
    )
    return transcript, None, None


def _load_base_timeline(
    job: JobState | None,
    job_path: Path | None,
    video_path: str,
) -> BaseTimeline | None:
    try:
        if job is not None and job_path is not None:
            if job.base_timeline_path:
                return read_json_model(
                    _resolve_from(job_path.parent, job.base_timeline_path),
                    BaseTimeline,
                )
            source = _resolve_from(
                job_path.parent,
                job.base_video or job.source_video,
            )
            return base_timeline_from_video(source)
        if video_path:
            return base_timeline_from_video(
                Path(video_path).expanduser().resolve()
            )
    except Exception:
        return None
    return None


def _load_manifest(
    job: JobState | None,
    job_path: Path | None,
    stage: str,
) -> StageManifest | None:
    if job is None or job_path is None:
        return None
    raw = job.manifests.get(stage)
    if not raw:
        return None
    try:
        return read_json_model(
            _resolve_from(job_path.parent, raw),
            StageManifest,
        )
    except Exception:
        return None


def _find_captions_plan(
    job: JobState | None,
    job_path: Path | None,
) -> Path | None:
    if job is None or job_path is None:
        return None
    candidates = [
        job_path.parent / "assets" / "captions" / "captions_plan.json",
    ]
    captions_raw = job.manifests.get("captions")
    if captions_raw:
        manifest_path = _resolve_from(job_path.parent, captions_raw)
        candidates.append(
            manifest_path.parent.parent
            / "assets"
            / "captions"
            / "captions_plan.json"
        )
        candidates.append(manifest_path.parent / "captions_plan.json")
    for candidate in candidates:
        if candidate.is_file():
            return candidate
    return None


@tool_guard
def audio_health_impl(work_dir: str = "") -> dict[str, Any]:
    """Report FFmpeg, melt, NVENC, providers and package versions."""
    return _health_payload()


@mcp.tool
def audio_health(work_dir: str = "") -> dict[str, Any]:
    """Report FFmpeg, melt, NVENC, providers and package versions."""
    return audio_health_impl(work_dir)


@tool_guard
def audio_suggest_cues_impl(
    job_state_path: str = "",
    video_path: str = "",
    transcript_path: str = "",
    max_sfx: int = 10,
    min_sfx_gap_sec: float = 6.0,
    basic_only: bool = True,
) -> dict[str, Any]:
    """Suggest one music bed plus spaced SFX cues from the timeline."""
    transcript, job, job_path = _load_transcript(
        job_state_path,
        video_path,
        transcript_path,
    )
    _profile = resolve_job_profile(
        Path(job_state_path) if job_state_path else None
    )
    occupancy = (
        load_timeline_occupancy(job_path) if job_path else None
    )
    cues = suggest_audio_cues(
        transcript,
        base_timeline=_load_base_timeline(job, job_path, video_path),
        broll_manifest=_load_manifest(job, job_path, "broll"),
        motion_manifest=_load_manifest(job, job_path, "motion"),
        captions_plan_path=_find_captions_plan(job, job_path),
        max_sfx=max_sfx,
        min_sfx_gap_sec=min_sfx_gap_sec,
        basic_only=basic_only,
        occupancy=occupancy,
        hide_v1=bool(getattr(_profile, "hide_v1", False)),
    )
    if not _profile.music_enabled:
        cues = [cue for cue in cues if cue.kind != "music"]
    if not _profile.sfx_enabled:
        cues = [cue for cue in cues if cue.kind != "sfx"]
    return {
        "ok": True,
        "cues": [cue.model_dump(mode="json") for cue in cues],
        "cue_count": len(cues),
        "music_count": sum(1 for cue in cues if cue.kind == "music"),
        "sfx_count": sum(1 for cue in cues if cue.kind == "sfx"),
    }


@mcp.tool
def audio_suggest_cues(
    job_state_path: str = "",
    video_path: str = "",
    transcript_path: str = "",
    max_sfx: int = 10,
    min_sfx_gap_sec: float = 6.0,
    basic_only: bool = True,
) -> dict[str, Any]:
    """Suggest one music bed plus spaced SFX cues from the timeline."""
    return audio_suggest_cues_impl(
        job_state_path=job_state_path,
        video_path=video_path,
        transcript_path=transcript_path,
        max_sfx=max_sfx,
        min_sfx_gap_sec=min_sfx_gap_sec,
        basic_only=basic_only,
    )


@tool_guard
def audio_search_impl(
    query: str,
    output_dir: str,
    kind: Literal["music", "sfx"] = "music",
    limit: int = 5,
    local_audio_dir: str = "",
    prefer_local: bool = True,
    allow_attribution: bool = False,
    providers: list[str] | None = None,
    allow_vocals: bool = False,
    use_cache: bool = True,
    min_duration_sec: float | None = None,
    max_duration_sec: float | None = None,
    shared_cache_dir: str = "",
    source_mode: Literal["auto", "approved_only", "online_only"] = "auto",
    approved_dir: str = "",
    job_state_path: str = "",
) -> dict[str, Any]:
    """Search free providers in cascade and download valid audio."""
    effective_min = min_duration_sec
    effective_local = local_audio_dir
    if job_state_path:
        _profile = resolve_job_profile(job_state_path)
        if effective_min is None and kind == "music":
            effective_min = _profile.music_min_duration_sec
        if not effective_local:
            effective_local = (
                _profile.local_music_dir
                if kind == "music"
                else _profile.local_sfx_dir
            )
    candidates, warnings = search_audio(
        query,
        Path(output_dir),
        kind=kind,
        limit=limit,
        local_audio_dir=effective_local or None,
        prefer_local=prefer_local,
        allow_attribution=allow_attribution,
        providers=providers,
        allow_vocals=allow_vocals,
        min_duration_sec=effective_min,
        max_duration_sec=max_duration_sec,
        shared_cache_dir=shared_cache_dir or None,
        source_mode=source_mode,
        approved_dir=approved_dir or None,
        use_cache=use_cache,
    )
    return {
        "ok": True,
        "query": query,
        "kind": kind,
        "candidates": [
            candidate.model_dump(mode="json")
            for candidate in candidates
        ],
        "count": len(candidates),
        "warnings": warnings,
    }


@mcp.tool
def audio_search(
    query: str,
    output_dir: str,
    kind: Literal["music", "sfx"] = "music",
    limit: int = 5,
    local_audio_dir: str = "",
    prefer_local: bool = True,
    allow_attribution: bool = False,
    providers: list[str] | None = None,
    allow_vocals: bool = False,
    use_cache: bool = True,
    min_duration_sec: float | None = None,
    max_duration_sec: float | None = None,
    shared_cache_dir: str = "",
    source_mode: Literal["auto", "approved_only", "online_only"] = "auto",
    approved_dir: str = "",
    job_state_path: str = "",
) -> dict[str, Any]:
    """Search free providers in cascade and download valid audio."""
    return audio_search_impl(
        query=query,
        output_dir=output_dir,
        kind=kind,
        limit=limit,
        local_audio_dir=local_audio_dir,
        prefer_local=prefer_local,
        allow_attribution=allow_attribution,
        providers=providers,
        allow_vocals=allow_vocals,
        use_cache=use_cache,
        min_duration_sec=min_duration_sec,
        max_duration_sec=max_duration_sec,
        shared_cache_dir=shared_cache_dir,
        source_mode=source_mode,
        approved_dir=approved_dir,
        job_state_path=job_state_path,
    )


@tool_guard
def audio_apply_impl(
    output_dir: str,
    job_state_path: str = "",
    video_path: str = "",
    transcript_path: str = "",
    music: list[dict[str, Any]] | None = None,
    music_tracks: list[dict[str, Any]] | None = None,
    crossfade_sec: float = 2.0,
    sfx: list[dict[str, Any]] | None = None,
    voice_polish: str | None = None,
    ducking_mode: str | None = None,
    normalize_dialogue: bool = True,
    dialogue_target_lufs: float = -16.0,
    dialogue_mode: Literal["auto", "track_gain", "normalized_wav"] = "auto",
    dialogue_gain_db_override: float | None = None,
    generate_review_html: bool = True,
    project_name: str = "",
) -> dict[str, Any]:
    """Apply dialogue gain, ducked music and SFX without generating MP4."""
    result = apply_audio_project(
        output_dir=Path(output_dir),
        job_state_path=(
            Path(job_state_path) if job_state_path else None
        ),
        video_path=(
            Path(video_path) if video_path else None
        ),
        transcript_path=(
            Path(transcript_path) if transcript_path else None
        ),
        music=music or (),
        music_tracks=music_tracks,
        crossfade_sec=crossfade_sec,
        sfx=sfx or (),
        voice_polish=voice_polish,  # type: ignore[arg-type]
        ducking_mode=ducking_mode,  # type: ignore[arg-type]
        normalize_dialogue=normalize_dialogue,
        dialogue_target_lufs=dialogue_target_lufs,
        dialogue_mode=dialogue_mode,
        dialogue_gain_db_override=dialogue_gain_db_override,
        generate_review_html=generate_review_html,
        project_name=project_name,
    )
    return {"ok": True, **result.model_dump()}


@mcp.tool
def audio_apply(
    output_dir: str,
    job_state_path: str = "",
    video_path: str = "",
    transcript_path: str = "",
    music: list[MusicPlacement] | None = None,
    music_tracks: list[MusicPlacement] | None = None,
    crossfade_sec: float = 2.0,
    sfx: list[SfxPlacement] | None = None,
    voice_polish: str | None = None,
    ducking_mode: str | None = None,
    normalize_dialogue: bool = True,
    dialogue_target_lufs: float = -16.0,
    dialogue_mode: Literal["auto", "track_gain", "normalized_wav"] = "auto",
    dialogue_gain_db_override: float | None = None,
    generate_review_html: bool = True,
    project_name: str = "",
) -> dict[str, Any]:
    """Apply dialogue gain, ducked music and SFX without generating MP4.

    ``music``/``music_tracks`` são ``MusicPlacement`` (``asset_id``
    opcional: derivado de ``candidate_id``, do stem de ``local_path``
    ou ``music_XX``) e ``sfx`` são ``SfxPlacement``
    (``at_sec``/``max_duration_sec``/``category``); ``candidate_id``
    puro resolve ``local_path`` e créditos via ``audio_catalog.json``.
    """
    return audio_apply_impl(
        output_dir=output_dir,
        job_state_path=job_state_path,
        video_path=video_path,
        transcript_path=transcript_path,
        music=music,
        music_tracks=music_tracks,
        crossfade_sec=crossfade_sec,
        sfx=sfx,
        voice_polish=voice_polish,
        ducking_mode=ducking_mode,
        normalize_dialogue=normalize_dialogue,
        dialogue_target_lufs=dialogue_target_lufs,
        dialogue_mode=dialogue_mode,
        dialogue_gain_db_override=dialogue_gain_db_override,
        generate_review_html=generate_review_html,
        project_name=project_name,
    )


@tool_guard
def audio_cleanup_unused_impl(output_dir: str) -> dict[str, Any]:
    """Remove unreferenced downloads from ``audio_pool/``."""
    return cleanup_unused_audio_pool(Path(output_dir))


@mcp.tool
def audio_cleanup_unused(output_dir: str) -> dict[str, Any]:
    """Remove unreferenced downloads from ``audio_pool/``."""
    return audio_cleanup_unused_impl(output_dir)


@tool_guard
def audio_render_impl(
    kdenlive_path: str,
    output_mp4_path: str = "",
    mode: Literal["preview", "final"] = "final",
    use_nvenc: bool = True,
    auto_suffix_if_locked: bool = True,
) -> dict[str, Any]:
    """Render an audio .kdenlive to MP4 explicitly via melt."""
    result = render_audio_kdenlive(
        Path(kdenlive_path),
        Path(output_mp4_path) if output_mp4_path else None,
        mode=mode,
        use_nvenc=use_nvenc,
        auto_suffix_if_locked=auto_suffix_if_locked,
    )
    return {"ok": True, **result.model_dump()}


@mcp.tool
def audio_render(
    kdenlive_path: str,
    output_mp4_path: str = "",
    mode: Literal["preview", "final"] = "final",
    use_nvenc: bool = True,
    auto_suffix_if_locked: bool = True,
) -> dict[str, Any]:
    """Render an audio .kdenlive to MP4 explicitly via melt."""
    return audio_render_impl(
        kdenlive_path=kdenlive_path,
        output_mp4_path=output_mp4_path,
        mode=mode,
        use_nvenc=use_nvenc,
        auto_suffix_if_locked=auto_suffix_if_locked,
    )


def main(argv: list[str] | None = None) -> int:
    configure_clean_cli()
    parser = argparse.ArgumentParser(prog="vf-audio-mcp")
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
```

## File: vf-broll/src/vf_broll/cli.py
```python
"""Command line interface for vf-broll."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from vf_core.env import configure_clean_cli

configure_clean_cli()

from .mcp_server import (  # noqa: E402
    broll_apply_impl,
    broll_apply_review_impl,
    broll_cleanup_unused_impl,
    broll_health_impl,
    broll_locate_phrase_impl,
    broll_render_impl,
    broll_search_batch_impl,
    broll_search_impl,
    broll_suggest_slots_impl,
)


def _print(payload: dict[str, Any]) -> int:
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return 0 if payload.get("ok") else 1


def _read_items(raw: str) -> list[dict[str, Any]]:
    path = Path(raw).expanduser()
    if path.is_file():
        payload = json.loads(path.read_text(encoding="utf-8-sig"))
    else:
        payload = json.loads(raw)
    if not isinstance(payload, list):
        raise ValueError("items must be a JSON list")
    return payload


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="vf-broll")
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("health")

    slots_parser = subparsers.add_parser("suggest-slots")
    slots_parser.add_argument("--job-state", default="")
    slots_parser.add_argument("--video", default="")
    slots_parser.add_argument("--transcript", default="")
    slots_parser.add_argument("--max-slots", type=int, default=0)
    slots_parser.add_argument("--min-gap", type=float, default=10.0)
    slots_parser.add_argument("--slot-duration", type=float, default=4.0)
    slots_parser.add_argument("--density", type=float, default=45.0)
    slots_parser.add_argument(
        "--pair",
        action=argparse.BooleanOptionalAction,
        default=True,
        dest="pair_video_and_image",
    )
    slots_parser.add_argument(
        "--pre-roll", type=float, default=0.15, dest="pre_roll_sec"
    )
    slots_parser.add_argument(
        "--variable-pacing",
        action=argparse.BooleanOptionalAction,
        default=True,
        dest="variable_pacing",
    )
    slots_parser.add_argument(
        "--min-slot-duration",
        type=float,
        default=None,
        dest="min_slot_duration_sec",
    )
    slots_parser.add_argument(
        "--max-slot-duration",
        type=float,
        default=None,
        dest="max_slot_duration_sec",
    )
    slots_parser.add_argument(
        "--avoid-screen-recording",
        action=argparse.BooleanOptionalAction,
        default=True,
        dest="avoid_screen_recording",
    )
    slots_parser.add_argument("--coverage-mode", default="")
    slots_parser.add_argument(
        "--slots-per-45s", type=int, default=0
    )

    search_parser = subparsers.add_parser("search")
    search_parser.add_argument("--query", required=True)
    search_parser.add_argument("--output-dir", required=True)
    search_parser.add_argument(
        "--kind",
        choices=("any", "video", "image"),
        default="any",
    )
    search_parser.add_argument(
        "--orientation",
        choices=("landscape", "portrait", "any"),
        default="landscape",
    )
    search_parser.add_argument("--limit", type=int, default=5)
    search_parser.add_argument("--local-media-dir", default="")
    search_parser.add_argument("--providers", default="")
    search_parser.add_argument(
        "--allow-ai-generated", action="store_true"
    )
    search_parser.add_argument("--no-cache", action="store_true")
    search_parser.add_argument("--shared-cache-dir", default="")
    search_parser.add_argument(
        "--source-mode",
        choices=("auto", "approved_only", "online_only"),
        default="auto",
    )
    search_parser.add_argument("--approved-dir", default="")
    search_parser.add_argument("--job-state", default="")
    search_parser.add_argument("--context-text", default="")
    search_parser.add_argument("--exclude-candidate-id", action="append", default=[])

    batch_parser = subparsers.add_parser("search-batch")
    batch_parser.add_argument("--queries-file", required=True)
    batch_parser.add_argument("--output-dir", required=True)
    batch_parser.add_argument(
        "--kind",
        choices=("any", "video", "image"),
        default="any",
    )
    batch_parser.add_argument(
        "--orientation",
        choices=("landscape", "portrait", "any"),
        default="landscape",
    )
    batch_parser.add_argument("--limit", type=int, default=2)
    batch_parser.add_argument("--local-media-dir", default="")
    batch_parser.add_argument("--providers", default="")
    batch_parser.add_argument(
        "--allow-ai-generated", action="store_true"
    )
    batch_parser.add_argument("--no-cache", action="store_true")
    batch_parser.add_argument("--shared-cache-dir", default="")
    batch_parser.add_argument(
        "--source-mode",
        choices=("auto", "approved_only", "online_only"),
        default="auto",
    )
    batch_parser.add_argument("--approved-dir", default="")
    batch_parser.add_argument("--job-state", default="")
    batch_parser.add_argument("--context-text", default="")
    batch_parser.add_argument("--exclude-candidate-id", action="append", default=[])

    apply_parser = subparsers.add_parser("apply")
    apply_parser.add_argument("--output-dir", required=True)
    apply_parser.add_argument(
        "--items",
        required=True,
        help="JSON file or literal list of placements",
    )
    apply_parser.add_argument("--job-state", default="")
    apply_parser.add_argument("--video", default="")
    apply_parser.add_argument("--transcript", default="")
    apply_parser.add_argument(
        "--review",
        action=argparse.BooleanOptionalAction,
        default=True,
        dest="generate_review_html",
    )
    apply_parser.add_argument("--project-name", default="")
    apply_parser.add_argument("--overrides", default="")
    apply_parser.add_argument("--background-image", default="")
    apply_parser.add_argument(
        "--default-fit-mode",
        choices=("auto", "cover", "blur_bg", "custom_bg"),
        default="auto",
    )
    apply_parser.add_argument(
        "--avoid-screen-recording",
        action=argparse.BooleanOptionalAction,
        default=True,
        dest="avoid_screen_recording",
    )
    apply_parser.add_argument(
        "--full-cover",
        action="store_true",
        dest="full_cover",
    )

    locate_parser = subparsers.add_parser("locate-phrase")
    locate_parser.add_argument("job_state")
    locate_parser.add_argument("query")
    locate_parser.add_argument("--near-sec", type=float, default=None)
    locate_parser.add_argument("--max-matches", type=int, default=5)

    review_parser = subparsers.add_parser("apply-review")
    review_parser.add_argument("--job-state", required=True)
    review_parser.add_argument("--overrides", required=True)
    review_parser.add_argument("--output-dir", required=True)
    review_parser.add_argument(
        "--no-compile",
        action="store_true",
        dest="no_compile",
    )
    review_parser.add_argument(
        "--no-refresh-downstream",
        action="store_true",
        dest="no_refresh_downstream",
    )

    cleanup_parser = subparsers.add_parser("cleanup-unused")
    cleanup_parser.add_argument("--output-dir", required=True)

    render_parser = subparsers.add_parser("render")
    render_parser.add_argument("kdenlive_path")
    render_parser.add_argument("output_mp4", nargs="?", default="")
    render_parser.add_argument(
        "--mode",
        choices=("preview", "final"),
        default="final",
    )
    render_parser.add_argument("--cpu", action="store_true")
    render_parser.add_argument(
        "--no-auto-suffix",
        action="store_true",
    )

    args = parser.parse_args(argv)
    if args.command == "apply-review":
        return _print(
            broll_apply_review_impl(
                job_state_path=args.job_state,
                overrides_path=args.overrides,
                output_dir=args.output_dir,
                compile_kdenlive=not args.no_compile,
                refresh_downstream=not args.no_refresh_downstream,
            )
        )
    if args.command == "cleanup-unused":
        return _print(
            broll_cleanup_unused_impl(output_dir=args.output_dir)
        )
    if args.command == "health":
        return _print(broll_health_impl(""))
    if args.command == "suggest-slots":
        return _print(
            broll_suggest_slots_impl(
                job_state_path=args.job_state,
                video_path=args.video,
                transcript_path=args.transcript,
                max_slots=args.max_slots,
                min_gap_sec=args.min_gap,
                slot_duration_sec=args.slot_duration,
                density_sec=args.density,
                pair_video_and_image=args.pair_video_and_image,
                pre_roll_sec=args.pre_roll_sec,
                variable_pacing=args.variable_pacing,
                min_slot_duration_sec=args.min_slot_duration_sec,
                max_slot_duration_sec=args.max_slot_duration_sec,
                avoid_screen_recording=args.avoid_screen_recording,
                coverage_mode=args.coverage_mode,
                slots_per_45s=args.slots_per_45s,
            )
        )
    if args.command == "search":
        providers = [
            item.strip()
            for item in args.providers.split(",")
            if item.strip()
        ]
        return _print(
            broll_search_impl(
                query=args.query,
                output_dir=args.output_dir,
                kind=args.kind,
                orientation=args.orientation,
                limit=args.limit,
                local_media_dir=args.local_media_dir,
                providers=providers or None,
                allow_ai_generated=args.allow_ai_generated,
                use_cache=not args.no_cache,
                shared_cache_dir=args.shared_cache_dir,
                source_mode=args.source_mode,
                approved_dir=args.approved_dir,
                job_state_path=args.job_state,
                context_text=args.context_text,
                exclude_candidate_ids=args.exclude_candidate_id or None,
            )
        )
    if args.command == "locate-phrase":
        return _print(
            broll_locate_phrase_impl(
                job_state_path=args.job_state,
                query=args.query,
                near_sec=args.near_sec,
                max_matches=args.max_matches,
            )
        )
    if args.command == "search-batch":
        providers = [
            item.strip()
            for item in args.providers.split(",")
            if item.strip()
        ]
        try:
            queries = json.loads(
                Path(args.queries_file)
                .expanduser()
                .read_text(encoding="utf-8-sig")
            )
        except (OSError, ValueError, json.JSONDecodeError) as exc:
            return _print(
                {
                    "ok": False,
                    "error_code": "validation_error",
                    "message": f"invalid queries file: {exc}",
                }
            )
        if not isinstance(queries, list):
            return _print(
                {
                    "ok": False,
                    "error_code": "validation_error",
                    "message": "queries file must be a JSON list",
                }
            )
        return _print(
            broll_search_batch_impl(
                queries=queries,
                output_dir=args.output_dir,
                kind=args.kind,
                orientation=args.orientation,
                limit=args.limit,
                local_media_dir=args.local_media_dir,
                providers=providers or None,
                allow_ai_generated=args.allow_ai_generated,
                use_cache=not args.no_cache,
                shared_cache_dir=args.shared_cache_dir,
                source_mode=args.source_mode,
                approved_dir=args.approved_dir,
                job_state_path=args.job_state,
                context_text=args.context_text,
                exclude_candidate_ids=args.exclude_candidate_id or None,
            )
        )
    if args.command == "apply":
        try:
            items = _read_items(args.items)
        except (OSError, ValueError, json.JSONDecodeError) as exc:
            return _print(
                {
                    "ok": False,
                    "error_code": "validation_error",
                    "message": str(exc),
                    "fix_hint": "Use um arquivo JSON com uma lista.",
                }
            )
        return _print(
            broll_apply_impl(
                output_dir=args.output_dir,
                items=items,
                job_state_path=args.job_state,
                video_path=args.video,
                transcript_path=args.transcript,
                generate_review_html=args.generate_review_html,
                project_name=args.project_name,
                overrides_path=args.overrides,
                background_image_path=args.background_image,
                default_fit_mode=args.default_fit_mode,
                avoid_screen_recording=args.avoid_screen_recording,
                full_cover=args.full_cover,
            )
        )
    if args.command == "render":
        return _print(
            broll_render_impl(
                kdenlive_path=args.kdenlive_path,
                output_mp4_path=args.output_mp4,
                mode=args.mode,
                use_nvenc=not args.cpu,
                auto_suffix_if_locked=not args.no_auto_suffix,
            )
        )
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
```

## File: vf-broll/src/vf_broll/slot_selector.py
```python
"""Deterministic B-roll slot suggestion from an edited transcript."""

from __future__ import annotations

import math
import re
from typing import Any

from vf_core.contracts import (
    EditedSentence,
    EditedTranscript,
    EditedWord,
)
from vf_core.scene_map import SceneMap
from vf_core.transcript import fold_text

from .models import BrollKind, BrollSlotSuggestion, KenBurnsMotion

_TOKEN_RE = re.compile(r"[A-Za-zÀ-ÿ0-9]+")
_UPPER_ENTITY_RE = re.compile(r"\b[A-Z]{2,}\b")

_STOPWORDS = {
    "a",
    "à",
    "ao",
    "aos",
    "as",
    "às",
    "aquela",
    "aquele",
    "aquilo",
    "bem",
    "como",
    "com",
    "da",
    "das",
    "de",
    "depois",
    "do",
    "dos",
    "e",
    "é",
    "ela",
    "ele",
    "eles",
    "elas",
    "em",
    "então",
    "essa",
    "esse",
    "esta",
    "está",
    "este",
    "eu",
    "foi",
    "há",
    "isso",
    "isto",
    "já",
    "mais",
    "mas",
    "meu",
    "minha",
    "muito",
    "na",
    "não",
    "nas",
    "no",
    "nos",
    "nossa",
    "nosso",
    "o",
    "os",
    "ou",
    "para",
    "pela",
    "pelo",
    "pelos",
    "pelas",
    "por",
    "qual",
    "quando",
    "que",
    "quem",
    "se",
    "seu",
    "sua",
    "suas",
    "seus",
    "só",
    "sobre",
    "são",
    "também",
    "tem",
    "ter",
    "tipo",
    "um",
    "uma",
    "vai",
    "você",
    "about",
    "all",
    "an",
    "and",
    "any",
    "are",
    "at",
    "be",
    "but",
    "by",
    "can",
    "could",
    "for",
    "from",
    "had",
    "has",
    "have",
    "here",
    "how",
    "in",
    "into",
    "is",
    "it",
    "its",
    "more",
    "most",
    "not",
    "of",
    "off",
    "on",
    "or",
    "our",
    "out",
    "over",
    "should",
    "some",
    "that",
    "the",
    "their",
    "them",
    "there",
    "they",
    "this",
    "to",
    "under",
    "was",
    "were",
    "what",
    "when",
    "where",
    "which",
    "who",
    "why",
    "will",
    "with",
    "would",
    "you",
    "your",
}

_VISUAL_TERMS = {
    "academia",
    "água",
    "agua",
    "animal",
    "árvore",
    "arvore",
    "avião",
    "aviao",
    "barco",
    "bicicleta",
    "café",
    "cafe",
    "carro",
    "casa",
    "cachorro",
    "celular",
    "céu",
    "ceu",
    "chuva",
    "cidade",
    "comida",
    "computador",
    "corrida",
    "criança",
    "crianca",
    "dados",
    "dia",
    "dinheiro",
    "escritório",
    "escritorio",
    "esporte",
    "estrada",
    "floresta",
    "fogo",
    "gato",
    "gráfico",
    "grafico",
    "janela",
    "livro",
    "loja",
    "luz",
    "mapa",
    "mar",
    "mercado",
    "mesa",
    "montanha",
    "música",
    "musica",
    "neve",
    "noite",
    "oceano",
    "parque",
    "pessoa",
    "pessoas",
    "praia",
    "prédio",
    "predio",
    "show",
    "tela",
    "trem",
    "treino",
    "viagem",
}


def _sentence_text(sentence: EditedSentence) -> str:
    return sentence.text.strip() or " ".join(
        word.word for word in sentence.words
    )


def _content_terms(text: str) -> list[str]:
    terms: list[str] = []
    for raw in _TOKEN_RE.findall(text):
        normalized = raw.casefold()
        if normalized in _STOPWORDS:
            continue
        if len(normalized) < 2 and not normalized.isdigit():
            continue
        if normalized not in terms:
            terms.append(normalized)
    return terms


def _score(
    sentence: EditedSentence,
) -> tuple[float, list[str], list[str]]:
    text = _sentence_text(sentence)
    terms = _content_terms(text)
    signals: list[str] = []
    score = 1.0
    if any(term.isdigit() for term in terms):
        score += 2.0
        signals.append("number")
    if _UPPER_ENTITY_RE.search(text):
        score += 1.0
        signals.append("entity")
    visual = [term for term in terms if term in _VISUAL_TERMS]
    if visual:
        score += 1.5 * min(len(visual), 2)
        signals.append("visual_term")
    if len(terms) >= 3:
        score += 1.0
        signals.append("rich_terms")
    if "?" in text or "!" in text:
        score += 1.0
        signals.append("emphasis")
    return score, terms, signals


_fold = fold_text


_STOPWORDS_FOLDED = {_fold(term) for term in _STOPWORDS} | {
    "coisa",
    "gente",
    "pior",
    "propria",
    "fora",
    "entao",
    "porque",
    "agora",
    "assim",
    "quando",
    "onde",
    "sobre",
    "muito",
    "mais",
    "menos",
    "tudo",
    "nada",
    "tipo",
    "fala",
    "falava",
    "falando",
    "usando",
    "fazendo",
    "vamos",
    "pode",
    "quer",
    "sabe",
    "hoje",
    "sempre",
    "nunca",
    "depois",
    "antes",
    "ainda",
    "melhor",
}
_VISUAL_FOLDED = {_fold(term) for term in _VISUAL_TERMS}


def _clean_token(word: str) -> str:
    return word.strip(".,;:!?\"'()[]{}")


_TECH_ACRONYMS = {"ia", "ai", "api", "gpu", "llm", "sql", "svg", "cli"}


def _is_valid_anchor_word(word: str) -> bool:
    """True for alphabetic anchors (len >= 3) or known tech acronyms.

    Rejects punctuation/digit artefacts such as ".5", ".168" or "3,"
    (cleaned to pure digits) and one-letter tokens.
    """
    folded = _fold(_clean_token(word))
    if not folded:
        return False
    if folded in _TECH_ACRONYMS:
        return True
    if not any(character.isalpha() for character in folded):
        return False
    letters = sum(1 for character in folded if character.isalpha())
    return letters >= 3 and letters == len(folded)


def _pick_anchor_word(sentence: EditedSentence) -> EditedWord | None:
    """Best visual/entity anchor word (never a stopword), or None."""
    best: EditedWord | None = None
    best_key: tuple[int, int, int, int] | None = None
    for index, word in enumerate(sentence.words):
        cleaned = _clean_token(word.word)
        if not _is_valid_anchor_word(cleaned):
            continue
        folded = _fold(cleaned)
        if word.word.casefold() in _STOPWORDS:
            continue
        if folded in _STOPWORDS_FOLDED:
            continue
        visual = 1 if folded in _VISUAL_FOLDED else 0
        entity = 1 if (
            index > 0 and word.word[:1].isupper()
        ) or _UPPER_ENTITY_RE.fullmatch(cleaned) else 0
        key = (visual, entity, len(folded), index)
        if best_key is None or key > best_key:
            best_key = key
            best = word
    return best



def _covered_text(
    transcript: EditedTranscript,
    start: float,
    end: float,
) -> str:
    words: list[str] = []
    for sentence in transcript.sentences:
        for word in sentence.words:
            if (
                word.edited_start_sec < end
                and word.edited_end_sec > start
            ):
                words.append(word.word)
    return " ".join(words)


def _anchor_fields(
    transcript: EditedTranscript,
    sentence: EditedSentence,
    start: float,
    end: float,
) -> tuple[str, float, str]:
    covered = _covered_text(transcript, start, end)
    anchor = _pick_anchor_word(sentence)
    if anchor is not None:
        return anchor.word, float(anchor.edited_start_sec), covered
    terms = [
        term
        for term in _content_terms(_sentence_text(sentence))
        if _is_valid_anchor_word(term)
    ]
    midpoint = (start + end) / 2.0
    fallback_sec = midpoint
    for word in sentence.words:
        if word.edited_start_sec <= midpoint < word.edited_end_sec:
            fallback_sec = float(word.edited_start_sec)
            break
    return (terms[0] if terms else ""), fallback_sec, covered


_PT_EN_TERMS: dict[str, str] = {
    "academia": "gym",
    "agua": "water",
    "animal": "animal",
    "arvore": "tree",
    "aviao": "airplane",
    "barco": "boat",
    "bicicleta": "bicycle",
    "cafe": "coffee",
    "café": "coffee",
    "carro": "car",
    "carros": "cars",
    "casa": "house",
    "cachorro": "dog",
    "celular": "smartphone",
    "ceu": "sky",
    "céu": "sky",
    "chuva": "rain",
    "cidade": "city",
    "codigo": "code",
    "comida": "food",
    "computador": "computer",
    "corrida": "running",
    "crianca": "child",
    "criança": "child",
    "dados": "data",
    "dia": "day",
    "dinheiro": "money",
    "drone": "drone",
    "equipe": "team",
    "escritorio": "office",
    "escritório": "office",
    "esporte": "sport",
    "estrada": "road",
    "floresta": "forest",
    "fogo": "fire",
    "gato": "cat",
    "grafico": "chart",
    "gráfico": "chart",
    "inteligencia": "intelligence",
    "internet": "internet",
    "janela": "window",
    "livro": "book",
    "loja": "store",
    "luz": "light",
    "mapa": "map",
    "mar": "sea",
    "mercado": "market",
    "mesa": "desk",
    "montanha": "mountain",
    "musica": "music",
    "música": "music",
    "neve": "snow",
    "notebook": "laptop",
    "noite": "night",
    "oceano": "ocean",
    "parque": "park",
    "pessoa": "person",
    "pessoas": "people",
    "praia": "beach",
    "predio": "building",
    "prédio": "building",
    "programacao": "programming",
    "robo": "robot",
    "robô": "robot",
    "satelite": "satellite",
    "servidor": "server",
    "servidores": "servers",
    "show": "concert",
    "software": "software",
    "tela": "screen",
    "tecnologia": "technology",
    "trem": "train",
    "treino": "training",
    "viagem": "travel",
    "empresa": "company office building",
    "negocio": "business meeting office",
    "trabalho": "person working office laptop",
    "familia": "family home smiling",
    "escola": "school classroom students",
    "universidade": "university campus students",
    "hospital": "hospital medical team",
    "medico": "doctor medical consultation",
    "video": "video camera filming",
    "foto": "photography camera lens",
    "festa": "party celebration people",
    "restaurante": "restaurant food table",
    "rua": "city street traffic",
    "transito": "traffic city street",
    "onibus": "bus city transport",
    "metro": "subway train station",
    "jornal": "newspaper reading news",
    "noticia": "news studio presenter",
    "livros": "books stack reading",
    "criancas": "children playing park",
    "praca": "city square people",
}

_CONCEPT_QUERIES: tuple[tuple[str, str], ...] = (
    ("corrida de ia", "artificial intelligence chip technology"),
    ("centro de dados", "data center server room"),
    ("sala de servidores", "data center server room"),
    ("data center", "data center server room"),
    ("inteligencia artificial", "artificial intelligence technology"),
    ("chip", "microchip processor technology"),
    ("processador", "microchip processor technology"),
    ("robo", "robot artificial intelligence"),
    ("em casa", "home interior living room"),
    ("equipe", "office laptop team"),
    ("escritorio", "office laptop team"),
    ("notebook", "person using laptop office"),
    ("trabalhando", "office laptop team"),
    ("praia", "beach ocean waves"),
    ("montanha", "mountain landscape nature"),
    ("floresta", "forest nature trees"),
    ("cidade", "city skyline streets"),
    ("carro", "car driving road"),
    ("viagem", "travel landscape journey"),
)

_BLOCKED_QUERIES = frozenset(
    {
        "b-roll footage",
        "day footage",
        "house footage",
        "running footage",
        "stock footage",
        "technology innovation",
        "abstract background",
    }
)
_FALLBACK_QUERY = "daily life scene"

_GENERIC_BANNED_QUERIES = frozenset(
    {
        "person",
        "people",
        "man",
        "woman",
        "human",
        "thing",
        "tech",
        "technology",
        "ai",
        "data",
        "work",
        "business",
        "money",
        "world",
        "time",
        "life",
        "video",
        "image",
        "system",
        "pessoa",
        "pessoas",
        "tecnologia",
        "trabalho",
        "dinheiro",
        "mundo",
        "tempo",
    }
)

_GENERIC_BANNED_FOLDED = frozenset(
    _fold(term) for term in _GENERIC_BANNED_QUERIES
)

_SCENE_RULES: tuple[tuple[tuple[str, ...], str], ...] = (
    (
        ("codigo", "code", "terminal", "progamacao", "programming",
         "python", "script", "console"),
        "programmer coding dark monitor",
    ),
    (
        ("aviao", "airplane", "plane", "voo", "flight"),
        "commercial airplane takeoff runway",
    ),
    (
        ("carteira", "wallet", "dinheiro", "money", "financ",
         "conta", "coins", "moedas"),
        "empty wallet coins wooden table",
    ),
    (
        ("seguranca", "cybersecurity", "risco", "security", "hack"),
        "cybersecurity server room rack",
    ),
    (
        ("robo", "robot", "inteligencia artificial",
         "artificial intelligence"),
        "robotic arm laboratory closeup",
    ),
    (
        ("dados", "data center", "servidor", "server"),
        "data center server room",
    ),
    (
        ("person", "people", "pessoa", "pessoas", "human", "humanos"),
        "portrait person natural light",
    ),
    (
        ("woman", "mulher"),
        "woman smiling portrait sunlight",
    ),
    (
        ("man", "homem"),
        "man working laptop office",
    ),
    (
        ("casa", "home", "sala", "quarto"),
        "home interior living room",
    ),
    (
        ("cidade", "city"),
        "city skyline streets aerial",
    ),
    (
        ("praia", "beach"),
        "beach ocean waves sunset",
    ),
    (
        ("montanha", "mountain"),
        "mountain landscape nature trail",
    ),
    (
        ("carro", "car"),
        "car driving road trip",
    ),
    (
        ("trabalho", "work", "escritorio", "office"),
        "person working laptop office",
    ),
    (
        ("tecnologia", "technology", "tech", "sistema", "system"),
        "technology circuit board macro",
    ),
)


def _scene_for_folded(folded_text: str) -> str | None:
    """Concrete 2-4 word EN scene for folded text, by keyword."""
    padded = f" {_fold(folded_text)} "
    for keys, scene in _SCENE_RULES:
        for key in keys:
            if f" {key} " in padded or key in padded:
                return scene
    return None


def _ensure_concrete_queries(
    queries: list[str],
    folded_text: str,
) -> list[str]:
    """Guarantee >= 2 concrete words and zero banned single terms."""
    out: list[str] = []
    for query in queries:
        if query in out:
            continue
        folded = _fold(query)
        words = query.split()
        if folded in _GENERIC_BANNED_FOLDED:
            scene = _scene_for_folded(folded_text) or _scene_for_folded(
                folded
            )
            if scene and scene not in out:
                out.append(scene)
            continue
        if len(words) < 2:
            scene = _scene_for_folded(folded) or _scene_for_folded(
                folded_text
            )
            expanded = scene or f"{query} closeup view"
            if expanded not in out:
                out.append(expanded)
            continue
        out.append(query)
    if not out:
        scene = _scene_for_folded(folded_text)
        out.append(scene or _FALLBACK_QUERY)
    return out[:3]


def _queries(
    terms: list[str],
    text: str,
    anchor_word: str = "",
    covered_text: str = "",
) -> list[str]:
    """Derive 1-3 short English visual-noun queries (never generics)."""
    queries: list[str] = []
    folded_text = _fold(f"{text} {covered_text}")
    for phrase, english in _CONCEPT_QUERIES:
        if phrase in folded_text and english not in queries:
            queries.append(english)
    nouns: list[str] = []

    def _add_noun(raw: str, *, allow_untranslated: bool = False) -> None:
        folded = _fold(_clean_token(raw))
        if not folded or folded in _STOPWORDS_FOLDED:
            return
        english = _PT_EN_TERMS.get(folded)
        noun = english or (
            folded
            if allow_untranslated and _is_valid_anchor_word(raw)
            else ""
        )
        if noun and noun not in nouns:
            nouns.append(noun)

    covered_terms = _content_terms(covered_text)
    if anchor_word:
        _add_noun(anchor_word)
    for term in covered_terms:
        _add_noun(term)
    for term in terms:
        _add_noun(term)
    if len(nouns) < 2:
        # No EN dictionary coverage for these terms: fall back to the
        # original nominal terms so the slot still gets a real query.
        if anchor_word:
            _add_noun(anchor_word, allow_untranslated=True)
        for term in covered_terms:
            _add_noun(term, allow_untranslated=True)
        for term in terms:
            _add_noun(term, allow_untranslated=True)
    if len(nouns) >= 2:
        queries.append(f"{nouns[0]} {nouns[1]}")
    queries.extend(nouns)
    cleaned: list[str] = []
    for query in queries:
        if query.casefold() in _BLOCKED_QUERIES or query in cleaned:
            continue
        cleaned.append(query)
    if not cleaned:
        cleaned.append(_FALLBACK_QUERY)
    return _ensure_concrete_queries(cleaned, folded_text)



def _interval_distance(
    first_start: float,
    first_end: float,
    second_start: float,
    second_end: float,
) -> float:
    if first_end <= second_start:
        return second_start - first_end
    if second_end <= first_start:
        return first_start - second_end
    return 0.0


_MOTIONS: tuple[KenBurnsMotion, ...] = (
    "zoom_in",
    "pan_left",
    "zoom_out",
    "pan_right",
)


def _clamp_start(
    wanted: float,
    *,
    half_start: float,
    half_end: float,
    slot_duration_sec: float,
) -> float:
    latest = half_end - slot_duration_sec
    if latest < half_start:
        return half_start
    return max(half_start, min(wanted, latest))


def _make_slot(
    *,
    start: float,
    end: float,
    kind: BrollKind,
    motion: KenBurnsMotion,
    text: str,
    terms: list[str],
    score: float,
    signals: list[str],
    anchor_word: str = "",
    anchor_word_sec: float = 0.0,
    covered_text: str = "",
) -> BrollSlotSuggestion:
    if anchor_word:
        anchor_word_sec = min(max(anchor_word_sec, start), end)
    return BrollSlotSuggestion(
        start_sec=start,
        end_sec=end,
        spoken_context=text,
        suggested_queries=_queries(terms, text, anchor_word, covered_text),
        recommended_kind=kind,
        suggested_motion=motion,
        score=score,
        signals=signals,
        anchor_word=anchor_word,
        anchor_word_sec=anchor_word_sec,
        covered_text=covered_text,
    )


def _effective_slot_duration(
    start: float,
    anchor: EditedWord | None,
    *,
    slot_duration_sec: float,
    variable_pacing: bool,
    min_slot_duration_sec: float,
    max_slot_duration_sec: float,
) -> float:
    """Sentence-arc duration clamped to the pacing bounds."""
    if not variable_pacing or anchor is None:
        return slot_duration_sec
    raw = anchor.edited_end_sec + 1.4 - start
    return max(
        float(min_slot_duration_sec),
        min(float(max_slot_duration_sec), raw),
    )

def _best_slot_in_half(
    transcript: EditedTranscript,
    *,
    half_start: float,
    half_end: float,
    kind: BrollKind,
    motion: KenBurnsMotion,
    slot_duration_sec: float,
    skip_initial_sec: float,
    pre_roll_sec: float = 0.15,
    variable_pacing: bool = True,
    min_slot_duration_sec: float = 2.5,
    max_slot_duration_sec: float = 5.5,
    avoid_sentence_start: float | None = None,
) -> BrollSlotSuggestion | None:
    allow_start = max(half_start, min(skip_initial_sec, half_end))
    best: tuple[float, EditedSentence, list[str], list[str]] | None = None
    fallback: tuple[float, EditedSentence, list[str], list[str]] | None = None
    for sentence in transcript.sentences:
        if sentence.edited_end_sec <= allow_start:
            continue
        if sentence.edited_start_sec >= half_end:
            continue
        score, terms, signals = _score(sentence)
        candidate_key = (score, -sentence.edited_start_sec)
        entry = (score, sentence, terms, signals)
        is_avoided = (
            avoid_sentence_start is not None
            and abs(
                float(sentence.edited_start_sec)
                - float(avoid_sentence_start)
            )
            < 0.01
        )
        target = fallback if is_avoided else best
        current = target
        if current is None or candidate_key > (
            current[0],
            -current[1].edited_start_sec,
        ):
            if is_avoided:
                fallback = entry
            else:
                best = entry
    if best is None:
        best = fallback
    if best is None:
        return None
    score, sentence, terms, signals = best
    anchor = _pick_anchor_word(sentence)
    sentence_floor = float(sentence.edited_start_sec)
    wanted = (
        max(sentence_floor, anchor.edited_start_sec - pre_roll_sec)
        if anchor is not None
        else sentence_floor
    )
    lower_bound = max(allow_start, sentence_floor)
    start = _clamp_start(
        max(wanted, lower_bound),
        half_start=lower_bound,
        half_end=half_end,
        slot_duration_sec=slot_duration_sec,
    )
    effective = _effective_slot_duration(
        start,
        anchor,
        slot_duration_sec=slot_duration_sec,
        variable_pacing=variable_pacing,
        min_slot_duration_sec=min_slot_duration_sec,
        max_slot_duration_sec=max_slot_duration_sec,
    )
    end = max(start + effective, start)
    if anchor is not None:
        end = max(end, anchor.edited_end_sec + 1.0)
    end = min(end, half_end)
    if end <= start:
        return None
    anchor_word, anchor_sec, covered = _anchor_fields(
        transcript, sentence, start, end
    )
    return _make_slot(
        start=start,
        end=end,
        kind=kind,
        motion=motion,
        text=_sentence_text(sentence),
        terms=terms,
        score=score,
        signals=signals,
        anchor_word=anchor_word,
        anchor_word_sec=anchor_sec,
        covered_text=covered,
    )


def _anchor_slot(
    transcript: EditedTranscript,
    *,
    half_start: float,
    half_end: float,
    kind: BrollKind,
    motion: KenBurnsMotion,
    slot_duration_sec: float,
    skip_initial_sec: float,
    pre_roll_sec: float = 0.15,
    variable_pacing: bool = True,
    min_slot_duration_sec: float = 2.5,
    max_slot_duration_sec: float = 5.5,
) -> BrollSlotSuggestion | None:
    allow_start = max(half_start, min(skip_initial_sec, half_end))
    if half_end <= allow_start:
        return None
    center = (half_start + half_end) / 2.0
    overlapping = [
        sentence
        for sentence in transcript.sentences
        if sentence.edited_start_sec <= center < sentence.edited_end_sec
    ]
    sentence = overlapping[0] if overlapping else None
    anchor = _pick_anchor_word(sentence) if sentence else None
    sentence_floor = (
        float(sentence.edited_start_sec) if sentence is not None else allow_start
    )
    wanted = (
        max(sentence_floor, anchor.edited_start_sec - pre_roll_sec)
        if anchor is not None
        else center - slot_duration_sec / 2.0
    )
    lower_bound = max(allow_start, sentence_floor)
    start = _clamp_start(
        max(wanted, lower_bound),
        half_start=lower_bound,
        half_end=half_end,
        slot_duration_sec=slot_duration_sec,
    )
    effective = _effective_slot_duration(
        start,
        anchor,
        slot_duration_sec=slot_duration_sec,
        variable_pacing=variable_pacing,
        min_slot_duration_sec=min_slot_duration_sec,
        max_slot_duration_sec=max_slot_duration_sec,
    )
    end = start + effective
    if anchor is not None:
        end = max(end, anchor.edited_end_sec + 1.0)
    end = min(end, half_end)
    if end <= start:
        return None
    text = _sentence_text(sentence) if sentence else ""
    terms = _content_terms(text)
    if sentence is not None:
        anchor_word, anchor_sec, covered = _anchor_fields(
            transcript, sentence, start, end
        )
    else:
        anchor_word, anchor_sec, covered = "", center, ""
    return _make_slot(
        start=start,
        end=end,
        kind=kind,
        motion=motion,
        text=text,
        terms=terms,
        score=0.5,
        signals=["density_anchor"],
        anchor_word=anchor_word,
        anchor_word_sec=anchor_sec,
        covered_text=covered,
    )


def _truncate_balanced(
    slots: list[BrollSlotSuggestion],
    max_slots: int,
) -> list[BrollSlotSuggestion]:
    if max_slots <= 0 or len(slots) <= max_slots:
        return slots
    videos = [s for s in slots if s.recommended_kind == "video"]
    images = [s for s in slots if s.recommended_kind == "image"]
    result: list[BrollSlotSuggestion] = []
    video_index = 0
    image_index = 0
    while len(result) < max_slots:
        prefer_video = len(result) % 2 == 0
        if prefer_video and video_index < len(videos):
            result.append(videos[video_index])
            video_index += 1
        elif image_index < len(images):
            result.append(images[image_index])
            image_index += 1
        elif video_index < len(videos):
            result.append(videos[video_index])
            video_index += 1
        else:
            break
    return sorted(result, key=lambda item: item.start_sec)


def _paired_slots(
    transcript: EditedTranscript,
    *,
    duration: float,
    density_sec: float,
    min_gap_sec: float,
    slot_duration_sec: float,
    skip_initial_sec: float,
    pre_roll_sec: float = 0.15,
    variable_pacing: bool = True,
    min_slot_duration_sec: float = 2.5,
    max_slot_duration_sec: float = 5.5,
) -> list[BrollSlotSuggestion]:
    if duration >= density_sec:
        full_windows = int(math.floor(duration / density_sec))
        tail_sec = duration - full_windows * density_sec
        window_count = max(
            1,
            full_windows + (1 if tail_sec >= 20.0 else 0),
        )
    else:
        window_count = 1
    paired: list[BrollSlotSuggestion] = []
    for window in range(window_count):
        window_start = window * density_sec
        window_end = min((window + 1) * density_sec, duration)
        if window_end <= window_start:
            continue
        midpoint = (window_start + window_end) / 2.0
        halves: list[tuple[BrollKind, float, float, KenBurnsMotion]] = [
            (
                "video",
                window_start,
                midpoint,
                _MOTIONS[(window * 2) % len(_MOTIONS)],
            ),
            (
                "image",
                midpoint,
                window_end,
                _MOTIONS[(window * 2 + 1) % len(_MOTIONS)],
            ),
        ]
        _avoid_start: float | None = None
        for kind, half_start, half_end, motion in halves:
            slot = _best_slot_in_half(
                transcript,
                avoid_sentence_start=_avoid_start,
                half_start=half_start,
                half_end=half_end,
                kind=kind,
                motion=motion,
                slot_duration_sec=slot_duration_sec,
                skip_initial_sec=skip_initial_sec,
                pre_roll_sec=pre_roll_sec,
                variable_pacing=variable_pacing,
                min_slot_duration_sec=min_slot_duration_sec,
                max_slot_duration_sec=max_slot_duration_sec,
            )
            if slot is None:
                slot = _anchor_slot(
                    transcript,
                    half_start=half_start,
                    half_end=half_end,
                    kind=kind,
                    motion=motion,
                    slot_duration_sec=slot_duration_sec,
                    skip_initial_sec=skip_initial_sec,
                    pre_roll_sec=pre_roll_sec,
                )
            if slot is None:
                continue
            if kind == "video":
                _anchor_sentence = _sentence_at(
                    transcript, float(slot.anchor_word_sec)
                )
                if _anchor_sentence is not None:
                    _avoid_start = float(
                        _anchor_sentence.edited_start_sec
                    )
            if paired:
                previous = paired[-1]
                distance = _interval_distance(
                    previous.start_sec,
                    previous.end_sec,
                    slot.start_sec,
                    slot.end_sec,
                )
                if distance < min_gap_sec:
                    shifted_start = previous.end_sec + min_gap_sec
                    shifted_end = shifted_start + (
                        slot.end_sec - slot.start_sec
                    )
                    if shifted_end <= half_end:
                        slot = slot.model_copy(
                            update={
                                "start_sec": shifted_start,
                                "end_sec": shifted_end,
                                "covered_text": _covered_text(
                                    transcript, shifted_start, shifted_end
                                ),
                            }
                        )
            paired.append(slot)
    return sorted(paired, key=lambda item: item.start_sec)


def _legacy_slots(
    transcript: EditedTranscript,
    *,
    max_slots: int,
    min_gap_sec: float,
    slot_duration_sec: float,
    skip_initial_sec: float,
    pre_roll_sec: float = 0.15,
    variable_pacing: bool = True,
    min_slot_duration_sec: float = 2.5,
    max_slot_duration_sec: float = 5.5,
) -> list[BrollSlotSuggestion]:
    duration = transcript.edited_duration_sec
    candidates: list[BrollSlotSuggestion] = []
    for sentence in transcript.sentences:
        if sentence.edited_start_sec < skip_initial_sec:
            continue
        anchor = _pick_anchor_word(sentence)
        sentence_floor = float(sentence.edited_start_sec)
        wanted = (
            max(sentence_floor, anchor.edited_start_sec - pre_roll_sec)
            if anchor is not None
            else sentence_floor
        )
        start = max(sentence_floor, min(wanted, duration))
        effective = _effective_slot_duration(
            start,
            anchor,
            slot_duration_sec=slot_duration_sec,
            variable_pacing=variable_pacing,
            min_slot_duration_sec=min_slot_duration_sec,
            max_slot_duration_sec=max_slot_duration_sec,
        )
        end = start + effective
        if anchor is not None:
            end = max(end, anchor.edited_end_sec + 1.0)
        end = min(end, duration)
        if end <= start:
            continue
        text = _sentence_text(sentence)
        score, terms, signals = _score(sentence)
        kind = (
            "video"
            if "visual_term" in signals or score >= 3.0
            else "image"
        )
        anchor_word, anchor_sec, covered = _anchor_fields(
            transcript, sentence, start, end
        )
        candidates.append(
            _make_slot(
                start=start,
                end=end,
                kind=kind,
                motion="zoom_in",
                text=text,
                terms=terms,
                score=score,
                signals=signals,
                anchor_word=anchor_word,
                anchor_word_sec=anchor_sec,
                covered_text=covered,
            )
        )
    cap = max_slots if max_slots > 0 else len(candidates)
    selected: list[BrollSlotSuggestion] = []
    for candidate in sorted(
        candidates,
        key=lambda item: (-item.score, item.start_sec),
    ):
        if len(selected) >= cap:
            break
        if any(
            _interval_distance(
                candidate.start_sec,
                candidate.end_sec,
                chosen.start_sec,
                chosen.end_sec,
            )
            < min_gap_sec
            for chosen in selected
        ):
            continue
        selected.append(candidate)
    ordered = sorted(selected, key=lambda item: item.start_sec)
    return [
        slot.model_copy(
            update={
                "suggested_motion": _MOTIONS[index % len(_MOTIONS)]
            }
        )
        for index, slot in enumerate(ordered)
    ]


def _screen_windows(
    scene_map: SceneMap | None,
) -> list[tuple[float, float]]:
    if scene_map is None:
        return []
    return [
        (float(segment.start_sec), float(segment.end_sec))
        for segment in scene_map.segments
        if segment.is_screen_recording
        and segment.end_sec > segment.start_sec
    ]


def _drop_screen_slots(
    slots: list[BrollSlotSuggestion],
    scene_map: SceneMap | None,
    *,
    avoid_screen_recording: bool,
    warnings_out: list[str] | None = None,
) -> list[BrollSlotSuggestion]:
    if not avoid_screen_recording:
        return slots
    windows = _screen_windows(scene_map)
    if not windows:
        return slots
    kept = [
        slot
        for slot in slots
        if not any(
            slot.start_sec < end and slot.end_sec > start
            for start, end in windows
        )
    ]
    if len(kept) < len(slots) and warnings_out is not None:
        if "broll_skipped_screen_recording_windows" not in warnings_out:
            warnings_out.append("broll_skipped_screen_recording_windows")
    return kept


def _drop_occupancy_slots(
    slots: list[BrollSlotSuggestion],
    occupancy: Any,
) -> list[BrollSlotSuggestion]:
    """Drop slots overlapping ``v1_camera_fx`` occupancy windows."""
    if occupancy is None:
        return slots
    try:
        windows = occupancy.intervals(tracks=["v1_camera_fx"])
    except Exception:  # noqa: BLE001 - occupancy is best-effort
        return slots
    if not windows:
        return slots
    return [
        slot
        for slot in slots
        if not any(
            slot.start_sec < end and slot.end_sec > start
            for start, end in windows
        )
    ]


def suggest_broll_slots(
    transcript: EditedTranscript,
    *,
    max_slots: int = 0,
    min_gap_sec: float = 10.0,
    slot_duration_sec: float = 4.0,
    skip_initial_sec: float = 2.0,
    density_sec: float = 45.0,
    pair_video_and_image: bool = True,
    pre_roll_sec: float = 0.15,
    variable_pacing: bool = True,
    min_slot_duration_sec: float = 2.5,
    max_slot_duration_sec: float = 5.5,
    scene_map: SceneMap | None = None,
    avoid_screen_recording: bool = True,
    warnings_out: list[str] | None = None,
    occupancy: Any = None,
    coverage_mode: str = "sparse",
    slots_per_45s: int = 2,
) -> list[BrollSlotSuggestion]:
    """Suggest deterministic B-roll windows from edited sentences.

    With ``pair_video_and_image=True`` (default) every ``density_sec``
    window yields one ``video`` slot in its first half and one ``image``
    slot in its second half, guaranteeing at least that density.
    ``max_slots=0`` means unlimited (density-based); a positive value
    truncates keeping video/image balance.
    """
    if max_slots < 0:
        raise ValueError("invalid_max_slots")
    if slot_duration_sec <= 0:
        raise ValueError("invalid_slot_duration")
    if min_gap_sec < 0:
        raise ValueError("invalid_min_gap")
    if density_sec <= 0:
        raise ValueError("invalid_density")
    pre_roll_sec = max(0.0, min(0.35, float(pre_roll_sec)))
    if (
        min_slot_duration_sec < 0
        or max_slot_duration_sec < min_slot_duration_sec
    ):
        raise ValueError("invalid_slot_duration_bounds")
    duration = float(transcript.edited_duration_sec)
    if duration <= 0:
        return []
    if coverage_mode == "off":
        return []
    if coverage_mode == "full_cover":
        return _full_cover_slots(
            transcript,
            min_slot_duration_sec=min_slot_duration_sec,
            max_slot_duration_sec=max_slot_duration_sec,
        )
    if coverage_mode == "dense":
        dense_slots = _dense_slots(
            transcript,
            density_sec=density_sec,
            slots_per_45s=max(1, int(slots_per_45s)),
            skip_initial_sec=skip_initial_sec,
            pre_roll_sec=pre_roll_sec,
            variable_pacing=variable_pacing,
            min_slot_duration_sec=min_slot_duration_sec,
            max_slot_duration_sec=max_slot_duration_sec,
        )
        dense_slots = _drop_screen_slots(
            dense_slots,
            scene_map,
            avoid_screen_recording=avoid_screen_recording,
            warnings_out=warnings_out,
        )
        dense_slots = _drop_occupancy_slots(dense_slots, occupancy)
        return _truncate_balanced(dense_slots, max_slots)
    if pair_video_and_image:
        slots = _paired_slots(
            transcript,
            duration=duration,
            density_sec=density_sec,
            min_gap_sec=min_gap_sec,
            slot_duration_sec=slot_duration_sec,
            skip_initial_sec=skip_initial_sec,
            pre_roll_sec=pre_roll_sec,
            variable_pacing=variable_pacing,
            min_slot_duration_sec=min_slot_duration_sec,
            max_slot_duration_sec=max_slot_duration_sec,
        )
        slots = _drop_screen_slots(
            slots,
            scene_map,
            avoid_screen_recording=avoid_screen_recording,
            warnings_out=warnings_out,
        )
        slots = _drop_occupancy_slots(slots, occupancy)
        return _truncate_balanced(slots, max_slots)
    legacy = _legacy_slots(
        transcript,
        max_slots=max_slots,
        min_gap_sec=min_gap_sec,
        slot_duration_sec=slot_duration_sec,
        skip_initial_sec=skip_initial_sec,
        pre_roll_sec=pre_roll_sec,
        variable_pacing=variable_pacing,
        min_slot_duration_sec=min_slot_duration_sec,
        max_slot_duration_sec=max_slot_duration_sec,
    )
    legacy = _drop_screen_slots(
        legacy,
        scene_map,
        avoid_screen_recording=avoid_screen_recording,
        warnings_out=warnings_out,
    )
    return _drop_occupancy_slots(legacy, occupancy)


def _dense_slots(
    transcript: EditedTranscript,
    *,
    density_sec: float,
    slots_per_45s: int,
    skip_initial_sec: float,
    pre_roll_sec: float,
    variable_pacing: bool,
    min_slot_duration_sec: float,
    max_slot_duration_sec: float,
) -> list[BrollSlotSuggestion]:
    """2-3 slots of min..max seconds per density window."""
    duration = float(transcript.edited_duration_sec)
    parts_n = max(1, min(4, int(slots_per_45s)))
    mid_duration = (min_slot_duration_sec + max_slot_duration_sec) / 2.0
    slots: list[BrollSlotSuggestion] = []
    window_start = 0.0
    window_index = 0
    while window_start < duration - 1e-9:
        window_end = min(duration, window_start + density_sec)
        window_len = window_end - window_start
        effective_parts = max(
            1,
            min(
                parts_n,
                int(window_len // max(1.0, min_slot_duration_sec)),
            ),
        )
        part_len = window_len / effective_parts
        for part in range(effective_parts):
            part_start = window_start + part * part_len
            part_end = window_start + (part + 1) * part_len
            kind: BrollKind = (
                "video"
                if (window_index * effective_parts + part) % 2 == 0
                else "image"
            )
            motion = _MOTIONS[
                (window_index * effective_parts + part)
                % len(_MOTIONS)
            ]
            slot = _best_slot_in_half(
                transcript,
                half_start=part_start,
                half_end=part_end,
                kind=kind,
                motion=motion,
                slot_duration_sec=mid_duration,
                skip_initial_sec=skip_initial_sec,
                pre_roll_sec=pre_roll_sec,
                variable_pacing=variable_pacing,
                min_slot_duration_sec=min_slot_duration_sec,
                max_slot_duration_sec=max_slot_duration_sec,
            )
            if slot is None:
                slot = _anchor_slot(
                    transcript,
                    half_start=part_start,
                    half_end=part_end,
                    kind=kind,
                    motion=motion,
                    slot_duration_sec=mid_duration,
                    skip_initial_sec=skip_initial_sec,
                    pre_roll_sec=pre_roll_sec,
                    variable_pacing=variable_pacing,
                    min_slot_duration_sec=min_slot_duration_sec,
                    max_slot_duration_sec=max_slot_duration_sec,
                )
            if slot is None:
                continue
            if (
                slot.end_sec - slot.start_sec
                < min_slot_duration_sec - 1e-9
            ):
                new_start = max(
                    part_start,
                    min(
                        slot.start_sec,
                        part_end - min_slot_duration_sec,
                    ),
                )
                new_end = min(
                    part_end, new_start + min_slot_duration_sec
                )
                slot = slot.model_copy(
                    update={
                        "start_sec": round(float(new_start), 6),
                        "end_sec": round(float(new_end), 6),
                    }
                )
            if slot.end_sec <= slot.start_sec:
                continue
            slots.append(slot)
        window_start = window_end
        window_index += 1
    return sorted(slots, key=lambda item: item.start_sec)


def _sentence_at(
    transcript: EditedTranscript,
    at_sec: float,
) -> EditedSentence | None:
    for sentence in transcript.sentences:
        if (
            sentence.edited_start_sec <= at_sec
            < sentence.edited_end_sec
        ):
            return sentence
    return None


def _full_cover_slots(
    transcript: EditedTranscript,
    *,
    min_slot_duration_sec: float,
    max_slot_duration_sec: float,
) -> list[BrollSlotSuggestion]:
    """Contiguous 100% coverage in min..max blocks (zero gaps)."""
    duration = float(transcript.edited_duration_sec)
    if duration <= 0:
        return []
    target = min(
        max(
            (min_slot_duration_sec + max_slot_duration_sec) / 2.0,
            min_slot_duration_sec,
        ),
        max_slot_duration_sec,
    )
    boundaries = [0.0]
    cursor = 0.0
    sentence_starts = sorted(
        float(sentence.edited_start_sec)
        for sentence in transcript.sentences
    )
    while cursor < duration - 1e-9:
        remaining = duration - cursor
        if remaining <= max_slot_duration_sec:
            end = duration
        else:
            end = cursor + target
            snapped = [
                point
                for point in sentence_starts
                if abs(point - end) <= 1.0
                and point > cursor + min_slot_duration_sec * 0.5
                and point < cursor + max_slot_duration_sec
            ]
            if snapped:
                end = min(
                    snapped,
                    key=lambda point: abs(point - end),
                )
            if duration - end < 3.0:
                end = duration
            end = max(end, cursor + min_slot_duration_sec)
            end = min(end, cursor + max_slot_duration_sec)
            if duration - end < 3.0:
                end = duration
        boundaries.append(round(float(end), 6))
        cursor = float(end)
    slots: list[BrollSlotSuggestion] = []
    for index in range(len(boundaries) - 1):
        block_start = boundaries[index]
        block_end = boundaries[index + 1]
        if block_end <= block_start:
            continue
        kind: BrollKind = "video" if index % 2 == 0 else "image"
        motion = _MOTIONS[index % len(_MOTIONS)]
        midpoint = (block_start + block_end) / 2.0
        sentence = _sentence_at(transcript, midpoint)
        if sentence is not None:
            anchor_word, anchor_sec, covered = _anchor_fields(
                transcript, sentence, block_start, block_end
            )
            text = _sentence_text(sentence)
            terms = _content_terms(text)
            score, _terms2, signals = _score(sentence)
        else:
            anchor_word, anchor_sec, covered = "", midpoint, ""
            text = _covered_text(transcript, block_start, block_end)
            terms = _content_terms(text)
            score, signals = 0.5, ["full_cover"]
        slot = _make_slot(
            start=block_start,
            end=block_end,
            kind=kind,
            motion=motion,
            text=text,
            terms=terms,
            score=score,
            signals=signals,
            anchor_word=anchor_word,
            anchor_word_sec=anchor_sec,
            covered_text=covered,
        )
        slots.append(
            slot.model_copy(update={"transition": "cut"})
        )
    return slots
```

## File: vf-broll/src/vf_broll/providers.py
```python
"""Free B-roll provider cascade with keyless fallbacks and safe downloads."""

from __future__ import annotations

import hashlib
import html
import json
import os
import re
import shutil
import threading
import time
import unicodedata
from collections.abc import Sequence
from pathlib import Path
from typing import Any, Literal
from urllib.parse import quote
from uuid import uuid4

import httpx
from PIL import Image, UnidentifiedImageError
from vf_core.approved_media import (
    ApprovedSourceMode,
    list_approved_media,
)
from vf_core.env import load_workspace_env
from vf_core.ffmpeg import CoreMediaError, probe_media
from vf_core.transcript import fold_text as _fold
from vf_core.video_cache import (
    is_shared_cache_disabled,
    resolve_shared_media_pool,
)
from vf_core.workspace import SearchCache, resolve_shared_cache_dir

from .models import BrollCandidate
from .slot_selector import _GENERIC_BANNED_FOLDED, _scene_for_folded

USER_AGENT = (
    "VFStudio/2.0 (https://github.com/ticosanjr/vf-studio; "
    "contact@bernardes.ai) httpx"
)
MAX_VIDEO_BYTES = 40 * 1024 * 1024
MAX_VIDEO_DURATION_SEC = 180.0
_UNSAFE_CONTENT_TERMS = (
    "shooting",
    "gunman",
    "murder",
    "homicide",
    "assassination",
    "massacre",
    "terrorist",
    "dead body",
    "corpse",
    "gore",
    "bloodshed",
    "cctv crime",
    "nsfw",
    "porn",
    "xxx",
    "nude",
    "naked",
    "prostitution",
    "red light district",
    "strip club",
    "execution",
    "suicide",
)
ARCHIVE_MAX_VIDEO_BYTES = MAX_VIDEO_BYTES
HTTP_TIMEOUT_SEC = 20.0
MIN_LONG_SIDE = 640
MIN_VIDEO_LONG_SIDE = 960
_SPACE_QUERY_TERMS = (
    "space",
    "nasa",
    "orbit",
    "satellite",
    "mars",
    "moon",
    "planet",
    "galaxy",
    "rocket",
    "astronaut",
    "earth",
    "solar",
    "cosmos",
    "iss",
    "telescope",
)
SearchKind = Literal["any", "video", "image"]
Orientation = Literal["landscape", "portrait", "any"]

VIDEO_EXTENSIONS = {".mp4", ".webm", ".mov", ".m4v"}
IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp"}
_OPENVERSE_LICENSES = ("cc0", "pdm", "by", "by-sa")
_WIKIMEDIA_API = "https://commons.wikimedia.org/w/api.php"
RETRY_STATUS_CODES = frozenset({429, 500, 502, 503, 504})
RETRY_DELAYS = (0.4, 1.2)
_RATE_LIMIT_THRESHOLD = 3
_MAX_BATCH_WARNINGS = 25


class _RateLimitBreaker:
    """Per-batch circuit breaker: opens after 3 HTTP 429 per provider."""

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._counts: dict[str, int] = {}
        self._open: set[str] = set()

    def is_open(self, provider: str) -> bool:
        with self._lock:
            return provider in self._open

    def record_rate_limit(self, provider: str) -> bool:
        """Count one 429 failure; True only on the transition to open."""
        with self._lock:
            if provider in self._open:
                return False
            self._counts[provider] = self._counts.get(provider, 0) + 1
            if self._counts[provider] >= _RATE_LIMIT_THRESHOLD:
                self._open.add(provider)
                return True
            return False


def _is_rate_limit_error(exc: BaseException) -> bool:
    response = getattr(exc, "response", None)
    return bool(
        isinstance(exc, httpx.HTTPStatusError)
        and response is not None
        and response.status_code == 429
    )


def _cap_batch_warnings(warnings: Sequence[str]) -> list[str]:
    """Deduplicate (order-preserving) and cap batch warnings at 25."""
    unique = list(dict.fromkeys(warnings))
    if len(unique) <= _MAX_BATCH_WARNINGS:
        return unique
    return unique[: _MAX_BATCH_WARNINGS - 1] + [
        "warnings_truncated_count"
    ]


def providers_status() -> dict[str, Any]:
    """Report optional API keys and the always-available keyless providers."""
    load_workspace_env()
    return {
        "pexels": {
            "configured": bool(os.environ.get("PEXELS_API_KEY")),
            "requires_key": True,
        },
        "pixabay": {
            "configured": bool(os.environ.get("PIXABAY_API_KEY")),
            "requires_key": True,
        },
        "openverse": {
            "configured": True,
            "requires_key": False,
        },
        "wikimedia": {
            "configured": True,
            "requires_key": False,
        },
        "archive": {
            "configured": True,
            "requires_key": False,
        },
        "nasa": {
            "configured": True,
            "requires_key": False,
        },
        "unsplash": {
            "configured": bool(os.environ.get("UNSPLASH_ACCESS_KEY")),
            "requires_key": True,
        },
        "coverr": {
            "configured": bool(os.environ.get("COVERR_API_KEY")),
            "requires_key": True,
        },
    }


def _build_client(
    transport: httpx.BaseTransport | None = None,
) -> httpx.Client:
    return httpx.Client(
        headers={
            "User-Agent": USER_AGENT,
            "Api-User-Agent": USER_AGENT,
        },
        timeout=HTTP_TIMEOUT_SEC,
        follow_redirects=True,
        transport=transport,
    )


def _request_with_retry(
    client: httpx.Client,
    url: str,
    *,
    params: dict[str, Any] | None = None,
    headers: dict[str, str] | None = None,
    retry_delays: Sequence[float] | None = None,
    timeout: float | None = None,
) -> httpx.Response:
    delays = list(RETRY_DELAYS if retry_delays is None else retry_delays)
    while True:
        try:
            request_kwargs: dict[str, Any] = {
                "params": params,
                "headers": headers,
            }
            if timeout is not None:
                request_kwargs["timeout"] = timeout
            response = client.get(url, **request_kwargs)
        except httpx.TimeoutException:
            if not delays:
                raise
            time.sleep(delays.pop(0))
            continue
        if response.status_code in RETRY_STATUS_CODES and delays:
            time.sleep(delays.pop(0))
            continue
        return response


def _get_json(
    client: httpx.Client,
    url: str,
    *,
    params: dict[str, Any] | None = None,
    headers: dict[str, str] | None = None,
    retry_delays: Sequence[float] | None = None,
) -> Any:
    response = _request_with_retry(
        client,
        url,
        params=params,
        headers=headers,
        retry_delays=retry_delays,
    )
    response.raise_for_status()
    return response.json()


def _orientation_matches(
    width: int,
    height: int,
    orientation: Orientation,
) -> bool:
    if orientation == "any" or width <= 0 or height <= 0:
        return True
    if orientation == "landscape":
        return width >= height
    return height > width


def _safe_stem(value: str) -> str:
    stem = re.sub(r"[^a-zA-Z0-9_-]+", "-", value).strip("-_")
    return (stem or "broll")[:60]


def _clean_source_url(value: object) -> str:
    """Drop truncated/malformed source URLs instead of propagating them."""
    text = str(value or "").strip()
    if not text or "..." in text:
        return ""
    if any(character.isspace() for character in text):
        return ""
    if not text.startswith(("http://", "https://")):
        return ""
    return text


def _fold_tokens(text: str) -> list[str]:
    folded = unicodedata.normalize("NFKD", text.casefold())
    folded = "".join(
        character
        for character in folded
        if not unicodedata.combining(character)
    )
    return [
        token
        for token in re.findall(r"[a-z0-9]+", folded)
        if len(token) >= 3
    ]


def _relevance_score(query: str, title: str) -> float:
    query_tokens = set(_fold_tokens(query))
    if not query_tokens:
        return 0.0
    title_tokens = set(_fold_tokens(title))
    matched = len(query_tokens & title_tokens)
    return matched / len(query_tokens)


def _resolution_bonus(width: int) -> float:
    """Deterministic image-resolution ranking bonus (tie-break)."""
    if width <= 0:
        return 0.0
    if width >= 1920:
        return 0.15
    if width >= 1280:
        return 0.07
    if width < 900:
        return -0.10
    return 0.0


def _license_version_from_text(raw: object) -> str:
    match = re.search(r"(\d+\.\d+)", str(raw or ""))
    return match.group(1) if match else ""


def _split_license_version(label: str) -> tuple[str, str]:
    match = re.match(r"^(.*?)\s+(\d+\.\d+(?:\.\d+)?)$", label.strip())
    if match:
        return match.group(1).strip(), match.group(2)
    return label.strip(), ""


def _clean_creator(raw: object) -> str:
    if isinstance(raw, (list, tuple)):
        raw = ", ".join(str(item) for item in raw if str(item).strip())
    text = re.sub(r"<[^>]+>", " ", str(raw or ""))
    text = " ".join(html.unescape(text).split())
    return text or "Unknown"


def _pexels_candidates(
    client: httpx.Client,
    query: str,
    kind: Literal["video", "image"],
    orientation: Orientation,
    limit: int,
) -> list[BrollCandidate]:
    key = os.environ.get("PEXELS_API_KEY", "")
    if not key:
        return []
    headers = {"Authorization": key}
    params: dict[str, Any] = {"query": query, "per_page": max(1, limit)}
    if orientation != "any":
        params["orientation"] = orientation
    if kind == "video":
        payload = _get_json(
            client,
            "https://api.pexels.com/videos/search",
            params=params,
            headers=headers,
        )
        candidates: list[BrollCandidate] = []
        for item in (payload.get("videos") or [])[:limit]:
            files = [
                entry
                for entry in item.get("video_files") or []
                if entry.get("link")
            ]
            if not files:
                continue
            chosen = max(
                files,
                key=lambda entry: (
                    entry.get("width") or 0,
                    entry.get("height") or 0,
                ),
            )
            user = item.get("user") or {}
            candidates.append(
                BrollCandidate(
                    candidate_id=f"pexels-video-{item.get('id')}",
                    kind="video",
                    provider="pexels",
                    title=f"Pexels video {item.get('id')}",
                    creator=str(user.get("name") or "") if isinstance(user, dict) else "",
                    license="Pexels License",
                    source_url=_clean_source_url(item.get("url")),
                    download_url=str(chosen["link"]),
                    width=int(chosen.get("width") or 0),
                    height=int(chosen.get("height") or 0),
                    duration_sec=float(item.get("duration") or 0.0),
                    query=query,
                )
            )
        return candidates
    payload = _get_json(
        client,
        "https://api.pexels.com/v1/search",
        params=params,
        headers=headers,
    )
    candidates = []
    for item in (payload.get("photos") or [])[:limit]:
        source = item.get("src") or {}
        url = (
            source.get("original")
            or source.get("large2x")
            or source.get("large")
        )
        if not url:
            continue
        candidates.append(
            BrollCandidate(
                candidate_id=f"pexels-image-{item.get('id')}",
                kind="image",
                provider="pexels",
                title=str(item.get("alt") or f"Pexels photo {item.get('id')}"),
                creator=str(item.get("photographer") or ""),
                license="Pexels License",
                source_url=_clean_source_url(item.get("url")),
                download_url=str(url),
                width=int(item.get("width") or 0),
                height=int(item.get("height") or 0),
                query=query,
            )
        )
    return candidates


def _pixabay_candidates(
    client: httpx.Client,
    query: str,
    kind: Literal["video", "image"],
    orientation: Orientation,
    limit: int,
    *,
    allow_ai_generated: bool = False,
) -> list[BrollCandidate]:
    key = os.environ.get("PIXABAY_API_KEY", "")
    if not key:
        return []
    per_page = max(1, min(limit, 200))
    if kind == "video":
        payload = _get_json(
            client,
            "https://pixabay.com/api/videos/",
            params={
                "key": key,
                "q": query,
                "per_page": per_page,
                "safesearch": "true",
            },
        )
        candidates: list[BrollCandidate] = []
        for item in (payload.get("hits") or [])[:limit]:
            if not allow_ai_generated and _is_ai_generated_item(
                item,
                str(item.get("tags") or ""),
                item.get("tags"),
            ):
                continue
            videos = item.get("videos") or {}
            chosen: dict[str, Any] | None = None
            for name in ("large", "medium", "small", "tiny"):
                entry = videos.get(name) or {}
                if entry.get("url"):
                    chosen = entry
                    break
            if chosen is None:
                continue
            candidates.append(
                BrollCandidate(
                    candidate_id=f"pixabay-video-{item.get('id')}",
                    kind="video",
                    provider="pixabay",
                    title=str(item.get("tags") or f"Pixabay video {item.get('id')}"),
                    creator=str(item.get("user") or ""),
                    license="Pixabay License",
                    source_url=_clean_source_url(item.get("pageURL")),
                    download_url=str(chosen["url"]),
                    width=int(chosen.get("width") or 0),
                    height=int(chosen.get("height") or 0),
                    duration_sec=float(item.get("duration") or 0.0),
                    query=query,
                )
            )
        return candidates
    params: dict[str, Any] = {
        "key": key,
        "q": query,
        "image_type": "photo",
        "per_page": per_page,
        "safesearch": "true",
    }
    if orientation == "landscape":
        params["orientation"] = "horizontal"
    elif orientation == "portrait":
        params["orientation"] = "vertical"
    payload = _get_json(
        client,
        "https://pixabay.com/api/",
        params=params,
    )
    candidates = []
    for item in (payload.get("hits") or [])[:limit]:
        if not allow_ai_generated and _is_ai_generated_item(
            item,
            str(item.get("tags") or ""),
            item.get("tags"),
        ):
            continue
        url = (
            item.get("fullHDURL")
            or item.get("imageURL")
            or item.get("largeImageURL")
        )
        if not url:
            continue
        candidates.append(
            BrollCandidate(
                candidate_id=f"pixabay-image-{item.get('id')}",
                kind="image",
                provider="pixabay",
                title=str(item.get("tags") or f"Pixabay image {item.get('id')}"),
                creator=str(item.get("user") or ""),
                license="Pixabay License",
                source_url=_clean_source_url(item.get("pageURL")),
                download_url=str(url),
                width=int(item.get("imageWidth") or 0),
                height=int(item.get("imageHeight") or 0),
                query=query,
            )
        )
    return candidates


def _openverse_candidates(
    client: httpx.Client,
    query: str,
    limit: int,
) -> list[BrollCandidate]:
    payload = _get_json(
        client,
        "https://api.openverse.org/v1/images/",
        params={
            "q": query,
            "license": ",".join(_OPENVERSE_LICENSES),
            "page_size": max(1, limit),
        },
    )
    candidates: list[BrollCandidate] = []
    for item in (payload.get("results") or [])[:limit]:
        license_name = str(item.get("license") or "").lower()
        url = item.get("url")
        if license_name not in _OPENVERSE_LICENSES or not url:
            continue
        candidates.append(
            BrollCandidate(
                candidate_id=f"openverse-{item.get('id')}",
                kind="image",
                provider="openverse",
                title=str(item.get("title") or query),
                creator=_clean_creator(item.get("creator")),
                license=license_name.upper(),
                license_version=str(
                    item.get("license_version")
                    or _license_version_from_text(item.get("license"))
                    or ""
                ),
                source_url=_clean_source_url(
                    item.get("foreign_landing_url")
                ),
                download_url=str(url),
                width=int(item.get("width") or 0),
                height=int(item.get("height") or 0),
                query=query,
            )
        )
    return candidates


def _wikimedia_candidates(
    client: httpx.Client,
    query: str,
    kind: Literal["video", "image"],
    limit: int,
) -> list[BrollCandidate]:
    filetype = "video" if kind == "video" else "bitmap"
    params = {
        "action": "query",
        "format": "json",
        "generator": "search",
        "gsrnamespace": 6,
        "gsrsearch": f"{query} filetype:{filetype}",
        "gsrlimit": max(1, limit),
        "prop": "imageinfo",
        "iiprop": "url|size|mime|extmetadata",
        "iilimit": 1,
    }
    info_key = "imageinfo"
    mime_prefix = "video/" if kind == "video" else "image/"
    payload = _get_json(client, _WIKIMEDIA_API, params=params)
    pages = (payload.get("query") or {}).get("pages") or {}
    candidates: list[BrollCandidate] = []
    for page in pages.values():
        infos = page.get(info_key) or []
        if not infos:
            continue
        info = infos[0]
        mime = str(info.get("mime") or "")
        url = info.get("url")
        if not mime.startswith(mime_prefix) or not url:
            continue
        metadata = info.get("extmetadata") or {}
        license_label, license_version = _split_license_version(
            str(
                (metadata.get("LicenseShortName") or {}).get("value")
                or "Wikimedia Commons"
            )
        )
        candidates.append(
            BrollCandidate(
                candidate_id=f"wikimedia-{page.get('pageid')}",
                kind=kind,
                provider="wikimedia",
                title=str(page.get("title") or query),
                creator=_clean_creator(
                    (metadata.get("Artist") or {}).get("value")
                    or (metadata.get("Credit") or {}).get("value")
                    or (metadata.get("Attribution") or {}).get("value")
                ),
                license=license_label,
                license_version=license_version,
                source_url=_clean_source_url(info.get("descriptionurl")),
                download_url=str(url),
                width=int(info.get("width") or 0),
                height=int(info.get("height") or 0),
                duration_sec=float(info.get("duration") or 0.0),
                query=query,
            )
        )
    return candidates


def _parse_ia_duration(raw: object) -> float:
    if isinstance(raw, bool) or raw is None:
        return 0.0
    if isinstance(raw, (int, float)):
        return float(raw)
    text = str(raw).strip()
    if not text:
        return 0.0
    if ":" in text:
        total = 0.0
        for part in text.split(":"):
            try:
                total = total * 60.0 + float(part)
            except ValueError:
                return 0.0
        return total
    try:
        return float(text)
    except ValueError:
        return 0.0


def _archive_license_label(raw: object) -> str | None:
    text = " ".join(str(raw or "").upper().split())
    if not text:
        return None
    if "NC" in text or "ND" in text:
        return None
    if (
        "PUBLICDOMAIN" in text
        or "PUBLIC DOMAIN" in text
        or "/ZERO/" in text
        or "CC0" in text
    ):
        return "CC0"
    if "CC-BY-SA" in text or "CC BY-SA" in text or text == "BY-SA":
        return "CC-BY-SA"
    if "CC-BY" in text or "CC BY" in text or text == "BY":
        return "CC-BY"
    return None


def _archive_video_candidates(
    client: httpx.Client,
    query: str,
    limit: int,
) -> list[BrollCandidate]:
    payload = _get_json(
        client,
        "https://archive.org/advancedsearch.php",
        params={
            "q": f"{query} AND mediatype:video",
            "fl[]": ["identifier", "title", "license", "duration"],
            "rows": max(1, limit),
            "page": "1",
            "output": "json",
        },
    )
    docs = ((payload.get("response") or {}).get("docs") or [])[:limit]
    candidates: list[BrollCandidate] = []
    for doc in docs:
        identifier = str(doc.get("identifier") or "")
        if not identifier:
            continue
        metadata_payload = _get_json(
            client,
            f"https://archive.org/metadata/{quote(identifier, safe='')}",
        )
        metadata = metadata_payload.get("metadata") or {}
        license_label = _archive_license_label(
            metadata.get("license") or doc.get("license")
        )
        if license_label is None:
            continue
        files = metadata_payload.get("files") or []

        def _mp4_size(entry: dict[str, Any]) -> int:
            try:
                return int(entry.get("size") or 0)
            except (TypeError, ValueError):
                return 0

        mp4_files = [
            entry
            for entry in files
            if str(entry.get("name") or "")
            .lower()
            .endswith(".mp4")
            and _mp4_size(entry) <= ARCHIVE_MAX_VIDEO_BYTES
        ]
        if not mp4_files:
            continue
        chosen = max(mp4_files, key=_mp4_size)
        filename = str(chosen.get("name") or "")
        if not filename:
            continue
        candidates.append(
            BrollCandidate(
                candidate_id=f"archive-{identifier}",
                kind="video",
                provider="archive",
                title=str(
                    metadata.get("title") or doc.get("title") or query
                ),
                creator=_clean_creator(
                    metadata.get("creator") or doc.get("creator")
                ),
                license=license_label,
                license_version=_license_version_from_text(
                    metadata.get("license") or doc.get("license")
                ),
                source_url=(
                    "https://archive.org/details/"
                    f"{quote(identifier, safe='')}"
                ),
                download_url=(
                    "https://archive.org/download/"
                    f"{quote(identifier, safe='')}/{quote(filename, safe='')}"
                ),
                duration_sec=_parse_ia_duration(
                    metadata.get("duration") or doc.get("duration")
                ),
                query=query,
            )
        )
    return candidates


def _nasa_video_candidates(
    client: httpx.Client,
    query: str,
    limit: int,
) -> list[BrollCandidate]:
    payload = _get_json(
        client,
        "https://images-api.nasa.gov/search",
        params={
            "q": query,
            "media_type": "video",
            "page_size": max(1, limit),
        },
    )
    items = ((payload.get("collection") or {}).get("items") or [])[:limit]
    candidates: list[BrollCandidate] = []
    for item in items:
        data_list = item.get("data") or []
        if not data_list:
            continue
        data = data_list[0]
        if str(data.get("media_type") or "video") != "video":
            continue
        nasa_id = str(data.get("nasa_id") or "")
        collection_url = str(item.get("href") or "")
        download_url = ""
        if collection_url.lower().endswith(".mp4"):
            download_url = collection_url
        elif collection_url:
            listing = _get_json(client, collection_url)
            urls = (
                [entry for entry in listing if isinstance(entry, str)]
                if isinstance(listing, list)
                else []
            )
            mp4_urls = [
                url for url in urls if url.lower().endswith(".mp4")
            ]
            preferred = [
                url for url in mp4_urls if "orig" in url.lower()
            ]
            chosen_pool = preferred or mp4_urls
            if chosen_pool:
                download_url = chosen_pool[0]
        if not download_url:
            continue
        candidates.append(
            BrollCandidate(
                candidate_id=f"nasa-{nasa_id or len(candidates)}",
                kind="video",
                provider="nasa",
                title=str(data.get("title") or query),
                creator=str(data.get("creator") or ""),
                license="Public Domain",
                source_url=(
                    f"https://images.nasa.gov/details/{quote(nasa_id, safe='')}"
                    if nasa_id
                    else collection_url
                ),
                download_url=download_url,
                duration_sec=0.0,
                query=query,
            )
        )
    return candidates


def _local_candidates(
    query: str,
    kind: Literal["video", "image"],
    orientation: Orientation,
    limit: int,
    local_media_dir: Path | str | None,
) -> list[BrollCandidate]:
    if not local_media_dir:
        return []
    root = Path(local_media_dir).expanduser()
    if not root.is_dir():
        return []
    extensions = VIDEO_EXTENSIONS if kind == "video" else IMAGE_EXTENSIONS
    candidates: list[BrollCandidate] = []
    for path in sorted(root.iterdir()):
        if len(candidates) >= limit:
            break
        if not path.is_file() or path.suffix.lower() not in extensions:
            continue
        try:
            if kind == "video":
                probe = probe_media(path)
                if not probe.has_video or probe.duration_sec <= 0:
                    continue
                width, height = probe.width, probe.height
                duration = probe.duration_sec
            else:
                with Image.open(path) as image:
                    image.load()
                    width, height = image.size
                duration = 0.0
        except (CoreMediaError, OSError, UnidentifiedImageError):
            continue
        if max(width, height) < MIN_LONG_SIDE:
            continue
        if not _orientation_matches(width, height, orientation):
            continue
        candidates.append(
            BrollCandidate(
                candidate_id=_safe_stem(f"local-{path.stem}"),
                kind=kind,
                provider="local",
                title=path.stem,
                license="local",
                source_url=str(path),
                download_url=str(path),
                local_path=str(path.resolve()),
                width=width,
                height=height,
                duration_sec=duration,
                query=query,
            )
        )
    return candidates


def _validate_image_file(
    path: Path,
    min_long_side: int,
) -> tuple[int, int]:
    try:
        with Image.open(path) as image:
            image.load()
            width, height = image.size
    except (UnidentifiedImageError, OSError) as exc:
        raise ValueError("invalid_image_asset") from exc
    if max(width, height) < min_long_side:
        raise ValueError("asset_below_min_resolution")
    return width, height


def _validate_video_file(
    path: Path,
    min_long_side: int,
) -> tuple[int, int, float]:
    try:
        probe = probe_media(path)
    except CoreMediaError as exc:
        raise ValueError("invalid_video_asset") from exc
    if not probe.has_video or probe.duration_sec <= 0:
        raise ValueError("invalid_video_asset")
    if max(probe.width, probe.height) < max(
        min_long_side, MIN_VIDEO_LONG_SIDE
    ):
        raise ValueError("asset_below_min_resolution")
    return probe.width, probe.height, probe.duration_sec


def _video_suffix(url: str) -> str:
    suffix = Path(url.split("?", 1)[0]).suffix.lower()
    return suffix if suffix in VIDEO_EXTENSIONS else ".mp4"


def _candidate_filename(candidate: BrollCandidate) -> str:
    stem = _safe_stem(candidate.candidate_id)
    if candidate.kind == "image":
        return f"{stem}.png"
    return f"{stem}{_video_suffix(candidate.download_url)}"


def _download_with_limit(
    client: httpx.Client,
    url: str,
    dest_tmp: Path,
    *,
    is_video: bool,
) -> int:
    if is_video:
        try:
            head = client.head(url, timeout=60.0)
        except httpx.HTTPError:
            head = None
        if head is not None and head.status_code < 400:
            length_header = head.headers.get("content-length")
            if length_header is not None:
                try:
                    declared = int(length_header)
                except ValueError:
                    declared = 0
                if declared > MAX_VIDEO_BYTES:
                    raise ValueError("broll_video_too_large")
    total = 0
    with client.stream("GET", url, timeout=60.0) as response:
        response.raise_for_status()
        with dest_tmp.open("wb") as handle:
            for chunk in response.iter_bytes():
                if not chunk:
                    continue
                total += len(chunk)
                if is_video and total > MAX_VIDEO_BYTES:
                    raise ValueError("broll_video_too_large")
                handle.write(chunk)
    return total


def _shared_downloads_dir(
    output_dir: Path,
    shared_cache_dir: str | Path | None,
) -> Path | None:
    """Shared downloads dir when a shared cache is active."""
    if shared_cache_dir is None and not os.environ.get(
        "VF_STUDIO_CACHE_DIR", ""
    ).strip():
        if is_shared_cache_disabled():
            return None
        return resolve_shared_media_pool("broll")
    return (
        resolve_shared_cache_dir(output_dir, shared_cache_dir)
        / "downloads"
    )


def _cached_download_file(
    downloads_dir: Path | None,
    filename: str,
) -> Path | None:
    if downloads_dir is None:
        return None
    candidate = downloads_dir / filename
    try:
        if candidate.is_file() and candidate.stat().st_size > 0:
            return candidate
    except OSError:
        return None
    return None


def _store_in_download_cache(
    downloads_dir: Path | None,
    filename: str,
    prepared: Path,
) -> None:
    if downloads_dir is None:
        return
    downloads_dir.mkdir(parents=True, exist_ok=True)
    dest = downloads_dir / filename
    temporary = downloads_dir / f".{filename}.{uuid4().hex}.tmp"
    try:
        shutil.copyfile(prepared, temporary)
        os.replace(temporary, dest)
    finally:
        temporary.unlink(missing_ok=True)


def _validated_candidate(
    candidate: BrollCandidate,
    destination_dir: Path,
    client: httpx.Client,
    *,
    min_long_side: int,
    orientation: Orientation,
    downloads_dir: Path | None = None,
) -> BrollCandidate:
    if candidate.provider == "local":
        local = Path(candidate.local_path or candidate.download_url)
        if not local.is_file():
            raise FileNotFoundError("broll_asset_missing")
        if candidate.kind == "image":
            width, height = _validate_image_file(local, min_long_side)
            duration = candidate.duration_sec
        else:
            width, height, duration = _validate_video_file(
                local,
                min_long_side,
            )
        if not _orientation_matches(width, height, orientation):
            raise ValueError("asset_orientation_mismatch")
        return candidate.model_copy(
            update={
                "local_path": str(local.resolve()),
                "width": width,
                "height": height,
                "duration_sec": duration,
            }
        )
    if not candidate.download_url:
        raise ValueError("missing_download_url")
    destination_dir.mkdir(parents=True, exist_ok=True)
    destination = destination_dir / _candidate_filename(candidate)
    temporary = destination.with_name(
        f"{destination.name}.tmp.{uuid4().hex}"
    )
    try:
        cached = _cached_download_file(
            downloads_dir, destination.name
        )
        if cached is not None:
            shutil.copyfile(cached, temporary)
        else:
            _download_with_limit(
                client,
                candidate.download_url,
                temporary,
                is_video=candidate.kind == "video",
            )
        if candidate.kind == "image":
            width, height = _validate_image_file(
                temporary,
                min_long_side,
            )
            if not _orientation_matches(width, height, orientation):
                raise ValueError("asset_orientation_mismatch")
            converted = destination.with_name(
                f"{destination.stem}.tmp.{uuid4().hex}.png"
            )
            try:
                with Image.open(temporary) as image:
                    image.convert("RGB").save(
                        converted,
                        format="PNG",
                    )
                converted.replace(destination)
            finally:
                converted.unlink(missing_ok=True)
            duration = candidate.duration_sec
        else:
            width, height, duration = _validate_video_file(
                temporary,
                min_long_side,
            )
            if duration > MAX_VIDEO_DURATION_SEC:
                raise ValueError("broll_video_too_long")
            if not _orientation_matches(width, height, orientation):
                raise ValueError("asset_orientation_mismatch")
            temporary.replace(destination)
        validated = candidate.model_copy(
            update={
                "local_path": str(destination.resolve()),
                "width": width,
                "height": height,
                "duration_sec": duration,
            }
        )
        _store_in_download_cache(
            downloads_dir, destination.name, destination
        )
        return validated
    finally:
        temporary.unlink(missing_ok=True)


def download_candidate(
    candidate: BrollCandidate,
    destination_dir: Path,
    *,
    transport: httpx.BaseTransport | None = None,
    min_long_side: int = MIN_LONG_SIDE,
    orientation: Orientation = "any",
    shared_cache_dir: str | Path | None = None,
) -> BrollCandidate:
    """Download and validate one candidate into ``destination_dir``."""
    dest_dir = Path(destination_dir)
    with _build_client(transport) as client:
        return _validated_candidate(
            candidate,
            dest_dir,
            client,
            min_long_side=min_long_side,
            orientation=orientation,
            downloads_dir=_shared_downloads_dir(
                dest_dir, shared_cache_dir
            ),
        )


def _is_space_query(query: str) -> bool:
    folded = unicodedata.normalize("NFKD", (query or "").casefold())
    folded = "".join(
        character
        for character in folded
        if not unicodedata.combining(character)
    )
    return any(
        re.search(rf"\b{re.escape(term)}\b", folded)
        for term in _SPACE_QUERY_TERMS
    )


def _unsplash_candidates(
    client: httpx.Client,
    query: str,
    limit: int,
) -> list[BrollCandidate]:
    key = os.environ.get("UNSPLASH_ACCESS_KEY", "")
    if not key:
        return []
    payload = _get_json(
        client,
        "https://api.unsplash.com/search/photos",
        params={"query": query, "per_page": max(1, limit)},
        headers={
            "Authorization": f"Client-ID {key}",
            "Accept-Version": "v1",
        },
    )
    candidates: list[BrollCandidate] = []
    for item in (payload.get("results") or [])[:limit]:
        if not isinstance(item, dict):
            continue
        urls = item.get("urls") or {}
        download_url = (
            urls.get("raw") or urls.get("full") or urls.get("regular")
        )
        if not download_url:
            continue
        links = item.get("links") or {}
        user = item.get("user") or {}
        candidates.append(
            BrollCandidate(
                candidate_id=f"unsplash-{item.get('id')}",
                kind="image",
                provider="unsplash",
                title=str(
                    item.get("alt_description")
                    or item.get("description")
                    or f"Unsplash photo {item.get('id')}"
                ),
                creator=_clean_creator(
                    user.get("name") if isinstance(user, dict) else ""
                ),
                license="Unsplash",
                attribution_required=True,
                source_url=_clean_source_url(links.get("html")),
                download_url=str(download_url),
                download_location=str(
                    links.get("download_location") or ""
                ),
                width=int(item.get("width") or 0),
                height=int(item.get("height") or 0),
                query=query,
            )
        )
    return candidates


def _coverr_candidates(
    client: httpx.Client,
    query: str,
    limit: int,
    *,
    allow_ai_generated: bool = False,
) -> tuple[list[BrollCandidate], int]:
    key = os.environ.get("COVERR_API_KEY", "")
    if not key:
        return [], 0
    payload = _get_json(
        client,
        "https://coverr.co/api/videos",
        params={"query": query, "page_size": max(1, limit)},
        headers={"Authorization": f"Bearer {key}"},
    )
    if isinstance(payload, list):
        items = payload
    elif isinstance(payload, dict):
        items = (
            payload.get("videos")
            or payload.get("results")
            or payload.get("hits")
            or []
        )
    else:
        items = []
    candidates: list[BrollCandidate] = []
    filtered_ai = 0
    for item in list(items)[: max(1, limit) + 50]:
        if not isinstance(item, dict):
            continue
        is_ai = item.get("is_ai") is True or (
            item.get("ai_generated") is True
        )
        if is_ai and not allow_ai_generated:
            filtered_ai += 1
            continue
        download_url = ""
        for field in (
            "download_url",
            "video_url",
            "mp4_url",
            "file_url",
            "url",
        ):
            value = item.get(field)
            if isinstance(value, str) and value.startswith(
                ("http://", "https://")
            ):
                download_url = value
                break
        if not download_url:
            continue
        creator_raw = (
            item.get("creator")
            or item.get("author")
            or (item.get("user") or {}).get("name")
            if isinstance(item.get("user"), dict)
            else item.get("creator") or item.get("author")
        )
        candidates.append(
            BrollCandidate(
                candidate_id=f"coverr-{item.get('id')}",
                kind="video",
                provider="coverr",
                title=str(
                    item.get("title")
                    or item.get("name")
                    or f"Coverr video {item.get('id')}"
                ),
                creator=_clean_creator(creator_raw or "Coverr"),
                license="Coverr",
                attribution_required=True,
                source_url=_clean_source_url(
                    item.get("page_url") or item.get("url")
                ),
                download_url=download_url,
                width=int(item.get("width") or 0),
                height=int(item.get("height") or 0),
                duration_sec=_parse_ia_duration(item.get("duration")),
                query=query,
            )
        )
        if len(candidates) >= limit:
            break
    return candidates, filtered_ai


def _provider_order(
    kind: Literal["video", "image"],
    providers: Sequence[str] | None,
    query: str = "",
) -> list[str]:
    default = ["pexels", "pixabay"]
    if kind == "image":
        default.extend(
            ["unsplash", "openverse", "wikimedia", "local"]
        )
    else:
        default.extend(
            ["coverr", "wikimedia", "archive", "nasa", "local"]
        )
    if providers is None:
        # Explicit allowlist always wins; without one, NASA only
        # serves space-themed queries.
        if kind == "video" and not _is_space_query(query):
            default = [name for name in default if name != "nasa"]
        return default
    allowed = set(default)
    return [name for name in providers if name in allowed]



def _is_unsafe_content(candidate: BrollCandidate) -> bool:
    """True when title/creator/URLs match unsafe-content terms."""
    folded = unicodedata.normalize(
        "NFKD",
        " ".join(
            str(field or "")
            for field in (
                candidate.title,
                candidate.creator,
                candidate.source_url,
                candidate.download_url,
            )
        ).casefold(),
    )
    folded = "".join(
        character
        for character in folded
        if not unicodedata.combining(character)
    )
    return any(
        re.search(rf"\b{re.escape(term)}\b", folded)
        for term in _UNSAFE_CONTENT_TERMS
    )


def _mark_used(
    used_ids: set[str] | None,
    used_lock: threading.Lock | None,
    candidate_id: str,
) -> None:
    if used_ids is None:
        return
    if used_lock is not None:
        with used_lock:
            used_ids.add(candidate_id)
    else:
        used_ids.add(candidate_id)


def _claim_used(
    used_ids: set[str] | None,
    used_lock: threading.Lock | None,
    candidate_id: str,
) -> bool:
    """Atomically claim ``candidate_id``; True when newly claimed."""
    if used_ids is None:
        return True
    if used_lock is not None:
        with used_lock:
            if candidate_id in used_ids:
                return False
            used_ids.add(candidate_id)
            return True
    if candidate_id in used_ids:
        return False
    used_ids.add(candidate_id)
    return True


def _approved_candidates(
    query: str,
    kind: SearchKind,
    orientation: Orientation,
    *,
    approved_dir: str | Path | None,
    search_from: Path,
) -> list[BrollCandidate]:
    """Ranked approved-folder candidates (provider="approved")."""
    media_filter = kind if kind in {"video", "image"} else "all"
    files = list_approved_media(
        "broll",
        explicit_dir=approved_dir,
        search_from=search_from,
        media_filter=media_filter,  # type: ignore[arg-type]
    )
    candidates: list[BrollCandidate] = []
    for path in files:
        suffix = path.suffix.lower()
        is_video = suffix in VIDEO_EXTENSIONS
        try:
            if is_video:
                probe = probe_media(path)
                if not probe.has_video or probe.duration_sec <= 0:
                    continue
                if probe.duration_sec > MAX_VIDEO_DURATION_SEC:
                    continue
                width, height = probe.width, probe.height
                duration = float(probe.duration_sec)
                cand_kind: Literal["video", "image"] = "video"
            else:
                with Image.open(path) as image:
                    image.load()
                    width, height = image.size
                duration = 0.0
                cand_kind = "image"
        except (CoreMediaError, OSError, UnidentifiedImageError):
            continue
        if max(width, height) < MIN_LONG_SIDE:
            continue
        if not _orientation_matches(width, height, orientation):
            continue
        suffix_hash = hashlib.sha1(
            str(path.resolve()).encode("utf-8")
        ).hexdigest()[:6]
        scoring_text = f"{path.parent.name} {path.stem}"
        candidates.append(
            BrollCandidate(
                candidate_id=_safe_stem(
                    f"approved-{path.stem}-{suffix_hash}"
                ),
                kind=cand_kind,
                provider="approved",
                title=path.stem,
                creator="Unknown",
                license="local_curated",
                source_url=str(path.resolve()),
                download_url=str(path.resolve()),
                local_path=str(path.resolve()),
                width=int(width),
                height=int(height),
                duration_sec=duration,
                query=query,
                relevance_score=_relevance_score(query, scoring_text),
            )
        )
    candidates.sort(
        key=lambda item: (-item.relevance_score, item.local_path)
    )
    return candidates


def _persist_catalog(
    output_dir: Path,
    candidates: Sequence[BrollCandidate],
    extra_queries: dict[str, list[str]] | None = None,
) -> None:
    catalog_path = Path(output_dir) / "broll_catalog.json"
    catalog: dict[str, Any] = {}
    if catalog_path.is_file():
        try:
            existing = json.loads(
                catalog_path.read_text(encoding="utf-8-sig")
            )
        except (OSError, ValueError):
            existing = None
        if isinstance(existing, dict):
            catalog = existing
    for candidate in candidates:
        if not candidate.local_path:
            continue
        _existing = catalog.get(candidate.candidate_id)
        _queries: list[str] = []
        if isinstance(_existing, dict):
            _prev = _existing.get("queries")
            if isinstance(_prev, list):
                _queries = [str(q) for q in _prev]
            elif _existing.get("query"):
                _queries = [str(_existing["query"])]
        if candidate.query and candidate.query not in _queries:
            _queries.append(candidate.query)
        for _extra_q in (extra_queries or {}).get(
            candidate.candidate_id, []
        ):
            if _extra_q and _extra_q not in _queries:
                _queries.append(_extra_q)
        catalog[candidate.candidate_id] = {
            "queries": _queries,
            "queries_matched": list(_queries),
            "candidate_id": candidate.candidate_id,
            "local_path": candidate.local_path,
            "kind": candidate.kind,
            "title": candidate.title,
            "creator": candidate.creator,
            "license": candidate.license,
            "license_version": candidate.license_version,
            "source_url": candidate.source_url,
            "width": candidate.width,
            "height": candidate.height,
                "duration_sec": candidate.duration_sec,
                "attribution_required": (
                    candidate.attribution_required
                ),
                "download_location": candidate.download_location,
            "provider": candidate.provider,
            "query": candidate.query,
            }
    for _cid, _qs in (extra_queries or {}).items():
        _entry = catalog.get(_cid)
        if not isinstance(_entry, dict):
            continue
        _merged = [str(q) for q in (_entry.get("queries") or [])]
        for _q in _qs:
            if _q and _q not in _merged:
                _merged.append(_q)
        _entry["queries"] = _merged
        _entry["queries_matched"] = list(_merged)
    if not catalog:
        return
    catalog_path.parent.mkdir(parents=True, exist_ok=True)
    temporary = catalog_path.with_name(
        f".{catalog_path.name}.tmp.{uuid4().hex}"
    )
    try:
        temporary.write_text(
            json.dumps(catalog, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        temporary.replace(catalog_path)
    finally:
        temporary.unlink(missing_ok=True)


_AI_GENERATED_MARKERS = (
    "ai generated",
    "ai-generated",
    "midjourney",
    "dall-e",
    "dalle",
    "stable diffusion",
    "sora",
    "generative ai",
    "generated by ai",
    "ai art",
)


def is_ai_generated_candidate(candidate: BrollCandidate) -> bool:
    """True for unambiguously AI-generated media (never approved).

    Approved local media is always trusted; detection requires
    explicit phrases/markers, never the bare token ``ai``.
    """
    if candidate.provider == "approved":
        return False
    haystack = " ".join(
        [
            candidate.title or "",
            candidate.creator or "",
            candidate.query or "",
            candidate.source_url or "",
        ]
    ).casefold()
    haystack = haystack.replace("_", " ").replace("-", " ")
    return any(marker in haystack for marker in _AI_GENERATED_MARKERS)


_AI_GENERATED_BOOL_KEYS = (
    "is_ai",
    "ai_generated",
    "isAiGenerated",
    "aiGenerated",
)
_AI_GENERATED_TEXT_RE = re.compile(
    r"\bai[\s_-]?generated\b|midjourney|stable\s+diffusion|"
    r"dall-?e|generative\s+ai",
    re.IGNORECASE,
)


def _is_ai_generated_item(
    raw_payload: dict[str, Any] | None,
    title: str,
    tags: str | list[str] | None = None,
) -> bool:
    """Structural AI-generated check on raw provider payloads.

    True when boolean AI flags are set, ``content_type == "ai"``,
    or title/tags text carries explicit AI-generation markers.
    """
    payload = raw_payload if isinstance(raw_payload, dict) else {}
    for key in _AI_GENERATED_BOOL_KEYS:
        if payload.get(key) is True:
            return True
    if str(payload.get("content_type") or "").casefold() == "ai":
        return True
    if isinstance(tags, list):
        tags_text = " ".join(str(tag) for tag in tags)
    else:
        tags_text = str(tags or "")
    haystack = " ".join(
        [
            str(title or ""),
            tags_text,
            str(payload.get("tags") or ""),
            str(payload.get("title") or ""),
            str(payload.get("alt_description") or ""),
        ]
    )
    return bool(_AI_GENERATED_TEXT_RE.search(haystack))


_GENERIC_SCENE_FALLBACKS: dict[str, str] = {
    "person": "portrait person natural light",
    "people": "crowd walking city street",
    "man": "man working laptop office",
    "woman": "woman smiling portrait sunlight",
    "human": "human hands working tools",
    "thing": "everyday objects wooden table",
    "tech": "technology circuit board macro",
    "technology": "technology circuit board macro",
    "ai": "robotic arm laboratory closeup",
    "data": "data center server room",
    "work": "person working laptop office",
    "business": "business meeting office glass",
    "money": "coins wallet wooden table",
    "world": "earth globe space view",
    "time": "hourglass time passing sand",
    "life": "daily life morning routine",
    "video": "cinema camera filming scene",
    "image": "photography camera lens studio",
    "system": "computer system screens monitoring",
    "pessoa": "portrait person natural light",
    "pessoas": "crowd walking city street",
    "tecnologia": "technology circuit board macro",
    "trabalho": "person working laptop office",
    "dinheiro": "coins wallet wooden table",
    "mundo": "earth globe space view",
    "tempo": "hourglass time passing sand",
}


def _sanitize_visual_query(
    query: str, *, context_text: str = ""
) -> tuple[str, bool]:
    """Expand single generic terms into concrete visual scenes.

    Returns ``(query, expanded)``; only 1-token queries in the
    banned set are rewritten (context keywords win, then the
    per-term fallback scene).
    """
    tokens = _fold_tokens(query)
    if len(tokens) != 1 or tokens[0] not in _GENERIC_BANNED_FOLDED:
        return query, False
    scene = _scene_for_folded(f"{query} {context_text}")
    if scene is None:
        scene = _GENERIC_SCENE_FALLBACKS.get(tokens[0])
    if scene is None:
        return query, False
    return scene, True


def search_broll(
    query: str,
    output_dir: Path,
    *,
    kind: SearchKind = "any",
    orientation: Orientation = "landscape",
    limit: int = 5,
    local_media_dir: Path | str | None = None,
    providers: Sequence[str] | None = None,
    transport: httpx.BaseTransport | None = None,
    min_long_side: int = MIN_LONG_SIDE,
    allow_ai_generated: bool = False,
    use_cache: bool = True,
    client: httpx.Client | None = None,
    persist_catalog: bool = True,
    shared_cache_dir: str | Path | None = None,
    rate_limit_state: _RateLimitBreaker | None = None,
    source_mode: ApprovedSourceMode = "auto",
    approved_dir: str | Path | None = None,
    _used_ids: set[str] | None = None,
    _used_lock: threading.Lock | None = None,
    context_text: str = "",
    min_relevance_score: float = 0.18,
    exclude_candidate_ids: Sequence[str] | None = None,
) -> tuple[list[BrollCandidate], list[str]]:
    """Cascade free providers, download valid media and return warnings."""
    load_workspace_env()
    query = query.strip()
    if not query:
        raise ValueError("missing_broll_query")
    query, _generic_expanded = _sanitize_visual_query(
        query, context_text=context_text
    )
    if kind not in {"any", "video", "image"}:
        raise ValueError("invalid_kind")
    if orientation not in {"landscape", "portrait", "any"}:
        raise ValueError("invalid_orientation")
    if limit <= 0:
        return [], []
    kinds: list[Literal["video", "image"]] = (
        ["video", "image"] if kind == "any" else [kind]
    )
    output = Path(output_dir)
    excluded_ids = set(exclude_candidate_ids or [])
    excluded_queries: dict[str, list[str]] = {}
    _warned_excluded: set[str] = set()
    results: list[BrollCandidate] = []
    warnings: list[str] = []
    if _generic_expanded:
        warnings.append("broll_generic_query_expanded")
    if source_mode != "online_only":
        for _cand in _approved_candidates(
            query,
            kind,
            orientation,
            approved_dir=approved_dir,
            search_from=output,
        ):
            if len(results) >= limit:
                break
            if _cand.candidate_id in excluded_ids:
                continue
            if not _claim_used(
                _used_ids,
                _used_lock,
                f"{_cand.candidate_id}|{_cand.local_path}",
            ):
                continue
            results.append(_cand)
    if source_mode == "approved_only":
        if not results:
            warnings.append("approved_broll_dir_empty")
        if persist_catalog and results:
            _persist_catalog(output, results, excluded_queries)
        return results[:limit], warnings
    if len(results) >= limit:
        if persist_catalog:
            _persist_catalog(output, results[:limit], excluded_queries)
        return results[:limit], warnings
    cache = (
        SearchCache(
            resolve_shared_cache_dir(output, shared_cache_dir),
            ttl_sec=86400.0,
        )
        if use_cache
        else None
    )
    cache_namespace = "broll"
    cache_key = "|".join(
        [
            kind,
            orientation,
            ",".join(providers or []),
            f"ai={allow_ai_generated}",
            f"min={min_long_side}",
            f"limit={limit}",
            f"excl={','.join(sorted(excluded_ids))}",
            f"mode={source_mode}",
            query,
        ]
    )
    if cache is not None:
        cached_items = cache.get(cache_namespace, cache_key)
        if cached_items is not None:
            restored: list[BrollCandidate] = []
            cache_valid = True
            for raw_item in cached_items:
                try:
                    restored_candidate = BrollCandidate.model_validate(
                        raw_item
                    )
                except Exception:  # noqa: BLE001 - stale cache refetches
                    cache_valid = False
                    break
                if not restored_candidate.local_path or not Path(
                    restored_candidate.local_path
                ).is_file():
                    cache_valid = False
                    break
                if restored_candidate.candidate_id in excluded_ids:
                    continue
                restored.append(restored_candidate)
            if cache_valid and restored:
                return restored[:limit], []

    def collect(
        effective_query: str,
        current_kind: Literal["video", "image"],
        client: httpx.Client,
    ) -> None:
        order = _provider_order(
            current_kind, providers, query=effective_query
        )
        for provider in order:
            if len(results) >= limit:
                break
            if provider == "local" and not local_media_dir:
                continue
            if rate_limit_state is not None and rate_limit_state.is_open(
                provider
            ):
                continue
            remaining = limit - len(results)
            fetch_limit = min(50, max(remaining * 6, 12))
            try:
                if provider == "local":
                    candidates = _local_candidates(
                        effective_query,
                        current_kind,
                        orientation,
                        remaining,
                        local_media_dir,
                    )
                elif provider == "pexels":
                    candidates = _pexels_candidates(
                        client,
                        effective_query,
                        current_kind,
                        orientation,
                        fetch_limit,
                    )
                elif provider == "pixabay":
                    candidates = _pixabay_candidates(
                        client,
                        effective_query,
                        current_kind,
                        orientation,
                        fetch_limit,
                        allow_ai_generated=allow_ai_generated,
                    )
                elif provider == "openverse":
                    candidates = _openverse_candidates(
                        client,
                        effective_query,
                        fetch_limit,
                    )
                elif provider == "archive":
                    candidates = _archive_video_candidates(
                        client,
                        effective_query,
                        fetch_limit,
                    )
                elif provider == "unsplash":
                    candidates = _unsplash_candidates(
                        client,
                        effective_query,
                        fetch_limit,
                    )
                elif provider == "coverr":
                    (
                        candidates,
                        filtered_ai,
                    ) = _coverr_candidates(
                        client,
                        effective_query,
                        fetch_limit,
                        allow_ai_generated=allow_ai_generated,
                    )
                    if filtered_ai:
                        warnings.append("coverr_filtered_ai_videos")
                elif provider == "nasa":
                    candidates = _nasa_video_candidates(
                        client,
                        effective_query,
                        fetch_limit,
                    )
                else:
                    candidates = _wikimedia_candidates(
                        client,
                        effective_query,
                        current_kind,
                        fetch_limit,
                    )
            except (
                httpx.HTTPError,
                AttributeError,
                KeyError,
                TypeError,
                ValueError,
            ) as exc:
                warnings.append(
                    f"{provider}: {type(exc).__name__}: {exc}"
                )
                if rate_limit_state is not None and _is_rate_limit_error(
                    exc
                ):
                    if rate_limit_state.record_rate_limit(provider):
                        warnings.append(
                            f"{provider}_rate_limited_circuit_open"
                        )
                continue
            if current_kind == "video":
                kept_videos: list[BrollCandidate] = []
                for candidate in candidates:
                    if candidate.duration_sec > MAX_VIDEO_DURATION_SEC:
                        warnings.append(
                            f"{provider}: broll_video_too_long "
                            f"dropped {candidate.candidate_id}"
                        )
                        continue
                    kept_videos.append(candidate)
                candidates = kept_videos
            if provider != "local":
                candidates = [
                    candidate.model_copy(
                        update={
                            "relevance_score": _relevance_score(
                                effective_query,
                                candidate.title,
                            )
                        }
                    )
                    for candidate in candidates
                ]
                relevant = [
                    candidate
                    for candidate in candidates
                    if candidate.relevance_score > 0
                ]
                if relevant:
                    for dropped in candidates:
                        if dropped.relevance_score <= 0:
                            warnings.append(
                                f"{provider}: low_relevance_match "
                                f"dropped {dropped.candidate_id}"
                            )
                    candidates = sorted(
                        relevant,
                        key=lambda item: -item.relevance_score,
                    )
                _specific_tokens = [
                    token
                    for token in _fold_tokens(effective_query)
                    if token not in _GENERIC_BANNED_FOLDED
                ]
                if len(_specific_tokens) >= 2 and min_relevance_score > 0:
                    def _passes_relevance(
                        candidate: BrollCandidate,
                        _tokens: tuple[str, ...] = tuple(
                            _specific_tokens
                        ),
                        _min: float = float(min_relevance_score),
                    ) -> bool:
                        if candidate.relevance_score >= _min:
                            return True
                        folded_title = _fold(candidate.title or "")
                        return any(
                            token in folded_title
                            for token in _tokens
                        )

                    kept = [
                        candidate
                        for candidate in candidates
                        if _passes_relevance(candidate)
                    ]
                    if len(kept) < len(candidates):
                        warnings.append("broll_low_relevance_filtered")
                    candidates = kept
                if current_kind == "image":
                    candidates = sorted(
                        candidates,
                        key=lambda item: -(
                            item.relevance_score
                            + _resolution_bonus(item.width)
                        ),
                    )
            for candidate in candidates:
                if len(results) >= limit:
                    break
                if candidate.candidate_id in excluded_ids:
                    excluded_queries.setdefault(
                        candidate.candidate_id, []
                    ).append(effective_query)
                    if candidate.candidate_id not in _warned_excluded:
                        _warned_excluded.add(candidate.candidate_id)
                        warnings.append(
                            "broll_duplicate_candidate_excluded: "
                            + candidate.candidate_id
                        )
                    continue
                if (
                    not allow_ai_generated
                    and provider != "local"
                    and is_ai_generated_candidate(candidate)
                ):
                    warnings.append(
                        f"{provider}: ai_generated_dropped "
                        f"{candidate.candidate_id}"
                    )
                    continue
                if provider != "local" and _is_unsafe_content(candidate):
                    warnings.append(
                        f"{provider}: unsafe_content_dropped "
                        f"{candidate.candidate_id}"
                    )
                    continue
                _claim_key = (
                    f"{candidate.candidate_id}|"
                    f"{candidate.download_url or candidate.local_path}"
                )
                if not _claim_used(
                    _used_ids, _used_lock, _claim_key
                ):
                    excluded_queries.setdefault(
                        candidate.candidate_id, []
                    ).append(effective_query)
                    if candidate.candidate_id not in _warned_excluded:
                        _warned_excluded.add(candidate.candidate_id)
                        warnings.append(
                            "broll_duplicate_candidate_excluded: "
                            + candidate.candidate_id
                        )
                    continue
                try:
                    validated = _validated_candidate(
                        candidate,
                        output / "broll_pool",
                        client,
                        min_long_side=min_long_side,
                        orientation=orientation,
                        downloads_dir=_shared_downloads_dir(
                            output, shared_cache_dir
                        ),
                    )
                except (
                    httpx.HTTPError,
                    OSError,
                    ValueError,
                ) as exc:
                    warnings.append(
                        f"{provider}: "
                        f"{type(exc).__name__}: {exc}"
                    )
                    continue
                results.append(validated)
                _mark_used(
                    _used_ids,
                    _used_lock,
                    f"{validated.candidate_id}|"
                    f"{validated.download_url or validated.local_path}",
                )
                if (
                    validated.provider == "unsplash"
                    and validated.download_location
                ):
                    try:
                        client.get(
                            validated.download_location,
                            timeout=5.0,
                        )
                    except httpx.HTTPError:
                        warnings.append(
                            "unsplash: download_location_ping_failed"
                        )

    from contextlib import nullcontext

    client_ctx = (
        nullcontext(client) if client is not None else _build_client(transport)
    )
    with client_ctx as client:
        for current_kind in kinds:
            collect(query, current_kind, client)
        if kind == "video" and not results:
            tokens = [
                token
                for token in re.findall(r"[A-Za-zÀ-ÿ0-9]+", query)
                if len(token) >= 2 or token.isdigit()
            ]
            if len(tokens) > 1:
                before = len(results)
                collect(tokens[0], "video", client)
                for index in range(before, len(results)):
                    results[index] = results[index].model_copy(
                        update={"query": query}
                    )
    if cache is not None and results:
        cache.set(
            cache_namespace,
            cache_key,
            [
                candidate.model_dump(mode="json")
                for candidate in results
            ],
        )
    if persist_catalog:
        _persist_catalog(output, results, excluded_queries)
    return results, warnings


def _candidates_html(
    output: Path,
    results_by_query: list[dict[str, Any]],
) -> Path:
    """Write an offline top-3-per-query candidate curation page."""
    import html as _html

    sections: list[str] = []
    for entry in results_by_query:
        items = list(entry.get("items") or [])[:3]
        if not items:
            continue
        query = _html.escape(str(entry.get("query") or ""))
        cards: list[str] = []
        for item in items:
            local = str(getattr(item, "local_path", "") or "")
            local_path = Path(local).expanduser() if local else None
            preview = ""
            if local_path is not None and local_path.is_file():
                try:
                    uri = local_path.resolve().as_uri()
                except (OSError, ValueError):
                    uri = ""
                if uri:
                    if getattr(item, "kind", "") == "video":
                        preview = (
                            f'<video controls muted preload="metadata" '
                            f'src="{_html.escape(uri, quote=True)}">'
                            f"</video>"
                        )
                    else:
                        preview = (
                            f'<img loading="lazy" '
                            f'src="{_html.escape(uri, quote=True)}" '
                            f'alt="">'
                        )
            width = int(getattr(item, "width", 0) or 0)
            height = int(getattr(item, "height", 0) or 0)
            resolution = (
                f"{width}x{height}" if width and height else "-"
            )
            duration = float(getattr(item, "duration_sec", 0.0) or 0.0)
            duration_label = (
                f"{duration:.1f}s" if duration > 0 else "-"
            )
            candidate_id = str(
                getattr(item, "candidate_id", "") or ""
            )
            title_html = _html.escape(
                str(getattr(item, "title", "") or "")
            )
            provider_html = _html.escape(
                str(getattr(item, "provider", "") or "")
            )
            license_html = _html.escape(
                str(getattr(item, "license", "") or "")
            )
            cards.append(
                "<article>"
                + preview
                + f"<h3>{title_html}</h3>"
                + "<dl>"
                + f"<dt>Provedor</dt><dd>{provider_html}</dd>"
                + f"<dt>Resolução</dt><dd>{resolution}</dd>"
                + f"<dt>Duração</dt><dd>{duration_label}</dd>"
                + f"<dt>Licença</dt><dd>{license_html}</dd>"
                + "</dl>"
                + '<code data-candidate-id="'
                + _html.escape(candidate_id, quote=True)
                + '">'
                + _html.escape(candidate_id)
                + "</code>"
                + '<button type="button" '
                + 'onclick="navigator.clipboard.writeText('
                + "this.previousElementSibling.dataset.candidateId)"
                + '">Copiar candidate_id</button>'
                + "</article>"
            )
        sections.append(
            f"<section><h2>Query: {query}</h2><div>"
            + "".join(cards)
            + "</div></section>"
        )
    document = (
        '<!DOCTYPE html><html lang="pt-BR"><head>'
        '<meta charset="utf-8">'
        "<title>B-roll candidates</title>"
        "<style>body{font-family:sans-serif;margin:2rem}"
        "div{display:flex;gap:1rem;flex-wrap:wrap}"
        "article{max-width:320px;border:1px solid #ccc;"
        "border-radius:8px;padding:1rem}"
        "img,video{max-width:100%;height:auto}</style>"
        "</head><body><h1>Top candidatos por query</h1>"
        + "".join(sections)
        + "</body></html>"
    )
    target = output / "broll_candidates.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    temporary = target.with_name(f".{target.name}.{uuid4().hex}.tmp")
    try:
        temporary.write_text(document, encoding="utf-8")
        temporary.replace(target)
    finally:
        temporary.unlink(missing_ok=True)
    return target


def search_broll_batch(
    queries: Sequence[dict[str, Any] | str],
    output_dir: Path,
    *,
    kind: SearchKind = "any",
    orientation: Orientation = "landscape",
    limit: int = 2,
    local_media_dir: Path | str | None = None,
    providers: Sequence[str] | None = None,
    transport: httpx.BaseTransport | None = None,
    allow_ai_generated: bool = False,
    use_cache: bool = True,
    client: httpx.Client | None = None,
    shared_cache_dir: str | Path | None = None,
    source_mode: ApprovedSourceMode = "auto",
    approved_dir: str | Path | None = None,
    context_text: str = "",
    min_relevance_score: float = 0.18,
    exclude_candidate_ids: Sequence[str] | None = None,
) -> tuple[list[dict[str, Any]], list[str]]:
    """Run N searches sharing one HTTP client and one catalog write.

    Identical queries (normalized query/kind/orientation/limit) are
    deduplicated to a single execution within the batch; unique
    queries run with at most 2 concurrent workers. The catalog is
    persisted exactly once at the end. Output order and count match
    the input list exactly, duplicates included.
    """
    from concurrent.futures import ThreadPoolExecutor, as_completed
    from contextlib import nullcontext

    output = Path(output_dir)
    parsed: list[dict[str, Any]] = []
    for entry in queries:
        if isinstance(entry, dict):
            parsed.append(
                {
                    "query": str(entry.get("query") or ""),
                    "kind": entry.get("kind") or kind,
                    "limit": int(entry.get("limit") or limit),
                    "orientation": entry.get("orientation") or orientation,
                    "context_text": str(
                        entry.get("context_text") or context_text
                    ),
                }
            )
        else:
            parsed.append(
                {
                    "query": str(entry),
                    "kind": kind,
                    "limit": limit,
                    "orientation": orientation,
                    "context_text": context_text,
                }
            )

    def dedup_key(item: dict[str, Any]) -> tuple[str, str, str, int]:
        normalized_query = " ".join(item["query"].casefold().split())
        return (
            normalized_query,
            str(item["kind"]),
            str(item["orientation"]),
            int(item["limit"]),
        )

    unique: dict[tuple[str, str, str, int], dict[str, Any]] = {}
    for item in parsed:
        unique.setdefault(dedup_key(item), item)

    def run_one(item: dict[str, Any]) -> tuple[list[BrollCandidate], list[str]]:
        if not item["query"].strip():
            return [], ["missing_broll_query"]
        try:
            return search_broll(
                item["query"],
                output,
                kind=item["kind"],
                orientation=item["orientation"],
                limit=item["limit"],
                local_media_dir=local_media_dir,
                providers=providers,
                allow_ai_generated=allow_ai_generated,
                use_cache=use_cache,
                client=shared_client,
                persist_catalog=False,
                shared_cache_dir=shared_cache_dir,
                rate_limit_state=breaker,
                source_mode=source_mode,
                approved_dir=approved_dir,
                _used_ids=used_ids,
                _used_lock=used_lock,
                context_text=str(item.get("context_text") or ""),
                min_relevance_score=min_relevance_score,
                exclude_candidate_ids=exclude_candidate_ids,
            )
        except ValueError as exc:
            return [], [str(exc)]

    results_by_key: dict[tuple[str, str, str, int], tuple[list[BrollCandidate], list[str]]] = {}
    breaker = _RateLimitBreaker()
    used_ids: set[str] = set()
    used_lock = threading.Lock()
    client_ctx = (
        nullcontext(client)
        if client is not None
        else _build_client(transport)
    )
    with client_ctx as shared_client:
        if len(unique) <= 1:
            for key, item in unique.items():
                results_by_key[key] = run_one(item)
        else:
            with ThreadPoolExecutor(
                max_workers=min(2, len(unique))
            ) as executor:
                futures = {
                    executor.submit(run_one, item): key
                    for key, item in unique.items()
                }
                for fut in as_completed(futures):
                    results_by_key[futures[fut]] = fut.result()
    all_candidates = [
        candidate
        for item in unique.values()
        for candidate in results_by_key[dedup_key(item)][0]
    ]
    if all_candidates:
        _persist_catalog(output, all_candidates)
    results_by_query: list[dict[str, Any]] = []
    all_warnings: list[str] = []
    for item in parsed:
        items, warnings = results_by_key[dedup_key(item)]
        results_by_query.append(
            {
                "query": item["query"],
                "kind": item["kind"],
                "items": items,
                "warnings": warnings,
            }
        )
        all_warnings.extend(warnings)
    if all_candidates:
        _candidates_html(output, results_by_query)
    capped = _cap_batch_warnings(all_warnings)
    if len(set(all_warnings)) > 25:
        log_path = output / "cache" / "broll_warnings.json"
        log_path.parent.mkdir(parents=True, exist_ok=True)
        temporary = log_path.with_name(
            f".{log_path.name}.{uuid4().hex}.tmp"
        )
        try:
            temporary.write_text(
                json.dumps(
                    list(dict.fromkeys(all_warnings)),
                    ensure_ascii=False,
                    indent=2,
                )
                + "\n",
                encoding="utf-8",
            )
            temporary.replace(log_path)
        finally:
            temporary.unlink(missing_ok=True)
    return results_by_query, capped
```

## File: vf-audio/src/vf_audio/pipeline.py
```python
"""Kdenlive-first audio pipeline: dialogue gain, ducking and SFX."""

from __future__ import annotations

import json
import os
import re
import shutil
import threading
import time
from collections.abc import Sequence
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import UTC, datetime
from pathlib import Path
from typing import Any, Literal

from pydantic import ValidationError
from vf_core.contracts import (
    AssetEntry,
    EditedTranscript,
    JobState,
    ReviewItem,
    StageManifest,
    load_audio_envelope,
    read_json_model,
    validate_source_url,
    write_json_atomic,
)
from vf_core.env import configure_clean_cli
from vf_core.envelope import (
    BaseTimeline,
    base_timeline_from_video,
    compile_envelope_kdenlive,
    upsert_stage_manifest,
)
from vf_core.ffmpeg import find_ffmpeg, probe_media, run_ffmpeg_safe
from vf_core.kdenlive import KdenliveProfile
from vf_core.mcp_common import resolve_job_profile
from vf_core.melt import MeltRenderResult, render_kdenlive_mp4
from vf_core.review import build_review_html
from vf_core.transcript import resolve_transcript
from vf_core.workspace import (
    ensure_project_layout,
    record_stage_metric,
    resolve_or_copy_job_state,
    resolve_target_kdenlive_path,
    uses_dados_layout,
)

from .cues import suggest_audio_cues
from .dialogue import build_normalized_dialogue_wav, measure_dialogue_gain_db
from .ducking import (
    analyze_sfx_envelope,
    build_ducking_keyframes,
    build_looped_music_segments,
    build_playlist_music_segments,
    build_speech_intervals,
)
from .models import (
    AudioApplyResult,
    DialogueNormMode,
    DuckingMode,
    MusicPlacement,
    SfxPlacement,
    VoicePolishPreset,
)
from .providers import prepare_audio_wav


def _clean_source_url(value: str) -> str:
    try:
        return validate_source_url(value)
    except ValueError:
        return ""


def _resolve_path(base: Path, raw: str) -> Path:
    path = Path(raw).expanduser()
    return path if path.is_absolute() else base / path


def _frames(seconds: float, profile: KdenliveProfile) -> int:
    return max(
        0,
        int(round(seconds * profile.fps_num / profile.fps_den)),
    )


def _asset_frames(duration_sec: float, profile: KdenliveProfile) -> int:
    return max(1, _frames(duration_sec, profile))


def _unique_id(raw: str, used: set[str]) -> str:
    candidate = raw
    index = 2
    while candidate in used:
        candidate = f"{raw}_{index}"
        index += 1
    used.add(candidate)
    return candidate


def _segment_id(asset_id: str, index: int, total: int) -> str:
    if total == 1:
        return asset_id
    return f"{asset_id}_s{index + 1}"[:64]


def _prepare_job_copy(job_path: Path, output_dir: Path) -> Path:
    return resolve_or_copy_job_state(job_path, output_dir)


def _load_transcript(
    job: JobState,
    job_path: Path,
    transcript_path: Path | None,
) -> EditedTranscript:
    raw = (
        str(transcript_path)
        if transcript_path is not None
        else job.edited_transcript_path
    )
    if not raw:
        raise FileNotFoundError("transcript_not_found")
    path = _resolve_path(job_path.parent, raw)
    if not path.is_file():
        raise FileNotFoundError("transcript_not_found")
    try:
        return read_json_model(path, EditedTranscript)
    except (ValidationError, ValueError) as exc:
        raise ValueError("invalid_transcript_schema") from exc


def _load_base_timeline(job: JobState, job_path: Path) -> BaseTimeline:
    if job.base_timeline_path:
        return read_json_model(
            _resolve_path(job_path.parent, job.base_timeline_path),
            BaseTimeline,
        )
    source = _resolve_path(
        job_path.parent,
        job.base_video or job.source_video,
    )
    return base_timeline_from_video(source)


def _standalone_job(
    output_dir: Path,
    video_path: Path,
    transcript_path: Path | None,
) -> tuple[JobState, Path, EditedTranscript]:
    base = base_timeline_from_video(video_path)
    base_path = output_dir / "base_timeline.json"
    write_json_atomic(base_path, base)
    transcript, resolved = resolve_transcript(
        video_path,
        transcript_path=transcript_path,
        work_dir=output_dir / "work",
    )
    job = JobState(
        job_id=output_dir.name or "audio",
        project_dir=str(output_dir),
        source_video=str(video_path.expanduser().resolve()),
        base_video="",
        base_timeline_path=str(base_path.resolve()),
        edited_transcript_path=str(resolved),
        completed_stages=[],
        manifests={},
    )
    job_path = output_dir / "job_state.json"
    write_json_atomic(job_path, job)
    return job, job_path, transcript


def _resolve_local(placement_path: str, output: Path) -> Path:
    local = Path(placement_path).expanduser()
    if not local.is_absolute():
        local = output / local
    if not local.is_file():
        raise FileNotFoundError("audio_asset_missing")
    return local.resolve()


def _prepare_music_file(
    local: Path,
    dest: Path,
    target_lufs: float,
) -> tuple[Path, Any]:
    # The bed is normalized to the dialogue target; placement gains
    # live exclusively in the volume keyframes (absolute dB), so the
    # XML envelope reads base_gain_db/duck_gain_db directly.
    try:
        return prepare_audio_wav(
            local,
            dest,
            target_lufs=float(target_lufs),
        )
    except ValueError:
        return prepare_audio_wav(local, dest)


def _load_audio_catalogs(
    bases: list[Path],
) -> dict[str, dict[str, Any]]:
    merged: dict[str, dict[str, Any]] = {}
    for base in bases:
        catalog_path = Path(base) / "audio_catalog.json"
        if not catalog_path.is_file():
            continue
        try:
            payload = json.loads(
                catalog_path.read_text(encoding="utf-8-sig")
            )
        except (OSError, ValueError):
            continue
        if not isinstance(payload, dict):
            continue
        for key, value in payload.items():
            if isinstance(value, dict):
                merged[str(key)] = value
    return merged


def _catalog_entry_for(
    *,
    candidate_id: str,
    local_path: str,
    catalog: dict[str, dict[str, Any]],
    output: Path | None,
) -> dict[str, Any] | None:
    if candidate_id:
        entry = catalog.get(candidate_id)
        if entry is not None:
            return entry
        if local_path:
            return None
        raise ValueError("audio_candidate_not_found")
    if local_path and output is not None:
        try:
            target = str(_resolve_local(local_path, output).resolve())
        except (FileNotFoundError, OSError):
            return None
        for entry in catalog.values():
            raw = str(entry.get("local_path") or "")
            if not raw:
                continue
            candidate = Path(raw)
            if not candidate.is_absolute():
                candidate = output / candidate
            if str(candidate.resolve()) == target:
                return entry
    return None


def _catalog_credit_update(
    placement: Any,
    entry: dict[str, Any],
) -> dict[str, Any]:
    update: dict[str, Any] = {}
    if not placement.local_path and entry.get("local_path"):
        update["local_path"] = str(entry["local_path"])
    if not placement.candidate_id and entry.get("candidate_id"):
        update["candidate_id"] = str(entry["candidate_id"])
    for field in ("creator", "license_version", "source_url"):
        value = entry.get(field)
        if value:
            update[field] = str(value)
        elif getattr(placement, field, ""):
            update[field] = getattr(placement, field)
    entry_license = str(entry.get("license") or "")
    if entry_license and not (
        entry_license == "local_curated"
        and placement.license not in ("", "local_curated", "unknown")
    ):
        update["license"] = entry_license
    elif placement.license:
        update["license"] = placement.license
    if entry.get("provider"):
        update["provider"] = str(entry["provider"])
    elif placement.provider:
        update["provider"] = placement.provider
    update["title"] = placement.title or str(entry.get("title") or "")
    return update


def _resolve_music_candidate(
    placement: MusicPlacement,
    catalog: dict[str, dict[str, Any]],
    output: Path | None = None,
) -> MusicPlacement:
    entry = _catalog_entry_for(
        candidate_id=placement.candidate_id,
        local_path=placement.local_path,
        catalog=catalog,
        output=output,
    )
    if entry is None:
        return placement
    return placement.model_copy(
        update=_catalog_credit_update(placement, entry)
    )


def _resolve_sfx_candidate(
    placement: SfxPlacement,
    catalog: dict[str, dict[str, Any]],
    output: Path | None = None,
) -> SfxPlacement:
    entry = _catalog_entry_for(
        candidate_id=placement.candidate_id,
        local_path=placement.local_path,
        catalog=catalog,
        output=output,
    )
    if entry is None:
        return placement
    return placement.model_copy(
        update=_catalog_credit_update(placement, entry)
    )


def _derive_music_asset_id(
    placement: MusicPlacement,
    index: int,
) -> MusicPlacement:
    """Auto-fill empty music asset_id (candidate, stem, or music_XX)."""
    if placement.asset_id:
        return placement
    raw = placement.candidate_id or (
        Path(placement.local_path).stem if placement.local_path else ""
    )
    sanitized = re.sub(r"[^A-Za-z0-9_-]", "-", raw).strip("-_")[:64]
    derived = sanitized or f"music_{index + 1:02d}"
    return placement.model_copy(update={"asset_id": derived})


def apply_audio_project(
    *,
    output_dir: Path,
    job_state_path: Path | None = None,
    video_path: Path | None = None,
    transcript_path: Path | None = None,
    music: Sequence[MusicPlacement | dict[str, Any]] = (),
    music_tracks: Sequence[MusicPlacement | dict[str, Any]] | None = None,
    crossfade_sec: float = 2.0,
    sfx: Sequence[SfxPlacement | dict[str, Any]] = (),
    voice_polish: VoicePolishPreset | None = None,
    ducking_mode: DuckingMode | None = None,
    normalize_dialogue: bool = True,
    dialogue_target_lufs: float = -16.0,
    dialogue_mode: DialogueNormMode = "auto",
    dialogue_gain_db_override: float | None = None,
    generate_review_html: bool = True,
    project_name: str = "",
) -> AudioApplyResult:
    """Apply dialogue gain, ducked music and SFX to a Kdenlive envelope."""
    _apply_started = time.perf_counter()
    configure_clean_cli()
    if job_state_path is None and video_path is None:
        raise ValueError("missing_audio_input")
    parsed_music = [
        item
        if isinstance(item, MusicPlacement)
        else MusicPlacement.model_validate(item)
        for item in music
    ]
    if music_tracks is not None:
        parsed_music = [
            item
            if isinstance(item, MusicPlacement)
            else MusicPlacement.model_validate(item)
            for item in music_tracks
        ]
    parsed_sfx = [
        item
        if isinstance(item, SfxPlacement)
        else SfxPlacement.model_validate(item)
        for item in sfx
    ]
    _pre_profile = (
        resolve_job_profile(job_state_path)
        if job_state_path is not None
        else None
    )
    _voice_only = (
        _pre_profile is not None
        and not _pre_profile.music_enabled
        and not _pre_profile.sfx_enabled
    )
    if (
        not parsed_music
        and not parsed_sfx
        and not normalize_dialogue
        and dialogue_gain_db_override is None
        and dialogue_mode != "normalized_wav"
        and not _voice_only
    ):
        raise ValueError("empty_audio_plan")
    output = Path(output_dir)
    for placement in [*parsed_music, *parsed_sfx]:
        if not placement.local_path:
            continue
        _resolve_local(placement.local_path, output)
    output.mkdir(parents=True, exist_ok=True)

    transcript: EditedTranscript
    original_job_dir: Path | None = None
    if job_state_path is not None:
        original_job_dir = Path(job_state_path).expanduser().parent
        job_path = _prepare_job_copy(Path(job_state_path), output)
        job = read_json_model(job_path, JobState)
        transcript = _load_transcript(
            job,
            job_path,
            Path(transcript_path) if transcript_path else None,
        )
    else:
        video = Path(str(video_path)).expanduser().resolve()
        job, job_path, transcript = _standalone_job(
            output,
            video,
            Path(transcript_path) if transcript_path else None,
        )
    channel_profile = resolve_job_profile(job)
    if voice_polish is None:
        voice_polish = channel_profile.voice_polish
    if ducking_mode is None:
        ducking_mode = channel_profile.ducking_mode
    _voice_only_profile = (
        not channel_profile.music_enabled
        and not channel_profile.sfx_enabled
    )
    audio_envelope = load_audio_envelope(job)
    catalog_bases = [output, job_path.parent]
    if original_job_dir is not None:
        catalog_bases.append(original_job_dir)
    catalog = _load_audio_catalogs(catalog_bases)
    parsed_music = [
        _derive_music_asset_id(
            _resolve_music_candidate(placement, catalog, output), index
        )
        for index, placement in enumerate(parsed_music)
    ]
    parsed_sfx = [
        _resolve_sfx_candidate(placement, catalog, output)
        for placement in parsed_sfx
    ]
    resolved_music = [
        (placement, _resolve_local(placement.local_path, output))
        for placement in parsed_music
    ]
    resolved_sfx = [
        (placement, _resolve_local(placement.local_path, output))
        for placement in parsed_sfx
    ]
    base = _load_base_timeline(job, job_path)
    profile = base.profile
    edited_duration = float(transcript.edited_duration_sec)
    if edited_duration <= 0:
        edited_duration = float(base.edited_duration_sec)

    measured_lufs: float | None = None
    true_peak_dbtp: float | None = None
    if dialogue_gain_db_override is not None:
        dialogue_gain_db = float(dialogue_gain_db_override)
    elif normalize_dialogue:
        info = measure_dialogue_gain_db(
            base,
            target_lufs=dialogue_target_lufs,
        )
        dialogue_gain_db = float(info.get("dialogue_gain_db") or 0.0)
        raw_measured = info.get("measured_lufs")
        measured_lufs = (
            float(raw_measured) if raw_measured is not None else None
        )
        raw_peak = info.get("true_peak_dbtp")
        true_peak_dbtp = (
            float(raw_peak) if raw_peak is not None else None
        )
    else:
        dialogue_gain_db = 0.0

    use_normalized_wav = False
    if dialogue_mode == "normalized_wav":
        use_normalized_wav = True
    elif (
        dialogue_mode == "auto"
        and dialogue_gain_db_override is None
        and measured_lufs is not None
    ):
        projected = measured_lufs + dialogue_gain_db
        if dialogue_target_lufs - projected > 1.5:
            use_normalized_wav = True
    if use_normalized_wav:
        dialogue_mode_used = "normalized_wav"
    elif normalize_dialogue or dialogue_gain_db_override is not None:
        dialogue_mode_used = "track_gain"
    else:
        dialogue_mode_used = "off"

    for placement in parsed_sfx:
        if placement.at_sec >= edited_duration:
            raise ValueError("sfx_out_of_bounds")
    for placement in parsed_music:
        if placement.start_sec >= edited_duration:
            raise ValueError("music_out_of_bounds")

    speech_intervals = build_speech_intervals(
        transcript,
        merge_pause_sec=(
            0.22 if ducking_mode == "tight_adaptive" else 0.40
        ),
        audio_envelope=audio_envelope,
    )
    breath_points_sec: list[float] = []
    if ducking_mode == "tight_adaptive":
        breath_points_sec = [0.0, max(0.0, edited_duration - 0.8)]
        grid = 90.0
        while grid < edited_duration:
            breath_points_sec.append(grid)
            grid += 90.0
    _layout2_audio = int(getattr(job, "layout_version", 1) or 1) >= 2
    _layout_audio = (
        ensure_project_layout(output) if _layout2_audio else None
    )
    assets_dir = (
        _layout_audio.audio_dir
        if _layout_audio is not None
        else output / "assets" / "audio"
    )
    assets_dir.mkdir(parents=True, exist_ok=True)

    dialogue_wav_path_str = ""
    if use_normalized_wav:
        dialogue_dest = assets_dir / "dialogue_a1_norm.wav"
        built = build_normalized_dialogue_wav(
            base,
            dialogue_dest,
            target_lufs=dialogue_target_lufs,
            true_peak_dbtp=-1.5,
            voice_polish=voice_polish,
        )
        dialogue_wav_path_str = str(dialogue_dest.resolve())
        raw_measured = built.get("measured_lufs")
        if raw_measured is not None:
            measured_lufs = float(raw_measured)
        raw_peak = built.get("true_peak_dbtp")
        if raw_peak is not None:
            true_peak_dbtp = float(raw_peak)
        dialogue_gain_db = 0.0

    if use_normalized_wav:
        effective_lufs = measured_lufs
    elif (
        measured_lufs is not None
        and normalize_dialogue
        and dialogue_gain_db_override is None
    ):
        effective_lufs = round(measured_lufs + dialogue_gain_db, 2)
    else:
        effective_lufs = None
    if not normalize_dialogue or effective_lufs is None:
        target_reached = True
    else:
        target_reached = (
            abs(effective_lufs - dialogue_target_lufs) <= 1.5
        )
    warnings: list[str] = []
    if not target_reached:
        warnings.append("dialogue_lufs_target_not_reached")

    entries: list[AssetEntry] = []
    review_items: list[ReviewItem] = []
    used_ids: set[str] = set()

    playlist_spans: dict[int, list[tuple[int, float, float, float, float]]] = {}
    if music_tracks is not None and len(resolved_music) >= 2:
        _durations = [
            float(probe_media(local).duration_sec)
            for _placement, local in resolved_music
        ]
        _total_start = min(
            float(pl.start_sec) for pl, _loc in resolved_music
        )
        _total_end = max(
            float(pl.end_sec) if pl.end_sec != 0.0 else edited_duration
            for pl, _loc in resolved_music
        )
        _total_end = min(_total_end, edited_duration)
        for _seg in build_playlist_music_segments(
            _durations,
            _total_start,
            _total_end,
            crossfade_sec=float(crossfade_sec),
            fps_num=profile.fps_num,
            fps_den=profile.fps_den,
        ):
            playlist_spans.setdefault(_seg[0], []).append(_seg)

    for music_index, (placement, local) in enumerate(resolved_music):
        uid = _unique_id(placement.asset_id, used_ids)
        prepared, probe = _prepare_music_file(
            local,
            assets_dir / f"{uid}.wav",
            dialogue_target_lufs,
        )
        start_sec = float(placement.start_sec)
        end_sec = (
            float(placement.end_sec)
            if placement.end_sec != 0.0
            else edited_duration
        )
        end_sec = min(end_sec, edited_duration)
        if music_index in playlist_spans:
            raw_segments = playlist_spans[music_index]
            segments = [
                (seg[1], seg[2], seg[3], seg[4]) for seg in raw_segments
            ]
        else:
            segments = build_looped_music_segments(
                start_sec,
                end_sec,
                float(probe.duration_sec),
                loop=placement.loop,
                loop_fade_sec=0.40,
                fps_num=profile.fps_num,
                fps_den=profile.fps_den,
            )
        for index, segment in enumerate(segments):
            seg_start, seg_end, seg_fade_in, seg_fade_out = segment
            is_first = index == 0
            is_last = index == len(segments) - 1
            fade_in_sec = placement.fade_in_sec if is_first else seg_fade_in
            fade_out_sec = (
                placement.fade_out_sec if is_last else seg_fade_out
            )
            keyframes = build_ducking_keyframes(
                seg_start,
                seg_end - seg_start,
                speech_intervals,
                fps_num=profile.fps_num,
                fps_den=profile.fps_den,
                base_gain_db=float(placement.base_gain_db),
                duck_gain_db=float(placement.duck_gain_db),
                ducking_mode=ducking_mode,
                breath_points_sec=breath_points_sec,
                audio_envelope=audio_envelope,
            )
            entries.append(
                AssetEntry(
                    asset_id=_segment_id(uid, index, len(segments)),
                    stage="audio",
                    kind="music",
                    path=str(prepared),
                    start_sec=seg_start,
                    end_sec=seg_end,
                    duration_sec=seg_end - seg_start,
                    provider=placement.provider,
                    creator=placement.creator,
                    license=placement.license,
                    license_version=placement.license_version,
                    source_url=_clean_source_url(placement.source_url),
                    approved=placement.approved,
                    meta={
                        "source_in_frame": 0,
                        "asset_duration_frames": _asset_frames(
                            float(probe.duration_sec),
                            profile,
                        ),
                        "sample_rate": probe.sample_rate,
                        "channels": probe.channels,
                        "fade_in_frames": _frames(fade_in_sec, profile),
                        "fade_out_frames": _frames(
                            fade_out_sec,
                            profile,
                        ),
                        "volume_keyframes": keyframes,
                    },
                )
            )
        if not any(
            start < end_sec and end > start_sec
            for start, end in speech_intervals
        ):
            warnings.append("music_ducking_no_speech_intervals")
        review_items.append(
            ReviewItem(
                asset_id=uid,
                kind="audio",
                local_path=str(prepared),
                start_sec=start_sec,
                end_sec=end_sec,
                spoken_context="",
                title=placement.title or uid,
                note=(
                    f"music base={placement.base_gain_db} "
                    f"duck={placement.duck_gain_db} loop={placement.loop}"
                ),
                creator=placement.creator,
                license=placement.license,
                license_version=placement.license_version,
                provider=placement.provider,
                source_url=_clean_source_url(placement.source_url),
            )
        )

    sfx_uids = [
        _unique_id(placement.asset_id, used_ids)
        for placement, _local in resolved_sfx
    ]
    sfx_jobs: dict[tuple[str, float], tuple[Path, Path]] = {}
    sfx_keys: list[tuple[str, float]] = []
    for (placement, local), uid in zip(
        resolved_sfx, sfx_uids, strict=True
    ):
        key = (
            os.path.normcase(str(local.resolve())),
            round(float(placement.max_duration_sec), 3),
        )
        sfx_keys.append(key)
        if key not in sfx_jobs:
            sfx_jobs[key] = (local, assets_dir / f"{uid}.wav")
    sfx_cancel = threading.Event()

    def _prepare_sfx_job(
        item: tuple[tuple[str, float], tuple[Path, Path]],
    ) -> tuple[Path, Any, float, float]:
        if sfx_cancel.is_set():
            raise RuntimeError("sfx_prepare_cancelled")
        _key, (src_path, dest_path) = item
        max_duration = float(_key[1])
        prepared_path, _probe = prepare_audio_wav(
            src_path, dest_path, kind="sfx"
        )
        leading_silence, peak_offset = analyze_sfx_envelope(
            prepared_path
        )
        trim_start = 0.0
        if leading_silence > 0.02:
            trim_start = max(0.0, leading_silence - 0.015)
        source_duration = float(_probe.duration_sec)
        if source_duration > max_duration:
            # Long SFX fallback: extract the peak-centered window
            # (peak - 0.35s .. +max_duration) with short fades.
            peak_sec = trim_start + float(peak_offset)
            win_start = max(0.0, peak_sec - 0.35)
            win_end = min(
                source_duration, win_start + max_duration
            )
            fade_out_start = max(win_start, win_end - 0.06)
            trimmed = dest_path.with_name(
                dest_path.stem + ".trimmed.wav"
            )
            run_ffmpeg_safe(
                [
                    find_ffmpeg(),
                    "-y",
                    "-i",
                    str(prepared_path),
                    "-af",
                    f"atrim=start={win_start:.6f}:end={win_end:.6f},"
                    "asetpts=PTS-STARTPTS,"
                    "afade=t=in:st=0:d=0.02,"
                    f"afade=t=out:st={fade_out_start - win_start:.6f}:d=0.06",
                    "-c:a",
                    "pcm_s16le",
                    str(trimmed),
                ],
                timeout=180.0,
                stage="vf_audio_sfx_trim",
            )
            trimmed.replace(dest_path)
            _lead2, peak2 = analyze_sfx_envelope(dest_path)
            return (
                prepared_path,
                probe_media(dest_path),
                round(float(win_start), 6),
                round(float(peak2), 6),
            )
        if trim_start > 0.0:
            trimmed = dest_path.with_name(
                dest_path.stem + ".trimmed.wav"
            )
            run_ffmpeg_safe(
                [
                    find_ffmpeg(),
                    "-y",
                    "-i",
                    str(prepared_path),
                    "-af",
                    f"atrim=start={trim_start:.6f},"
                    "asetpts=PTS-STARTPTS",
                    "-c:a",
                    "pcm_s16le",
                    str(trimmed),
                ],
                timeout=180.0,
                stage="vf_audio_sfx_trim",
            )
            trimmed.replace(dest_path)
        return (
            prepared_path,
            probe_media(dest_path),
            round(float(trim_start), 6),
            round(float(peak_offset), 6),
        )

    sfx_prepared: dict[tuple[str, float], tuple[Path, Any, float, float]] = {}
    if len(sfx_jobs) <= 1:
        for item in sfx_jobs.items():
            sfx_prepared[item[0]] = _prepare_sfx_job(item)
    else:
        sfx_errors: dict[tuple[str, float], BaseException] = {}
        with ThreadPoolExecutor(max_workers=3) as executor:
            futures = {
                executor.submit(_prepare_sfx_job, item): item[0]
                for item in sfx_jobs.items()
            }
            for fut in as_completed(futures):
                job_key = futures[fut]
                if fut.cancelled():
                    continue
                try:
                    sfx_prepared[job_key] = fut.result()
                except RuntimeError as exc:
                    if str(exc) == "sfx_prepare_cancelled":
                        continue
                    sfx_errors[job_key] = exc
                    sfx_cancel.set()
                    for pending in futures:
                        pending.cancel()
                except BaseException as exc:  # noqa: BLE001
                    sfx_errors[job_key] = exc
                    sfx_cancel.set()
                    for pending in futures:
                        pending.cancel()
        if sfx_errors:
            first_key = next(
                key for key in sfx_jobs if key in sfx_errors
            )
            raise sfx_errors[first_key]
    for (placement, _local), uid, sfx_key in zip(
        resolved_sfx, sfx_uids, sfx_keys, strict=True
    ):
        prepared, probe, leading_trimmed, peak_offset = sfx_prepared[
            sfx_key
        ]
        timeline_at = float(placement.at_sec)
        if placement.align_peak and placement.category in {
            "whoosh",
            "riser",
            "hit",
            "shutter",
            "sub_drop",
        }:
            timeline_at = max(
                0.0,
                placement.at_sec - min(float(peak_offset), 0.60),
            )
        room = edited_duration - timeline_at
        duration_sec = max(
            0.05,
            min(
                placement.max_duration_sec,
                float(probe.duration_sec),
                room,
            ),
        )
        end_sec = timeline_at + duration_sec
        entries.append(
            AssetEntry(
                asset_id=uid,
                stage="audio",
                kind="sfx",
                path=str(prepared),
                start_sec=float(timeline_at),
                end_sec=end_sec,
                duration_sec=duration_sec,
                provider=placement.provider,
                creator=placement.creator,
                license=placement.license,
                license_version=placement.license_version,
                source_url=_clean_source_url(placement.source_url),
                approved=placement.approved,
                meta={
                    "source_in_frame": 0,
                    "asset_duration_frames": _asset_frames(
                        float(probe.duration_sec),
                        profile,
                    ),
                    "sample_rate": probe.sample_rate,
                    "channels": probe.channels,
                    "gain_db": placement.gain_db,
                    "leading_silence_trimmed_sec": leading_trimmed,
                    "peak_offset_sec": peak_offset,
                    "fade_in_frames": _frames(
                        placement.fade_in_sec,
                        profile,
                    ),
                    "fade_out_frames": _frames(
                        placement.fade_out_sec,
                        profile,
                    ),
                },
            )
        )
        review_items.append(
            ReviewItem(
                asset_id=uid,
                kind="audio",
                local_path=str(prepared),
                start_sec=float(timeline_at),
                end_sec=end_sec,
                spoken_context=placement.reason,
                title=placement.title or uid,
                note=f"sfx gain={placement.gain_db}",
                creator=placement.creator,
                license=placement.license,
                license_version=placement.license_version,
                provider=placement.provider,
                source_url=_clean_source_url(placement.source_url),
            )
        )

    kdenlive_path, stage_path = resolve_target_kdenlive_path(
        output,
        job,
        project_name=project_name,
        stage="audio",
    )
    if project_name:
        stage_path = None
    manifest = StageManifest(
        stage="audio",
        base_video=job.base_video or job.source_video,
        assets=entries,
        kdenlive_path=str(kdenlive_path.resolve()),
        created_at_utc=datetime.now(UTC).isoformat(),
        meta={
            "dialogue_gain_db": dialogue_gain_db,
            "measured_lufs": measured_lufs,
            "true_peak_dbtp": true_peak_dbtp,
            "effective_lufs": effective_lufs,
            "target_reached": target_reached,
            "target_lufs": dialogue_target_lufs,
            "dialogue_mode": dialogue_mode_used,
            "dialogue_wav_path": dialogue_wav_path_str,
            "replay_spec": {
                "output_dir": str(output.resolve()),
                "music": [
                    item.model_dump(mode="json") for item in parsed_music
                ],
                "sfx": [
                    item.model_dump(mode="json") for item in parsed_sfx
                ],
                "max_sfx": len(parsed_sfx),
                "crossfade_sec": crossfade_sec,
                "voice_polish": voice_polish,
                "ducking_mode": ducking_mode,
                "normalize_dialogue": normalize_dialogue,
                "dialogue_target_lufs": dialogue_target_lufs,
                "dialogue_mode": dialogue_mode,
                "dialogue_gain_db_override": dialogue_gain_db_override,
                "generate_review_html": generate_review_html,
                "project_name": project_name,
            },
        },
    )
    manifest_path = (
        _layout_audio.manifests_dir / "audio.json"
        if _layout_audio is not None
        else output / "manifests" / "audio.json"
    )
    upsert_stage_manifest(
        job_path,
        manifest,
        manifest_path,
        kdenlive_path=kdenlive_path,
    )
    compile_envelope_kdenlive(job_path, kdenlive_path)
    if stage_path is not None:
        stage_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(kdenlive_path, stage_path)

    review_path: Path | None = None
    if generate_review_html and review_items:
        review_path = build_review_html(
            output,
            review_items,
            output_name=(
                "_dados/revisao/review_audio.html"
                if uses_dados_layout(output, job)
                else "review_audio.html"
            ),
            title="vf-audio — Revisão de Áudio",
        )
    approved_count = sum(
        1 for placement in parsed_music if placement.approved
    ) + sum(1 for placement in parsed_sfx if placement.approved)
    try:
        record_stage_metric(
            output,
            "audio",
            time.perf_counter() - _apply_started,
            {
                "music_count": len(parsed_music),
                "sfx_count": len(parsed_sfx),
            },
        )
    except Exception as exc:  # noqa: BLE001 - reported in warnings
        warnings.append(f"run_metrics_failed: {type(exc).__name__}")
    return AudioApplyResult(
        output_dir=str(output.resolve()),
        kdenlive_path=str(kdenlive_path.resolve()),
        manifest_path=str(manifest_path.resolve()),
        review_html_path=(
            str(review_path.resolve()) if review_path is not None else ""
        ),
        job_state_path=str(job_path.resolve()),
        music_count=len(parsed_music),
        sfx_count=len(parsed_sfx),
        approved_count=approved_count,
        dialogue_gain_db=dialogue_gain_db,
        measured_lufs=measured_lufs,
        true_peak_dbtp=true_peak_dbtp,
        effective_lufs=effective_lufs,
        target_reached=target_reached,
        dialogue_mode_used=dialogue_mode_used,
        dialogue_wav_path=dialogue_wav_path_str,
        warnings=warnings,
        voice_polish=voice_polish,
        ducking_mode=ducking_mode,
    )


def _load_stage_manifest(
    job: JobState, job_path: Path, stage: str
) -> StageManifest | None:
    raw = (job.manifests or {}).get(stage)
    if not raw:
        return None
    manifest_path = _resolve_path(job_path.parent, raw)
    if not manifest_path.is_file():
        return None
    try:
        return read_json_model(manifest_path, StageManifest)
    except ValueError:
        return None


def replay_audio_project(
    job_state_path: Path | str,
) -> AudioApplyResult:
    """Re-run audio apply from the stored ``replay_spec``.

    SFX placements are remapped onto fresh ``suggest_audio_cues``
    anchors computed from the *current* broll/motion manifests
    (same downloaded files, same category preferred, ``max_sfx``
    respected); music and voice parameters are replayed as-is.
    Raises ``ValueError("audio_replay_spec_missing")`` fail-closed
    when the audio manifest carries no spec.
    """
    job_path = Path(job_state_path).expanduser().resolve()
    job = read_json_model(job_path, JobState)
    manifest = _load_stage_manifest(job, job_path, "audio")
    spec = (manifest.meta or {}).get("replay_spec") if manifest else None
    if not isinstance(spec, dict) or not spec:
        raise ValueError("audio_replay_spec_missing")
    spec = dict(spec)
    output_dir = Path(str(spec.pop("output_dir", job_path.parent)))
    music_spec = spec.pop("music", [])
    sfx_spec = spec.pop("sfx", [])
    max_sfx = int(spec.pop("max_sfx", len(sfx_spec)) or 0)
    spec_sfx = [
        SfxPlacement.model_validate(item) for item in sfx_spec
    ]
    replay_sfx: list[SfxPlacement] = spec_sfx
    if spec_sfx:
        transcript = _load_transcript(job, job_path, None)
        cues = suggest_audio_cues(
            transcript,
            base_timeline=_load_base_timeline(job, job_path),
            broll_manifest=_load_stage_manifest(job, job_path, "broll"),
            motion_manifest=_load_stage_manifest(job, job_path, "motion"),
            max_sfx=max_sfx if max_sfx > 0 else len(spec_sfx),
        )
        fresh = [cue for cue in cues if cue.kind == "sfx"]
        if fresh:
            unused = list(spec_sfx)
            remapped: list[SfxPlacement] = []
            for cue in fresh:
                pick = next(
                    (
                        item
                        for item in unused
                        if item.category == cue.category
                    ),
                    unused[0] if unused else None,
                )
                if pick is None:
                    break
                unused.remove(pick)
                remapped.append(
                    pick.model_copy(
                        update={
                            "at_sec": cue.start_sec,
                            "gain_db": cue.gain_db,
                            "category": cue.category,
                            "reason": cue.reason or pick.reason,
                        }
                    )
                )
            replay_sfx = remapped
    return apply_audio_project(
        output_dir=output_dir,
        job_state_path=job_path,
        music=music_spec,
        sfx=replay_sfx,
        **spec,
    )


def render_audio_kdenlive(
    kdenlive_path: Path,
    output_mp4_path: Path | None = None,
    *,
    mode: Literal["preview", "final"] = "final",
    use_nvenc: bool = True,
    auto_suffix_if_locked: bool = True,
) -> MeltRenderResult:
    """Render an audio .kdenlive to MP4 explicitly through melt."""
    project = Path(kdenlive_path)
    output = (
        Path(output_mp4_path)
        if output_mp4_path is not None
        else project.with_suffix(".mp4")
    )
    return render_kdenlive_mp4(
        project,
        output,
        mode=mode,
        use_nvenc=use_nvenc,
        auto_suffix_if_locked=auto_suffix_if_locked,
    )
```

## File: vf-broll/src/vf_broll/mcp_server.py
```python
"""FastMCP server for free B-roll search and Kdenlive projects."""

from __future__ import annotations

import argparse
import inspect
import json
from collections.abc import Callable
from dataclasses import asdict
from functools import wraps
from pathlib import Path
from typing import Any, Literal

from fastmcp import FastMCP
from vf_core import __version__ as vf_core_version
from vf_core.approved_media import (
    list_approved_media,
    resolve_approved_dir,
)
from vf_core.contracts import (
    EditedTranscript,
    JobState,
    read_json_model,
)
from vf_core.env import configure_clean_cli
from vf_core.ffmpeg import CoreMediaError, find_ffmpeg, find_ffprobe
from vf_core.mcp_common import load_job_transcript, resolve_job_profile
from vf_core.melt import find_melt
from vf_core.nvenc import probe_nvenc
from vf_core.scene_map import load_scene_map
from vf_core.transcript import locate_phrase, resolve_transcript

from . import __version__
from .pipeline import (
    apply_broll_project,
    apply_broll_review_overrides,
    cleanup_unused_broll_pool,
    render_broll_kdenlive,
)
from .providers import (
    providers_status,
    search_broll,
    search_broll_batch,
)
from .slot_selector import suggest_broll_slots

mcp = FastMCP("vf-broll", version=__version__)

_FIX_HINTS = {
    "missing_broll_input": (
        "Informe job_state_path (modo 2b) ou video_path (mp4 avulso)."
    ),
    "empty_broll_placements": (
        "Envie ao menos um placement em items."
    ),
    "broll_asset_missing": (
        "Confira local_path: o arquivo precisa existir antes do apply."
    ),
    "broll_video_too_short": (
        "Use um vídeo B-roll com pelo menos 0,2 s."
    ),
    "broll_manifest_missing": (
        "Rode broll_apply antes de limpar o pool: falta "
        "manifests/broll.json no output_dir."
    ),
    "missing_broll_query": "Informe uma query curta para a busca.",
    "broll_anchor_phrase_not_found": (
        "A anchor_phrase não foi encontrada no transcript; "
        "use broll_locate_phrase ou informe start_sec/end_sec."
    ),
    "invalid_orientation": "Use landscape, portrait ou any.",
    "invalid_kind": "Use any, video ou image.",
    "transcript_not_found": (
        "Rode cut_plan (2b) ou forneça edited_transcript.json/"
        "transcript_path."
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
        if "broll_asset_missing" in str(exc):
            return "broll_asset_missing"
        if "broll_manifest_missing" in str(exc):
            return "broll_manifest_missing"
        return "media_error"
    if isinstance(exc, PermissionError):
        return "output_file_locked"
    message = str(exc)
    for code in (
        "missing_broll_input",
        "empty_broll_placements",
        "broll_asset_missing",
        "broll_video_too_short",
        "broll_manifest_missing",
        "missing_broll_query",
        "broll_anchor_phrase_not_found",
        "invalid_orientation",
        "invalid_kind",
        "transcript_not_found",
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


def _approved_media_health() -> dict[str, Any]:
    directory = resolve_approved_dir("broll")
    return {
        "dir": str(directory),
        "video_count": len(
            list_approved_media("broll", media_filter="video")
        ),
        "image_count": len(
            list_approved_media("broll", media_filter="image")
        ),
    }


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
    provider_status = providers_status()
    video_keyed = [
        name
        for name in ("pexels", "pixabay", "coverr")
        if provider_status[name]["configured"]
    ]
    image_keyed = [
        name
        for name in ("pexels", "pixabay", "unsplash")
        if provider_status[name]["configured"]
    ]
    video_degraded = not video_keyed
    capability_summary = {
        "video_keyed_providers": video_keyed,
        "image_keyed_providers": image_keyed,
        "video_degraded_keyless": video_degraded,
        "hint": (
            "Nenhuma chave de vídeo (PEXELS/PIXABAY/COVERR): a busca de "
            "vídeo usa os provedores keyless (wikimedia/archive) e a "
            "qualidade pode degradar até configurar uma chave."
            if video_degraded
            else "Provedores de vídeo com chave configurados."
        ),
    }
    return {
        "ok": bool(ffmpeg and ffprobe),
        "version": __version__,
        "vf_core_version": vf_core_version,
        "ffmpeg": ffmpeg,
        "ffprobe": ffprobe,
        "melt_path": str(melt) if melt is not None else None,
        "melt_ok": melt is not None,
        "nvenc": nvenc_payload,
        "providers": provider_status,
        "capability_summary": capability_summary,
        "approved_media": _approved_media_health(),
    }


def run_self_check() -> dict[str, Any]:
    """Return the health payload used by installers and setup_local."""
    return _health_payload()


def _load_transcript(
    job_state_path: str,
    video_path: str,
    transcript_path: str,
) -> EditedTranscript:
    if not job_state_path and not video_path:
        raise ValueError("missing_broll_input")
    if job_state_path:
        job_path = Path(job_state_path).expanduser()
        job = read_json_model(job_path, JobState)
        raw = transcript_path or job.edited_transcript_path
        if not raw:
            raise FileNotFoundError("transcript_not_found")
        path = Path(raw).expanduser()
        if not path.is_absolute():
            path = job_path.parent / path
        if not path.is_file():
            raise FileNotFoundError("transcript_not_found")
        try:
            return read_json_model(path, EditedTranscript)
        except ValueError as exc:
            raise ValueError("invalid_transcript_schema") from exc
    video = Path(video_path).expanduser().resolve()
    transcript, _ = resolve_transcript(
        video,
        transcript_path=(
            Path(transcript_path) if transcript_path else None
        ),
        work_dir=video.parent,
    )
    return transcript


@tool_guard
def broll_health_impl(work_dir: str = "") -> dict[str, Any]:
    """Report FFmpeg, melt, NVENC, providers and package versions."""
    return _health_payload()


@mcp.tool
def broll_health(work_dir: str = "") -> dict[str, Any]:
    """Report FFmpeg, melt, NVENC, providers and package versions."""
    return broll_health_impl(work_dir)


@tool_guard
def broll_suggest_slots_impl(
    job_state_path: str = "",
    video_path: str = "",
    transcript_path: str = "",
    max_slots: int = 0,
    min_gap_sec: float = 10.0,
    slot_duration_sec: float = 4.0,
    density_sec: float = 45.0,
    pair_video_and_image: bool = True,
    pre_roll_sec: float = 0.15,
    variable_pacing: bool = True,
    min_slot_duration_sec: float | None = None,
    max_slot_duration_sec: float | None = None,
    avoid_screen_recording: bool = True,
    coverage_mode: str = "",
    slots_per_45s: int = 0,
) -> dict[str, Any]:
    """Suggest B-roll slots from the edited transcript."""
    transcript = _load_transcript(
        job_state_path,
        video_path,
        transcript_path,
    )
    profile = resolve_job_profile(job_state_path or None)
    effective_min = (
        min_slot_duration_sec
        if min_slot_duration_sec is not None
        else profile.broll_min_duration_sec
    )
    effective_max = (
        max_slot_duration_sec
        if max_slot_duration_sec is not None
        else profile.broll_max_duration_sec
    )
    scene_map = None
    occupancy = None
    job: JobState | None = None
    if job_state_path:
        try:
            job = read_json_model(
                Path(job_state_path).expanduser(), JobState
            )
        except Exception:  # noqa: BLE001 - transcript load already raised
            job = None
    if job is not None:
        scene_map = load_scene_map(job)
        try:
            from vf_core.timeline_occupancy import (
                load_timeline_occupancy,
            )

            occupancy = load_timeline_occupancy(
                Path(job_state_path).expanduser()
            )
        except Exception:  # noqa: BLE001 - occupancy is best-effort
            occupancy = None
    _slot_warnings: list[str] = []
    slots = suggest_broll_slots(
        transcript,
        max_slots=max_slots,
        min_gap_sec=min_gap_sec,
        slot_duration_sec=slot_duration_sec,
        density_sec=density_sec,
        pair_video_and_image=pair_video_and_image,
        pre_roll_sec=pre_roll_sec,
        variable_pacing=variable_pacing,
        min_slot_duration_sec=effective_min,
        max_slot_duration_sec=effective_max,
        scene_map=scene_map,
        avoid_screen_recording=avoid_screen_recording,
        occupancy=occupancy,
        coverage_mode=coverage_mode or profile.broll_coverage_mode,
        slots_per_45s=(
            int(slots_per_45s)
            if slots_per_45s > 0
            else int(profile.broll_slots_per_45s)
        ),
        warnings_out=_slot_warnings,
    )
    warnings: list[str] = list(_slot_warnings)
    if (
        scene_map is not None
        and scene_map.segments
        and all(seg.is_screen_recording for seg in scene_map.segments)
        and not slots
    ):
        warnings.append("broll_all_segments_screen_recording")
    return {
        "ok": True,
        "warnings": warnings,
        "slots": [
            slot.model_dump(mode="json") for slot in slots
        ],
        "slot_count": len(slots),
        "video_count": sum(
            1 for slot in slots if slot.recommended_kind == "video"
        ),
        "image_count": sum(
            1 for slot in slots if slot.recommended_kind == "image"
        ),
        "total_suggested_sec": sum(
            slot.end_sec - slot.start_sec for slot in slots
        ),
    }


@mcp.tool
def broll_suggest_slots(
    job_state_path: str = "",
    video_path: str = "",
    transcript_path: str = "",
    max_slots: int = 0,
    min_gap_sec: float = 10.0,
    slot_duration_sec: float = 4.0,
    density_sec: float = 45.0,
    pair_video_and_image: bool = True,
    pre_roll_sec: float = 0.15,
    variable_pacing: bool = True,
    min_slot_duration_sec: float | None = None,
    max_slot_duration_sec: float | None = None,
    avoid_screen_recording: bool = True,
    coverage_mode: str = "",
    slots_per_45s: int = 0,
) -> dict[str, Any]:
    """Suggest B-roll slots from the edited transcript."""
    return broll_suggest_slots_impl(
        job_state_path=job_state_path,
        video_path=video_path,
        transcript_path=transcript_path,
        max_slots=max_slots,
        min_gap_sec=min_gap_sec,
        slot_duration_sec=slot_duration_sec,
        density_sec=density_sec,
        pair_video_and_image=pair_video_and_image,
        pre_roll_sec=pre_roll_sec,
        variable_pacing=variable_pacing,
        min_slot_duration_sec=min_slot_duration_sec,
        max_slot_duration_sec=max_slot_duration_sec,
        avoid_screen_recording=avoid_screen_recording,
        coverage_mode=coverage_mode,
        slots_per_45s=slots_per_45s,
    )


@tool_guard
def broll_locate_phrase_impl(
    job_state_path: str,
    query: str,
    near_sec: float | None = None,
    max_matches: int = 5,
) -> dict[str, Any]:
    """Locate a word/phrase in the job transcript exactly."""
    transcript = load_job_transcript(job_state_path)
    if transcript is None:
        raise FileNotFoundError("transcript_not_found")
    matches = locate_phrase(
        transcript,
        query,
        near_sec=near_sec,
        max_matches=max_matches,
    )
    return {
        "ok": True,
        "matches": [m.model_dump(mode="json") for m in matches],
        "count": len(matches),
    }


@mcp.tool
def broll_locate_phrase(
    job_state_path: str,
    query: str,
    near_sec: float | None = None,
    max_matches: int = 5,
) -> dict[str, Any]:
    """Locate a word/phrase in the job transcript exactly."""
    return broll_locate_phrase_impl(
        job_state_path=job_state_path,
        query=query,
        near_sec=near_sec,
        max_matches=max_matches,
    )


@tool_guard
def broll_search_impl(
    query: str,
    output_dir: str,
    kind: Literal["any", "video", "image"] = "any",
    orientation: Literal[
        "landscape",
        "portrait",
        "any",
    ] = "landscape",
    limit: int = 5,
    local_media_dir: str = "",
    providers: list[str] | None = None,
    allow_ai_generated: bool = False,
    use_cache: bool = True,
    shared_cache_dir: str = "",
    source_mode: Literal["auto", "approved_only", "online_only"] = "auto",
    approved_dir: str = "",
    job_state_path: str = "",
    context_text: str = "",
    exclude_candidate_ids: list[str] | None = None,
) -> dict[str, Any]:
    """Search free providers in cascade and download valid media."""
    effective_approved = approved_dir
    if not effective_approved and job_state_path:
        effective_approved = resolve_job_profile(
            job_state_path
        ).local_broll_dir
    candidates, warnings = search_broll(
        query,
        Path(output_dir),
        kind=kind,
        orientation=orientation,
        limit=limit,
        local_media_dir=local_media_dir or None,
        providers=providers,
        allow_ai_generated=allow_ai_generated,
        use_cache=use_cache,
        shared_cache_dir=shared_cache_dir or None,
        source_mode=source_mode,
        approved_dir=effective_approved or None,
        context_text=context_text,
        exclude_candidate_ids=exclude_candidate_ids,
    )
    return {
        "ok": True,
        "query": query,
        "kind": kind,
        "orientation": orientation,
        "candidates": [
            candidate.model_dump(mode="json")
            for candidate in candidates
        ],
        "count": len(candidates),
        "warnings": warnings,
    }


@mcp.tool
def broll_search(
    query: str,
    output_dir: str,
    kind: Literal["any", "video", "image"] = "any",
    orientation: Literal[
        "landscape",
        "portrait",
        "any",
    ] = "landscape",
    limit: int = 5,
    local_media_dir: str = "",
    providers: list[str] | None = None,
    allow_ai_generated: bool = False,
    use_cache: bool = True,
    shared_cache_dir: str = "",
    source_mode: Literal["auto", "approved_only", "online_only"] = "auto",
    approved_dir: str = "",
    job_state_path: str = "",
    context_text: str = "",
    exclude_candidate_ids: list[str] | None = None,
) -> dict[str, Any]:
    """Search free providers in cascade and download valid media."""
    return broll_search_impl(
        query=query,
        output_dir=output_dir,
        kind=kind,
        orientation=orientation,
        limit=limit,
        local_media_dir=local_media_dir,
        providers=providers,
        allow_ai_generated=allow_ai_generated,
        use_cache=use_cache,
        shared_cache_dir=shared_cache_dir,
        source_mode=source_mode,
        approved_dir=approved_dir,
        job_state_path=job_state_path,
        context_text=context_text,
        exclude_candidate_ids=exclude_candidate_ids,
    )


@tool_guard
def broll_search_batch_impl(
    queries: list[dict[str, Any]] | list[str],
    output_dir: str,
    kind: Literal["any", "video", "image"] = "any",
    orientation: Literal[
        "landscape",
        "portrait",
        "any",
    ] = "landscape",
    limit: int = 2,
    local_media_dir: str = "",
    providers: list[str] | None = None,
    allow_ai_generated: bool = False,
    use_cache: bool = True,
    shared_cache_dir: str = "",
    source_mode: Literal["auto", "approved_only", "online_only"] = "auto",
    approved_dir: str = "",
    job_state_path: str = "",
    context_text: str = "",
    exclude_candidate_ids: list[str] | None = None,
) -> dict[str, Any]:
    """Search several queries in batch sharing one HTTP client.

    ``queries`` aceita strings ou dicts
    ``{"query": str, "kind": "any"|"video"|"image",
    "limit": int, "orientation": str}``; circuit-breaker 429 por
    provedor e warnings do lote deduplicados (máx. 25).
    """
    effective_approved = approved_dir
    if not effective_approved and job_state_path:
        effective_approved = resolve_job_profile(
            job_state_path
        ).local_broll_dir
    results_by_query, warnings = search_broll_batch(
        queries,
        Path(output_dir),
        kind=kind,
        orientation=orientation,
        limit=limit,
        local_media_dir=local_media_dir or None,
        providers=providers,
        allow_ai_generated=allow_ai_generated,
        use_cache=use_cache,
        shared_cache_dir=shared_cache_dir or None,
        source_mode=source_mode,
        approved_dir=effective_approved or None,
        context_text=context_text,
        exclude_candidate_ids=exclude_candidate_ids,
    )
    _warnings_log = Path(output_dir) / "cache" / "broll_warnings.json"
    return {
        "ok": True,
        "results": [
            {
                "query": entry["query"],
                "kind": entry.get("kind", kind),
                "candidates": [
                    {
                        **candidate.model_dump(mode="json"),
                        "low_relevance": (
                            candidate.relevance_score < 0.18
                        ),
                    }
                    for candidate in entry["items"]
                ],
                "count": len(entry["items"]),
                "warnings": entry["warnings"],
            }
            for entry in results_by_query
        ],
        "query_count": len(results_by_query),
        "candidates_html_path": (
            str(Path(output_dir) / "broll_candidates.html")
            if (Path(output_dir) / "broll_candidates.html").is_file()
            else None
        ),
        "warnings": warnings,
        "warnings_log_path": (
            str(_warnings_log)
            if "warnings_truncated_count" in warnings
            and _warnings_log.is_file()
            else None
        ),
    }


@mcp.tool
def broll_search_batch(
    queries: list[dict[str, Any]] | list[str],
    output_dir: str,
    kind: Literal["any", "video", "image"] = "any",
    orientation: Literal[
        "landscape",
        "portrait",
        "any",
    ] = "landscape",
    limit: int = 2,
    local_media_dir: str = "",
    providers: list[str] | None = None,
    allow_ai_generated: bool = False,
    use_cache: bool = True,
    shared_cache_dir: str = "",
    source_mode: Literal["auto", "approved_only", "online_only"] = "auto",
    approved_dir: str = "",
    job_state_path: str = "",
    context_text: str = "",
    exclude_candidate_ids: list[str] | None = None,
) -> dict[str, Any]:
    """Search several queries in batch sharing one HTTP client."""
    return broll_search_batch_impl(
        queries=queries,
        output_dir=output_dir,
        kind=kind,
        orientation=orientation,
        limit=limit,
        local_media_dir=local_media_dir,
        providers=providers,
        allow_ai_generated=allow_ai_generated,
        use_cache=use_cache,
        shared_cache_dir=shared_cache_dir,
        source_mode=source_mode,
        approved_dir=approved_dir,
        job_state_path=job_state_path,
        context_text=context_text,
        exclude_candidate_ids=exclude_candidate_ids,
    )


@tool_guard
def broll_apply_impl(
    output_dir: str,
    items: list[dict[str, Any]],
    job_state_path: str = "",
    video_path: str = "",
    transcript_path: str = "",
    generate_review_html: bool = True,
    project_name: str = "",
    overrides_path: str = "",
    background_image_path: str = "",
    default_fit_mode: str = "auto",
    avoid_screen_recording: bool = True,
    full_cover: bool = False,
) -> dict[str, Any]:
    """Apply approved B-roll placements to a cumulative Kdenlive project."""
    result = apply_broll_project(
        output_dir=Path(output_dir),
        placements=items,
        job_state_path=(
            Path(job_state_path) if job_state_path else None
        ),
        video_path=(
            Path(video_path) if video_path else None
        ),
        transcript_path=(
            Path(transcript_path) if transcript_path else None
        ),
        generate_review_html=generate_review_html,
        project_name=project_name,
        overrides_path=Path(overrides_path) if overrides_path else None,
        background_image_path=background_image_path,
        default_fit_mode=default_fit_mode,
        avoid_screen_recording=avoid_screen_recording,
        full_cover=full_cover,
    )
    return {"ok": True, **result.model_dump()}


@mcp.tool
def broll_apply(
    output_dir: str,
    items: list[dict[str, Any]],
    job_state_path: str = "",
    video_path: str = "",
    transcript_path: str = "",
    generate_review_html: bool = True,
    project_name: str = "",
    overrides_path: str = "",
    background_image_path: str = "",
    default_fit_mode: str = "auto",
    avoid_screen_recording: bool = True,
    full_cover: bool = False,
) -> dict[str, Any]:
    """Apply approved B-roll placements to a cumulative Kdenlive project."""
    return broll_apply_impl(
        output_dir=output_dir,
        items=items,
        job_state_path=job_state_path,
        video_path=video_path,
        transcript_path=transcript_path,
        generate_review_html=generate_review_html,
        project_name=project_name,
        overrides_path=overrides_path,
        background_image_path=background_image_path,
        default_fit_mode=default_fit_mode,
        avoid_screen_recording=avoid_screen_recording,
        full_cover=full_cover,
    )


@tool_guard
def broll_apply_review_impl(
    job_state_path: str,
    overrides_path: str,
    output_dir: str,
    compile_kdenlive: bool = True,
    refresh_downstream: bool = True,
) -> dict[str, Any]:
    """Reapply review overrides, recompile, validate and dashboard."""
    return apply_broll_review_overrides(
        job_state_path,
        overrides_path,
        output_dir,
        compile_kdenlive=compile_kdenlive,
        refresh_downstream=refresh_downstream,
    )


@mcp.tool
def broll_apply_review(
    job_state_path: str,
    overrides_path: str,
    output_dir: str,
    compile_kdenlive: bool = True,
    refresh_downstream: bool = True,
) -> dict[str, Any]:
    """Reapply review overrides, recompile, validate and dashboard."""
    return broll_apply_review_impl(
        job_state_path=job_state_path,
        overrides_path=overrides_path,
        output_dir=output_dir,
        compile_kdenlive=compile_kdenlive,
        refresh_downstream=refresh_downstream,
    )


@tool_guard
def broll_render_impl(
    kdenlive_path: str,
    output_mp4_path: str = "",
    mode: Literal["preview", "final"] = "final",
    use_nvenc: bool = True,
    auto_suffix_if_locked: bool = True,
) -> dict[str, Any]:
    """Render a B-roll .kdenlive to MP4 explicitly via melt."""
    result = render_broll_kdenlive(
        Path(kdenlive_path),
        Path(output_mp4_path) if output_mp4_path else None,
        mode=mode,
        use_nvenc=use_nvenc,
        auto_suffix_if_locked=auto_suffix_if_locked,
    )
    return {"ok": True, **result.model_dump()}


@mcp.tool
def broll_render(
    kdenlive_path: str,
    output_mp4_path: str = "",
    mode: Literal["preview", "final"] = "final",
    use_nvenc: bool = True,
    auto_suffix_if_locked: bool = True,
) -> dict[str, Any]:
    """Render a B-roll .kdenlive to MP4 explicitly via melt."""
    return broll_render_impl(
        kdenlive_path=kdenlive_path,
        output_mp4_path=output_mp4_path,
        mode=mode,
        use_nvenc=use_nvenc,
        auto_suffix_if_locked=auto_suffix_if_locked,
    )


@tool_guard
def broll_cleanup_unused_impl(output_dir: str) -> dict[str, Any]:
    """Remove unreferenced downloads from ``broll_pool/``."""
    return cleanup_unused_broll_pool(Path(output_dir))


@mcp.tool
def broll_cleanup_unused(output_dir: str) -> dict[str, Any]:
    """Remove unreferenced downloads from ``broll_pool/``."""
    return broll_cleanup_unused_impl(output_dir)


def main(argv: list[str] | None = None) -> int:
    configure_clean_cli()
    parser = argparse.ArgumentParser(prog="vf-broll-mcp")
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
```

## File: vf-broll/src/vf_broll/__init__.py
```python
"""Free B-roll search and Ken Burns Kdenlive projects."""

__version__ = "1.16.0"
```

## File: vf-audio/src/vf_audio/__init__.py
```python
"""Free music/SFX search, dialogue gain and ducking for VF Studio."""

__version__ = "1.17.0"
```

## File: vf-broll/src/vf_broll/pipeline.py
```python
"""Kdenlive-first B-roll pipeline with opt-in melt rendering."""

from __future__ import annotations

import json
import re
import shutil
import threading
import time
from collections.abc import Sequence
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import UTC, datetime
from pathlib import Path
from typing import Any, Literal
from uuid import uuid4

from PIL import Image, ImageEnhance, ImageFilter, ImageOps, UnidentifiedImageError
from vf_core.contracts import (
    AssetEntry,
    EditedTranscript,
    JobState,
    ReviewItem,
    StageManifest,
    read_json_model,
    validate_source_url,
    write_json_atomic,
)
from vf_core.env import configure_clean_cli
from vf_core.envelope import (
    BaseTimeline,
    base_timeline_from_video,
    compile_envelope_kdenlive,
    upsert_stage_manifest,
)
from vf_core.ffmpeg import (
    CoreMediaError,
    find_ffmpeg,
    probe_media,
    run_ffmpeg_safe,
)
from vf_core.kdenlive import KdenliveProfile
from vf_core.mcp_common import resolve_job_profile
from vf_core.melt import MeltRenderResult, render_kdenlive_mp4
from vf_core.progress import TaskProgress
from vf_core.review import build_review_html
from vf_core.scene_map import load_scene_map
from vf_core.transcript import locate_phrase, resolve_transcript
from vf_core.validator import validate_final_project
from vf_core.workspace import (
    build_project_dashboard_html,
    collect_referenced_media_paths,
    ensure_project_layout,
    record_stage_metric,
    refresh_downstream_stages,
    resolve_or_copy_job_state,
    resolve_target_kdenlive_path,
)

from .models import BrollApplyResult, BrollCandidate, BrollPlacement
from .motion import build_ken_burns_keyframes
from .slot_selector import _pick_anchor_word


def _clean_source_url(value: str) -> str:
    try:
        return validate_source_url(value)
    except ValueError:
        return ""


def _resolve_path(base: Path, raw: str) -> Path:
    path = Path(raw).expanduser()
    return path if path.is_absolute() else base / path


def _frame_at(
    seconds: float,
    fps_num: int,
    fps_den: int,
) -> int:
    return max(
        0,
        int(round(seconds * fps_num / fps_den)),
    )


def _load_base_timeline(
    job: JobState,
    job_path: Path,
) -> BaseTimeline:
    if job.base_timeline_path:
        return read_json_model(
            _resolve_path(job_path.parent, job.base_timeline_path),
            BaseTimeline,
        )
    source = _resolve_path(
        job_path.parent,
        job.base_video or job.source_video,
    )
    return base_timeline_from_video(source)


def _prepare_job_copy(
    job_path: Path,
    output_dir: Path,
) -> Path:
    return resolve_or_copy_job_state(job_path, output_dir)


def _standalone_job(
    output_dir: Path,
    video_path: Path,
    transcript_path: Path | None,
) -> tuple[JobState, Path, EditedTranscript]:
    base = base_timeline_from_video(video_path)
    base_path = output_dir / "base_timeline.json"
    write_json_atomic(base_path, base)
    transcript, resolved = resolve_transcript(
        video_path,
        transcript_path=transcript_path,
        work_dir=output_dir / "work",
    )
    job = JobState(
        job_id=output_dir.name or "broll",
        project_dir=str(output_dir),
        source_video=str(video_path.expanduser().resolve()),
        base_video="",
        base_timeline_path=str(base_path.resolve()),
        edited_transcript_path=str(resolved),
        completed_stages=[],
        manifests={},
    )
    job_path = output_dir / "job_state.json"
    write_json_atomic(job_path, job)
    return job, job_path, transcript


def _unique_id(raw: str, used: set[str]) -> str:
    candidate = raw
    index = 2
    while candidate in used:
        candidate = f"{raw}_{index}"
        index += 1
    used.add(candidate)
    return candidate


def _even_dimension(value: float) -> int:
    rounded = int(round(value))
    return max(2, rounded - (rounded % 2))


def _prepare_cover_image(
    source: Path,
    dest: Path,
    profile: KdenliveProfile,
) -> Path:
    dest.parent.mkdir(parents=True, exist_ok=True)
    target_size = (
        _even_dimension(profile.width * 1.20),
        _even_dimension(profile.height * 1.20),
    )
    temporary = dest.with_name(
        f"{dest.stem}.tmp.{uuid4().hex}.png"
    )
    try:
        with Image.open(source) as image:
            image.load()
            fitted = ImageOps.fit(
                ImageOps.exif_transpose(image).convert("RGB"),
                target_size,
                method=Image.LANCZOS,
            )
            fitted.save(temporary, format="PNG")
        temporary.replace(dest)
    except (UnidentifiedImageError, OSError) as exc:
        raise ValueError("invalid_image_asset") from exc
    finally:
        temporary.unlink(missing_ok=True)
    return dest.resolve()


def _image_size(path: Path) -> tuple[int, int]:
    try:
        with Image.open(path) as image:
            image.load()
            return image.size
    except (UnidentifiedImageError, OSError) as exc:
        raise ValueError("invalid_image_asset") from exc


def _video_frames(
    total_frames: int,
    duration_sec: float,
    fps_num: int,
    fps_den: int,
) -> int:
    if total_frames > 0:
        return total_frames
    if fps_num <= 0 or fps_den <= 0:
        return 1
    return max(
        1,
        int(round(duration_sec * fps_num / fps_den)),
    )


def _save_png_atomic(image: Image.Image, dest: Path) -> Path:
    dest.parent.mkdir(parents=True, exist_ok=True)
    temporary = dest.with_name(
        f"{dest.stem}.tmp.{uuid4().hex}.png"
    )
    try:
        image.save(temporary, format="PNG")
        temporary.replace(dest)
    finally:
        temporary.unlink(missing_ok=True)
    return dest.resolve()


def _prepare_blur_bg_image(
    source: Path,
    dest: Path,
    profile: KdenliveProfile,
) -> Path:
    target_size = (
        _even_dimension(profile.width * 1.20),
        _even_dimension(profile.height * 1.20),
    )
    with Image.open(source) as image:
        rgb = ImageOps.exif_transpose(image).convert("RGB")
        background = ImageOps.fit(rgb, target_size, method=Image.LANCZOS)
        background = background.filter(ImageFilter.GaussianBlur(24))
        background = ImageEnhance.Brightness(background).enhance(0.65)
        foreground = ImageOps.contain(rgb, target_size, method=Image.LANCZOS)
        canvas = background.convert("RGBA")
        offset = (
            (target_size[0] - foreground.width) // 2,
            (target_size[1] - foreground.height) // 2,
        )
        canvas.paste(foreground, offset)
    return _save_png_atomic(canvas.convert("RGB"), dest)


def _prepare_contain_rgba(
    source: Path,
    dest: Path,
    profile: KdenliveProfile,
) -> Path:
    target_size = (
        _even_dimension(profile.width * 1.20),
        _even_dimension(profile.height * 1.20),
    )
    with Image.open(source) as image:
        rgba = ImageOps.exif_transpose(image).convert("RGBA")
        foreground = ImageOps.contain(
            rgba, target_size, method=Image.LANCZOS
        )
        canvas = Image.new("RGBA", target_size, (0, 0, 0, 0))
        offset = (
            (target_size[0] - foreground.width) // 2,
            (target_size[1] - foreground.height) // 2,
        )
        canvas.paste(foreground, offset, foreground)
    return _save_png_atomic(canvas, dest)


def _prepare_video_clip(
    source: Path,
    dest: Path,
    *,
    source_in_sec: float,
    duration_sec: float,
    probe: Any,
    profile: KdenliveProfile,
) -> Path:
    """Cut one placement window, normalized to the exact canvas frame.

    The prepared ``.mkv`` already carries the cover crop (scale +
    center crop to canvas size), so envelope clips must never add a
    second ``avfilter.crop`` on top of it. The output duration is
    the exact slot duration (looped when the source window is short).
    """
    dest.parent.mkdir(parents=True, exist_ok=True)
    temporary = dest.with_name(
        f"{dest.stem}.tmp.{uuid4().hex}{dest.suffix}"
    )
    width = int(profile.width)
    height = int(profile.height)
    fps_value = max(
        1, int(round(profile.fps_num / max(1, profile.fps_den)))
    )
    graph = (
        f"scale={width}:{height}:force_original_aspect_ratio=increase,"
        f"crop={width}:{height},fps={fps_value},format=yuv420p"
    )
    available_sec = float(probe.duration_sec) - float(source_in_sec)
    prepare_sec = float(duration_sec) + 0.12
    args: list[str] = [find_ffmpeg(), "-y"]
    if available_sec < float(duration_sec) + 0.15:
        args += ["-stream_loop", "-1"]
    args += [
        "-ss",
        f"{max(0.0, float(source_in_sec)):.6f}",
        "-i",
        str(source),
        "-vf",
        graph,
        "-an",
        "-t",
        f"{prepare_sec:.6f}",
        "-c:v",
        "libx264",
        "-preset",
        "ultrafast",
        "-crf",
        "18",
        "-pix_fmt",
        "yuv420p",
        str(temporary),
    ]
    try:
        run_ffmpeg_safe(
            args,
            timeout=360.0,
            stage="broll_prepare_video_clip",
        )
        temporary.replace(dest)
    finally:
        temporary.unlink(missing_ok=True)
    return dest.resolve()


def _prepare_blur_bg_video(
    source: Path,
    dest: Path,
    *,
    source_in_sec: float,
    duration_sec: float,
    profile: KdenliveProfile,
    probe: Any,
) -> Path:
    dest.parent.mkdir(parents=True, exist_ok=True)
    temporary = dest.with_name(
        f"{dest.stem}.tmp.{uuid4().hex}{dest.suffix}"
    )
    width = int(profile.width)
    height = int(profile.height)
    graph = (
        "[0:v]split=2[a][b];"
        f"[a]scale={width}:{height}:force_original_aspect_ratio=increase,"
        f"crop={width}:{height},gblur=sigma=20,"
        "eq=brightness=-0.3[bg];"
        f"[b]scale={width}:{height}:force_original_aspect_ratio=decrease[fg];"
        "[bg][fg]overlay=(W-w)/2:(H-h)/2,format=yuv420p[v]"
    )
    args: list[str] = [find_ffmpeg(), "-y"]
    if float(probe.duration_sec) < source_in_sec + duration_sec:
        args += ["-stream_loop", "-1"]
    args += [
        "-ss",
        f"{max(0.0, float(source_in_sec)):.6f}",
        "-t",
        f"{float(duration_sec):.6f}",
        "-i",
        str(source),
        "-filter_complex",
        graph,
        "-map",
        "[v]",
        "-an",
        "-c:v",
        "libx264",
        "-preset",
        "ultrafast",
        "-crf",
        "18",
        str(temporary),
    ]
    try:
        run_ffmpeg_safe(
            args,
            timeout=360.0,
            stage="broll_prepare_blur_bg_video",
        )
        temporary.replace(dest)
    finally:
        temporary.unlink(missing_ok=True)
    return dest.resolve()


def _prepare_custom_fg_video(
    source: Path,
    dest: Path,
    *,
    source_in_sec: float,
    duration_sec: float,
    profile: KdenliveProfile,
    probe: Any,
) -> Path:
    dest.parent.mkdir(parents=True, exist_ok=True)
    temporary = dest.with_name(
        f"{dest.stem}.tmp.{uuid4().hex}{dest.suffix}"
    )
    width = int(profile.width)
    height = int(profile.height)
    fps_value = max(1, int(round(profile.fps_num / max(1, profile.fps_den))))
    graph = (
        "[0:v]format=yuva420p,geq=r='0':g='0':b='0':a='0'[bg];"
        f"[1:v]scale={width}:{height}:force_original_aspect_ratio=decrease,"
        "format=yuva420p,setpts=PTS-STARTPTS[fg];"
        "[bg][fg]overlay=(W-w)/2:(H-h)/2,format=yuva420p[v]"
    )
    args: list[str] = [
        find_ffmpeg(),
        "-y",
        "-f",
        "lavfi",
        "-i",
        f"color=c=black@0.0:s={width}x{height}:d={float(duration_sec):.6f}:r={fps_value}",
    ]
    if float(probe.duration_sec) < source_in_sec + duration_sec:
        args += ["-stream_loop", "-1"]
    args += [
        "-ss",
        f"{max(0.0, float(source_in_sec)):.6f}",
        "-t",
        f"{float(duration_sec):.6f}",
        "-i",
        str(source),
        "-filter_complex",
        graph,
        "-map",
        "[v]",
        "-an",
        "-c:v",
        "libvpx-vp9",
        "-pix_fmt",
        "yuva420p",
        "-auto-alt-ref",
        "0",
        "-b:v",
        "0",
        "-crf",
        "30",
        str(temporary),
    ]
    try:
        run_ffmpeg_safe(
            args,
            timeout=360.0,
            stage="broll_prepare_custom_fg_video",
        )
        temporary.replace(dest)
    finally:
        temporary.unlink(missing_ok=True)
    return dest.resolve()


def _background_asset_entry(
    placement: BrollPlacement,
    bg_prepared: Path,
    profile: KdenliveProfile,
    *,
    asset_id: str,
    duration_frames: int,
) -> AssetEntry:
    width, height = _image_size(bg_prepared)
    return AssetEntry(
        asset_id=asset_id,
        stage="broll",
        kind="image",
        path=str(bg_prepared),
        start_sec=placement.start_sec,
        end_sec=placement.end_sec,
        duration_sec=placement.end_sec - placement.start_sec,
        z_hint=max(0, placement.z_hint - 1),
        screen_zone="fullscreen",
        provider=placement.provider,
        creator=placement.creator,
        license=placement.license,
        license_version=placement.license_version,
        source_url="",
        approved=placement.approved,
        meta={
            "width": width,
            "height": height,
            "asset_duration_frames": duration_frames,
            "transform_keyframes": [
                {
                    "frame_offset": 0,
                    "x": 0,
                    "y": 0,
                    "width": profile.width,
                    "height": profile.height,
                    "opacity": 1.0,
                    "rotation": 0.0,
                }
            ],
        },
    )


def _probe_cached(
    path: Path,
    cache: dict[str, Any] | None,
    lock: threading.Lock | None,
) -> Any:
    """``probe_media`` memoized by resolved path for one apply call."""
    if cache is None:
        return probe_media(path)
    key = str(Path(path).resolve())
    if lock is not None:
        with lock:
            hit = cache.get(key)
    else:
        hit = cache.get(key)
    if hit is not None:
        return hit
    probed = probe_media(path)
    if lock is not None:
        with lock:
            cache[key] = probed
    else:
        cache[key] = probed
    return probed


def _asset_from_placement(
    placement: BrollPlacement,
    local: Path,
    profile: KdenliveProfile,
    *,
    asset_id: str,
    prepared_dir: Path,
    fit_mode: str,
    background_path: Path | None = None,
    probe_cache: dict[str, Any] | None = None,
    probe_lock: threading.Lock | None = None,
) -> tuple[AssetEntry, AssetEntry | None]:
    duration_frames = max(
        1,
        _frame_at(
            placement.end_sec,
            profile.fps_num,
            profile.fps_den,
        )
        - _frame_at(
            placement.start_sec,
            profile.fps_num,
            profile.fps_den,
        ),
    )
    fade_in_frames = (
        0
        if placement.motion in ("slide_in_right", "slide_in_bottom")
        else _frame_at(
            placement.fade_in_sec,
            profile.fps_num,
            profile.fps_den,
        )
    )
    fade_out_frames = _frame_at(
        placement.fade_out_sec,
        profile.fps_num,
        profile.fps_den,
    )
    meta: dict[str, object] = {
        "motion": placement.motion,
        "video_fade_in_frames": fade_in_frames,
        "video_fade_out_frames": fade_out_frames,
        "transition": placement.transition,
        "query": placement.query,
        "provider": placement.provider,
    }
    if placement.anchor_phrase:
        meta["anchor_phrase"] = placement.anchor_phrase
        meta["anchor_resolved_sec"] = round(
            float(placement.anchor_word_sec or placement.start_sec),
            6,
        )
    bg_entry: AssetEntry | None = None
    if placement.kind == "image":
        if fit_mode == "blur_bg":
            prepared = _prepare_blur_bg_image(
                local,
                prepared_dir / f"{asset_id}.png",
                profile,
            )
        elif fit_mode == "custom_bg":
            if background_path is None or not background_path.is_file():
                raise FileNotFoundError("broll_background_missing")
            bg_prepared = _prepare_cover_image(
                background_path,
                prepared_dir / f"{asset_id}_bg.png",
                profile,
            )
            bg_entry = _background_asset_entry(
                placement,
                bg_prepared,
                profile,
                asset_id=f"{asset_id}_bg"[:64],
                duration_frames=duration_frames,
            )
            prepared = _prepare_contain_rgba(
                local,
                prepared_dir / f"{asset_id}.png",
                profile,
            )
        else:
            prepared = _prepare_cover_image(
                local,
                prepared_dir / f"{asset_id}.png",
                profile,
            )
        width, height = _image_size(prepared)
        meta.update(
            {
                "width": width,
                "height": height,
                "asset_duration_frames": duration_frames,
            }
        )
        meta["transform_keyframes"] = build_ken_burns_keyframes(
            placement.motion,
            canvas_width=profile.width,
            canvas_height=profile.height,
            duration_frames=duration_frames,
            zoom_factor=placement.zoom_factor,
            fps=max(
                1,
                int(round(profile.fps_num / max(1, profile.fps_den))),
            ),
        )
        asset_path = prepared
        kind: Literal["image", "video"] = "image"
    else:
        probe = _probe_cached(local, probe_cache, probe_lock)
        if not probe.has_video:
            raise ValueError("invalid_broll_video")
        if probe.duration_sec < 0.2:
            raise ValueError("broll_video_too_short")
        if probe.duration_sec > 180.0:
            raise ValueError("broll_video_too_long")
        clip_seconds = placement.end_sec - placement.start_sec
        source_in_sec = min(
            placement.source_in_sec,
            max(0.0, float(probe.duration_sec) - clip_seconds),
        )
        if fit_mode == "custom_bg":
            if background_path is None or not background_path.is_file():
                raise FileNotFoundError("broll_background_missing")
            bg_prepared = _prepare_cover_image(
                background_path,
                prepared_dir / f"{asset_id}_bg.png",
                profile,
            )
            bg_entry = _background_asset_entry(
                placement,
                bg_prepared,
                profile,
                asset_id=f"{asset_id}_bg"[:64],
                duration_frames=duration_frames,
            )
            prepared = _prepare_custom_fg_video(
                local,
                prepared_dir / f"{asset_id}.webm",
                source_in_sec=source_in_sec,
                duration_sec=clip_seconds,
                profile=profile,
                probe=probe,
            )
        elif fit_mode == "blur_bg":
            prepared = _prepare_blur_bg_video(
                local,
                prepared_dir / f"{asset_id}.mkv",
                source_in_sec=source_in_sec,
                duration_sec=clip_seconds,
                profile=profile,
                probe=probe,
            )
        else:
            prepared = _prepare_video_clip(
                local,
                prepared_dir / f"{asset_id}.mkv",
                source_in_sec=source_in_sec,
                duration_sec=clip_seconds,
                probe=probe,
                profile=profile,
            )
        prepared_probe = _probe_cached(
            prepared, probe_cache, probe_lock
        )
        meta.update(
            {
                "source_in_frame": 0,
                "asset_duration_frames": duration_frames,
                "width": prepared_probe.width,
                "height": prepared_probe.height,
                "fps_num": prepared_probe.fps_num or profile.fps_num,
                "fps_den": prepared_probe.fps_den or profile.fps_den,
                "video_index": max(0, prepared_probe.video_stream_index),
                "audio_index": (
                    max(0, prepared_probe.audio_stream_index)
                    if prepared_probe.has_audio
                    else -1
                ),
                "file_size": prepared_probe.file_size,
                "bit_rate": prepared_probe.bit_rate,
            }
        )
        if placement.motion != "static":
            meta["transform_keyframes"] = build_ken_burns_keyframes(
                placement.motion,
                canvas_width=profile.width,
                canvas_height=profile.height,
                duration_frames=duration_frames,
                zoom_factor=placement.zoom_factor,
                fps=max(
                    1,
                    int(round(profile.fps_num / max(1, profile.fps_den))),
                ),
            )
        asset_path = prepared
        kind = "video"
    entry = AssetEntry(
        asset_id=asset_id,
        stage="broll",
        kind=kind,
        path=str(asset_path),
        start_sec=placement.start_sec,
        end_sec=placement.end_sec,
        duration_sec=placement.end_sec - placement.start_sec,
        z_hint=placement.z_hint,
        provider=placement.provider,
        creator=placement.creator,
        license=placement.license,
        license_version=placement.license_version,
        source_url=_clean_source_url(placement.source_url),
        approved=placement.approved,
        screen_zone="fullscreen",
        meta=meta,
    )
    return entry, bg_entry


def _prepare_single_placement(
    index: int,
    placement: BrollPlacement,
    local: Path,
    *,
    asset_id: str,
    profile: KdenliveProfile,
    prepared_dir: Path,
    default_fit_mode: str,
    background_image_path: str,
    output: Path,
    cancel_event: threading.Event,
    progress: TaskProgress,
    probe_cache: dict[str, Any] | None = None,
    probe_lock: threading.Lock | None = None,
) -> tuple[AssetEntry, AssetEntry | None, str | None]:
    """Prepare one placement in isolation (safe for worker threads).

    Returns ``(entry, bg_entry, upscaled_warning)``; the caller
    consolidates results by original index so assets, review items
    and warnings keep the exact sequential order.
    """
    if cancel_event.is_set():
        raise RuntimeError("broll_prepare_cancelled")
    warning: str | None = None
    if placement.kind == "image":
        source_width, source_height = _image_size(local)
        if source_width < min(profile.width, 1200):
            warning = (
                f"broll_image_upscaled: {local.name} "
                f"{source_width}x{source_height} -> canvas "
                f"{profile.width}x{profile.height}"
            )
    fit_mode = _resolve_fit_mode(
        placement,
        default_fit_mode,
        local,
        profile,
        probe_cache=probe_cache,
        probe_lock=probe_lock,
    )
    bg_path = (
        _resolve_background_path(
            placement,
            background_image_path,
            output,
        )
        if fit_mode == "custom_bg"
        else None
    )
    entry, bg_entry = _asset_from_placement(
        placement,
        local,
        profile,
        asset_id=asset_id,
        prepared_dir=prepared_dir,
        fit_mode=fit_mode,
        background_path=bg_path,
        probe_cache=probe_cache,
        probe_lock=probe_lock,
    )
    progress.update(
        index + 1,
        f"{placement.kind}: {placement.asset_id}",
    )
    return entry, bg_entry, warning


def _load_transcript_for_broll(
    job: JobState,
    job_path: Path,
    transcript_path: Path | None,
) -> EditedTranscript | None:
    if transcript_path is not None:
        return read_json_model(transcript_path, EditedTranscript)
    if not job.edited_transcript_path:
        return None
    resolved = _resolve_path(job_path.parent, job.edited_transcript_path)
    if not resolved.is_file():
        return None
    return read_json_model(resolved, EditedTranscript)


def _spoken_context_for(
    transcript: EditedTranscript | None,
    start_sec: float,
) -> str:
    if transcript is None:
        return ""
    for sentence in transcript.sentences:
        if sentence.edited_start_sec <= start_sec < sentence.edited_end_sec:
            return sentence.text.strip()
    return ""


def _load_broll_catalogs(
    output_dir: Path,
    job_path: Path,
) -> dict[str, dict[str, Any]]:
    merged: dict[str, dict[str, Any]] = {}
    for base in (Path(output_dir), job_path.parent):
        catalog_path = base / "broll_catalog.json"
        if not catalog_path.is_file():
            continue
        try:
            payload = json.loads(
                catalog_path.read_text(encoding="utf-8-sig")
            )
        except (OSError, ValueError):
            continue
        if not isinstance(payload, dict):
            continue
        for key, value in payload.items():
            if isinstance(value, dict):
                merged[str(key)] = value
    return merged


def _resolve_candidate(
    placement: BrollPlacement,
    catalog: dict[str, dict[str, Any]],
) -> BrollPlacement:
    """Merge catalog credits onto a placement (catalog wins).

    With a ``candidate_id`` present, non-empty catalog fields
    (creator/license/version/source_url/provider) replace stale or
    placeholder placement values so prepared assets never carry
    ``unknown`` credits for catalogued media. Unknown ids fail
    closed unless an explicit ``local_path`` is also given.
    """
    if not placement.candidate_id:
        return placement
    entry = catalog.get(placement.candidate_id)
    if entry is None:
        if placement.local_path:
            return placement
        raise ValueError("broll_candidate_not_found")

    def _pick(field: str, current: str) -> str:
        value = entry.get(field)
        return str(value) if value not in (None, "") else current

    return placement.model_copy(
        update={
            "local_path": _pick("local_path", placement.local_path),
            "creator": _pick("creator", placement.creator),
            "license": _pick("license", placement.license),
            "license_version": _pick(
                "license_version", placement.license_version
            ),
            "source_url": _pick("source_url", placement.source_url),
            "provider": _pick("provider", placement.provider),
            "query": placement.query
            or str(entry.get("query") or ""),
            "title": placement.title
            or str(entry.get("title") or ""),
        }
    )


def _catalog_alternatives(
    placement: BrollPlacement,
    catalog: dict[str, dict[str, Any]],
) -> list[dict[str, Any]]:
    """Other catalog candidates from the same query/kind (max 4)."""
    if not placement.candidate_id:
        return []
    own = catalog.get(placement.candidate_id) or {}
    own_query = str(own.get("query") or "")
    if not own_query:
        return []
    alternatives: list[dict[str, Any]] = []
    for candidate_id, entry in catalog.items():
        if candidate_id == placement.candidate_id:
            continue
        if str(entry.get("query") or "") != own_query:
            continue
        if str(entry.get("kind") or "") != placement.kind:
            continue
        alternatives.append(
            {
                "candidate_id": candidate_id,
                "local_path": str(entry.get("local_path") or ""),
                "title": str(entry.get("title") or ""),
                "creator": str(entry.get("creator") or ""),
                "provider": str(entry.get("provider") or ""),
            }
        )
        if len(alternatives) >= 4:
            break
    return alternatives


def _apply_review_overrides(
    placements: list[BrollPlacement],
    overrides_path: Path,
) -> list[BrollPlacement]:
    try:
        payload = json.loads(
            Path(overrides_path).read_text(encoding="utf-8-sig")
        )
    except (OSError, ValueError) as exc:
        raise ValueError("invalid_review_overrides") from exc
    items = payload.get("items") if isinstance(payload, dict) else payload
    if not isinstance(items, list) or not items:
        return placements
    by_asset = {placement.asset_id: placement for placement in placements}

    def slot_key(pair: tuple[int, object]) -> tuple[int, int]:
        position, item = pair
        raw_slot = item.get("slot_index") if isinstance(item, dict) else None
        slot = (
            raw_slot
            if isinstance(raw_slot, int) and not isinstance(raw_slot, bool)
            else position
        )
        return (slot, position)

    result: list[BrollPlacement] = []
    for _position, item in sorted(enumerate(items), key=slot_key):
        if not isinstance(item, dict):
            continue
        base_placement = by_asset.get(str(item.get("asset_id") or ""))
        if base_placement is None:
            raise ValueError("broll_candidate_not_found")
        update: dict[str, Any] = {}
        if item.get("start_sec") is not None:
            update["start_sec"] = float(item["start_sec"])  # type: ignore[arg-type]
        if item.get("end_sec") is not None:
            update["end_sec"] = float(item["end_sec"])  # type: ignore[arg-type]
        if isinstance(item.get("approved"), bool):
            update["approved"] = item["approved"]
        if item.get("motion"):
            update["motion"] = str(item["motion"])
        if item.get("candidate_id"):
            update["candidate_id"] = str(item["candidate_id"])
            update["local_path"] = ""
            update.update(
                {
                    "creator": "",
                    "license": "unknown",
                    "license_version": "",
                    "source_url": "",
                    "provider": "local",
                    "title": "",
                }
            )
        if item.get("local_path"):
            update["local_path"] = str(item["local_path"])
        result.append(base_placement.model_copy(update=update))
    return result or placements


def _resolve_fit_mode(
    placement: BrollPlacement,
    default_fit_mode: str,
    local: Path,
    profile: KdenliveProfile,
    probe_cache: dict[str, Any] | None = None,
    probe_lock: threading.Lock | None = None,
) -> str:
    mode = placement.fit_mode
    if mode == "auto" and default_fit_mode != "auto":
        mode = default_fit_mode
    if mode != "auto":
        return mode
    try:
        if placement.kind == "image":
            src_w, src_h = _image_size(local)
        else:
            probed = _probe_cached(local, probe_cache, probe_lock)
            src_w, src_h = int(probed.width), int(probed.height)
    except (CoreMediaError, OSError, ValueError):
        return "cover"
    if src_w <= 0 or src_h <= 0 or profile.height <= 0:
        return "cover"
    src_ar = src_w / src_h
    canvas_ar = profile.width / profile.height
    return (
        "blur_bg"
        if abs(src_ar / canvas_ar - 1.0) > 0.22
        else "cover"
    )


def _resolve_background_path(
    placement: BrollPlacement,
    default_background: str,
    output: Path,
) -> Path:
    raw = placement.background_image_path or default_background
    if not raw:
        raise FileNotFoundError("broll_background_missing")
    resolved = Path(raw).expanduser()
    if not resolved.is_absolute():
        resolved = output / resolved
    if not resolved.is_file():
        raise FileNotFoundError("broll_background_missing")
    return resolved.resolve()


def cleanup_unused_broll_pool(output_dir: Path) -> dict[str, Any]:
    """Delete ``broll_pool/`` downloads not referenced by the manifest.

    Fails closed when ``manifests/broll.json`` is missing. The pool
    catalog JSON is never removed.
    """
    output = Path(output_dir)
    manifest_path = next(
        (
            candidate
            for candidate in (
                output / "_dados" / "manifests" / "broll.json",
                output / "manifests" / "broll.json",
            )
            if candidate.is_file()
        ),
        output / "manifests" / "broll.json",
    )
    if not manifest_path.is_file():
        raise FileNotFoundError("broll_manifest_missing")
    payload = json.loads(
        manifest_path.read_text(encoding="utf-8-sig")
    )
    referenced_paths: set[str] = set()
    referenced_names: set[str] = set()
    assets = payload.get("assets") if isinstance(payload, dict) else None
    if isinstance(assets, list):
        for asset in assets:
            if not isinstance(asset, dict):
                continue
            raw = str(asset.get("path") or "")
            if not raw:
                continue
            resolved = Path(raw).expanduser()
            if not resolved.is_absolute():
                resolved = output / resolved
            referenced_paths.add(str(resolved.resolve()))
            referenced_names.add(Path(raw).name)
    _shared_paths, _shared_names = collect_referenced_media_paths(
        output
    )
    referenced_paths |= _shared_paths
    referenced_names |= {
        name.casefold() for name in _shared_names
    }
    pool_dir = output / "broll_pool"
    removed: list[str] = []
    pool_dirs = [pool_dir, output / "_dados" / "assets" / "broll"]
    for _pool in pool_dirs:
          if not _pool.is_dir():
            continue
          for candidate in sorted(_pool.iterdir()):
                if not candidate.is_file():
                    continue
                if candidate.name == "broll_catalog.json":
                    continue
                if (
                    str(candidate.resolve()).casefold()
                    in referenced_paths
                ):
                    continue
                if candidate.name.casefold() in referenced_names:
                    continue
                candidate.unlink()
                removed.append(candidate.name)
    return {
        "ok": True,
        "pool_dir": str(pool_dir.resolve()),
        "removed": removed,
        "removed_count": len(removed),
        "retention_reason": (
            "pool_originals_removed_processed_assets_kept"
        ),
    }


def _resolve_v2_overlaps(
    placements: list[BrollPlacement],
    *,
    min_gap_sec: float = 0.10,
) -> tuple[list[BrollPlacement], list[str]]:
    """Guarantee strict non-overlap of approved placements in V2.

    Approved placements are processed in start order: when the next
    starts before ``prev.end + 0.10``, the previous end is trimmed if
    it keeps >= 1.8 s; otherwise the next start is pushed to
    ``prev.end + 0.10`` if it keeps >= 1.5 s, else it is dropped with
    a ``broll_overlap_dropped`` warning. Unapproved placements keep
    their windows (review-only). Output is chronological.
    """
    warnings: list[str] = []
    approved = sorted(
        (item for item in placements if item.approved),
        key=lambda item: (float(item.start_sec), float(item.end_sec)),
    )
    kept_approved: list[BrollPlacement] = []
    for placement in approved:
        if not kept_approved:
            kept_approved.append(placement)
            continue
        previous = kept_approved[-1]
        if (
            float(placement.start_sec)
            >= float(previous.end_sec) + min_gap_sec - 1e-9
        ):
            kept_approved.append(placement)
            continue
        trimmed_end = float(placement.start_sec) - min_gap_sec
        if trimmed_end - float(previous.start_sec) >= 1.8:
            kept_approved[-1] = previous.model_copy(
                update={"end_sec": round(trimmed_end, 6)}
            )
            kept_approved.append(placement)
            continue
        pushed_start = float(previous.end_sec) + min_gap_sec
        if float(placement.end_sec) - pushed_start >= 1.5:
            kept_approved.append(
                placement.model_copy(
                    update={"start_sec": round(pushed_start, 6)}
                )
            )
            continue
        warnings.append("broll_overlap_dropped")
    # Unapproved placements keep their windows; output chronological.
    normalized = [
        item for item in placements if not item.approved
    ] + kept_approved
    return (
        sorted(
            normalized,
            key=lambda item: (float(item.start_sec), float(item.end_sec)),
        ),
        warnings,
    )

def _resolve_anchor_phrases(
    placements: list[BrollPlacement],
    transcript: EditedTranscript,
) -> list[BrollPlacement]:
    """Resolve ``anchor_phrase`` placements via ``locate_phrase``."""
    resolved: list[BrollPlacement] = []
    for placement in placements:
        if not placement.anchor_phrase:
            resolved.append(placement)
            continue
        matches = locate_phrase(
            transcript,
            placement.anchor_phrase,
            near_sec=placement.start_sec or None,
            window_sec=30.0,
        )
        explicit_ok = placement.end_sec > placement.start_sec > 0
        if not matches:
            if not explicit_ok:
                raise ValueError("broll_anchor_phrase_not_found")
            resolved.append(placement)
            continue
        match = matches[0]
        sentence = next(
            (
                item
                for item in transcript.sentences
                if item.id == match.sentence_id
            ),
            None,
        )
        floor = (
            float(sentence.edited_start_sec)
            if sentence is not None
            else float(match.start_sec)
        )
        start = max(floor, float(match.start_sec) - 0.15)
        duration = float(placement.duration_sec or 3.2)
        update: dict[str, Any] = {
            "start_sec": round(start, 6),
            "end_sec": round(start + duration, 6),
            "anchor_word_sec": float(match.start_sec),
            "covered_text": match.matched_text or placement.covered_text,
        }
        if not placement.anchor_word and match.matched_text:
            update["anchor_word"] = match.matched_text.split()[0]
        resolved.append(placement.model_copy(update=update))
    return resolved


def _close_full_cover_gaps(
    placements: list[BrollPlacement],
    duration_sec: float,
) -> list[BrollPlacement]:
    """Close micro-gaps (< 0.5 s) for continuous full coverage."""
    if not placements:
        return placements
    ordered = sorted(placements, key=lambda item: item.start_sec)
    closed: list[BrollPlacement] = []
    for index, placement in enumerate(ordered):
        start = float(placement.start_sec)
        end = float(placement.end_sec)
        if index == 0 and 0.0 < start < 0.5:
            start = 0.0
        if index + 1 < len(ordered):
            next_start = float(ordered[index + 1].start_sec)
            if 0.0 <= next_start - end < 0.5:
                end = next_start
        if (
            index == len(ordered) - 1
            and duration_sec > 0
            and 0.0 < duration_sec - end < 0.5
        ):
            end = float(duration_sec)
        if end > start:
            closed.append(
                placement.model_copy(
                    update={
                        "start_sec": round(start, 6),
                        "end_sec": round(end, 6),
                        "transition": "cut",
                    }
                )
            )
        else:
            closed.append(placement)
    return closed


def apply_broll_project(
    *,
    output_dir: Path,
    placements: Sequence[BrollPlacement | dict[str, object]],
    job_state_path: Path | None = None,
    video_path: Path | None = None,
    transcript_path: Path | None = None,
    generate_review_html: bool = True,
    project_name: str = "",
    overrides_path: Path | None = None,
    default_fit_mode: str = "auto",
    background_image_path: str = "",
    allow_duplicates: bool = False,
    avoid_screen_recording: bool = True,
    full_cover: bool = False,
    allow_ai_generated: bool = False,
) -> BrollApplyResult:
    """Compile B-roll placements into a cumulative Kdenlive project."""
    _apply_started = time.perf_counter()
    configure_clean_cli()
    if job_state_path is None and video_path is None:
        raise ValueError("missing_broll_input")
    parsed = [
        item
        if isinstance(item, BrollPlacement)
        else BrollPlacement.model_validate(item)
        for item in placements
    ]
    if not parsed:
        raise ValueError("empty_broll_placements")
    output = Path(output_dir)
    for placement in parsed:
        if not placement.local_path:
            continue
        candidate_local = Path(placement.local_path).expanduser()
        if not candidate_local.is_absolute():
            candidate_local = output / candidate_local
        if not candidate_local.is_file():
            raise FileNotFoundError("broll_asset_missing")
    output.mkdir(parents=True, exist_ok=True)
    transcript: EditedTranscript | None
    if job_state_path is not None:
        job_path = _prepare_job_copy(Path(job_state_path), output)
        job = read_json_model(job_path, JobState)
        transcript = _load_transcript_for_broll(
            job,
            job_path,
            Path(transcript_path) if transcript_path else None,
        )
    else:
        video = Path(str(video_path)).expanduser().resolve()
        job, job_path, transcript = _standalone_job(
            output,
            video,
            Path(transcript_path) if transcript_path else None,
        )
    channel_profile = resolve_job_profile(job)
    if transcript is not None:
        parsed = _resolve_anchor_phrases(parsed, transcript)
    is_full_cover = bool(
        full_cover
        or job.hide_v1
        or channel_profile.broll_coverage_mode == "full_cover"
    )
    if overrides_path is not None:
        parsed = _apply_review_overrides(parsed, Path(overrides_path))
    parsed, _overlap_warnings = _resolve_v2_overlaps(
        parsed, min_gap_sec=0.0 if is_full_cover else 0.10
    )
    if is_full_cover:
        parsed = _close_full_cover_gaps(
            parsed,
            float(transcript.edited_duration_sec)
            if transcript is not None
            else 0.0,
        )
    if avoid_screen_recording:
        scene_map = load_scene_map(job)
        if scene_map is not None:
            for segment in scene_map.segments:
                if not segment.is_screen_recording:
                    continue
                for placement in parsed:
                    if (
                        placement.start_sec < segment.end_sec
                        and placement.end_sec > segment.start_sec
                    ):
                        _overlap_warnings.append(
                            "broll_over_screen_recording"
                        )
    base = _load_base_timeline(job, job_path)
    profile = base.profile
    catalog = _load_broll_catalogs(output, job_path)
    resolved: list[tuple[BrollPlacement, Path]] = []
    for placement_index, placement in enumerate(parsed):
        placement = _resolve_candidate(placement, catalog)
        if not placement.asset_id:
            raw_id = placement.candidate_id or (
                f"broll_{placement_index:02d}"
            )
            sanitized = re.sub(
                r"[^A-Za-z0-9_-]", "-", raw_id
            ).strip("-")[:64]
            placement = placement.model_copy(
                update={
                    "asset_id": sanitized
                    or f"broll_{placement_index:02d}"
                }
            )
        if not allow_ai_generated:
            from .providers import is_ai_generated_candidate

            _probe = BrollCandidate(
                candidate_id=placement.candidate_id or placement.asset_id,
                kind=placement.kind,
                provider=placement.provider,  # type: ignore[arg-type]
                title=placement.title,
                creator=placement.creator,
                license=placement.license,
                source_url=placement.source_url,
                query=placement.query,
            )
            if is_ai_generated_candidate(_probe):
                raise ValueError("broll_ai_generated_blocked")
        local = Path(placement.local_path).expanduser()
        if not local.is_absolute():
            local = output / local
        if not local.is_file() and channel_profile.local_broll_dir:
            fallback = (
                Path(channel_profile.local_broll_dir).expanduser()
                / local.name
            )
            if fallback.is_file():
                local = fallback
        if not local.is_file():
            raise FileNotFoundError("broll_asset_missing")
        resolved.append((placement, local.resolve()))
    _layout2 = int(getattr(job, "layout_version", 1) or 1) >= 2
    _layout = ensure_project_layout(output) if _layout2 else None
    prepared_dir = (
        _layout.broll_dir
        if _layout is not None
        else output / "assets" / "broll"
    )
    prepared_dir.mkdir(parents=True, exist_ok=True)
    assets: list[AssetEntry] = []
    review_items: list[ReviewItem] = []
    warnings: list[str] = list(_overlap_warnings)
    _seen_sources: set[str] = set()
    duplicate_sources: list[str] = []
    for _placement, _local in resolved:
        for _key in {
            f"candidate:{_placement.candidate_id}"
            if _placement.candidate_id
            else "",
            f"url:{_placement.source_url}"
            if _placement.source_url
            else "",
        }:
            if not _key or _key == "candidate:" or _key == "url:":
                continue
            if _key in _seen_sources:
                _dup = _key.split(":", 1)[1]
                if _dup not in duplicate_sources:
                    duplicate_sources.append(_dup)
                if not allow_duplicates:
                    warnings.append(
                        f"broll_duplicate_source: {_dup}"
                    )
            else:
                _seen_sources.add(_key)
    used_ids: set[str] = set()
    tasks: list[tuple[BrollPlacement, Path, str]] = [
        (placement, local, _unique_id(placement.asset_id, used_ids))
        for placement, local in resolved
    ]
    progress = TaskProgress(output, "broll_apply", len(tasks))
    progress.update(0, "broll_apply_start")
    cancel_event = threading.Event()
    prepared: dict[
        int, tuple[AssetEntry, AssetEntry | None, str | None]
    ] = {}

    probe_cache: dict[str, Any] = {}
    probe_lock = threading.Lock()

    def _run_one(
        task_index: int,
        placement: BrollPlacement,
        local: Path,
        asset_id: str,
    ) -> tuple[AssetEntry, AssetEntry | None, str | None]:
        return _prepare_single_placement(
            task_index,
            placement,
            local,
            asset_id=asset_id,
            profile=profile,
            prepared_dir=prepared_dir,
            default_fit_mode=default_fit_mode,
            background_image_path=background_image_path,
            output=output,
            cancel_event=cancel_event,
            progress=progress,
            probe_cache=probe_cache,
            probe_lock=probe_lock,
        )

    if len(tasks) <= 1:
        for task_index, (placement, local, asset_id) in enumerate(tasks):
            prepared[task_index] = _run_one(
                task_index, placement, local, asset_id
            )
    else:
        errors: dict[int, BaseException] = {}
        with ThreadPoolExecutor(
            max_workers=min(3, len(tasks))
        ) as executor:
            futures = {
                executor.submit(
                    _run_one,
                    task_index,
                    placement,
                    local,
                    asset_id,
                ): task_index
                for task_index, (placement, local, asset_id) in enumerate(
                    tasks
                )
            }
            for future in as_completed(futures):
                task_index = futures[future]
                if future.cancelled():
                    continue
                try:
                    prepared[task_index] = future.result()
                except RuntimeError as exc:
                    if str(exc) == "broll_prepare_cancelled":
                        continue
                    errors[task_index] = exc
                    cancel_event.set()
                    for pending in futures:
                        pending.cancel()
                except BaseException as exc:  # noqa: BLE001 - re-raised below
                    errors[task_index] = exc
                    cancel_event.set()
                    for pending in futures:
                        pending.cancel()
        if errors:
            raise errors[min(errors)]
    progress.done("broll_apply_done")
    for task_index, (placement, local, asset_id) in enumerate(tasks):
        entry, bg_entry, upscaled_warning = prepared[task_index]
        if upscaled_warning is not None:
            warnings.append(upscaled_warning)
        if bg_entry is not None:
            assets.append(bg_entry)
        assets.append(entry)
        anchor_word = placement.anchor_word
        anchor_word_sec = placement.anchor_word_sec
        if transcript is not None:
            if not anchor_word:
                for sentence in transcript.sentences:
                    if (
                        sentence.edited_start_sec <= placement.start_sec
                        < sentence.edited_end_sec
                    ) or (
                        sentence.edited_start_sec < placement.end_sec
                        and sentence.edited_end_sec > placement.start_sec
                    ):
                        picked = _pick_anchor_word(sentence)
                        if picked is not None:
                            anchor_word = picked.word
                            anchor_word_sec = picked.edited_start_sec
                        break
        covered_text = placement.covered_text
        if not covered_text and transcript is not None:
            covered_text = " ".join(
                word.word
                for sentence in transcript.sentences
                for word in sentence.words
                if word.edited_start_sec < placement.end_sec
                and word.edited_end_sec > placement.start_sec
            )
        alternatives = placement.alternatives or _catalog_alternatives(
            placement, catalog
        )
        review_items.append(
            ReviewItem(
                asset_id=asset_id,
                kind=placement.kind,
                local_path=entry.path,
                start_sec=placement.start_sec,
                end_sec=placement.end_sec,
                spoken_context=placement.spoken_context
                or _spoken_context_for(transcript, placement.start_sec),
                title=placement.title or local.stem,
                note=f"motion={placement.motion}",
                creator=placement.creator,
                license=placement.license,
                license_version=placement.license_version,
                provider=placement.provider,
                source_url=_clean_source_url(placement.source_url),
                motion=placement.motion,
                candidate_id=placement.candidate_id,
                anchor_word=anchor_word,
                anchor_word_sec=anchor_word_sec,
                covered_text=covered_text,
                alternatives=alternatives,
            )
        )
    kdenlive_path, stage_path = resolve_target_kdenlive_path(
        output,
        job,
        project_name=project_name,
        stage="broll",
    )
    if project_name:
        stage_path = None
    manifest = StageManifest(
        stage="broll",
        base_video=job.base_video or job.source_video,
        assets=assets,
        kdenlive_path=str(kdenlive_path.resolve()),
        created_at_utc=datetime.now(UTC).isoformat(),
    )
    manifest_path = (
        _layout.manifests_dir / "broll.json"
        if _layout is not None
        else output / "manifests" / "broll.json"
    )
    upsert_stage_manifest(
        job_path,
        manifest,
        manifest_path,
        kdenlive_path=kdenlive_path,
    )
    compile_envelope_kdenlive(job_path, kdenlive_path)
    if stage_path is not None:
        stage_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(kdenlive_path, stage_path)
    try:
        record_stage_metric(
            output,
            "broll",
            time.perf_counter() - _apply_started,
            {"placement_count": len(assets)},
        )
    except Exception as exc:  # noqa: BLE001 - reported in warnings
        warnings.append(f"run_metrics_failed: {type(exc).__name__}")
    review_path: Path | None = None
    if generate_review_html:
        review_path = build_review_html(
            output,
            review_items,
            output_name=(
                "_dados/revisao/review_broll.html"
                if _layout is not None
                else "review_broll.html"
            ),
            title="vf-broll — Revisão de B-roll",
        )
    return BrollApplyResult(
        output_dir=str(output.resolve()),
        kdenlive_path=str(kdenlive_path.resolve()),
        manifest_path=str(manifest_path.resolve()),
        review_html_path=(
            str(review_path.resolve()) if review_path is not None else ""
        ),
        job_state_path=str(job_path.resolve()),
        placement_count=len(assets),
        approved_count=sum(1 for asset in assets if asset.approved),
        warnings=warnings,
        duplicate_sources=duplicate_sources,
    )


def _placements_from_manifest(
    manifest: StageManifest,
    catalog: dict[str, dict[str, Any]],
    profile: KdenliveProfile,
) -> list[BrollPlacement]:
    """Rebuild placements from persisted broll manifest assets."""
    fps = profile.fps_num / max(1, profile.fps_den)
    by_local: dict[str, str] = {}
    by_source: dict[str, str] = {}
    for candidate_id, entry in catalog.items():
        local = str(entry.get("local_path") or "")
        if local:
            by_local[local] = candidate_id
        source_url = str(entry.get("source_url") or "")
        if source_url:
            by_source.setdefault(source_url, candidate_id)
    asset_ids = {asset.asset_id for asset in manifest.assets}
    placements: list[BrollPlacement] = []
    for asset in manifest.assets:
        if asset.asset_id.endswith("_bg") and (
            asset.asset_id[:-3] in asset_ids
        ):
            continue
        meta = asset.meta or {}
        motion = str(meta.get("motion") or "zoom_in")
        if motion not in {
            "zoom_in",
            "zoom_out",
            "pan_left",
            "pan_right",
            "tilt_up",
            "tilt_down",
            "diagonal_kb",
            "slide_in_right",
            "slide_in_bottom",
            "static",
        }:
            motion = "zoom_in"
        transition = str(meta.get("transition") or "auto")
        if transition not in {"auto", "fade", "cut"}:
            transition = "auto"
        candidate_id = (
            by_local.get(asset.path)
            or by_source.get(asset.source_url or "", "")
            or ""
        )
        placements.append(
            BrollPlacement(
                asset_id=asset.asset_id,
                candidate_id=candidate_id,
                local_path=asset.path,
                kind="image" if asset.kind == "image" else "video",
                start_sec=float(asset.start_sec),
                end_sec=float(asset.end_sec),
                motion=motion,  # type: ignore[arg-type]
                fade_in_sec=(
                    int(meta.get("video_fade_in_frames") or 0) / fps
                ),
                fade_out_sec=(
                    int(meta.get("video_fade_out_frames") or 0) / fps
                ),
                transition=transition,  # type: ignore[arg-type]
                z_hint=int(asset.z_hint),
                approved=bool(asset.approved),
                provider=asset.provider,
                creator=asset.creator,
                license=asset.license,
                license_version=asset.license_version,
                source_url=asset.source_url,
            )
        )
    return placements


def apply_broll_review_overrides(
    job_state_path: Path | str,
    overrides_path: Path | str,
    output_dir: Path | str,
    *,
    theme: str = "",
    compile_kdenlive: bool = True,
    refresh_downstream: bool = True,
) -> dict[str, Any]:
    """Reapply review overrides in one step (compile+validate+dash).

    Reads the persisted ``manifests/broll.json`` items, applies the
    ``review_overrides.json`` diff (candidate/local swap, approved,
    motion, window), re-runs the apply, validates the final project
    (refreshing ``CREDITS.md``) and regenerates the dashboard.
    """
    _ = theme
    _ = compile_kdenlive
    job_path = Path(job_state_path).expanduser().resolve()
    job = read_json_model(job_path, JobState)
    raw_manifest = (job.manifests or {}).get("broll")
    if not raw_manifest:
        raise FileNotFoundError("broll_manifest_missing")
    manifest_path = _resolve_path(job_path.parent, raw_manifest)
    if not manifest_path.is_file():
        raise FileNotFoundError("broll_manifest_missing")
    manifest = read_json_model(manifest_path, StageManifest)
    output = Path(output_dir)
    base = _load_base_timeline(job, job_path)
    catalog = _load_broll_catalogs(output, job_path)
    placements = _placements_from_manifest(
        manifest, catalog, base.profile
    )
    overridden = _apply_review_overrides(
        placements, Path(overrides_path)
    )
    result = apply_broll_project(
        output_dir=output,
        placements=overridden,
        job_state_path=job_path,
    )
    downstream_refresh: dict[str, Any] | None = None
    result_job_path = Path(result.job_state_path)
    try:
        updated_job = read_json_model(result_job_path, JobState)
    except Exception:  # noqa: BLE001 - stale marking is best-effort
        updated_job = None
    if updated_job is not None:
        newly_stale = [
            stage
            for stage in ("audio", "captions")
            if stage in (updated_job.manifests or {})
        ]
        merged_stale = list(
            dict.fromkeys(
                [*(updated_job.stale_stages or []), *newly_stale]
            )
        )
        if merged_stale != list(updated_job.stale_stages or []):
            write_json_atomic(
                result_job_path,
                updated_job.model_copy(
                    update={"stale_stages": merged_stale}
                ),
            )
    if refresh_downstream:
        downstream_refresh = refresh_downstream_stages(
            result_job_path
        )
    validation = validate_final_project(
        Path(result.kdenlive_path), Path(result.job_state_path)
    )
    dashboard = build_project_dashboard_html(
        output, job_state_path=Path(result.job_state_path)
    )
    return {
        "ok": True,
        "kdenlive_path": result.kdenlive_path,
        "credits_path": str(
            validation.get("credits_path")
            or (output / "CREDITS.md").resolve()
        ),
        "dashboard_path": str(dashboard.resolve()),
        "validation_ok": bool(validation.get("ok")),
        "applied_count": sum(
            1 for placement in overridden if placement.approved
        ),
        "downstream_refresh": downstream_refresh,
    }

def render_broll_kdenlive(
    kdenlive_path: Path,
    output_mp4_path: Path | None = None,
    *,
    mode: Literal["preview", "final"] = "final",
    use_nvenc: bool = True,
    auto_suffix_if_locked: bool = True,
) -> MeltRenderResult:
    """Render a B-roll .kdenlive to MP4 explicitly through melt."""
    project = Path(kdenlive_path)
    output = (
        Path(output_mp4_path)
        if output_mp4_path is not None
        else project.with_suffix(".mp4")
    )
    return render_kdenlive_mp4(
        project,
        output,
        mode=mode,
        use_nvenc=use_nvenc,
        auto_suffix_if_locked=auto_suffix_if_locked,
    )
```
