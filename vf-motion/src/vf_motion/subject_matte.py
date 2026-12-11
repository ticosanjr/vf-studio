"""Presenter foreground alpha extraction for text-behind effects."""

from __future__ import annotations

import tempfile
from collections.abc import Callable, Sequence
from pathlib import Path
from typing import Any
from uuid import uuid4

import numpy as np
from PIL import Image, ImageFilter
from vf_core.ffmpeg import (
    CoreMediaError,
    MediaProbe,
    find_ffmpeg,
    probe_media,
    run_ffmpeg_safe,
)

from .renderer import _webm_has_alpha

SegmentFrameFn = Callable[[np.ndarray], Any]


def _default_segment_fn() -> SegmentFrameFn:
    try:
        import rembg
    except ImportError as exc:
        raise RuntimeError("matte_dependency_missing") from exc
    session = rembg.new_session("u2net_human_seg")

    def segment(frame_rgb: np.ndarray) -> np.ndarray:
        result = rembg.remove(
            frame_rgb,
            session=session,
            alpha_matting=False,
        )
        if isinstance(result, (bytes, bytearray)):
            from io import BytesIO

            with Image.open(BytesIO(bytes(result))) as image:
                array = np.asarray(image.convert("RGBA"))
        elif isinstance(result, Image.Image):
            array = np.asarray(result.convert("RGBA"))
        else:
            array = np.asarray(result)
        if array.ndim == 3 and array.shape[2] >= 4:
            return array[:, :, 3]
        if array.ndim == 3:
            return array[:, :, 0]
        return array

    return segment


def _normalize_alpha(raw: Any, shape: tuple[int, int]) -> np.ndarray:
    array = np.asarray(raw)
    if array.ndim == 3 and array.shape[2] >= 4:
        array = array[:, :, 3]
    elif array.ndim == 3:
        array = array[:, :, 0]
    if array.shape != shape:
        image = Image.fromarray(array.astype(np.uint8))
        image = image.resize((shape[1], shape[0]))
        array = np.asarray(image)
    if array.dtype != np.uint8:
        scaled = np.clip(array.astype(np.float64), 0.0, 1.0)
        array = (scaled * 255).astype(np.uint8)
    return array


def _segment_frames_to_rgba(
    frame_files: Sequence[Path],
    rgba_dir: Path,
    *,
    segment: SegmentFrameFn,
    feather_px: float,
) -> None:
    for index, frame_path in enumerate(frame_files):
        with Image.open(frame_path) as image:
            rgb = np.asarray(image.convert("RGB"))
        alpha = _normalize_alpha(
            segment(rgb),
            (rgb.shape[0], rgb.shape[1]),
        )
        if feather_px > 0:
            alpha_image = Image.fromarray(alpha).filter(
                ImageFilter.GaussianBlur(radius=float(feather_px))
            )
            alpha = np.asarray(alpha_image)
        rgba = np.dstack([rgb, alpha]).astype(np.uint8)
        Image.fromarray(rgba, mode="RGBA").save(
            rgba_dir / f"frame{index:06d}.png",
            format="PNG",
        )


def _encode_alpha_webm(
    ffmpeg: str,
    rgba_dir: Path,
    temporary: Path,
    *,
    fps: int,
) -> None:
    run_ffmpeg_safe(
        [
            ffmpeg,
            "-y",
            "-framerate",
            str(int(fps)),
            "-i",
            str(rgba_dir / "frame%06d.png"),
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
        ],
        timeout=300.0,
        stage="vf_motion_matte_encode",
    )


def _extract_frames(
    ffmpeg: str,
    source: Path,
    start_sec: float,
    duration_sec: float,
    frames_dir: Path,
    *,
    fps: int,
) -> list[Path]:
    frames_dir.mkdir(parents=True, exist_ok=True)
    run_ffmpeg_safe(
        [
            ffmpeg,
            "-y",
            "-ss",
            f"{max(0.0, float(start_sec)):.6f}",
            "-t",
            f"{float(duration_sec):.6f}",
            "-i",
            str(source),
            "-vf",
            f"fps={int(fps)}",
            "-vsync",
            "vfr",
            str(frames_dir / "frame%06d.png"),
        ],
        timeout=300.0,
        stage="vf_motion_matte_frames",
    )
    return sorted(frames_dir.glob("frame*.png"))


def _finish_alpha_webm(
    temporary: Path,
    dest: Path,
) -> MediaProbe:
    probe = probe_media(temporary)
    if not probe.has_video or not _webm_has_alpha(temporary):
        raise ValueError("invalid_alpha_webm")
    temporary.replace(dest)
    return probe_media(dest)


