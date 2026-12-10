from __future__ import annotations

import json
import subprocess
from pathlib import Path

import numpy as np
import pytest

from vf_cut import media, models, planner, render


@pytest.fixture(scope="module")
def source_video(tmp_path_factory, ffmpeg: str) -> Path:
    directory = tmp_path_factory.mktemp("phase3_source")
    path = directory / "fonte com espaços.mp4"
    target = path.resolve()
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
            "testsrc2=size=640x360:rate=30:duration=12",
            "-f",
            "lavfi",
            "-i",
            "sine=frequency=440:sample_rate=48000:duration=12",
            "-t",
            "12",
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
            str(target),
        ],
        check=True,
        capture_output=True,
    )
    return target


@pytest.fixture(scope="module")
def plans(source_video: Path) -> dict[str, models.CutPlan]:
    info = media.probe_media(source_video)
    clips = [
        models.AtomicClip(
            clip_id=index,
            text=f"take {index}",
            start_sample=models.seconds_to_samples(0.3 + index * 1.2),
            end_sample=models.seconds_to_samples(0.9 + index * 1.2),
            words=[],
        )
        for index in range(10)
    ]
    rms = np.full(int(round(info.duration_sec * 100)), -60.0)
    result: dict[str, models.CutPlan] = {}
    for cut_mode in ("hard", "j_cut", "l_cut"):
        plan = planner.build_plan(
            media=info,
            clips=clips,
            rms_db_10ms=rms,
            cut_mode=cut_mode,
            cut_offset_ms=120,
            pad_before_ms=150,
            pad_after_ms=150,
            min_silence_ms=100,
            max_pause_ms=400,
        )
        assert len(plan.segments) == 10
        if cut_mode != "hard":
            assert plan.stats.applied_offsets_count == 9
        result[cut_mode] = plan
    return result


def _audio_codec(ffprobe: str, path: Path) -> str:
    completed = subprocess.run(
        [
            ffprobe,
            "-v",
            "error",
            "-select_streams",
            "a:0",
            "-show_entries",
            "stream=codec_name",
            "-of",
            "json",
            str(path),
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    return json.loads(completed.stdout)["streams"][0]["codec_name"]


@pytest.mark.parametrize("render_mode", ["preview", "final"])
@pytest.mark.parametrize("cut_mode", ["hard", "j_cut", "l_cut"])
def test_render_real_ffmpeg(
    source_video: Path,
    plans: dict[str, models.CutPlan],
    tmp_path: Path,
    ffprobe: str,
    render_mode: str,
    cut_mode: str,
) -> None:
    plan = plans[cut_mode]
    base = tmp_path / "pasta com espaços"
    work = base / f"work_{render_mode}_{cut_mode}"
    output = base / f"{render_mode}_{cut_mode}.mp4"

    result = render.render_mp4(
        plan,
        output,
        mode=render_mode,  # type: ignore[arg-type]
        work_dir=work,
        preview_height=540,
        cleanup_temp=False,
    )

    assert result == output.resolve()
    assert output.is_file()
    assert source_video.is_file()

    output_info = media.probe_media(output)
    assert output_info.sample_rate == 48000
    assert output_info.channels == 2
    if render_mode == "preview":
        assert output_info.height == 540
        assert (output_info.fps_num, output_info.fps_den) == (30, 1)
    else:
        assert output_info.height == plan.media.height
        assert (output_info.fps_num, output_info.fps_den) == (
            plan.media.fps_num,
            plan.media.fps_den,
        )

    video_duration, audio_duration = render.probe_stream_durations(output)
    assert abs(audio_duration - video_duration) <= 0.06
    target_fps = (
        30.0
        if render_mode == "preview"
        else plan.media.fps_num / plan.media.fps_den
    )
    assert abs(video_duration - plan.edited_duration_sec) <= max(
        2.0 / target_fps, 0.08
    )

    if render_mode == "final":
        measured = media.measure_loudness(output)
        assert abs(measured - (-16.0)) <= 1.0

    assert list(work.glob("block_000_*.mp4"))
    assert list(work.glob("block_001_*.mp4"))
    assert (work / "audio_block_00.wav").is_file()
    assert (work / "audio_block_01.wav").is_file()
    assert (work / "video_only.mp4").is_file()
    assert (work / "audio_raw.wav").is_file()
    if render_mode == "final":
        assert (work / "audio_final.wav").is_file()

    for concat_name in ("video_concat.txt", "audio_concat.txt"):
        text = (work / concat_name).read_text(encoding="utf-8")
        lines = [line for line in text.splitlines() if line.startswith("file ")]
        assert len(lines) == 2
        for line in lines:
            raw = line.removeprefix("file '").removesuffix("'")
            assert Path(raw).is_absolute()
            assert Path(raw).is_file()

    assert _audio_codec(ffprobe, work / "audio_raw.wav") == "pcm_s24le"


def test_duration_gate_rejects_mismatch() -> None:
    with pytest.raises(render.RenderError):
        render.enforce_duration_gate(
            video_duration=10.0,
            audio_duration=10.0,
            expected_duration=5.0,
            target_fps=30.0,
        )
