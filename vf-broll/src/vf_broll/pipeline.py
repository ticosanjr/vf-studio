"""Kdenlive-first B-roll pipeline with opt-in melt rendering."""

from __future__ import annotations

import shutil
from collections.abc import Sequence
from datetime import UTC, datetime
from pathlib import Path
from typing import Literal
from uuid import uuid4

from PIL import Image, ImageOps, UnidentifiedImageError
from vf_core.contracts import (
    AssetEntry,
    JobState,
    ReviewItem,
    StageManifest,
    read_json_model,
    validate_source_url,
    write_json_atomic,
)
from vf_core.env import configure_clean_cli
from vf_core.envelope import (
    BaseTimeline,
    base_timeline_from_video,
    canonical_final_kdenlive_path,
    compile_envelope_kdenlive,
    stage_kdenlive_path,
    upsert_stage_manifest,
)
from vf_core.ffmpeg import probe_media
from vf_core.kdenlive import KdenliveProfile
from vf_core.melt import MeltRenderResult, render_kdenlive_mp4
from vf_core.review import build_review_html
from vf_core.transcript import resolve_transcript

from .models import BrollApplyResult, BrollPlacement
from .motion import build_ken_burns_keyframes


def _clean_source_url(value: str) -> str:
    try:
        return validate_source_url(value)
    except ValueError:
        return ""


def _resolve_path(base: Path, raw: str) -> Path:
    path = Path(raw).expanduser()
    return path if path.is_absolute() else base / path


def _frame_at(
    seconds: float,
    fps_num: int,
    fps_den: int,
) -> int:
    return max(
        0,
        int(round(seconds * fps_num / fps_den)),
    )


def _load_base_timeline(
    job: JobState,
    job_path: Path,
) -> BaseTimeline:
    if job.base_timeline_path:
        return read_json_model(
            _resolve_path(job_path.parent, job.base_timeline_path),
            BaseTimeline,
        )
    source = _resolve_path(
        job_path.parent,
        job.base_video or job.source_video,
    )
    return base_timeline_from_video(source)


def _prepare_job_copy(
    job_path: Path,
    output_dir: Path,
) -> Path:
    if job_path.parent.resolve() == output_dir.resolve():
        return job_path
    job = read_json_model(job_path, JobState)
    update: dict[str, str] = {}
    for field in (
        "source_video",
        "base_video",
        "base_timeline_path",
        "edited_transcript_path",
    ):
        value = getattr(job, field)
        if value:
            update[field] = str(
                _resolve_path(job_path.parent, value).resolve()
            )
    copied = job.model_copy(update=update)
    target = output_dir / job_path.name
    write_json_atomic(target, copied)
    return target


def _standalone_job(
    output_dir: Path,
    video_path: Path,
    transcript_path: Path | None,
) -> tuple[JobState, Path]:
    base = base_timeline_from_video(video_path)
    base_path = output_dir / "base_timeline.json"
    write_json_atomic(base_path, base)
    _transcript, resolved = resolve_transcript(
        video_path,
        transcript_path=transcript_path,
        work_dir=output_dir / "work",
    )
    job = JobState(
        job_id=output_dir.name or "broll",
        project_dir=str(output_dir),
        source_video=str(video_path.expanduser().resolve()),
        base_video="",
        base_timeline_path=str(base_path.resolve()),
        edited_transcript_path=str(resolved),
        completed_stages=[],
        manifests={},
    )
    job_path = output_dir / "job_state.json"
    write_json_atomic(job_path, job)
    return job, job_path


def _project_stem(
    job: JobState,
    project_name: str,
) -> str:
    if project_name:
        name = project_name
        if name.endswith(".kdenlive"):
            name = name[: -len(".kdenlive")]
        return name
    return f"{Path(job.source_video).stem}_broll"


def _unique_id(raw: str, used: set[str]) -> str:
    candidate = raw
    index = 2
    while candidate in used:
        candidate = f"{raw}_{index}"
        index += 1
    used.add(candidate)
    return candidate


def _even_dimension(value: float) -> int:
    rounded = int(round(value))
    return max(2, rounded - (rounded % 2))


def _prepare_cover_image(
    source: Path,
    dest: Path,
    profile: KdenliveProfile,
) -> Path:
    dest.parent.mkdir(parents=True, exist_ok=True)
    target_size = (
        _even_dimension(profile.width * 1.20),
        _even_dimension(profile.height * 1.20),
    )
    temporary = dest.with_name(
        f"{dest.stem}.tmp.{uuid4().hex}.png"
    )
    try:
        with Image.open(source) as image:
            image.load()
            fitted = ImageOps.fit(
                ImageOps.exif_transpose(image).convert("RGB"),
                target_size,
                method=Image.LANCZOS,
            )
            fitted.save(temporary, format="PNG")
        temporary.replace(dest)
    except (UnidentifiedImageError, OSError) as exc:
        raise ValueError("invalid_image_asset") from exc
    finally:
        temporary.unlink(missing_ok=True)
    return dest.resolve()


