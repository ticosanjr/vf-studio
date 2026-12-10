from __future__ import annotations

import json
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import pytest
from vf_core.contracts import (
    EditedTranscript,
    JobState,
    read_json_model,
)
from vf_core.kdenlive import validate_kdenlive_file
from vf_core.melt import find_melt, render_kdenlive_mp4
from vf_core.review import build_transcript_check_html
from vf_core.transcript import resolve_transcript

from vf_cut import mcp_server, media, models, nle, planner, planner_reports


def _word_clip(
    clip_id: int,
    text: str,
    start_sec: float,
    end_sec: float,
) -> models.AtomicClip:
    tokens = text.split()
    step = (end_sec - start_sec) / max(1, len(tokens))
    words = [
        models.Word(
            index=index,
            text=token,
            start_sample=models.seconds_to_samples(start_sec + index * step),
            end_sample=models.seconds_to_samples(
                start_sec + (index + 1) * step
            ),
        )
        for index, token in enumerate(tokens)
    ]
    return models.AtomicClip(
        clip_id=clip_id,
        start_sample=models.seconds_to_samples(start_sec),
        end_sample=models.seconds_to_samples(end_sec),
        text=text,
        words=words,
    )


def _fake_media(tmp_path: Path) -> models.MediaInfo:
    source = tmp_path / "source.mp4"
    source.write_bytes(b"vf-cut source fixture")
    return models.MediaInfo(
        path=str(source),
        duration_sec=4.0,
        width=640,
        height=360,
        fps_num=30,
        fps_den=1,
        sample_rate=48000,
        channels=2,
        total_frames=120,
        has_audio=True,
    )


def _write_work_files(
    work: Path,
    info: models.MediaInfo,
    clips: list[models.AtomicClip],
) -> None:
    work.mkdir(parents=True, exist_ok=True)
    (work / "media.json").write_text(
        info.model_dump_json(indent=2),
        encoding="utf-8",
    )
    payload = {
        "language": "pt",
        "model_size": "large-v3",
        "asr_backend": "faster_whisper",
        "clips": [clip.model_dump(mode="json") for clip in clips],
    }
    (work / "transcript.json").write_text(
        json.dumps(payload),
        encoding="utf-8",
    )
    (work / "clips.json").write_text(
        json.dumps({"clips": payload["clips"]}),
        encoding="utf-8",
    )
    np.save(
        work / "rms_10ms.npy",
        np.full(1000, -20.0, dtype=np.float64),
    )


def _build_real_work(
    tmp_path: Path,
    source: Path,
) -> tuple[Path, models.CutPlan, list[models.AtomicClip]]:
    info = media.probe_media(source)
    clips = [
        _word_clip(1, "primeiro assunto", 0.1, 0.45),
        _word_clip(2, "segundo topico", 0.5, 0.9),
    ]
    work = tmp_path / f"work_{source.stem}"
    _write_work_files(work, info, clips)
    plan = planner.build_cut_plan(
        work,
        clips=clips,
        pad_before_ms=30,
        pad_after_ms=50,
        min_silence_ms=100,
        max_pause_ms=100,
    )
    return work, plan, clips


def test_build_edited_transcript_splits_excised_clip(
    tmp_path: Path,
) -> None:
    info = _fake_media(tmp_path)
    clips = [
        _word_clip(1, "alpha beta gamma", 0.1, 1.1),
        _word_clip(2, "delta epsilon", 1.3, 2.1),
        models.AtomicClip(
            clip_id=3,
            start_sample=models.seconds_to_samples(2.3),
            end_sample=models.seconds_to_samples(3.5),
            text="zeta eta theta",
            words=[
                models.Word(
                    index=0,
                    text="zeta",
                    start_sample=models.seconds_to_samples(2.3),
                    end_sample=models.seconds_to_samples(2.5),
                ),
                models.Word(
                    index=1,
                    text="eta",
                    start_sample=models.seconds_to_samples(2.7),
                    end_sample=models.seconds_to_samples(2.9),
                ),
                models.Word(
                    index=2,
                    text="theta",
                    start_sample=models.seconds_to_samples(3.1),
                    end_sample=models.seconds_to_samples(3.3),
                ),
            ],
        ),
    ]
    plan = planner.build_plan(
        media=info,
        clips=clips,
        rms_db_10ms=np.full(400, -20.0, dtype=np.float64),
        discard_clip_ids=[2],
        trim_clips=[
            models.ClipTrim(
                clip_id=3,
                excise_ranges=[
                    models.ClipExcision(
                        start_word_index=1,
                        end_before_word_index=2,
                    )
                ],
                force=True,
            )
        ],
    )
    transcript = planner_reports.build_edited_transcript(plan, clips)
    clip_sentences = [
        sentence
        for sentence in transcript.sentences
        if sentence.clip_id == "3"
    ]
    assert len(clip_sentences) == 2
    assert "zeta" in clip_sentences[0].text
    assert "eta" not in [
        word.word for word in clip_sentences[0].words
    ]
    assert "theta" in clip_sentences[1].text
    words = [
        word
        for sentence in transcript.sentences
        for word in sentence.words
    ]
    assert "delta" not in [word.word for word in words]
    assert "epsilon" not in [word.word for word in words]
    assert all(
        left.edited_end_sec <= right.edited_start_sec
        for left, right in zip(words, words[1:], strict=False)
    )


