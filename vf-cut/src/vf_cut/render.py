"""Render preview/final MP4 files from a CutPlan with separate A/V tracks."""

from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import threading
from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from functools import lru_cache, wraps
from pathlib import Path
from typing import Literal, ParamSpec, TypeVar
from uuid import uuid4

from .media import (
    MediaError,
    NvencProbe,
    find_ffmpeg,
    find_ffprobe,
    measure_loudness_details,
    normalize_loudness_2pass,
    nvenc_args,
    probe_nvenc,
    run_ffmpeg_safe,
)
from .models import SAMPLE_RATE, CutPlan, CutSegment

MACRO_BLOCK_SIZE = 8
AUDIO_BITRATE = {"preview": "128k", "final": "192k"}
TARGET_PREVIEW_FPS = 30.0

_WORK_DIR_LOCKS: dict[Path, threading.Lock] = {}
_WORK_DIR_LOCKS_GUARD = threading.Lock()
_P = ParamSpec("_P")
_R = TypeVar("_R")


def _work_dir_lock(work: Path) -> threading.Lock:
    key = work.resolve()
    with _WORK_DIR_LOCKS_GUARD:
        lock = _WORK_DIR_LOCKS.get(key)
        if lock is None:
            lock = threading.Lock()
            _WORK_DIR_LOCKS[key] = lock
        return lock


def _serialized_by_work_dir(
    func: Callable[_P, _R],
) -> Callable[_P, _R]:
    @wraps(func)
    def wrapper(*args: _P.args, **kwargs: _P.kwargs) -> _R:
        work_dir = kwargs.get("work_dir")
        if work_dir is None:
            raise TypeError("work_dir is required")
        with _work_dir_lock(Path(work_dir)):
            return func(*args, **kwargs)

    return wrapper


class RenderError(MediaError):
    """Raised when FFmpeg cannot produce a valid render."""


@dataclass(frozen=True)
class StreamInfo:
    video_duration: float
    audio_duration: float
    nb_frames: int
    fps_num: int
    fps_den: int
    width: int
    height: int
    integrated_lufs: float
    true_peak: float


ProgressCallback = Callable[[str, int, int], None]


def _replace_output(
    temporary: Path,
    output: Path,
    *,
    auto_suffix_if_locked: bool = False,
) -> Path:
    candidates = [output]
    if auto_suffix_if_locked:
        candidates.extend(
            output.with_name(f"{output.stem}_{index}{output.suffix}")
            for index in range(2, 102)
        )
    for candidate in candidates:
        try:
            os.replace(temporary, candidate)
            return candidate
        except PermissionError:
            if not auto_suffix_if_locked:
                break
    raise RenderError(
        "output file is locked; close it in the player before "
        "exporting again",
        code="output_file_locked",
        stage="finalize",
    )


def _render_timeout(default: float = 900.0) -> float:
    raw = os.environ.get("VF_CUT_FFMPEG_TIMEOUT", "")
    if raw:
        try:
            configured = float(raw)
        except ValueError:
            configured = 0.0
        if configured > 0:
            return configured
    return default


def _render_workers() -> int:
    raw = os.environ.get("VF_CUT_RENDER_WORKERS", "")
    try:
        configured = int(raw)
    except ValueError:
        configured = 2
    return max(1, min(4, configured))


def _run(
    command: list[str],
    *,
    timeout: float | None = None,
    cancel_event: threading.Event | None = None,
    stage: str = "render",
) -> subprocess.CompletedProcess[str]:
    try:
        return run_ffmpeg_safe(
            command,
            timeout=_render_timeout() if timeout is None else timeout,
            cancel_event=cancel_event,
            stage=stage,
        )
    except MediaError as exc:
        raise RenderError(
            str(exc),
            code=exc.code,
            stage=exc.stage or stage,
            command_preview=exc.command_preview,
            stderr_tail=exc.stderr_tail,
            exit_code=exc.exit_code,
        ) from exc


@lru_cache(maxsize=1)
def _encoder_probe() -> NvencProbe:
    return probe_nvenc()


def _absolute_posix(path: str | Path) -> str:
    return Path(path).resolve().as_posix()


def _concat_line(path: Path) -> str:
    escaped = _absolute_posix(path).replace("'", "'\\''")
    return f"file '{escaped}'"