def _image_size(path: Path) -> tuple[int, int]:
    try:
        with Image.open(path) as image:
            image.load()
            return image.size
    except (UnidentifiedImageError, OSError) as exc:
        raise ValueError("invalid_image_asset") from exc


def _video_frames(
    total_frames: int,
    duration_sec: float,
    fps_num: int,
    fps_den: int,
) -> int:
    if total_frames > 0:
        return total_frames
    if fps_num <= 0 or fps_den <= 0:
        return 1
    return max(
        1,
        int(round(duration_sec * fps_num / fps_den)),
    )


def _asset_from_placement(
    placement: BrollPlacement,
    local: Path,
    profile: KdenliveProfile,
    *,
    asset_id: str,
) -> AssetEntry:
    duration_frames = max(
        1,
        _frame_at(
            placement.end_sec,
            profile.fps_num,
            profile.fps_den,
        )
        - _frame_at(
            placement.start_sec,
            profile.fps_num,
            profile.fps_den,
        ),
    )
    fade_in_frames = _frame_at(
        placement.fade_in_sec,
        profile.fps_num,
        profile.fps_den,
    )
    fade_out_frames = _frame_at(
        placement.fade_out_sec,
        profile.fps_num,
        profile.fps_den,
    )
    meta: dict[str, object] = {
        "motion": placement.motion,
        "video_fade_in_frames": fade_in_frames,
        "video_fade_out_frames": fade_out_frames,
    }
    if placement.kind == "image":
        width, height = _image_size(local)
        meta.update(
            {
                "width": width,
                "height": height,
                "asset_duration_frames": duration_frames,
            }
        )
        meta["transform_keyframes"] = build_ken_burns_keyframes(
            placement.motion,
            canvas_width=profile.width,
            canvas_height=profile.height,
            duration_frames=duration_frames,
            zoom_factor=placement.zoom_factor,
        )
    else:
        probe = probe_media(local)
        if not probe.has_video:
            raise ValueError("invalid_broll_video")
        if probe.duration_sec < 0.2:
            raise ValueError("broll_video_too_short")
        clip_seconds = placement.end_sec - placement.start_sec
        source_in_sec = min(
            placement.source_in_sec,
            max(0.0, probe.duration_sec - clip_seconds),
        )
        meta.update(
            {
                "source_in_frame": _frame_at(
                    source_in_sec,
                    profile.fps_num,
                    profile.fps_den,
                ),
                "asset_duration_frames": _video_frames(
                    probe.total_frames,
                    probe.duration_sec,
                    probe.fps_num,
                    probe.fps_den,
                ),
                "width": probe.width,
                "height": probe.height,
                "fps_num": probe.fps_num,
                "fps_den": probe.fps_den,
                "video_index": max(0, probe.video_stream_index),
                "audio_index": (
                    max(0, probe.audio_stream_index)
                    if probe.has_audio
                    else -1
                ),
                "file_size": probe.file_size,
                "bit_rate": probe.bit_rate,
            }
        )
        if placement.motion != "static":
            meta["transform_keyframes"] = build_ken_burns_keyframes(
                placement.motion,
                canvas_width=profile.width,
                canvas_height=profile.height,
                duration_frames=duration_frames,
                zoom_factor=placement.zoom_factor,
            )
    return AssetEntry(
        asset_id=asset_id,
        stage="broll",
        kind=placement.kind,
        path=str(local),
        start_sec=placement.start_sec,
        end_sec=placement.end_sec,
        duration_sec=placement.end_sec - placement.start_sec,
        z_hint=placement.z_hint,
        provider=placement.provider,
        creator=placement.creator,
        license=placement.license,
        license_version=placement.license_version,
        source_url=_clean_source_url(placement.source_url),
        approved=placement.approved,
        meta=meta,
    )


