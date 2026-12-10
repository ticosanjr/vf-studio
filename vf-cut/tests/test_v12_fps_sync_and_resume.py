from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
from pathlib import Path

import numpy as np
import pytest

from vf_cut import __version__, mcp_server, media, models, planner, render

ODD_DURATIONS = [
    0.283,
    1.050,
    0.667,
    0.417,
    0.900,
    0.333,
    1.100,
    0.550,
    0.783,
    0.450,
    0.967,
    0.617,
]


@pytest.fixture(scope="module")
def source60(tmp_path_factory, ffmpeg: str) -> Path:
    directory = tmp_path_factory.mktemp("v12_fps_source")
    path = directory / "fonte 60 fps.mp4"
    subprocess.run(
        [
            ffmpeg,
            "-hide_banner",
            "-loglevel",
            "error",
            "-y",
            "-f",
            "lavfi",
            "-i",
            "testsrc2=size=640x360:rate=60:duration=14",
            "-f",
            "lavfi",
            "-i",
            "sine=frequency=440:sample_rate=48000:duration=14",
            "-t",
            "14",
            "-c:v",
            "libx264",
            "-preset",
            "ultrafast",
            "-pix_fmt",
            "yuv420p",
            "-c:a",
            "aac",
            "-b:a",
            "128k",
            "-ar",
            "48000",
            "-ac",
            "2",
            str(path),
        ],
        check=True,
        capture_output=True,
    )
    return path


def _plan(
    source: Path,
    *,
    cut_mode: models.CutMode = "hard",
    durations: list[float] | None = None,
    gap: float = 0.45,
    pad_before_ms: int = 45,
    pad_after_ms: int = 75,
    max_pause_ms: int = 120,
) -> models.CutPlan:
    info = media.probe_media(source)
    chosen = durations or ODD_DURATIONS
    clips: list[models.AtomicClip] = []
    cursor = 0.4
    for index, duration in enumerate(chosen):
        clips.append(
            models.AtomicClip(
                clip_id=index,
                text=(
                    f"assunto{index} detalhe{index * 2} "
                    f"exemplo{index * 3} conclusao{index * 5}"
                ),
                start_sample=models.seconds_to_samples(cursor),
                end_sample=models.seconds_to_samples(cursor + duration),
                words=[],
            )
        )
        cursor += duration + gap
    rms = np.full(int(round(info.duration_sec * 100)), -60.0)
    plan = planner.build_plan(
        media=info,
        clips=clips,
        rms_db_10ms=rms,
        cut_mode=cut_mode,
        cut_offset_ms=120,
        pad_before_ms=pad_before_ms,
        pad_after_ms=pad_after_ms,
        min_silence_ms=100,
        max_pause_ms=max_pause_ms,
        auto_drop_retakes=False,
        confirm_keep_clip_ids=list(range(len(chosen))),
    )
    assert len(plan.segments) == len(chosen)
    return plan


@pytest.fixture(scope="module")
def plan60(source60: Path) -> models.CutPlan:
    return _plan(source60)


def test_60_to_30_fps_has_exact_frames_and_loudness(
    plan60: models.CutPlan,
    tmp_path: Path,
) -> None:
    output = tmp_path / "preview 30.mp4"
    work = tmp_path / "work 30"
    stats: dict[str, object] = {}

    render.render_mp4(
        plan60,
        output,
        mode="preview",
        work_dir=work,
        preview_height=480,
        preview_fps=30,
        normalize_preview_audio=True,
        cleanup_temp=False,
        stats=stats,
    )

    expected = sum(render._frame_counts(plan60, 30.0))
    stream = render.probe_stream_info(output)

    assert stats["expected_frames"] == expected
    assert stats["nb_frames"] == expected
    assert stats["reused_blocks"] == 0
    assert stream.nb_frames == expected
    assert abs(stream.video_duration - plan60.edited_duration_sec) <= 0.04
    assert abs(stream.integrated_lufs - (-16.0)) <= 0.8
    assert (stream.width, stream.height) == (854, 480)
    assert (stream.fps_num, stream.fps_den) == (30, 1)


def test_second_render_reuses_cached_blocks(
    plan60: models.CutPlan,
    tmp_path: Path,
) -> None:
    work = tmp_path / "work_resume"
    first_stats: dict[str, object] = {}
    second_stats: dict[str, object] = {}

    render.render_mp4(
        plan60,
        tmp_path / "first.mp4",
        mode="preview",
        work_dir=work,
        preview_height=360,
        preview_fps=30,
        cleanup_temp=False,
        stats=first_stats,
    )
    assert first_stats["reused_blocks"] == 0

    render.render_mp4(
        plan60,
        tmp_path / "second.mp4",
        mode="preview",
        work_dir=work,
        preview_height=360,
        preview_fps=30,
        cleanup_temp=False,
        stats=second_stats,
    )

    assert second_stats["total_blocks"] == first_stats["total_blocks"]
    assert second_stats["reused_blocks"] == second_stats["total_blocks"]
    assert second_stats["expected_frames"] == first_stats["expected_frames"]
    assert (tmp_path / "second.mp4").is_file()