def _write_concat(paths: list[Path], output: Path) -> None:
    output.write_text(
        "\n".join(_concat_line(path) for path in paths) + "\n",
        encoding="utf-8",
    )


def _segment_duration_seconds(segment: CutSegment, fps_num: int, fps_den: int) -> float:
    frames = segment.source_out_frame - segment.source_in_frame
    return frames * fps_den / fps_num


def _audio_duration_seconds(segment: CutSegment) -> float:
    return (segment.audio_source_out_sample - segment.audio_source_in_sample) / SAMPLE_RATE


def _frame_counts(plan: CutPlan, output_fps: float) -> list[int]:
    if output_fps <= 0:
        raise RenderError("output_fps must be positive")
    fps_num = plan.media.fps_num
    fps_den = plan.media.fps_den
    cumulative_seconds = 0.0
    emitted = 0
    counts: list[int] = []
    for segment in plan.segments:
        cumulative_seconds += _segment_duration_seconds(
            segment, fps_num, fps_den
        )
        target = round(cumulative_seconds * output_fps)
        count = max(1, target - emitted)
        emitted += count
        counts.append(count)

    if abs(emitted / output_fps - plan.edited_duration_sec) > (
        2.0 / output_fps
    ):
        raise RenderError(
            "Bresenham frame plan drifted: "
            f"{emitted / output_fps:.3f}s vs {plan.edited_duration_sec:.3f}s"
        )
    return counts


def _probe_video_block(path: Path) -> tuple[float, int]:
    ffprobe = find_ffprobe()
    completed = _run(
        [
            ffprobe,
            "-v",
            "error",
            "-count_frames",
            "-select_streams",
            "v:0",
            "-show_entries",
            "stream=nb_read_frames,nb_frames,duration:format=duration",
            "-of",
            "json",
            str(path),
        ],
        stage="probe_block",
    )
    payload = json.loads(completed.stdout)
    streams = payload.get("streams", [])
    stream = streams[0] if streams else {}
    format_duration = float(
        payload.get("format", {}).get("duration", 0.0) or 0.0
    )
    duration = float(stream.get("duration", format_duration) or format_duration)
    frames = int(stream.get("nb_read_frames") or stream.get("nb_frames") or 0)
    return duration, frames


def _block_digest(
    plan: CutPlan,
    source: Path,
    block: list[CutSegment],
    counts: list[int],
    *,
    mode: Literal["preview", "final"],
    output_fps: float,
    preview_height: int,
    encoder: NvencProbe,
    preset: str,
    cq: int,
) -> str:
    stat = source.stat()
    payload = {
        "source_path": str(source),
        "source_size": stat.st_size,
        "source_mtime_ns": stat.st_mtime_ns,
        "mode": mode,
        "output_fps": output_fps,
        "target_height": preview_height if mode == "preview" else plan.media.height,
        "encoder": encoder.encoder,
        "encoder_available": encoder.available,
        "encoder_aq": encoder.aq,
        "preset": preset,
        "cq": cq,
        "segments": [
            {
                "source_in_frame": segment.source_in_frame,
                "source_out_frame": segment.source_out_frame,
                "output_frames": count,
            }
            for segment, count in zip(block, counts, strict=True)
        ],
    }
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()[:12]


def _block_is_reusable(
    path: Path,
    *,
    expected_frames: int,
    output_fps: float,
) -> bool:
    if not path.is_file():
        return False
    try:
        duration, frames = _probe_video_block(path)
    except (RenderError, json.JSONDecodeError, ValueError, OSError):
        return False
    tolerance = max(2.0 / output_fps, 0.08)
    expected_duration = expected_frames / output_fps
    return (
        frames == expected_frames
        and abs(duration - expected_duration) <= tolerance
    )


