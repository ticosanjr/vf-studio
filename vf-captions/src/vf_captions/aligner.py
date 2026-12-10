"""Optional CTC word alignment for selected caption ranges."""

from __future__ import annotations

import importlib.util
import tempfile
from collections.abc import Callable, Sequence
from pathlib import Path
from typing import Any, Literal

import numpy as np
from vf_core.audio import read_wav_mono_float32
from vf_core.contracts import (
    EditedSentence,
    EditedTranscript,
    EditedWord,
)
from vf_core.ffmpeg import find_ffmpeg, run_ffmpeg_safe

MODEL_ID = "lgris/wav2vec2-large-xlsr-open-brazilian-portuguese-v2"
AlignMode = Literal["off", "auto", "ctc"]


def _dependencies_available() -> bool:
    return (
        importlib.util.find_spec("torch") is not None
        and importlib.util.find_spec("transformers") is not None
    )


def _sentence_intersects(
    sentence: EditedSentence,
    ranges: Sequence[tuple[float, float]],
) -> bool:
    return any(
        sentence.edited_end_sec > start
        and sentence.edited_start_sec < end
        for start, end in ranges
    )


class _CtcWordAligner:
    def __init__(self, model_id: str, *, device: str = "auto") -> None:
        import torch
        from transformers import (
            AutoModelForCTC,
            Wav2Vec2CTCTokenizer,
            Wav2Vec2FeatureExtractor,
        )

        self.torch = torch
        self.device = (
            torch.device("cuda" if torch.cuda.is_available() else "cpu")
            if device == "auto"
            else torch.device(device)
        )
        self.feature_extractor = (
            Wav2Vec2FeatureExtractor.from_pretrained(model_id)
        )
        self.tokenizer = Wav2Vec2CTCTokenizer.from_pretrained(model_id)
        self.model = AutoModelForCTC.from_pretrained(model_id)
        self.model.to(self.device)
        self.model.eval()

    def _viterbi_spans(
        self,
        probs: Any,
        target: list[int],
        token_word: list[int | None],
        word_count: int,
    ) -> list[tuple[float, float]]:
        torch = self.torch
        frames = int(probs.shape[0])
        states = len(target)
        if frames == 0 or states == 0:
            return []
        negative = -1e9
        logp = torch.log(probs + 1e-9)
        blank = self.tokenizer.pad_token_id or 0
        dp = torch.full(
            (frames, states),
            negative,
            device=probs.device,
        )
        back = torch.zeros(
            (frames, states),
            dtype=torch.long,
            device=probs.device,
        )
        dp[0, 0] = logp[0, target[0]]
        if states > 1 and target[1] == blank:
            dp[0, 1] = logp[0, target[1]]
        for frame in range(1, frames):
            for state in range(states):
                candidates: list[tuple[Any, int]] = [
                    (dp[frame - 1, state], state)
                ]
                if state > 0:
                    candidates.append((dp[frame - 1, state - 1], state - 1))
                if (
                    state > 1
                    and target[state] != blank
                    and target[state] == target[state - 2]
                ):
                    candidates.append(
                        (dp[frame - 1, state - 2], state - 2)
                    )
                best_value, best_state = max(
                    candidates,
                    key=lambda item: float(item[0]),
                )
                dp[frame, state] = (
                    best_value + logp[frame, target[state]]
                )
                back[frame, state] = best_state
        state = int(torch.argmax(dp[frames - 1]).item())
        path = [state]
        for frame in range(frames - 1, 0, -1):
            state = int(back[frame, state].item())
            path.append(state)
        path.reverse()
        token_frames: dict[int, list[int]] = {}
        for frame, state in enumerate(path):
            word_index = token_word[state]
            if word_index is None:
                continue
            token_frames.setdefault(word_index, []).append(frame)
        duration = frames
        spans: list[tuple[float, float]] = []
        for word_index in range(word_count):
            frames_for_word = token_frames.get(word_index)
            if not frames_for_word:
                spans.append((0.0, 0.0))
                continue
            start = frames_for_word[0] / duration
            end = (frames_for_word[-1] + 1) / duration
            spans.append((start, end))
        return spans

    def align_words(
        self,
        audio: np.ndarray,
        sample_rate: int,
        words: Sequence[str],
    ) -> list[tuple[float, float]]:
        torch = self.torch
        inputs = self.feature_extractor(
            audio,
            sampling_rate=sample_rate,
            return_tensors="pt",
            padding=True,
        )
        input_values = inputs.input_values.to(self.device)
        with torch.no_grad():
            logits = self.model(input_values).logits[0]
            probs = torch.softmax(logits, dim=-1)
        blank = self.tokenizer.pad_token_id or 0
        target: list[int] = []
        token_word: list[int | None] = []
        for word_index, word in enumerate(words):
            ids = self.tokenizer(
                word,
                add_special_tokens=False,
            ).input_ids
            if word_index > 0:
                target.append(blank)
                token_word.append(None)
            for token_id in ids:
                target.append(int(token_id))
                token_word.append(word_index)
        relative = self._viterbi_spans(
            probs,
            target,
            token_word,
            len(words),
        )
        duration = len(audio) / sample_rate if sample_rate > 0 else 0.0
        return [
            (start * duration, end * duration)
            for start, end in relative
        ]