def apply_broll_project(
    *,
    output_dir: Path,
    placements: Sequence[BrollPlacement | dict[str, object]],
    job_state_path: Path | None = None,
    video_path: Path | None = None,
    transcript_path: Path | None = None,
    generate_review_html: bool = True,
    project_name: str = "",
) -> BrollApplyResult:
    """Compile B-roll placements into a cumulative Kdenlive project."""
    configure_clean_cli()
    if job_state_path is None and video_path is None:
        raise ValueError("missing_broll_input")
    parsed = [
        item
        if isinstance(item, BrollPlacement)
        else BrollPlacement.model_validate(item)
        for item in placements
    ]
    if not parsed:
        raise ValueError("empty_broll_placements")
    output = Path(output_dir)
    resolved: list[tuple[BrollPlacement, Path]] = []
    for placement in parsed:
        local = Path(placement.local_path).expanduser()
        if not local.is_absolute():
            local = output / local
        if not local.is_file():
            raise FileNotFoundError("broll_asset_missing")
        resolved.append((placement, local.resolve()))
    output.mkdir(parents=True, exist_ok=True)
    if job_state_path is not None:
        job_path = _prepare_job_copy(Path(job_state_path), output)
        job = read_json_model(job_path, JobState)
    else:
        video = Path(str(video_path)).expanduser().resolve()
        job, job_path = _standalone_job(
            output,
            video,
            Path(transcript_path) if transcript_path else None,
        )
    base = _load_base_timeline(job, job_path)
    profile = base.profile
    assets: list[AssetEntry] = []
    review_items: list[ReviewItem] = []
    warnings: list[str] = []
    used_ids: set[str] = set()
    for placement, local in resolved:
        asset_id = _unique_id(placement.asset_id, used_ids)
        asset_local = local
        if placement.kind == "image":
            source_width, source_height = _image_size(local)
            if source_width < profile.width:
                warnings.append(
                    f"broll_image_upscaled: {local.name} "
                    f"{source_width}x{source_height} -> canvas "
                    f"{profile.width}x{profile.height}"
                )
            asset_local = _prepare_cover_image(
                local,
                output / "assets" / "broll" / f"{asset_id}.png",
                profile,
            )
        assets.append(
            _asset_from_placement(
                placement,
                asset_local,
                profile,
                asset_id=asset_id,
            )
        )
        review_items.append(
            ReviewItem(
                asset_id=asset_id,
                kind=placement.kind,
                local_path=str(asset_local),
                start_sec=placement.start_sec,
                end_sec=placement.end_sec,
                spoken_context=placement.spoken_context,
                title=placement.title or local.stem,
                note=f"motion={placement.motion}",
                creator=placement.creator,
                license=placement.license,
                license_version=placement.license_version,
                provider=placement.provider,
                source_url=_clean_source_url(placement.source_url),
            )
        )
    source_stem = Path(job.source_video).stem
    stage_path: Path | None = None
    if project_name:
        stem = _project_stem(job, project_name)
        kdenlive_path = output / f"{stem}.kdenlive"
    else:
        kdenlive_path = canonical_final_kdenlive_path(
            output,
            source_stem,
        )
        stage_path = stage_kdenlive_path(output, source_stem, "broll")
    manifest = StageManifest(
        stage="broll",
        base_video=job.base_video or job.source_video,
        assets=assets,
        kdenlive_path=str(kdenlive_path.resolve()),
        created_at_utc=datetime.now(UTC).isoformat(),
    )
    manifest_path = output / "manifests" / "broll.json"
    upsert_stage_manifest(
        job_path,
        manifest,
        manifest_path,
        kdenlive_path=kdenlive_path,
    )
    compile_envelope_kdenlive(job_path, kdenlive_path)
    if stage_path is not None:
        stage_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(kdenlive_path, stage_path)
    review_path: Path | None = None
    if generate_review_html:
        review_path = build_review_html(
            output,
            review_items,
            title="vf-broll — Revisão de B-roll",
        )
    return BrollApplyResult(
        output_dir=str(output.resolve()),
        kdenlive_path=str(kdenlive_path.resolve()),
        manifest_path=str(manifest_path.resolve()),
        review_html_path=(
            str(review_path.resolve()) if review_path is not None else ""
        ),
        job_state_path=str(job_path.resolve()),
        placement_count=len(assets),
        approved_count=sum(1 for asset in assets if asset.approved),
        warnings=warnings,
    )


def render_broll_kdenlive(
    kdenlive_path: Path,
    output_mp4_path: Path | None = None,
    *,
    mode: Literal["preview", "final"] = "final",
    use_nvenc: bool = True,
    auto_suffix_if_locked: bool = True,
) -> MeltRenderResult:
    """Render a B-roll .kdenlive to MP4 explicitly through melt."""
    project = Path(kdenlive_path)
    output = (
        Path(output_mp4_path)
        if output_mp4_path is not None
        else project.with_suffix(".mp4")
    )
    return render_kdenlive_mp4(
        project,
        output,
        mode=mode,
        use_nvenc=use_nvenc,
        auto_suffix_if_locked=auto_suffix_if_locked,
    )
