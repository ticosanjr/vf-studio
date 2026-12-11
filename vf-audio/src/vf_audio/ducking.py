"""Speech intervals, smooth ducking keyframes and music loop segments."""

from __future__ import annotations

import math
from collections.abc import Sequence

from vf_core.contracts import EditedTranscript


def build_speech_intervals(
    transcript: EditedTranscript,
    *,
    merge_pause_sec: float = 0.40,
) -> list[tuple[float, float]]:
    """Merge sentence bounds separated by pauses below the threshold."""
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
    relative = [
        (start - clip_timeline_start_sec, end - clip_timeline_start_sec)
        for start, end in speech_intervals
    ]
    intervals = _merge_relative_intervals(
        relative,
        clip_duration_sec=clip_duration_sec,
    )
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