def _load_default_aligner(
    model_id: str,
    *,
    device: str,
) -> _CtcWordAligner:
    return _CtcWordAligner(model_id, device=device)


def _extract_window(
    source: Path,
    start_sec: float,
    end_sec: float,
    output: Path,
) -> None:
    ffmpeg = find_ffmpeg()
    run_ffmpeg_safe(
        [
            ffmpeg,
            "-y",
            "-ss",
            f"{max(0.0, start_sec):.6f}",
            "-i",
            str(source),
            "-t",
            f"{max(0.0, end_sec - start_sec):.6f}",
            "-vn",
            "-ac",
            "1",
            "-ar",
            "16000",
            "-c:a",
            "pcm_s16le",
            str(output),
        ],
        timeout=120.0,
        stage="captions_aligner_wav",
    )


def _aligned_sentence(
    sentence: EditedSentence,
    spans: Sequence[tuple[float, float]],
    *,
    window_start: float,
    window_duration: float,
    edited_duration_sec: float,
) -> EditedSentence:
    offset = sentence.edited_start_sec - sentence.source_start_sec
    words: list[EditedWord] = []
    previous_end = 0.0
    for index, word in enumerate(sentence.words):
        if index < len(spans):
            span_start, span_end = spans[index]
        else:
            span_start, span_end = 0.0, 0.0
        span_start = min(max(0.0, span_start), window_duration)
        span_end = min(max(span_start, span_end), window_duration)
        source_start = window_start + span_start
        source_end = window_start + span_end
        edited_start = max(
            previous_end,
            min(max(0.0, source_start + offset), edited_duration_sec),
        )
        edited_end = min(
            edited_duration_sec,
            max(edited_start, source_end + offset),
        )
        if edited_end <= edited_start:
            edited_end = min(
                edited_duration_sec,
                edited_start + 0.01,
            )
        words.append(
            word.model_copy(
                update={
                    "edited_start_sec": round(edited_start, 6),
                    "edited_end_sec": round(edited_end, 6),
                    "source_start_sec": round(source_start, 6),
                    "source_end_sec": round(source_end, 6),
                }
            )
        )
        previous_end = edited_end
    if not words:
        return sentence
    return sentence.model_copy(
        update={
            "edited_start_sec": words[0].edited_start_sec,
            "edited_end_sec": words[-1].edited_end_sec,
            "source_start_sec": words[0].source_start_sec,
            "source_end_sec": words[-1].source_end_sec,
            "words": words,
        }
    )


def align_transcript_ranges(
    transcript: EditedTranscript,
    source_video: Path,
    ranges: Sequence[tuple[float, float]],
    *,
    mode: AlignMode = "off",
    device: str = "auto",
    model_loader: Callable[..., Any] | None = None,
) -> tuple[EditedTranscript, dict[str, Any]]:
    """Optionally align selected sentences against the source video with CTC.

    A custom ``model_loader`` must return an object exposing
    ``align_words(audio, sample_rate, words)`` returning spans in seconds
    relative to the extracted audio window.
    """
    if mode == "off":
        return transcript, {
            "applied": False,
            "aligned_sentences": 0,
            "reason": "off",
        }
    source = Path(source_video).expanduser()
    if not source.is_file():
        if mode == "ctc":
            raise FileNotFoundError("video_not_found")
        return transcript, {
            "applied": False,
            "aligned_sentences": 0,
            "reason": "video_not_found",
        }
    if model_loader is None and not _dependencies_available():
        if mode == "ctc":
            raise RuntimeError("aligner_unavailable")
        return transcript, {
            "applied": False,
            "aligned_sentences": 0,
            "reason": "optional_dependency_missing",
        }
    aligner = (
        model_loader(MODEL_ID, device=device)
        if model_loader is not None
        else _load_default_aligner(MODEL_ID, device=device)
    )
    if not hasattr(aligner, "align_words"):
        raise RuntimeError("aligner_unavailable")

    windows = list(ranges) or [(0.0, transcript.edited_duration_sec)]
    sentences = [
        sentence.model_copy(deep=True)
        for sentence in transcript.sentences
    ]
    aligned = 0
    for index, sentence in enumerate(transcript.sentences):
        if not sentence.words or not _sentence_intersects(sentence, windows):
            continue
        window_start = sentence.source_start_sec
        window_end = sentence.source_end_sec
        duration = window_end - window_start
        if duration <= 0:
            continue
        with tempfile.NamedTemporaryFile(
            suffix=".wav",
            delete=False,
        ) as handle:
            wav_path = Path(handle.name)
        try:
            _extract_window(source, window_start, window_end, wav_path)
            audio, sample_rate = read_wav_mono_float32(wav_path)
            spans = aligner.align_words(
                audio,
                sample_rate,
                [word.word for word in sentence.words],
            )
            sentences[index] = _aligned_sentence(
                sentence,
                spans,
                window_start=window_start,
                window_duration=duration,
                edited_duration_sec=transcript.edited_duration_sec,
            )
            aligned += 1
        finally:
            wav_path.unlink(missing_ok=True)
    if aligned == 0:
        return transcript, {
            "applied": False,
            "aligned_sentences": 0,
            "reason": "no_aligned_sentences",
        }
    updated = transcript.model_copy(update={"sentences": sentences})
    return updated, {
        "applied": True,
        "aligned_sentences": aligned,
        "reason": "ok",
    }