@pytest.mark.parametrize("cut_mode", ["j_cut", "l_cut"])
def test_jl_offsets_and_real_av_sync(
    source60: Path,
    cut_mode: models.CutMode,
    tmp_path: Path,
) -> None:
    plan = _plan(
        source60,
        cut_mode=cut_mode,
        durations=[0.600] * 8,
        gap=1.0,
        pad_before_ms=150,
        pad_after_ms=150,
        max_pause_ms=400,
    )
    assert plan.stats.applied_offsets_count >= 2

    output = tmp_path / f"{cut_mode}.mp4"
    render.render_mp4(
        plan,
        output,
        mode="preview",
        work_dir=tmp_path / f"work_{cut_mode}",
        preview_height=360,
        preview_fps=30,
    )

    video_duration, audio_duration = render.probe_stream_durations(output)
    assert abs(audio_duration - video_duration) <= 0.06
    assert abs(video_duration - plan.edited_duration_sec) <= 0.08


def test_concat_handles_apostrophe_in_path(
    source60: Path,
    tmp_path: Path,
) -> None:
    directory = tmp_path / "pasta d'agua"
    directory.mkdir()
    source = directory / "fonte d'agua.mp4"
    shutil.copy2(source60, source)
    plan = _plan(source, durations=[0.667, 0.417, 0.900, 0.333])

    work = directory / "work d'agua"
    output = directory / "preview d'agua.mp4"
    render.render_mp4(
        plan,
        output,
        mode="preview",
        work_dir=work,
        preview_height=360,
        preview_fps=30,
        cleanup_temp=False,
    )

    assert output.is_file()
    concat_text = (work / "video_concat.txt").read_text(encoding="utf-8")
    assert "'\\''" in concat_text
    video_duration, audio_duration = render.probe_stream_durations(output)
    assert abs(video_duration - plan.edited_duration_sec) <= 0.08
    assert abs(audio_duration - video_duration) <= 0.06


def test_export_isolates_target_failures_and_dedupes(
    plan60: models.CutPlan,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    work = tmp_path / "export_work"
    work.mkdir()
    (work / "cut_plan.json").write_text(
        plan60.model_dump_json(indent=2),
        encoding="utf-8",
    )
    targets = ["preview", "preview", "resolve", "premiere", "kdenlive"]

    dry = mcp_server._export_impl(
        str(work),
        str(tmp_path / "exports"),
        targets,  # type: ignore[arg-type]
        dry_run=True,
    )
    assert "outputs" in dry, dry
    assert len(dry["outputs"]) == 4, dry
    assert dry["outputs"][0]["expected_frames"] == sum(
        render._frame_counts(plan60, 30.0)
    )

    real_render = mcp_server.render.render_mp4

    def flaky_render(plan, path, **kwargs):  # type: ignore[no-untyped-def]
        if "_preview.mp4" in Path(path).name:
            raise render.RenderError(
                "preview failed",
                code="media_error",
                stage="preview",
            )
        return real_render(plan, path, **kwargs)

    monkeypatch.setattr(mcp_server.render, "render_mp4", flaky_render)
    result = mcp_server._export_impl(
        str(work),
        str(tmp_path / "exports"),
        targets,  # type: ignore[arg-type]
    )

    assert result["ok"] is False
    outputs = {item["target"]: item for item in result["outputs"]}
    assert len(result["outputs"]) == 4
    assert outputs["preview"]["valid"] is False
    assert outputs["preview"]["error_code"] == "media_error"
    for target in ("resolve", "premiere", "kdenlive"):
        assert outputs[target]["valid"] is True
        assert outputs[target]["ok"] is True


def test_manifest_cache_requires_current_version(tmp_path: Path) -> None:
    video = tmp_path / "source.mp4"
    video.write_bytes(b"not-a-real-video")
    work = tmp_path / "work"
    work.mkdir()
    for name in (
        "media.json",
        "analysis.json",
        "analysis_16k.wav",
        "rms_10ms.npy",
        "transcript.json",
        "clips.json",
    ):
        (work / name).write_text("{}", encoding="utf-8")

    stat = video.stat()
    manifest = {
        "version": __version__,
        "source_path": str(video),
        "source_mtime_ns": stat.st_mtime_ns,
        "source_size": stat.st_size,
        "language": "pt",
        "model_size": "large-v3-turbo",
        "model_used": "large-v3-turbo",
        "device_used": "cuda",
        "compute_type": "float16",
        "min_silence_ms": 150,
        "silence_threshold_db": None,
        "non_speech_min_sec": 1.2,
        "non_speech_min_db": -24.0,
        "vad_threshold": 0.3,
        "initial_prompt": "",
        "prompt_sha256": hashlib.sha256(b"").hexdigest(),
        "norm_version": media.NORM_VERSION,
    }
    manifest_path = work / "manifest.json"
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
    assert mcp_server._manifest_matches(
        work,
        video,
        "pt",
        "large-v3-turbo",
        150,
        None,
        1.2,
        -24.0,
        0.3,
        "",
    )

    manifest["version"] = "0.0.0"
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
    assert not mcp_server._manifest_matches(
        work,
        video,
        "pt",
        "large-v3-turbo",
        150,
        None,
        1.2,
        -24.0,
        0.3,
        "",
    )

    manifest["version"] = __version__
    manifest.pop("compute_type")
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
    assert not mcp_server._manifest_matches(
        work,
        video,
        "pt",
        "large-v3-turbo",
        150,
        None,
        1.2,
        -24.0,
        0.3,
        "",
    )
