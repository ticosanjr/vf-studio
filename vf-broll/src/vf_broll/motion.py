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
    ) -> dict[str, Any]:
        return {
            "frame_offset": frame_offset,
            "x": int(x),
            "y": int(y),
            "width": int(width),
            "height": int(height),
            "opacity": 1.0,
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
    raise ValueError("unknown_ken_burns_motion")
