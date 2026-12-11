"""Presenter foreground alpha extraction for text-behind effects."""

from __future__ import annotations

import importlib.util
import os
import tempfile
import time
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
from vf_core.progress import TaskProgress, compute_task_timeout

from .renderer import _webm_has_alpha

_MODEL_FILENAME = "u2net_human_seg.onnx"


def _model_cache_path() -> Path:
    env_home = os.environ.get("U2NET_HOME")
    if env_home:
        return Path(env_home).expanduser() / _MODEL_FILENAME
    return Path.home() / ".u2net" / _MODEL_FILENAME

SegmentFrameFn = Callable[[np.ndarray], Any]


def _default_segment_fn(
    *,
    init_timeout_sec: float = 45.0,
) -> SegmentFrameFn:
    from concurrent.futures import ThreadPoolExecutor

    def _create_session() -> Any:
        try:
            import rembg
        except ImportError as exc:
            raise RuntimeError("matte_dependency_missing") from exc
        return rembg.new_session("u2net_human_seg")

    executor = ThreadPoolExecutor(max_workers=1)
    try:
        session = executor.submit(_create_session).result(
            timeout=float(init_timeout_sec)
        )
    except TimeoutError as exc:
        executor.shutdown(wait=False, cancel_futures=True)
        raise TimeoutError("matte_timeout") from exc
    except BaseException:
        executor.shutdown(wait=False, cancel_futures=True)
        raise
    executor.shutdown(wait=False)

    def segment(frame_rgb: np.ndarray) -> np.ndarray:
        import rembg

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


def matte_health_check(
    *,
    smoke_test: bool = False,
    timeout_sec: float = 15.0,
) -> dict[str, Any]:
    """Report matte availability/cache without ever downloading weights."""
    rembg_ok = importlib.util.find_spec("rembg") is not None
    onnx_ok = importlib.util.find_spec("onnxruntime") is not None
    model_path = _model_cache_path()
    model_cached = model_path.is_file()
    payload: dict[str, Any] = {
        "ok": bool(rembg_ok and onnx_ok and model_cached),
        "rembg_available": rembg_ok,
        "onnxruntime_available": onnx_ok,
        "model_cached": model_cached,
        "model_path": str(model_path),
        "smoke_tested": False,
    }
    if not smoke_test:
        return payload
    if not (rembg_ok and onnx_ok and model_cached):
        payload["smoke_error"] = "matte_not_ready"
        return payload
    from concurrent.futures import ThreadPoolExecutor

    def _smoke() -> np.ndarray:
        segment = _default_segment_fn()
        frame = np.zeros((64, 64, 3), dtype=np.uint8)
        return np.asarray(segment(frame))

    executor = ThreadPoolExecutor(max_workers=1)
    try:
        alpha = executor.submit(_smoke).result(timeout=float(timeout_sec))
    except TimeoutError:
        executor.shutdown(wait=False, cancel_futures=True)
        payload["smoke_error"] = "matte_timeout"
        return payload
    except Exception as exc:  # noqa: BLE001 - reported, not raised
        executor.shutdown(wait=False, cancel_futures=True)
        payload["smoke_error"] = f"{type(exc).__name__}: {exc}"
        return payload
    executor.shutdown(wait=False)
    payload["smoke_tested"] = True
    payload["ok"] = bool(alpha.size > 0)
    return payload


