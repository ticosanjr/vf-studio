"""Visual QA contact sheets rendered from real Kdenlive frames."""

from __future__ import annotations

import html
import json
import math
import os
import tempfile
from collections.abc import Sequence
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw

from .ffmpeg import CoreMediaError, find_ffmpeg, run_ffmpeg_safe
from .kdenlive import validate_kdenlive_file
from .melt import _profile_fps, _run_melt, find_melt


def _project_total_frames(project: Path) -> int:
    try:
        report = validate_kdenlive_file(project)
    except (OSError, ValueError):
        return 0
    return int(report.get("total_frames") or 0)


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
) -> bool:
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
) -> bool:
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
    """Sample frames at real broll/motion/camera_fx asset windows."""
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
    raw_samples: list[tuple[float, str]] = []

    def add_window(start: float, end: float, label: str) -> None:
        if end <= start:
            return
        span = end - start
        inset = min(0.3, span * 0.1)
        raw_samples.append((start + inset, f"{label} in"))
        raw_samples.append(((start + end) / 2.0, f"{label} mid"))
        raw_samples.append((max(start, end - inset), f"{label} out"))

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
                asset_id = str(asset.get("asset_id") or "asset")
                add_window(start, end, f"{stage}:{asset_id}")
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
                add_window(start, end, f"camera_fx:{effect}")
    if not raw_samples:
        return []
    by_frame: dict[int, str] = {}
    for ts, label in raw_samples:
        ts = max(0.0, ts)
        if total_sec > 0:
            ts = min(ts, total_sec)
        frame = int(round(ts * fps)) if fps > 0 else 0
        if total_frames > 0:
            frame = max(0, min(frame, total_frames - 1))
        by_frame.setdefault(frame, label)
    ordered = sorted(by_frame.items())
    cap = max(0, int(max_frames))
    if cap > 0 and len(ordered) > cap:
        if cap == 1:
            ordered = [ordered[len(ordered) // 2]]
        else:
            picked = {
                int(round(i * (len(ordered) - 1) / (cap - 1)))
                for i in range(cap)
            }
            ordered = [
                ordered[i] for i in range(len(ordered)) if i in picked
            ]
    return ordered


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
        fps_num, fps_den = _profile_fps(project)
    except CoreMediaError as exc:
        return {
            "ok": False,
            "error_code": exc.code,
            "message": str(exc),
        }
    fps = fps_num / fps_den if fps_den else 30.0
    total_frames = _project_total_frames(project)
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
    try:
        with tempfile.TemporaryDirectory(
            prefix="vf_core_qa_frames_"
        ) as raw:
            frames_dir = Path(raw)
            for position, (frame, label) in enumerate(labelled):
                dest_png = frames_dir / f"frame{position:03d}.png"
                ok = _extract_frame_png(
                    melt,
                    project,
                    frame,
                    dest_png,
                    timeout_sec=per_frame_timeout,
                )
                if not ok:
                    ok = _fallback_frame_via_mkv(
                        melt,
                        project,
                        frame,
                        dest_png,
                        timeout_sec=per_frame_timeout,
                        fps=fps,
                    )
                if not ok:
                    return {
                        "ok": False,
                        "error_code": "qa_sheet_frame_failed",
                        "message": f"frame {frame} extraction failed",
                        "frame": frame,
                    }
                extracted.append((frame, dest_png, label))
                try:
                    with Image.open(dest_png) as image:
                        image.load()
                        retained = frames_dir / f"keep{position:03d}.png"
                        image.convert("RGB").save(retained, format="PNG")
                    extracted[-1] = (frame, retained, label)
                except OSError:
                    return {
                        "ok": False,
                        "error_code": "qa_sheet_frame_failed",
                        "message": f"frame {frame} is not a valid PNG",
                        "frame": frame,
                    }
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
