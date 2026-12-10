"""Deterministic B-roll slot suggestion from an edited transcript."""

from __future__ import annotations

import re

from vf_core.contracts import EditedSentence, EditedTranscript

from .models import BrollSlotSuggestion

_TOKEN_RE = re.compile(r"[A-Za-zÀ-ÿ0-9]+")
_UPPER_ENTITY_RE = re.compile(r"\b[A-Z]{2,}\b")

_STOPWORDS = {
    "a",
    "à",
    "ao",
    "aos",
    "as",
    "às",
    "aquela",
    "aquele",
    "aquilo",
    "bem",
    "como",
    "com",
    "da",
    "das",
    "de",
    "depois",
    "do",
    "dos",
    "e",
    "é",
    "ela",
    "ele",
    "eles",
    "elas",
    "em",
    "então",
    "essa",
    "esse",
    "esta",
    "está",
    "este",
    "eu",
    "foi",
    "há",
    "isso",
    "isto",
    "já",
    "mais",
    "mas",
    "meu",
    "minha",
    "muito",
    "na",
    "não",
    "nas",
    "no",
    "nos",
    "nossa",
    "nosso",
    "o",
    "os",
    "ou",
    "para",
    "pela",
    "pelo",
    "pelos",
    "pelas",
    "por",
    "qual",
    "quando",
    "que",
    "quem",
    "se",
    "seu",
    "sua",
    "suas",
    "seus",
    "só",
    "sobre",
    "são",
    "também",
    "tem",
    "ter",
    "tipo",
    "um",
    "uma",
    "vai",
    "você",
    "about",
    "all",
    "an",
    "and",
    "any",
    "are",
    "at",
    "be",
    "but",
    "by",
    "can",
    "could",
    "for",
    "from",
    "had",
    "has",
    "have",
    "here",
    "how",
    "in",
    "into",
    "is",
    "it",
    "its",
    "more",
    "most",
    "not",
    "of",
    "off",
    "on",
    "or",
    "our",
    "out",
    "over",
    "should",
    "some",
    "that",
    "the",
    "their",
    "them",
    "there",
    "they",
    "this",
    "to",
    "under",
    "was",
    "were",
    "what",
    "when",
    "where",
    "which",
    "who",
    "why",
    "will",
    "with",
    "would",
    "you",
    "your",
}

_VISUAL_TERMS = {
    "academia",
    "água",
    "agua",
    "animal",
    "árvore",
    "arvore",
    "avião",
    "aviao",
    "barco",
    "bicicleta",
    "café",
    "cafe",
    "carro",
    "casa",
    "cachorro",
    "celular",
    "céu",
    "ceu",
    "chuva",
    "cidade",
    "comida",
    "computador",
    "corrida",
    "criança",
    "crianca",
    "dados",
    "dia",
    "dinheiro",
    "escritório",
    "escritorio",
    "esporte",
    "estrada",
    "floresta",
    "fogo",
    "gato",
    "gráfico",
    "grafico",
    "janela",
    "livro",
    "loja",
    "luz",
    "mapa",
    "mar",
    "mercado",
    "mesa",
    "montanha",
    "música",
    "musica",
    "neve",
    "noite",
    "oceano",
    "parque",
    "pessoa",
    "pessoas",
    "praia",
    "prédio",
    "predio",
    "show",
    "tela",
    "trem",
    "treino",
    "viagem",
}


def _sentence_text(sentence: EditedSentence) -> str:
    return sentence.text.strip() or " ".join(
        word.word for word in sentence.words
    )


def _content_terms(text: str) -> list[str]:
    terms: list[str] = []
    for raw in _TOKEN_RE.findall(text):
        normalized = raw.casefold()
        if normalized in _STOPWORDS:
            continue
        if len(normalized) < 2 and not normalized.isdigit():
            continue
        if normalized not in terms:
            terms.append(normalized)
    return terms


def _score(
    sentence: EditedSentence,
) -> tuple[float, list[str], list[str]]:
    text = _sentence_text(sentence)
    terms = _content_terms(text)
    signals: list[str] = []
    score = 1.0
    if any(term.isdigit() for term in terms):
        score += 2.0
        signals.append("number")
    if _UPPER_ENTITY_RE.search(text):
        score += 1.0
        signals.append("entity")
    visual = [term for term in terms if term in _VISUAL_TERMS]
    if visual:
        score += 1.5 * min(len(visual), 2)
        signals.append("visual_term")
    if len(terms) >= 3:
        score += 1.0
        signals.append("rich_terms")
    if "?" in text or "!" in text:
        score += 1.0
        signals.append("emphasis")
    return score, terms, signals


def _queries(terms: list[str], text: str) -> list[str]:
    queries: list[str] = []
    for size in (2, 3):
        query = " ".join(terms[:size]).strip()
        if query and query not in queries:
            queries.append(query)
    fallbacks = [
        f"{terms[0]} footage" if terms else "b-roll footage",
        "stock footage",
        text.strip(),
    ]
    for fallback in fallbacks:
        if len(queries) >= 2:
            break
        if fallback and fallback not in queries:
            queries.append(fallback)
    return queries[:3]


def _interval_distance(
    first_start: float,
    first_end: float,
    second_start: float,
    second_end: float,
) -> float:
    if first_end <= second_start:
        return second_start - first_end
    if second_end <= first_start:
        return first_start - second_end
    return 0.0


def suggest_broll_slots(
    transcript: EditedTranscript,
    *,
    max_slots: int = 12,
    min_gap_sec: float = 10.0,
    slot_duration_sec: float = 4.0,
    skip_initial_sec: float = 2.0,
) -> list[BrollSlotSuggestion]:
    """Suggest deterministic B-roll windows from edited sentences."""
    if max_slots <= 0:
        return []
    if slot_duration_sec <= 0:
        raise ValueError("invalid_slot_duration")
    if min_gap_sec < 0:
        raise ValueError("invalid_min_gap")
    duration = transcript.edited_duration_sec
    candidates: list[BrollSlotSuggestion] = []
    for sentence in transcript.sentences:
        if sentence.edited_start_sec < skip_initial_sec:
            continue
        start = min(sentence.edited_start_sec, duration)
        end = min(start + slot_duration_sec, duration)
        if end <= start:
            continue
        text = _sentence_text(sentence)
        score, terms, signals = _score(sentence)
        kind = (
            "video"
            if "visual_term" in signals or score >= 3.0
            else "image"
        )
        candidates.append(
            BrollSlotSuggestion(
                start_sec=start,
                end_sec=end,
                spoken_context=text,
                suggested_queries=_queries(terms, text),
                recommended_kind=kind,
                score=score,
                signals=signals,
            )
        )
    selected: list[BrollSlotSuggestion] = []
    for candidate in sorted(
        candidates,
        key=lambda item: (-item.score, item.start_sec),
    ):
        if len(selected) >= max_slots:
            break
        if any(
            _interval_distance(
                candidate.start_sec,
                candidate.end_sec,
                chosen.start_sec,
                chosen.end_sec,
            )
            < min_gap_sec
            for chosen in selected
        ):
            continue
        selected.append(candidate)
    return sorted(selected, key=lambda item: item.start_sec)