def _video_chain(
    segment: CutSegment,
    mode: Literal["preview", "final"],
    fps_num: int,
    fps_den: int,
    *,
    preview_height: int,
    preview_fps: int,
    seg_frames: int,
) -> str:
    duration = _segment_duration_seconds(segment, fps_num, fps_den)
    source_fps = fps_num / fps_den
    output_fps = float(preview_fps) if mode == "preview" else source_fps
    chain = f"trim=start=0:end={duration:.9f},setpts=PTS-STARTPTS"
    if mode == "preview":
        chain += f",scale=-2:{preview_height}:flags=lanczos"
    if abs(output_fps - source_fps) > 1e-9:
        # One or two cloned tail frames absorb rounding in 60 -> 30 fps.
        chain += ",tpad=stop_mode=clone:stop_duration=0.05"
    if mode == "preview":
        chain += f",fps={preview_fps}"
    else:
        chain += f",fps={fps_num}/{fps_den}"
    chain += (
        f",trim=start_frame=0:end_frame={seg_frames},"
        "setpts=PTS-STARTPTS,setsar=1,format=yuv420p"
    )
    return chain


def _audio_chain(segment: CutSegment) -> str:
    duration = _audio_duration_seconds(segment)
    fade_in = segment.fade_in_samples / SAMPLE_RATE
    fade_out = segment.fade_out_samples / SAMPLE_RATE
    chain = f"atrim=start=0:end={duration:.9f},asetpts=PTS-STARTPTS"
    if fade_in > 0:
        chain += f",afade=t=in:st=0:d={fade_in:.9f}:curve=qsin"
    if fade_out > 0:
        chain += (
            f",afade=t=out:st={max(0.0, duration - fade_out):.9f}"
            f":d={fade_out:.9f}:curve=qsin"
        )
    chain += ",aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo"
    return chain


def _run_block_tasks(
    tasks: list[tuple[int, list[CutSegment], list[int]]],
    render_one: Callable[[tuple[int, list[CutSegment], list[int]]], Path],
    *,
    cancel_event: threading.Event | None,
    progress: ProgressCallback | None,
) -> list[Path]:
    results: dict[int, Path] = {}
    if len(tasks) == 1:
        path = render_one(tasks[0])
        results[tasks[0][0]] = path
        if progress is not None:
            progress("video_block", 1, 1)
        return [path]

    completed = 0
    executor = ThreadPoolExecutor(max_workers=min(_render_workers(), len(tasks)))
    futures = {
        executor.submit(render_one, task): task[0]
        for task in tasks
    }
    try:
        for future in as_completed(futures):
            block_index = futures[future]
            results[block_index] = future.result()
            completed += 1
            if progress is not None:
                progress("video_block", completed, len(tasks))
    except BaseException:
        if cancel_event is not None:
            cancel_event.set()
        executor.shutdown(wait=False, cancel_futures=True)
        raise
    else:
        executor.shutdown(wait=True)
    return [results[index] for index in sorted(results)]


