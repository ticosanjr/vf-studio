from __future__ import annotations

from pathlib import Path

import pytest
from vf_core.contracts import (
    EditedSentence,
    EditedTranscript,
    EditedWord,
)
from vf_core.ffmpeg import find_ffmpeg, run_ffmpeg_safe

from vf_captions.aligner import align_transcript_ranges
from vf_captions.ass_writer import render_ass
from vf_captions.chunker import build_caption_chunks


def _transcript(
    words: list[tuple[str, float, float]],
    *,
    sentence_start: float,
    sentence_end: float,
    duration: float,
) -> EditedTranscript:
    edited_words = [
        EditedWord(
            word=text,
            edited_start_sec=start,
            edited_end_sec=end,
            source_start_sec=start,
            source_end_sec=end,
        )
        for text, start, end in words
    ]
    sentence = EditedSentence(
        id=0,
        edited_start_sec=sentence_start,
        edited_end_sec=sentence_end,
        source_start_sec=sentence_start,
        source_end_sec=sentence_end,
        text=" ".join(text for text, _, _ in words),
        words=edited_words,
    )
    return EditedTranscript(
        source_video="/tmp/source.mp4",
        width=1920,
        height=1080,
        fps_num=30,
        fps_den=1,
        edited_duration_sec=duration,
        sentences=[sentence],
    )


def _dialogue_rows(ass_text: str) -> list[list[str]]:
    return [
        line.split(",", 9)
        for line in ass_text.splitlines()
        if line.startswith("Dialogue:")
    ]


def _ass_seconds(value: str) -> float:
    hours, minutes, seconds = value.split(":")
    return int(hours) * 3600 + int(minutes) * 60 + float(seconds)


def test_last_word_extends_to_sentence_end() -> None:
    transcript = _transcript(
        [
            ("primeira", 0.0, 1.0),
            ("ultima", 1.0, 1.75),
        ],
        sentence_start=0.0,
        sentence_end=2.4,
        duration=2.4,
    )
    chunks = build_caption_chunks(
        transcript,
        [{"start_sec": 0.0, "end_sec": 2.4}],
        preset="yt_clean",
    )
    rows = _dialogue_rows(render_ass(chunks))
    last_end = _ass_seconds(rows[-1][2])
    assert 2.20 <= last_end <= 2.62


def test_active_word_slots_have_zero_flicker() -> None:
    transcript = _transcript(
        [
            ("um", 0.0, 1.0),
            ("dois", 1.12, 1.5),
        ],
        sentence_start=0.0,
        sentence_end=1.5,
        duration=2.0,
    )
    chunks = build_caption_chunks(
        transcript,
        [{"start_sec": 0.0, "end_sec": 2.0}],
        preset="yt_clean",
    )
    rows = _dialogue_rows(render_ass(chunks))
    assert len(rows) == 2
    assert _ass_seconds(rows[0][2]) == _ass_seconds(rows[1][1])


def test_tail_linger_never_overlaps_next_chunk() -> None:
    transcript = _transcript(
        [
            ("um", 0.0, 1.0),
            ("dois", 1.05, 2.0),
        ],
        sentence_start=0.0,
        sentence_end=2.0,
        duration=2.0,
    )
    chunks = build_caption_chunks(
        transcript,
        [{"start_sec": 0.0, "end_sec": 2.0}],
        preset="yt_clean",
        max_words_per_line=1,
        max_lines=1,
        tail_linger_sec=0.22,
    )
    assert len(chunks) == 2
    assert chunks[0].end_sec <= chunks[1].start_sec


def test_timing_offset_clamps_to_zero() -> None:
    transcript = _transcript(
        [("inicio", 0.05, 0.5)],
        sentence_start=0.05,
        sentence_end=1.0,
        duration=1.0,
    )
    chunks = build_caption_chunks(
        transcript,
        [{"start_sec": 0.0, "end_sec": 1.0}],
        preset="yt_clean",
        timing_offset_ms=-200,
    )
    assert chunks
    assert chunks[0].words[0].start_sec == 0.0


