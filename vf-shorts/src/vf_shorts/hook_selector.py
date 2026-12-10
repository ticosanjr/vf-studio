"""Deterministic viral-hook window suggestion for Shorts."""

from __future__ import annotations

import re

from vf_core.contracts import EditedSentence, EditedTranscript

from .models import ShortHookCandidate

_NUMBER_RE = re.compile(r"\d")
_UPPER_RE = re.compile(r"\b[A-Z]{2,}\b")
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
    "surpreendente",
}
_SCREEN_TERMS = {
    "tela",
    "screen",
    "código",
    "codigo",
    "code",
    "dados",
    "grafico",
    "gráfico",
    "chart",
    "planilha",
    "terminal",
    "software",
    "app",
    "site",
    "número",
    "numero",
}


def _sentence_text(sentence: EditedSentence) -> str:
    return sentence.text.strip() or " ".join(
        word.word for word in sentence.words
    )


def _score_window(
    text: str,
    *,
    start_sec: float,
) -> tuple[float, list[str], bool]:
    score = 1.0
    signals: list[str] = []
    if start_sec < 30.0:
        score += 1.0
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
    screen = bool(tokens.intersection(_SCREEN_TERMS))
    if screen or _UPPER_RE.search(text):
        score += 1.0
        signals.append("tech_or_entity")
    return score, signals, screen


def _candidate(
    *,
    start_sec: float,
    end_sec: float,
    text: str,
) -> ShortHookCandidate:
    score, signals, screen = _score_window(text, start_sec=start_sec)
    return ShortHookCandidate(
        start_sec=start_sec,
        end_sec=end_sec,
        duration_sec=end_sec - start_sec,
        score=score,
        text=text,
        recommended_layout="split_screen" if screen else "full_face",
        signals=signals,
    )


def suggest_short_hooks(
    transcript: EditedTranscript,
    *,
    max_hooks: int = 5,
    min_duration_sec: float = 25.0,
    max_duration_sec: float = 55.0,
) -> list[ShortHookCandidate]:
    """Suggest non-overlapping viral hook windows of whole sentences."""
    if max_hooks <= 0:
        return []
    if min_duration_sec <= 0 or max_duration_sec < min_duration_sec:
        raise ValueError("invalid_hook_duration_bounds")
    duration = float(transcript.edited_duration_sec)
    if duration < min_duration_sec:
        if duration < 8.0:
            return []
        text = " ".join(
            _sentence_text(sentence) for sentence in transcript.sentences
        )
        return [
            _candidate(start_sec=0.0, end_sec=duration, text=text)
        ]
    sentences = sorted(
        transcript.sentences,
        key=lambda item: item.edited_start_sec,
    )
    candidates: list[ShortHookCandidate] = []
    seen: set[tuple[float, float]] = set()
    for start_index, _first in enumerate(sentences):
        group: list[EditedSentence] = []
        for sentence in sentences[start_index:]:
            if group:
                candidate_duration = (
                    sentence.edited_end_sec - group[0].edited_start_sec
                )
                if candidate_duration > max_duration_sec:
                    break
            group.append(sentence)
        if not group:
            continue
        start_sec = float(group[0].edited_start_sec)
        end_sec = float(group[-1].edited_end_sec)
        if end_sec - start_sec < min_duration_sec:
            continue
        key = (start_sec, end_sec)
        if key in seen:
            continue
        seen.add(key)
        text = " ".join(_sentence_text(item) for item in group)
        candidates.append(
            _candidate(
                start_sec=start_sec,
                end_sec=end_sec,
                text=text,
            )
        )
    selected: list[ShortHookCandidate] = []
    for candidate in sorted(
        candidates,
        key=lambda item: (-item.score, item.start_sec),
    ):
        if len(selected) >= max_hooks:
            break
        if any(
            candidate.start_sec < chosen.end_sec
            and candidate.end_sec > chosen.start_sec
            for chosen in selected
        ):
            continue
        selected.append(candidate)
    return sorted(selected, key=lambda item: item.start_sec)
