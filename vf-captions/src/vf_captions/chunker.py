"""Selective word-range chunking for karaoke captions."""

from __future__ import annotations

from collections.abc import Sequence
from typing import Any

from vf_core.contracts import EditedSentence, EditedTranscript

from .models import CaptionChunk, CaptionRange, CaptionWordTiming
from .presets import CaptionStylePreset, resolve_preset

MIN_WORD_SEC = 0.06
MIN_WORD_CS_SEC = 0.01


def _normalise_ranges(
    ranges: Sequence[CaptionRange | dict[str, Any]],
) -> list[CaptionRange]:
    parsed = [
        item if isinstance(item, CaptionRange) else CaptionRange.model_validate(item)
        for item in ranges
    ]
    ordered = sorted(parsed, key=lambda item: item.start_sec)
    for previous, following in zip(ordered, ordered[1:], strict=False):
        if following.start_sec < previous.end_sec:
            raise ValueError("overlapping_caption_ranges")
    return ordered


def _chosen_range(
    midpoint: float,
    ranges: list[CaptionRange],
) -> CaptionRange | None:
    for item in ranges:
        if item.start_sec <= midpoint <= item.end_sec:
            return item
    return None


def _apply_overrides(
    style: CaptionStylePreset,
    *,
    max_words_per_line: int,
    max_lines: int,
    uppercase: bool | None,
) -> CaptionStylePreset:
    update: dict[str, object] = {}
    if max_words_per_line > 0:
        update["max_words_per_line"] = max_words_per_line
    if max_lines > 0:
        update["max_lines"] = max_lines
    if uppercase is not None:
        update["uppercase"] = uppercase
    return style.model_copy(update=update) if update else style


def _sentence_words(
    sentence: EditedSentence,
) -> list[tuple[str, float, float]]:
    if sentence.words:
        return [
            (
                word.word.strip(),
                word.edited_start_sec,
                word.edited_end_sec,
            )
            for word in sentence.words
            if word.word.strip()
        ]
    text = sentence.text.strip()
    if not text:
        return []
    tokens = text.split()
    total_chars = sum(len(token) for token in tokens) or 1
    start = sentence.edited_start_sec
    end = sentence.edited_end_sec
    duration = max(0.0, end - start)
    result: list[tuple[str, float, float]] = []
    elapsed = 0.0
    for token in tokens:
        share = len(token) / total_chars * duration
        word_start = start + elapsed
        elapsed += share
        result.append((token, word_start, start + elapsed))
    return result


def _selected_words(
    transcript: EditedTranscript,
    ranges: list[CaptionRange],
    *,
    preset: str,
    width: int,
    height: int,
    max_words_per_line: int,
    max_lines: int,
    uppercase: bool | None,
) -> list[tuple[str, float, float, CaptionStylePreset]]:
    selected: list[tuple[str, float, float, CaptionStylePreset]] = []
    for sentence in transcript.sentences:
        for text, start, end in _sentence_words(sentence):
            midpoint = (start + end) / 2.0
            chosen = _chosen_range(midpoint, ranges)
            if chosen is None:
                continue
            style = resolve_preset(
                chosen.preset or preset,
                width,
                height,
            )
            selected.append(
                (
                    text,
                    start,
                    end,
                    _apply_overrides(
                        style,
                        max_words_per_line=max_words_per_line,
                        max_lines=max_lines,
                        uppercase=uppercase,
                    ),
                )
            )
    selected.sort(key=lambda item: item[1])
    return selected


def _normalise_words(
    selected: list[tuple[str, float, float, CaptionStylePreset]],
) -> list[tuple[str, float, float, CaptionStylePreset]]:
    normalised: list[tuple[str, float, float, CaptionStylePreset]] = []
    previous_end = 0.0
    for index, (text, start, end, style) in enumerate(selected):
        start = max(start, previous_end)
        end = max(end, start + MIN_WORD_SEC)
        if index + 1 < len(selected):
            next_start = selected[index + 1][1]
            end = min(end, max(start + MIN_WORD_CS_SEC, next_start))
        if end <= start:
            end = start + MIN_WORD_CS_SEC
        normalised.append((text, start, end, style))
        previous_end = end
    return normalised


def _new_chunk(
    words: list[CaptionWordTiming],
    style: CaptionStylePreset,
) -> CaptionChunk:
    return CaptionChunk(
        words=words,
        start_sec=words[0].start_sec,
        end_sec=words[-1].end_sec,
        preset=style,
    )


def build_caption_chunks(
    transcript: EditedTranscript,
    ranges: Sequence[CaptionRange | dict[str, Any]] = (),
    *,
    preset: str = "auto",
    width: int | None = None,
    height: int | None = None,
    max_words_per_line: int = 0,
    max_lines: int = 0,
    uppercase: bool | None = None,
) -> list[CaptionChunk]:
    """Filter transcript words by ranges and group them into caption chunks."""
    project_width = width or transcript.width
    project_height = height or transcript.height
    parsed_ranges = _normalise_ranges(ranges)
    if not parsed_ranges:
        parsed_ranges = [
            CaptionRange(
                start_sec=0.0,
                end_sec=max(0.01, transcript.edited_duration_sec),
            )
        ]
    selected = _selected_words(
        transcript,
        parsed_ranges,
        preset=preset,
        width=project_width,
        height=project_height,
        max_words_per_line=max_words_per_line,
        max_lines=max_lines,
        uppercase=uppercase,
    )
    normalised = _normalise_words(selected)
    if not normalised:
        return []

    chunks: list[CaptionChunk] = []
    current_words: list[CaptionWordTiming] = []
    current_style: CaptionStylePreset | None = None
    line_index = 0
    line_words = 0
    line_chars = 0

    def flush() -> None:
        nonlocal current_words, current_style, line_index
        nonlocal line_words, line_chars
        if current_words and current_style is not None:
            chunks.append(_new_chunk(current_words, current_style))
        current_words = []
        current_style = None
        line_index = 0
        line_words = 0
        line_chars = 0

    for text, start, end, style in normalised:
        if current_style is not None and style != current_style:
            flush()
        current_style = style
        separator = 1 if line_words > 0 else 0
        line_too_long = (
            line_words > 0
            and line_chars + separator + len(text)
            > style.max_chars_per_line
        )
        if line_words >= style.max_words_per_line or line_too_long:
            if line_index + 1 >= style.max_lines:
                flush()
                current_style = style
            else:
                line_index += 1
                line_words = 0
                line_chars = 0
        current_words.append(
            CaptionWordTiming(
                text=text,
                start_sec=round(start, 6),
                end_sec=round(end, 6),
                line_index=line_index,
            )
        )
        line_words += 1
        line_chars += len(text) + (1 if line_words > 1 else 0)
    flush()
    return chunks
