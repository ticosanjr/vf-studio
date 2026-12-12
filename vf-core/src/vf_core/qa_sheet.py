"""Visual QA contact sheets rendered from real Kdenlive frames."""

from __future__ import annotations

import html
import json
import math
import os
import tempfile
import threading
import time
import xml.etree.ElementTree as ET
from collections.abc import Sequence
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw

from .ffmpeg import CoreMediaError, find_ffmpeg, run_ffmpeg_safe
from .kdenlive import validate_kdenlive_file
from .melt import _run_melt, find_melt


def _parse_project_timing(
    project: Path,
) -> tuple[Any, int, int, int]:
    """Single XML parse returning (root, fps_num, fps_den, total_frames)."""
    try:
        root = ET.parse(project).getroot()
    except (ET.ParseError, OSError) as exc:
        raise CoreMediaError(
            f"could not read Kdenlive profile: {exc}",
            code="invalid_kdenlive_file",
        ) from exc
    profile = root.find("profile")
    if profile is None:
        raise CoreMediaError(
            "Kdenlive profile missing",
            code="invalid_kdenlive_file",
        )
    try:
        fps_num = int(profile.get("frame_rate_num", "25"))
        fps_den = int(profile.get("frame_rate_den", "1"))
    except ValueError as exc:
        raise CoreMediaError(
            "invalid Kdenlive frame rate",
            code="invalid_kdenlive_file",
        ) from exc
    if fps_num <= 0 or fps_den <= 0:
        raise CoreMediaError(
            "invalid Kdenlive frame rate",
            code="invalid_kdenlive_file",
        )
    try:
        report = validate_kdenlive_file(project, parsed_root=root)
        total_frames = int(report.get("total_frames") or 0)
    except (OSError, ValueError):
        total_frames = 0
    return root, fps_num, fps_den, total_frames


