"""OpenCV Haar speaker tracking and smoothed cover-crop keyframes."""

from __future__ import annotations

import os
import tempfile
from collections.abc import Sequence
from pathlib import Path
from typing import Any

import cv2
from vf_core.ffmpeg import CoreMediaError, find_ffmpeg, run_ffmpeg_safe

from .models import FaceTrackPoint

DEADZONE_FRAC = 0.09
EMA_ALPHA = 0.25
MAX_KEYFRAMES = 25


def _load_detector() -> tuple[Any, str] | None:
    cascade_path = os.path.join(
        cv2.data.haarcascades,
        "haarcascade_frontalface_default.xml",
    )
    cascade = cv2.CascadeClassifier(cascade_path)
    if cascade.empty():
        return None
    try:
        ffmpeg = find_ffmpeg()
    except CoreMediaError:
        return None
    return cascade, ffmpeg


def _detect_points_in_range(
    source: Path,
    cascade: Any,
    ffmpeg: str,
    *,
    source_start_sec: float,
    source_end_sec: float,
    sample_fps: float,
    edited_start_sec: float,
) -> list[FaceTrackPoint]:
    points: list[FaceTrackPoint] = []
    with tempfile.TemporaryDirectory(prefix="vf_shorts_faces_") as raw:
        frames_dir = Path(raw)
        try:
            run_ffmpeg_safe(
                [
                    ffmpeg,
                    "-y",
                    "-ss",
                    f"{max(0.0, source_start_sec):.6f}",
                    "-t",
                    f"{max(0.0, source_end_sec - source_start_sec):.6f}",
                    "-i",
                    str(source),
                    "-vf",
                    f"fps={sample_fps},scale=640:-2",
                    "-vsync",
                    "vfr",
                    str(frames_dir / "frame%06d.png"),
                ],
                timeout=300.0,
                stage="vf_shorts_face_frames",
            )
        except CoreMediaError:
            return []
        frame_files = sorted(frames_dir.glob("frame*.png"))
        for index, frame_path in enumerate(frame_files):
            image = cv2.imread(str(frame_path))
            if image is None:
                continue
            height, width = image.shape[:2]
            if width <= 0 or height <= 0:
                continue
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            faces = cascade.detectMultiScale(
                gray,
                scaleFactor=1.1,
                minNeighbors=4,
                minSize=(40, 40),
            )
            if len(faces) == 0:
                continue
            x, y, face_w, face_h = max(
                faces,
                key=lambda rect: int(rect[2]) * int(rect[3]),
            )
            points.append(
                FaceTrackPoint(
                    time_sec=edited_start_sec + index / sample_fps,
                    cx=min(1.0, max(0.0, (x + face_w / 2.0) / width)),
                    cy=min(1.0, max(0.0, (y + face_h / 2.0) / height)),
                    detected=True,
                )
            )
    return points


def track_speaker_centers(
    video_path: Path,
    start_sec: float,
    end_sec: float,
    *,
    sample_fps: float = 2.0,
) -> list[FaceTrackPoint]:
    """Detect the largest frontal face per sampled frame (2 fps)."""
    if end_sec <= start_sec or sample_fps <= 0:
        return []
    source = Path(video_path).expanduser()
    if not source.is_file():
        return []
    detector = _load_detector()
    if detector is None:
        return []
    cascade, ffmpeg = detector
    return _detect_points_in_range(
        source,
        cascade,
        ffmpeg,
        source_start_sec=float(start_sec),
        source_end_sec=float(end_sec),
        sample_fps=float(sample_fps),
        edited_start_sec=float(start_sec),
    )


def _segment_values(
    segment: Any,
) -> tuple[float, float, float | None, float] | None:
    if isinstance(segment, dict):
        getter = segment.get
    else:
        getter = lambda key: getattr(segment, key, None)  # noqa: E731
    try:
        start = float(getter("source_start_sec"))
        end = float(getter("source_end_sec"))
        raw_edited = getter("edited_start_sec")
        edited = float(raw_edited) if raw_edited is not None else None
        raw_duration = getter("duration_sec")
        duration = (
            float(raw_duration)
            if raw_duration is not None
            else end - start
        )
    except (TypeError, ValueError):
        return None
    if end <= start or duration <= 0:
        return None
    return start, end, edited, duration


