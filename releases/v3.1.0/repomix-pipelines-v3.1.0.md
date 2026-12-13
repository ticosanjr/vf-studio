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
- Only files matching these patterns are included: vf-shorts/src/vf_shorts/pipeline.py, vf-broll/src/vf_broll/pipeline.py, vf-audio/src/vf_audio/pipeline.py, vf-motion/src/vf_motion/pipeline.py, vf-core/src/vf_core/envelope.py, vf-cut/src/vf_cut/mcp_server.py, vf-motion/src/vf_motion/models.py
- Files matching these patterns are excluded: releases/**, .venv/**
- Files matching patterns in .gitignore are excluded
- Files matching default ignore patterns are excluded
- Files are sorted by Git change count (files with more changes are at the bottom)

# User Provided Header
# vf-studio — repomix pipelines selecionados (7 arquivos)

# Directory Structure
```
vf-audio/
  src/
    vf_audio/
      pipeline.py
vf-broll/
  src/
    vf_broll/
      pipeline.py
vf-core/
  src/
    vf_core/
      envelope.py
vf-cut/
  src/
    vf_cut/
      mcp_server.py
vf-motion/
  src/
    vf_motion/
      models.py
      pipeline.py
vf-shorts/
  src/
    vf_shorts/
      pipeline.py
```

# Files

## File: vf-motion/src/vf_motion/models.py
```python
"""Pydantic contracts for vf-motion."""

from __future__ import annotations

from typing import Any, Literal

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    model_validator,
)
from vf_core.kdenlive import KdenliveCornersSpec

MotionTemplateKind = Literal[
    "kpi_counter",
    "bar_chart",
    "lower_third",
    "news_card",
    "kinetic_title",
    "callout_box",
    "line_chart",
    "donut_chart",
    "comparison_table",
    "timeline_steps",
    "quote_card",
    "bullet_checklist",
    "code_block",
    "terminal_command",
    "architecture_flow",
    "prompt_card",
]
TemplateKind = MotionTemplateKind
ScreenZone = Literal[
    "bottom",
    "top",
    "left",
    "right",
    "center",
    "fullscreen",
]
MotionPlacementKind = Literal[
    "graphic",
    "perspective_25d",
    "text_behind",
    "web_scroll",
    "camera_fx",
]
CameraFxKind = Literal[
    "zoom_in",
    "zoom_out",
    "punch_in",
    "punch_out",
    "drift_pan",
    "jump_punch_in",
    "snap_zoom_in",
    "snap_zoom_out",
    "micro_drift",
    "drop_in",
    "drop_out",
    "drop_in_slow_zoom_out",
    "slow_zoom_in_drop_out",
]

CameraFxMode = Literal["semantic", "hybrid", "cadence"]

HYBRID_CAMERA_FX_STYLES: tuple[CameraFxKind, ...] = (
    "zoom_in",
    "zoom_out",
    "drop_in",
    "drop_out",
    "drop_in_slow_zoom_out",
    "slow_zoom_in_drop_out",
)
PerspectivePreset = Literal["tilt_left", "tilt_right", "custom"]


def _require_param(params: dict[str, Any], key: str, template: str) -> Any:
    value = params.get(key)
    if value is None or (isinstance(value, str) and not value.strip()):
        raise ValueError(f"missing_template_param:{template}:{key}")
    return value


def _validate_template_params(
    template: str,
    params: dict[str, Any],
) -> None:
    if template == "kpi_counter":
        value_to = _require_param(params, "value_to", template)
        if isinstance(value_to, bool) or not isinstance(
            value_to, (int, float)
        ):
            raise ValueError("invalid_template_param:kpi_counter:value_to")
    elif template == "bar_chart":
        bars = _require_param(params, "bars", template)
        if not isinstance(bars, list) or not bars:
            raise ValueError("invalid_template_param:bar_chart:bars")
        for bar in bars:
            if not isinstance(bar, dict) or "label" not in bar or (
                "value" not in bar
            ):
                raise ValueError("invalid_template_param:bar_chart:bars")
            value = bar.get("value")
            if isinstance(value, bool) or not isinstance(
                value, (int, float)
            ):
                raise ValueError("invalid_template_param:bar_chart:bars")
    elif template == "lower_third":
        _require_param(params, "name", template)
    elif template == "news_card":
        _require_param(params, "headline", template)
    elif template == "kinetic_title":
        _require_param(params, "title", template)
    elif template == "callout_box":
        _require_param(params, "text", template)
    elif template == "line_chart":
        _require_param(params, "title", template)
        points = params.get("points")
        if not isinstance(points, list) or len(points) < 2:
            raise ValueError("line_chart_requires_two_points")
    elif template == "donut_chart":
        _require_param(params, "title", template)
        slices = params.get("slices")
        if not isinstance(slices, list) or len(slices) < 2:
            raise ValueError("invalid_template_param:donut_chart:slices")
        total = 0.0
        for item in slices:
            if isinstance(item, dict):
                try:
                    total += float(item.get("value") or 0.0)
                except (TypeError, ValueError):
                    continue
        if total <= 0:
            raise ValueError("donut_chart_positive_values_required")
    elif template == "comparison_table":
        _require_param(params, "title", template)
        _require_param(params, "left_header", template)
        _require_param(params, "right_header", template)
        rows = _require_param(params, "rows", template)
        if not isinstance(rows, list):
            raise ValueError(
                "invalid_template_param:comparison_table:rows"
            )
    elif template == "timeline_steps":
        _require_param(params, "heading", template)
        steps = params.get("steps")
        if not isinstance(steps, list) or not (2 <= len(steps) <= 5):
            raise ValueError(
                "invalid_template_param:timeline_steps:steps"
            )
    elif template == "quote_card":
        _require_param(params, "quote", template)
        _require_param(params, "author", template)
    elif template == "bullet_checklist":
        _require_param(params, "title", template)
        items = _require_param(params, "items", template)
        if not isinstance(items, list) or not items:
            raise ValueError(
                "invalid_template_param:bullet_checklist:items"
            )
    elif template == "code_block":
        lines = params.get("lines")
        code = params.get("code")
        has_lines = (
            isinstance(lines, list)
            and bool(lines)
            and all(isinstance(line, str) for line in lines)
        )
        has_code = isinstance(code, str) and bool(code.strip())
        if not (has_lines or has_code):
            raise ValueError("invalid_template_param:code_block:lines")
    elif template == "terminal_command":
        _require_param(params, "command", template)
    elif template == "architecture_flow":
        nodes = params.get("nodes")
        if (
            not isinstance(nodes, list)
            or not (2 <= len(nodes) <= 5)
            or any(
                not isinstance(node, dict) or "label" not in node
                for node in nodes
            )
        ):
            raise ValueError(
                "invalid_template_param:architecture_flow:nodes"
            )
    elif template == "prompt_card":
        if not (
            str(params.get("prompt") or "").strip()
            or str(params.get("text") or "").strip()
        ):
            raise ValueError("missing_template_param:prompt_card:prompt")


class MotionGraphicSpec(BaseModel):
    model_config = ConfigDict(extra="forbid")

    template: MotionTemplateKind
    params: dict[str, Any] = Field(default_factory=dict)
    duration_sec: float = Field(default=3.5, gt=0.0, le=60.0)
    width: int = Field(default=1920, gt=0)
    height: int = Field(default=1080, gt=0)
    fps: int = Field(default=30, gt=0)

    @model_validator(mode="after")
    def _check_params(self) -> MotionGraphicSpec:
        _validate_template_params(self.template, self.params)
        return self


class WebScrollSpec(BaseModel):
    model_config = ConfigDict(extra="forbid")

    url: str = Field(min_length=1)
    width: int = Field(default=1280, gt=0)
    height: int = Field(default=720, gt=0)
    fps: int = Field(default=30, gt=0)
    duration_sec: float = Field(default=5.0, gt=0.0, le=120.0)
    scroll_speed_px_s: float = Field(default=120.0, ge=0.0)

    @model_validator(mode="after")
    def _check_url(self) -> WebScrollSpec:
        if not self.url.lower().startswith(("http://", "https://")):
            raise ValueError("invalid_web_scroll_url")
        return self


class TextBehindSpec(BaseModel):
    model_config = ConfigDict(extra="forbid")

    start_sec: float = Field(ge=0.0)
    end_sec: float = Field(gt=0.0)
    text: str = Field(min_length=1)
    subtitle: str = ""
    accent_color: str = "#FFD60A"

    @model_validator(mode="after")
    def _check_bounds(self) -> TextBehindSpec:
        if self.end_sec <= self.start_sec:
            raise ValueError("text_behind_invalid_bounds")
        if self.end_sec - self.start_sec > 8.0:
            raise ValueError("matte_window_too_long")
        return self


class Perspective25DSpec(BaseModel):
    model_config = ConfigDict(extra="forbid")

    preset: PerspectivePreset = "tilt_left"
    corners: KdenliveCornersSpec | None = None
    feather: float = Field(default=0.1, ge=0.0, le=1.0)

    @model_validator(mode="after")
    def _check_preset(self) -> Perspective25DSpec:
        if self.preset == "custom" and self.corners is None:
            raise ValueError("missing_custom_corners")
        return self


class CameraFxSuggestion(BaseModel):
    model_config = ConfigDict(extra="forbid")

    start_sec: float = Field(ge=0.0)
    end_sec: float = Field(gt=0.0)
    effect: CameraFxKind
    reason: str = ""
    score: float = 0.0
    signals: list[str] = Field(default_factory=list)
    spoken_text: str = ""
    trigger_reason: str = ""

    @model_validator(mode="after")
    def _check_bounds(self) -> CameraFxSuggestion:
        if self.end_sec <= self.start_sec:
            raise ValueError("camera_fx_invalid_bounds")
        return self


class MotionPlacement(BaseModel):
    model_config = ConfigDict(extra="forbid")

    asset_id: str = Field(
        default="", pattern=r"^[a-zA-Z0-9_-]{0,64}$"
    )
    kind: MotionPlacementKind
    start_sec: float = Field(default=0.0, ge=0.0)
    end_sec: float = Field(default=0.0, ge=0.0)
    local_path: str = ""
    anchor_text: str = ""
    enforce_reading_time: bool = True
    allow_broll_overlap: bool = False
    template: MotionTemplateKind | None = None
    params: dict[str, Any] = Field(default_factory=dict)
    duration_sec: float | None = Field(default=None, gt=0.0)
    preset: str = ""
    corners: KdenliveCornersSpec | None = None
    text: str = ""
    subtitle: str = ""
    accent_color: str = "#FFD60A"
    source_start_sec: float = Field(default=0.0, ge=0.0)
    url: str = ""
    scroll_speed_px_s: float = Field(default=120.0, ge=0.0)
    effect: CameraFxKind | None = None
    theme: str = "default"
    theme_path: str = ""
    fallback_on_matte_error: bool = False
    allow_matte_download: bool = False
    screen_zone: ScreenZone | None = None
    polish: bool = True
    approved: bool = True
    title: str = ""
    provider: str = "local"
    creator: str = ""
    license: str = "local_curated"
    license_version: str = ""
    source_url: str = ""

    @model_validator(mode="after")
    def _check_placement(self) -> MotionPlacement:
        if self.duration_sec is not None and not self.end_sec:
            object.__setattr__(
                self,
                "end_sec",
                round(
                    float(self.start_sec + self.duration_sec), 6
                ),
            )
        anchor_derived = (
            not self.end_sec
            and not self.start_sec
            and bool(self.anchor_text.strip())
        )
        if not anchor_derived and self.end_sec <= self.start_sec:
            raise ValueError(
                "placement_invalid_bounds: provide end_sec > "
                "start_sec or duration_sec > 0 "
                f"(got start_sec={self.start_sec}, "
                f"end_sec={self.end_sec}, "
                f"duration_sec={self.duration_sec})"
            )
        if self.kind == "graphic":
            is_webm = self.local_path.casefold().endswith(".webm")
            if self.template is None:
                if not is_webm:
                    raise ValueError("missing_motion_template")
            else:
                _validate_template_params(self.template, self.params)
        if self.kind == "perspective_25d":
            if not self.preset and self.corners is None:
                raise ValueError("missing_perspective_preset")
        if self.kind == "text_behind":
            if not self.text.strip():
                raise ValueError("missing_text_behind_text")
            if self.end_sec - self.start_sec > 8.0:
                raise ValueError("matte_window_too_long")
        if self.kind == "web_scroll":
            if not self.url.lower().startswith(("http://", "https://")):
                raise ValueError("invalid_web_scroll_url")
        if self.kind == "camera_fx" and self.effect is None:
            raise ValueError("missing_camera_fx_effect")
        return self


class MotionApplyResult(BaseModel):
    model_config = ConfigDict(extra="forbid")

    output_dir: str = ""
    kdenlive_path: str = ""
    manifest_path: str = ""
    review_html_path: str = ""
    job_state_path: str = ""
    placement_count: int = Field(default=0, ge=0)
    approved_count: int = Field(default=0, ge=0)
    result_json_path: str = ""
    warnings: list[str] = Field(default_factory=list)
    status: Literal["running", "completed", "partial", "failed"] = (
        "completed"
    )
    items_status: list[dict[str, Any]] = Field(default_factory=list)
    caption_collisions_avoided: int = 0
```

## File: vf-shorts/src/vf_shorts/pipeline.py
```python
"""9:16 Shorts pipeline: slicing, face-tracked cover and split-screen."""

from __future__ import annotations

import json
import re
import statistics
import time
from datetime import UTC, datetime
from pathlib import Path
from typing import Any, Literal
from uuid import uuid4

from PIL import Image, ImageEnhance, ImageFilter, ImageOps, UnidentifiedImageError
from pydantic import ValidationError
from vf_core.contracts import (
    AssetEntry,
    AudioEnvelope,
    EditedTranscript,
    EditedWord,
    JobState,
    StageManifest,
    read_json_model,
    write_json_atomic,
)
from vf_core.env import configure_clean_cli
from vf_core.envelope import (
    BaseTimeline,
    base_timeline_from_video,
    compile_envelope_kdenlive,
    map_edited_window_to_source,
)
from vf_core.ffmpeg import (
    CoreMediaError,
    find_ffmpeg,
    probe_media,
    run_ffmpeg_safe,
)
from vf_core.kdenlive import (
    KdenliveAsset,
    KdenliveClipItem,
    KdenliveCropSpec,
    KdenliveProfile,
    KdenliveTrackSpec,
    KdenliveTransformKeyframe,
)
from vf_core.mcp_common import resolve_job_profile
from vf_core.melt import MeltRenderResult, render_kdenlive_mp4
from vf_core.qa_sheet import generate_qa_contact_sheet
from vf_core.scene_map import SceneMap, load_scene_map
from vf_core.transcript import resolve_transcript
from vf_core.video_cache import (
    clone_cached_base_job,
    compute_video_fingerprint,
)
from vf_core.workspace import (
    ensure_project_layout,
    find_project_file,
    record_stage_metric,
)

from .face_tracker import (
    compute_safe_face_crop,
    track_speaker_from_segments_detailed,
)
from .models import (
    FaceTrackPoint,
    ShortCreateResult,
    ShortLayout,
)

_IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp"}
_VIDEO_EXTENSIONS = {".mp4", ".mkv", ".webm", ".mov", ".m4v"}


def _resolve_path(base: Path, raw: str) -> Path:
    path = Path(raw).expanduser()
    return path if path.is_absolute() else base / path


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


def _frame_at(seconds: float, profile: KdenliveProfile) -> int:
    return max(
        0,
        int(round(seconds * profile.fps_num / profile.fps_den)),
    )


def slice_base_timeline(
    base: BaseTimeline,
    start_sec: float,
    end_sec: float,
    *,
    target_width: int = 1080,
    target_height: int = 1920,
) -> BaseTimeline:
    """Slice every track to [start, end), reindexed from frame 0."""
    if end_sec <= start_sec:
        raise ValueError("invalid_short_bounds")
    profile = base.profile
    start_frame = _frame_at(start_sec, profile)
    end_frame = _frame_at(end_sec, profile)
    if end_frame <= start_frame:
        raise ValueError("invalid_short_bounds")
    sliced_tracks: list[KdenliveTrackSpec] = []
    for track in base.tracks:
        clips: list[KdenliveClipItem] = []
        for clip in track.clips:
            overlap_start = max(clip.timeline_in_frame, start_frame)
            overlap_end = min(
                clip.timeline_in_frame + clip.duration_frames,
                end_frame,
            )
            if overlap_end <= overlap_start:
                continue
            clips.append(
                clip.model_copy(
                    update={
                        "timeline_in_frame": overlap_start - start_frame,
                        "source_in_frame": (
                            clip.source_in_frame
                            + (overlap_start - clip.timeline_in_frame)
                        ),
                        "duration_frames": overlap_end - overlap_start,
                    }
                )
            )
        sliced_tracks.append(
            track.model_copy(update={"clips": clips})
        )
    target_profile = profile.model_copy(
        update={
            "width": int(target_width),
            "height": int(target_height),
        }
    )
    return BaseTimeline(
        source_video=base.source_video,
        edited_duration_sec=(
            (end_frame - start_frame)
            * profile.fps_den
            / profile.fps_num
        ),
        profile=target_profile,
        assets=[asset.model_copy(deep=True) for asset in base.assets],
        tracks=sliced_tracks,
    )


def slice_edited_transcript(
    transcript: EditedTranscript,
    start_sec: float,
    end_sec: float,
    *,
    target_width: int = 1080,
    target_height: int = 1920,
) -> EditedTranscript:
    """Shift edited times by -start, preserving source times."""
    if end_sec <= start_sec:
        raise ValueError("invalid_short_bounds")
    fps_num = transcript.fps_num
    fps_den = transcript.fps_den
    start_frame = int(round(start_sec * fps_num / fps_den))
    end_frame = int(round(end_sec * fps_num / fps_den))
    if end_frame <= start_frame:
        raise ValueError("invalid_short_bounds")
    start_exact = start_frame * fps_den / fps_num
    duration = (end_frame - start_frame) * fps_den / fps_num
    sentences = []
    for sentence in transcript.sentences:
        words_out: list[EditedWord] = []
        if sentence.words:
            for word in sentence.words:
                if (
                    word.edited_end_sec <= start_exact
                    or word.edited_start_sec >= end_sec
                ):
                    continue
                edited_start = max(
                    0.0, word.edited_start_sec - start_exact
                )
                edited_end = min(
                    duration, word.edited_end_sec - start_exact
                )
                if edited_end < edited_start:
                    edited_end = edited_start
                words_out.append(
                    word.model_copy(
                        update={
                            "edited_start_sec": round(edited_start, 6),
                            "edited_end_sec": round(edited_end, 6),
                        }
                    )
                )
            if not words_out:
                continue
            sent_start = words_out[0].edited_start_sec
            sent_end = words_out[-1].edited_end_sec
        else:
            text = sentence.text.strip()
            if not text:
                continue
            win_start = max(sentence.edited_start_sec, start_exact)
            win_end = min(sentence.edited_end_sec, end_sec)
            if win_end <= win_start:
                continue
            tokens = text.split()
            share = (win_end - win_start) / len(tokens)
            words_out = [
                EditedWord(
                    word=token,
                    edited_start_sec=round(
                        win_start - start_exact + index * share, 6
                    ),
                    edited_end_sec=round(
                        win_start - start_exact + (index + 1) * share,
                        6,
                    ),
                    source_start_sec=round(
                        win_start + index * share, 6
                    ),
                    source_end_sec=round(
                        win_start + (index + 1) * share, 6
                    ),
                )
                for index, token in enumerate(tokens)
            ]
            sent_start = words_out[0].edited_start_sec
            sent_end = words_out[-1].edited_end_sec
        sentences.append(
            sentence.model_copy(
                update={
                    "edited_start_sec": sent_start,
                    "edited_end_sec": sent_end,
                    "words": words_out,
                }
            )
        )
    return transcript.model_copy(
        update={
            "width": int(target_width),
            "height": int(target_height),
            "edited_duration_sec": duration,
            "sentences": sentences,
        }
    )


def _static_rect(
    x: int,
    y: int,
    width: int,
    height: int,
) -> dict[str, Any]:
    return {
        "frame_offset": 0,
        "x": int(x),
        "y": int(y),
        "width": int(width),
        "height": int(height),
        "opacity": 1.0,
        "rotation": 0.0,
    }


def _cover_area_rect(
    *,
    source_width: int,
    source_height: int,
    area_width: int,
    area_height: int,
    origin_x: int = 0,
    origin_y: int = 0,
    center_x_frac: float = 0.5,
    center_y_frac: float = 0.5,
) -> dict[str, Any]:
    """Full-frame cover rect inside an area, for use with ``avfilter.crop``.

    ``qtblend`` scales/positions the *uncropped* producer frame into
    this rect; the crop then cuts the source region, so together they
    fill the area exactly (cover) with no black bars.
    """
    if source_width <= 0 or source_height <= 0:
        return _static_rect(
            origin_x, origin_y, area_width, area_height
        )
    scale = max(
        area_width / source_width,
        area_height / source_height,
    )
    rect_w = int(round(source_width * scale))
    rect_h = int(round(source_height * scale))
    desired_x = int(
        round(origin_x + area_width / 2.0 - center_x_frac * rect_w)
    )
    desired_y = int(
        round(origin_y + area_height / 2.0 - center_y_frac * rect_h)
    )
    x = max(
        origin_x + area_width - rect_w,
        min(origin_x, desired_x),
    )
    y = max(
        origin_y + area_height - rect_h,
        min(origin_y, desired_y),
    )
    return _static_rect(int(x), int(y), rect_w, rect_h)


def _keyframes_for_clip(
    global_keyframes: list[dict[str, Any]],
    clip: KdenliveClipItem,
) -> list[dict[str, Any]]:
    if not global_keyframes:
        return []
    clip_end = clip.timeline_in_frame + clip.duration_frames
    prevailing = global_keyframes[0]
    for keyframe in global_keyframes:
        if int(keyframe["frame_offset"]) <= clip.timeline_in_frame:
            prevailing = keyframe
    points: list[dict[str, Any]] = [
        {
            **prevailing,
            "frame_offset": 0,
        }
    ]
    for keyframe in global_keyframes:
        offset = int(keyframe["frame_offset"])
        if clip.timeline_in_frame < offset < clip_end:
            points.append(
                {
                    **keyframe,
                    "frame_offset": offset - clip.timeline_in_frame,
                }
            )
    return points


def _cover_crop_spec(
    *,
    source_width: int,
    source_height: int,
    aspect: float,
    center_x_frac: float = 0.5,
    center_y_frac: float = 0.5,
) -> KdenliveCropSpec:
    if source_width <= 0 or source_height <= 0 or aspect <= 0:
        return KdenliveCropSpec()
    source_aspect = source_width / source_height
    if source_aspect > aspect:
        crop_w = max(1, int(round(source_height * aspect)))
        crop_h = source_height
    else:
        crop_w = source_width
        crop_h = max(1, int(round(source_width / aspect)))
    center_x = center_x_frac * source_width
    center_y = center_y_frac * source_height
    left = max(
        0,
        min(
            source_width - crop_w,
            int(round(center_x - crop_w / 2.0)),
        ),
    )
    top = max(
        0,
        min(
            source_height - crop_h,
            int(round(center_y - crop_h / 2.0)),
        ),
    )
    return KdenliveCropSpec(
        left=left,
        right=source_width - left - crop_w,
        top=top,
        bottom=source_height - top - crop_h,
    )


def _median_point_values(
    points: list[FaceTrackPoint],
) -> tuple[float, float, float, float, bool]:
    """(cx, cy, bw, bh, in_corner) medians; in_corner if any point is."""
    if not points:
        return 0.5, 0.5, 0.0, 0.0, False
    return (
        float(statistics.median(point.cx for point in points)),
        float(statistics.median(point.cy for point in points)),
        float(statistics.median(point.bw for point in points)),
        float(statistics.median(point.bh for point in points)),
        any(point.in_corner for point in points),
    )


def _safe_face_crop_spec(
    points: list[FaceTrackPoint],
    *,
    source_width: int,
    source_height: int,
    target_width: int,
    target_height: int,
    tight_head: bool = False,
    force: bool = False,
) -> KdenliveCropSpec | None:
    """Safe face crop from median point (None when no size known)."""
    if not points and not force:
        return None
    cx, cy, bw, bh, _corner = _median_point_values(points)
    if not force and bw <= 0 and bh <= 0:
        return None
    crop_w, crop_h, crop_x, crop_y = compute_safe_face_crop(
        int(source_width),
        int(source_height),
        int(target_width),
        int(target_height),
        cx=cx,
        cy=cy,
        bw=bw,
        bh=bh,
        tight_head=tight_head,
    )
    return KdenliveCropSpec(
        left=int(crop_x),
        top=int(crop_y),
        right=int(source_width) - int(crop_x) - int(crop_w),
        bottom=int(source_height) - int(crop_y) - int(crop_h),
    )


def _screen_area_crop_spec(
    points: list[FaceTrackPoint],
    *,
    source_width: int,
    source_height: int,
    aspect: float,
) -> KdenliveCropSpec:
    """Cover-aspect screen region, shifted away from a corner facecam."""
    base = _cover_crop_spec(
        source_width=int(source_width),
        source_height=int(source_height),
        aspect=float(aspect),
        center_x_frac=0.5,
        center_y_frac=0.5,
    )
    _cx, _cy, bw, _bh, in_corner = _median_point_values(points)
    if not in_corner or bw <= 0:
        return base
    cx = _median_point_values(points)[0]
    crop_w = int(source_width) - int(base.left) - int(base.right)
    margin = int(0.04 * source_width)
    if cx < 0.5:
        desired_left = int((cx + bw / 2.0) * source_width) + margin
        left = min(
            max(int(base.left), desired_left),
            max(0, int(source_width) - crop_w),
        )
    else:
        desired_right = int((cx - bw / 2.0) * source_width) - margin
        left = max(
            min(int(base.left), desired_right - crop_w),
            0,
        )
    return base.model_copy(
        update={
            "left": int(left),
            "right": int(source_width) - int(left) - crop_w,
        }
    )


def _exact_aspect_crop_spec(
    *,
    source_width: int,
    source_height: int,
    cx_frac: float,
    aspect_w: int,
    aspect_h: int,
) -> KdenliveCropSpec:
    """Single exact cover crop (full source height), centered at cx."""
    crop_w = int(round(source_height * aspect_w / max(1, aspect_h)))
    if crop_w % 2:
        crop_w += 1
    crop_w = max(2, min(int(source_width), crop_w))
    cx = min(1.0, max(0.0, float(cx_frac)))
    left = int(round(cx * source_width - crop_w / 2.0))
    left = max(0, min(int(source_width) - crop_w, left))
    return KdenliveCropSpec(
        left=left,
        right=int(source_width) - left - crop_w,
        top=0,
        bottom=0,
    )


def _slice_audio_envelope(
    original_job: JobState | None,
    original_job_dir: Path | None,
    start_sec: float,
    end_sec: float,
    state_dir: Path,
) -> str:
    """Slice the parent job's AudioEnvelope to the Short window."""
    if original_job is None or original_job_dir is None:
        return ""
    candidates: list[Path] = []
    if original_job.audio_envelope_path:
        candidates.append(
            _resolve_path(
                original_job_dir, original_job.audio_envelope_path
            )
        )
    candidates.append(
        find_project_file(
            original_job_dir, "state", "edited_audio_envelope.json"
        )
    )
    candidates.append(original_job_dir / "edited_audio_envelope.json")
    source_path = next(
        (candidate for candidate in candidates if candidate.is_file()),
        None,
    )
    if source_path is None:
        return ""
    try:
        envelope = read_json_model(source_path, AudioEnvelope)
    except Exception:  # noqa: BLE001 - envelope is optional media
        return ""
    hop_ms = int(envelope.hop_ms or 10)
    start_bin = int(round(float(start_sec) * 1000.0 / hop_ms))
    end_bin = int(round(float(end_sec) * 1000.0 / hop_ms))
    sliced = envelope.model_copy(
        update={
            "rms_db_10ms": envelope.rms_db_10ms[start_bin:end_bin]
        }
    )
    dest = state_dir / "edited_audio_envelope.json"
    write_json_atomic(dest, sliced)
    return str(dest.resolve())



_ALIGNED_SAMPLE_RATE = 48000


def _propagate_aligned_words(
    original_job: JobState | None,
    original_job_dir: Path | None,
    short_dir: Path,
    start_sec: float,
    end_sec: float,
) -> str:
    """Copy vf-cut aligned_words entries overlapping the Short window.

    Discovery mirrors vf-captions: the original job's
    ``cut_aligned_words_path``, then ``aligned_words.json`` under the
    project/job dirs (and their ``work/`` subdirs). Entry timestamps
    are source-clock samples, preserved verbatim so the Short's
    captions stage can reuse CTC timings (source times are kept by
    the sliced transcript).
    """
    if original_job is None or original_job_dir is None:
        return ""
    candidates: list[Path] = []
    if original_job.cut_aligned_words_path:
        candidates.append(
            _resolve_path(
                original_job_dir, original_job.cut_aligned_words_path
            )
        )
    project_dir = _resolve_path(original_job_dir, original_job.project_dir)
    for base in (project_dir, original_job_dir, original_job_dir.parent):
        candidates.extend(
            [
                base / "aligned_words.json",
                base / "work" / "aligned_words.json",
            ]
        )
    source_path = next(
        (candidate for candidate in candidates if candidate.is_file()),
        None,
    )
    if source_path is None:
        return ""
    try:
        payload = json.loads(
            source_path.read_text(encoding="utf-8-sig")
        )
    except (OSError, ValueError):
        return ""
    if not isinstance(payload, dict):
        return ""

    def _keep(item: object) -> bool:
        if not isinstance(item, dict):
            return False
        start_sample = item.get("start_sample")
        end_sample = item.get("end_sample")
        if (
            isinstance(start_sample, bool)
            or isinstance(end_sample, bool)
            or not isinstance(start_sample, (int, float))
            or not isinstance(end_sample, (int, float))
        ):
            return False
        item_start = float(start_sample) / _ALIGNED_SAMPLE_RATE
        item_end = float(end_sample) / _ALIGNED_SAMPLE_RATE
        return item_end > float(start_sec) - 1.0 and (
            item_start < float(end_sec) + 1.0
        )

    def _with_relative_times(item: object) -> object:
        if not isinstance(item, dict):
            return item
        start_sample = item.get("start_sample")
        end_sample = item.get("end_sample")
        if (
            isinstance(start_sample, bool)
            or isinstance(end_sample, bool)
            or not isinstance(start_sample, (int, float))
            or not isinstance(end_sample, (int, float))
        ):
            return item
        return {
            **item,
            "edited_start_sec": round(
                max(
                    0.0,
                    float(start_sample) / _ALIGNED_SAMPLE_RATE
                    - float(start_sec),
                ),
                6,
            ),
            "edited_end_sec": round(
                max(
                    0.0,
                    float(end_sample) / _ALIGNED_SAMPLE_RATE
                    - float(start_sec),
                ),
                6,
            ),
        }

    def _filter_value(value: object) -> Any:
        if isinstance(value, dict) and isinstance(
            value.get("entries"), list
        ):
            kept = [
                _with_relative_times(item)
                for item in value["entries"]
                if _keep(item)
            ]
            return {**value, "entries": kept}
        if isinstance(value, list):
            return [
                _with_relative_times(item)
                for item in value
                if _keep(item)
            ]
        return value

    entries = payload.get("entries")
    if isinstance(entries, dict):
        filtered_entries = {
            str(key): _filter_value(value)
            for key, value in entries.items()
        }
        out_payload: dict[str, Any] = {
            **payload,
            "entries": filtered_entries,
        }
        has_items = any(
            (
                isinstance(value, list) and bool(value)
            )
            or (
                isinstance(value, dict)
                and bool(value.get("entries"))
            )
            for value in filtered_entries.values()
        )
    else:
        filtered_entries = {
            str(key): _filter_value(value)
            for key, value in payload.items()
            if key != "version"
        }
        out_payload = filtered_entries
        if isinstance(payload.get("version"), str):
            out_payload = {
                "version": payload["version"],
                **filtered_entries,
            }
        has_items = any(
            isinstance(value, list) and bool(value)
            for value in filtered_entries.values()
        )
    if not has_items:
        return ""
    dest = short_dir / "aligned_words.json"
    write_json_atomic(dest, out_payload)
    return str(dest.resolve())

def _prepare_bottom_image(
    source: Path,
    dest: Path,
    *,
    width: int,
    height: int,
) -> Path:
    dest.parent.mkdir(parents=True, exist_ok=True)
    temporary = dest.with_name(
        f"{dest.stem}.tmp.{uuid4().hex}.png"
    )
    try:
        with Image.open(source) as image:
            image.load()
            fitted = ImageOps.fit(
                ImageOps.exif_transpose(image).convert("RGB"),
                (int(width), int(height)),
                method=Image.LANCZOS,
            )
            fitted.save(temporary, format="PNG")
        temporary.replace(dest)
    except (UnidentifiedImageError, OSError) as exc:
        raise ValueError("invalid_bottom_media") from exc
    finally:
        temporary.unlink(missing_ok=True)
    return dest.resolve()


def _prepare_bottom_image_blurbg(
    source: Path,
    dest: Path,
    *,
    width: int,
    height: int,
) -> Path:
    dest.parent.mkdir(parents=True, exist_ok=True)
    temporary = dest.with_name(
        f"{dest.stem}.tmp.{uuid4().hex}.png"
    )
    try:
        with Image.open(source) as image:
            image.load()
            rgb = ImageOps.exif_transpose(image).convert("RGB")
            target_size = (int(width), int(height))
            background = ImageOps.fit(
                rgb, target_size, method=Image.LANCZOS
            )
            background = background.filter(
                ImageFilter.GaussianBlur(radius=24)
            )
            background = ImageEnhance.Brightness(background).enhance(0.65)
            foreground = ImageOps.contain(
                rgb, target_size, method=Image.LANCZOS
            )
            canvas = background.copy()
            canvas.paste(
                foreground,
                (
                    (target_size[0] - foreground.width) // 2,
                    (target_size[1] - foreground.height) // 2,
                ),
            )
            canvas.save(temporary, format="PNG")
        temporary.replace(dest)
    except (UnidentifiedImageError, OSError) as exc:
        raise ValueError("invalid_bottom_media") from exc
    finally:
        temporary.unlink(missing_ok=True)
    return dest.resolve()


def _prepare_bottom_video_blurbg(
    source: Path,
    dest: Path,
    *,
    width: int,
    height: int,
    start_sec: float,
    duration_sec: float,
    probe: Any,
) -> Path:
    dest.parent.mkdir(parents=True, exist_ok=True)
    temporary = dest.with_name(
        f"{dest.stem}.tmp.{uuid4().hex}{dest.suffix}"
    )
    graph = (
        "[0:v]split=2[a][b];"
        f"[a]scale={int(width)}:{int(height)}:"
        "force_original_aspect_ratio=increase,"
        f"crop={int(width)}:{int(height)},gblur=sigma=20,"
        "eq=brightness=-0.3[bg];"
        f"[b]scale={int(width)}:{int(height)}:"
        "force_original_aspect_ratio=decrease[fg];"
        "[bg][fg]overlay=(W-w)/2:(H-h)/2,format=yuv420p[v]"
    )
    args: list[str] = [find_ffmpeg(), "-y"]
    if float(probe.duration_sec) < float(start_sec) + float(duration_sec):
        args += ["-stream_loop", "-1"]
    args += [
        "-ss",
        f"{max(0.0, float(start_sec)):.6f}",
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
        "-pix_fmt",
        "yuv420p",
        str(temporary),
    ]
    try:
        run_ffmpeg_safe(
            args,
            timeout=360.0,
            stage="shorts_bottom_blur_bg",
        )
        temporary.replace(dest)
    except CoreMediaError as exc:
        raise ValueError("invalid_bottom_media") from exc
    finally:
        temporary.unlink(missing_ok=True)
    return dest.resolve()


def _sanitize_name(raw: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9_-]+", "-", raw).strip("-_")
    return cleaned or "short_01"


def _points_from_scene_map(
    scene_map: SceneMap,
    *,
    start_sec: float,
    end_sec: float,
) -> tuple[list[FaceTrackPoint], list[dict[str, Any]]]:
    """Face points reusing scene-map measurements (no OpenCV pass)."""
    points: list[FaceTrackPoint] = []
    tracking: list[dict[str, Any]] = []
    for index, segment in enumerate(scene_map.segments):
        overlap_start = max(float(segment.start_sec), float(start_sec))
        overlap_end = min(float(segment.end_sec), float(end_sec))
        if overlap_end <= overlap_start:
            continue
        midpoint = (overlap_start + overlap_end) / 2.0
        tracking.append(
            {
                "segment_index": index,
                "start_sec": round(overlap_start - float(start_sec), 6),
                "end_sec": round(overlap_end - float(start_sec), 6),
                "tracking_method": "scene_map",
                "reason": "scene_map_reuse",
                "frames_decoded": 1 if segment.has_face else 0,
                "mean_luma": 0.0,
            }
        )
        if not segment.has_face:
            continue
        points.append(
            FaceTrackPoint(
                time_sec=round(midpoint - float(start_sec), 6),
                cx=float(segment.cx),
                cy=float(segment.cy),
                bw=float(segment.bw),
                bh=float(segment.bh),
                in_corner=bool(segment.in_corner),
                detected=True,
            )
        )
    return points, tracking


def _write_shorts_upload_md(
    short_dir: Path,
    *,
    short_name: str,
    layout: str,
    start_sec: float,
    end_sec: float,
    duration_sec: float,
    transcript: EditedTranscript,
) -> Path:
    """Write publication-ready upload notes for one Short."""
    sentences = [
        " ".join(sentence.text.split())
        for sentence in transcript.sentences
        if sentence.text.strip()
    ]
    title = (sentences[0][:80] if sentences else short_name).strip()
    description = " ".join(sentences)[:300].strip()
    words: dict[str, int] = {}
    for sentence in transcript.sentences:
        for word in sentence.words:
            token = word.word.strip(".,;:!?").casefold()
            if len(token) >= 4 and token.isalpha():
                words[token] = words.get(token, 0) + 1
    hashtags = ["#shorts"]
    for token, _count in sorted(
        words.items(), key=lambda item: (-item[1], item[0])
    )[:4]:
        tag = "#" + token
        if tag not in hashtags:
            hashtags.append(tag)
    body = (
        f"# {title or short_name}\n\n"
        + f"{description}\n\n"
        + f"- Layout: {layout}\n"
        + f"- Janela editada: {float(start_sec):.1f}s–{float(end_sec):.1f}s\n"
        + f"- Duração: {float(duration_sec):.1f}s\n\n"
        + " ".join(hashtags)
        + "\n"
    )
    target = short_dir / "SHORTS_UPLOAD.md"
    target.write_text(body, encoding="utf-8")
    return target


def _rotating_bottom_clips(
    paths: list[Path],
    *,
    clean_name: str,
    output: Path,
    profile: Any,
    top_h: int,
    bottom_h: int,
    target_width: int,
    short_frames: int,
    window_sec: float,
    fit_mode: str,
    bottom_media_start_sec: float,
) -> tuple[list[Any], list[KdenliveClipItem]]:
    """Rotate bottom media items every ``window_sec`` (cover/blur)."""
    fps = profile.fps_num / max(1, profile.fps_den)
    window_frames = max(1, int(round(float(window_sec) * fps)))
    assets: list[Any] = []
    prepared: dict[int, Any] = {}
    rect = _cover_area_rect(
        source_width=int(target_width),
        source_height=max(1, int(bottom_h)),
        area_width=int(target_width),
        area_height=int(bottom_h),
        origin_x=0,
        origin_y=int(top_h),
    )
    clips: list[KdenliveClipItem] = []
    cursor = 0
    window_index = 0
    while cursor < short_frames:
        take_window = min(window_frames, short_frames - cursor)
        path = paths[window_index % len(paths)]
        if window_index not in prepared:
            prepared[window_index] = _prepare_rotating_asset(
                path,
                index=window_index,
                clean_name=clean_name,
                output=output,
                profile=profile,
                target_width=int(target_width),
                bottom_h=int(bottom_h),
                fit_mode=fit_mode,
                short_frames=short_frames,
            )
            assets.append(prepared[window_index])
        entry = prepared[window_index]
        asset_id = entry["asset_id"]
        if entry["kind"] == "image":
            clips.append(
                KdenliveClipItem(
                    asset_id=asset_id,
                    timeline_in_frame=cursor,
                    source_in_frame=0,
                    duration_frames=take_window,
                    av_group_key=f"{clean_name}_bottom",
                    crop=entry.get("crop"),
                    transform_keyframes=[
                        KdenliveTransformKeyframe.model_validate(
                            dict(entry.get("rect") or rect)
                        )
                    ],
                )
            )
        else:
            usable = entry["usable_frames"]
            source_in = entry["source_in_frame"]
            remaining = take_window
            position = cursor
            while remaining > 0:
                take = min(usable, remaining)
                clips.append(
                    KdenliveClipItem(
                        asset_id=asset_id,
                        timeline_in_frame=position,
                        source_in_frame=source_in,
                        duration_frames=take,
                        av_group_key=f"{clean_name}_bottom",
                        crop=entry.get("crop"),
                        transform_keyframes=[
                            KdenliveTransformKeyframe.model_validate(
                                dict(entry.get("rect") or rect)
                            )
                        ],
                    )
                )
                position += take
                remaining -= take
        cursor += take_window
        window_index += 1
    final_assets = [item["asset"] for item in prepared.values()]
    return final_assets, clips


def _prepare_rotating_asset(
    path: Path,
    *,
    index: int,
    clean_name: str,
    output: Path,
    profile: Any,
    target_width: int,
    bottom_h: int,
    fit_mode: str,
    short_frames: int,
) -> dict[str, Any]:
    """Prepare one rotating bottom item (image or video)."""
    from vf_core.ffmpeg import probe_media as _probe_media

    asset_id = f"{clean_name}_bottom{index}"
    suffix = path.suffix.casefold()
    if suffix in _IMAGE_EXTENSIONS:
        preparer = (
            _prepare_bottom_image_blurbg
            if fit_mode == "blur_bg"
            else _prepare_bottom_image
        )
        prepared = preparer(
            path,
            output
            / clean_name
            / "_dados"
            / "assets"
            / "broll"
            / f"{clean_name}_bottom{index}.png",
            width=int(target_width),
            height=int(bottom_h),
        )
        asset = KdenliveAsset(
            asset_id=asset_id,
            path=str(prepared),
            kind="image",
            duration_frames=max(1, int(short_frames)),
            width=int(target_width),
            height=int(bottom_h),
            fps_num=profile.fps_num,
            fps_den=profile.fps_den,
        )
        return {
            "asset_id": asset_id,
            "asset": asset,
            "kind": "image",
            "crop": None,
            "rect": None,
        }
    if suffix not in _VIDEO_EXTENSIONS:
        raise ValueError("invalid_bottom_media")
    try:
        probe = _probe_media(path)
    except Exception as exc:  # noqa: BLE001 - reported as invalid media
        raise ValueError("invalid_bottom_media") from exc
    if not probe.has_video or float(probe.duration_sec) < 0.2:
        raise ValueError("invalid_bottom_media")
    crop = _cover_crop_spec(
        source_width=int(probe.width),
        source_height=int(probe.height),
        aspect=int(target_width) / max(1, int(bottom_h)),
    )
    if fit_mode == "blur_bg":
        prepared = _prepare_bottom_video_blurbg(
            path,
            output
            / clean_name
            / "_dados"
            / "assets"
            / "broll"
            / f"{clean_name}_bottom{index}.mkv",
            width=int(target_width),
            height=int(bottom_h),
            start_sec=0.0,
            duration_sec=float(probe.duration_sec),
            probe=probe,
        )
        prepared_probe = _probe_media(prepared)
        asset_path = prepared
        frames = int(
            prepared_probe.total_frames
            or max(1, int(float(prepared_probe.duration_sec) * 30))
        )
        fps_num = prepared_probe.fps_num or profile.fps_num
        fps_den = prepared_probe.fps_den or profile.fps_den
    else:
        asset_path = path
        frames = int(
            probe.total_frames
            or max(1, int(float(probe.duration_sec) * 30))
        )
        fps_num = probe.fps_num or profile.fps_num
        fps_den = probe.fps_den or profile.fps_den
    asset = KdenliveAsset(
        asset_id=asset_id,
        path=str(asset_path),
        kind="video",
        duration_frames=max(1, frames),
        width=int(probe.width),
        height=int(probe.height),
        fps_num=int(fps_num),
        fps_den=int(fps_den),
        sample_rate=48000,
        channels=0,
        video_index=max(0, int(probe.video_stream_index)),
        audio_index=-1,
    )
    return {
        "asset_id": asset_id,
        "asset": asset,
        "kind": "video",
        "crop": crop if fit_mode == "cover" else None,
        "rect": None,
        "usable_frames": max(1, frames),
        "source_in_frame": 0,
    }


def create_short_project(
    *,
    output_dir: Path,
    start_sec: float,
    end_sec: float,
    job_state_path: Path | None = None,
    video_path: Path | None = None,
    transcript_path: Path | None = None,
    layout: ShortLayout = "full_face",
    bottom_media_path: str = "",
    bottom_media_paths: list[str] | None = None,
    bottom_media_start_sec: float = 0.0,
    bottom_fit_mode: Literal["cover", "blur_bg"] = "cover",
    subtitle_ass_path: str = "",
    track_face: bool = True,
    speaker_x_hint: float | None = None,
    generate_qa_sheet: bool = False,
    qa_timeout_sec: float = 0.0,
    split_ratio: float = 0.50,
    max_loop_repeats: float | None = None,
    short_name: str = "short_01",
    target_width: int = 1080,
    target_height: int = 1920,
) -> ShortCreateResult:
    """Create a 9:16 Short envelope project without generating MP4."""
    _create_started = time.perf_counter()
    configure_clean_cli()
    if job_state_path is None and video_path is None:
        raise ValueError("missing_short_input")
    if end_sec <= start_sec or start_sec < 0:
        raise ValueError("invalid_short_bounds")
    if layout == "split_screen" and not (0.15 <= split_ratio <= 0.85):
        raise ValueError("invalid_split_ratio")
    if bottom_fit_mode not in {"cover", "blur_bg"}:
        raise ValueError("invalid_bottom_fit_mode")
    if speaker_x_hint is not None and not (
        0.0 <= float(speaker_x_hint) <= 1.0
    ):
        raise ValueError("invalid_speaker_x_hint")
    output = Path(output_dir)
    _raw_bottoms = list(bottom_media_paths or [])
    if not _raw_bottoms and bottom_media_path:
        _raw_bottoms = [bottom_media_path]
    bottom_paths: list[Path] = []
    for _raw in _raw_bottoms:
        _candidate = Path(str(_raw)).expanduser()
        if not _candidate.is_absolute():
            _candidate = Path.cwd() / _candidate
        if not _candidate.is_file():
            raise FileNotFoundError("short_bottom_media_missing")
        bottom_paths.append(_candidate.resolve())
    bottom_path: Path | None = bottom_paths[0] if bottom_paths else None
    if layout == "faceless_broll" and not bottom_paths:
        raise ValueError("faceless_broll_requires_media")
    subtitle_path: Path | None = None
    if subtitle_ass_path:
        subtitle_path = Path(subtitle_ass_path).expanduser()
        if not subtitle_path.is_absolute():
            subtitle_path = Path.cwd() / subtitle_path
        if not subtitle_path.is_file():
            raise FileNotFoundError("subtitle_not_found")
        subtitle_path = subtitle_path.resolve()

    if job_state_path is not None:
        _candidate = Path(job_state_path).expanduser()
        if _candidate.is_file() and _candidate.suffix.lower() not in {
            ".json"
        }:
            _cloned: dict[str, Any] = {}
            try:
                _cloned = clone_cached_base_job(
                    _candidate.resolve(),
                    output / "_shared_clone",
                )
            except Exception:  # noqa: BLE001 - cache is best-effort
                _cloned = {}
            if _cloned.get("hit") and _cloned.get("job_state_path"):
                job_state_path = Path(
                    str(_cloned["job_state_path"])
                )
            elif _candidate.suffix.lower() in _VIDEO_EXTENSIONS:
                video_path = str(_candidate)
                job_state_path = None
    transcript: EditedTranscript
    base: BaseTimeline
    source_video: Path
    original_job: JobState | None = None
    original_job_dir: Path | None = None
    if job_state_path is not None:
        original_job_path = Path(job_state_path).expanduser()
        original_job_dir = original_job_path.resolve().parent
        original_job = read_json_model(original_job_path, JobState)
        base = _load_base_timeline(original_job, original_job_path)
        transcript = _load_transcript(
            original_job,
            original_job_path,
            Path(transcript_path) if transcript_path else None,
        )
        source_video = _resolve_path(
            original_job_path.parent,
            original_job.source_video,
        )
    else:
        video = Path(str(video_path)).expanduser().resolve()
        base = base_timeline_from_video(video)
        transcript, _resolved = resolve_transcript(
            video,
            transcript_path=(
                Path(transcript_path) if transcript_path else None
            ),
            work_dir=output / "work",
        )
        source_video = video

    scene_map_obj: SceneMap | None = None
    if original_job is not None:
        _job_profile = resolve_job_profile(original_job)
        if speaker_x_hint is None and _job_profile.speaker_x_hint is not None:
            speaker_x_hint = float(_job_profile.speaker_x_hint)
        scene_map_obj = load_scene_map(original_job)
    edited_duration = float(base.edited_duration_sec)
    if edited_duration <= 0:
        edited_duration = float(transcript.edited_duration_sec)
    if start_sec >= edited_duration:
        raise ValueError("invalid_short_bounds")
    end_sec = min(float(end_sec), edited_duration)
    if end_sec <= start_sec:
        raise ValueError("invalid_short_bounds")

    original_profile = base.profile
    source_asset = next(
        (asset for asset in base.assets if asset.kind == "video"),
        base.assets[0] if base.assets else None,
    )
    source_width = int(
        source_asset.width if source_asset else original_profile.width
    )
    source_height = int(
        source_asset.height if source_asset else original_profile.height
    )
    if source_width <= 0:
        source_width = original_profile.width
    if source_height <= 0:
        source_height = original_profile.height

    sliced_base = slice_base_timeline(
        base,
        float(start_sec),
        float(end_sec),
        target_width=int(target_width),
        target_height=int(target_height),
    )
    sliced_transcript = slice_edited_transcript(
        transcript,
        float(start_sec),
        float(end_sec),
        target_width=int(target_width),
        target_height=int(target_height),
    )
    short_duration = float(sliced_base.edited_duration_sec)
    short_frames = max(
        1,
        _frame_at(short_duration, sliced_base.profile),
    )

    clean_name_early = _sanitize_name(short_name)
    points: list[FaceTrackPoint] = []
    tracking_method = "centered_fallback"
    segment_tracking: list[dict[str, Any]] = []
    short_warnings: list[str] = []
    bottom_media_repeat_factor = 0.0
    if layout in {"split_screen", "faceless_broll"} and bottom_paths:
        _unique_bottom_duration = 0.0
        for _bottom in bottom_paths:
            if _bottom.suffix.lower() in _VIDEO_EXTENSIONS:
                try:
                    _unique_bottom_duration += float(
                        probe_media(_bottom).duration_sec
                    )
                except CoreMediaError:
                    _unique_bottom_duration += 0.0
        if _unique_bottom_duration > 0:
            bottom_media_repeat_factor = round(
                short_duration / max(0.1, _unique_bottom_duration), 2
            )
            if bottom_media_repeat_factor > 3.0:
                if (
                    max_loop_repeats is not None
                    and bottom_media_repeat_factor
                    > float(max_loop_repeats)
                ):
                    raise ValueError(
                        "short_bottom_media_loop_exceeded"
                    )
                short_warnings.append(
                    "short_bottom_media_excessive_loop"
                )
    if speaker_x_hint is not None:
        source_segments = map_edited_window_to_source(
            base,
            float(start_sec),
            float(end_sec),
        )
        points, tracking_method, segment_tracking = (
            track_speaker_from_segments_detailed(
                source_video,
                source_segments,
                speaker_x_hint=float(speaker_x_hint),
            )
        )
    elif track_face and layout != "faceless_broll":
        scene_points: list[FaceTrackPoint] = []
        scene_tracking: list[dict[str, Any]] = []
        if scene_map_obj is not None:
            scene_points, scene_tracking = _points_from_scene_map(
                scene_map_obj,
                start_sec=float(start_sec),
                end_sec=float(end_sec),
            )
        if scene_points:
            points = scene_points
            tracking_method = "scene_map"
            segment_tracking = scene_tracking
        else:
            source_segments = map_edited_window_to_source(
                base,
                float(start_sec),
                float(end_sec),
            )
            points, tracking_method, segment_tracking = (
                track_speaker_from_segments_detailed(
                    source_video,
                    source_segments,
                    progress_dir=output / clean_name_early / "work",
                )
            )
    if tracking_method == "centered_fallback":
        short_warnings.append("face_tracking_fallback_centered")
    if points:
        speaker_cx_median = float(
            statistics.median(point.cx for point in points)
        )
    elif speaker_x_hint is not None:
        speaker_cx_median = float(speaker_x_hint)
    else:
        speaker_cx_median = 0.5

    video_tracks = [
        track for track in sliced_base.tracks if track.kind == "video"
    ]
    if layout == "faceless_broll":
        _assets, _clips = _rotating_bottom_clips(
            bottom_paths,
            clean_name=clean_name_early,
            output=output,
            profile=sliced_base.profile,
            top_h=0,
            bottom_h=int(target_height),
            target_width=int(target_width),
            short_frames=short_frames,
            window_sec=4.0,
            fit_mode=bottom_fit_mode,
            bottom_media_start_sec=float(bottom_media_start_sec),
        )
        _tracks = []
        for _track in sliced_base.tracks:
            if _track.kind == "video" and _track.name == "V1":
                _tracks.append(
                    _track.model_copy(update={"clips": []})
                )
            else:
                _tracks.append(_track)
        _tracks.append(
            KdenliveTrackSpec(
                name="V2", kind="video", clips=_clips
            )
        )
        sliced_base = sliced_base.model_copy(
            update={
                "tracks": _tracks,
                "assets": [*sliced_base.assets, *_assets],
            }
        )
    elif layout == "full_face":
        # Single exact avfilter.crop per clip (no qtblend at all):
        # camera_fx zoom rects added later by the envelope compose
        # on the cropped frame without any jump.
        _fps_ff = sliced_base.profile.fps_num / max(
            1, sliced_base.profile.fps_den
        )
        new_tracks: list[KdenliveTrackSpec] = []
        for track in sliced_base.tracks:
            if track.kind != "video":
                new_tracks.append(track)
                continue
            clips = []
            for clip in track.clips:
                _clip_start = clip.timeline_in_frame / _fps_ff
                _clip_end = (
                    clip.timeline_in_frame + clip.duration_frames
                ) / _fps_ff
                _seg_points = [
                    pt
                    for pt in points
                    if _clip_start <= pt.time_sec < _clip_end
                ] or points
                _cx = (
                    float(
                        statistics.median(
                            pt.cx for pt in _seg_points
                        )
                    )
                    if _seg_points
                    else speaker_cx_median
                )
                clips.append(
                    clip.model_copy(
                        update={
                            "crop": _exact_aspect_crop_spec(
                                source_width=source_width,
                                source_height=source_height,
                                cx_frac=_cx,
                                aspect_w=int(target_width),
                                aspect_h=int(target_height),
                            ),
                            "transform_keyframes": [],
                        }
                    )
                )
            new_tracks.append(
                track.model_copy(update={"clips": clips})
            )
        sliced_base = sliced_base.model_copy(
            update={"tracks": new_tracks}
        )
    else:
        is_speaker_split = layout == "screen_speaker_split"
        if is_speaker_split:
            top_h = int(target_height) // 2
        else:
            top_h = int(round(int(target_height) * float(split_ratio)))
        if top_h % 2:
            top_h -= 1
        top_h = max(2, min(int(target_height) - 2, top_h))
        bottom_h = int(target_height) - top_h
        if points:
            center_x = float(statistics.median(p.cx for p in points))
            center_y = float(statistics.median(p.cy for p in points))
        else:
            center_x = 0.5
            center_y = 0.5
        if is_speaker_split:
            presenter_crop = _safe_face_crop_spec(
                points,
                source_width=source_width,
                source_height=source_height,
                target_width=int(target_width),
                target_height=top_h,
                tight_head=True,
                force=True,
            )
            assert presenter_crop is not None
        else:
            presenter_crop = _safe_face_crop_spec(
                points,
                source_width=source_width,
                source_height=source_height,
                target_width=int(target_width),
                target_height=top_h,
            ) or _cover_crop_spec(
                source_width=source_width,
                source_height=source_height,
                aspect=int(target_width) / top_h,
                center_x_frac=center_x,
                center_y_frac=center_y,
            )
        # Cover rect (not a static rect): MLT's avfilter.crop does
        # not propagate cropped geometry to a following qtblend, so
        # the rect must frame the uncropped producer to cover the
        # top area in every MLT build (Kdenlive included).
        top_rect = _cover_area_rect(
            source_width=source_width,
            source_height=source_height,
            area_width=int(target_width),
            area_height=top_h,
            origin_x=0,
            origin_y=0,
            center_x_frac=center_x,
            center_y_frac=center_y,
        )
        bottom_rect = _static_rect(
            0, top_h, int(target_width), bottom_h
        )
        new_tracks = []
        _fps = (
            sliced_base.profile.fps_num / sliced_base.profile.fps_den
        )
        for track in sliced_base.tracks:
            if track.kind != "video":
                new_tracks.append(track)
                continue
            clips = []
            for clip in track.clips:
                if is_speaker_split:
                    _clip_start = clip.timeline_in_frame / _fps
                    _clip_end = (
                        clip.timeline_in_frame
                        + clip.duration_frames
                    ) / _fps
                    _seg_points = [
                        pt
                        for pt in points
                        if _clip_start <= pt.time_sec < _clip_end
                    ] or points
                    _seg_crop = _safe_face_crop_spec(
                        _seg_points,
                        source_width=source_width,
                        source_height=source_height,
                        target_width=int(target_width),
                        target_height=top_h,
                        tight_head=True,
                        force=True,
                    ) or presenter_crop
                    if _seg_points:
                        _seg_cx = float(
                            statistics.median(
                                pt.cx for pt in _seg_points
                            )
                        )
                        _seg_cy = float(
                            statistics.median(
                                pt.cy for pt in _seg_points
                            )
                        )
                    else:
                        _seg_cx, _seg_cy = center_x, center_y
                    _seg_rect = _cover_area_rect(
                        source_width=source_width,
                        source_height=source_height,
                        area_width=int(target_width),
                        area_height=top_h,
                        origin_x=0,
                        origin_y=0,
                        center_x_frac=_seg_cx,
                        center_y_frac=_seg_cy,
                    )
                else:
                    _seg_crop = presenter_crop
                    _seg_rect = top_rect
                clips.append(
                    clip.model_copy(
                        update={
                            "crop": _seg_crop,
                            "transform_keyframes": [
                                KdenliveTransformKeyframe.model_validate(
                                    dict(_seg_rect)
                                )
                            ],
                        }
                    )
                )
            new_tracks.append(
                track.model_copy(update={"clips": clips})
            )
        sliced_base = sliced_base.model_copy(
            update={"tracks": new_tracks}
        )

        clean_name = _sanitize_name(short_name)
        if layout == "split_screen" and len(bottom_paths) >= 2:
            _assets2, _clips2 = _rotating_bottom_clips(
                bottom_paths,
                clean_name=clean_name,
                output=output,
                profile=sliced_base.profile,
                top_h=top_h,
                bottom_h=bottom_h,
                target_width=int(target_width),
                short_frames=short_frames,
                window_sec=5.0,
                fit_mode=bottom_fit_mode,
                bottom_media_start_sec=float(
                    bottom_media_start_sec
                ),
            )
            sliced_base = sliced_base.model_copy(
                update={
                    "assets": [*sliced_base.assets, *_assets2],
                    "tracks": [
                        *sliced_base.tracks,
                        KdenliveTrackSpec(
                            name="V2", kind="video", clips=_clips2
                        ),
                    ],
                }
            )
        elif bottom_path is not None:
            if bottom_path.suffix.lower() in _IMAGE_EXTENSIONS:
                bottom_preparer = (
                    _prepare_bottom_image_blurbg
                    if bottom_fit_mode == "blur_bg"
                    else _prepare_bottom_image
                )
                prepared_bottom = bottom_preparer(
                    bottom_path,
                    output
                    / clean_name
                    / "_dados"
            / "assets"
            / "broll"
                    / f"{clean_name}_bottom.png",
                    width=int(target_width),
                    height=bottom_h,
                )
                bottom_asset = KdenliveAsset(
                    asset_id=f"{clean_name}_bottom",
                    path=str(prepared_bottom),
                    kind="image",
                    duration_frames=short_frames,
                    width=int(target_width),
                    height=bottom_h,
                    fps_num=sliced_base.profile.fps_num,
                    fps_den=sliced_base.profile.fps_den,
                )
                bottom_source_in = 0
            elif bottom_path.suffix.lower() in _VIDEO_EXTENSIONS:
                try:
                    probe = probe_media(bottom_path)
                except CoreMediaError as exc:
                    raise ValueError("invalid_bottom_media") from exc
                if not probe.has_video:
                    raise ValueError("invalid_bottom_media")
                if float(probe.duration_sec) < 0.2:
                    raise ValueError("short_bottom_media_too_short")
                available_frames = int(
                    probe.total_frames
                    or _frame_at(
                        float(probe.duration_sec),
                        sliced_base.profile,
                    )
                )
                bottom_source_in = _frame_at(
                    max(0.0, float(bottom_media_start_sec)),
                    sliced_base.profile,
                )
                usable_frames = available_frames - bottom_source_in
                if usable_frames <= 0:
                    raise ValueError("short_bottom_media_too_short")
                bottom_clips: list[KdenliveClipItem] = []
                if bottom_fit_mode == "blur_bg":
                    prepared_bottom_video = _prepare_bottom_video_blurbg(
                        bottom_path,
                        output
                        / clean_name
                        / "_dados"
            / "assets"
            / "broll"
                        / f"{clean_name}_bottom_blur.mkv",
                        width=int(target_width),
                        height=bottom_h,
                        start_sec=float(bottom_media_start_sec),
                        duration_sec=short_duration,
                        probe=probe,
                    )
                    prepared_probe = probe_media(prepared_bottom_video)
                    bottom_asset = KdenliveAsset(
                        asset_id=f"{clean_name}_bottom",
                        path=str(prepared_bottom_video),
                        kind="video",
                        duration_frames=short_frames,
                        width=int(target_width),
                        height=bottom_h,
                        fps_num=prepared_probe.fps_num
                        or sliced_base.profile.fps_num,
                        fps_den=prepared_probe.fps_den
                        or sliced_base.profile.fps_den,
                        sample_rate=48000,
                        channels=0,
                        video_index=max(
                            0, prepared_probe.video_stream_index
                        ),
                        audio_index=-1,
                    )
                    bottom_clips = [
                        KdenliveClipItem(
                            asset_id=bottom_asset.asset_id,
                            timeline_in_frame=0,
                            source_in_frame=0,
                            duration_frames=short_frames,
                            av_group_key=f"{clean_name}_bottom",
                            transform_keyframes=[
                                KdenliveTransformKeyframe.model_validate(
                                    dict(bottom_rect)
                                )
                            ],
                        )
                    ]
                elif bottom_fit_mode == "cover":
                    bottom_asset = KdenliveAsset(
                        asset_id=f"{clean_name}_bottom",
                        path=str(bottom_path),
                        kind="video",
                        duration_frames=max(1, available_frames),
                        width=probe.width,
                        height=probe.height,
                        fps_num=probe.fps_num or sliced_base.profile.fps_num,
                        fps_den=probe.fps_den or sliced_base.profile.fps_den,
                        sample_rate=probe.sample_rate or 48000,
                        channels=max(0, probe.channels),
                        video_index=max(0, probe.video_stream_index),
                        audio_index=(
                            max(0, probe.audio_stream_index)
                            if probe.has_audio
                            else -1
                        ),
                    )
                    bottom_crop = _cover_crop_spec(
                        source_width=int(probe.width),
                        source_height=int(probe.height),
                        aspect=int(target_width) / bottom_h,
                    )
                    bottom_cover_rect = _cover_area_rect(
                        source_width=int(probe.width),
                        source_height=int(probe.height),
                        area_width=int(target_width),
                        area_height=bottom_h,
                        origin_x=0,
                        origin_y=top_h,
                    )
                    timeline_cursor = 0
                    while timeline_cursor < short_frames:
                        take = min(
                            usable_frames,
                            short_frames - timeline_cursor,
                        )
                        bottom_clips.append(
                            KdenliveClipItem(
                                asset_id=bottom_asset.asset_id,
                                timeline_in_frame=timeline_cursor,
                                source_in_frame=bottom_source_in,
                                duration_frames=take,
                                av_group_key=f"{clean_name}_bottom",
                                crop=bottom_crop,
                                transform_keyframes=[
                                    KdenliveTransformKeyframe.model_validate(
                                        dict(bottom_cover_rect)
                                    )
                                ],
                            )
                        )
                        timeline_cursor += take
            else:
                raise ValueError("invalid_bottom_media")
            if bottom_path.suffix.lower() in _IMAGE_EXTENSIONS:
                bottom_clips = [
                    KdenliveClipItem(
                        asset_id=bottom_asset.asset_id,
                        timeline_in_frame=0,
                        source_in_frame=0,
                        duration_frames=short_frames,
                        av_group_key=f"{clean_name}_bottom",
                        transform_keyframes=[
                            KdenliveTransformKeyframe.model_validate(
                                dict(bottom_rect)
                            )
                        ],
                    )
                ]
            sliced_base = sliced_base.model_copy(
                update={
                    "assets": [
                        *sliced_base.assets,
                        bottom_asset,
                    ],
                    "tracks": [
                        *sliced_base.tracks,
                        KdenliveTrackSpec(
                            name="V2",
                            kind="video",
                            clips=bottom_clips,
                        ),
                    ],
                }
            )
        else:
            first_clip = video_tracks[0].clips[0] if (
                video_tracks and video_tracks[0].clips
            ) else None
            bottom_source_in = (
                first_clip.source_in_frame
                if first_clip
                else _frame_at(float(start_sec), original_profile)
            )
            if is_speaker_split:
                bottom_crop_fallback = _screen_area_crop_spec(
                    points,
                    source_width=source_width,
                    source_height=source_height,
                    aspect=int(target_width) / bottom_h,
                )
                bottom_fallback_rect = _cover_area_rect(
                    source_width=source_width,
                    source_height=source_height,
                    area_width=int(target_width),
                    area_height=bottom_h,
                    origin_x=0,
                    origin_y=top_h,
                    center_x_frac=0.5,
                    center_y_frac=0.5,
                )
            else:
                bottom_crop_fallback = _cover_crop_spec(
                    source_width=source_width,
                    source_height=source_height,
                    aspect=int(target_width) / bottom_h,
                    center_x_frac=center_x,
                    center_y_frac=center_y,
                )
                bottom_fallback_rect = _cover_area_rect(
                    source_width=source_width,
                    source_height=source_height,
                    area_width=int(target_width),
                    area_height=bottom_h,
                    origin_x=0,
                    origin_y=top_h,
                    center_x_frac=center_x,
                    center_y_frac=center_y,
                )
            if is_speaker_split and video_tracks and video_tracks[0].clips:
                # Mirror every decupated V1 segment exactly (same
                # timeline/source frames) so screen and presenter
                # stay in sync across cuts.
                bottom_clips = [
                    KdenliveClipItem(
                        asset_id=seg_clip.asset_id,
                        timeline_in_frame=seg_clip.timeline_in_frame,
                        source_in_frame=seg_clip.source_in_frame,
                        duration_frames=seg_clip.duration_frames,
                        av_group_key=f"{clean_name}_bottom",
                        crop=bottom_crop_fallback,
                        transform_keyframes=[
                            KdenliveTransformKeyframe.model_validate(
                                dict(bottom_fallback_rect)
                            )
                        ],
                    )
                    for seg_clip in video_tracks[0].clips
                ]
            else:
                bottom_clips = [
                    KdenliveClipItem(
                        asset_id=(
                            first_clip.asset_id
                            if first_clip
                            else (
                                sliced_base.assets[0].asset_id
                                if sliced_base.assets
                                else "source"
                            )
                        ),
                        timeline_in_frame=0,
                        source_in_frame=bottom_source_in,
                        duration_frames=short_frames,
                        av_group_key=f"{clean_name}_bottom",
                        crop=bottom_crop_fallback,
                        transform_keyframes=[
                            KdenliveTransformKeyframe.model_validate(
                                dict(bottom_fallback_rect)
                            )
                        ],
                    )
                ]
            sliced_base = sliced_base.model_copy(
                update={
                    "tracks": [
                        *sliced_base.tracks,
                        KdenliveTrackSpec(
                            name="V2",
                            kind="video",
                            clips=bottom_clips,
                        ),
                    ]
                }
            )

    clean_name = _sanitize_name(short_name)
    short_dir = output / clean_name
    short_dir.mkdir(parents=True, exist_ok=True)
    layout_dados = ensure_project_layout(short_dir)
    base_path = layout_dados.state_dir / f"{clean_name}_base_timeline.json"
    transcript_out = (
        layout_dados.state_dir / f"{clean_name}_edited_transcript.json"
    )
    job_path_out = layout_dados.state_dir / f"{clean_name}_job_state.json"
    kdenlive_path = short_dir / f"{clean_name}.kdenlive"
    write_json_atomic(base_path, sliced_base)
    write_json_atomic(transcript_out, sliced_transcript)

    manifests: dict[str, str] = {}
    completed = ["shorts"]
    if subtitle_path is not None:
        captions_manifest = StageManifest(
            stage="captions",
            base_video=base.source_video,
            assets=[
                AssetEntry(
                    asset_id="short_ass",
                    stage="captions",
                    kind="subtitle",
                    path=str(subtitle_path),
                    start_sec=0.0,
                    end_sec=short_duration,
                    duration_sec=short_duration,
                    z_hint=40,
                    provider="vf-shorts",
                )
            ],
            kdenlive_path=str(kdenlive_path.resolve()),
            created_at_utc=datetime.now(UTC).isoformat(),
        )
        captions_path = layout_dados.manifests_dir / "captions.json"
        write_json_atomic(captions_path, captions_manifest)
        manifests["captions"] = str(captions_path.resolve())
        completed.append("captions")

    aligned_words_path = _propagate_aligned_words(
        original_job,
        original_job_dir,
        layout_dados.state_dir,
        float(start_sec),
        float(end_sec),
    )
    envelope_path = _slice_audio_envelope(
        original_job,
        original_job_dir,
        float(start_sec),
        float(end_sec),
        layout_dados.state_dir,
    )
    try:
        _video_fingerprint = compute_video_fingerprint(source_video)
    except Exception:  # noqa: BLE001 - fingerprint is best-effort
        _video_fingerprint = ""
    job = JobState(
        job_id=clean_name,
        project_dir=str(short_dir.resolve()),
        source_video=str(source_video.resolve()),
        base_video="",
        base_timeline_path=str(base_path.resolve()),
        edited_transcript_path=str(transcript_out.resolve()),
        cut_aligned_words_path=aligned_words_path,
        channel_profile=(
            str(original_job.channel_profile or "")
            if original_job is not None
            else ""
        ),
        hide_v1=layout == "faceless_broll"
        or bool(
            original_job is not None and original_job.hide_v1
        ),
        audio_envelope_path=envelope_path,
        layout_version=2,
        video_fingerprint=_video_fingerprint,
        completed_stages=completed,
        manifests=manifests,
    )
    write_json_atomic(job_path_out, job)
    upload_md_path = _write_shorts_upload_md(
        layout_dados.relatorios_dir,
        short_name=clean_name,
        layout=layout,
        start_sec=float(start_sec),
        end_sec=float(end_sec),
        duration_sec=short_duration,
        transcript=sliced_transcript,
    )
    compile_envelope_kdenlive(job_path_out, kdenlive_path)
    qa_sheet_path_str = ""
    if generate_qa_sheet:
        qa_payload = generate_qa_contact_sheet(
            kdenlive_path,
            short_dir,
            timestamps_sec=[
                0.2 * short_duration,
                0.5 * short_duration,
                0.8 * short_duration,
            ],
            timeout_sec=float(qa_timeout_sec),
            job_state_path=job_path_out,
        )
        if qa_payload.get("ok"):
            qa_sheet_path_str = str(qa_payload.get("qa_sheet_path") or "")
        else:
            short_warnings.append(
                "qa_sheet_failed: "
                + str(qa_payload.get("error_code") or "unknown")
            )
    try:
        record_stage_metric(
            short_dir,
            "shorts",
            time.perf_counter() - _create_started,
            {"layout": layout, "short_name": clean_name},
        )
    except Exception as exc:  # noqa: BLE001 - reported in warnings
        short_warnings.append(
            f"run_metrics_failed: {type(exc).__name__}"
        )
    return ShortCreateResult(
        short_name=clean_name,
        output_dir=str(short_dir.resolve()),
        kdenlive_path=str(kdenlive_path.resolve()),
        job_state_path=str(job_path_out.resolve()),
        base_timeline_path=str(base_path.resolve()),
        edited_transcript_path=str(transcript_out.resolve()),
        layout=layout,
        start_sec=float(start_sec),
        end_sec=float(end_sec),
        duration_sec=short_duration,
        width=int(target_width),
        height=int(target_height),
        face_points=len(points),
        subtitle_ass_path=(
            str(subtitle_path) if subtitle_path is not None else ""
        ),
        tracking_method=tracking_method,
        speaker_cx_median=speaker_cx_median,
        qa_sheet_path=qa_sheet_path_str,
        upload_md_path=str(upload_md_path.resolve()),
        segment_tracking=segment_tracking,
        recommended_caption_size=(
            "media"
            if layout == "screen_speaker_split"
            else "grande"
        ),
        recommended_caption_position="lower_third",
        bottom_media_repeat_factor=bottom_media_repeat_factor,
        warnings=short_warnings,
    )


def render_short_kdenlive(
    kdenlive_path: Path,
    output_mp4_path: Path | None = None,
    *,
    mode: Literal["preview", "final"] = "final",
    use_nvenc: bool = True,
    auto_suffix_if_locked: bool = True,
) -> MeltRenderResult:
    """Render a Short .kdenlive to MP4 explicitly through melt."""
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
    canonical_final_kdenlive_path,
    compile_envelope_kdenlive,
    stage_kdenlive_path,
    upsert_stage_manifest,
)
from vf_core.ffmpeg import find_ffmpeg, probe_media, run_ffmpeg_safe
from vf_core.kdenlive import KdenliveProfile
from vf_core.mcp_common import resolve_job_profile
from vf_core.melt import MeltRenderResult, render_kdenlive_mp4
from vf_core.review import build_review_html
from vf_core.transcript import resolve_transcript
from vf_core.workspace import ensure_project_layout, record_stage_metric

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
    if job_path.parent.resolve() == output_dir.resolve():
        return job_path
    job = read_json_model(job_path, JobState)
    update: dict[str, str] = {}
    for field in (
        "source_video",
        "base_video",
        "base_timeline_path",
        "edited_transcript_path",
    ):
        value = getattr(job, field)
        if value:
            update[field] = str(
                _resolve_path(job_path.parent, value).resolve()
            )
    copied = job.model_copy(update=update)
    target = output_dir / job_path.name
    write_json_atomic(target, copied)
    return target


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


def _project_stem(job: JobState, project_name: str) -> str:
    if project_name:
        name = project_name
        if name.endswith(".kdenlive"):
            name = name[: -len(".kdenlive")]
        return name
    return f"{Path(job.source_video).stem}_audio"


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

    source_stem = Path(job.source_video).stem
    stage_path: Path | None = None
    if project_name:
        stem = _project_stem(job, project_name)
        kdenlive_path = output / f"{stem}.kdenlive"
    else:
        kdenlive_path = canonical_final_kdenlive_path(
            output,
            source_stem,
        )
        stage_path = stage_kdenlive_path(output, source_stem, "audio")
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
            output_name="review_audio.html",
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

## File: vf-motion/src/vf_motion/pipeline.py
```python
"""Kdenlive-first motion pipeline: graphics, 2.5D and text-behind."""

from __future__ import annotations

import hashlib
import json
import shutil
import threading
import time
from collections.abc import Sequence
from datetime import UTC, datetime
from pathlib import Path
from typing import Any, Literal
from uuid import uuid4

from PIL import Image, ImageEnhance, ImageFilter, ImageOps, UnidentifiedImageError
from pydantic import ValidationError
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
    canonical_final_kdenlive_path,
    compile_envelope_kdenlive,
    map_edited_window_to_source,
    stage_kdenlive_path,
    upsert_stage_manifest,
)
from vf_core.ffmpeg import (
    CoreMediaError,
    find_ffmpeg,
    probe_media,
    probe_webm_has_alpha,
    run_ffmpeg_safe,
)
from vf_core.kdenlive import KdenliveProfile
from vf_core.mcp_common import resolve_job_profile
from vf_core.melt import MeltRenderResult, render_kdenlive_mp4
from vf_core.progress import TaskProgress
from vf_core.review import build_review_html
from vf_core.scene_map import SceneMap, load_scene_map
from vf_core.themes import load_brand_theme
from vf_core.transcript import locate_phrase, resolve_transcript
from vf_core.workspace import (
    ensure_project_layout,
    record_stage_metric,
    refresh_downstream_stages,
    write_text_atomic,
)

from .camera_fx import build_camera_fx_keyframes
from .models import (
    MotionApplyResult,
    MotionGraphicSpec,
    MotionPlacement,
)
from .renderer import (
    HtmlBatchRenderJob,
    MotionBrowserSession,
    capture_web_scroll_mp4,
    perspective_preset_corners,
    render_html_alpha_webm,
    render_html_alpha_webm_batch,
    render_html_alpha_webm_isolated,
)
from .subject_matte import (
    SegmentFrameFn,
    detect_face_band_y,
    matte_model_cached,
    render_foreground_alpha_webm_from_segments,
)
from .templates import (
    compute_min_readable_duration,
    render_template,
    resolve_screen_zone,
)

_IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp"}
_VIDEO_EXTENSIONS = {".mp4", ".webm", ".mov", ".m4v"}


def _clean_source_url(value: str) -> str:
    try:
        return validate_source_url(value)
    except ValueError:
        return ""


def _resolve_path(base: Path, raw: str) -> Path:
    path = Path(raw).expanduser()
    return path if path.is_absolute() else base / path


def _frame_at(seconds: float, profile: KdenliveProfile) -> int:
    return max(
        0,
        int(round(seconds * profile.fps_num / profile.fps_den)),
    )


def _unique_id(raw: str, used: set[str]) -> str:
    candidate = raw
    index = 2
    while candidate in used:
        candidate = f"{raw}_{index}"
        index += 1
    used.add(candidate)
    return candidate


def _prepare_job_copy(job_path: Path, output_dir: Path) -> Path:
    if job_path.parent.resolve() == output_dir.resolve():
        return job_path
    job = read_json_model(job_path, JobState)
    update: dict[str, str] = {}
    for field in (
        "source_video",
        "base_video",
        "base_timeline_path",
        "edited_transcript_path",
    ):
        value = getattr(job, field)
        if value:
            update[field] = str(
                _resolve_path(job_path.parent, value).resolve()
            )
    copied = job.model_copy(update=update)
    target = output_dir / job_path.name
    write_json_atomic(target, copied)
    return target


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
        job_id=output_dir.name or "motion",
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


def _project_stem(job: JobState, project_name: str) -> str:
    if project_name:
        name = project_name
        if name.endswith(".kdenlive"):
            name = name[: -len(".kdenlive")]
        return name
    return f"{Path(job.source_video).stem}_motion"


def _resolve_local(raw: str, output: Path) -> Path:
    local = Path(raw).expanduser()
    if not local.is_absolute():
        local = output / local
    if not local.is_file():
        raise FileNotFoundError("motion_asset_missing")
    return local.resolve()


def _image_size(path: Path) -> tuple[int, int]:
    try:
        with Image.open(path) as image:
            image.load()
            return image.size
    except (UnidentifiedImageError, OSError) as exc:
        raise ValueError("invalid_image_asset") from exc


def _render_graphic(
    *,
    template: str,
    params: dict[str, Any],
    duration_sec: float,
    dest: Path,
    profile: KdenliveProfile,
    theme: str = "default",
    theme_path: str = "",
    browser: Any = None,
    bottom_safe_px: int = 72,
) -> tuple[Path, Any]:
    spec = MotionGraphicSpec(
        template=template,  # type: ignore[arg-type]
        params=dict(params),
        duration_sec=duration_sec,
        width=profile.width,
        height=profile.height,
        fps=profile.fps_num,
    )
    html_content = render_template(
        spec.template,
        spec.params,
        width=spec.width,
        height=spec.height,
        duration_sec=spec.duration_sec,
        theme=theme,
        theme_path=theme_path,
        bottom_safe_px=int(bottom_safe_px),
    )
    try:
        return render_html_alpha_webm_isolated(
            html_content,
            dest,
            width=spec.width,
            height=spec.height,
            fps=spec.fps,
            duration_sec=spec.duration_sec,
        )
    except (TimeoutError, CoreMediaError):
        return render_html_alpha_webm(
            html_content,
            dest,
            width=spec.width,
            height=spec.height,
            fps=spec.fps,
            duration_sec=spec.duration_sec,
            browser=browser,
        )


def _effective_screen_zone(placement: MotionPlacement) -> str:
    if placement.screen_zone:
        return str(placement.screen_zone)
    if placement.kind == "graphic":
        return resolve_screen_zone(
            placement.template or "", placement.params
        )
    if placement.kind == "web_scroll":
        return "fullscreen"
    return "center"


def _caption_windows(
    job: JobState,
    job_path: Path,
    output: Path,
) -> list[tuple[float, float]]:
    """Active caption windows from captions_plan.json (best-effort)."""
    candidates = [
        output / "captions_plan.json",
        job_path.parent / "captions_plan.json",
        _resolve_path(job_path.parent, job.project_dir or ".")
        / "captions_plan.json",
    ]
    for candidate in candidates:
        if not candidate.is_file():
            continue
        try:
            payload = json.loads(
                candidate.read_text(encoding="utf-8-sig")
            )
        except (OSError, ValueError):
            continue
        if not isinstance(payload, dict):
            continue
        windows: list[tuple[float, float]] = []
        for key in ("chunks", "selected_moments"):
            items = payload.get(key)
            if not isinstance(items, list):
                continue
            for item in items:
                if not isinstance(item, dict):
                    continue
                try:
                    start = float(item.get("start_sec") or 0.0)
                    end = float(item.get("end_sec") or 0.0)
                except (TypeError, ValueError):
                    continue
                if end > start:
                    windows.append((start, end))
        if windows:
            return windows
    return []


def _opacity_ramp_keyframes(
    duration_frames: int,
    profile: KdenliveProfile,
) -> list[dict[str, Any]]:
    """Soft 0.25 s fade-in/out opacity ramp for polished clips."""
    fps = profile.fps_num / max(1, profile.fps_den)
    total = max(1, int(duration_frames))
    fade = min(
        max(1, int(round(0.25 * fps))),
        max(1, (total - 1) // 2),
    )

    def kf(offset: int, opacity: float) -> dict[str, Any]:
        return {
            "frame_offset": int(offset),
            "x": 0,
            "y": 0,
            "width": int(profile.width),
            "height": int(profile.height),
            "opacity": float(opacity),
            "rotation": 0.0,
        }

    by_offset: dict[int, dict[str, Any]] = {}
    for entry in (
        kf(0, 0.0),
        kf(fade, 1.0),
        kf(max(fade, total - 1 - fade), 1.0),
        kf(total - 1, 0.0),
    ):
        by_offset[int(entry["frame_offset"])] = entry
    return [by_offset[key] for key in sorted(by_offset)]


def _polish_perspective_image(
    source: Path,
    dest: Path,
    *,
    accent_hex: str,
) -> Path:
    """Rounded-corner framed card with soft shadow on transparency."""
    from PIL import ImageDraw, ImageFilter

    with Image.open(source) as image:
        rgba = image.convert("RGBA")
        width, height = rgba.size
        radius = max(8, int(min(width, height) * 0.04))
        mask = Image.new("L", (width, height), 0)
        draw = ImageDraw.Draw(mask)
        draw.rounded_rectangle(
            [0, 0, width - 1, height - 1], radius=radius, fill=255
        )
        rounded = Image.new("RGBA", (width, height), (0, 0, 0, 0))
        rounded.paste(rgba, (0, 0), mask)
        accent = (
            int(accent_hex[1:3], 16),
            int(accent_hex[3:5], 16),
            int(accent_hex[5:7], 16),
            255,
        ) if accent_hex.startswith("#") and len(accent_hex) == 7 else (
            255, 214, 10, 255,
        )
        border_w = max(3, int(min(width, height) * 0.008))
        border_draw = ImageDraw.Draw(rounded)
        border_draw.rounded_rectangle(
            [
                border_w // 2,
                border_w // 2,
                width - 1 - border_w // 2,
                height - 1 - border_w // 2,
            ],
            radius=radius,
            outline=accent,
            width=border_w,
        )
        pad = max(12, int(min(width, height) * 0.03))
        shadow_alpha = mask.point(lambda value: int(value * 0.45))
        shadow = Image.new("RGBA", (width, height), (0, 0, 0, 0))
        shadow.paste(
            Image.new("RGBA", (width, height), (0, 0, 0, 110)),
            (0, 0),
            shadow_alpha,
        )
        shadow = shadow.filter(ImageFilter.GaussianBlur(8))
        canvas = Image.new(
            "RGBA", (width + 2 * pad, height + 2 * pad), (0, 0, 0, 0)
        )
        canvas.paste(shadow, (pad + 10, pad + 14), shadow)
        canvas.paste(rounded, (pad, pad), rounded)
    dest.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(dest, format="PNG")
    return dest

def _webm_cache_digest(
    placement: MotionPlacement,
    *,
    duration_sec: float,
    bottom_safe_px: int,
    profile: KdenliveProfile,
) -> str:
    """Short SHA-256 digest of everything determining the render."""
    theme = load_brand_theme(
        placement.theme or "default",
        theme_path=placement.theme_path or None,
    )
    payload = {
        "template": placement.template,
        "params": json.dumps(
            placement.params,
            sort_keys=True,
            ensure_ascii=False,
            default=str,
        ),
        "duration_sec": round(float(duration_sec), 3),
        "theme": theme.model_dump(mode="json"),
        "bottom_safe_px": int(bottom_safe_px),
        "width": int(profile.width),
        "height": int(profile.height),
        "fps_num": int(profile.fps_num),
        "fps_den": int(profile.fps_den),
    }
    raw = json.dumps(
        payload, sort_keys=True, ensure_ascii=False, default=str
    ).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()[:16]


def _webm_cache_hit(
    assets_dir: Path,
    uid: str,
    digest: str,
) -> bool:
    dest = assets_dir / f"{uid}.webm"
    hash_path = assets_dir / f".{uid}.hash"
    if not dest.is_file() or not hash_path.is_file():
        return False
    try:
        if hash_path.read_text(encoding="utf-8").strip() != digest:
            return False
    except OSError:
        return False
    return probe_webm_has_alpha(dest)


def _html_render_jobs(
    resolved: Sequence[tuple[MotionPlacement, Path | None]],
    uids: Sequence[str],
    assets_dir: Path,
    bottom_safe_by_index: dict[int, int] | None = None,
    cached_indices: frozenset[int] = frozenset(),
) -> list[dict[str, Any]]:
    """Independent HTML renders (graphic + text_behind signs)."""
    jobs: list[dict[str, Any]] = []
    for index, ((placement, _local), uid) in enumerate(
        zip(resolved, uids, strict=True)
    ):
        window = float(placement.end_sec - placement.start_sec)
        if placement.kind == "graphic":
            if _local is not None or index in cached_indices:
                continue
            assert placement.template is not None
            jobs.append(
                {
                    "index": index,
                    "template": placement.template,
                    "params": dict(placement.params),
                    "duration_sec": (
                        float(placement.duration_sec)
                        if (placement.duration_sec or 0) > 0
                        else window
                    ),
                    "dest": assets_dir / f"{uid}.webm",
                    "theme": placement.theme,
                    "theme_path": placement.theme_path,
                    "bottom_safe_px": (bottom_safe_by_index or {}).get(
                        index, 72
                    ),
                }
            )
        elif placement.kind == "text_behind":
            jobs.append(
                {
                    "index": index,
                    "template": "kinetic_title",
                    "params": {
                        "title": placement.text,
                        "subtitle": placement.subtitle,
                        "accent_color": placement.accent_color,
                    },
                    "duration_sec": window,
                    "dest": assets_dir / f"{uid}_sign.webm",
                    "theme": placement.theme,
                    "theme_path": placement.theme_path,
                    "bottom_safe_px": (bottom_safe_by_index or {}).get(
                        index, 72
                    ),
                }
            )
    return jobs

def _video_entry_meta(
    probe: Any,
    profile: KdenliveProfile,
) -> dict[str, Any]:
    frames = probe.total_frames or max(
        1,
        int(round(float(probe.duration_sec) * profile.fps_num / profile.fps_den)),
    )
    return {
        "asset_duration_frames": int(frames),
        "width": int(probe.width),
        "height": int(probe.height),
        "fps_num": int(probe.fps_num or profile.fps_num),
        "fps_den": int(probe.fps_den or profile.fps_den),
        "sample_rate": int(probe.sample_rate or 48000),
        "channels": int(probe.channels or 0),
        "video_index": max(0, int(probe.video_stream_index)),
        "audio_index": (
            max(0, int(probe.audio_stream_index))
            if probe.has_audio
            else -1
        ),
        "file_size": int(probe.file_size),
    }


def _aspect_diverges(
    source_width: int,
    source_height: int,
    profile: KdenliveProfile,
) -> bool:
    if source_width <= 0 or source_height <= 0 or profile.height <= 0:
        return False
    src_ar = source_width / source_height
    canvas_ar = profile.width / profile.height
    return abs(src_ar / canvas_ar - 1.0) > 0.22


def _prepare_blur_bg_image(
    source: Path,
    dest: Path,
    profile: KdenliveProfile,
) -> Path:
    target_size = (int(profile.width), int(profile.height))
    dest.parent.mkdir(parents=True, exist_ok=True)
    temporary = dest.with_name(f"{dest.stem}.tmp.{uuid4().hex}.png")
    try:
        with Image.open(source) as image:
            rgb = ImageOps.exif_transpose(image).convert("RGB")
            background = ImageOps.fit(
                rgb, target_size, method=Image.LANCZOS
            )
            background = background.filter(ImageFilter.GaussianBlur(24))
            background = ImageEnhance.Brightness(background).enhance(0.65)
            foreground = ImageOps.contain(
                rgb, target_size, method=Image.LANCZOS
            )
            canvas = background.copy()
            offset = (
                (target_size[0] - foreground.width) // 2,
                (target_size[1] - foreground.height) // 2,
            )
            canvas.paste(foreground, offset)
        canvas.save(temporary, format="PNG")
        temporary.replace(dest)
    finally:
        temporary.unlink(missing_ok=True)
    return dest.resolve()


def _prepare_blur_bg_video(
    source: Path,
    dest: Path,
    *,
    profile: KdenliveProfile,
    probe: Any,
    start_sec: float,
    duration_sec: float,
) -> Path:
    dest.parent.mkdir(parents=True, exist_ok=True)
    temporary = dest.with_name(f"{dest.stem}.tmp.{uuid4().hex}{dest.suffix}")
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
    if float(probe.duration_sec) < float(start_sec) + float(duration_sec):
        args += ["-stream_loop", "-1"]
    args += [
        "-ss",
        f"{max(0.0, float(start_sec)):.6f}",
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
            stage="motion_perspective_blur_bg",
        )
        temporary.replace(dest)
    finally:
        temporary.unlink(missing_ok=True)
    return dest.resolve()


def _load_broll_catalogs(
    bases: list[Path],
) -> tuple[dict[str, dict[str, Any]], bool]:
    """Index ``broll_catalog.json`` entries by resolved local path."""
    by_path: dict[str, dict[str, Any]] = {}
    loaded_any = False
    seen: set[str] = set()
    for base in bases:
        base_path = Path(base)
        if str(base_path) in seen:
            continue
        seen.add(str(base_path))
        catalog_path = base_path / "broll_catalog.json"
        if not catalog_path.is_file():
            continue
        try:
            payload = json.loads(
                catalog_path.read_text(encoding="utf-8-sig")
            )
        except (OSError, ValueError, json.JSONDecodeError):
            continue
        if not isinstance(payload, dict):
            continue
        loaded_any = True
        for entry in payload.values():
            if not isinstance(entry, dict):
                continue
            local = str(entry.get("local_path") or "")
            if not local:
                continue
            local_path = Path(local).expanduser()
            if not local_path.is_absolute():
                local_path = base_path / local_path
            by_path.setdefault(str(local_path.resolve()), entry)
    return by_path, loaded_any


_ASSET_ID_PREFIXES: dict[str, str] = {
    "graphic": "g",
    "perspective_25d": "persp",
    "text_behind": "tb",
    "web_scroll": "ws",
    "camera_fx": "fx",
}
_V3_KINDS = {"graphic", "perspective_25d", "web_scroll", "text_behind"}



_OVERLAY_KINDS = {"graphic", "perspective_25d", "text_behind"}


def _resolve_overlay_overlaps(
    placements: list[MotionPlacement],
    edited_duration: float,
) -> tuple[list[tuple[int, MotionPlacement]], list[int], list[str]]:
    """Guarantee zero overlap (+0.30 s gap) between motion overlays.

    Approved graphic/perspective/text_behind placements are
    processed in applied-start order: on collision the previous
    end is trimmed when its readable minimum still fits,
    otherwise the current start shifts past it (dropped when
    nothing fits before the video end).
    """
    warnings: list[str] = []
    dropped: list[int] = []
    approved_overlays = sorted(
        (
            (index, placement)
            for index, placement in enumerate(placements)
            if placement.approved and placement.kind in _OVERLAY_KINDS
        ),
        key=lambda pair: (float(pair[1].start_sec), pair[0]),
    )
    kept: list[tuple[int, MotionPlacement]] = []
    for index, placement in approved_overlays:
        if not kept:
            kept.append((index, placement))
            continue
        prev_index, prev = kept[-1]
        if float(placement.start_sec) >= float(prev.end_sec) + 0.30 - 1e-9:
            kept.append((index, placement))
            continue
        trimmed_end = float(placement.start_sec) - 0.30
        if (
            prev.kind == "graphic"
            and prev.template is not None
            and prev.enforce_reading_time
        ):
            min_required = compute_min_readable_duration(
                prev.template, prev.params
            )
        else:
            min_required = 1.0
        if trimmed_end - float(prev.start_sec) >= min_required:
            update: dict[str, Any] = {
                "end_sec": round(float(trimmed_end), 6)
            }
            if (prev.duration_sec or 0) > 0:
                update["duration_sec"] = round(
                    float(trimmed_end) - float(prev.start_sec), 6
                )
            kept[-1] = (
                prev_index,
                prev.model_copy(update=update),
            )
            kept.append((index, placement))
            continue
        shifted_start = float(prev.end_sec) + 0.30
        if shifted_start >= float(edited_duration):
            dropped.append(index)
            warnings.append(
                f"motion_overlay_dropped:{placement.asset_id or index}"
            )
            continue
        new_end = min(float(placement.end_sec), float(edited_duration))
        if new_end - shifted_start < 0.5:
            dropped.append(index)
            warnings.append(
                f"motion_overlay_dropped:{placement.asset_id or index}"
            )
            continue
        kept.append(
            (
                index,
                placement.model_copy(
                    update={
                        "start_sec": round(float(shifted_start), 6),
                        "end_sec": round(float(new_end), 6),
                    }
                ),
            )
        )
    paired: list[tuple[int, MotionPlacement]] = []
    kept_by_index = dict(kept)
    for index, placement in enumerate(placements):
        if index in kept_by_index:
            paired.append((index, kept_by_index[index]))
        elif index in dropped:
            continue
        else:
            paired.append((index, placement))
    paired.sort(
        key=lambda pair: (float(pair[1].start_sec), pair[0])
    )
    return paired, dropped, warnings


def _scene_segment_at(
    scene_map: SceneMap | None,
    at_sec: float,
) -> Any | None:
    if scene_map is None:
        return None
    for segment in scene_map.segments:
        if segment.start_sec <= at_sec < segment.end_sec:
            return segment
    return None


def _normalize_placements(
    parsed: list[MotionPlacement],
    transcript: EditedTranscript,
    edited_duration: float,
    *,
    profile_theme: str = "",
    scene_map: SceneMap | None = None,
) -> tuple[list[MotionPlacement], list[str]]:
    """Derive ids, align ``anchor_text`` and enforce reading time."""
    warnings: list[str] = []
    counters: dict[str, int] = {}
    staged: list[MotionPlacement] = []
    for placement in parsed:
        update: dict[str, Any] = {}
        if not placement.asset_id.strip():
            prefix = _ASSET_ID_PREFIXES.get(placement.kind, "m")
            counters[placement.kind] = counters.get(placement.kind, 0) + 1
            update["asset_id"] = f"{prefix}{counters[placement.kind]:02d}"
        if (
            profile_theme
            and placement.theme in ("", "default")
            and not placement.theme_path
        ):
            update["theme"] = profile_theme
        if placement.anchor_text.strip():
            matches = locate_phrase(
                transcript,
                placement.anchor_text,
                near_sec=float(placement.start_sec) or None,
                window_sec=(
                    25.0 if float(placement.start_sec) > 0 else None
                ),
            )
            if not matches:
                warnings.append("motion_anchor_text_not_found")
            else:
                aligned = float(matches[0].start_sec)
                duration = float(
                    placement.end_sec - placement.start_sec
                )
                if duration <= 0:
                    duration = float(placement.duration_sec or 0.0)
                if (
                    duration <= 0
                    and placement.kind == "graphic"
                    and placement.template is not None
                ):
                    duration = compute_min_readable_duration(
                        placement.template, placement.params
                    )
                if duration <= 0:
                    duration = 3.5
                new_end = min(edited_duration, aligned + duration)
                if new_end > aligned:
                    update["start_sec"] = round(float(aligned), 6)
                    update["end_sec"] = round(float(new_end), 6)
        if (
            placement.kind == "graphic"
            and placement.template in ("callout_box", "bullet_checklist")
            and "position" not in (placement.params or {})
        ):
            start_for_side = float(
                update.get("start_sec", placement.start_sec)
            )
            segment = _scene_segment_at(scene_map, start_for_side)
            if segment is not None and segment.has_face:
                if segment.cx < 0.45:
                    side = "right"
                elif segment.cx > 0.55:
                    side = "left"
                else:
                    side = ""
                if side:
                    params = dict(placement.params or {})
                    params["position"] = (
                        f"top_{side}"
                        if placement.template == "callout_box"
                        else side
                    )
                    update["params"] = params
        staged.append(
            placement.model_copy(update=update) if update else placement
        )
    v3_starts = sorted(
        float(item.start_sec) for item in staged if item.kind in _V3_KINDS
    )
    normalized: list[MotionPlacement] = []
    for placement in staged:
        if (
            placement.kind == "graphic"
            and placement.template is not None
            and placement.enforce_reading_time
        ):
            minimum = compute_min_readable_duration(
                placement.template, placement.params
            )
            current = float(placement.end_sec - placement.start_sec)
            if current < minimum:
                limit = float(edited_duration)
                following = [
                    start for start in v3_starts
                    if start > float(placement.start_sec) + 1e-9
                ]
                if following:
                    limit = min(limit, following[0] - 0.15)
                new_end = min(
                    float(placement.start_sec) + minimum, limit
                )
                if new_end > float(placement.end_sec):
                    new_duration = new_end - float(placement.start_sec)
                    ext: dict[str, Any] = {
                        "end_sec": round(float(new_end), 6),
                    }
                    if (placement.duration_sec or 0) < new_duration:
                        ext["duration_sec"] = round(float(new_duration), 6)
                    placement = placement.model_copy(update=ext)
        normalized.append(placement)
    return normalized, warnings


def _motion_result_path(output: Path) -> Path:
    """Result JSON path honoring the clean ``_dados/`` layout."""
    state_candidate = (
        Path(output) / "_dados" / "state" / "motion_apply_result.json"
    )
    legacy_candidate = Path(output) / "motion_apply_result.json"
    if state_candidate.is_file():
        return state_candidate
    if legacy_candidate.is_file():
        return legacy_candidate
    if (Path(output) / "_dados").is_dir():
        return state_candidate
    return legacy_candidate


def apply_motion_project(
    *,
    output_dir: Path,
    items: Sequence[MotionPlacement | dict[str, Any]],
    job_state_path: Path | None = None,
    video_path: Path | None = None,
    transcript_path: Path | None = None,
    generate_review_html: bool = True,
    project_name: str = "",
    matte_segment_fn: SegmentFrameFn | None = None,
    fallback_on_matte_error: bool = False,
    matte_timeout_sec: float | None = None,
    allow_matte_download: bool = False,
    background: bool = False,
    per_item_timeout_sec: float = 120.0,
    cancel_event: threading.Event | None = None,
) -> MotionApplyResult:
    """Apply motion graphics to a cumulative Kdenlive envelope."""
    configure_clean_cli()
    if job_state_path is None and video_path is None:
        raise ValueError("missing_motion_input")
    parsed = [
        item
        if isinstance(item, MotionPlacement)
        else MotionPlacement.model_validate(item)
        for item in items
    ]
    if not parsed:
        raise ValueError("empty_motion_items")
    output = Path(output_dir)
    resolved: list[tuple[MotionPlacement, Path | None]] = []
    for placement in parsed:
        local: Path | None = None
        if placement.kind == "perspective_25d":
            if not placement.local_path:
                raise FileNotFoundError("motion_asset_missing")
            local = _resolve_local(placement.local_path, output)
        elif placement.kind == "graphic" and placement.local_path.casefold().endswith(".webm"):
            local = _resolve_local(placement.local_path, output)
        resolved.append((placement, local))
    output.mkdir(parents=True, exist_ok=True)
    if background:
        _job_id = start_motion_apply_job(
            output_dir=output,
            items=items,
            job_state_path=job_state_path,
            video_path=video_path,
            transcript_path=transcript_path,
            generate_review_html=generate_review_html,
            project_name=project_name,
            matte_segment_fn=matte_segment_fn,
            fallback_on_matte_error=fallback_on_matte_error,
            matte_timeout_sec=matte_timeout_sec,
            allow_matte_download=allow_matte_download,
            per_item_timeout_sec=per_item_timeout_sec,
        )
        return MotionApplyResult(
            output_dir=str(output.resolve()),
            result_json_path=str(
                _motion_result_path(output).resolve()
            ),
            placement_count=len(parsed),
            status="running",
        )

    transcript: EditedTranscript
    if job_state_path is not None:
        job_path = _prepare_job_copy(Path(job_state_path), output)
        job = read_json_model(job_path, JobState)
        transcript = _load_transcript(
            job,
            job_path,
            Path(transcript_path) if transcript_path else None,
        )
        source_video = _resolve_path(job_path.parent, job.source_video)
    else:
        video = Path(str(video_path)).expanduser().resolve()
        job, job_path, transcript = _standalone_job(
            output,
            video,
            Path(transcript_path) if transcript_path else None,
        )
        source_video = video
    _ = transcript
    base = _load_base_timeline(job, job_path)
    profile = base.profile
    edited_duration = float(base.edited_duration_sec)
    if edited_duration <= 0:
        edited_duration = float(transcript.edited_duration_sec)
    _profile = resolve_job_profile(job)
    _scene_map = load_scene_map(job)
    parsed, _anchor_warnings = _normalize_placements(
        parsed,
        transcript,
        edited_duration,
        profile_theme=_profile.theme,
        scene_map=_scene_map,
    )
    if not _profile.motion_graphics_enabled:
        before = len(parsed)
        parsed = [item for item in parsed if item.kind != "graphic"]
        if len(parsed) < before:
            _anchor_warnings.append(
                "motion_graphics_disabled_by_profile"
            )
    if not _profile.camera_fx_enabled:
        before = len(parsed)
        parsed = [
            item for item in parsed if item.kind != "camera_fx"
        ]
        if len(parsed) < before:
            _anchor_warnings.append(
                "motion_camera_fx_disabled_by_profile"
            )
    _planned_starts = [float(p.start_sec) for p in parsed]
    _paired_overlays, _dropped_overlay_idx, _overlay_warnings = (
        _resolve_overlay_overlaps(parsed, edited_duration)
    )
    _dropped_placements = [
        (idx, parsed[idx]) for idx in _dropped_overlay_idx
    ]
    parsed = [placement for _idx, placement in _paired_overlays]
    _planned_by_position = [
        _planned_starts[idx] for idx, _placement in _paired_overlays
    ]
    resolved = []
    for placement in parsed:
        local = None
        if placement.kind == "perspective_25d":
            if not placement.local_path:
                raise FileNotFoundError("motion_asset_missing")
            local = _resolve_local(placement.local_path, output)
        elif placement.kind == "graphic" and placement.local_path.casefold().endswith(".webm"):
            local = _resolve_local(placement.local_path, output)
        resolved.append((placement, local))
    for placement in parsed:
        if (
            placement.start_sec >= edited_duration
            or placement.end_sec > edited_duration + 1e-6
        ):
            raise ValueError("motion_out_of_bounds")

    _layout2_motion = int(getattr(job, "layout_version", 1) or 1) >= 2
    _layout_motion = (
        ensure_project_layout(output) if _layout2_motion else None
    )
    assets_dir = (
        _layout_motion.motion_dir
        if _layout_motion is not None
        else output / "assets" / "motion"
    )
    assets_dir.mkdir(parents=True, exist_ok=True)
    entries: list[AssetEntry] = []
    review_items: list[ReviewItem] = []
    used_ids: set[str] = set()
    warnings: list[str] = [
        *_anchor_warnings,
        *_overlay_warnings,
    ]
    camera_fx_items: list[dict[str, Any]] = []
    catalog_by_path, catalog_loaded = _load_broll_catalogs(
        [output, job_path.parent]
    )
    if not catalog_loaded and any(
        item.kind == "perspective_25d" for item in parsed
    ):
        warnings.append("catalog_lookup_skipped")
    progress = TaskProgress(output, "motion_apply", len(parsed))
    progress.update(0, "motion_apply_start")
    uids = [
        _unique_id(placement.asset_id, used_ids)
        for placement, _local in resolved
    ]
    result_path = _motion_result_path(output)
    items_status: list[dict[str, Any]] = []

    snapshot_lock = threading.Lock()
    current_uid = ""
    current_kind = ""
    _apply_job_id = uuid4().hex
    _apply_started = time.monotonic()
    _batch_progress: dict[str, Any] = {"done": 0, "active": False}

    def _write_result_snapshot(status: str) -> None:
        with snapshot_lock:
            _write_result_snapshot_locked(status)

    def _write_result_snapshot_locked(status: str) -> None:
        completed = len(items_status) + (
            int(_batch_progress["done"])
            if _batch_progress["active"]
            else 0
        )
        total = len(parsed)
        elapsed = max(0.0, time.monotonic() - _apply_started)
        eta: float | None = None
        if completed > 0 and total > completed:
            eta = elapsed / completed * (total - completed)
        elif total > 0 and completed >= total:
            eta = 0.0
        write_json_atomic(
            result_path,
            {
                "ok": status == "completed",
                "job_id": _apply_job_id,
                "status": status,
                "output_dir": str(output.resolve()),
                "result_json_path": str(result_path.resolve()),
                "result_path": str(result_path.resolve()),
                "placement_count": len(parsed),
                "approved_count": sum(
                    1 for item in parsed if item.approved
                ),
                "items_total": total,
                "items_completed": completed,
                "current_item": current_uid or "",
                "elapsed_sec": round(elapsed, 3),
                "eta_sec": (
                    round(float(eta), 3) if eta is not None else None
                ),
                "items_status": list(items_status),
                "warnings": list(warnings),
                "assets": [str(entry.path) for entry in entries],
            },
        )

    _write_result_snapshot("running")

    browser_session: MotionBrowserSession | None = None
    shared_browser = None
    if cancel_event is None:
        cancel_event = threading.Event()
    rendered_probes: dict[int, Any] = {}
    render_errors: dict[int, BaseException] = {}
    try:
        caption_windows = _caption_windows(job, job_path, output)
        bottom_safe_by_index: dict[int, int] = {}
        caption_collisions_avoided = 0
        for _idx, (_placement, _local) in enumerate(resolved):
            if _placement.kind != "graphic":
                continue
            if _local is not None:
                continue
            if _effective_screen_zone(_placement) != "bottom":
                continue
            if any(
                float(_placement.start_sec) < c_end
                and float(_placement.end_sec) > c_start
                for c_start, c_end in caption_windows
            ):
                bottom_safe_by_index[_idx] = 210
                caption_collisions_avoided += 1
        webm_digests: dict[int, str] = {}
        cached_indices: set[int] = set()
        for _idx, (_placement, _local) in enumerate(resolved):
            if _placement.kind != "graphic" or _local is not None:
                continue
            if _placement.template is None:
                continue
            _window = float(_placement.end_sec - _placement.start_sec)
            _render_duration = (
                float(_placement.duration_sec)
                if (_placement.duration_sec or 0) > 0
                else _window
            )
            _digest = _webm_cache_digest(
                _placement,
                duration_sec=_render_duration,
                bottom_safe_px=bottom_safe_by_index.get(_idx, 72),
                profile=profile,
            )
            webm_digests[_idx] = _digest
            if _webm_cache_hit(assets_dir, uids[_idx], _digest):
                cached_indices.add(_idx)
        html_jobs = _html_render_jobs(
            resolved,
            uids,
            assets_dir,
            bottom_safe_by_index,
            cached_indices=frozenset(cached_indices),
        )
        if html_jobs:
            if browser_session is None:
                browser_session = MotionBrowserSession()
                browser_session.__enter__()
                shared_browser = browser_session.browser
            batch_jobs: list[HtmlBatchRenderJob] = []
            for _job in html_jobs:
                _spec = MotionGraphicSpec(
                    template=_job["template"],
                    params=dict(_job["params"]),
                    duration_sec=float(_job["duration_sec"]),
                    width=profile.width,
                    height=profile.height,
                    fps=profile.fps_num,
                )
                _html = render_template(
                    _spec.template,
                    _spec.params,
                    width=_spec.width,
                    height=_spec.height,
                    duration_sec=_spec.duration_sec,
                    theme=_job["theme"],
                    theme_path=_job["theme_path"],
                    bottom_safe_px=int(
                        _job.get("bottom_safe_px", 72)
                    ),
                )
                batch_jobs.append(
                    HtmlBatchRenderJob(
                        html_content=_html,
                        output_webm=_job["dest"],
                        asset_id=str(_job["index"]),
                        width=int(profile.width),
                        height=int(profile.height),
                        fps=int(profile.fps_num),
                        duration_sec=float(_job["duration_sec"]),
                    )
                )

            def _on_batch_event(event: dict[str, Any]) -> None:
                nonlocal current_uid
                if event.get("type") == "item_started":
                    try:
                        current_uid = uids[int(event["asset_id"])]
                    except (KeyError, IndexError, TypeError, ValueError):
                        current_uid = str(event.get("asset_id") or "")
                elif event.get("type") == "item_done":
                    _batch_progress["done"] = (
                        int(_batch_progress["done"]) + 1
                    )
                _write_result_snapshot("running")

            _batch_progress["active"] = True
            try:
                _probes, _errors = render_html_alpha_webm_batch(
                    batch_jobs,
                    per_item_timeout_sec=float(per_item_timeout_sec),
                    cancel_event=cancel_event,
                    progress_callback=_on_batch_event,
                    browser=browser_session,
                )
            finally:
                _batch_progress["active"] = False
            for _key, _probe in _probes.items():
                rendered_probes[int(_key)] = _probe
            for _key, _exc in _errors.items():
                render_errors[int(_key)] = _exc
        for _drop_idx, _drop_placement in _dropped_placements:
            items_status.append(
                {
                    "asset_id": _drop_placement.asset_id
                    or f"overlay_{_drop_idx}",
                    "kind": _drop_placement.kind,
                    "status": "dropped_overlap",
                    "planned_start_sec": round(
                        float(_planned_starts[_drop_idx]), 6
                    ),
                    "applied_start_sec": round(
                        float(_planned_starts[_drop_idx]), 6
                    ),
                    "anchor_shift_sec": 0.0,
                    "has_alpha": False,
                    "cached": False,
                }
            )
        for item_index, (placement, local) in enumerate(resolved):
            if cancel_event.is_set():
                _write_result_snapshot("cancelled")
                return MotionApplyResult(
                    output_dir=str(output.resolve()),
                    result_json_path=str(result_path.resolve()),
                    placement_count=len(parsed),
                    approved_count=sum(
                        1 for item in parsed if item.approved
                    ),
                    warnings=list(warnings),
                    status="cancelled",
                    items_status=list(items_status),
                )
            progress.update(
                item_index,
                f"{placement.kind}: {placement.asset_id}",
            )
            current_kind = placement.kind
            uid = uids[item_index]
            current_uid = uid
            item_has_alpha = False
            duration = float(placement.end_sec - placement.start_sec)
            if placement.kind == "graphic":
                dest = assets_dir / f"{uid}.webm"
                pre_rendered = local is not None
                pre_rendered_alpha = False
                if pre_rendered:
                    assert local is not None
                    if local.suffix.casefold() != ".webm":
                        raise ValueError("motion_webm_missing_alpha")
                    if not probe_webm_has_alpha(local):
                        raise ValueError("motion_webm_missing_alpha")
                    pre_rendered_alpha = True
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    if local.resolve() != dest.resolve():
                        shutil.copyfile(local, dest)
                    try:
                        probe = probe_media(dest)
                    except CoreMediaError as exc:
                        raise ValueError("invalid_motion_webm") from exc
                else:
                    assert placement.template is not None
                    render_duration = (
                        float(placement.duration_sec)
                        if (placement.duration_sec or 0) > 0
                        else duration
                    )
                    if item_index in cached_indices:
                        try:
                            probe = probe_media(dest)
                        except CoreMediaError as exc:
                            raise ValueError(
                                "invalid_motion_webm"
                            ) from exc
                    else:
                        if item_index in render_errors:
                            raise render_errors[item_index]
                        if item_index in rendered_probes:
                            probe = rendered_probes[item_index]
                        else:
                            probe = _render_graphic(
                                template=placement.template,
                                params=placement.params,
                                duration_sec=render_duration,
                                dest=dest,
                                profile=profile,
                                theme=placement.theme,
                                theme_path=placement.theme_path,
                                browser=shared_browser,
                                bottom_safe_px=bottom_safe_by_index.get(
                                    item_index, 72
                                ),
                            )
                        _digest = webm_digests.get(item_index)
                        if _digest:
                            write_text_atomic(
                                assets_dir / f".{uid}.hash",
                                _digest + "\n",
                            )
                    item_has_alpha = bool(
                        pre_rendered_alpha
                        or probe_webm_has_alpha(dest)
                    )
                entries.append(
                    AssetEntry(
                        asset_id=uid,
                        stage="motion",
                        kind="video",
                        path=str(dest.resolve()),
                        start_sec=float(placement.start_sec),
                        end_sec=float(placement.end_sec),
                        duration_sec=duration,
                        z_hint=20,
                        provider=placement.provider,
                        creator=placement.creator,
                        license=placement.license,
                        license_version=placement.license_version,
                        source_url=_clean_source_url(placement.source_url),
                        approved=placement.approved,
                        screen_zone=_effective_screen_zone(placement),
                        meta={
                            **_video_entry_meta(probe, profile),
                            "has_alpha": (
                                True if pre_rendered_alpha else item_has_alpha
                            ),
                            "template": placement.template,
                            "pre_rendered_webm": pre_rendered,
                            "cached": item_index in cached_indices,
                            "allow_broll_overlap": bool(
                                placement.allow_broll_overlap
                            ),
                            **(
                                {"caption_collision_avoided": True}
                                if item_index in bottom_safe_by_index
                                else {}
                            ),
                        },
                    )
                )
                review_items.append(
                    ReviewItem(
                        asset_id=uid,
                        kind="video",
                        local_path=str(dest.resolve()),
                        start_sec=float(placement.start_sec),
                        end_sec=float(placement.end_sec),
                        spoken_context="",
                        title=placement.title
                        or (
                            f"{placement.template}:{uid}"
                            if placement.template
                            else uid
                        ),
                        note=(
                            "graphic pre_rendered_webm"
                            if pre_rendered
                            else f"graphic template={placement.template}"
                        ),
                        creator=placement.creator,
                        license=placement.license,
                        license_version=placement.license_version,
                        provider=placement.provider,
                        source_url=_clean_source_url(placement.source_url),
                    )
                )
            elif placement.kind == "perspective_25d":
                assert local is not None
                corners = (
                    placement.corners
                    if placement.corners is not None
                    else perspective_preset_corners(
                        placement.preset or "tilt_left"
                    )
                )
                catalog_entry = catalog_by_path.get(str(local.resolve()))
                eff_creator = placement.creator
                eff_license = placement.license
                eff_license_version = placement.license_version
                eff_provider = placement.provider
                eff_source_url = placement.source_url
                if catalog_entry is not None:
                    eff_creator = eff_creator or str(
                        catalog_entry.get("creator") or ""
                    )
                    if eff_license in {"", "local_curated", "unknown"}:
                        eff_license = str(
                            catalog_entry.get("license") or eff_license
                        )
                    eff_license_version = eff_license_version or str(
                        catalog_entry.get("license_version") or ""
                    )
                    if eff_provider == "local":
                        eff_provider = str(
                            catalog_entry.get("provider") or eff_provider
                        )
                    eff_source_url = eff_source_url or str(
                        catalog_entry.get("source_url") or ""
                    )
                suffix = local.suffix.lower()
                asset_path = local
                blur_bg = False
                if suffix in _IMAGE_EXTENSIONS:
                    width, height = _image_size(local)
                    if _aspect_diverges(width, height, profile):
                        asset_path = _prepare_blur_bg_image(
                            local,
                            assets_dir / f"{uid}_blur.png",
                            profile,
                        )
                        width, height = _image_size(asset_path)
                        blur_bg = True
                    kind: Literal["image", "video"] = "image"
                    if placement.polish:
                        _accent = load_brand_theme(
                            placement.theme or "default",
                            theme_path=placement.theme_path or None,
                        ).accent_color
                        asset_path = _polish_perspective_image(
                            asset_path,
                            assets_dir / f"{uid}_polished.png",
                            accent_hex=_accent,
                        )
                        width, height = _image_size(asset_path)
                    meta: dict[str, Any] = {
                        "width": width,
                        "height": height,
                        "asset_duration_frames": _frame_at(
                            duration, profile
                        ),
                        "corners": corners.model_dump(mode="json"),
                        "blur_bg": blur_bg,
                        "transform_keyframes": (
                            _opacity_ramp_keyframes(
                                _frame_at(duration, profile), profile
                            )
                            if placement.polish
                            else []
                        ),
                        "polished": bool(placement.polish),
                    }
                    review_kind: Literal["video", "image"] = "image"
                    item_has_alpha = bool(placement.polish)
                elif suffix in _VIDEO_EXTENSIONS:
                    kind = "video"
                    review_kind = "video"
                    item_has_alpha = bool(
                        suffix == ".webm"
                        and probe_webm_has_alpha(local)
                    )
                    try:
                        probe = probe_media(local)
                    except CoreMediaError as exc:
                        raise ValueError("invalid_motion_video") from exc
                    if not probe.has_video:
                        raise ValueError("invalid_motion_video")
                    source_in_frame = _frame_at(
                        max(0.0, float(placement.source_start_sec)),
                        profile,
                    )
                    if _aspect_diverges(
                        int(probe.width), int(probe.height), profile
                    ):
                        asset_path = _prepare_blur_bg_video(
                            local,
                            assets_dir / f"{uid}_blur.mkv",
                            profile=profile,
                            probe=probe,
                            start_sec=float(placement.source_start_sec),
                            duration_sec=duration,
                        )
                        probe = probe_media(asset_path)
                        source_in_frame = 0
                        blur_bg = True
                    meta = {
                        **_video_entry_meta(probe, profile),
                        "corners": corners.model_dump(mode="json"),
                        "blur_bg": blur_bg,
                        "source_in_frame": source_in_frame,
                        **(
                            {
                                "transform_keyframes": (
                                    _opacity_ramp_keyframes(
                                        _frame_at(duration, profile),
                                        profile,
                                    )
                                )
                            }
                            if placement.polish
                            else {}
                        ),
                    }
                else:
                    raise ValueError("invalid_motion_media")
                entries.append(
                    AssetEntry(
                        asset_id=uid,
                        stage="motion",
                        kind=kind,
                        path=str(asset_path),
                        start_sec=float(placement.start_sec),
                        end_sec=float(placement.end_sec),
                        duration_sec=duration,
                        z_hint=15,
                        provider=eff_provider,
                        creator=eff_creator,
                        license=eff_license,
                        license_version=eff_license_version,
                        source_url=_clean_source_url(eff_source_url),
                        approved=placement.approved,
                        screen_zone=_effective_screen_zone(placement),
                        meta={
                            **meta,
                            "allow_broll_overlap": bool(
                                placement.allow_broll_overlap
                            ),
                        },
                    )
                )
                review_items.append(
                    ReviewItem(
                        asset_id=uid,
                        kind=review_kind,
                        local_path=str(local),
                        start_sec=float(placement.start_sec),
                        end_sec=float(placement.end_sec),
                        spoken_context="",
                        title=placement.title or local.stem,
                        note="perspective_25d",
                        creator=eff_creator,
                        license=eff_license,
                        license_version=eff_license_version,
                        provider=eff_provider,
                        source_url=_clean_source_url(eff_source_url),
                    )
                )
            elif placement.kind == "web_scroll":
                scroll_dest = assets_dir / f"{uid}.mp4"
                scroll_probe = capture_web_scroll_mp4(
                    placement.url,
                    scroll_dest,
                    width=profile.width,
                    height=profile.height,
                    fps=profile.fps_num,
                    duration_sec=duration,
                    scroll_speed_px_s=float(placement.scroll_speed_px_s),
                )
                entries.append(
                    AssetEntry(
                        asset_id=uid,
                        stage="motion",
                        kind="video",
                        path=str(scroll_dest.resolve()),
                        start_sec=float(placement.start_sec),
                        end_sec=float(placement.end_sec),
                        duration_sec=duration,
                        z_hint=20,
                        provider=placement.provider,
                        creator=placement.creator,
                        license=placement.license,
                        license_version=placement.license_version,
                        source_url=_clean_source_url(placement.url),
                        approved=placement.approved,
                        screen_zone=_effective_screen_zone(placement),
                        meta={
                            **_video_entry_meta(scroll_probe, profile),
                            "has_alpha": (item_has_alpha := probe_webm_has_alpha(scroll_dest)),
                            "web_scroll": True,
                            "allow_broll_overlap": bool(
                                placement.allow_broll_overlap
                            ),
                            "url": placement.url,
                            "scroll_speed_px_s": float(
                                placement.scroll_speed_px_s
                            ),
                        },
                    )
                )
                review_items.append(
                    ReviewItem(
                        asset_id=uid,
                        kind="video",
                        local_path=str(scroll_dest.resolve()),
                        start_sec=float(placement.start_sec),
                        end_sec=float(placement.end_sec),
                        spoken_context=placement.url,
                        title=placement.title or placement.url,
                        note="web_scroll",
                        creator=placement.creator,
                        license=placement.license,
                        license_version=placement.license_version,
                        provider=placement.provider,
                        source_url=_clean_source_url(placement.url),
                    )
                )
            elif placement.kind == "camera_fx":
                effect = placement.effect or "zoom_in"
                if duration < 0.5:
                    warnings.append(f"camera_fx_clip_too_short:{uid}")
                else:
                    duration_frames = max(
                        1,
                        _frame_at(float(placement.end_sec), profile)
                        - _frame_at(float(placement.start_sec), profile),
                    )
                    camera_fx_items.append(
                        {
                            "asset_id": uid,
                            "start_sec": float(placement.start_sec),
                            "end_sec": float(placement.end_sec),
                            "effect": effect,
                            "keyframes": build_camera_fx_keyframes(
                                effect,
                                duration_frames=duration_frames,
                                width=int(profile.width),
                                height=int(profile.height),
                                fps=max(
                                    1,
                                    int(
                                        round(
                                            profile.fps_num
                                            / max(1, profile.fps_den)
                                        )
                                    ),
                                ),
                            ),
                        }
                    )
            else:  # text_behind
                sign_dest = assets_dir / f"{uid}_sign.webm"
                if item_index in render_errors:
                    raise render_errors[item_index]
                if item_index in rendered_probes:
                    sign_probe = rendered_probes[item_index]
                else:
                    sign_probe = _render_graphic(
                        template="kinetic_title",
                        params={
                            "title": placement.text,
                            "subtitle": placement.subtitle,
                            "accent_color": placement.accent_color,
                        },
                        duration_sec=duration,
                        dest=sign_dest,
                        profile=profile,
                        theme=placement.theme,
                        theme_path=placement.theme_path,
                        browser=shared_browser,
                    )
                presenter_dest = assets_dir / f"{uid}_presenter.webm"
                source_segments = map_edited_window_to_source(
                    base,
                    float(placement.start_sec),
                    float(placement.end_sec),
                )
                if not source_segments:
                    raise ValueError("motion_out_of_bounds")
                presenter_probe = None
                fallback_band = ""
                matte_error: Exception | None = None
                matte_code = ""
                effective_allow_download = bool(
                    allow_matte_download
                    or placement.allow_matte_download
                )
                if (
                    matte_segment_fn is None
                    and not effective_allow_download
                    and not matte_model_cached()
                ):
                    matte_error = FileNotFoundError(
                        "matte_model_not_cached"
                    )
                    matte_code = "matte_model_not_cached"
                try:
                    if matte_error is None:
                        presenter_probe = (
                            render_foreground_alpha_webm_from_segments(
                                source_video,
                                source_segments,
                                presenter_dest,
                                fps=profile.fps_num,
                                segment_frame_fn=matte_segment_fn,
                                timeout_sec=matte_timeout_sec,
                                allow_matte_download=(
                                    effective_allow_download
                                ),
                            )
                        )
                except FileNotFoundError as exc:
                    if "matte_model_not_cached" not in str(exc):
                        raise
                    matte_error = exc
                    matte_code = "matte_model_not_cached"
                except TimeoutError as exc:
                    if "matte_timeout" not in str(exc):
                        raise
                    matte_error = exc
                    matte_code = "matte_timeout"
                except RuntimeError as exc:
                    if "matte_dependency_missing" not in str(exc):
                        raise
                    matte_error = exc
                    matte_code = "matte_dependency_missing"
                if matte_error is not None:
                    if matte_code == "matte_model_not_cached":
                        warnings.append(
                            "text_behind_matte_missing_run_baixar_assets_fetch_matte"
                        )
                    if (
                        fallback_on_matte_error
                        or placement.fallback_on_matte_error
                    ):
                        if matte_code == "matte_model_not_cached":
                            warnings.append(
                                "matte_model_not_cached_sign_only_fallback"
                            )
                        else:
                            warnings.append(
                                "text_behind_matte_fallback:"
                                f"{uid}:{matte_code}"
                            )
                        presenter_probe = None
                        _seg0 = source_segments[0]
                        _scene_seg = _scene_segment_at(
                            _scene_map, float(placement.start_sec)
                        )
                        if (
                            _scene_seg is not None
                            and _scene_seg.has_face
                            and _scene_seg.bh > 0
                        ):
                            _band_top = float(
                                _scene_seg.cy - _scene_seg.bh / 2.0
                            )
                            _band_bottom = float(
                                _scene_seg.cy + _scene_seg.bh / 2.0
                            )
                        else:
                            _band_top, _band_bottom = detect_face_band_y(
                                source_video,
                                float(
                                    _seg0.get("source_start_sec", 0.0)
                                ),
                                float(_seg0.get("source_end_sec", 0.0)),
                            )
                        if _band_bottom > _band_top:
                            _band_center = (_band_top + _band_bottom) / 2.0
                            _sign_position = (
                                "bottom" if _band_center < 0.55 else "top"
                            )
                            fallback_band = _sign_position
                        else:
                            _sign_position = "bottom"
                            fallback_band = "bottom_default"
                        sign_probe = _render_graphic(
                            template="kinetic_title",
                            params={
                                "title": placement.text,
                                "subtitle": placement.subtitle,
                                "accent_color": placement.accent_color,
                                "position": _sign_position,
                            },
                            duration_sec=duration,
                            dest=sign_dest,
                            profile=profile,
                            theme=placement.theme,
                            theme_path=placement.theme_path,
                            browser=shared_browser,
                        )
                    else:
                        raise matte_error
                item_has_alpha = probe_webm_has_alpha(sign_dest)
                entries.append(
                    AssetEntry(
                        asset_id=uid,
                        stage="motion",
                        kind="video",
                        path=str(sign_dest.resolve()),
                        start_sec=float(placement.start_sec),
                        end_sec=float(placement.end_sec),
                        duration_sec=duration,
                        z_hint=20,
                        provider=placement.provider,
                        creator=placement.creator,
                        license=placement.license,
                        license_version=placement.license_version,
                        source_url=_clean_source_url(placement.source_url),
                        approved=placement.approved,
                        meta={
                            **_video_entry_meta(sign_probe, profile),
                            "has_alpha": probe_webm_has_alpha(sign_dest),
                            "template": "kinetic_title",
                            "allow_broll_overlap": bool(
                                placement.allow_broll_overlap
                            ),
                            "text_behind": True,
                            **(
                                {"fallback_band": fallback_band}
                                if fallback_band
                                else {}
                            ),
                        },
                        screen_zone=_effective_screen_zone(placement),
                    )
                )
                if presenter_probe is not None:
                    entries.append(
                        AssetEntry(
                            asset_id=f"{uid}_fg"[:64],
                            stage="motion",
                            kind="video",
                            path=str(presenter_dest.resolve()),
                            start_sec=float(placement.start_sec),
                            end_sec=float(placement.end_sec),
                            duration_sec=duration,
                            z_hint=30,
                            provider=placement.provider,
                            creator=placement.creator,
                            license=placement.license,
                            license_version=placement.license_version,
                            source_url=_clean_source_url(placement.source_url),
                            approved=placement.approved,
                            meta={
                                **_video_entry_meta(presenter_probe, profile),
                                "has_alpha": probe_webm_has_alpha(
                                    presenter_dest
                                ),
                                "text_behind_presenter": True,
                            },
                        )
                    )
                review_items.append(
                    ReviewItem(
                        asset_id=uid,
                        kind="video",
                        local_path=str(sign_dest.resolve()),
                        start_sec=float(placement.start_sec),
                        end_sec=float(placement.end_sec),
                        spoken_context=placement.text,
                        title=placement.title or placement.text,
                        note=(
                            "text_behind sign only (matte fallback)"
                            if presenter_probe is None
                            else "text_behind sign+presenter"
                        ),
                        creator=placement.creator,
                        license=placement.license,
                        license_version=placement.license_version,
                        provider=placement.provider,
                        source_url=_clean_source_url(placement.source_url),
                    )
                )
            items_status.append(
                {
                    "asset_id": uid,
                    "kind": placement.kind,
                    "status": "ok",
                    "planned_start_sec": round(
                        float(_planned_by_position[item_index]), 6
                    ),
                    "applied_start_sec": round(
                        float(placement.start_sec), 6
                    ),
                    "anchor_shift_sec": round(
                        float(placement.start_sec)
                        - float(_planned_by_position[item_index]),
                        6,
                    ),
                    "has_alpha": bool(item_has_alpha),
                    "cached": item_index in cached_indices,
                }
            )
            _write_result_snapshot("running")

    except BaseException as exc:  # noqa: BLE001 - persisted, re-raised
        if cancel_event.is_set():
            _write_result_snapshot("cancelled")
            return MotionApplyResult(
                output_dir=str(output.resolve()),
                result_json_path=str(result_path.resolve()),
                placement_count=len(parsed),
                approved_count=sum(
                    1 for item in parsed if item.approved
                ),
                warnings=list(warnings),
                status="cancelled",
                items_status=list(items_status),
            )
        items_status.append(
            {
                "asset_id": current_uid or "unknown",
                "kind": current_kind or "unknown",
                "status": "failed",
                "error": str(exc),
            }
        )
        _write_result_snapshot("failed")
        raise
    finally:
        if browser_session is not None:
            browser_session.__exit__(None, None, None)
    source_stem = Path(job.source_video).stem
    stage_path: Path | None = None
    if project_name:
        stem = _project_stem(job, project_name)
        kdenlive_path = output / f"{stem}.kdenlive"
    else:
        kdenlive_path = canonical_final_kdenlive_path(
            output,
            source_stem,
        )
        stage_path = stage_kdenlive_path(output, source_stem, "motion")
    manifest = StageManifest(
        stage="motion",
        base_video=job.base_video or job.source_video,
        assets=entries,
        kdenlive_path=str(kdenlive_path.resolve()),
        created_at_utc=datetime.now(UTC).isoformat(),
        meta={
            "warnings": list(warnings),
            **(
                {"v1_camera_fx": camera_fx_items}
                if camera_fx_items
                else {}
            ),
        },
    )
    manifest_path = (
        _layout_motion.manifests_dir / "motion.json"
        if _layout_motion is not None
        else output / "manifests" / "motion.json"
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
            "motion",
            time.monotonic() - _apply_started,
            {"placement_count": len(parsed)},
        )
    except Exception as exc:  # noqa: BLE001 - reported in warnings
        warnings.append(f"run_metrics_failed: {type(exc).__name__}")
    review_path: Path | None = None
    if generate_review_html and review_items:
        review_path = build_review_html(
            _layout_motion.revisao_dir
            if _layout_motion is not None
            else output,
            review_items,
            output_name="review_motion.html",
            title="vf-motion — Revisão de Motion",
        )
    progress.update(len(parsed), "motion_apply_done")
    progress.done("motion_apply_done")
    result = MotionApplyResult(
        output_dir=str(output.resolve()),
        kdenlive_path=str(kdenlive_path.resolve()),
        manifest_path=str(manifest_path.resolve()),
        review_html_path=(
            str(review_path.resolve()) if review_path is not None else ""
        ),
        job_state_path=str(job_path.resolve()),
        placement_count=len(parsed),
        approved_count=sum(1 for item in parsed if item.approved),
        result_json_path=str(result_path.resolve()),
        warnings=warnings,
        status="completed",
        items_status=list(items_status),
        caption_collisions_avoided=int(caption_collisions_avoided),
    )
    write_json_atomic(result_path, result)
    return result


_ACTIVE_MOTION_JOBS: dict[str, dict[str, Any]] = {}
_ACTIVE_MOTION_LOCK = threading.Lock()


def _motion_job_key(output_dir: Path) -> str:
    return str(Path(output_dir).expanduser().resolve())


def start_motion_apply_job(
    *,
    output_dir: Path,
    items: Sequence[MotionPlacement | dict[str, Any]],
    job_state_path: Path | None = None,
    video_path: Path | None = None,
    transcript_path: Path | None = None,
    generate_review_html: bool = True,
    project_name: str = "",
    matte_segment_fn: Any = None,
    fallback_on_matte_error: bool = False,
    matte_timeout_sec: float | None = None,
    allow_matte_download: bool = False,
    per_item_timeout_sec: float = 120.0,
) -> str:
    """Validate placements synchronously, then run apply on a thread.

    Returns the new ``job_id``. Raises ``ValueError`` with
    ``motion_job_already_running: <job_id>`` when a job is already
    active for the same output directory.
    """
    parsed = [
        item
        if isinstance(item, MotionPlacement)
        else MotionPlacement.model_validate(item)
        for item in items
    ]
    if not parsed:
        raise ValueError("empty_motion_items")
    if job_state_path is not None and not Path(
        job_state_path
    ).expanduser().is_file():
        raise FileNotFoundError("job_state_not_found")
    if video_path is None and job_state_path is None:
        raise ValueError("missing_motion_input")
    key = _motion_job_key(Path(output_dir))
    job_id = uuid4().hex
    cancel_event = threading.Event()
    with _ACTIVE_MOTION_LOCK:
        existing = _ACTIVE_MOTION_JOBS.get(key)
        if existing is not None and existing["thread"].is_alive():
            raise ValueError(
                f"motion_job_already_running: {existing['job_id']}"
            )

        def _run() -> None:
            try:
                apply_motion_project(
                    output_dir=Path(output_dir),
                    items=parsed,
                    job_state_path=job_state_path,
                    video_path=video_path,
                    transcript_path=transcript_path,
                    generate_review_html=generate_review_html,
                    project_name=project_name,
                    matte_segment_fn=matte_segment_fn,
                    fallback_on_matte_error=fallback_on_matte_error,
                    matte_timeout_sec=matte_timeout_sec,
                    allow_matte_download=allow_matte_download,
                    background=False,
                    per_item_timeout_sec=float(per_item_timeout_sec),
                    cancel_event=cancel_event,
                )
            except BaseException:  # noqa: BLE001 - persisted to result file
                pass
            finally:
                with _ACTIVE_MOTION_LOCK:
                    _ACTIVE_MOTION_JOBS.pop(key, None)

        thread = threading.Thread(
            target=_run,
            name=f"vf-motion-apply-{job_id[:8]}",
            daemon=True,
        )
        _ACTIVE_MOTION_JOBS[key] = {
            "job_id": job_id,
            "cancel_event": cancel_event,
            "thread": thread,
            "items_total": len(parsed),
        }
        thread.start()
    return job_id


def _read_motion_result(output: Path) -> dict[str, Any] | None:
    result_path = _motion_result_path(output)
    if not result_path.is_file():
        return None
    try:
        payload = json.loads(
            result_path.read_text(encoding="utf-8-sig")
        )
    except (OSError, ValueError):
        return None
    return payload if isinstance(payload, dict) else None


def get_motion_job_status(output_dir: Path) -> dict[str, Any]:
    """Live registry status, falling back to the result file."""
    output = Path(output_dir).expanduser().resolve()
    key = _motion_job_key(output)
    with _ACTIVE_MOTION_LOCK:
        entry = _ACTIVE_MOTION_JOBS.get(key)
    payload = _read_motion_result(output)
    if entry is not None and entry["thread"].is_alive():
        status: dict[str, Any] = dict(payload or {})
        status.setdefault("ok", True)
        status["status"] = status.get("status") or "running"
        if status["status"] not in ("running", "cancelled"):
            status["status"] = "running"
        status["job_id"] = status.get("job_id") or entry["job_id"]
        status.setdefault("items_total", entry.get("items_total", 0))
        status.setdefault("items_completed", 0)
        status.setdefault("current_item", "")
        status.setdefault("elapsed_sec", 0.0)
        status.setdefault("eta_sec", None)
        status.setdefault("items_status", [])
        status["running"] = True
        return status
    if payload is not None:
        payload["running"] = False
        return payload
    return {
        "ok": False,
        "error_code": "motion_result_not_found",
        "output_dir": str(output),
        "running": False,
    }


def cancel_motion_job(output_dir: Path) -> dict[str, Any]:
    """Signal cancellation and wait briefly for clean shutdown."""
    output = Path(output_dir).expanduser().resolve()
    key = _motion_job_key(output)
    with _ACTIVE_MOTION_LOCK:
        entry = _ACTIVE_MOTION_JOBS.get(key)
    if entry is None or not entry["thread"].is_alive():
        payload = _read_motion_result(output) or {
            "ok": False,
            "error_code": "motion_job_not_found",
            "output_dir": str(output),
        }
        payload["running"] = False
        return payload
    entry["cancel_event"].set()
    entry["thread"].join(timeout=120.0)
    return get_motion_job_status(output)


def apply_motion_review(
    job_state_path: Path | str,
    overrides_path: Path | str,
    output_dir: Path | str,
    *,
    refresh_downstream: bool = True,
) -> dict[str, Any]:
    """Reapply motion placements from a review overrides file.

    The overrides file is a JSON list of full ``MotionPlacement``
    dicts (or ``{"items": [...]}``). After reaplication, audio and
    captions stages present in the job are marked stale and,
    when ``refresh_downstream`` is true, replayed through
    ``vf_core.refresh_downstream_stages`` (no sibling imports).
    """
    payload = json.loads(
        Path(overrides_path).expanduser().read_text(
            encoding="utf-8-sig"
        )
    )
    items = payload.get("items") if isinstance(payload, dict) else payload
    if not isinstance(items, list) or not items:
        raise ValueError("invalid_motion_review_overrides")
    result = apply_motion_project(
        output_dir=Path(output_dir),
        items=items,
        job_state_path=Path(job_state_path),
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
        downstream_refresh = refresh_downstream_stages(result_job_path)
    return {
        "ok": True,
        **result.model_dump(mode="json"),
        "downstream_refresh": downstream_refresh,
    }


def render_motion_kdenlive(
    kdenlive_path: Path,
    output_mp4_path: Path | None = None,
    *,
    mode: Literal["preview", "final"] = "final",
    use_nvenc: bool = True,
    auto_suffix_if_locked: bool = True,
) -> MeltRenderResult:
    """Render a motion .kdenlive to MP4 explicitly through melt."""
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

## File: vf-core/src/vf_core/envelope.py
```python
"""Cumulative Kdenlive envelope compiler for staged assets."""

from __future__ import annotations

import math
from collections.abc import Sequence
from pathlib import Path
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field, ValidationError

from .contracts import (
    AssetEntry,
    JobState,
    KdenliveGuide,
    StageManifest,
    read_json_model,
    write_json_atomic,
)
from .ffmpeg import CoreMediaError, probe_media
from .kdenlive import (
    KdenliveAsset,
    KdenliveClipItem,
    KdenliveCornersSpec,
    KdenliveCropSpec,
    KdenliveProfile,
    KdenliveProjectSpec,
    KdenliveTrackSpec,
    KdenliveTransformKeyframe,
    KdenliveVolumeKeyframe,
    compile_kdenlive_project,
)
from .timeline_occupancy import subtract_windows


class BaseTimeline(BaseModel):
    model_config = ConfigDict(extra="forbid")

    schema_version: Literal[1] = 1
    source_video: str = Field(min_length=1)
    edited_duration_sec: float = Field(ge=0.0)
    profile: KdenliveProfile
    assets: list[KdenliveAsset] = Field(default_factory=list)
    tracks: list[KdenliveTrackSpec] = Field(default_factory=list)


def base_timeline_from_video(video_path: Path) -> BaseTimeline:
    """Build a two-track timeline preserving the whole source video."""
    video = Path(video_path).expanduser().resolve()
    probe = probe_media(video)
    if not probe.has_video or probe.total_frames <= 0:
        raise CoreMediaError(
            f"invalid video for base timeline: {video}",
            code="invalid_video",
        )
    duration_frames = probe.total_frames
    profile = KdenliveProfile(
        width=probe.width,
        height=probe.height,
        fps_num=probe.fps_num,
        fps_den=probe.fps_den,
    )
    asset = KdenliveAsset(
        asset_id="source",
        path=str(video),
        kind="video",
        duration_frames=duration_frames,
        width=probe.width,
        height=probe.height,
        fps_num=probe.fps_num,
        fps_den=probe.fps_den,
        sample_rate=probe.sample_rate,
        channels=probe.channels or 2,
        video_index=max(0, probe.video_stream_index),
        audio_index=max(0, probe.audio_stream_index),
        bit_rate=probe.bit_rate,
        file_size=probe.file_size,
    )
    clip = KdenliveClipItem(
        asset_id="source",
        timeline_in_frame=0,
        source_in_frame=0,
        duration_frames=duration_frames,
        av_group_key="source",
    )
    audio_clips = [clip] if probe.has_audio else []
    return BaseTimeline(
        source_video=str(video),
        edited_duration_sec=(
            duration_frames * probe.fps_den / probe.fps_num
        ),
        profile=profile,
        assets=[asset],
        tracks=[
            KdenliveTrackSpec(
                name="A1",
                kind="audio",
                clips=audio_clips,
            ),
            KdenliveTrackSpec(
                name="V1",
                kind="video",
                clips=[clip],
            ),
        ],
    )


def upsert_stage_manifest(
    job_state_path: Path,
    manifest: StageManifest,
    manifest_path: Path,
    *,
    kdenlive_path: Path | None = None,
) -> JobState:
    """Write a stage manifest and merge it into an existing JobState."""
    job_path = Path(job_state_path)
    manifest_file = Path(manifest_path)
    write_json_atomic(manifest_file, manifest)
    job = read_json_model(job_path, JobState)
    completed = list(job.completed_stages)
    if manifest.stage not in completed:
        completed.append(manifest.stage)
    manifests = dict(job.manifests)
    manifests[manifest.stage] = str(manifest_file.resolve())
    update: dict[str, Any] = {
        "completed_stages": completed,
        "manifests": manifests,
    }
    if kdenlive_path is not None:
        update["kdenlive_path"] = str(Path(kdenlive_path).resolve())
    updated = job.model_copy(update=update)
    write_json_atomic(job_path, updated)
    return updated


def _resolve_from_job(job_path: Path, raw: str) -> Path:
    path = Path(raw).expanduser()
    return path if path.is_absolute() else job_path.parent / path


def _load_base_timeline(job: JobState, job_path: Path) -> BaseTimeline:
    if job.base_timeline_path:
        return read_json_model(
            _resolve_from_job(job_path, job.base_timeline_path),
            BaseTimeline,
        )
    source = job.base_video or job.source_video
    return base_timeline_from_video(
        _resolve_from_job(job_path, source)
    )


def _frame_at(seconds: float, profile: KdenliveProfile) -> int:
    return max(
        0,
        int(round(seconds * profile.fps_num / profile.fps_den)),
    )


def strip_final_suffix(stem: str) -> str:
    """Remove repeated trailing ``_final`` suffixes from a stem."""
    result = str(stem)
    while result.endswith("_final"):
        result = result[: -len("_final")]
    return result


def canonical_final_kdenlive_path(output_dir: Path, stem: str) -> Path:
    """Single cumulative project path: ``<output_dir>/<stem>_final.kdenlive``."""
    return Path(output_dir) / f"{strip_final_suffix(stem)}_final.kdenlive"


def stage_kdenlive_path(output_dir: Path, stem: str, stage: str) -> Path:
    """Per-stage intermediate path: ``<output_dir>/stages/<stem>_<stage>.kdenlive``."""
    return Path(output_dir) / "stages" / f"{stem}_{stage}.kdenlive"


def _first_video_track(base: BaseTimeline) -> KdenliveTrackSpec | None:
    for track in base.tracks:
        if track.name == "V1" and track.kind == "video":
            return track
    for track in base.tracks:
        if track.kind == "video":
            return track
    return None


def map_edited_window_to_source(
    base: BaseTimeline,
    start_sec: float,
    end_sec: float,
) -> list[dict[str, float]]:
    """Map an edited-timeline window to real source segments on ``V1``.

    Walks the clips of the first video track intersecting
    ``[start_sec, end_sec)`` (frame-accurate via the base profile fps)
    and returns contiguous segments with edited/source bounds, so mode
    ``2b`` consumers (shorts face tracking, motion text-behind) sample
    the *source* video exactly where the edited timeline shows it.
    Returns ``[]`` when nothing intersects (no video track / outside).
    """
    if start_sec < 0:
        raise ValueError("start_sec must be >= 0")
    if end_sec <= start_sec:
        raise ValueError("end_sec must be > start_sec")
    track = _first_video_track(base)
    if track is None:
        return []
    fps = base.profile.fps_num / base.profile.fps_den
    window_start = _frame_at(start_sec, base.profile)
    window_end = _frame_at(end_sec, base.profile)
    segments: list[dict[str, float]] = []
    ordered = sorted(track.clips, key=lambda clip: clip.timeline_in_frame)
    for clip in ordered:
        clip_start = clip.timeline_in_frame
        clip_end = clip_start + clip.duration_frames
        start = max(clip_start, window_start)
        end = min(clip_end, window_end)
        if end <= start:
            continue
        duration_sec = (end - start) / fps
        source_start_sec = (
            clip.source_in_frame + (start - clip_start)
        ) / fps
        segments.append(
            {
                "edited_start_sec": start / fps,
                "edited_end_sec": end / fps,
                "source_start_sec": source_start_sec,
                "source_end_sec": source_start_sec + duration_sec,
                "duration_sec": duration_sec,
            }
        )
    return segments


def _unique_id(raw: str, used: set[str]) -> str:
    candidate = raw
    index = 2
    while candidate in used:
        candidate = f"{raw}_{index}"
        index += 1
    used.add(candidate)
    return candidate


def _entry_frames(
    entry: AssetEntry,
    profile: KdenliveProfile,
) -> tuple[int, int]:
    start = _frame_at(entry.start_sec, profile)
    end = _frame_at(entry.end_sec, profile)
    return start, max(1, end - start)


def _meta_int(meta: dict[str, Any], key: str, default: int = 0) -> int:
    try:
        return int(meta.get(key, default) or default)
    except (TypeError, ValueError):
        return default


def _meta_float(
    meta: dict[str, Any],
    key: str,
    default: float = 0.0,
) -> float:
    raw = meta.get(key, default)
    if isinstance(raw, bool):
        return default
    try:
        value = float(raw)
    except (TypeError, ValueError):
        return default
    return value if math.isfinite(value) else default


def _crop_spec(raw: Any) -> KdenliveCropSpec | None:
    if raw is None:
        return None
    if isinstance(raw, KdenliveCropSpec):
        return raw
    return KdenliveCropSpec.model_validate(raw)


def _corners_spec(raw: Any) -> KdenliveCornersSpec | None:
    if raw is None:
        return None
    if isinstance(raw, KdenliveCornersSpec):
        return raw
    return KdenliveCornersSpec.model_validate(raw)


def _bin_key(kind: str, raw_path: str) -> tuple[str, str]:
    resolved = Path(raw_path).expanduser().resolve().as_posix()
    return (kind, resolved)


def _transform_keyframes(
    meta: dict[str, Any],
) -> list[KdenliveTransformKeyframe]:
    raw = meta.get("transform_keyframes") or []
    if not isinstance(raw, list):
        return []
    return [
        KdenliveTransformKeyframe.model_validate(item)
        for item in raw
    ]


def _volume_keyframes(
    meta: dict[str, Any],
) -> list[KdenliveVolumeKeyframe]:
    raw = meta.get("volume_keyframes") or []
    if not isinstance(raw, list):
        return []
    return [
        KdenliveVolumeKeyframe.model_validate(item)
        for item in raw
    ]


def _asset_from_entry(
    entry: AssetEntry,
    *,
    asset_id: str,
    kind: Literal["video", "audio", "image"],
    duration_frames: int,
    profile: KdenliveProfile,
) -> KdenliveAsset:
    meta = entry.meta
    if kind == "audio":
        video_index = -1
        audio_index = _meta_int(meta, "audio_index", 0)
    elif kind == "image":
        video_index = 0
        audio_index = -1
    else:
        video_index = _meta_int(meta, "video_index", 0)
        audio_index = _meta_int(meta, "audio_index", 1)
    return KdenliveAsset(
        asset_id=asset_id,
        path=entry.path,
        kind=kind,
        duration_frames=max(1, duration_frames),
        width=_meta_int(meta, "width", 0),
        height=_meta_int(meta, "height", 0),
        fps_num=max(1, _meta_int(meta, "fps_num", profile.fps_num)),
        fps_den=max(1, _meta_int(meta, "fps_den", profile.fps_den)),
        sample_rate=max(1, _meta_int(meta, "sample_rate", 48000)),
        channels=max(0, _meta_int(meta, "channels", 2)),
        video_index=video_index,
        audio_index=audio_index,
        bit_rate=_meta_int(meta, "bit_rate", 0),
        file_size=_meta_int(meta, "file_size", 0),
    )


def _clip_from_entry(
    entry: AssetEntry,
    *,
    asset_id: str,
    kind: Literal["video", "audio", "image"],
    profile: KdenliveProfile,
) -> KdenliveClipItem:
    timeline_in, duration = _entry_frames(entry, profile)
    meta = entry.meta
    source_in = max(0, _meta_int(meta, "source_in_frame", 0))
    asset_duration = _meta_int(meta, "asset_duration_frames", 0)
    if asset_duration > 0 and kind in {"audio", "video"}:
        excess = source_in + duration - asset_duration
        if 0 < excess <= 2:
            duration = max(1, asset_duration - source_in)
    if asset_duration > 0:
        source_in = min(
            source_in, max(0, asset_duration - duration)
        )
    av_group_key = str(meta.get("av_group_key") or entry.asset_id)
    if kind == "audio":
        return KdenliveClipItem(
            asset_id=asset_id,
            timeline_in_frame=timeline_in,
            source_in_frame=source_in,
            duration_frames=duration,
            av_group_key=av_group_key,
            fade_in_frames=max(0, _meta_int(meta, "fade_in_frames", 0)),
            fade_out_frames=max(0, _meta_int(meta, "fade_out_frames", 0)),
            volume_keyframes=_volume_keyframes(meta),
            gain_db=max(
                -60.0,
                min(24.0, _meta_float(meta, "gain_db", 0.0)),
            ),
        )
    crop_spec = _crop_spec(meta.get("crop"))
    transform_keyframes = _transform_keyframes(meta)
    if crop_spec is not None and any(
        value > 0
        for value in (
            crop_spec.left,
            crop_spec.right,
            crop_spec.top,
            crop_spec.bottom,
        )
    ):
        # Anti-double-crop: a clip already reframed by
        # avfilter.crop never also gets an oversized qtblend
        # (camera_fx zooms at canvas size stay allowed).
        transform_keyframes = [
            keyframe
            for keyframe in transform_keyframes
            if keyframe.width <= 1.5 * profile.width
        ]
    return KdenliveClipItem(
        asset_id=asset_id,
        timeline_in_frame=timeline_in,
        source_in_frame=source_in,
        duration_frames=duration,
        av_group_key=av_group_key,
        video_fade_in_frames=max(
            0,
            _meta_int(
                meta,
                "video_fade_in_frames",
                _meta_int(meta, "fade_in_frames", 0),
            ),
        ),
        video_fade_out_frames=max(
            0,
            _meta_int(
                meta,
                "video_fade_out_frames",
                _meta_int(meta, "fade_out_frames", 0),
            ),
        ),
        transform_keyframes=transform_keyframes,
        crop=crop_spec,
        corners=_corners_spec(meta.get("corners")),
    )


def _next_track_number(existing: set[str], prefix: str) -> int:
    numbers = [
        int(name[len(prefix):])
        for name in existing
        if name.startswith(prefix)
        and name[len(prefix):].isdigit()
    ]
    return max(numbers, default=1) + 1


def _overlaps(
    intervals: list[tuple[int, int]],
    start: int,
    end: int,
) -> bool:
    return any(start < other_end and end > other_start for other_start, other_end in intervals)


def _allocate_tracks(
    entries: list[tuple[str, AssetEntry]],
    *,
    kind: Literal["audio", "video", "image"],
    prefix: str,
    profile: KdenliveProfile,
    used_asset_ids: set[str],
    existing_names: set[str],
    assets_out: list[KdenliveAsset],
    bin_asset_ids: dict[tuple[str, str], str] | None = None,
    preferred_first_name: str | None = None,
    reserved_names: set[str] | None = None,
) -> list[KdenliveTrackSpec]:
    if bin_asset_ids is None:
        bin_asset_ids = {}
    buckets: list[tuple[KdenliveTrackSpec, list[tuple[int, int]]]] = []
    for stage, entry in sorted(
        entries,
        key=lambda item: (item[1].z_hint, item[1].start_sec, item[0]),
    ):
        entry_kind = _asset_kind(entry) or kind
        bin_key = _bin_key(entry_kind, entry.path)
        known_asset_id = bin_asset_ids.get(bin_key)
        if known_asset_id is not None:
            asset_id = known_asset_id
            reused_asset = True
        else:
            asset_id = _unique_id(
                f"{stage}_{entry.asset_id}",
                used_asset_ids,
            )
            bin_asset_ids[bin_key] = asset_id
            reused_asset = False
        start, duration = _entry_frames(entry, profile)
        end = start + duration
        source_in = max(0, _meta_int(entry.meta, "source_in_frame", 0))
        asset_frames = max(
            source_in + duration,
            _meta_int(entry.meta, "asset_duration_frames", 0),
        )
        clip = _clip_from_entry(
            entry,
            asset_id=asset_id,
            kind=entry_kind,
            profile=profile,
        )
        target: KdenliveTrackSpec | None = None
        for track, intervals in buckets:
            if not _overlaps(intervals, start, end):
                target = track
                intervals.append((start, end))
                break
        if target is None:
            if (
                not buckets
                and preferred_first_name is not None
                and preferred_first_name not in existing_names
            ):
                name = preferred_first_name
            else:
                number = _next_track_number(existing_names, prefix)
                name = f"{prefix}{number}"
                while reserved_names and name in reserved_names:
                    number += 1
                    name = f"{prefix}{number}"
            existing_names.add(name)
            target = KdenliveTrackSpec(
                name=name,
                kind="audio" if kind == "audio" else "video",
                clips=[],
            )
            buckets.append((target, [(start, end)]))
        target.clips.append(clip)
        if not reused_asset:
            assets_out.append(
                _asset_from_entry(
                    entry,
                    asset_id=asset_id,
                    kind=entry_kind,
                    duration_frames=asset_frames,
                    profile=profile,
                )
            )
    return [track for track, _ in buckets]


def _asset_kind(entry: AssetEntry) -> Literal["video", "audio", "image"] | None:
    if entry.kind == "video":
        return "video"
    if entry.kind == "image":
        return "image"
    if entry.kind in {"audio", "music", "sfx"}:
        return "audio"
    return None


def _apply_dialogue_wav(
    tracks: list[KdenliveTrackSpec],
    assets: list[KdenliveAsset],
    *,
    wav_path: Path,
    profile: KdenliveProfile,
    used_asset_ids: set[str],
    existing_names: set[str],
    bin_asset_ids: dict[tuple[str, str], str],
) -> None:
    if not wav_path.is_file():
        raise FileNotFoundError("dialogue_wav_missing")
    total_frames = max(
        (
            clip.timeline_in_frame + clip.duration_frames
            for track in tracks
            for clip in track.clips
        ),
        default=0,
    )
    if total_frames <= 0:
        total_frames = max(
            1,
            int(round(profile.fps_num / profile.fps_den)),
        )
    sample_rate = 48000
    channels = 2
    asset_frames = total_frames
    try:
        probe = probe_media(wav_path)
    except CoreMediaError:
        probe = None
    if probe is not None and probe.has_audio:
        sample_rate = max(1, probe.sample_rate or 48000)
        channels = max(0, probe.channels or 2)
        probed_frames = int(
            round(probe.duration_sec * profile.fps_num / profile.fps_den)
        )
        asset_frames = max(asset_frames, probed_frames)
    bin_key = _bin_key("audio", str(wav_path))
    asset_id = bin_asset_ids.get(bin_key)
    if asset_id is None:
        asset_id = _unique_id("audio_dialogue_wav", used_asset_ids)
        bin_asset_ids[bin_key] = asset_id
        assets.append(
            KdenliveAsset(
                asset_id=asset_id,
                path=str(wav_path.resolve()),
                kind="audio",
                duration_frames=max(1, asset_frames),
                fps_num=profile.fps_num,
                fps_den=profile.fps_den,
                sample_rate=sample_rate,
                channels=channels,
                video_index=-1,
                audio_index=0,
            )
        )
    dialogue_clip = KdenliveClipItem(
        asset_id=asset_id,
        timeline_in_frame=0,
        source_in_frame=0,
        duration_frames=max(1, total_frames),
        av_group_key="",
    )
    for index, track in enumerate(tracks):
        if track.kind == "audio":
            tracks[index] = track.model_copy(
                update={"clips": [dialogue_clip], "gain_db": 0.0}
            )
            return
    existing_names.add("A1")
    tracks.insert(
        0,
        KdenliveTrackSpec(
            name="A1",
            kind="audio",
            clips=[dialogue_clip],
        ),
    )


def _validated_keyframe(
    raw: dict[str, Any],
) -> KdenliveTransformKeyframe | None:
    try:
        return KdenliveTransformKeyframe.model_validate(raw)
    except ValidationError:
        return None


def _fx_segment_keyframes(
    fx_start_frame: int,
    keyframes: list[dict[str, Any]],
    seg_start: int,
    seg_end: int,
) -> list[KdenliveTransformKeyframe]:
    prevailing: dict[str, Any] | None = None
    inside: list[tuple[int, dict[str, Any]]] = []
    for raw in keyframes:
        try:
            offset = int(raw.get("frame_offset", 0))
        except (TypeError, ValueError):
            continue
        global_frame = fx_start_frame + offset
        if global_frame <= seg_start:
            prevailing = raw
        elif global_frame < seg_end:
            inside.append((global_frame, raw))
    remapped: list[KdenliveTransformKeyframe] = []
    if prevailing is not None:
        candidate = _validated_keyframe(
            {**prevailing, "frame_offset": 0}
        )
        if candidate is not None:
            remapped.append(candidate)
    for global_frame, raw in inside:
        candidate = _validated_keyframe(
            {**raw, "frame_offset": global_frame - seg_start}
        )
        if candidate is not None:
            remapped.append(candidate)
    return remapped


def _remap_original_keyframes(
    clip: KdenliveClipItem,
    seg_start: int,
    seg_end: int,
) -> list[KdenliveTransformKeyframe]:
    clip_start = clip.timeline_in_frame
    prevailing: KdenliveTransformKeyframe | None = None
    inside: list[tuple[int, KdenliveTransformKeyframe]] = []
    for keyframe in clip.transform_keyframes:
        global_frame = clip_start + int(keyframe.frame_offset)
        if global_frame <= seg_start:
            prevailing = keyframe
        elif global_frame < seg_end:
            inside.append((global_frame, keyframe))
    remapped: list[KdenliveTransformKeyframe] = []
    if prevailing is not None:
        remapped.append(
            prevailing.model_copy(update={"frame_offset": 0})
        )
    for global_frame, keyframe in inside:
        remapped.append(
            keyframe.model_copy(
                update={"frame_offset": global_frame - seg_start}
            )
        )
    return remapped


def _apply_v1_camera_fx(
    v1_track: KdenliveTrackSpec,
    fx_items: Sequence[Any],
    profile: KdenliveProfile,
    *,
    clear_group_key: bool = True,
) -> KdenliveTrackSpec:
    """Split ``V1`` clips at camera-fx boundaries and attach keyframes.

    Items look like ``{"start_sec", "end_sec", "effect", "keyframes"}``
    with keyframe ``frame_offset`` relative to the fx window start.
    Overlapping items after the first are ignored. Total frames and
    ``source_in_frame`` continuity are preserved exactly.
    """
    accepted: list[tuple[int, int, list[dict[str, Any]]]] = []
    for raw in fx_items:
        if not isinstance(raw, dict):
            continue
        try:
            start_sec = float(raw["start_sec"])
            end_sec = float(raw["end_sec"])
        except (KeyError, TypeError, ValueError):
            continue
        fx_start = _frame_at(start_sec, profile)
        fx_end = _frame_at(end_sec, profile)
        if fx_end <= fx_start:
            continue
        if any(
            fx_start < acc_end and fx_end > acc_start
            for acc_start, acc_end, _kfs in accepted
        ):
            continue
        raw_keyframes = raw.get("keyframes")
        keyframes = (
            [item for item in raw_keyframes if isinstance(item, dict)]
            if isinstance(raw_keyframes, list)
            else []
        )
        accepted.append((fx_start, fx_end, keyframes))
    if not accepted:
        return v1_track
    accepted.sort(key=lambda item: item[0])

    fps_value = profile.fps_num / max(1, profile.fps_den)
    min_sliver_frames = max(12, int(round(0.20 * fps_value)))
    new_clips: list[KdenliveClipItem] = []
    ordered = sorted(
        v1_track.clips, key=lambda clip: clip.timeline_in_frame
    )
    for clip in ordered:
        clip_start = clip.timeline_in_frame
        clip_end = clip_start + clip.duration_frames
        # Snap fx edges that would leave < min_sliver orphan frames
        # on either side of this clip into the clip edges.
        clip_windows: list[tuple[int, int, int, list[dict[str, Any]]]] = []
        for fx_start, fx_end, kfs in accepted:
            if fx_end <= clip_start or fx_start >= clip_end:
                continue
            adj_start = fx_start
            adj_end = fx_end
            if fx_start - clip_start < min_sliver_frames:
                adj_start = clip_start
            if clip_end - fx_end < min_sliver_frames:
                adj_end = clip_end
            clip_windows.append((adj_start, adj_end, fx_start, kfs))
        boundaries = {clip_start, clip_end}
        for adj_start, adj_end, _orig, _kfs in clip_windows:
            for boundary in (adj_start, adj_end):
                if clip_start < boundary < clip_end:
                    boundaries.add(boundary)
        ordered_bounds = sorted(boundaries)
        for seg_start, seg_end in zip(
            ordered_bounds, ordered_bounds[1:], strict=False
        ):
            if seg_end <= seg_start:
                continue
            fx = next(
                (
                    item
                    for item in clip_windows
                    if item[0] <= seg_start and seg_end <= item[1]
                ),
                None,
            )
            update: dict[str, Any] = {
                "timeline_in_frame": seg_start,
                "source_in_frame": (
                    clip.source_in_frame + (seg_start - clip_start)
                ),
                "duration_frames": seg_end - seg_start,
            }
            if clear_group_key:
                update["av_group_key"] = ""
            if fx is not None and fx[3]:
                update["transform_keyframes"] = (
                    _fx_segment_keyframes(
                        fx[2], fx[3], seg_start, seg_end
                    )
                )
            elif clip.transform_keyframes:
                update["transform_keyframes"] = (
                    _remap_original_keyframes(clip, seg_start, seg_end)
                )
            new_clips.append(clip.model_copy(update=update))
    return v1_track.model_copy(update={"clips": new_clips})


def _video_z_band(z_hint: int) -> str:
    """Logical video band for a ``z_hint`` (see envelope contract)."""
    if z_hint <= 0:
        return "source"
    if z_hint <= 14:
        return "V2"
    if z_hint <= 25:
        return "V3"
    return "V4"


def _broll_guide_comment(provider: str, query: str) -> str:
    """B-roll guide text <= 60 chars, word-boundary, quotes closed."""
    if not query:
        return f"B-roll [{provider}]"
    prefix = f'B-roll [{provider}] "'
    budget = max(1, 60 - len(prefix) - 1)
    text = query.strip()
    if len(text) > budget:
        cut = text[:budget]
        if " " in cut:
            cut = cut.rsplit(" ", 1)[0]
        text = cut.rstrip()
    return f'{prefix}{text}"'


def _envelope_guides(
    video_entries: Sequence[tuple[str, AssetEntry]],
    camera_fx_items: Sequence[Any],
    profile: KdenliveProfile,
    *,
    max_guides: int = 80,
) -> list[KdenliveGuide]:
    """Native guides from manifests, capped prioritizing motion."""
    typed: list[tuple[int, int, str]] = []
    typed.append((0, 0, "00:00 Início"))
    for stage, entry in video_entries:
        if not entry.approved:
            continue
        pos = _frame_at(float(entry.start_sec), profile)
        if stage == "broll":
            meta = entry.meta or {}
            provider = str(
                meta.get("provider") or entry.provider or "local"
            )
            query = str(
                meta.get("query")
                or meta.get("search_query")
                or meta.get("anchor_word")
                or ""
            ).strip()
            comment = _broll_guide_comment(provider, query)
            typed.append((pos, 1, comment))
        elif stage == "motion":
            typed.append((pos, 2, f"Motion {entry.asset_id}"))
    for raw in camera_fx_items:
        if not isinstance(raw, dict):
            continue
        try:
            start_sec = float(raw.get("start_sec") or 0.0)
        except (TypeError, ValueError):
            continue
        effect = str(raw.get("effect") or "fx")
        typed.append(
            (_frame_at(start_sec, profile), 3, f"camera_fx {effect}")
        )
    priority = {0: 0, 2: 1, 3: 2, 1: 3}
    ordered = sorted(typed, key=lambda item: (priority[item[1]], item[0]))
    kept = ordered[:max_guides]
    guides = [
        KdenliveGuide(pos=pos, comment=comment, type=guide_type)
        for pos, guide_type, comment in kept
    ]
    return sorted(guides, key=lambda guide: guide.pos)

def _close_hide_v1_gaps(
    video_entries: list[tuple[str, AssetEntry]],
    *,
    hide_v1: bool,
    profile: KdenliveProfile,
) -> list[tuple[str, AssetEntry]]:
    """Close ``<= 0.25 s`` gaps between consecutive V2 B-rolls.

    With ``hide_v1`` there is no presenter underneath, so any
    gap renders as a black flash; extending the previous clip
    (bounded by its available source) and shifting the next
    clip earlier keeps V2 frame-contiguous (zero ``<blank>``).
    """
    if not hide_v1:
        return video_entries
    fps = profile.fps_num / max(1, profile.fps_den)
    result = list(video_entries)
    v2_ordered = sorted(
        (
            (index, entry)
            for index, (_stage, entry) in enumerate(result)
            if _video_z_band(entry.z_hint) == "V2"
        ),
        key=lambda item: (item[1].start_sec, item[0]),
    )
    for (prev_index, _prev), (curr_index, _curr) in zip(
        v2_ordered, v2_ordered[1:], strict=False
    ):
        prev_stage, prev = result[prev_index]
        curr_stage, curr = result[curr_index]
        gap = curr.start_sec - prev.end_sec
        if gap <= 0 or gap > 0.25:
            continue
        prev_meta = dict(prev.meta or {})
        asset_duration = _meta_int(prev_meta, "asset_duration_frames", 0)
        source_in = _meta_int(prev_meta, "source_in_frame", 0)
        if asset_duration > 0:
            available_end = prev.start_sec + max(
                0, asset_duration - source_in
            ) / fps
            new_end = min(curr.start_sec, available_end)
        else:
            new_end = curr.start_sec
        if new_end > prev.end_sec:
            prev = prev.model_copy(
                update={
                    "end_sec": round(float(new_end), 6),
                    "duration_sec": round(
                        float(new_end) - float(prev.start_sec), 6
                    ),
                }
            )
            result[prev_index] = (prev_stage, prev)
        remaining = curr.start_sec - new_end
        if remaining > 0:
            curr_meta = dict(curr.meta or {})
            curr_source_in = _meta_int(
                curr_meta, "source_in_frame", 0
            )
            shift_frames = int(round(remaining * fps))
            if curr_source_in >= shift_frames:
                curr_meta["source_in_frame"] = (
                    curr_source_in - shift_frames
                )
                curr = curr.model_copy(
                    update={
                        "start_sec": round(float(new_end), 6),
                        "duration_sec": round(
                            float(curr.end_sec) - float(new_end), 6
                        ),
                        "meta": curr_meta,
                    }
                )
                result[curr_index] = (curr_stage, curr)
    return result


def _strip_glued_v2_fades(
    video_entries: list[tuple[str, AssetEntry]],
) -> list[tuple[str, AssetEntry]]:
    """Drop black fades at glued B-roll seams on ``V2``.

    Consecutive V2 entries whose gap is ``<= 0.10 s`` (or entries
    with ``meta["transition"] == "cut"``) must not fade to/from
    black at the seam — otherwise back-to-back B-rolls flash
    black. Outer fades (first entry in, last entry out) and fades
    across real V1-visible gaps are preserved.
    """
    strip_in: set[int] = set()
    strip_out: set[int] = set()
    v2_ordered = sorted(
        (
            (index, entry)
            for index, (_stage, entry) in enumerate(video_entries)
            if _video_z_band(entry.z_hint) == "V2"
        ),
        key=lambda item: (item[1].start_sec, item[0]),
    )
    for (prev_index, prev), (curr_index, curr) in zip(
        v2_ordered, v2_ordered[1:], strict=False
    ):
        if abs(curr.start_sec - prev.end_sec) <= 0.10:
            strip_out.add(prev_index)
            strip_in.add(curr_index)
    result: list[tuple[str, AssetEntry]] = []
    for index, (stage, entry) in enumerate(video_entries):
        is_cut = str((entry.meta or {}).get("transition") or "") == "cut"
        if not (
            is_cut
            or index in strip_in
            or index in strip_out
        ):
            result.append((stage, entry))
            continue
        meta = dict(entry.meta or {})
        if is_cut or index in strip_in:
            meta["video_fade_in_frames"] = 0
            meta["fade_in_frames"] = 0
        if is_cut or index in strip_out:
            meta["video_fade_out_frames"] = 0
            meta["fade_out_frames"] = 0
        result.append(
            (stage, entry.model_copy(update={"meta": meta}))
        )
    return result


def compile_envelope_kdenlive(
    job_state_path: Path,
    output_kdenlive_path: Path,
    *,
    sequence_name: str = "Sequence 1",
    use_relative_inside_root: bool = False,
) -> Path:
    """Compile a cumulative Kdenlive project from a JobState envelope."""
    job_path = Path(job_state_path)
    job = read_json_model(job_path, JobState)
    base = _load_base_timeline(job, job_path)
    assets = [asset.model_copy(deep=True) for asset in base.assets]
    tracks = [track.model_copy(deep=True) for track in base.tracks]
    if job.hide_v1:
        tracks = [
            track.model_copy(update={"clips": []})
            if track.name == "V1" and track.kind == "video"
            else track
            for track in tracks
        ]
    used_asset_ids = {asset.asset_id for asset in assets}
    existing_names = {track.name for track in tracks}
    bin_asset_ids: dict[tuple[str, str], str] = {
        _bin_key(asset.kind, asset.path): asset.asset_id
        for asset in assets
    }
    subtitle_ass_path = ""
    video_entries: list[tuple[str, AssetEntry]] = []
    music_entries: list[tuple[str, AssetEntry]] = []
    sfx_entries: list[tuple[str, AssetEntry]] = []
    dialogue_gain_db: float | None = None
    dialogue_wav_raw: str = ""
    camera_fx_items: list[dict[str, Any]] = []

    for stage, raw_manifest in job.manifests.items():
        manifest_path = _resolve_from_job(job_path, raw_manifest)
        if not manifest_path.is_file():
            raise FileNotFoundError("manifest_missing")
        manifest = read_json_model(manifest_path, StageManifest)
        raw_camera_fx = manifest.meta.get("v1_camera_fx")
        if isinstance(raw_camera_fx, list):
            camera_fx_items.extend(
                item for item in raw_camera_fx if isinstance(item, dict)
            )
        stage = manifest.stage
        approved = [
            asset for asset in manifest.assets if asset.approved
        ]
        if stage == "captions":
            subtitle = next(
                (
                    asset
                    for asset in approved
                    if asset.kind == "subtitle"
                    and asset.path.lower().endswith(".ass")
                ),
                None,
            )
            if subtitle is not None:
                subtitle_ass_path = str(
                    Path(subtitle.path).expanduser().resolve()
                )
        elif stage in {"broll", "motion"}:
            for entry in approved:
                if _asset_kind(entry) in {"video", "image"}:
                    video_entries.append((stage, entry))
        elif stage == "audio":
            raw_dialogue_wav = manifest.meta.get("dialogue_wav_path")
            if isinstance(raw_dialogue_wav, str) and raw_dialogue_wav:
                dialogue_wav_raw = raw_dialogue_wav
            raw_gain = manifest.meta.get("dialogue_gain_db")
            if not isinstance(raw_gain, bool):
                try:
                    gain_value = float(raw_gain)  # type: ignore[arg-type]
                except (TypeError, ValueError):
                    gain_value = 0.0
                if math.isfinite(gain_value) and abs(gain_value) >= 0.05:
                    dialogue_gain_db = max(
                        -12.0,
                        min(18.0, gain_value),
                    )
            for entry in approved:
                if entry.kind == "music":
                    music_entries.append((stage, entry))
                elif entry.kind in {"sfx", "audio"}:
                    sfx_entries.append((stage, entry))

    if dialogue_gain_db is not None:
        for index, track in enumerate(tracks):
            if track.kind == "audio":
                tracks[index] = track.model_copy(
                    update={"gain_db": dialogue_gain_db}
                )
                break

    if dialogue_wav_raw:
        _apply_dialogue_wav(
            tracks,
            assets,
            wav_path=_resolve_from_job(job_path, dialogue_wav_raw),
            profile=base.profile,
            used_asset_ids=used_asset_ids,
            existing_names=existing_names,
            bin_asset_ids=bin_asset_ids,
        )

    assets_out: list[KdenliveAsset] = []
    music_tracks = _allocate_tracks(
        music_entries,
        kind="audio",
        prefix="A",
        profile=base.profile,
        used_asset_ids=used_asset_ids,
        existing_names=existing_names,
        assets_out=assets_out,
        bin_asset_ids=bin_asset_ids,
    )
    tracks.extend(music_tracks)
    assets.extend(assets_out)
    assets_out = []
    if sfx_entries and not music_entries and "A2" not in existing_names:
        existing_names.add("A2")
    sfx_tracks = _allocate_tracks(
        sfx_entries,
        kind="audio",
        prefix="A",
        profile=base.profile,
        used_asset_ids=used_asset_ids,
        existing_names=existing_names,
        assets_out=assets_out,
        bin_asset_ids=bin_asset_ids,
    )
    tracks.extend(sfx_tracks)
    assets.extend(assets_out)
    assets_out = []
    video_entries = sorted(
        video_entries,
        key=lambda item: (item[1].z_hint, item[1].start_sec, item[0]),
    )
    # Anticollision V2 x V3: B-roll clips overlapping motion
    # windows (unless allow_broll_overlap) are trimmed to the
    # longest free segment of >= 2.0 s, or suppressed entirely.
    _v3_windows = sorted(
        (float(entry.start_sec), float(entry.end_sec))
        for _stage, entry in video_entries
        if _video_z_band(entry.z_hint) == "V3"
        and not (entry.meta or {}).get("allow_broll_overlap")
    )
    if _v3_windows:
        _filtered: list[tuple[str, AssetEntry]] = []
        for _stage_name, _entry in video_entries:
            if _video_z_band(_entry.z_hint) != "V2":
                _filtered.append((_stage_name, _entry))
                continue
            _segments = subtract_windows(
                [(float(_entry.start_sec), float(_entry.end_sec))],
                _v3_windows,
            )
            if not any(
                _entry.start_sec < _we and _entry.end_sec > _ws
                for _ws, _we in _v3_windows
            ):
                _filtered.append((_stage_name, _entry))
                continue
            _segments = [
                seg for seg in _segments if seg[1] - seg[0] >= 2.0
            ]
            if not _segments:
                continue
            _seg_start, _seg_end = max(
                _segments, key=lambda seg: seg[1] - seg[0]
            )
            if (
                _seg_start == float(_entry.start_sec)
                and _seg_end == float(_entry.end_sec)
            ):
                _filtered.append((_stage_name, _entry))
                continue
            _meta = dict(_entry.meta or {})
            _meta["source_in_frame"] = int(
                _meta.get("source_in_frame") or 0
            ) + _frame_at(
                _seg_start - float(_entry.start_sec), base.profile
            )
            _filtered.append(
                (
                    _stage_name,
                    _entry.model_copy(
                        update={
                            "start_sec": _seg_start,
                            "end_sec": _seg_end,
                            "duration_sec": _seg_end - _seg_start,
                            "meta": _meta,
                        }
                    ),
                )
            )
        video_entries = _filtered
    video_entries = _close_hide_v1_gaps(
        video_entries, hide_v1=job.hide_v1, profile=base.profile
    )
    video_entries = _strip_glued_v2_fades(video_entries)
    # Logical bands: z 1..14 (B-roll) -> V2, 15..25 (graphics /
    # perspective / web_scroll / sign) -> V3, 26+ (presenter matte)
    # -> V4. Bands never share a bucket track; V4 is only allocated
    # when a >=26 entry exists. Overflow inside a band skips the
    # reserved names of the other bands.
    band_groups: dict[str, list[tuple[str, AssetEntry]]] = {
        "V2": [],
        "V3": [],
        "V4": [],
        "source": [],
    }
    for item in video_entries:
        band_groups[_video_z_band(item[1].z_hint)].append(item)
    reserved_video_names = {"V2", "V3", "V4"}
    for band in ("V2", "V3", "V4", "source"):
        band_entries = band_groups[band]
        if not band_entries:
            continue
        band_reserved = reserved_video_names - {band}
        band_tracks = _allocate_tracks(
            band_entries,
            kind="video",
            prefix="V",
            profile=base.profile,
            used_asset_ids=used_asset_ids,
            existing_names=existing_names,
            assets_out=assets_out,
            bin_asset_ids=bin_asset_ids,
            preferred_first_name=band if band != "source" else None,
            reserved_names=band_reserved,
        )
        tracks.extend(band_tracks)
    assets.extend(assets_out)

    if camera_fx_items:
        v1_index = next(
            (
                index
                for index, track in enumerate(tracks)
                if track.name == "V1" and track.kind == "video"
            ),
            next(
                (
                    index
                    for index, track in enumerate(tracks)
                    if track.kind == "video"
                ),
                None,
            ),
        )
        if v1_index is not None:
            tracks[v1_index] = _apply_v1_camera_fx(
                tracks[v1_index],
                camera_fx_items,
                base.profile,
                clear_group_key=not dialogue_wav_raw,
            )

    spec = KdenliveProjectSpec(
        profile=base.profile,
        assets=assets,
        tracks=tracks,
        subtitle_ass_path=subtitle_ass_path,
        sequence_name=sequence_name,
        guides=_envelope_guides(
            video_entries, camera_fx_items, base.profile
        ),
    )
    return compile_kdenlive_project(
        spec,
        Path(output_kdenlive_path),
        use_relative_inside_root=use_relative_inside_root,
    )
```

## File: vf-cut/src/vf_cut/mcp_server.py
```python
"""FastMCP server exposing the four vf-cut tools."""

from __future__ import annotations

import argparse
import asyncio
import hashlib
import inspect
import json
import os
import platform
import shutil
import sys
import tempfile
import threading
import time
from collections.abc import Callable, Sequence
from dataclasses import asdict
from datetime import UTC, datetime
from functools import wraps
from pathlib import Path
from typing import Any, Literal, get_type_hints

import numpy as np
from fastmcp import Context, FastMCP
from vf_core.contracts import (
    EditedTranscript,
    JobState,
    read_json_model,
    write_json_atomic,
)
from vf_core.envelope import canonical_final_kdenlive_path
from vf_core.ffmpeg import CoreMediaError, wrap_audio_to_black_mkv
from vf_core.melt import find_melt, render_kdenlive_mp4
from vf_core.profiles import load_channel_profile
from vf_core.progress import TaskProgress
from vf_core.transcript import locate_phrase as _core_locate_phrase
from vf_core.transcript import render_compact_script
from vf_core.video_cache import (
    clone_cached_base_job,
    compute_video_fingerprint,
    is_shared_cache_disabled,
    read_video_cache_index,
    record_base_export,
    resolve_video_cache_dir,
)
from vf_core.workspace import (
    ensure_project_layout,
    record_stage_metric,
    write_text_atomic,
)

from . import (  # noqa: F401
    __version__,
    aligner,
    nle,
    planner,
    planner_reports,
    verify,
)
from .asr import (
    build_hotwords,
    detect_cuda_available,
    extract_post_transcript_glossary_candidates,
    sample_clips_for_glossary,
    transcribe_clips,
)
from .clips import detect_atomic_clips
from .media import (
    NORM_VERSION,
    MediaError,
    ensure_analysis_assets,
    find_ffmpeg,
    find_ffprobe,
    load_wav_16k_float32,
    measure_loudness_details,
    probe_media,
    probe_nvenc,
    run_ffmpeg_safe,
)
from .models import (
    SAMPLE_RATE,
    AsrBackend,
    AtomicClip,
    ClipTrim,
    CutPlan,
    DiscardRange,
)

Aggressiveness = Literal["relaxed", "balanced", "tight"]
CutMode = Literal["hard", "j_cut", "l_cut"]
ExportTarget = Literal["kdenlive", "preview", "final"]

DEFAULT_EXPORT_TARGETS: tuple[ExportTarget, ...] = ("kdenlive",)

EXPORT_TARGETS: tuple[ExportTarget, ...] = ("kdenlive", "preview", "final")

mcp = FastMCP("vf-cut", version=__version__)
_PROGRESS_LOCK = threading.Lock()
_EXPORT_LOCKS: dict[str, threading.Lock] = {}
_EXPORT_LOCKS_GUARD = threading.Lock()


def _work_dir_lock(work: Path) -> threading.Lock:
    """Return the lock serializing exports for one ``work_dir``."""
    key = str(Path(work).expanduser().resolve())
    with _EXPORT_LOCKS_GUARD:
        lock = _EXPORT_LOCKS.get(key)
        if lock is None:
            lock = threading.Lock()
            _EXPORT_LOCKS[key] = lock
        return lock


def _safe_stderr(message: str) -> None:
    try:
        print(message, file=sys.stderr)
    except (UnicodeEncodeError, OSError):
        try:
            sys.stderr.write(
                message.encode("ascii", "replace").decode("ascii") + "\n"
            )
        except (UnicodeEncodeError, OSError):
            pass


def _write_progress(work: Path, stage: str, current: int, total: int) -> None:
    percent = round(100.0 * current / total, 1) if total > 0 else 0.0
    payload = {
        "stage": stage,
        "current": current,
        "total": total,
        "percent": percent,
        "updated_at": datetime.now(UTC).isoformat(),
    }
    with _PROGRESS_LOCK:
        work.mkdir(parents=True, exist_ok=True)
        temporary = work / ".progress.tmp"
        temporary.write_text(
            json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        os.replace(temporary, work / "progress.json")
    _safe_stderr(f"[vf-cut] {stage} {current}/{total}")


ProgressCallback = Callable[[str, int, int], None]


def _emit_progress(
    work: Path,
    stage: str,
    current: int,
    total: int,
    callback: ProgressCallback | None,
) -> None:
    _write_progress(work, stage, current, total)
    if callback is not None:
        callback(stage, current, total)


def _report_context_progress(
    loop: asyncio.AbstractEventLoop,
    ctx: Context | None,
    stage: str,
    current: int,
    total: int,
) -> None:
    if ctx is None:
        return
    try:
        future = asyncio.run_coroutine_threadsafe(
            ctx.report_progress(
                progress=float(current),
                total=float(total),
                message=stage,
            ),
            loop,
        )
        future.result(timeout=2.0)
    except Exception as exc:
        _safe_stderr(
            f"[vf-cut] progress warning: {type(exc).__name__}: {exc}"
        )


async def _run_with_progress(
    ctx: Context | None,
    fn: Callable[..., dict[str, object]],
    *args: object,
    **kwargs: object,
) -> dict[str, object]:
    loop = asyncio.get_running_loop()

    def progress(stage: str, current: int, total: int) -> None:
        _report_context_progress(loop, ctx, stage, current, total)

    kwargs["progress_cb"] = progress
    return await asyncio.to_thread(fn, *args, **kwargs)


_FIX_HINTS = {
    "merge_mode_requires_add_params": (
        "Use add_trim_clips/add_discard_clip_ids/add_confirm_* "
        "com update_mode='merge' ou troque para update_mode='replace'."
    ),
    "validation_error": "Revise os parametros da tool antes de repetir.",
    "file_not_found": "Confira o caminho do video/work_dir e rode cut_analyze.",
    "executable_not_found": (
        "Instale o FFmpeg/ffprobe e garanta que estao no PATH."
    ),
    "ffmpeg_timeout": (
        "Reduza a duracao/qualidade, feche outros processos ou aumente "
        "VF_CUT_FFMPEG_TIMEOUT."
    ),
    "render_cancelled": "Outro bloco falhou; corrija o erro e reinicie o export.",
    "media_error": "Leia stderr_tail, corrija o comando/arquivo e repita.",
    "output_file_locked": "Feche o MP4 no player e exporte novamente.",
    "insufficient_disk_space": "Libere espaco em disco antes de exportar.",
    "repetition_gate_blocked": (
        "Rode cut_plan e resolva residual_repetitions antes do cut_export."
    ),
    "destructive_drop_unconfirmed": (
        "Confirme os clipes únicos em confirm_drop_clip_ids ou restaure "
        "com remove_discard_clip_ids antes do cut_export."
    ),
    "verify_not_run": (
        "Rode cut_plan(verify_audio=True, dry_run=False) antes do cut_export."
    ),
    "verify_issues_pending": (
        "Resolva os silêncios e repetições em verify_script.md usando "
        "numbered_words e trim_clips/excise_ranges/discard_clip_ids; "
        "autocorreção (palavra trocada) NÃO pode ser liberada com "
        "confirm_verify_clip_ids; use a confirmação só para ênfase "
        "idêntica. Depois rode verify_audio=True de novo."
    ),
    "aligner_probe_failed": (
        "O forward CTC falhou. Rode uv sync --extra align, confira CUDA "
        "e o campo aligner.probe.error antes de analisar."
    ),
    "aligner_unavailable": (
        "Extra align indisponivel (torch/transformers/modelo). Rode "
        "uv sync --extra align antes de analisar."
    ),
    "vad_failed": (
        "O VAD nao detectou fala no audio sintetico de verificacao; "
        "confira FFmpeg/flite e rode cut_health novamente."
    ),
    "incomplete_transcript_read": (
        "Leia 100% dos blocos com cut_transcript(limit=40, overlap=5) "
        "antes de chamar cut_plan."
    ),
    "render_gate_failed": (
        "Verifique frames/duracao do preview e o plano de corte."
    ),
    "unsupported_export_target": (
        "Use apenas targets suportados: 'kdenlive' (padrao), "
        "'preview' ou 'final' (MP4 opt-in via melt)."
    ),
    "melt_missing": (
        "preview/final exigem melt (Kdenlive): instale o Kdenlive "
        "ou defina VF_MELT_PATH; o target 'kdenlive' nao precisa de melt."
    ),
    "internal_error": "Leia a mensagem de erro e os logs do servidor MCP.",
}


def _tool_error(fn: Callable[..., dict[str, object]], exc: Exception) -> dict[str, object]:
    if isinstance(exc, MediaError):
        code = exc.code or "media_error"
        payload: dict[str, object] = {
            "ok": False,
            "tool": fn.__name__,
            "error": f"{type(exc).__name__}: {exc}",
            "error_code": code,
            "fix_hint": _FIX_HINTS.get(code, _FIX_HINTS["internal_error"]),
        }
        for key in ("stage", "command_preview", "stderr_tail", "exit_code"):
            value = getattr(exc, key, None)
            if value:
                payload[key] = value
        return payload

    if isinstance(exc, FileNotFoundError):
        code = "file_not_found"
    elif isinstance(exc, PermissionError):
        code = "output_file_locked"
    elif isinstance(exc, ValueError) and (
        "merge_mode_requires_add_params" in str(exc)
    ):
        code = "merge_mode_requires_add_params"
    elif isinstance(exc, (ValueError, TypeError)):
        code = "validation_error"
    else:
        code = "internal_error"
    return {
        "ok": False,
        "tool": fn.__name__,
        "error": f"{type(exc).__name__}: {exc}",
        "error_code": code,
        "fix_hint": _FIX_HINTS.get(code, _FIX_HINTS["internal_error"]),
    }


def _resolved_tool_signature(
    fn: Callable[..., Any],
) -> tuple[inspect.Signature, dict[str, Any]]:
    try:
        signature = inspect.signature(fn, eval_str=True)
    except Exception:
        signature = inspect.signature(fn)
    try:
        hints = get_type_hints(fn, include_extras=True)
    except Exception:
        hints = {}
    return signature, hints


def tool_guard(fn: Callable[..., Any]) -> Callable[..., Any]:
    signature, hints = _resolved_tool_signature(fn)
    if inspect.iscoroutinefunction(fn):
        @wraps(fn)
        async def async_guarded(*args: object, **kwargs: object) -> object:
            try:
                return await fn(*args, **kwargs)
            except Exception as exc:
                return _tool_error(fn, exc)

        async_guarded.__signature__ = signature  # type: ignore[attr-defined]
        if hints:
            async_guarded.__annotations__ = hints
        return async_guarded

    @wraps(fn)
    def guarded(*args: object, **kwargs: object) -> dict[str, object]:
        try:
            return fn(*args, **kwargs)
        except Exception as exc:
            return _tool_error(fn, exc)

    guarded.__signature__ = signature  # type: ignore[attr-defined]
    if hints:
        guarded.__annotations__ = hints
    return guarded


def _write_json(path: Path, payload: object) -> None:
    path.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def _write_json_atomic(path: Path, payload: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    descriptor, temp_name = tempfile.mkstemp(
        prefix=f".{path.name}.",
        suffix=".tmp",
        dir=path.parent,
    )
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8") as handle:
            handle.write(
                json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
            )
        os.replace(temp_name, path)
    except Exception:
        try:
            os.unlink(temp_name)
        except OSError:
            pass
        raise


def _transcript_sha256(work: Path) -> str:
    return hashlib.sha256(
        (work / "transcript.json").read_bytes()
    ).hexdigest()


def _clip_ids_from_transcript(transcript: dict[str, object]) -> set[int]:
    clips = transcript.get("clips")
    if not isinstance(clips, list):
        return set()
    ids: set[int] = set()
    for clip in clips:
        if not isinstance(clip, dict):
            continue
        clip_id = clip.get("clip_id")
        if isinstance(clip_id, int) and not isinstance(clip_id, bool):
            ids.add(clip_id)
    return ids


def _read_state(work: Path) -> dict[str, object] | None:
    path = work / "read_state.json"
    if not path.is_file():
        return None
    try:
        payload = json.loads(path.read_text(encoding="utf-8-sig"))
    except (OSError, json.JSONDecodeError):
        return None
    return payload if isinstance(payload, dict) else None


def _state_read_ids(state: dict[str, object] | None) -> set[int]:
    if state is None:
        return set()
    raw = state.get("read_clip_ids", [])
    if not isinstance(raw, list):
        return set()
    return {
        item
        for item in raw
        if isinstance(item, int) and not isinstance(item, bool)
    }


def _reset_read_state(
    work: Path,
    transcript: dict[str, object],
) -> dict[str, object]:
    ids = _clip_ids_from_transcript(transcript)
    state: dict[str, object] = {
        "analysis_sha256": _transcript_sha256(work),
        "total_clips": len(ids),
        "read_clip_ids": [],
    }
    _write_json_atomic(work / "read_state.json", state)
    return state


def _record_read_state(
    work: Path,
    transcript: dict[str, object],
    clip_ids: Sequence[int],
    next_offset: int | None = None,
) -> dict[str, object]:
    all_ids = _clip_ids_from_transcript(transcript)
    sha = _transcript_sha256(work)
    state = _read_state(work)
    if (
        state is None
        or state.get("analysis_sha256") != sha
        or state.get("total_clips") != len(all_ids)
    ):
        read_ids: set[int] = set()
    else:
        read_ids = _state_read_ids(state) & all_ids
    read_ids.update(clip_id for clip_id in clip_ids if clip_id in all_ids)
    updated: dict[str, object] = {
        "analysis_sha256": sha,
        "total_clips": len(all_ids),
        "read_clip_ids": sorted(read_ids),
    }
    _write_json_atomic(work / "read_state.json", updated)
    return {
        "read": len(read_ids),
        "total": len(all_ids),
        "complete": read_ids == all_ids and next_offset is None,
    }


def _incomplete_read_payload(
    work: Path,
) -> dict[str, object] | None:
    transcript = _load_transcript(work)
    all_ids = _clip_ids_from_transcript(transcript)
    if not all_ids:
        return None
    state = _read_state(work)
    sha = _transcript_sha256(work)
    if (
        state is None
        or state.get("analysis_sha256") != sha
        or state.get("total_clips") != len(all_ids)
    ):
        read_ids: set[int] = set()
    else:
        read_ids = _state_read_ids(state) & all_ids
    missing = sorted(all_ids - read_ids)
    if not missing:
        return None
    ordered = sorted(all_ids)
    next_offset = ordered.index(missing[0])
    return {
        "ok": False,
        "error_code": "incomplete_transcript_read",
        "unread_count": len(missing),
        "next_unread_offset": next_offset,
        "fix_hint": (
            "Leia 100% dos blocos com "
            f"cut_transcript(offset={next_offset}, limit=40, overlap=5) "
            "antes de chamar cut_plan."
        ),
    }


def _manifest_matches(
    work: Path,
    video: Path,
    language: str,
    model_size: str,
    min_silence_ms: int,
    silence_threshold_db: float | None,
    non_speech_min_sec: float,
    non_speech_min_db: float,
    vad_threshold: float,
    initial_prompt: str,
    prompt_sha256: str | None = None,
    norm_version: str = NORM_VERSION,
    asr_backend: AsrBackend = "faster_whisper",
    hotwords: str | None = None,
) -> bool:
    expected_prompt_hash = prompt_sha256 or hashlib.sha256(
        initial_prompt.encode()
    ).hexdigest()
    manifest_path = work / "manifest.json"
    required = (
        work / "media.json",
        work / "analysis.json",
        work / "analysis_16k.wav",
        work / "rms_10ms.npy",
        work / "transcript.json",
        work / "clips.json",
    )
    if not manifest_path.is_file() or not all(path.is_file() for path in required):
        return False
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8-sig"))
    except (OSError, json.JSONDecodeError):
        return False
    stat = video.stat()
    return (
        manifest.get("version") == __version__
        and manifest.get("source_path") == str(video)
        and manifest.get("source_mtime_ns") == stat.st_mtime_ns
        and manifest.get("source_size") == stat.st_size
        and manifest.get("language") == language
        and manifest.get("model_size") == model_size
        and manifest.get("model_used", model_size) == model_size
        and bool(manifest.get("device_used"))
        and bool(manifest.get("compute_type"))
        and manifest.get("min_silence_ms") == min_silence_ms
        and manifest.get("silence_threshold_db") == silence_threshold_db
        and manifest.get("non_speech_min_sec") == non_speech_min_sec
        and manifest.get("non_speech_min_db") == non_speech_min_db
        and manifest.get("vad_threshold") == vad_threshold
        and manifest.get("asr_backend", "faster_whisper") == asr_backend
        and manifest.get("initial_prompt") == initial_prompt
        and manifest.get("prompt_sha256") == expected_prompt_hash
        and manifest.get("hotwords_used") == hotwords
        and manifest.get("norm_version") == norm_version
    )


def _load_transcript(work: Path) -> dict[str, object]:
    path = work / "transcript.json"
    if not path.is_file():
        raise FileNotFoundError(
            f"transcript.json not found in {work}; run cut_analyze first"
        )
    payload = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(payload, dict):
        raise ValueError("transcript.json must contain an object")
    return payload


def _av_start_offset_sec(info: object) -> float:
    return float(
        getattr(info, "audio_start_time_sec", 0.0)
        or 0.0
    ) - float(
        getattr(info, "video_start_time_sec", 0.0)
        or 0.0
    )


def _raw_clips_cache_key(
    video: Path,
    *,
    min_silence_ms: int,
    silence_threshold_db: float | None,
    av_start_offset_sec: float,
) -> dict[str, object]:
    stat = video.stat()
    return {
        "version": __version__,
        "source_size": stat.st_size,
        "source_mtime_ns": stat.st_mtime_ns,
        "norm_version": NORM_VERSION,
        "min_silence_ms": min_silence_ms,
        "silence_threshold_db": silence_threshold_db,
        "av_start_offset_sec": round(float(av_start_offset_sec), 6),
    }


def _load_or_detect_raw_clips(
    video: Path,
    work: Path,
    audio: np.ndarray,
    rms: np.ndarray,
    *,
    min_silence_ms: int,
    silence_threshold_db: float | None,
    non_speech_min_sec: float,
    non_speech_min_db: float,
    vad_threshold: float,
    av_start_offset_sec: float,
) -> list[AtomicClip]:
    cache_path = work / "raw_clips.json"
    key = _raw_clips_cache_key(
        video,
        min_silence_ms=min_silence_ms,
        silence_threshold_db=silence_threshold_db,
        av_start_offset_sec=av_start_offset_sec,
    )
    if cache_path.is_file():
        try:
            payload = json.loads(
                cache_path.read_text(encoding="utf-8-sig")
            )
            raw = payload.get("clips") if isinstance(payload, dict) else None
            if (
                isinstance(payload, dict)
                and isinstance(raw, list)
                and all(payload.get(name) == value for name, value in key.items())
            ):
                return [
                    AtomicClip.model_validate(item)
                    for item in raw
                ]
        except (OSError, json.JSONDecodeError, ValueError):
            pass

    clips = detect_atomic_clips(
        audio,
        rms,
        min_silence_ms=min_silence_ms,
        silence_threshold_db=silence_threshold_db,
        non_speech_min_sec=non_speech_min_sec,
        non_speech_min_db=non_speech_min_db,
        vad_threshold=vad_threshold,
        av_start_offset_sec=av_start_offset_sec,
    )
    _write_json(
        cache_path,
        {
            **key,
            "clips": [clip.model_dump(mode="json") for clip in clips],
        },
    )
    return clips


_AUDIO_ONLY_EXTENSIONS = {".wav", ".mp3", ".m4a", ".flac", ".ogg", ".opus"}


def _is_pure_audio_input(path: Path) -> bool:
    """True for audio-only containers (no video stream)."""
    if path.suffix.casefold() in _AUDIO_ONLY_EXTENSIONS:
        return True
    try:
        from vf_core.ffmpeg import probe_media as _core_probe

        info = _core_probe(path)
        return bool(info.has_audio and not info.has_video)
    except Exception:  # noqa: BLE001 - probe is best-effort here
        return False


def _canvas_for_audio(source: Path, work: Path) -> Path:
    """Black-video canvas for pure audio (cached by mtime)."""
    canvas = work / f".{source.stem}_canvas.mkv"
    if canvas.is_file() and canvas.stat().st_mtime >= source.stat().st_mtime:
        return canvas
    return wrap_audio_to_black_mkv(source, canvas)


def _shared_cache_enabled() -> bool:
    return not is_shared_cache_disabled()


def _shared_cut_work(video: Path) -> Path:
    return resolve_video_cache_dir(video) / "cut_work"


_SHARED_CUT_FILES = (
    "transcript.json",
    "clips.json",
    "analysis.json",
    "manifest.json",
    "media.json",
    "analysis_16k.wav",
    "rms_10ms.npy",
)


def _hydrate_shared_cut_cache(
    work: Path,
    video: Path,
    *,
    language: str,
    model_size: str,
    asr_backend: str,
) -> bool:
    """Copy a matching shared-cache analysis into ``work`` (no Whisper)."""
    if not _shared_cache_enabled():
        return False
    shared = _shared_cut_work(video)
    if shared.resolve() == work.resolve():
        return False
    meta_path = shared / "cut_cache_meta.json"
    if not meta_path.is_file():
        return False
    try:
        meta = json.loads(meta_path.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError, json.JSONDecodeError):
        return False
    if not isinstance(meta, dict):
        return False
    if (
        meta.get("video_fingerprint")
        != compute_video_fingerprint(video)
        or meta.get("language") != language
        or meta.get("model_size") != model_size
        or meta.get("asr_backend") != asr_backend
    ):
        return False
    if not all((shared / name).is_file() for name in _SHARED_CUT_FILES):
        return False
    work.mkdir(parents=True, exist_ok=True)
    for name in _SHARED_CUT_FILES:
        shutil.copy2(shared / name, work / name)
    return True


def _mirror_cut_cache_to_shared(
    work: Path,
    video: Path,
    *,
    language: str,
    model_size: str,
    asr_backend: str,
) -> None:
    """Mirror a finished work-dir analysis into the shared cache."""
    if not _shared_cache_enabled():
        return
    shared = _shared_cut_work(video)
    if shared.resolve() == work.resolve():
        shared.mkdir(parents=True, exist_ok=True)
    else:
        shared.mkdir(parents=True, exist_ok=True)
        for name in _SHARED_CUT_FILES:
            source = work / name
            if source.is_file():
                shutil.copy2(source, shared / name)
    write_text_atomic(
        shared / "cut_cache_meta.json",
        json.dumps(
            {
                "video_fingerprint": compute_video_fingerprint(video),
                "language": language,
                "model_size": model_size,
                "asr_backend": asr_backend,
            },
            ensure_ascii=False,
            indent=2,
        )
        + "\n",
    )


def _analyze_impl(
    video_path: str,
    work_dir: str = "",
    language: str = "pt",
    model_size: str = "large-v3",
    force: bool = False,
    initial_prompt: str = "",
    glossary: list[str] | None = None,
    topic: str = "",
    asr_backend: AsrBackend = "faster_whisper",
    min_silence_ms: int = 220,
    silence_threshold_db: float | None = None,
    non_speech_min_sec: float = 1.2,
    non_speech_min_db: float = -24.0,
    vad_threshold: float = 0.30,
    progress_cb: ProgressCallback | None = None,
    sample_only: bool = False,
    channel_profile: str = "",
) -> dict[str, object]:
    video = Path(video_path).resolve()
    if not video.is_file():
        raise FileNotFoundError(f"video not found: {video}")
    if str(work_dir).strip():
        work = Path(work_dir).resolve()
    elif _shared_cache_enabled():
        work = _shared_cut_work(video)
    else:
        work = (Path.cwd() / "cut_work").resolve()
    _is_shared_work = _shared_cache_enabled() and work == _shared_cut_work(
        video
    )
    work.mkdir(parents=True, exist_ok=True)
    glossary_terms = [term for term in (glossary or []) if term.strip()]
    if channel_profile:
        try:
            profile = load_channel_profile(channel_profile)
        except ValueError:
            profile = None
        if profile is not None:
            for term in profile.default_glossary:
                if term and term not in glossary_terms:
                    glossary_terms.append(term)
    audio_only_input = _is_pure_audio_input(video)
    if audio_only_input:
        video = _canvas_for_audio(video, work)
    resolved_prompt = initial_prompt.strip()
    hotwords_used = build_hotwords(glossary_terms, topic)
    prompt_sha256 = hashlib.sha256(
        f"{resolved_prompt}\0{hotwords_used or ''}".encode()
    ).hexdigest()
    task_progress = TaskProgress(work, "analyze", 3)
    _emit_progress(work, "analyze", 0, 3, progress_cb)
    task_progress.update(0, "analyze")
    analysis_path = work / "analysis.json"

    if sample_only:
        assets = ensure_analysis_assets(video, work, force=force)
        info = assets.media
        audio = load_wav_16k_float32(assets.wav_path)
        rms = np.load(assets.rms_path, allow_pickle=False)
        av_offset = _av_start_offset_sec(info)
        clips = _load_or_detect_raw_clips(
            video,
            work,
            audio,
            rms,
            min_silence_ms=min_silence_ms,
            silence_threshold_db=silence_threshold_db,
            non_speech_min_sec=non_speech_min_sec,
            non_speech_min_db=non_speech_min_db,
            vad_threshold=vad_threshold,
            av_start_offset_sec=av_offset,
        )
        sample = sample_clips_for_glossary(
            clips,
            audio,
            language=language,
            model_size=model_size,
            asr_backend=asr_backend,
        )
        sample_text = str(sample.get("sample_text") or "")
        pseudo_clips = (
            [{"kind": "speech", "text": sample_text}]
            if sample_text.strip()
            else []
        )
        post_candidates = extract_post_transcript_glossary_candidates(
            pseudo_clips,  # type: ignore[arg-type]
            glossary_terms,
        )
        _emit_progress(work, "analyze", 3, 3, progress_cb)
        task_progress.update(3, "analyze")
        return {
            "ok": True,
            "sample_only": True,
            "post_glossary_candidates": post_candidates,
            "cached": assets.cached,
            "work_dir": str(work),
            "analysis_json": str(assets.analysis_json),
            "transcript_path": None,
            "clips_path": None,
            "duration_sec": info.duration_sec,
            "detected_clip_count": len(clips),
            "speech_clip_count": sum(
                clip.kind == "speech" for clip in clips
            ),
            "av_start_offset_sec": av_offset,
            "model_size": model_size,
            "language": language,
            "asr_backend": asr_backend,
            **sample,
        }

    reused_shared = False
    if not force:
        reused_shared = _hydrate_shared_cut_cache(
            work,
            video,
            language=language,
            model_size=model_size,
            asr_backend=asr_backend,
        )
    if not force and _manifest_matches(
        work,
        video,
        language,
        model_size,
        min_silence_ms,
        silence_threshold_db,
        non_speech_min_sec,
        non_speech_min_db,
        vad_threshold,
        resolved_prompt,
        prompt_sha256,
        NORM_VERSION,
        asr_backend=asr_backend,
        hotwords=hotwords_used,
    ):
        transcript = _load_transcript(work)
        clips_payload = transcript.get("clips", [])
        if not isinstance(clips_payload, list):
            clips_payload = []
        analysis_payload: dict[str, object] = {}
        if analysis_path.is_file():
            try:
                loaded = json.loads(
                    analysis_path.read_text(encoding="utf-8-sig")
                )
                if isinstance(loaded, dict):
                    analysis_payload = loaded
            except (OSError, json.JSONDecodeError):
                analysis_payload = {}
        device_used = str(
            analysis_payload.get("device_used")
            or transcript.get("device_used")
            or transcript.get("device")
            or ""
        )
        speech_count = sum(
            item.get("kind", "speech") == "speech"
            for item in clips_payload
            if isinstance(item, dict)
        )
        post_candidates = extract_post_transcript_glossary_candidates(
            clips_payload,  # type: ignore[arg-type]
            glossary_terms,
        )
        _emit_progress(work, "analyze", 3, 3, progress_cb)
        task_progress.update(3, "analyze")
        _mirror_cut_cache_to_shared(
            work,
            video,
            language=language,
            model_size=model_size,
            asr_backend=asr_backend,
        )
        return {
            "ok": True,
            "reused_from_shared_cache": bool(
                reused_shared or _is_shared_work
            ),
            "cached": True,
            "post_glossary_candidates": post_candidates,
            "work_dir": str(work),
            "analysis_json": str(analysis_path),
            "clips_path": str(work / "clips.json"),
            "clip_count": len(clips_payload),
            "speech_clip_count": speech_count,
            "non_speech_clip_count": len(clips_payload) - speech_count,
            "model_size": model_size,
            "model_used": str(
                analysis_payload.get("model_used") or model_size
            ),
            "language": str(transcript.get("language") or language),
            "device": device_used,
            "device_used": device_used,
            "device_requested": analysis_payload.get("device_requested"),
            "cuda_fallback_reason": analysis_payload.get(
                "cuda_fallback_reason"
            ),
            "asr_backend": transcript.get("asr_backend", asr_backend),
            "min_silence_ms": min_silence_ms,
            "silence_threshold_db": silence_threshold_db,
            "non_speech_min_sec": non_speech_min_sec,
            "non_speech_min_db": non_speech_min_db,
            "vad_threshold": vad_threshold,
            "editorial_counts": transcript.get("editorial_counts", {}),
            "hotwords_used": transcript.get("hotwords_used"),
            "initial_prompt": resolved_prompt,
            "initial_prompt_used": resolved_prompt,
            "prompt_sha256": prompt_sha256,
            "norm_version": NORM_VERSION,
            "input_lufs": float(
                analysis_payload.get("input_lufs", 0.0) or 0.0
            ),
            "applied_gain_db": float(
                analysis_payload.get("applied_gain_db", 0.0) or 0.0
            ),
            "output_lufs": float(
                analysis_payload.get("output_lufs", 0.0) or 0.0
            ),
        }

    assets = ensure_analysis_assets(video, work, force=force)
    _emit_progress(work, "analyze", 1, 3, progress_cb)
    task_progress.update(1, "analyze")
    info = assets.media
    audio = load_wav_16k_float32(assets.wav_path)
    rms = np.load(assets.rms_path, allow_pickle=False)
    clips = _load_or_detect_raw_clips(
        video,
        work,
        audio,
        rms,
        min_silence_ms=min_silence_ms,
        silence_threshold_db=silence_threshold_db,
        non_speech_min_sec=non_speech_min_sec,
        non_speech_min_db=non_speech_min_db,
        vad_threshold=vad_threshold,
        av_start_offset_sec=_av_start_offset_sec(info),
    )
    transcription = transcribe_clips(
        clips,
        audio,
        language=language,
        model_size=model_size,
        asr_backend=asr_backend,
        glossary=glossary_terms,
        topic=topic,
        initial_prompt=resolved_prompt,
    )
    clips_out = transcription.clips
    clips_payload = [
        clip.model_dump(mode="json") for clip in clips_out
    ]
    speech_count = sum(clip.kind == "speech" for clip in clips_out)
    editorial_counts = transcription.editorial_counts
    transcript = {
        "version": "3.3",
        "clips": clips_payload,
        "clip_count": len(clips_out),
        "speech_clip_count": speech_count,
        "non_speech_clip_count": len(clips_out) - speech_count,
        "language": transcription.language,
        "language_probability": transcription.language_probability,
        "duration_sec": transcription.duration_sec,
        "model_size": transcription.model_size,
        "model_used": transcription.model_size,
        "device": transcription.device_used,
        "device_used": transcription.device_used,
        "device_requested": transcription.device_requested,
        "cuda_fallback_reason": transcription.cuda_fallback_reason,
        "compute_type": transcription.compute_type,
        "asr_backend": asr_backend,
        "min_silence_ms": min_silence_ms,
        "silence_threshold_db": silence_threshold_db,
        "non_speech_min_sec": non_speech_min_sec,
        "non_speech_min_db": non_speech_min_db,
        "vad_threshold": vad_threshold,
        "editorial_counts": editorial_counts,
        "hotwords_used": hotwords_used,
        "initial_prompt": resolved_prompt,
        "prompt_sha256": prompt_sha256,
        "norm_version": NORM_VERSION,
        "input_lufs": assets.input_lufs,
        "applied_gain_db": assets.applied_gain_db,
        "output_lufs": assets.output_lufs,
    }
    _write_json(work / "transcript.json", transcript)
    _write_json(
        work / "clips.json",
        {"version": "3.3", "clips": clips_payload},
    )
    _reset_read_state(work, transcript)
    _emit_progress(work, "analyze", 3, 3, progress_cb)
    task_progress.update(3, "analyze")

    analysis_payload = json.loads(
        assets.analysis_json.read_text(encoding="utf-8-sig")
    )
    analysis_payload.update(
        {
            "version": __version__,
            "model_size": transcription.model_size,
            "model_used": transcription.model_size,
            "device_used": transcription.device_used,
            "device_requested": transcription.device_requested,
            "cuda_fallback_reason": transcription.cuda_fallback_reason,
            "compute_type": transcription.compute_type,
            "clip_count": len(clips_out),
            "speech_clip_count": speech_count,
            "non_speech_clip_count": len(clips_out) - speech_count,
            "language": transcription.language,
            "editorial_counts": editorial_counts,
            "min_silence_ms": min_silence_ms,
            "silence_threshold_db": silence_threshold_db,
            "non_speech_min_sec": non_speech_min_sec,
            "non_speech_min_db": non_speech_min_db,
            "vad_threshold": vad_threshold,
            "asr_backend": asr_backend,
            "hotwords_used": hotwords_used,
            "initial_prompt": resolved_prompt,
            "initial_prompt_used": resolved_prompt,
            "prompt_sha256": prompt_sha256,
            "norm_version": NORM_VERSION,
            "input_lufs": assets.input_lufs,
            "applied_gain_db": assets.applied_gain_db,
            "output_lufs": assets.output_lufs,
            "cache_hit": False,
            "transcript_path": str(work / "transcript.json"),
            "clips_path": str(work / "clips.json"),
            "manifest_path": str(work / "manifest.json"),
        }
    )
    _write_json(assets.analysis_json, analysis_payload)
    _write_json(work / "analysis_cache.json", analysis_payload)

    stat = video.stat()
    _write_json(
        work / "manifest.json",
        {
            "version": __version__,
            "source_path": str(video),
            "source_mtime_ns": stat.st_mtime_ns,
            "source_size": stat.st_size,
            "language": language,
            "model_size": model_size,
            "model_used": transcription.model_size,
            "device": transcription.device_used,
            "device_used": transcription.device_used,
            "device_requested": transcription.device_requested,
            "cuda_fallback_reason": transcription.cuda_fallback_reason,
            "compute_type": transcription.compute_type,
            "analysis_json": str(assets.analysis_json),
            "min_silence_ms": min_silence_ms,
            "silence_threshold_db": silence_threshold_db,
            "non_speech_min_sec": non_speech_min_sec,
            "non_speech_min_db": non_speech_min_db,
            "vad_threshold": vad_threshold,
            "asr_backend": asr_backend,
            "hotwords_used": hotwords_used,
            "initial_prompt": resolved_prompt,
            "prompt_sha256": prompt_sha256,
            "norm_version": NORM_VERSION,
            "input_lufs": assets.input_lufs,
            "applied_gain_db": assets.applied_gain_db,
            "output_lufs": assets.output_lufs,
            "clip_count": len(clips_out),
            "speech_clip_count": speech_count,
            "non_speech_clip_count": len(clips_out) - speech_count,
            "editorial_counts": editorial_counts,
            "glossary": glossary_terms,
            "channel_profile": channel_profile,
            "audio_only": audio_only_input,
        },
    )

    _mirror_cut_cache_to_shared(
        work,
        video,
        language=language,
        model_size=model_size,
        asr_backend=asr_backend,
    )
    return {
        "ok": True,
        "reused_from_shared_cache": False,
        "cached": False,
        "post_glossary_candidates": (
            extract_post_transcript_glossary_candidates(
                clips_out,
                glossary_terms,
            )
        ),
        "work_dir": str(work),
        "analysis_json": str(assets.analysis_json),
        "clips_path": str(work / "clips.json"),
        "duration_sec": info.duration_sec,
        "clip_count": len(clips_out),
        "speech_clip_count": speech_count,
        "non_speech_clip_count": len(clips_out) - speech_count,
        "model_size": transcription.model_size,
        "model_used": transcription.model_size,
        "device": transcription.device_used,
        "device_used": transcription.device_used,
        "device_requested": transcription.device_requested,
        "cuda_fallback_reason": transcription.cuda_fallback_reason,
        "compute_type": transcription.compute_type,
        "language": transcription.language,
        "asr_backend": asr_backend,
        "min_silence_ms": min_silence_ms,
        "silence_threshold_db": silence_threshold_db,
        "non_speech_min_sec": non_speech_min_sec,
        "non_speech_min_db": non_speech_min_db,
        "vad_threshold": vad_threshold,
        "editorial_counts": editorial_counts,
        "hotwords_used": hotwords_used,
        "initial_prompt": resolved_prompt,
        "initial_prompt_used": resolved_prompt,
        "prompt_sha256": prompt_sha256,
        "norm_version": NORM_VERSION,
        "input_lufs": assets.input_lufs,
        "applied_gain_db": assets.applied_gain_db,
        "output_lufs": assets.output_lufs,
    }


def _reuse_or_status_impl(
    video_path: str,
    output_dir: str = "",
    channel_profile: str = "",
    aggressiveness: str = "tight",
    cut_mode: str = "hard",
) -> dict[str, object]:
    """Report shared-cache status; optionally clone a verified base."""
    video = Path(video_path).expanduser().resolve()
    if not video.is_file():
        raise FileNotFoundError(f"video not found: {video}")
    fingerprint = compute_video_fingerprint(video)
    cache_dir = resolve_video_cache_dir(video)
    if is_shared_cache_disabled():
        return {
            "ok": False,
            "hit": False,
            "reason": "shared_cache_disabled",
            "cache_dir": str(cache_dir),
            "video_fingerprint": fingerprint,
            "bases": [],
        }
    index = read_video_cache_index(cache_dir)
    bases = index.get("bases") if isinstance(index, dict) else []
    if not isinstance(bases, list):
        bases = []
    hit = any(
        isinstance(entry, dict)
        and entry.get("video_fingerprint") == fingerprint
        and entry.get("aggressiveness") == aggressiveness
        and entry.get("cut_mode") == cut_mode
        and entry.get("verify_passed") is True
        for entry in bases
    )
    payload: dict[str, object] = {
        "ok": True,
        "video_fingerprint": fingerprint,
        "cache_dir": str(cache_dir),
        "bases": bases,
        "hit": hit,
    }
    if output_dir:
        cloned = clone_cached_base_job(
            video,
            Path(output_dir),
            channel_profile=channel_profile or "default",
            aggressiveness=aggressiveness,
            cut_mode=cut_mode,
        )
        payload["clone"] = cloned
        payload["hit"] = bool(cloned.get("hit"))
        payload["job_state_path"] = str(
            cloned.get("job_state_path") or ""
        )
    return payload


def _compact_clip_words(clip: dict[str, object]) -> list[dict[str, object]]:
    words = clip.get("words", [])
    if not isinstance(words, list):
        return []
    compact: list[dict[str, object]] = []
    for index, word in enumerate(words):
        if not isinstance(word, dict):
            continue
        compact.append(
            {
                "index": word.get("index", index),
                "word": word.get("text", ""),
                "start_sec": int(word.get("start_sample", 0)) / SAMPLE_RATE,
                "end_sec": int(word.get("end_sample", 0)) / SAMPLE_RATE,
            }
        )
    return compact


_NUMBERED_WORD_FLAGS = frozenset(
    {"INTERNAL_RESTART", "INTERNAL_STUTTER", "RETAKE_CANDIDATE"}
)
_NUMBERED_WORDS_MAX = 80


def _numbered_words(clip: dict[str, object]) -> str:
    words = clip.get("words", [])
    if not isinstance(words, list):
        return ""
    parts: list[str] = []
    for position, word in enumerate(words):
        if not isinstance(word, dict):
            continue
        text = str(word.get("text", "")).strip()
        if not text:
            continue
        index = word.get("index", position)
        if isinstance(index, bool) or not isinstance(index, int):
            index = position
        parts.append(f"{index}:{text}")
        if len(parts) >= _NUMBERED_WORDS_MAX:
            break
    return " ".join(parts)


def _transcript_impl(
    work_dir: str,
    offset: int,
    limit: int,
    include_words: bool = False,
    overlap: int | None = None,
    only_flagged: bool = False,
) -> dict[str, object]:
    if offset < 0:
        raise ValueError("offset must be >= 0")
    if not 1 <= limit <= 1000:
        raise ValueError("limit must be in 1..1000")
    if overlap is None:
        overlap = min(5, max(0, limit - 1))
    if overlap < 0 or overlap >= limit:
        raise ValueError("overlap must be >= 0 and < limit")
    work = Path(work_dir).resolve()
    transcript = _load_transcript(work)
    clips_payload = transcript.get("clips")
    if isinstance(clips_payload, list):
        total = len(clips_payload)
        if only_flagged:
            source_clips = [
                clip
                for clip in clips_payload
                if isinstance(clip, dict)
                and isinstance(clip.get("flags"), list)
                and bool(clip.get("flags"))
            ]
        else:
            source_clips = list(clips_payload)
        page = source_clips[offset : offset + limit]
        next_offset = (
            max(offset + 1, offset + limit - overlap)
            if offset + limit < len(source_clips)
            else None
        )
        compact_clips: list[dict[str, object]] = []
        filler_count = 0
        for clip in page:
            if not isinstance(clip, dict):
                continue
            flags = clip.get("flags", [])
            if not isinstance(flags, list):
                flags = []
            if "FILLER" in flags:
                filler_count += 1
            start_sample = int(clip.get("start_sample", 0))
            end_sample = int(clip.get("end_sample", start_sample))
            words = clip.get("words", [])
            if not isinstance(words, list):
                words = []
            compact_clip: dict[str, object] = {
                "clip_id": clip.get("clip_id"),
                "kind": clip.get("kind", "speech"),
                "start_sec": round(start_sample / SAMPLE_RATE, 3),
                "end_sec": round(end_sample / SAMPLE_RATE, 3),
                "duration_sec": round(
                    (end_sample - start_sample) / SAMPLE_RATE, 3
                ),
                "text": clip.get("text", ""),
                "flags": flags,
                "retake_group": clip.get("retake_group"),
                "word_count": len(words),
            }
            if include_words:
                compact_clip["words"] = _compact_clip_words(clip)
            elif words and (
                only_flagged
                or any(
                    flag in _NUMBERED_WORD_FLAGS for flag in flags
                )
            ):
                numbered = _numbered_words(clip)
                if numbered:
                    compact_clip["numbered_words"] = numbered
            compact_clips.append(compact_clip)
        next_step = None
        if filler_count:
            next_step = (
                f"Encontrados {filler_count} clipes [FILLER]. Por padrao "
                "MANTENHA-OS; pergunte antes de descartar."
            )
        page_ids = [
            int(item["clip_id"])
            for item in compact_clips
            if isinstance(item.get("clip_id"), int)
            and not isinstance(item.get("clip_id"), bool)
        ]
        if only_flagged:
            # Filtered review reads must never advance the
            # require_full_read gate: report current progress
            # without recording anything.
            _all_ids = _clip_ids_from_transcript(transcript)
            _state = _read_state(work)
            _sha = _transcript_sha256(work)
            if (
                _state is None
                or _state.get("analysis_sha256") != _sha
                or _state.get("total_clips") != len(_all_ids)
            ):
                _read_ids: set[int] = set()
            else:
                _read_ids = _state_read_ids(_state) & _all_ids
            read_progress = {
                "read": len(_read_ids),
                "total": len(_all_ids),
                "complete": _read_ids == _all_ids
                and next_offset is None
                and not only_flagged,
            }
            if _read_ids == _all_ids and _all_ids:
                read_progress["complete"] = True
        else:
            read_progress = _record_read_state(
                work, transcript, page_ids, next_offset
            )
        payload: dict[str, object] = {
            "ok": True,
            "time_unit": "seconds",
            "sample_rate": SAMPLE_RATE,
            "clips": compact_clips,
            "total": total,
            "offset": offset,
            "limit": limit,
            "next_offset": next_offset,
            "filler_count": filler_count,
            "read_progress": read_progress,
            "next_step": next_step,
        }
        if only_flagged:
            payload["filtered_only_flagged"] = True
            payload["total_flagged"] = len(source_clips)
        if offset == 0:
            payload["editorial_counts"] = transcript.get(
                "editorial_counts", {}
            )
            payload["hotwords_used"] = transcript.get("hotwords_used")
        return payload

    raise planner.PlannerError(
        "transcript.json v3.3 requires clips; "
        "rerun cut_analyze with force=True"
    )


def _validate_trim_word_proofs(trims: Sequence[ClipTrim]) -> None:
    for trim in trims:
        if (
            trim.trim_start_at_word_index is not None
            and not trim.expected_start_word
        ):
            raise ValueError(
                "trim_clips require expected_start_word when "
                "trim_start_at_word_index is set; read "
                "cut_transcript(include_words=True) before trimming"
            )
        if (
            trim.trim_end_before_word_index is not None
            and not trim.expected_end_before_word
        ):
            raise ValueError(
                "trim_clips require expected_end_before_word when "
                "trim_end_before_word_index is set; read "
                "cut_transcript(include_words=True) before trimming"
            )
        for excision in trim.excise_ranges:
            if not excision.expected_start_word:
                raise ValueError(
                    "trim_clips excise_ranges require "
                    "expected_start_word; read "
                    "cut_transcript(include_words=True) before trimming"
                )
            if not excision.expected_end_before_word:
                raise ValueError(
                    "trim_clips excise_ranges require "
                    "expected_end_before_word; read "
                    "cut_transcript(include_words=True) before trimming"
                )


def _split_verify_repetitions(
    plan: CutPlan,
) -> tuple[list[dict[str, object]], list[dict[str, object]]]:
    summary = plan.verify_summary
    if summary is None:
        return [], []
    confirmed_ids = set(plan.confirm_verify_clip_ids)
    pending: list[dict[str, object]] = []
    confirmed: list[dict[str, object]] = []
    for item in summary.heard_repetitions:
        if (
            item.get("autocorrection") is True
            and item.get("discard_range_suggestion")
        ):
            pending.append(item)
            continue
        clip_ids = item.get("clip_ids")
        if not isinstance(clip_ids, list):
            clip_ids = []
        if any(clip_id in confirmed_ids for clip_id in clip_ids):
            confirmed.append(item)
        else:
            pending.append(item)
    return pending, confirmed


def _unconfirmed_verify_repetitions(
    plan: CutPlan,
) -> list[dict[str, object]]:
    pending, _confirmed = _split_verify_repetitions(plan)
    return pending


def _verify_passed(plan: CutPlan) -> bool:
    summary = plan.verify_summary
    if (
        summary is None
        or summary.plan_signature != verify.compute_plan_signature(plan)
    ):
        return False
    if summary.dead_silences_count or summary.dead_silences:
        return False
    return not _unconfirmed_verify_repetitions(plan)


def _verify_gate_payload(plan: CutPlan) -> dict[str, object] | None:
    summary = plan.verify_summary
    if (
        summary is None
        or summary.plan_signature != verify.compute_plan_signature(plan)
    ):
        return {
            "ok": False,
            "error_code": "verify_not_run",
            "fix_hint": _FIX_HINTS["verify_not_run"],
        }
    pending_repetitions = _unconfirmed_verify_repetitions(plan)
    if summary.dead_silences_count or summary.dead_silences:
        pending_dead = list(summary.dead_silences)
    else:
        pending_dead = []
    if pending_dead or pending_repetitions:
        return {
            "ok": False,
            "error_code": "verify_issues_pending",
            "pending_dead_silences": pending_dead,
            "pending_heard_repetitions": pending_repetitions,
            "fix_hint": _FIX_HINTS["verify_issues_pending"],
        }
    return None


def _sanitize_trim_dict(item: dict[str, object]) -> dict[str, object]:
    """Drop informative-only keys ClipTrim forbids (extra="forbid")."""
    cleaned = dict(item)
    cleaned.pop("prefer_trim_tail", None)
    return cleaned


def _plan_impl(
    work_dir: str,
    aggressiveness: Aggressiveness,
    cut_mode: CutMode,
    cut_offset_ms: int,
    handle_check: bool,
    max_pause_ms: int | None,
    min_silence_ms: int | None,
    pad_before_ms: int | None,
    pad_after_ms: int | None,
    auto_drop_hallucinations: bool,
    auto_drop_retakes: bool,
    dry_run: bool,
    discard_ranges: list[dict[str, object]] | None = None,
    discard_clip_ids: list[int] | None = None,
    confirm_keep_clip_ids: list[int] | None = None,
    update_mode: Literal["replace", "merge"] = "replace",
    add_discard_clip_ids: list[int] | None = None,
    remove_discard_clip_ids: list[int] | None = None,
    add_confirm_keep_clip_ids: list[int] | None = None,
    require_full_read: bool = False,
    trim_clips: list[dict[str, object]] | None = None,
    add_trim_clips: list[dict[str, object]] | None = None,
    remove_trim_clip_ids: list[int] | None = None,
    confirm_drop_clip_ids: list[int] | None = None,
    add_confirm_drop_clip_ids: list[int] | None = None,
    confirm_verify_clip_ids: list[int] | None = None,
    add_confirm_verify_clip_ids: list[int] | None = None,
    inspect_long_gaps: bool = True,
    require_trim_words: bool = False,
    verify_audio: bool = False,
    verify_model_factory: Callable[..., object] | None = None,
    align_scope: Literal["trimmed", "all_kept"] = "trimmed",
    auto_apply_safe_actions: bool = False,
    force_verify: bool = False,
) -> dict[str, object]:
    if update_mode == "merge" and confirm_verify_clip_ids:
        # Merge mode unions confirmations: treat the non-add fields
        # as additions instead of rejecting them (discard/trim/drop
        # still require the add_* params in merge mode).
        add_confirm_verify_clip_ids = [
            *(add_confirm_verify_clip_ids or []),
            *confirm_verify_clip_ids,
        ]
        confirm_verify_clip_ids = None
    if update_mode == "merge" and confirm_keep_clip_ids:
        add_confirm_keep_clip_ids = [
            *(add_confirm_keep_clip_ids or []),
            *confirm_keep_clip_ids,
        ]
        confirm_keep_clip_ids = None
    if update_mode == "merge" and any(
        [
            discard_clip_ids,
            trim_clips,
            confirm_drop_clip_ids,
        ]
    ):
        raise ValueError(
            "merge_mode_requires_add_params: use add_trim_clips/"
            "add_discard_clip_ids/add_confirm_* with "
            "update_mode='merge' or switch to update_mode='replace'."
        )
    work = Path(work_dir).resolve()
    verify_progress: TaskProgress | None = (
        TaskProgress(work, "verify", 2) if verify_audio else None
    )
    if verify_progress is not None:
        verify_progress.update(0, "verify")
    if require_full_read and not dry_run:
        blocked = _incomplete_read_payload(work)
        if blocked is not None:
            return blocked
    ranges = (
        None
        if discard_ranges is None
        else [DiscardRange.model_validate(item) for item in discard_ranges]
    )
    trim_models = (
        None
        if trim_clips is None
        else [
            ClipTrim.model_validate(_sanitize_trim_dict(item))
            for item in trim_clips
        ]
    )
    add_trim_models = [
        ClipTrim.model_validate(_sanitize_trim_dict(item))
        for item in (add_trim_clips or [])
    ]
    if require_trim_words:
        _validate_trim_word_proofs(
            [*(trim_models or []), *add_trim_models]
        )
    plan = planner.build_cut_plan(
        work,
        discard_ranges=ranges,
        aggressiveness=aggressiveness,
        cut_mode=cut_mode,
        cut_offset_ms=cut_offset_ms,
        handle_check=handle_check,
        max_pause_ms=max_pause_ms,
        min_silence_ms=min_silence_ms,
        pad_before_ms=pad_before_ms,
        pad_after_ms=pad_after_ms,
        auto_drop_hallucinations=auto_drop_hallucinations,
        auto_drop_retakes=auto_drop_retakes,
        discard_clip_ids=discard_clip_ids,
        confirm_keep_clip_ids=confirm_keep_clip_ids,
        update_mode=update_mode,
        add_discard_clip_ids=add_discard_clip_ids or [],
        remove_discard_clip_ids=remove_discard_clip_ids or [],
        add_confirm_keep_clip_ids=add_confirm_keep_clip_ids or [],
        confirm_drop_clip_ids=confirm_drop_clip_ids,
        add_confirm_drop_clip_ids=add_confirm_drop_clip_ids or [],
        confirm_verify_clip_ids=confirm_verify_clip_ids,
        add_confirm_verify_clip_ids=add_confirm_verify_clip_ids or [],
        inspect_long_gaps=inspect_long_gaps,
        dry_run=dry_run,
        trim_clips=trim_models,
        add_trim_clips=add_trim_models,
        remove_trim_clip_ids=remove_trim_clip_ids or [],
        verify_audio=verify_audio,
        verify_model_factory=verify_model_factory,
        align_scope=align_scope,
        auto_apply_safe_actions=auto_apply_safe_actions,
        force_verify=force_verify,
    )
    if verify_progress is not None and not dry_run:
        verify_progress.done("ok")
    next_steps: list[str] = []
    if not plan.repetition_gate_passed:
        next_steps.append(
            "Revise residual_repetitions e rode cut_plan novamente "
            "descartando os IDs repetidos, ajustando confirm_keep_clip_ids "
            "ou trim_clips antes do cut_export."
        )
    if plan.review_flags:
        next_steps.append(
            "Leia dropped_clips_diff.md e review_flags antes do export."
        )
    if plan.destructive_drop_warnings:
        next_steps.append(
            "Confirme os clipes únicos em confirm_drop_clip_ids ou "
            "restaure-os com remove_discard_clip_ids antes do cut_export."
        )
    if plan.broken_continuity_warnings:
        next_steps.append(
            "Leia ## Continuidade Suspeita no review_script.md."
        )
    if plan.destructive_drop_warnings:
        status = "needs_confirmation"
    elif plan.repetition_gate_passed and next_steps:
        status = "needs_review"
    elif plan.repetition_gate_passed:
        status = "ok"
    else:
        status = "needs_cleanup"
    pending_heard, confirmed_heard = _split_verify_repetitions(plan)
    blocking_reasons: list[str] = []
    if plan.aligner_error:
        blocking_reasons.append("aligner_error")
    if not plan.repetition_gate_passed:
        blocking_reasons.append("repetition_gate_failed")
    if plan.destructive_drop_warnings:
        blocking_reasons.append("destructive_drop_unconfirmed")
    if plan.verify_summary is not None and not _verify_passed(plan):
        blocking_reasons.append("verify_not_passed")
    advisory_warnings: list[str] = []
    if plan.broken_continuity_warnings:
        advisory_warnings.append("broken_continuity_warnings")
    if plan.review_flags:
        advisory_warnings.append("review_flags")
    if plan.risky_cuts:
        advisory_warnings.append("risky_cuts")
    unchecked_gaps_count = sum(
        1
        for gap in plan.long_silent_gaps
        if gap.visual_kind == "unchecked"
    )
    if unchecked_gaps_count:
        advisory_warnings.append("unchecked_long_silent_gaps")
    report_paths: dict[str, object] = {
        "plan_path": None if dry_run else str(work / "cut_plan.json"),
        "audit_path": None if dry_run else str(work / "cut_audit.md"),
        "review_script_path": (
            None if dry_run else str(work / "review_script.md")
        ),
        "csv_path": None if dry_run else str(work / "cut_plan.csv"),
        "dropped_clips_diff_path": (
            None if dry_run else str(work / "dropped_clips_diff.md")
        ),
        "edited_transcript_path": (
            str((work / "edited_transcript.json").resolve())
            if (work / "edited_transcript.json").is_file()
            else None
        ),
    }
    return {
        "ok": True,
        "dry_run": dry_run,
        "profile_used": plan.aggressiveness,
        "verify_summary": (
            plan.verify_summary.model_dump(mode="json")
            if plan.verify_summary is not None
            else None
        ),
        "verify_passed": _verify_passed(plan),
        "plan_path": None if dry_run else str(work / "cut_plan.json"),
        "audit_path": None if dry_run else str(work / "cut_audit.md"),
        "review_script_path": (
            None if dry_run else str(work / "review_script.md")
        ),
        "csv_path": None if dry_run else str(work / "cut_plan.csv"),
        "edited_transcript_path": (
            str((work / "edited_transcript.json").resolve())
            if (work / "edited_transcript.json").is_file()
            else None
        ),
        "segment_count": len(plan.segments),
        "edited_duration_sec": plan.edited_duration_sec,
        "expected_frames": plan.segments[-1].timeline_out_frame,
        "cut_mode": plan.cut_mode,
        "aggressiveness": plan.aggressiveness,
        "stats": plan.stats.model_dump(),
        "repetition_gate_passed": plan.repetition_gate_passed,
        "gate_evaluated": plan.aligner_error is None,
        "residual_repetitions": [
            item.model_dump(mode="json") for item in plan.residual_repetitions
        ],
        "dropped_clip_ids": plan.dropped_clip_ids,
        "aligned_clip_ids": plan.aligned_clip_ids,
        "aligner_error": plan.aligner_error,
        "confirmed_keep_clip_ids": plan.confirmed_keep_clip_ids,
        "confirm_drop_clip_ids": plan.confirm_drop_clip_ids,
        "confirm_verify_clip_ids": plan.confirm_verify_clip_ids,
        "destructive_drop_warnings": [
            item.model_dump(mode="json")
            for item in plan.destructive_drop_warnings
        ],
        "broken_continuity_warnings": [
            item.model_dump(mode="json")
            for item in plan.broken_continuity_warnings
        ],
        "review_flags": [
            item.model_dump(mode="json") for item in plan.review_flags
        ],
        "dropped_clips_diff_path": (
            None
            if dry_run
            else str(work / "dropped_clips_diff.md")
        ),
        "risky_cuts_count": len(plan.risky_cuts),
        "risky_cuts": [
            item.model_dump(mode="json") for item in plan.risky_cuts
        ],
        "applied_trims": [
            item.model_dump(mode="json") for item in plan.applied_trims
        ],
        "reverted_trims": plan.reverted_trims,
        "long_silent_gaps": [
            item.model_dump(mode="json")
            for item in plan.long_silent_gaps
        ],
        "retake_issues_count": len(plan.residual_repetitions),
        "offset_status": plan.offset_status,
        "status": status,
        "next_step": " ".join(next_steps) if next_steps else None,
        "export_blocked": bool(blocking_reasons),
        "blocking_reasons": blocking_reasons,
        "advisory_warnings": advisory_warnings,
        "pending_heard_repetitions": pending_heard,
        "confirmed_heard_repetitions": confirmed_heard,
        "unchecked_gaps_count": unchecked_gaps_count,
        "report_paths": report_paths,
    }


def _load_plan(work: Path) -> CutPlan:
    plan_path = work / "cut_plan.json"
    if not plan_path.is_file():
        raise FileNotFoundError(
            f"cut_plan.json not found in {work}; run cut_plan first"
        )
    return CutPlan.model_validate_json(
        plan_path.read_text(encoding="utf-8-sig")
    )


def _target_fps(
    plan: CutPlan,
    target: ExportTarget,
    preview_fps: int,
) -> float:
    if target == "preview":
        return float(preview_fps)
    return plan.media.fps_num / plan.media.fps_den


def _expected_target_frames(
    plan: CutPlan,
    target: ExportTarget,
    preview_fps: int,
) -> int:
    return sum(
        segment.timeline_out_frame - segment.timeline_in_frame
        for segment in plan.segments
    )


def _export_error_payload(target: str, exc: Exception) -> dict[str, object]:
    if isinstance(exc, MediaError):
        code = exc.code or "media_error"
    elif isinstance(exc, (ValueError, TypeError)):
        code = "validation_error"
    else:
        code = "internal_error"
    payload: dict[str, object] = {
        "target": target,
        "ok": False,
        "valid": False,
        "error_code": code,
        "error": f"{type(exc).__name__}: {exc}",
        "fix_hint": _FIX_HINTS.get(code, _FIX_HINTS["internal_error"]),
    }
    if isinstance(exc, MediaError):
        for key in ("stage", "command_preview", "stderr_tail", "exit_code"):
            value = getattr(exc, key, None)
            if value:
                payload[key] = value
    return payload


_PREFIX_OUTPUT_NAMES: dict[ExportTarget, str] = {
    "preview": "preview.mp4",
    "final": "final.mp4",
    "kdenlive": "kdenlive.kdenlive",
}
_DEFAULT_OUTPUT_SUFFIXES: dict[ExportTarget, str] = {
    "preview": "_preview.mp4",
    "final": "_final.mp4",
    "kdenlive": "_kdenlive.kdenlive",
}
_TARGET_EXTENSIONS: dict[ExportTarget, str] = {
    "preview": ".mp4",
    "final": ".mp4",
    "kdenlive": ".kdenlive",
}


def _resolve_output_name(
    target: ExportTarget,
    output_names: dict[str, str] | None,
    filename_prefix: str,
    stem: str,
) -> str:
    if filename_prefix:
        if (
            Path(filename_prefix).name != filename_prefix
            or "/" in filename_prefix
            or "\\" in filename_prefix
        ):
            raise ValueError("filename_prefix must be a simple file prefix")
    if output_names and target in output_names:
        name = output_names[target]
    elif filename_prefix:
        # A prefix replaces the video stem, preserving the v1.3+ override.
        name = f"{filename_prefix}{_PREFIX_OUTPUT_NAMES[target]}"
    else:
        name = f"{stem}{_DEFAULT_OUTPUT_SUFFIXES[target]}"
    candidate = Path(name)
    if (
        not name
        or candidate.is_absolute()
        or candidate.name != name
        or ".." in candidate.parts
        or "\\" in name
    ):
        raise ValueError(f"invalid output name for {target}: {name!r}")
    if output_names and target in output_names and filename_prefix:
        name = f"{filename_prefix}{name}"
    if not Path(name).suffix:
        name = f"{name}{_TARGET_EXTENSIONS[target]}"
    return name


def _resolve_output_path(
    output: Path,
    target: ExportTarget,
    output_names: dict[str, str] | None,
    filename_prefix: str,
    stem: str,
) -> Path:
    return output / _resolve_output_name(
        target, output_names, filename_prefix, stem
    )


def _bus_hide_v1(bus: dict[str, object], profile_name: str) -> bool:
    """hide_v1 from audio-only input or the resolved profile."""
    if bus.get("audio_only") is True:
        return True
    if profile_name:
        try:
            return bool(load_channel_profile(profile_name).hide_v1)
        except Exception:  # noqa: BLE001 - unknown profile: no hide
            return False
    return False


def _bridge_export_artifacts(
    work: Path,
    output: Path,
    plan: CutPlan,
    outputs: Sequence[dict[str, object]],
    *,
    channel_profile: str = "",
    text_corrections: dict[str, str] | None = None,
) -> dict[str, str]:
    work_transcript = work / "edited_transcript.json"
    result = {
        "edited_transcript_path": "",
        "base_timeline_path": "",
        "job_state_path": "",
        "source_transcript_path": "",
        "audio_envelope_path": "",
        "edited_script_path": "",
    }
    if not work_transcript.is_file():
        return result
    kdenlive = next(
        (
            item
            for item in outputs
            if item.get("target") == "kdenlive"
            and item.get("valid") is True
            and item.get("path")
        ),
        None,
    )
    kdenlive_path = (
        str(Path(str(kdenlive["path"])).resolve())
        if kdenlive is not None
        else ""
    )
    primary = next(
        (
            item
            for item in outputs
            if item.get("target") == "final"
            and item.get("valid") is True
            and item.get("path")
        ),
        None,
    )
    if primary is None:
        primary = next(
            (
                item
                for item in outputs
                if item.get("target") == "preview"
                and item.get("valid") is True
                and item.get("path")
            ),
            None,
        )
    primary_path = (
        Path(str(primary["path"])).resolve()
        if primary is not None
        else None
    )
    if primary_path is not None:
        artifact_stem = primary_path.stem
    elif kdenlive_path:
        artifact_stem = Path(kdenlive_path).stem
    else:
        artifact_stem = Path(plan.source_path).stem

    layout = ensure_project_layout(output)
    base_timeline = nle.build_base_timeline(plan)
    work_base = work / "base_timeline.json"
    out_base = layout.state_dir / f"{artifact_stem}_base_timeline.json"
    write_json_atomic(work_base, base_timeline)
    write_json_atomic(out_base, base_timeline)

    transcript = read_json_model(work_transcript, EditedTranscript)
    if text_corrections:
        from vf_core.transcript import sanitize_transcript_text

        transcript = sanitize_transcript_text(
            transcript, replacements=dict(text_corrections)
        )
    transcript = transcript.model_copy(
        update={
            "edited_video": (
                str(primary_path) if primary_path is not None else ""
            )
        }
    )
    write_json_atomic(work_transcript, transcript)
    out_transcript = (
        layout.state_dir / f"{artifact_stem}_edited_transcript.json"
    )
    write_json_atomic(out_transcript, transcript)
    out_script = layout.relatorios_dir / f"{artifact_stem}_edited_script.txt"
    write_text_atomic(
        out_script, render_compact_script(transcript) + "\n"
    )
    write_text_atomic(
        work / "edited_script.txt",
        render_compact_script(transcript) + "\n",
    )

    bus = _bridge_bus_artifacts(
        work, output, plan, artifact_stem, layout=layout
    )
    effective_profile = channel_profile or bus["channel_profile"]
    aligned_words_path = work / "aligned_words.json"
    job = JobState(
        job_id=work.name or "job",
        project_dir=str(work),
        source_video=str(Path(plan.source_path).resolve()),
        base_video=str(primary_path) if primary_path is not None else "",
        base_timeline_path=str(out_base.resolve()),
        edited_transcript_path=str(out_transcript.resolve()),
        source_transcript_path=bus["source_transcript_path"],
        audio_envelope_path=bus["audio_envelope_path"],
        channel_profile=effective_profile,
        hide_v1=_bus_hide_v1(bus, effective_profile),
        text_corrections=dict(text_corrections or {}),
        glossary=bus["glossary"],
        cut_aligned_words_path=(
            str(aligned_words_path.resolve())
            if aligned_words_path.is_file()
            else ""
        ),
        kdenlive_path=kdenlive_path,
        layout_version=2,
        video_fingerprint=(
            compute_video_fingerprint(
                Path(plan.source_path).expanduser()
            )
            if Path(plan.source_path).is_file()
            else ""
        ),
        completed_stages=["cut"],
    )
    job_path = layout.state_dir / f"{artifact_stem}_job_state.json"
    write_json_atomic(job_path, job)
    write_json_atomic(work / "job_state.json", job)
    result["edited_transcript_path"] = str(out_transcript.resolve())
    result["base_timeline_path"] = str(out_base.resolve())
    result["job_state_path"] = str(job_path.resolve())
    result["source_transcript_path"] = bus["source_transcript_path"]
    result["audio_envelope_path"] = bus["audio_envelope_path"]
    result["edited_script_path"] = str(out_script.resolve())
    return result


def _load_work_clips(work: Path) -> list[AtomicClip]:
    transcript_path = work / "transcript.json"
    if not transcript_path.is_file():
        return []
    try:
        payload = json.loads(
            transcript_path.read_text(encoding="utf-8-sig")
        )
    except (OSError, ValueError):
        return []
    raw_clips = payload.get("clips") if isinstance(payload, dict) else None
    if not isinstance(raw_clips, list):
        return []
    clips: list[AtomicClip] = []
    for item in raw_clips:
        if isinstance(item, dict):
            try:
                clips.append(AtomicClip.model_validate(item))
            except Exception:  # noqa: BLE001 - skip malformed clip
                continue
    return clips


def _bridge_bus_artifacts(
    work: Path,
    output: Path,
    plan: CutPlan,
    artifact_stem: str,
    *,
    layout: Any = None,
) -> dict[str, object]:
    """Write source transcript + edited audio envelope artifacts."""
    bus: dict[str, object] = {
        "source_transcript_path": "",
        "audio_envelope_path": "",
        "channel_profile": "",
        "glossary": [],
    }
    manifest_path = work / "manifest.json"
    if manifest_path.is_file():
        try:
            manifest = json.loads(
                manifest_path.read_text(encoding="utf-8-sig")
            )
        except (OSError, ValueError):
            manifest = {}
        if isinstance(manifest, dict):
            if isinstance(manifest.get("channel_profile"), str):
                bus["channel_profile"] = manifest["channel_profile"]
            if manifest.get("audio_only") is True:
                bus["audio_only"] = True
            raw_glossary = manifest.get("glossary")
            if isinstance(raw_glossary, list):
                bus["glossary"] = [
                    str(item)
                    for item in raw_glossary
                    if isinstance(item, str) and item
                ]
    _state_dir = layout.state_dir if layout is not None else output
    clips = _load_work_clips(work)
    if clips:
        source_transcript = planner_reports.build_source_transcript(
            plan, clips
        )
        out_source = (
            _state_dir / f"{artifact_stem}_source_transcript.json"
        )
        write_json_atomic(out_source, source_transcript)
        write_json_atomic(
            work / "source_transcript.json", source_transcript
        )
        bus["source_transcript_path"] = str(out_source.resolve())
    rms_path = work / "rms_10ms.npy"
    if rms_path.is_file():
        try:
            rms = np.load(rms_path, allow_pickle=False)
        except Exception:  # noqa: BLE001 - missing/corrupt rms is optional
            rms = None
        if rms is not None and len(rms) > 0:
            envelope = planner_reports.build_edited_audio_envelope(
                plan, rms
            )
            out_envelope = (
                _state_dir / f"{artifact_stem}_audio_envelope.json"
            )
            write_json_atomic(out_envelope, envelope)
            write_json_atomic(
                work / "edited_audio_envelope.json", envelope
            )
            bus["audio_envelope_path"] = str(out_envelope.resolve())
    return bus


def _locate_phrase_impl(
    work_dir: str,
    query: str,
    *,
    near_sec: float | None = None,
    max_matches: int = 5,
) -> dict[str, object]:
    """Locate a phrase in the pre-cut transcript with clip mapping."""
    work = Path(work_dir).resolve()
    clips = _load_work_clips(work)
    if not clips:
        return {"ok": True, "matches": [], "count": 0}
    from vf_core.contracts import (
        EditedSentence as _Sentence,
    )
    from vf_core.contracts import (
        EditedTranscript as _Transcript,
    )
    from vf_core.contracts import (
        EditedWord as _Word,
    )

    sentences: list[_Sentence] = []
    offsets: list[tuple[AtomicClip, int]] = []
    global_index = 0
    for clip in sorted(
        (c for c in clips if c.kind == "speech"),
        key=lambda item: item.start_sample,
    ):
        offsets.append((clip, global_index))
        words = [
            _Word(
                word=word.text,
                edited_start_sec=word.start_sample / SAMPLE_RATE,
                edited_end_sec=word.end_sample / SAMPLE_RATE,
                source_start_sec=word.start_sample / SAMPLE_RATE,
                source_end_sec=word.end_sample / SAMPLE_RATE,
                clip_id=str(clip.clip_id),
            )
            for word in clip.words
        ]
        global_index += len(words)
        sentences.append(
            _Sentence(
                id=len(sentences),
                clip_id=str(clip.clip_id),
                edited_start_sec=clip.start_sample / SAMPLE_RATE,
                edited_end_sec=clip.end_sample / SAMPLE_RATE,
                source_start_sec=clip.start_sample / SAMPLE_RATE,
                source_end_sec=clip.end_sample / SAMPLE_RATE,
                text=clip.text,
                words=words,
            )
        )
    media_payload: dict[str, object] = {}
    media_path = work / "media.json"
    if media_path.is_file():
        try:
            loaded = json.loads(
                media_path.read_text(encoding="utf-8-sig")
            )
            if isinstance(loaded, dict):
                media_payload = loaded
        except (OSError, ValueError):
            media_payload = {}
    transcript = _Transcript(
        source_video=str(media_payload.get("path") or "source"),
        fps_num=int(media_payload.get("fps_num") or 30),
        fps_den=int(media_payload.get("fps_den") or 1),
        width=int(media_payload.get("width") or 640),
        height=int(media_payload.get("height") or 360),
        edited_duration_sec=(
            sentences[-1].edited_end_sec if sentences else 0.0
        ),
        sentences=sentences,
    )
    matches = _core_locate_phrase(
        transcript,
        query,
        near_sec=near_sec,
        max_matches=max_matches,
    )
    payload_matches: list[dict[str, object]] = []
    for match in matches:
        clip = None
        base = 0
        for candidate, candidate_base in offsets:
            end_index = candidate_base + len(candidate.words)
            if candidate_base <= match.word_start_index < end_index:
                clip = candidate
                base = candidate_base
                break
        if clip is None:
            continue
        payload_matches.append(
            {
                "clip_id": clip.clip_id,
                "word_start_index": match.word_start_index - base,
                "word_end_index": match.word_end_index - base,
                "matched_text": match.matched_text,
                "source_start_sec": match.source_start_sec,
                "source_end_sec": match.source_end_sec,
                "sentence_id": match.sentence_id,
                "numbered_words": [
                    f"{index}: {word.text}"
                    for index, word in enumerate(clip.words)
                ],
            }
        )
    return {
        "ok": True,
        "matches": payload_matches,
        "count": len(payload_matches),
    }




def _publish_shared_base(
    work: Path, plan: CutPlan, bridge: dict[str, str]
) -> dict[str, object]:
    """Publish a verified export as the shared ``base_export/``."""
    if not _shared_cache_enabled():
        return {"published": False, "reason": "shared_cache_disabled"}
    source = Path(plan.source_path).expanduser()
    if not source.is_file():
        return {"published": False, "reason": "source_missing"}
    try:
        cache_dir = resolve_video_cache_dir(source)
        base_export = cache_dir / "base_export"
        base_export.mkdir(parents=True, exist_ok=True)
        copies = {
            "base_timeline.json": bridge.get("base_timeline_path", ""),
            "edited_transcript.json": bridge.get(
                "edited_transcript_path", ""
            ),
        }
        for name in (
            "source_transcript.json",
            "edited_audio_envelope.json",
            "scene_map.json",
            "edited_script.txt",
        ):
            copies[name] = str(work / name)
        for name, raw in copies.items():
            candidate = Path(str(raw)) if raw else None
            if candidate is not None and candidate.is_file():
                shutil.copy2(candidate, base_export / name)
        verify_ok = _verify_passed(plan)
        record_base_export(
            cache_dir,
            video_fingerprint=compute_video_fingerprint(source),
            aggressiveness=str(plan.aggressiveness),
            cut_mode=str(plan.cut_mode),
            verify_passed=bool(verify_ok),
            base_export_dir=base_export,
        )
        return {
            "published": True,
            "cache_dir": str(cache_dir),
            "base_export": str(base_export),
            "verify_passed": bool(verify_ok),
        }
    except Exception as exc:  # noqa: BLE001 - reported in payload
        return {
            "published": False,
            "reason": f"{type(exc).__name__}: {exc}",
        }


def _export_impl(
    work_dir: str,
    output_dir: str,
    targets: list[ExportTarget] | None,
    dry_run: bool = False,
    *,
    preview_height: int = 480,
    preview_fps: int = 30,
    preview_preset: str = "p1",
    preview_cq: int = 28,
    normalize_preview_audio: bool = False,
    cleanup_temp: bool = True,
    output_names: dict[str, str] | None = None,
    filename_prefix: str = "",
    auto_suffix_if_locked: bool = True,
    require_verify: bool = False,
    cleanup_analysis_wav: bool = False,
    progress_cb: ProgressCallback | None = None,
    channel_profile: str = "",
    text_corrections: dict[str, str] | None = None,
    intermediate: bool = False,
) -> dict[str, object]:
    """Export serializing concurrent exports per ``work_dir``."""
    with _work_dir_lock(Path(work_dir)):
        return _export_impl_locked(
            work_dir,
            output_dir,
            targets,
            dry_run,
            preview_height=preview_height,
            preview_fps=preview_fps,
            preview_preset=preview_preset,
            preview_cq=preview_cq,
            normalize_preview_audio=normalize_preview_audio,
            cleanup_temp=cleanup_temp,
            output_names=output_names,
            filename_prefix=filename_prefix,
            auto_suffix_if_locked=auto_suffix_if_locked,
            require_verify=require_verify,
            cleanup_analysis_wav=cleanup_analysis_wav,
            progress_cb=progress_cb,
            channel_profile=channel_profile,
            text_corrections=text_corrections,
            intermediate=intermediate,
        )


def _export_impl_locked(
    work_dir: str,
    output_dir: str,
    targets: list[ExportTarget] | None,
    dry_run: bool = False,
    *,
    preview_height: int = 480,
    preview_fps: int = 30,
    preview_preset: str = "p1",
    preview_cq: int = 28,
    normalize_preview_audio: bool = False,
    cleanup_temp: bool = True,
    output_names: dict[str, str] | None = None,
    filename_prefix: str = "",
    auto_suffix_if_locked: bool = True,
    require_verify: bool = False,
    cleanup_analysis_wav: bool = False,
    progress_cb: ProgressCallback | None = None,
    channel_profile: str = "",
    text_corrections: dict[str, str] | None = None,
    intermediate: bool = False,
) -> dict[str, object]:
    _export_started = time.perf_counter()
    work = Path(work_dir).resolve()
    selected = list(dict.fromkeys(targets or DEFAULT_EXPORT_TARGETS))
    unsupported = [
        str(target) for target in selected if target not in EXPORT_TARGETS
    ]
    if unsupported:
        return {
            "ok": False,
            "error_code": "unsupported_export_target",
            "unsupported_targets": unsupported,
            "supported_targets": list(EXPORT_TARGETS),
            "fix_hint": _FIX_HINTS["unsupported_export_target"],
        }
    plan = _load_plan(work)
    stem = Path(plan.source_path).stem
    if not plan.repetition_gate_passed:
        return {
            "ok": False,
            "error_code": "repetition_gate_blocked",
            "residual_repetitions": [
                item.model_dump(mode="json")
                for item in plan.residual_repetitions
            ],
            "fix_hint": "Resolva as repeticoes residuais com cut_plan "
            "(discard_clip_ids ou trim_clips) antes de exportar.",
        }
    if plan.destructive_drop_warnings:
        return {
            "ok": False,
            "error_code": "destructive_drop_unconfirmed",
            "destructive_drop_warnings": [
                item.model_dump(mode="json")
                for item in plan.destructive_drop_warnings
            ],
            "fix_hint": _FIX_HINTS["destructive_drop_unconfirmed"],
        }
    if require_verify and not dry_run:
        verify_gate = _verify_gate_payload(plan)
        if verify_gate is not None:
            return verify_gate
    if not 1 <= preview_fps <= 120:
        raise ValueError("preview_fps must be in 1..120")
    if dry_run:
        outputs: list[dict[str, object]] = []
        for target in selected:
            if target in ("preview", "final"):
                outputs.append(
                    {
                        "target": target,
                        "expected_duration_sec": plan.edited_duration_sec,
                        "expected_frames": _expected_target_frames(
                            plan, target, preview_fps
                        ),
                    }
                )
            else:
                outputs.append(
                    {
                        "target": target,
                        "expected_clips": len(plan.segments),
                    }
                )
        return {
            "ok": True,
            "dry_run": True,
            "outputs": outputs,
            "confirm_verify_clip_ids": plan.confirm_verify_clip_ids,
            "confirmed_keep_clip_ids": plan.confirmed_keep_clip_ids,
            "kdenlive_stage_path": "",
            "kdenlive_final_path": "",
        }

    output = Path(output_dir).resolve() if output_dir else work / "exports"
    output.mkdir(parents=True, exist_ok=True)
    outputs: list[dict[str, object]] = []

    def emit(stage: str, current: int, total: int) -> None:
        _write_progress(work, stage, current, total)
        if progress_cb is not None:
            progress_cb(stage, current, total)

    kdenlive_project_path: Path | None = None

    def ensure_kdenlive_project() -> Path:
        nonlocal kdenlive_project_path
        if kdenlive_project_path is not None:
            return kdenlive_project_path
        if "kdenlive" in selected:
            project_path = _resolve_output_path(
                output, "kdenlive", output_names, filename_prefix, stem
            )
        else:
            project_path = work / "_render" / stem / f"{stem}.kdenlive"
            project_path.parent.mkdir(parents=True, exist_ok=True)
        nle.write_kdenlive(plan, project_path)
        kdenlive_project_path = project_path
        return project_path

    def render_via_melt(path: Path, mode: str) -> Any:
        if find_melt() is None:
            raise MediaError(
                "melt not found; install Kdenlive or set VF_MELT_PATH",
                code="melt_missing",
            )
        project_path = ensure_kdenlive_project()
        try:
            return render_kdenlive_mp4(
                project_path,
                path,
                mode=mode,  # type: ignore[arg-type]
                use_nvenc=True,
                auto_suffix_if_locked=auto_suffix_if_locked,
            )
        except CoreMediaError as exc:
            code = (
                "melt_missing" if exc.code == "melt_not_found" else exc.code
            )
            raise MediaError(
                str(exc),
                code=code,
                command_preview=getattr(exc, "command", ""),
                stderr_tail=getattr(exc, "stderr_tail", ""),
            ) from exc

    emit("export", 0, len(selected))

    for index, target in enumerate(selected, start=1):
        try:
            if target in ("preview", "final"):
                path = _resolve_output_path(
                    output,
                    target,
                    output_names,
                    filename_prefix,
                    stem,
                )
                emit(f"{target}:render", index, len(selected))
                melt_result = render_via_melt(path, target)
                actual_path = Path(str(melt_result.output_path))
                info = probe_media(actual_path)
                plan_fps = plan.media.fps_num / plan.media.fps_den
                expected_frames = _expected_target_frames(
                    plan, target, preview_fps
                )
                try:
                    integrated_lufs, true_peak = (
                        measure_loudness_details(actual_path)
                    )
                except Exception:  # noqa: BLE001 - loudness is advisory
                    integrated_lufs, true_peak = None, None
                checks = {
                    "duration": abs(
                        info.duration_sec - plan.edited_duration_sec
                    )
                    <= max(2.0 / plan_fps, 0.20),
                    "frames": abs(
                        int(melt_result.total_frames) - expected_frames
                    )
                    <= 2,
                    "av_sync": (
                        info.has_audio if plan.media.has_audio else True
                    ),
                    "resolution": info.width > 0 and info.height > 0,
                }
                outputs.append(
                    {
                        "target": target,
                        "path": str(actual_path),
                        "ok": all(checks.values()),
                        "valid": all(checks.values()),
                        "validation": checks,
                        "expected_frames": expected_frames,
                        "duration_sec": info.duration_sec,
                        "video_duration_sec": info.duration_sec,
                        "audio_duration_sec": info.duration_sec,
                        "nb_frames": int(melt_result.total_frames),
                        "width": info.width,
                        "height": info.height,
                        "dimensions": f"{info.width}x{info.height}",
                        "integrated_lufs": integrated_lufs,
                        "true_peak": true_peak,
                        "warning": melt_result.warning,
                        "codec": melt_result.codec,
                        "project_path": melt_result.project_path,
                    }
                )
                emit("export", index, len(selected))
                continue

            path = ensure_kdenlive_project()
            kind = "kdenlive"
            stage_path = output / "stages" / f"{stem}_cut.kdenlive"
            final_path = canonical_final_kdenlive_path(output, stem)
            stage_path.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(path, stage_path)
            shutil.copyfile(path, final_path)

            validation = nle.validate_nle_file(
                path,
                kind,  # type: ignore[arg-type]
                expected_clips=len(plan.segments),
                expect_audio_offset=(
                    True if plan.stats.applied_offsets_count > 0 else None
                ),
            )
            validation_payload = asdict(validation)
            extra_output_fields: dict[str, object] = {}
            if stage_path is not None and final_path is not None:
                extra_output_fields = {
                    "stage_path": str(stage_path),
                    "final_path": str(final_path),
                }
            outputs.append(
                {
                    "target": target,
                    "path": str(path),
                    "ok": bool(validation_payload.get("ok")),
                    "valid": bool(validation_payload.get("ok")),
                    **extra_output_fields,
                    **validation_payload,
                }
            )
        except Exception as exc:
            outputs.append(_export_error_payload(target, exc))
        emit("export", index, len(selected))

    emit("export", len(selected), len(selected))
    bridge = _bridge_export_artifacts(
        work,
        output,
        plan,
        outputs,
        channel_profile=channel_profile,
        text_corrections=text_corrections or {},
    )
    kdenlive_output = next(
        (
            item
            for item in outputs
            if item.get("target") == "kdenlive"
        ),
        None,
    )
    if intermediate and kdenlive_output is not None:
        _stage_raw = str(kdenlive_output.get("stage_path") or "")
        _stage_path = Path(_stage_raw) if _stage_raw else None
        if _stage_path is not None and _stage_path.is_file():
            _layout = ensure_project_layout(output)
            _dest = _layout.intermediarios_dir / _stage_path.name
            shutil.move(str(_stage_path), str(_dest))
            kdenlive_output["stage_path"] = str(_dest)
    shared_cache = _publish_shared_base(work, plan, bridge)
    try:
        record_stage_metric(
            output,
            "cut",
            time.perf_counter() - _export_started,
            {"targets": list(selected)},
        )
    except Exception as exc:  # noqa: BLE001 - reported in payload
        shared_cache = {
            **shared_cache,
            "metrics_error": f"{type(exc).__name__}: {exc}",
        }
    if cleanup_analysis_wav:
        (work / "analysis_16k.wav").unlink(missing_ok=True)
    return {
        "ok": all(bool(item.get("valid")) for item in outputs),
        "outputs": outputs,
        "confirm_verify_clip_ids": plan.confirm_verify_clip_ids,
        "confirmed_keep_clip_ids": plan.confirmed_keep_clip_ids,
        "kdenlive_stage_path": str(
            (kdenlive_output or {}).get("stage_path", "")
        ),
        "kdenlive_final_path": str(
            (kdenlive_output or {}).get("final_path", "")
        ),
        "shared_cache": shared_cache,
        **bridge,
    }


def _executable_version(executable: str) -> str:
    completed = run_ffmpeg_safe(
        [executable, "-version"],
        timeout=15,
        stage="version",
    )
    first_line = (completed.stdout or "").splitlines()
    return first_line[0] if first_line else ""


def _code_mtime() -> str:
    source_dir = Path(__file__).resolve().parent
    mtimes = [
        path.stat().st_mtime
        for path in source_dir.glob("*.py")
        if path.is_file()
    ]
    if not mtimes:
        return ""
    return datetime.fromtimestamp(max(mtimes), UTC).isoformat()


def _rms_db_from_audio(audio_16k: np.ndarray) -> np.ndarray:
    audio = np.asarray(audio_16k, dtype=np.float64)
    frame = 160
    usable = (audio.size // frame) * frame
    if usable == 0:
        return np.empty(0, dtype=np.float64)
    frames = audio[:usable].reshape(-1, frame)
    rms = np.sqrt(np.mean(frames * frames, axis=1))
    db = 20.0 * np.log10(np.maximum(rms, 1e-9))
    return np.maximum(db, -80.0)


def _health_vad_audio(
    ffmpeg: str,
    temp_dir: Path,
) -> tuple[np.ndarray, str]:
    audio_path = temp_dir / "health_vad.wav"
    try:
        run_ffmpeg_safe(
            [
                ffmpeg,
                "-f",
                "lavfi",
                "-i",
                "flite=text='teste de audio para validacao':voice=slt",
                "-ar",
                "16000",
                "-ac",
                "1",
                "-y",
                str(audio_path),
            ],
            timeout=15,
            stage="health_vad",
        )
        if audio_path.is_file() and audio_path.stat().st_size > 44:
            audio = load_wav_16k_float32(audio_path)
            if audio.size and float(np.max(np.abs(audio))) > 1e-6:
                return audio, "flite"
    except Exception:
        pass

    sample_rate = 16000
    duration = 1.5
    times = np.arange(int(sample_rate * duration)) / sample_rate
    carrier = (
        0.12 * np.sin(2.0 * np.pi * 440.0 * times)
        + 0.06 * np.sin(2.0 * np.pi * 880.0 * times)
    )
    envelope = 0.5 * (1.0 - np.cos(2.0 * np.pi * 4.0 * times))
    audio = (carrier * (0.2 + 0.8 * envelope)).astype(np.float32)
    return audio, "modulated_tone"


def _health_impl(
    work_dir: str = "",
    *,
    probe_aligner: bool = True,
) -> dict[str, object]:
    aligner_payload = aligner.aligner_status()
    aligner_probe: dict[str, object] | None = None
    if probe_aligner:
        aligner_probe = aligner.probe_aligner()
        aligner_payload["probe"] = aligner_probe
        aligner_payload["forward_ok"] = bool(aligner_probe.get("ok"))
    else:
        aligner_payload["probe"] = {
            "attempted": False,
            "ok": None,
            "reason": "disabled",
        }
    blocking_failures: list[str] = []
    if not aligner_payload.get("ok"):
        blocking_failures.append("aligner_unavailable")
    if probe_aligner and not (aligner_probe or {}).get("ok"):
        blocking_failures.append("aligner_probe_failed")
    result: dict[str, object] = {
        "ok": True,
        "python": platform.python_version(),
        "package_version": __version__,
        "code_mtime": _code_mtime(),
        "cuda": detect_cuda_available(),
        "aligner": aligner_payload,
        "blocking_failures": blocking_failures,
    }
    if blocking_failures:
        result["ok"] = False
        error_code = (
            "aligner_probe_failed"
            if "aligner_probe_failed" in blocking_failures
            else "aligner_unavailable"
        )
        result["error_code"] = error_code
        result["error"] = str(
            (aligner_probe or {}).get("error")
            or aligner_payload.get("reason")
            or error_code
        )
        result["fix_hint"] = _FIX_HINTS[error_code]
    temp_root: Path | None = None
    temporary_dir: Path | None = None
    try:
        if work_dir:
            work = Path(work_dir).resolve()
            work.mkdir(parents=True, exist_ok=True)
            probe_file = work / ".vf_cut_health.tmp"
            probe_file.write_text("ok", encoding="utf-8")
            probe_file.unlink(missing_ok=True)
            result["work_dir"] = str(work)
            result["work_dir_writable"] = True
            temp_root = work
            result["free_disk_mb"] = round(
                shutil.disk_usage(work).free / (1024 * 1024), 1
            )
        else:
            temp_root = Path(tempfile.mkdtemp(prefix="vf-cut-health-"))
            result["free_disk_mb"] = round(
                shutil.disk_usage(temp_root).free / (1024 * 1024), 1
            )

        ffmpeg = find_ffmpeg()
        result["ffmpeg"] = {
            "path": ffmpeg,
            "version": _executable_version(ffmpeg),
        }
        ffprobe = find_ffprobe()
        result["ffprobe"] = {
            "path": ffprobe,
            "version": _executable_version(ffprobe),
        }
        probe = probe_nvenc()
        result["nvenc"] = {
            "available": probe.available,
            "encoder": probe.encoder,
            "aq": probe.aq,
            "reason": probe.reason,
        }
        temporary_dir = Path(
            tempfile.mkdtemp(prefix="vf-cut-health-", dir=temp_root)
        )
        vad_status: dict[str, object] = {"ok": False}
        try:
            vad_audio, vad_source = _health_vad_audio(
                ffmpeg,
                temporary_dir,
            )
            rms = _rms_db_from_audio(vad_audio)
            started = time.perf_counter()
            vad_clips = detect_atomic_clips(
                vad_audio,
                rms,
                min_silence_ms=300,
            )
            inference_ms = (time.perf_counter() - started) * 1000.0
            active_frames = sum(
                max(0, clip.end_sample - clip.start_sample)
                // (SAMPLE_RATE // 100)
                for clip in vad_clips
            )
            vad_status = {
                "ok": True,
                "clip_count": len(vad_clips),
                "checked_non_empty": True,
                "inference_ms": round(inference_ms, 3),
                "active_frames": active_frames,
                "source": vad_source,
            }
        except Exception as exc:
            vad_status = {
                "ok": False,
                "checked_non_empty": False,
                "error": f"{type(exc).__name__}: {exc}",
            }
        result["vad"] = vad_status
        result["vad_ok"] = bool(vad_status["ok"])
        if not vad_status["ok"]:
            blocking_failures.append("vad_failed")
            result["ok"] = False
            if "error_code" not in result:
                result["error_code"] = "vad_failed"
                result["error"] = str(
                    vad_status.get("error") or "vad check failed"
                )
                result["fix_hint"] = _FIX_HINTS["vad_failed"]

        sample = temporary_dir / "health.mp4"
        started = time.perf_counter()
        run_ffmpeg_safe(
            [
                ffmpeg,
                "-f",
                "lavfi",
                "-i",
                "color=c=black:s=160x90:d=0.5",
                "-f",
                "lavfi",
                "-i",
                "anullsrc=r=48000:cl=stereo:d=0.5",
                "-shortest",
                "-c:v",
                "libx264",
                "-preset",
                "ultrafast",
                "-pix_fmt",
                "yuv420p",
                "-c:a",
                "aac",
                "-y",
                str(sample),
            ],
            timeout=15,
            stage="health_encode",
        )
        elapsed = time.perf_counter() - started
        if not sample.is_file() or sample.stat().st_size <= 0:
            raise MediaError(
                "synthetic encode produced no output",
                code="media_error",
                stage="health_encode",
            )
        result["ffmpeg_probe_ok"] = True
        result["synthetic_encode_sec"] = round(elapsed, 3)
        result["synthetic_encode_bytes"] = sample.stat().st_size
    except Exception as exc:
        result["ok"] = False
        result["ffmpeg_probe_ok"] = False
        blocking_failures.append("media_probe_failed")
        if isinstance(exc, MediaError):
            result["error_code"] = exc.code
            result["error"] = str(exc)
            result["stage"] = exc.stage
            if exc.stderr_tail:
                result["stderr_tail"] = exc.stderr_tail
            if exc.command_preview:
                result["command_preview"] = exc.command_preview
        else:
            result["error_code"] = "internal_error"
            result["error"] = f"{type(exc).__name__}: {exc}"
        result["fix_hint"] = _FIX_HINTS.get(
            str(result.get("error_code")),
            _FIX_HINTS["internal_error"],
        )
    finally:
        if temporary_dir is not None:
            shutil.rmtree(temporary_dir, ignore_errors=True)
        if temp_root is not None and not work_dir:
            shutil.rmtree(temp_root, ignore_errors=True)
    return result


def run_self_check() -> dict[str, object]:
    result: dict[str, object] = {
        "ok": True,
        "python": platform.python_version(),
        "package_version": __version__,
        "code_mtime": _code_mtime(),
        "cuda": detect_cuda_available(),
        "aligner": aligner.aligner_status(),
    }
    try:
        ffmpeg = find_ffmpeg()
        result["ffmpeg"] = {
            "path": ffmpeg,
            "version": _executable_version(ffmpeg),
        }
    except Exception as exc:
        result["ok"] = False
        result["ffmpeg"] = {"error": str(exc)}

    try:
        ffprobe = find_ffprobe()
        result["ffprobe"] = {
            "path": ffprobe,
            "version": _executable_version(ffprobe),
        }
    except Exception as exc:
        result["ok"] = False
        result["ffprobe"] = {"error": str(exc)}

    try:
        probe = probe_nvenc()
        result["nvenc"] = {
            "available": probe.available,
            "encoder": probe.encoder,
            "aq": probe.aq,
            "reason": probe.reason,
        }
    except Exception as exc:
        result["ok"] = False
        result["nvenc"] = {"error": str(exc)}

    return result


@mcp.tool
@tool_guard
async def cut_analyze(
    video_path: str,
    work_dir: str = "",
    language: str = "pt",
    model_size: str = "large-v3",
    force: bool = False,
    initial_prompt: str = "",
    glossary: list[str] | None = None,
    topic: str = "",
    asr_backend: AsrBackend = "faster_whisper",
    min_silence_ms: int = 220,
    silence_threshold_db: float | None = None,
    non_speech_min_sec: float = 1.2,
    non_speech_min_db: float = -24.0,
    vad_threshold: float = 0.30,
    sample_only: bool = False,
    channel_profile: str = "",
    ctx: Context | None = None,
) -> dict[str, object]:
    """Extract media, detect atomic clips and transcribe only speech."""
    return await _run_with_progress(
        ctx,
        _analyze_impl,
        video_path,
        work_dir,
        language,
        model_size,
        force,
        initial_prompt,
        glossary=glossary,
        topic=topic,
        asr_backend=asr_backend,
        min_silence_ms=min_silence_ms,
        silence_threshold_db=silence_threshold_db,
        non_speech_min_sec=non_speech_min_sec,
        non_speech_min_db=non_speech_min_db,
        vad_threshold=vad_threshold,
        sample_only=sample_only,
        channel_profile=channel_profile,
    )


@mcp.tool
@tool_guard
def cut_reuse_or_status(
    video_path: str,
    output_dir: str = "",
    channel_profile: str = "",
    aggressiveness: str = "tight",
    cut_mode: str = "hard",
) -> dict[str, object]:
    """Report the shared video cache; clone a verified base if asked.

    With ``output_dir`` set and a verified base cached, clones it
    into the clean ``_dados/`` layout without running Whisper,
    planning or verification again.
    """
    return _reuse_or_status_impl(
        video_path,
        output_dir=output_dir,
        channel_profile=channel_profile,
        aggressiveness=aggressiveness,
        cut_mode=cut_mode,
    )


@mcp.tool
@tool_guard
def cut_locate_phrase(
    work_dir: str,
    query: str,
    near_sec: float | None = None,
    max_matches: int = 5,
) -> dict[str, object]:
    """Locate a word/phrase in the pre-cut transcript.

    Returns exact ``clip_id``/word indices plus ``numbered_words``
    so trims can be built without paging the full transcript.
    """
    return _locate_phrase_impl(
        work_dir,
        query,
        near_sec=near_sec,
        max_matches=max_matches,
    )


@mcp.tool
@tool_guard
def cut_transcript(
    work_dir: str,
    offset: int = 0,
    limit: int = 40,
    include_words: bool = False,
    overlap: int = 5,
    only_flagged: bool = False,
) -> dict[str, object]:
    """Return a compact transcript with 40-clip pages by default.

    With ``only_flagged=True`` only clips with flags are returned
    (with ``numbered_words``) and the read state is never touched,
    so ``require_full_read`` in ``cut_plan`` is unaffected.
    """
    effective_overlap = min(overlap, max(0, limit - 1))
    return _transcript_impl(
        work_dir,
        offset,
        limit,
        include_words,
        effective_overlap,
        only_flagged=only_flagged,
    )


@mcp.tool
@tool_guard
def cut_plan(
    work_dir: str,
    discard_ranges: list[dict[str, object]] | None = None,
    aggressiveness: Aggressiveness = "balanced",
    cut_mode: CutMode = "hard",
    cut_offset_ms: int = 120,
    handle_check: bool = True,
    max_pause_ms: int | None = None,
    min_silence_ms: int | None = None,
    pad_before_ms: int | None = None,
    pad_after_ms: int | None = None,
    auto_drop_hallucinations: bool = True,
    auto_drop_retakes: bool = False,
    dry_run: bool = False,
    discard_clip_ids: list[int] | None = None,
    confirm_keep_clip_ids: list[int] | None = None,
    update_mode: Literal["replace", "merge"] = "replace",
    add_discard_clip_ids: list[int] | None = None,
    remove_discard_clip_ids: list[int] | None = None,
    add_confirm_keep_clip_ids: list[int] | None = None,
    require_full_read: bool = True,
    trim_clips: list[dict[str, object]] | None = None,
    add_trim_clips: list[dict[str, object]] | None = None,
    remove_trim_clip_ids: list[int] | None = None,
    confirm_drop_clip_ids: list[int] | None = None,
    add_confirm_drop_clip_ids: list[int] | None = None,
    confirm_verify_clip_ids: list[int] | None = None,
    add_confirm_verify_clip_ids: list[int] | None = None,
    inspect_long_gaps: bool = True,
    verify_audio: bool = False,
    align_scope: Literal["trimmed", "all_kept"] = "trimmed",
    auto_apply_safe_actions: bool = False,
    force_verify: bool = False,
) -> dict[str, object]:
    """Build cut_plan.json and cut_audit.md from the analyzed transcript."""
    return _plan_impl(
        work_dir,
        aggressiveness,
        cut_mode,
        cut_offset_ms,
        handle_check,
        max_pause_ms,
        min_silence_ms,
        pad_before_ms,
        pad_after_ms,
        auto_drop_hallucinations,
        auto_drop_retakes,
        dry_run,
        discard_ranges=discard_ranges,
        discard_clip_ids=discard_clip_ids,
        confirm_keep_clip_ids=confirm_keep_clip_ids,
        update_mode=update_mode,
        add_discard_clip_ids=add_discard_clip_ids,
        remove_discard_clip_ids=remove_discard_clip_ids,
        add_confirm_keep_clip_ids=add_confirm_keep_clip_ids,
        require_full_read=require_full_read,
        trim_clips=trim_clips,
        add_trim_clips=add_trim_clips,
        remove_trim_clip_ids=remove_trim_clip_ids,
        confirm_drop_clip_ids=confirm_drop_clip_ids,
        add_confirm_drop_clip_ids=add_confirm_drop_clip_ids,
        confirm_verify_clip_ids=confirm_verify_clip_ids,
        add_confirm_verify_clip_ids=add_confirm_verify_clip_ids,
        inspect_long_gaps=inspect_long_gaps,
        require_trim_words=True,
        verify_audio=verify_audio,
        align_scope=align_scope,
        auto_apply_safe_actions=auto_apply_safe_actions,
        force_verify=force_verify,
    )


@mcp.tool
@tool_guard
async def cut_export(
    work_dir: str,
    output_dir: str = "",
    targets: list[ExportTarget] | None = None,
    dry_run: bool = False,
    preview_height: int = 480,
    preview_fps: int = 30,
    preview_preset: str = "p1",
    preview_cq: int = 28,
    normalize_preview_audio: bool = False,
    cleanup_temp: bool = True,
    output_names: dict[str, str] | None = None,
    filename_prefix: str = "",
    auto_suffix_if_locked: bool = True,
    require_verify: bool = True,
    cleanup_analysis_wav: bool = False,
    channel_profile: str = "",
    text_corrections: dict[str, str] | None = None,
    intermediate: bool = False,
    ctx: Context | None = None,
) -> dict[str, object]:
    """Write Kdenlive (default); preview/final render MP4 opt-in via melt."""
    return await _run_with_progress(
        ctx,
        _export_impl,
        work_dir,
        output_dir,
        targets,
        dry_run,
        preview_height=preview_height,
        preview_fps=preview_fps,
        preview_preset=preview_preset,
        preview_cq=preview_cq,
        normalize_preview_audio=normalize_preview_audio,
        cleanup_temp=cleanup_temp,
        output_names=output_names,
        filename_prefix=filename_prefix,
        auto_suffix_if_locked=auto_suffix_if_locked,
        require_verify=require_verify,
        cleanup_analysis_wav=cleanup_analysis_wav,
        channel_profile=channel_profile,
        text_corrections=text_corrections,
        intermediate=intermediate,
    )


@mcp.tool
@tool_guard
def cut_health(
    work_dir: str = "",
    probe_aligner: bool = True,
) -> dict[str, object]:
    """Prove that FFmpeg, ffprobe, NVENC and the MCP subprocess path work."""
    return _health_impl(work_dir, probe_aligner=probe_aligner)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="vf-cut-mcp")
    parser.add_argument(
        "--check",
        action="store_true",
        help="Print a JSON self-check and exit.",
    )
    args = parser.parse_args(argv)
    if args.check:
        print(json.dumps(run_self_check(), ensure_ascii=False, indent=2))
        return 0
    mcp.run(show_banner=False)
    return 0


if __name__ == "__main__":
    sys.exit(main())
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
    canonical_final_kdenlive_path,
    compile_envelope_kdenlive,
    stage_kdenlive_path,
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
    if job_path.parent.resolve() == output_dir.resolve():
        return job_path
    job = read_json_model(job_path, JobState)
    update: dict[str, str] = {}
    for field in (
        "source_video",
        "base_video",
        "base_timeline_path",
        "edited_transcript_path",
    ):
        value = getattr(job, field)
        if value:
            update[field] = str(
                _resolve_path(job_path.parent, value).resolve()
            )
    copied = job.model_copy(update=update)
    target = output_dir / job_path.name
    write_json_atomic(target, copied)
    return target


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


def _project_stem(
    job: JobState,
    project_name: str,
) -> str:
    if project_name:
        name = project_name
        if name.endswith(".kdenlive"):
            name = name[: -len(".kdenlive")]
        return name
    return f"{Path(job.source_video).stem}_broll"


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
    args: list[str] = [find_ffmpeg(), "-y"]
    if available_sec < float(duration_sec) + 0.05:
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
        f"{float(duration_sec):.6f}",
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
    manifest_path = output / "manifests" / "broll.json"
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
    if pool_dir.is_dir():
        for candidate in sorted(pool_dir.iterdir()):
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
        if float(placement.start_sec) >= float(previous.end_sec) + 0.10 - 1e-9:
            kept_approved.append(placement)
            continue
        trimmed_end = float(placement.start_sec) - 0.10
        if trimmed_end - float(previous.start_sec) >= 1.8:
            kept_approved[-1] = previous.model_copy(
                update={"end_sec": round(trimmed_end, 6)}
            )
            kept_approved.append(placement)
            continue
        pushed_start = float(previous.end_sec) + 0.10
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
    if full_cover or job.hide_v1:
        parsed = _close_full_cover_gaps(
            parsed,
            float(transcript.edited_duration_sec)
            if transcript is not None
            else 0.0,
        )
    if overrides_path is not None:
        parsed = _apply_review_overrides(parsed, Path(overrides_path))
    parsed, _overlap_warnings = _resolve_v2_overlaps(parsed)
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
    source_stem = Path(job.source_video).stem
    stage_path: Path | None = None
    if project_name:
        stem = _project_stem(job, project_name)
        kdenlive_path = output / f"{stem}.kdenlive"
    else:
        kdenlive_path = canonical_final_kdenlive_path(
            output,
            source_stem,
        )
        stage_path = stage_kdenlive_path(output, source_stem, "broll")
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
            _layout.revisao_dir if _layout is not None else output,
            review_items,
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
