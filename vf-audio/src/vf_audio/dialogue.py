"""Dialogue loudness measurement for mode 2b without rendering video."""

from __future__ import annotations

import math
import tempfile
from pathlib import Path
from typing import Any

from vf_core.audio import measure_loudness
from vf_core.envelope import BaseTimeline
from vf_core.ffmpeg import (
    CoreMediaError,
    find_ffmpeg,
    probe_media,
    run_ffmpeg_safe,
)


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
            "1",
            "-ar",
            "48000",
            "-c:a",
            "pcm_s16le",
            str(dest),
        ],
        timeout=120.0,
        stage="vf_audio_dialogue_extract",
    )


def _concat_segments(
    ffmpeg: str,
    parts: list[Path],
    dest: Path,
    work_dir: Path,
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
        timeout=120.0,
        stage="vf_audio_dialogue_concat",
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
            for index, (start_sec, duration_sec) in enumerate(segments):
                part = work_dir / f"part{index}.wav"
                _extract_segment(
                    ffmpeg,
                    source,
                    part,
                    start_sec=start_sec,
                    duration_sec=duration_sec,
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