def track_speaker_centers_from_segments(
    video_path: Path,
    source_segments: Sequence[Any],
    *,
    sample_fps: float = 2.0,
) -> list[FaceTrackPoint]:
    """Track faces over real source segments, in edited (Short) time.

    Each segment (as returned by
    ``vf_core.envelope.map_edited_window_to_source``) is sampled at its
    *source* interval and points are remapped to
    ``[edited_start, edited_start + duration]``, so mode ``2b`` cuts
    stay frame-synchronized with the sliced Short timeline.
    """
    if sample_fps <= 0:
        return []
    source = Path(video_path).expanduser()
    if not source.is_file():
        return []
    detector = _load_detector()
    if detector is None:
        return []
    cascade, ffmpeg = detector
    points: list[FaceTrackPoint] = []
    edited_cursor = 0.0
    for segment in source_segments:
        values = _segment_values(segment)
        if values is None:
            continue
        seg_start, seg_end, seg_edited, seg_duration = values
        edited_start = edited_cursor if seg_edited is None else seg_edited
        points.extend(
            _detect_points_in_range(
                source,
                cascade,
                ffmpeg,
                source_start_sec=seg_start,
                source_end_sec=seg_end,
                sample_fps=float(sample_fps),
                edited_start_sec=edited_start,
            )
        )
        edited_cursor = edited_start + seg_duration
    points.sort(key=lambda point: point.time_sec)
    return points


def _cover_rect(
    anchor_cx: float,
    anchor_cy: float,
    *,
    source_width: int,
    source_height: int,
    target_width: int,
    target_height: int,
) -> dict[str, Any]:
    scale = max(
        target_width / source_width,
        target_height / source_height,
    )
    rect_w = int(round(source_width * scale))
    rect_h = int(round(source_height * scale))
    desired_x = int(round(target_width / 2.0 - anchor_cx * rect_w))
    desired_y = int(round(target_height / 2.0 - anchor_cy * rect_h))
    x = max(target_width - rect_w, min(0, desired_x))
    y = max(target_height - rect_h, min(0, desired_y))
    return {
        "x": int(x),
        "y": int(y),
        "width": int(rect_w),
        "height": int(rect_h),
        "opacity": 1.0,
        "rotation": 0.0,
    }


def build_smoothed_crop_keyframes(
    points: Sequence[FaceTrackPoint],
    *,
    duration_sec: float,
    fps_num: int,
    fps_den: int,
    source_width: int,
    source_height: int,
    target_width: int,
    target_height: int,
    max_keyframes: int = MAX_KEYFRAMES,
) -> list[dict[str, Any]]:
    """Smooth face centers (deadzone + EMA) into cover qtblend rects."""
    if fps_num <= 0 or fps_den <= 0:
        raise ValueError("invalid_fps")
    if source_width <= 0 or source_height <= 0:
        raise ValueError("invalid_source_size")
    if target_width <= 0 or target_height <= 0:
        raise ValueError("invalid_target_size")
    if duration_sec <= 0:
        return []
    duration_frames = max(
        1,
        int(round(duration_sec * fps_num / fps_den)),
    )
    cap = max(1, int(max_keyframes))

    def centered() -> dict[str, Any]:
        return _cover_rect(
            0.5,
            0.5,
            source_width=source_width,
            source_height=source_height,
            target_width=target_width,
            target_height=target_height,
        )

    if not points:
        rect = centered()
        return [{"frame_offset": 0, **rect}]

    anchor_cx = float(points[0].cx)
    anchor_cy = float(points[0].cy)
    smoothed: list[tuple[float, dict[str, Any]]] = []
    for point in points:
        if abs(float(point.cx) - anchor_cx) >= DEADZONE_FRAC:
            anchor_cx += EMA_ALPHA * (float(point.cx) - anchor_cx)
        if abs(float(point.cy) - anchor_cy) >= DEADZONE_FRAC:
            anchor_cy += EMA_ALPHA * (float(point.cy) - anchor_cy)
        smoothed.append(
            (
                float(point.time_sec),
                _cover_rect(
                    anchor_cx,
                    anchor_cy,
                    source_width=source_width,
                    source_height=source_height,
                    target_width=target_width,
                    target_height=target_height,
                ),
            )
        )
    if len(smoothed) > cap:
        indices = {
            int(round(index * (len(smoothed) - 1) / (cap - 1)))
            if cap > 1
            else 0
            for index in range(cap)
        }
        smoothed = [
            smoothed[index] for index in sorted(indices)
        ]

    keyframes: list[dict[str, Any]] = []
    for moment, rect in smoothed:
        frame_offset = min(
            duration_frames - 1,
            max(0, int(round(moment * fps_num / fps_den))),
        )
        entry = {"frame_offset": frame_offset, **rect}
        if (
            keyframes
            and keyframes[-1]["frame_offset"] == frame_offset
        ):
            keyframes[-1] = entry
        else:
            keyframes.append(entry)
    if keyframes and int(keyframes[0]["frame_offset"]) > 0:
        first = dict(keyframes[0])
        first["frame_offset"] = 0
        keyframes.insert(0, first)
    if not keyframes:
        rect = centered()
        return [{"frame_offset": 0, **rect}]
    return keyframes
