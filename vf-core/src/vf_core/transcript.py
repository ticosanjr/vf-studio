"""Transcript discovery and dual 2C resolution."""

from __future__ import annotations

import tempfile
import unicodedata
from collections.abc import Callable, Sequence
from pathlib import Path
from typing import Any

from pydantic import ValidationError

from .contracts import (
    EditedSentence,
    EditedTranscript,
    EditedWord,
    read_json_model,
    write_json_atomic,
)
from .ffmpeg import (
    CoreMediaError,
    MediaProbe,
    find_ffmpeg,
    probe_media,
    run_ffmpeg_safe,
)


def discover_transcript_path(
    video_path: Path,
    explicit_path: Path | None = None,
) -> Path | None:
    if explicit_path is not None:
        path = Path(explicit_path)
        if path.is_file():
            return path.resolve()
        raise FileNotFoundError("transcript_not_found")
    video = Path(video_path)
    candidates = (
        video.with_name(f"{video.stem}_edited_transcript.json"),
        video.with_name("edited_transcript.json"),
        video.parent / "work" / "edited_transcript.json",
    )
    for candidate in candidates:
        if candidate.is_file():
            return candidate.resolve()
    return None


def _clamp(value: float, lower: float, upper: float) -> float:
    return max(lower, min(value, upper))


def _build_transcript(
    video_path: Path,
    probe: MediaProbe,
    segments: Sequence[Any],
    language: str,
) -> EditedTranscript:
    duration = float(probe.duration_sec)
    sentences: list[EditedSentence] = []
    last_end = 0.0
    for sentence_id, segment in enumerate(segments):
        start = _clamp(
            float(getattr(segment, "start", 0.0) or 0.0),
            0.0,
            duration,
        )
        start = max(start, last_end)
        end = _clamp(
            float(getattr(segment, "end", start) or start),
            start,
            duration,
        )
        words: list[EditedWord] = []
        last_word_end = start
        for word in getattr(segment, "words", None) or []:
            word_start = _clamp(
                float(getattr(word, "start", start) or start),
                start,
                end,
            )
            word_start = max(word_start, last_word_end)
            word_end = _clamp(
                float(getattr(word, "end", word_start) or word_start),
                word_start,
                end,
            )
            probability = getattr(word, "probability", 1.0)
            words.append(
                EditedWord(
                    word=str(getattr(word, "word", "")).strip(),
                    edited_start_sec=round(word_start, 6),
                    edited_end_sec=round(word_end, 6),
                    source_start_sec=round(word_start, 6),
                    source_end_sec=round(word_end, 6),
                    prob=(
                        1.0
                        if probability is None
                        else _clamp(float(probability), 0.0, 1.0)
                    ),
                )
            )
            last_word_end = word_end
        sentences.append(
            EditedSentence(
                id=sentence_id,
                edited_start_sec=round(start, 6),
                edited_end_sec=round(end, 6),
                source_start_sec=round(start, 6),
                source_end_sec=round(end, 6),
                text=str(getattr(segment, "text", "")).strip(),
                words=words,
            )
        )
        last_end = end
    return EditedTranscript(
        origin="fallback_asr",
        language=language,
        source_video=str(video_path.resolve()),
        fps_num=probe.fps_num,
        fps_den=probe.fps_den,
        width=probe.width,
        height=probe.height,
        edited_duration_sec=duration,
        sentences=sentences,
    )


def fold_text(text: str) -> str:
    """NFKD-fold text for accent/case-insensitive comparisons."""
    normalized = unicodedata.normalize(
        "NFKD", str(text or "").casefold()
    )
    return "".join(
        character
        for character in normalized
        if not unicodedata.combining(character)
    )

def resolve_transcript(
    video_path: Path,
    *,
    transcript_path: Path | None = None,
    work_dir: Path | None = None,
    language: str = "pt",
    model_size: str = "large-v3",
    glossary: Sequence[str] = (),
    allow_fallback_asr: bool = True,
    model_factory: Callable[..., Any] | None = None,
) -> tuple[EditedTranscript, Path]:
    video = Path(video_path)
    if not video.is_file():
        raise FileNotFoundError("video_not_found")

    found = discover_transcript_path(video, transcript_path)
    if found is not None:
        try:
            return read_json_model(found, EditedTranscript), found
        except (ValidationError, ValueError) as exc:
            raise ValueError("invalid_transcript_schema") from exc

    if not allow_fallback_asr:
        raise FileNotFoundError("transcript_not_found")

    probe = probe_media(video)
    if not probe.has_audio:
        raise CoreMediaError(
            "source video has no audio stream",
            code="no_audio_stream",
        )

    if model_factory is not None:
        model = model_factory()
    else:
        try:
            from faster_whisper import WhisperModel
        except ImportError as exc:
            raise RuntimeError(
                "asr_dependency_missing: install vf-core[asr] or provide "
                "edited_transcript.json"
            ) from exc
        model = WhisperModel(
            model_size,
            device="auto",
            compute_type="auto",
        )

    with tempfile.NamedTemporaryFile(
        suffix=".wav",
        delete=False,
    ) as handle:
        wav_path = Path(handle.name)
    try:
        ffmpeg = find_ffmpeg()
        run_ffmpeg_safe(
            [
                ffmpeg,
                "-y",
                "-i",
                str(video),
                "-vn",
                "-ac",
                "1",
                "-ar",
                "16000",
                "-c:a",
                "pcm_s16le",
                str(wav_path),
            ],
            timeout=120.0,
            stage="transcript_wav",
        )
        prompt = ", ".join(glossary) if glossary else None
        result = model.transcribe(
            str(wav_path),
            language=language,
            word_timestamps=True,
            vad_filter=False,
            initial_prompt=prompt,
        )
        segments = result[0] if isinstance(result, tuple) else result
        transcript = _build_transcript(
            video,
            probe,
            list(segments),
            language,
        )
    finally:
        wav_path.unlink(missing_ok=True)

    output = (
        (Path(work_dir) if work_dir is not None else video.parent)
        / f"{video.stem}_edited_transcript.json"
    )
    write_json_atomic(output, transcript)
    return transcript, output.resolve()