def _render_video_blocks(
    plan: CutPlan,
    source: Path,
    work_dir: Path,
    mode: Literal["preview", "final"],
    probe: NvencProbe,
    frame_counts: list[int],
    *,
    preview_height: int,
    preview_fps: int,
    preview_preset: str,
    preview_cq: int,
    progress: ProgressCallback | None = None,
    cancel_event: threading.Event | None = None,
) -> tuple[list[Path], int]:
    ffmpeg = find_ffmpeg()
    fps_num = plan.media.fps_num
    fps_den = plan.media.fps_den
    output_fps = (
        float(preview_fps) if mode == "preview" else fps_num / fps_den
    )
    target_height = preview_height if mode == "preview" else plan.media.height
    render_preset = preview_preset if mode == "preview" else ""
    render_cq = preview_cq if mode == "preview" else 0
    quality: Literal["preview", "final"] = "preview" if mode == "preview" else "final"
    reused_indices: set[int] = set()
    tasks: list[tuple[int, list[CutSegment], list[int]]] = []
    for block_index, start in enumerate(
        range(0, len(plan.segments), MACRO_BLOCK_SIZE)
    ):
        tasks.append(
            (
                block_index,
                plan.segments[start : start + MACRO_BLOCK_SIZE],
                frame_counts[start : start + MACRO_BLOCK_SIZE],
            )
        )

    def render_one(
        task: tuple[int, list[CutSegment], list[int]],
    ) -> Path:
        block_index, block, counts = task
        expected_frames = sum(counts)
        digest = _block_digest(
            plan,
            source,
            block,
            counts,
            mode=mode,
            output_fps=output_fps,
            preview_height=target_height,
            encoder=probe,
            preset=render_preset,
            cq=render_cq,
        )
        output = work_dir / f"block_{block_index:03d}_{digest}.mp4"
        if _block_is_reusable(
            output,
            expected_frames=expected_frames,
            output_fps=output_fps,
        ):
            reused_indices.add(block_index)
            return output

        tmp_block = work_dir / (
            f".block_{block_index:03d}_{digest}.{uuid4().hex[:8]}.tmp.mp4"
        )
        command = [
            ffmpeg,
            "-hide_banner",
            "-loglevel",
            "error",
            "-y",
        ]
        filter_parts: list[str] = []
        labels: list[str] = []

        for input_index, (segment, segment_frames) in enumerate(
            zip(block, counts, strict=True)
        ):
            source_in = segment.source_in_frame * fps_den / fps_num
            duration = _segment_duration_seconds(segment, fps_num, fps_den)
            command += [
                "-ss",
                f"{source_in:.9f}",
                "-t",
                f"{duration + 0.5:.9f}",
                "-i",
                str(source),
            ]
            label = f"v{input_index}"
            chain = _video_chain(
                segment,
                mode,
                fps_num,
                fps_den,
                preview_height=preview_height,
                preview_fps=preview_fps,
                seg_frames=segment_frames,
            )
            filter_parts.append(f"[{input_index}:v]{chain}[{label}]")
            labels.append(f"[{label}]")

        if len(block) == 1:
            chain = _video_chain(
                block[0],
                mode,
                fps_num,
                fps_den,
                preview_height=preview_height,
                preview_fps=preview_fps,
                seg_frames=counts[0],
            )
            filter_parts = [f"[0:v]{chain}[outv]"]
        else:
            filter_parts.append(
                "".join(labels) + f"concat=n={len(block)}:v=1:a=0[outv]"
            )

        encoder = nvenc_args(
            probe,
            quality=quality,
            preset=preview_preset if mode == "preview" else None,
            cq=preview_cq if mode == "preview" else None,
        )
        command += [
            "-filter_complex",
            ";".join(filter_parts),
            "-map",
            "[outv]",
            "-an",
            *encoder,
            str(tmp_block),
        ]
        try:
            _run(
                command,
                cancel_event=cancel_event,
                stage=f"video_block_{block_index:02d}",
            )
            duration, frames = _probe_video_block(tmp_block)
            expected_duration = expected_frames / output_fps
            tolerance = max(2.0 / output_fps, 0.08)
            if frames != expected_frames:
                raise RenderError(
                    "block frame gate failed: "
                    f"block {block_index} has {frames} frames, "
                    f"expected {expected_frames}",
                    code="render_gate_failed",
                    stage=f"video_block_{block_index:02d}",
                )
            if abs(duration - expected_duration) > tolerance:
                raise RenderError(
                    "block duration gate failed: "
                    f"block {block_index} is {duration:.3f}s, "
                    f"expected {expected_duration:.3f}s",
                    code="render_gate_failed",
                    stage=f"video_block_{block_index:02d}",
                )
            os.replace(tmp_block, output)
        except Exception:
            tmp_block.unlink(missing_ok=True)
            raise
        return output

    results = _run_block_tasks(
        tasks,
        render_one,
        cancel_event=cancel_event,
        progress=progress,
    )
    return results, len(reused_indices)


