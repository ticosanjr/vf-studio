from __future__ import annotations

import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import pytest
from vf_core.contracts import EditedTranscript, JobState, read_json_model
from vf_core.review import build_transcript_check_html
from vf_core.transcript import resolve_transcript

from vf_cut import mcp_server, media, models, planner, planner_reports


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
        np.full(400, -20.0, dtype=np.float64),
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


def test_build_edited_transcript_maps_split_and_discarded_clips(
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

    assert transcript.origin == "vf_cut"
    assert transcript.source_video == str(
        Path(plan.source_path).resolve()
    )
    words = [
        word
        for sentence in transcript.sentences
        for word in sentence.words
    ]
    assert "eta" not in [word.word for word in words]
    assert "delta" not in [word.word for word in words]
    assert "epsilon" not in [word.word for word in words]
    assert all(
        word.edited_start_sec <= word.edited_end_sec
        for word in words
    )
    assert all(
        left.edited_end_sec <= right.edited_start_sec
        for left, right in zip(words, words[1:], strict=False)
    )
    assert all(
        word.edited_end_sec <= plan.edited_duration_sec
        for word in words
    )
    assert len(transcript.sentences) >= 3
    assert {
        sentence.clip_id for sentence in transcript.sentences
    } == {"1", "3"}


def test_build_cut_plan_dry_run_does_not_write_transcript(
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

    planner.build_cut_plan(
        work,
        clips=clips,
        dry_run=True,
    )

    assert not (work / "edited_transcript.json").exists()


@pytest.mark.integration
def test_cut_export_writes_bridge_artifacts_and_check_html(
    tmp_path: Path,
    make_mp4,
) -> None:
    source = make_mp4("source.mp4", seconds=1.0)
    work, _plan, _clips = _build_real_work(tmp_path, source)
    assert (work / "edited_transcript.json").is_file()

    output = tmp_path / "exports"
    payload = mcp_server._export_impl(
        str(work),
        str(output),
        ["preview"],
        False,
        preview_height=360,
        preview_fps=30,
    )

    assert payload["ok"] is True
    preview = next(
        item
        for item in payload["outputs"]
        if item["target"] == "preview"
    )
    mp4_path = Path(str(preview["path"])).resolve()
    transcript_path = Path(
        str(payload["edited_transcript_path"])
    )
    job_path = Path(str(payload["job_state_path"]))
    assert transcript_path.is_file()
    assert job_path.is_file()
    assert transcript_path.name.startswith(mp4_path.stem)
    assert job_path.name.startswith(mp4_path.stem)

    transcript = read_json_model(transcript_path, EditedTranscript)
    assert Path(transcript.edited_video) == mp4_path
    resolved, resolved_path = resolve_transcript(
        mp4_path,
        allow_fallback_asr=False,
    )
    assert resolved == transcript
    assert resolved_path == transcript_path.resolve()

    job = read_json_model(job_path, JobState)
    assert job.base_video == str(mp4_path)
    assert job.edited_transcript_path == str(transcript_path.resolve())
    assert job.completed_stages == ["cut"]
    assert (work / "job_state.json").is_file()

    html_path = tmp_path / "transcript_check.html"
    result = build_transcript_check_html(
        mp4_path,
        transcript_path,
        html_path,
    )
    text = result.read_text(encoding="utf-8")
    assert result.is_file()
    assert 'id="player"' in text
    assert "data-start=" in text
    assert "data-end=" in text


@pytest.mark.integration
def test_concurrent_exports_keep_bridge_artifacts_separate(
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
    assert all(path.is_file() for path in transcript_paths)
    assert all(path.is_file() for path in job_paths)
    for transcript_path in transcript_paths:
        transcript = read_json_model(
            transcript_path,
            EditedTranscript,
        )
        assert Path(transcript.edited_video).is_file()
