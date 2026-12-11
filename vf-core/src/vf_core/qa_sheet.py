"""Visual QA contact sheets rendered from real Kdenlive frames."""

from __future__ import annotations

import html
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


def generate_qa_contact_sheet(
    kdenlive_path: Path,
    output_dir: Path,
    *,
    timestamps_sec: Sequence[float] | None = None,
    max_frames: int = 8,
    timeout_sec: float = 60.0,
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
    if timestamps_sec is not None:
        frame_indices = [
            int(round(float(ts) * fps)) for ts in timestamps_sec
        ]
        if total_frames > 0:
            frame_indices = [
                max(0, min(frame, total_frames - 1))
                for frame in frame_indices
            ]
    else:
        frame_indices = _sample_frame_indices(
            total_frames,
            max(1, int(max_frames)),
        )
    if not frame_indices:
        return {
            "ok": False,
            "error_code": "qa_sheet_no_frames",
            "message": "no frames available for QA sheet",
        }
    per_frame_timeout = max(8.0, float(timeout_sec) / len(frame_indices))
    output.mkdir(parents=True, exist_ok=True)
    extracted: list[tuple[int, Path]] = []
    try:
        with tempfile.TemporaryDirectory(
            prefix="vf_core_qa_frames_"
        ) as raw:
            frames_dir = Path(raw)
            for position, frame in enumerate(frame_indices):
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
                extracted.append((frame, dest_png))
                try:
                    with Image.open(dest_png) as image:
                        image.load()
                        retained = frames_dir / f"keep{position:03d}.png"
                        image.convert("RGB").save(retained, format="PNG")
                    extracted[-1] = (frame, retained)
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
            frame for frame, _path in extracted
        ],
        fps=fps,
    )
    return {
        "ok": True,
        "qa_sheet_path": str(sheet_path.resolve()),
        "qa_report_path": str(report_path.resolve()),
        "frame_count": len(extracted),
        "timestamps_sec": [
            round(frame / fps, 3) if fps > 0 else 0.0
            for frame, _path in extracted
        ],
        "frames": [frame for frame, _path in extracted],
    }


def _build_contact_sheet(
    extracted: list[tuple[int, Path]],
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
    for position, (frame, frame_path) in enumerate(extracted):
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
            f"frame {frame}  {timestamp:.2f}s",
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
) -> Path:
    rows = "".join(
        "<tr>"
        f"<td>{frame}</td>"
        f"<td>{frame / fps if fps > 0 else 0.0:.3f}</td>"
        "</tr>"
        for frame in extracted_frames
    )
    document = (
        "<!doctype html>\n<html lang=\"pt-BR\"><head>"
        "<meta charset=\"utf-8\">"
        "<title>VF Core — QA Visual</title></head><body>"
        "<h1>QA Visual</h1>"
        f"<p>Folha: {html.escape(sheet_path.name)}</p>"
        "<table><thead><tr><th>Frame</th><th>Segundos</th></tr></thead>"
        f"<tbody>{rows}</tbody></table>"
        "</body></html>\n"
    )
    report_path = output_dir / "qa_report.html"
    report_path.write_text(document, encoding="utf-8")
    return report_path