def _render_audio_blocks(
    plan: CutPlan,
    source: Path,
    work_dir: Path,
    *,
    progress: ProgressCallback | None = None,
    cancel_event: threading.Event | None = None,
) -> list[Path]:
    ffmpeg = find_ffmpeg()
    outputs: list[Path] = []

    for block_index, start in enumerate(
        range(0, len(plan.segments), MACRO_BLOCK_SIZE)
    ):
        block = plan.segments[start : start + MACRO_BLOCK_SIZE]
        output = work_dir / f"audio_block_{block_index:02d}.wav"
        command = [
            ffmpeg,
            "-hide_banner",
            "-loglevel",
            "error",
            "-y",
        ]
        filter_parts: list[str] = []
        labels: list[str] = []

        for input_index, segment in enumerate(block):
            source_in = segment.audio_source_in_sample / SAMPLE_RATE
            duration = _audio_duration_seconds(segment)
            command += [
                "-ss",
                f"{source_in:.9f}",
                "-t",
                f"{duration + 0.5:.9f}",
                "-i",
                str(source),
            ]
            label = f"a{input_index}"
            filter_parts.append(
                f"[{input_index}:a]{_audio_chain(segment)}[{label}]"
            )
            labels.append(f"[{label}]")

        if len(block) == 1:
            filter_parts = [f"[0:a]{_audio_chain(block[0])}[outa]"]
        else:
            filter_parts.append(
                "".join(labels) + f"concat=n={len(block)}:v=0:a=1[outa]"
            )

        command += [
            "-filter_complex",
            ";".join(filter_parts),
            "-map",
            "[outa]",
            "-vn",
            "-c:a",
            "pcm_s24le",
            "-ar",
            "48000",
            "-ac",
            "2",
            str(output),
        ]
        _run(
            command,
            cancel_event=cancel_event,
            stage=f"audio_block_{block_index:02d}",
        )
        outputs.append(output)
        if progress is not None:
            progress(
                "audio_block",
                len(outputs),
                (len(plan.segments) + MACRO_BLOCK_SIZE - 1)
                // MACRO_BLOCK_SIZE,
            )

    return outputs


def _concat_blocks(
    blocks: list[Path],
    list_path: Path,
    output: Path,
    *,
    video: bool,
    cancel_event: threading.Event | None = None,
) -> None:
    ffmpeg = find_ffmpeg()
    _write_concat(blocks, list_path)
    command = [
        ffmpeg,
        "-hide_banner",
        "-loglevel",
        "error",
        "-y",
        "-f",
        "concat",
        "-safe",
        "0",
        "-i",
        str(list_path),
        "-c",
        "copy",
    ]
    command += ["-an"] if video else ["-vn"]
    command.append(str(output))
    _run(
        command,
        cancel_event=cancel_event,
        stage="concat_video" if video else "concat_audio",
    )


def _mux(
    video: Path,
    audio: Path,
    output: Path,
    *,
    bitrate: str,
    audio_filter: str = "",
    cancel_event: threading.Event | None = None,
) -> None:
    ffmpeg = find_ffmpeg()
    command = [
        ffmpeg,
        "-hide_banner",
        "-loglevel",
        "error",
        "-y",
        "-i",
        str(video),
        "-i",
        str(audio),
        "-map",
        "0:v:0",
        "-map",
        "1:a:0",
        "-c:v",
        "copy",
    ]
    if audio_filter:
        command.extend(["-af", audio_filter])
    command.extend(
        [
            "-c:a",
            "aac",
            "-b:a",
            bitrate,
            "-ar",
            "48000",
            "-movflags",
            "+faststart",
            str(output),
        ]
    )
    _run(
        command,
        cancel_event=cancel_event,
        stage="mux",
    )


def probe_stream_durations(path: str | Path) -> tuple[float, float]:
    ffprobe = find_ffprobe()
    completed = _run(
        [
            ffprobe,
            "-v",
            "error",
            "-show_entries",
            "stream=codec_type,duration:format=duration",
            "-of",
            "json",
            str(path),
        ]
    )
    payload = json.loads(completed.stdout)
    streams = payload.get("streams", [])
    video = next(
        (stream for stream in streams if stream.get("codec_type") == "video"),
        None,
    )
    audio = next(
        (stream for stream in streams if stream.get("codec_type") == "audio"),
        None,
    )
    if video is None or audio is None:
        raise RenderError(f"rendered file is missing video or audio: {path}")

    format_duration = float(payload.get("format", {}).get("duration", 0.0) or 0.0)
    video_duration = float(video.get("duration", format_duration) or format_duration)
    audio_duration = float(audio.get("duration", format_duration) or format_duration)
    return video_duration, audio_duration


def _parse_rate(value: object) -> tuple[int, int]:
    if not value:
        return (0, 1)
    numerator, separator, denominator = str(value).partition("/")
    try:
        num = int(numerator)
        den = int(denominator) if separator else 1
    except ValueError:
        return (0, 1)
    if num <= 0 or den <= 0:
        return (0, 1)
    return (num, den)