def test_aligner_off_auto_ctc_without_dependencies(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    transcript = _transcript(
        [("um", 0.0, 1.0)],
        sentence_start=0.0,
        sentence_end=1.0,
        duration=2.0,
    )
    source = tmp_path / "source.mp4"
    source.write_bytes(b"not used in off mode")

    unchanged, info = align_transcript_ranges(
        transcript,
        source,
        [(0.0, 2.0)],
        mode="off",
    )
    assert unchanged is transcript
    assert info["applied"] is False

    monkeypatch.setattr(
        "vf_captions.aligner._dependencies_available",
        lambda: False,
    )
    auto_transcript, auto_info = align_transcript_ranges(
        transcript,
        source,
        [(0.0, 2.0)],
        mode="auto",
    )
    assert auto_transcript is transcript
    assert auto_info["applied"] is False
    assert auto_info["reason"] == "optional_dependency_missing"

    with pytest.raises(RuntimeError, match="aligner_unavailable"):
        align_transcript_ranges(
            transcript,
            source,
            [(0.0, 2.0)],
            mode="ctc",
        )
    missing_source = tmp_path / "missing.mp4"
    auto_missing, auto_missing_info = align_transcript_ranges(
        transcript,
        missing_source,
        [(0.0, 2.0)],
        mode="auto",
    )
    assert auto_missing is transcript
    assert auto_missing_info["applied"] is False
    assert auto_missing_info["reason"] == "video_not_found"
    with pytest.raises(FileNotFoundError, match="video_not_found"):
        align_transcript_ranges(
            transcript,
            missing_source,
            [(0.0, 2.0)],
            mode="ctc",
        )


def _make_mp4(path: Path) -> Path:
    ffmpeg = find_ffmpeg()
    run_ffmpeg_safe(
        [
            ffmpeg,
            "-y",
            "-f",
            "lavfi",
            "-i",
            "testsrc2=size=320x180:rate=30:duration=2",
            "-f",
            "lavfi",
            "-i",
            "sine=frequency=440:sample_rate=48000:duration=2",
            "-t",
            "2",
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
        timeout=60.0,
        stage="captions_aligner_test",
    )
    return path


def test_aligner_fake_model_shifts_last_word(
    tmp_path: Path,
) -> None:
    source = _make_mp4(tmp_path / "source.mp4")
    transcript = _transcript(
        [
            ("um", 1.0, 1.2),
            ("dois", 1.2, 1.4),
        ],
        sentence_start=1.0,
        sentence_end=1.6,
        duration=2.0,
    )
    calls: dict[str, object] = {}

    class FakeAligner:
        def align_words(
            self,
            audio: object,
            sample_rate: int,
            words: list[str],
        ) -> list[tuple[float, float]]:
            calls["words"] = words
            calls["sample_rate"] = sample_rate
            return [(0.0, 0.38), (0.38, 0.58)]

    def loader(model_id: str, *, device: str) -> FakeAligner:
        calls["model_id"] = model_id
        calls["device"] = device
        return FakeAligner()

    aligned, info = align_transcript_ranges(
        transcript,
        source,
        [(0.0, 2.0)],
        mode="ctc",
        model_loader=loader,
    )
    assert info == {
        "applied": True,
        "aligned_sentences": 1,
        "reason": "ok",
    }
    assert calls["words"] == ["um", "dois"]
    assert calls["sample_rate"] == 16000
    assert calls["device"] == "auto"
    sentence = aligned.sentences[0]
    assert sentence.words[-1].source_end_sec == pytest.approx(1.58)
    assert sentence.words[-1].edited_end_sec == pytest.approx(1.58)
    offset = (
        sentence.edited_start_sec - sentence.source_start_sec
    )
    assert offset == pytest.approx(0.0)
