"""Deterministic first-seconds and smart caption range selection."""

from __future__ import annotations

import re

from vf_core.contracts import EditedSentence, EditedTranscript

from .models import CaptionRange, SmartCaptionMoment

_EDITORIAL_TERMS = {
    "mas",
    "porem",
    "porém",
    "contudo",
    "entretanto",
    "however",
    "but",
    "atencao",
    "atenção",
    "importante",
    "segredo",
    "erro",
    "verdade",
    "cuidado",
    "incrivel",
    "incrível",
}
_TECH_TERMS = {
    "api",
    "cpu",
    "cuda",
    "ffmpeg",
    "gpu",
    "kdenlive",
    "llm",
    "mcp",
    "nvidia",
    "openai",
    "python",
    "sdk",
}
_NUMBER_RE = re.compile(r"\d")
_UPPER_RE = re.compile(r"\b[A-Z]{2,}\b")


def _sentence_text(sentence: EditedSentence) -> str:
    return sentence.text.strip() or " ".join(
        word.word for word in sentence.words
    )


def _score_window(
    text: str,
    *,
    is_hook: bool,
) -> tuple[float, list[str]]:
    score = 0.0
    signals: list[str] = []
    if is_hook:
        score += 3.0
        signals.append("hook_first_30s")
    if _NUMBER_RE.search(text):
        score += 2.0
        signals.append("metric_or_number")
    if "?" in text or "!" in text:
        score += 1.5
        signals.append("question_or_emphasis")
    tokens = {
        token.casefold().strip(".,;:!?()[]{}\"'")
        for token in text.split()
    }
    if tokens.intersection(_EDITORIAL_TERMS):
        score += 1.5
        signals.append("editorial_turn")
    if (
        tokens.intersection(_TECH_TERMS)
        or _UPPER_RE.search(text)
    ):
        score += 1.0
        signals.append("tech_or_entity")
    return score, signals


def select_first_seconds_range(
    transcript: EditedTranscript,
    *,
    first_seconds: float = 30.0,
    sentence_grace_sec: float = 2.0,
    preset: str = "",
) -> list[CaptionRange]:
    if first_seconds <= 0:
        raise ValueError("invalid_first_seconds")
    selected = [
        sentence
        for sentence in transcript.sentences
        if sentence.edited_start_sec < first_seconds
    ]
    if not selected:
        return []
    last_end = max(sentence.edited_end_sec for sentence in selected)
    duration = transcript.edited_duration_sec
    if last_end <= first_seconds + sentence_grace_sec:
        end = min(last_end, duration)
    else:
        end = min(first_seconds, duration)
    if end <= 0:
        return []
    return [
        CaptionRange(
            start_sec=0.0,
            end_sec=end,
            preset=preset,
        )
    ]


def _candidate_windows(
    transcript: EditedTranscript,
    *,
    hook_window_sec: float,
    min_moment_sec: float,
    max_moment_sec: float,
) -> list[SmartCaptionMoment]:
    sentences = transcript.sentences
    candidates: list[SmartCaptionMoment] = []
    seen: set[tuple[float, float]] = set()
    for start_index in range(len(sentences)):
        group: list[EditedSentence] = []
        for sentence in sentences[start_index:]:
            if group:
                candidate_duration = (
                    sentence.edited_end_sec
                    - group[0].edited_start_sec
                )
                if candidate_duration > max_moment_sec:
                    break
            group.append(sentence)
            duration = (
                group[-1].edited_end_sec - group[0].edited_start_sec
            )
            if duration < min_moment_sec:
                continue
            if duration > max_moment_sec:
                group.pop()
                break
            start = group[0].edited_start_sec
            end = group[-1].edited_end_sec
            key = (start, end)
            if key in seen:
                continue
            seen.add(key)
            text = " ".join(_sentence_text(item) for item in group)
            is_hook = start < hook_window_sec
            score, signals = _score_window(text, is_hook=is_hook)
            candidates.append(
                SmartCaptionMoment(
                    start_sec=start,
                    end_sec=end,
                    score=score,
                    is_hook=is_hook,
                    text=text,
                    signals=signals,
                )
            )
    return candidates


def _distance(first: SmartCaptionMoment, second: SmartCaptionMoment) -> float:
    if first.end_sec <= second.start_sec:
        return second.start_sec - first.end_sec
    if second.end_sec <= first.start_sec:
        return first.start_sec - second.end_sec
    return 0.0


def select_smart_caption_ranges(
    transcript: EditedTranscript,
    *,
    hook_window_sec: float = 30.0,
    max_moments: int = 8,
    max_coverage_ratio: float = 0.28,
    min_gap_sec: float = 18.0,
    min_moment_sec: float = 2.2,
    max_moment_sec: float = 8.5,
    always_include_hook: bool = True,
    hook_preset: str = "",
    body_preset: str = "",
) -> list[SmartCaptionMoment]:
    if max_moments <= 0:
        return []
    candidates = _candidate_windows(
        transcript,
        hook_window_sec=hook_window_sec,
        min_moment_sec=min_moment_sec,
        max_moment_sec=max_moment_sec,
    )
    selected: list[SmartCaptionMoment] = []
    if always_include_hook:
        hooks = sorted(
            (
                item
                for item in candidates
                if item.start_sec < hook_window_sec
            ),
            key=lambda item: (-item.score, item.start_sec),
        )
        for candidate in hooks:
            if len(selected) >= min(2, max_moments):
                break
            if any(_distance(candidate, item) <= 0 for item in selected):
                continue
            selected.append(
                candidate.model_copy(
                    update={
                        "is_hook": True,
                        "preset": hook_preset,
                    }
                )
            )
    body = sorted(
        (
            item
            for item in candidates
            if item.start_sec >= hook_window_sec
        ),
        key=lambda item: (-item.score, item.start_sec),
    )
    duration = transcript.edited_duration_sec
    for candidate in body:
        if len(selected) >= max_moments:
            break
        if any(_distance(candidate, item) < min_gap_sec for item in selected):
            continue
        if duration > 60.0:
            projected = (
                sum(item.end_sec - item.start_sec for item in selected)
                + candidate.end_sec
                - candidate.start_sec
            ) / duration
            if projected > max_coverage_ratio:
                continue
        selected.append(
            candidate.model_copy(update={"preset": body_preset})
        )
    return sorted(selected, key=lambda item: item.start_sec)