def probe_stream_info(path: str | Path) -> StreamInfo:
    ffprobe = find_ffprobe()
    completed = _run(
        [
            ffprobe,
            "-v",
            "error",
            "-count_frames",
            "-show_entries",
            (
                "stream=codec_type,width,height,r_frame_rate,duration,"
                "nb_frames,nb_read_frames:format=duration"
            ),
            "-of",
            "json",
            str(path),
        ]
    )
    payload = json.loads(completed.stdout)
    streams = payload.get("streams", [])
    video = next(
        (stream for stream in streams if stream.get("codec_type") == "video"),
        None,
    )
    audio = next(
        (stream for stream in streams if stream.get("codec_type") == "audio"),
        None,
    )
    if video is None or audio is None:
        raise RenderError(f"rendered file is missing video or audio: {path}")

    format_duration = float(
        payload.get("format", {}).get("duration", 0.0) or 0.0
    )
    video_duration = float(
        video.get("duration", format_duration) or format_duration
    )
    audio_duration = float(
        audio.get("duration", format_duration) or format_duration
    )
    fps_num, fps_den = _parse_rate(video.get("r_frame_rate"))
    integrated_lufs, true_peak = measure_loudness_details(path)
    return StreamInfo(
        video_duration=video_duration,
        audio_duration=audio_duration,
        nb_frames=int(
            video.get("nb_read_frames")
            or video.get("nb_frames")
            or 0
        ),
        fps_num=fps_num,
        fps_den=fps_den,
        width=int(video.get("width", 0) or 0),
        height=int(video.get("height", 0) or 0),
        integrated_lufs=integrated_lufs,
        true_peak=true_peak,
    )


def enforce_duration_gate(
    video_duration: float,
    audio_duration: float,
    expected_duration: float,
    target_fps: float,
) -> None:
    video_tolerance = max(2.0 / target_fps, 0.08)
    if abs(video_duration - expected_duration) > video_tolerance:
        raise RenderError(
            "video duration gate failed: "
            f"{video_duration:.3f}s != {expected_duration:.3f}s "
            f"(tolerance {video_tolerance:.3f}s)"
        )
    if abs(audio_duration - video_duration) > 0.08:
        raise RenderError(
            "audio/video sync gate failed: "
            f"audio {audio_duration:.3f}s vs video {video_duration:.3f}s"
        )