def test_build_cut_plan_dry_run_keeps_transcript_absent(
    tmp_path: Path,
    make_mp4,
) -> None:
    source = make_mp4("dry.mp4", seconds=1.0)
    info = media.probe_media(source)
    clips = [
        _word_clip(1, "primeiro assunto", 0.1, 0.45),
        _word_clip(2, "segundo topico", 0.5, 0.9),
    ]
    work = tmp_path / "work_dry"
    _write_work_files(work, info, clips)
    planner.build_cut_plan(work, clips=clips, dry_run=True)
    assert not (work / "edited_transcript.json").exists()


def _plan_60(
    tmp_path: Path,
    *,
    cut_mode: models.CutMode,
    fps_num: int = 60,
    fps_den: int = 1,
) -> models.CutPlan:
    source = tmp_path / f"plan_{cut_mode}.mp4"
    source.write_bytes(b"plan source fixture")
    info = models.MediaInfo(
        path=str(source),
        duration_sec=2.0,
        width=640,
        height=360,
        fps_num=fps_num,
        fps_den=fps_den,
        sample_rate=48000,
        channels=2,
        total_frames=120,
        has_audio=True,
    )
    clips = [
        _word_clip(1, "primeiro assunto", 0.1, 0.5),
        _word_clip(2, "segundo topico", 1.5, 1.9),
    ]
    return planner.build_plan(
        media=info,
        clips=clips,
        rms_db_10ms=np.full(400, -60.0, dtype=np.float64),
        cut_mode=cut_mode,
        cut_offset_ms=120,
        pad_before_ms=100,
        pad_after_ms=100,
        min_silence_ms=100,
        max_pause_ms=400,
    )


@pytest.mark.parametrize(
    ("cut_mode", "expect_offset"),
    (("hard", False), ("j_cut", True)),
)
def test_write_kdenlive_26_schema(
    tmp_path: Path,
    cut_mode: models.CutMode,
    expect_offset: bool,
) -> None:
    plan = _plan_60(tmp_path, cut_mode=cut_mode)
    project = nle.write_kdenlive(
        plan,
        tmp_path / f"{cut_mode}.kdenlive",
    )
    report = validate_kdenlive_file(project)
    assert report["ok"] is True
    assert report["audio_tracks"] == 1
    assert report["video_tracks"] == 1
    assert report["audio_clips"] == len(plan.segments)
    assert report["video_clips"] == len(plan.segments)

    root = ET.parse(project).getroot()
    profile = root.find("profile")
    assert profile is not None
    assert profile.get("frame_rate_num") == "60"
    assert profile.get("frame_rate_den") == "1"
    main_bin = root.find("playlist[@id='main_bin']")
    assert main_bin is not None
    version = main_bin.find(
        "property[@name='kdenlive:docproperties.version']"
    )
    assert version is not None and version.text == "1.1"
    sequence = next(
        tractor
        for tractor in root.findall("tractor")
        if tractor.find(
            "property[@name='kdenlive:producer_type']"
        )
        is not None
    )
    assert (
        sequence.find(
            "property[@name='kdenlive:producer_type']"
        ).text
        == "17"
    )
    project_tractor = next(
        tractor
        for tractor in root.findall("tractor")
        if tractor.find(
            "property[@name='kdenlive:projectTractor']"
        )
        is not None
    )
    assert project_tractor is not None
    groups = json.loads(
        sequence.find(
            "property[@name='kdenlive:sequenceproperties.groups']"
        ).text
    )
    assert groups
    assert all(group["type"] == "AVSplit" for group in groups)
    audio_filter_ids = {
        item.find("property[@name='kdenlive_id']").text
        for item in root.findall(
            ".//playlist[@id='playlist0']/entry/filter"
        )
    }
    assert {"fadein", "fadeout"} <= audio_filter_ids

    validation = nle.validate_nle_file(
        project,
        "kdenlive",
        expected_clips=len(plan.segments),
        expect_audio_offset=expect_offset,
    )
    assert validation.video_clips == len(plan.segments)
    assert validation.audio_clips == len(plan.segments)
    assert validation.audio_offset_detected is expect_offset