def _normalize_alpha(raw: Any, shape: tuple[int, int]) -> np.ndarray:
    array = np.asarray(raw)
    if array.ndim == 3 and array.shape[2] >= 4:
        array = array[:, :, 3]
    elif array.ndim == 3:
        array = array[:, :, 0]
    if array.shape != shape:
        image = Image.fromarray(array.astype(np.uint8))
        image = image.resize(
            (shape[1], shape[0]), resample=Image.BILINEAR
        )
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
    matte_max_width: int = 640,
    deadline: float | None = None,
    progress: TaskProgress | None = None,
) -> None:
    for index, frame_path in enumerate(frame_files):
        if deadline is not None and time.monotonic() > deadline:
            raise TimeoutError("matte_timeout")
        if progress is not None:
            progress.update(index, f"matte frame {index + 1}")
        with Image.open(frame_path) as image:
            rgb = np.asarray(image.convert("RGB"))
        original_shape = (rgb.shape[0], rgb.shape[1])
        seg_rgb = rgb
        if matte_max_width > 0 and rgb.shape[1] > matte_max_width:
            seg_height = max(
                1,
                int(round(rgb.shape[0] * matte_max_width / rgb.shape[1])),
            )
            seg_rgb = np.asarray(
                Image.fromarray(rgb).resize(
                    (int(matte_max_width), seg_height),
                    resample=Image.BILINEAR,
                )
            )
        alpha = _normalize_alpha(
            segment(seg_rgb),
            (seg_rgb.shape[0], seg_rgb.shape[1]),
        )
        if alpha.shape != original_shape:
            alpha = np.asarray(
                Image.fromarray(alpha).resize(
                    (original_shape[1], original_shape[0]),
                    resample=Image.BILINEAR,
                )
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
    timeout: float = 300.0,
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
        timeout=float(timeout),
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
    timeout: float = 300.0,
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
        timeout=float(timeout),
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
    timeout_sec: float | None = None,
    init_timeout_sec: float = 45.0,
    matte_max_width: int = 640,
    progress_dir: Path | None = None,
) -> MediaProbe:
    """Render only [start, start+duration] of the presenter with alpha."""
    if duration_sec > max_duration_sec:
        raise ValueError("matte_window_too_long")
    if duration_sec <= 0 or fps <= 0:
        raise ValueError("invalid_matte_duration")
    source = Path(source_video).expanduser()
    if not source.is_file():
        raise FileNotFoundError("video_not_found")
    effective_fps = min(int(fps), 30)
    expected_frames = max(1, int(round(duration_sec * effective_fps)))
    budget = (
        float(timeout_sec)
        if timeout_sec is not None
        else compute_task_timeout(
            expected_frames,
            base_sec=60.0,
            per_unit_sec=1.0,
            max_sec=600.0,
        )
    )
    deadline = time.monotonic() + budget
    segment = (
        segment_frame_fn
        if segment_frame_fn is not None
        else _default_segment_fn(init_timeout_sec=init_timeout_sec)
    )
    dest = Path(output_webm).expanduser()
    if dest.suffix.lower() != ".webm":
        dest = dest.with_suffix(".webm")
    dest.parent.mkdir(parents=True, exist_ok=True)
    progress = TaskProgress(
        progress_dir if progress_dir is not None else dest.parent,
        "matte",
        expected_frames,
    )
    progress.update(0, "matte_start")

    def _remaining() -> float:
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            raise TimeoutError("matte_timeout")
        return remaining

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
                fps=effective_fps,
                timeout=_remaining(),
            )
            if not frame_files:
                raise ValueError("invalid_matte_source")
            _segment_frames_to_rgba(
                frame_files,
                rgba_dir,
                segment=segment,
                feather_px=feather_px,
                matte_max_width=int(matte_max_width),
                deadline=deadline,
                progress=progress,
            )
            _encode_alpha_webm(
                ffmpeg,
                rgba_dir,
                temporary,
                fps=effective_fps,
                timeout=_remaining(),
            )
        progress.done("matte_done")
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
    timeout_sec: float | None = None,
    init_timeout_sec: float = 45.0,
    matte_max_width: int = 640,
    progress_dir: Path | None = None,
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
    effective_fps = min(int(fps), 30)
    expected_frames = max(
        1, int(round(total_duration * effective_fps))
    )
    budget = (
        float(timeout_sec)
        if timeout_sec is not None
        else compute_task_timeout(
            expected_frames,
            base_sec=60.0,
            per_unit_sec=1.0,
            max_sec=600.0,
        )
    )
    deadline = time.monotonic() + budget
    segment = (
        segment_frame_fn
        if segment_frame_fn is not None
        else _default_segment_fn(init_timeout_sec=init_timeout_sec)
    )
    dest = Path(output_webm).expanduser()
    if dest.suffix.lower() != ".webm":
        dest = dest.with_suffix(".webm")
    dest.parent.mkdir(parents=True, exist_ok=True)
    progress = TaskProgress(
        progress_dir if progress_dir is not None else dest.parent,
        "matte",
        expected_frames,
    )
    progress.update(0, "matte_start")

    def _remaining() -> float:
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            raise TimeoutError("matte_timeout")
        return remaining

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
                        fps=effective_fps,
                        timeout=_remaining(),
                    )
                )
            if not frame_files:
                raise ValueError("invalid_matte_source")
            _segment_frames_to_rgba(
                frame_files,
                rgba_dir,
                segment=segment,
                feather_px=feather_px,
                matte_max_width=int(matte_max_width),
                deadline=deadline,
                progress=progress,
            )
            _encode_alpha_webm(
                ffmpeg,
                rgba_dir,
                temporary,
                fps=effective_fps,
                timeout=_remaining(),
            )
        progress.done("matte_done")
        return _finish_alpha_webm(temporary, dest)
    except CoreMediaError as exc:
        raise ValueError("invalid_matte_source") from exc
    finally:
        temporary.unlink(missing_ok=True)