def _sample_frame_indices(
    total_frames: int,
    count: int,
) -> list[int]:
    if total_frames <= 0 or count <= 0:
        return []
    count = min(count, total_frames)
    if count == 1:
        return [total_frames // 2]
    indices = {
        int(round(index * (total_frames - 1) / (count - 1)))
        for index in range(count)
    }
    return sorted(indices)


def _melt_env(melt: Path) -> dict[str, str]:
    environment = os.environ.copy()
    environment["PATH"] = (
        str(melt.parent) + os.pathsep + environment.get("PATH", "")
    )
    return environment


def _extract_frame_png(
    melt: Path,
    project: Path,
    frame: int,
    dest_png: Path,
    *,
    timeout_sec: float,
    cancel_event: threading.Event | None = None,
) -> bool:
    if cancel_event is not None and cancel_event.is_set():
        return False
    command = [
        str(melt),
        str(project),
        f"in={frame}",
        f"out={frame}",
        "-consumer",
        f"avformat:{dest_png}",
        "f=image2",
        "terminate_on_pause=1",
    ]
    try:
        _run_melt(
            command,
            cwd=project.parent,
            timeout=float(timeout_sec),
            env=_melt_env(melt),
        )
    except CoreMediaError as exc:
        if exc.code == "melt_timeout":
            raise
        return False
    return dest_png.is_file() and dest_png.stat().st_size > 0


def _fallback_frame_via_mkv(
    melt: Path,
    project: Path,
    frame: int,
    dest_png: Path,
    *,
    timeout_sec: float,
    fps: float,
    cancel_event: threading.Event | None = None,
) -> bool:
    if cancel_event is not None and cancel_event.is_set():
        return False
    with tempfile.TemporaryDirectory(prefix="vf_core_qa_mkv_") as raw:
        mkv_path = Path(raw) / "project.mkv"
        command = [
            str(melt),
            str(project),
            "-consumer",
            f"avformat:{mkv_path}",
            "f=matroska",
            "vcodec=libx264",
            "pix_fmt=yuv420p",
            "acodec=aac",
            "terminate_on_pause=1",
        ]
        _run_melt(
            command,
            cwd=project.parent,
            timeout=float(timeout_sec),
            env=_melt_env(melt),
        )
        if not mkv_path.is_file():
            return False
        timestamp = frame / fps if fps > 0 else 0.0
        ffmpeg = find_ffmpeg()
        run_ffmpeg_safe(
            [
                ffmpeg,
                "-y",
                "-ss",
                f"{timestamp:.6f}",
                "-i",
                str(mkv_path),
                "-frames:v",
                "1",
                str(dest_png),
            ],
            timeout=float(timeout_sec),
            stage="vf_core_qa_fallback_frame",
        )
    return dest_png.is_file() and dest_png.stat().st_size > 0


def _qa_time_budget(
    frame_count: int,
    total_sec: float,
    timeout_sec: float,
) -> tuple[float, float]:
    """Adaptive budget: ``timeout_sec <= 0`` scales with work size."""
    count = max(1, int(frame_count))
    if timeout_sec is not None and float(timeout_sec) > 0:
        budget = float(timeout_sec)
        return budget, max(25.0, budget / count)
    budget = max(120.0, 20.0 * count + max(0.0, total_sec) * 0.05)
    return budget, max(25.0, budget / count)


def _format_cell_timestamp(timestamp_sec: float) -> str:
    total = max(0.0, float(timestamp_sec))
    minutes = int(total // 60)
    seconds = total % 60
    return f"{minutes:02d}:{seconds:04.1f}"


def _directed_samples(
    job_state_path: Path | str,
    *,
    total_frames: int,
    fps: float,
    max_frames: int,
) -> list[tuple[int, str]]:
    """Sample frames at real broll/motion/camera_fx asset windows.

    Motion assets are guaranteed: every approved motion item is
    sampled once at ``start + min(1.8, max(0.3, span * 0.45))``
    (middle of its static readable state) before any other
    samples are distributed, up to a 24-frame cap.
    """
    try:
        job_path = Path(job_state_path).expanduser().resolve()
        if not job_state_path or not job_path.is_file():
            return []
        job = json.loads(job_path.read_text(encoding="utf-8-sig"))
        raw_manifests = job.get("manifests") if isinstance(job, dict) else None
        if not isinstance(raw_manifests, dict):
            return []
    except (OSError, ValueError, json.JSONDecodeError):
        return []
    total_sec = total_frames / fps if fps > 0 and total_frames > 0 else 0.0

    def _to_frame(ts: float) -> int:
        clamped = max(0.0, ts)
        if total_sec > 0:
            clamped = min(clamped, total_sec)
        frame = int(round(clamped * fps)) if fps > 0 else 0
        if total_frames > 0:
            frame = max(0, min(frame, total_frames - 1))
        return frame

    motion_by_frame: dict[int, str] = {}
    other_by_frame: dict[int, str] = {}

    def add_window(
        target: dict[int, str], start: float, end: float, label: str
    ) -> None:
        if end <= start:
            return
        span = end - start
        inset = min(0.3, span * 0.1)
        for ts in (
            start + inset,
            (start + end) / 2.0,
            max(start, end - inset),
        ):
            target.setdefault(_to_frame(ts), label)

    for stage, raw_path in raw_manifests.items():
        if not isinstance(raw_path, str) or not raw_path:
            continue
        manifest_path = Path(raw_path).expanduser()
        if not manifest_path.is_absolute():
            manifest_path = job_path.parent / manifest_path
        if not manifest_path.is_file():
            continue
        try:
            payload = json.loads(
                manifest_path.read_text(encoding="utf-8-sig")
            )
        except (OSError, ValueError, json.JSONDecodeError):
            continue
        if not isinstance(payload, dict):
            continue
        assets = payload.get("assets")
        if isinstance(assets, list):
            for asset in assets:
                if not isinstance(asset, dict):
                    continue
                if asset.get("approved") is False:
                    continue
                kind = str(asset.get("kind") or "")
                if stage not in {"broll", "motion"} and kind not in {
                    "video",
                    "image",
                    "card",
                }:
                    continue
                try:
                    start = float(asset.get("start_sec", 0.0))
                    end = float(asset.get("end_sec", 0.0))
                except (TypeError, ValueError):
                    continue
                if end <= start:
                    continue
                asset_id = str(asset.get("asset_id") or "asset")
                if stage == "motion":
                    span = end - start
                    ts = start + min(1.8, max(0.3, span * 0.45))
                    ts = min(ts, end)
                    motion_by_frame.setdefault(
                        _to_frame(ts), f"{asset_id} @{ts:.1f}s"
                    )
                else:
                    add_window(
                        other_by_frame, start, end, f"{stage}:{asset_id}"
                    )
        meta = payload.get("meta")
        camera_fx = meta.get("v1_camera_fx") if isinstance(meta, dict) else None
        if isinstance(camera_fx, list):
            for item in camera_fx:
                if not isinstance(item, dict):
                    continue
                try:
                    start = float(item.get("start_sec", 0.0))
                    end = float(item.get("end_sec", 0.0))
                except (TypeError, ValueError):
                    continue
                effect = str(item.get("effect") or "camera_fx")
                add_window(
                    other_by_frame, start, end, f"camera_fx:{effect}"
                )
    motion_ordered = sorted(motion_by_frame.items())
    other_ordered = sorted(other_by_frame.items())
    if not motion_ordered and not other_ordered:
        return []
    cap = max(0, int(max_frames))
    effective_cap = max(cap, min(24, len(motion_ordered)))
    if motion_ordered and len(motion_ordered) + len(other_ordered) <= 24:
        effective_cap = max(effective_cap, min(24, len(motion_ordered) + len(other_ordered)))
    if effective_cap <= 0:
        return motion_ordered
    if len(motion_ordered) >= effective_cap:
        picked = motion_ordered
        if len(picked) > effective_cap:
            if effective_cap == 1:
                picked = [picked[len(picked) // 2]]
            else:
                idxs = {
                    int(round(i * (len(picked) - 1) / (effective_cap - 1)))
                    for i in range(effective_cap)
                }
                picked = [
                    picked[i] for i in range(len(picked)) if i in idxs
                ]
        return sorted(picked)
    remaining = effective_cap - len(motion_ordered)
    chosen_other: list[tuple[int, str]] = []
    if remaining > 0 and other_ordered:
        if len(other_ordered) <= remaining:
            chosen_other = other_ordered
        elif remaining == 1:
            chosen_other = [other_ordered[len(other_ordered) // 2]]
        else:
            idxs = {
                int(round(i * (len(other_ordered) - 1) / (remaining - 1)))
                for i in range(remaining)
            }
            chosen_other = [
                other_ordered[i]
                for i in range(len(other_ordered))
                if i in idxs
            ]
    return sorted(motion_ordered + chosen_other)



def generate_qa_contact_sheet(
    kdenlive_path: Path,
    output_dir: Path,
    *,
    timestamps_sec: Sequence[float] | None = None,
    max_frames: int = 8,
    timeout_sec: float = 0.0,
    job_state_path: Path | str | None = None,
) -> dict[str, Any]:
    """Extract real frames via melt and build a contact-sheet grid."""
    project = Path(kdenlive_path).expanduser().resolve()
    output = Path(output_dir).expanduser()
    melt = find_melt()
    if melt is None:
        return {"ok": False, "error_code": "melt_not_found"}
    if not project.is_file():
        return {
            "ok": False,
            "error_code": "invalid_kdenlive_file",
            "message": f"project not found: {project}",
        }
    try:
        _root, fps_num, fps_den, total_frames = _parse_project_timing(
            project
        )
    except CoreMediaError as exc:
        return {
            "ok": False,
            "error_code": exc.code,
            "message": str(exc),
        }
    fps = fps_num / fps_den if fps_den else 30.0
    labelled: list[tuple[int, str]]
    if timestamps_sec is not None:
        frame_indices = [
            int(round(float(ts) * fps)) for ts in timestamps_sec
        ]
        if total_frames > 0:
            frame_indices = [
                max(0, min(frame, total_frames - 1))
                for frame in frame_indices
            ]
        labelled = [(frame, f"frame {frame}") for frame in frame_indices]
    elif job_state_path:
        labelled = _directed_samples(
            job_state_path,
            total_frames=total_frames,
            fps=fps,
            max_frames=int(max_frames),
        )
        if not labelled:
            labelled = [
                (frame, "uniform")
                for frame in _sample_frame_indices(
                    total_frames,
                    max(1, int(max_frames)),
                )
            ]
    else:
        labelled = [
            (frame, "uniform")
            for frame in _sample_frame_indices(
                total_frames,
                max(1, int(max_frames)),
            )
        ]
    frame_indices = [frame for frame, _label in labelled]
    if not frame_indices:
        return {
            "ok": False,
            "error_code": "qa_sheet_no_frames",
            "message": "no frames available for QA sheet",
        }
    total_sec = total_frames / fps if fps > 0 else 0.0
    budget_sec, per_frame_timeout = _qa_time_budget(
        len(frame_indices),
        total_sec,
        float(timeout_sec),
    )
    output.mkdir(parents=True, exist_ok=True)
    extracted: list[tuple[int, Path, str]] = []
    deadline = time.monotonic() + budget_sec
    cancel_event = threading.Event()

    def _extract_one(
        position: int,
        frame: int,
        label: str,
        frames_dir: Path,
    ) -> tuple[int, Path, str, str, BaseException | None]:
        if cancel_event.is_set() or time.monotonic() > deadline:
            cancel_event.set()
            return position, frame, label, "timeout", None
        dest_png = frames_dir / f"frame{position:03d}.png"
        try:
            ok = _extract_frame_png(
                melt,
                project,
                frame,
                dest_png,
                timeout_sec=per_frame_timeout,
                cancel_event=cancel_event,
            )
            if not ok:
                ok = _fallback_frame_via_mkv(
                    melt,
                    project,
                    frame,
                    dest_png,
                    timeout_sec=per_frame_timeout,
                    fps=fps,
                    cancel_event=cancel_event,
                )
        except CoreMediaError as exc:
            cancel_event.set()
            kind = "timeout" if exc.code == "melt_timeout" else "error"
            return position, frame, label, kind, exc
        if not ok:
            cancel_event.set()
            return position, frame, label, "failed", None
        try:
            with Image.open(dest_png) as image:
                image.load()
                retained = frames_dir / f"keep{position:03d}.png"
                image.convert("RGB").save(retained, format="PNG")
        except OSError:
            cancel_event.set()
            return position, frame, label, "invalid", None
        return position, frame, label, "ok", retained  # type: ignore[return-value]

    try:
        with tempfile.TemporaryDirectory(
            prefix="vf_core_qa_frames_"
        ) as raw:
            frames_dir = Path(raw)
            workers = max(1, min(3, len(labelled)))
            results: dict[int, tuple[int, Path, str, str, Any]] = {}
            if workers == 1:
                for position, (frame, label) in enumerate(labelled):
                    outcome = _extract_one(
                        position, frame, label, frames_dir
                    )
                    results[position] = outcome
                    if outcome[3] != "ok":
                        break
            else:
                with ThreadPoolExecutor(
                    max_workers=workers
                ) as executor:
                    futures = {
                        executor.submit(
                            _extract_one,
                            position,
                            frame,
                            label,
                            frames_dir,
                        ): position
                        for position, (frame, label) in enumerate(
                            labelled
                        )
                    }
                    for future in as_completed(futures):
                        outcome = future.result()
                        results[outcome[0]] = outcome
                        if outcome[3] != "ok":
                            cancel_event.set()
            for position in range(len(labelled)):
                outcome = results.get(position)
                if outcome is None:
                    if cancel_event.is_set() or (
                        time.monotonic() > deadline
                    ):
                        return {
                            "ok": False,
                            "error_code": "qa_sheet_timeout",
                            "message": "qa sheet extraction timed out",
                        }
                    continue
                _pos, frame, label, kind, payload = outcome
                if kind == "timeout":
                    message = (
                        str(payload)
                        if isinstance(payload, BaseException)
                        else "qa sheet extraction timed out"
                    )
                    return {
                        "ok": False,
                        "error_code": "qa_sheet_timeout",
                        "message": message,
                    }
                if kind == "error" and isinstance(
                    payload, CoreMediaError
                ):
                    return {
                        "ok": False,
                        "error_code": payload.code,
                        "message": str(payload),
                    }
                if kind == "failed":
                    return {
                        "ok": False,
                        "error_code": "qa_sheet_frame_failed",
                        "message": f"frame {frame} extraction failed",
                        "frame": frame,
                    }
                if kind == "invalid":
                    return {
                        "ok": False,
                        "error_code": "qa_sheet_frame_failed",
                        "message": f"frame {frame} is not a valid PNG",
                        "frame": frame,
                    }
                extracted.append((frame, payload, label))
            sheet_path = _build_contact_sheet(
                extracted,
                fps=fps,
                output_dir=output,
            )
    except CoreMediaError as exc:
        if exc.code == "melt_timeout":
            return {
                "ok": False,
                "error_code": "qa_sheet_timeout",
                "message": str(exc),
            }
        return {
            "ok": False,
            "error_code": exc.code,
            "message": str(exc),
        }
    report_path = _write_qa_report(
        output,
        sheet_path,
        extracted_frames=[
            frame for frame, _path, _label in extracted
        ],
        fps=fps,
        labels=[label for _frame, _path, label in extracted],
    )
    return {
        "ok": True,
        "qa_sheet_path": str(sheet_path.resolve()),
        "qa_report_path": str(report_path.resolve()),
        "frame_count": len(extracted),
        "timestamps_sec": [
            round(frame / fps, 3) if fps > 0 else 0.0
            for frame, _path, _label in extracted
        ],
        "frames": [frame for frame, _path, _label in extracted],
        "labels": [label for _frame, _path, label in extracted],
        "budget_sec": budget_sec,
        "per_frame_timeout_sec": per_frame_timeout,
    }


def _build_contact_sheet(
    extracted: list[tuple[int, Path, str]],
    *,
    fps: float,
    output_dir: Path,
) -> Path:
    cell_width = 480
    with Image.open(extracted[0][1]) as first:
        first_w, first_h = first.size
    scale = cell_width / max(1, first_w)
    cell_height = max(1, int(round(first_h * scale)))
    columns = max(1, int(math.ceil(math.sqrt(len(extracted)))))
    rows = int(math.ceil(len(extracted) / columns))
    sheet = Image.new(
        "RGB",
        (columns * cell_width, rows * (cell_height + 28)),
        color=(24, 24, 24),
    )
    draw = ImageDraw.Draw(sheet)
    for position, (frame, frame_path, label) in enumerate(extracted):
        column = position % columns
        row = position // columns
        x0 = column * cell_width
        y0 = row * (cell_height + 28)
        with Image.open(frame_path) as image:
            cell = image.convert("RGB").resize(
                (cell_width, cell_height), Image.LANCZOS
            )
        sheet.paste(cell, (x0, y0 + 28))
        timestamp = frame / fps if fps > 0 else 0.0
        draw.rectangle([x0, y0, x0 + cell_width, y0 + 28], fill=(0, 0, 0))
        draw.text(
            (x0 + 8, y0 + 6),
            f"{_format_cell_timestamp(timestamp)} | {label}",
            fill=(255, 255, 255),
        )
    sheet_path = output_dir / "qa_contact_sheet.png"
    sheet.save(sheet_path, format="PNG")
    return sheet_path


def _write_qa_report(
    output_dir: Path,
    sheet_path: Path,
    *,
    extracted_frames: list[int],
    fps: float,
    labels: list[str] | None = None,
) -> Path:
    safe_labels = list(labels or [])
    rows = "".join(
        "<tr>"
        f"<td>{frame}</td>"
        f"<td>{frame / fps if fps > 0 else 0.0:.3f}</td>"
        f"<td>{html.escape(safe_labels[i]) if i < len(safe_labels) else ''}</td>"
        "</tr>"
        for i, frame in enumerate(extracted_frames)
    )
    document = (
        "<!doctype html>\n<html lang=\"pt-BR\"><head>"
        "<meta charset=\"utf-8\">"
        "<title>VF Core — QA Visual</title></head><body>"
        "<h1>QA Visual</h1>"
        f"<p>Folha: {html.escape(sheet_path.name)}</p>"
        "<table><thead><tr><th>Frame</th><th>Segundos</th><th>Rótulo</th></tr></thead>"
        f"<tbody>{rows}</tbody></table>"
        "</body></html>\n"
    )
    report_path = output_dir / "qa_report.html"
    report_path.write_text(document, encoding="utf-8")
    return report_path