@_serialized_by_work_dir
def render_mp4(
    plan: CutPlan,
    output_path: str | Path,
    *,
    mode: Literal["preview", "final"],
    work_dir: str | Path,
    target_lufs: float = -16.0,
    preview_height: int = 480,
    preview_fps: int = 30,
    preview_preset: str = "p1",
    preview_cq: int = 28,
    normalize_preview_audio: bool = False,
    preview_gain_db: float = 0.0,
    cleanup_temp: bool = True,
    auto_suffix_if_locked: bool = True,
    progress: ProgressCallback | None = None,
    stats: dict[str, object] | None = None,
) -> Path:
    if mode not in ("preview", "final"):
        raise RenderError(f"unknown render mode: {mode!r}")
    if not plan.segments:
        raise RenderError("cut plan has no segments")
    if not plan.media.has_audio:
        raise RenderError("source has no audio track")
    if mode == "preview" and preview_height not in (360, 480, 540, 720):
        raise RenderError("preview_height must be 360, 480, 540 or 720")
    if preview_fps <= 0:
        raise RenderError("preview_fps must be positive")
    if preview_cq <= 0:
        raise RenderError("preview_cq must be positive")

    source = Path(plan.source_path).resolve()
    if not source.is_file():
        raise RenderError(f"source media not found: {source}")

    output = Path(output_path).resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    work = Path(work_dir).resolve()
    work.mkdir(parents=True, exist_ok=True)
    temporary: Path | None = output.with_name(
        f".{output.stem}.{uuid4().hex[:8]}.tmp{output.suffix}"
    )
    cancel_event = threading.Event()

    output_fps = (
        float(preview_fps)
        if mode == "preview"
        else plan.media.fps_num / plan.media.fps_den
    )
    frame_counts = _frame_counts(plan, output_fps)
    expected_frames = sum(frame_counts)
    total_blocks = (len(plan.segments) + MACRO_BLOCK_SIZE - 1) // MACRO_BLOCK_SIZE
    if stats is not None:
        stats.update(
            {
                "total_blocks": total_blocks,
                "reused_blocks": 0,
                "expected_frames": expected_frames,
                "output_fps": output_fps,
            }
        )

    free_bytes = min(
        shutil.disk_usage(work).free,
        shutil.disk_usage(output.parent).free,
    )
    estimated_mb = max(
        50.0,
        plan.edited_duration_sec * (6.0 if mode == "preview" else 18.0),
    )
    required_bytes = max(500 * 1024 * 1024, int(2 * estimated_mb * 1024 * 1024))
    if free_bytes < required_bytes:
        raise RenderError(
            "insufficient disk space for render: "
            f"{free_bytes / (1024 * 1024):.0f} MB free, "
            f"{required_bytes / (1024 * 1024):.0f} MB required",
            code="insufficient_disk_space",
            stage="preflight",
        )

    try:
        probe = _encoder_probe()
        video_blocks, reused_blocks = _render_video_blocks(
            plan,
            source,
            work,
            mode,
            probe,
            frame_counts,
            preview_height=preview_height,
            preview_fps=preview_fps,
            preview_preset=preview_preset,
            preview_cq=preview_cq,
            progress=progress,
            cancel_event=cancel_event,
        )
        if stats is not None:
            stats["reused_blocks"] = reused_blocks
        video_only = work / "video_only.mp4"
        _concat_blocks(
            video_blocks,
            work / "video_concat.txt",
            video_only,
            video=True,
            cancel_event=cancel_event,
        )

        audio_blocks = _render_audio_blocks(
            plan,
            source,
            work,
            progress=progress,
            cancel_event=cancel_event,
        )
        audio_raw = work / "audio_raw.wav"
        _concat_blocks(
            audio_blocks,
            work / "audio_concat.txt",
            audio_raw,
            video=False,
            cancel_event=cancel_event,
        )

        audio_for_mux = audio_raw
        if mode == "preview" and normalize_preview_audio:
            audio_preview = work / "audio_preview.wav"
            normalize_loudness_2pass(
                audio_raw,
                audio_preview,
                target_lufs=target_lufs,
            )
            audio_for_mux = audio_preview
        elif mode == "final":
            audio_final = work / "audio_final.wav"
            normalize_loudness_2pass(
                audio_raw,
                audio_final,
                target_lufs=target_lufs,
            )
            audio_for_mux = audio_final

        preview_filter = ""
        if (
            mode == "preview"
            and not normalize_preview_audio
            and abs(preview_gain_db) > 0.1
        ):
            preview_filter = (
                f"volume={preview_gain_db:.2f}dB,"
                "alimiter=limit=0.841395:level=false"
            )
        _mux(
            video_only,
            audio_for_mux,
            temporary,
            bitrate=AUDIO_BITRATE[mode],
            audio_filter=preview_filter,
            cancel_event=cancel_event,
        )
        if progress is not None:
            progress("mux", 1, 1)

        info = probe_stream_info(temporary)
        enforce_duration_gate(
            info.video_duration,
            info.audio_duration,
            plan.edited_duration_sec,
            output_fps,
        )
        if info.nb_frames != expected_frames:
            raise RenderError(
                "frame count gate failed: "
                f"{info.nb_frames} != {expected_frames}",
                code="render_gate_failed",
                stage="gate",
            )
        if progress is not None:
            progress("gate", 1, 1)
        if stats is not None:
            stats["nb_frames"] = info.nb_frames
            stats["video_duration_sec"] = info.video_duration
            stats["audio_duration_sec"] = info.audio_duration

        actual_output = _replace_output(
            temporary,
            output,
            auto_suffix_if_locked=auto_suffix_if_locked,
        )
        temporary = None
        if stats is not None:
            stats["output_path"] = str(actual_output)
            stats["warning"] = (
                "target_locked_used_suffix"
                if actual_output != output
                else None
            )
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
        if (
            cleanup_temp
            and os.environ.get("VF_CUT_KEEP_TEMP") != "1"
            and work != output.parent
        ):
            shutil.rmtree(work, ignore_errors=True)

    if progress is not None:
        progress("done", 1, 1)
    return actual_output