def render_foreground_alpha_webm(
    source_video: Path,
    source_start_sec: float,
    duration_sec: float,
    output_webm: Path,
    *,
    fps: int = 30,
    max_duration_sec: float = 8.0,
    feather_px: float = 1.5,
    segment_frame_fn: SegmentFrameFn | None = None,
) -> MediaProbe:
    """Render only [start, start+duration] of the presenter with alpha."""
    if duration_sec > max_duration_sec:
        raise ValueError("matte_window_too_long")
    if duration_sec <= 0 or fps <= 0:
        raise ValueError("invalid_matte_duration")
    source = Path(source_video).expanduser()
    if not source.is_file():
        raise FileNotFoundError("video_not_found")
    segment = (
        segment_frame_fn
        if segment_frame_fn is not None
        else _default_segment_fn()
    )
    dest = Path(output_webm).expanduser()
    if dest.suffix.lower() != ".webm":
        dest = dest.with_suffix(".webm")
    dest.parent.mkdir(parents=True, exist_ok=True)
    temporary = dest.with_name(
        f".{dest.stem}.{uuid4().hex}.tmp.webm"
    )
    try:
        ffmpeg = find_ffmpeg()
        with tempfile.TemporaryDirectory(
            prefix="vf_motion_matte_"
        ) as raw_dir:
            work_dir = Path(raw_dir)
            frames_dir = work_dir / "frames"
            rgba_dir = work_dir / "rgba"
            rgba_dir.mkdir()
            frame_files = _extract_frames(
                ffmpeg,
                source,
                float(source_start_sec),
                float(duration_sec),
                frames_dir,
                fps=int(fps),
            )
            if not frame_files:
                raise ValueError("invalid_matte_source")
            _segment_frames_to_rgba(
                frame_files,
                rgba_dir,
                segment=segment,
                feather_px=feather_px,
            )
            _encode_alpha_webm(ffmpeg, rgba_dir, temporary, fps=int(fps))
        return _finish_alpha_webm(temporary, dest)
    except CoreMediaError as exc:
        raise ValueError("invalid_matte_source") from exc
    finally:
        temporary.unlink(missing_ok=True)


def _segment_bounds(segment: Any) -> tuple[float, float] | None:
    if isinstance(segment, dict):
        getter = segment.get
    else:
        getter = lambda key: getattr(segment, key, None)  # noqa: E731
    try:
        start = float(getter("source_start_sec"))
        end = float(getter("source_end_sec"))
    except (TypeError, ValueError):
        return None
    if end <= start or start < 0:
        return None
    return start, end


def render_foreground_alpha_webm_from_segments(
    source_video: Path,
    source_segments: Sequence[Any],
    output_webm: Path,
    *,
    fps: int = 30,
    max_duration_sec: float = 8.0,
    feather_px: float = 1.5,
    segment_frame_fn: SegmentFrameFn | None = None,
) -> MediaProbe:
    """Matte the presenter by stitching real BaseTimeline source segments.

    ``source_segments`` comes from
    ``vf_core.envelope.map_edited_window_to_source``; frames are
    extracted per segment in order, so the alpha track stays frame
    synchronized with the edited (mode ``2b``) timeline across cuts.
    """
    if fps <= 0:
        raise ValueError("invalid_matte_duration")
    bounds = [
        value
        for value in (_segment_bounds(segment) for segment in source_segments)
        if value is not None
    ]
    total_duration = sum(end - start for start, end in bounds)
    if total_duration > max_duration_sec:
        raise ValueError("matte_window_too_long")
    if total_duration <= 0:
        raise ValueError("invalid_matte_duration")
    source = Path(source_video).expanduser()
    if not source.is_file():
        raise FileNotFoundError("video_not_found")
    segment = (
        segment_frame_fn
        if segment_frame_fn is not None
        else _default_segment_fn()
    )
    dest = Path(output_webm).expanduser()
    if dest.suffix.lower() != ".webm":
        dest = dest.with_suffix(".webm")
    dest.parent.mkdir(parents=True, exist_ok=True)
    temporary = dest.with_name(
        f".{dest.stem}.{uuid4().hex}.tmp.webm"
    )
    try:
        ffmpeg = find_ffmpeg()
        with tempfile.TemporaryDirectory(
            prefix="vf_motion_matte_segments_"
        ) as raw_dir:
            work_dir = Path(raw_dir)
            rgba_dir = work_dir / "rgba"
            rgba_dir.mkdir()
            frame_files: list[Path] = []
            for seg_index, (seg_start, seg_end) in enumerate(bounds):
                frame_files.extend(
                    _extract_frames(
                        ffmpeg,
                        source,
                        seg_start,
                        seg_end - seg_start,
                        work_dir / f"seg{seg_index:03d}",
                        fps=int(fps),
                    )
                )
            if not frame_files:
                raise ValueError("invalid_matte_source")
            _segment_frames_to_rgba(
                frame_files,
                rgba_dir,
                segment=segment,
                feather_px=feather_px,
            )
            _encode_alpha_webm(ffmpeg, rgba_dir, temporary, fps=int(fps))
        return _finish_alpha_webm(temporary, dest)
    except CoreMediaError as exc:
        raise ValueError("invalid_matte_source") from exc
    finally:
        temporary.unlink(missing_ok=True)