def test_render_kdenlive_26_real(
    tmp_path: Path,
    make_mp4,
) -> None:
    if find_melt() is None:
        pytest.skip(
            "melt executable not found; set VF_MELT_PATH or install "
            "Kdenlive to run the real Kdenlive render test"
        )
    source = make_mp4(
        "render.mp4",
        seconds=2.0,
        size="640x360",
        fps=60,
    )
    info = media.probe_media(source)
    clips = [
        _word_clip(1, "primeiro assunto", 0.1, 0.5),
        _word_clip(2, "segundo topico", 1.5, 1.9),
    ]
    plan = planner.build_plan(
        media=info,
        clips=clips,
        rms_db_10ms=np.full(400, -60.0, dtype=np.float64),
        cut_mode="j_cut",
        cut_offset_ms=120,
        pad_before_ms=100,
        pad_after_ms=100,
        min_silence_ms=100,
        max_pause_ms=400,
    )
    project = nle.write_kdenlive(plan, tmp_path / "render.kdenlive")
    output = tmp_path / "render.mp4"
    result = render_kdenlive_mp4(
        project,
        output,
        mode="preview",
        use_nvenc=False,
    )
    rendered = Path(result.output_path)
    assert rendered.is_file()
    assert result.total_frames > 0
    probe = media.probe_media(rendered)
    assert abs(probe.duration_sec - plan.edited_duration_sec) <= 0.20


def test_export_without_mp4_records_kdenlive_path(
    tmp_path: Path,
    make_mp4,
) -> None:
    source = make_mp4("kdenlive_only.mp4", seconds=1.0)
    work, _plan, _clips = _build_real_work(tmp_path, source)
    output = tmp_path / "kdenlive_only"
    payload = mcp_server._export_impl(
        str(work),
        str(output),
        ["kdenlive"],
        False,
    )
    assert payload["ok"] is True
    job_path = Path(str(payload["job_state_path"]))
    assert job_path.is_file()
    job = read_json_model(job_path, JobState)
    assert job.base_video == ""
    assert job.kdenlive_path.endswith(".kdenlive")
    assert Path(job.kdenlive_path).is_file()
    assert job.completed_stages == ["cut"]
    assert (work / "job_state.json").is_file()
    validation = nle.validate_nle_file(
        Path(job.kdenlive_path),
        "kdenlive",
        expected_clips=len(_plan.segments),
        expect_audio_offset=None,
    )
    assert validation.ok is True


@pytest.mark.integration
def test_concurrent_exports_bridge_and_check_html(
    tmp_path: Path,
    make_mp4,
) -> None:
    source_a = make_mp4("a.mp4", seconds=1.2)
    source_b = make_mp4("b.mp4", seconds=1.0)
    work_a, _plan_a, _clips_a = _build_real_work(tmp_path, source_a)
    work_b, _plan_b, _clips_b = _build_real_work(tmp_path, source_b)
    shared_output = tmp_path / "shared"

    def export(work: Path) -> dict[str, object]:
        return mcp_server._export_impl(
            str(work),
            str(shared_output),
            ["preview"],
            False,
            preview_height=360,
            preview_fps=30,
        )

    with ThreadPoolExecutor(max_workers=2) as executor:
        payloads = list(executor.map(export, [work_a, work_b]))

    assert all(payload["ok"] is True for payload in payloads)
    transcript_paths = {
        Path(str(payload["edited_transcript_path"])).resolve()
        for payload in payloads
    }
    job_paths = {
        Path(str(payload["job_state_path"])).resolve()
        for payload in payloads
    }
    assert len(transcript_paths) == 2
    assert len(job_paths) == 2
    for transcript_path in transcript_paths:
        transcript = read_json_model(transcript_path, EditedTranscript)
        assert Path(transcript.edited_video).is_file()
        resolved, resolved_path = resolve_transcript(
            Path(transcript.edited_video),
            allow_fallback_asr=False,
        )
        assert resolved == transcript
        assert resolved_path == transcript_path
    for job_path in job_paths:
        job = read_json_model(job_path, JobState)
        assert job.base_video
        assert job.edited_transcript_path
        assert job.completed_stages == ["cut"]

    first_transcript = next(iter(transcript_paths))
    video = Path(
        read_json_model(first_transcript, EditedTranscript).edited_video
    )
    html_path = tmp_path / "transcript_check.html"
    result = build_transcript_check_html(
        video,
        first_transcript,
        html_path,
    )
    text = result.read_text(encoding="utf-8")
    assert 'id="player"' in text
    assert "timeupdate" in text
