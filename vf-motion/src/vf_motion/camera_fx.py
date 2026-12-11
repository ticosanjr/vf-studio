"""Camera effects on the main ``V1`` track, synced to spoken content."""

from __future__ import annotations

import math
from collections.abc import Sequence
from typing import Any

from vf_core.contracts import EditedSentence, EditedTranscript, StageManifest
from vf_core.transcript import fold_text

from .models import CameraFxKind, CameraFxSuggestion

PUNCH_IN_INTENSITY = 1.14
ZOOM_IN_END_SCALE = 1.12
DRIFT_PAN_SCALE = 1.06

_TURN_TERMS = {
    "mas",
    "porem",
    "contudo",
    "entretanto",
    "segredo",
    "erro",
    "cuidado",
    "resultado",
    "however",
    "but",
}
_CLOSING_MARKERS = (
    "portanto",
    "conclusao",
    "em resumo",
    "resumindo",
    "por fim",
    "para concluir",
    "finalmente",
)


def _rect_keyframe(
    frame_offset: int,
    *,
    width: int,
    height: int,
    scale: float,
    x_shift: float = 0.0,
    y_shift: float = 0.0,
    rotation: float = 0.0,
) -> dict[str, Any]:
    rect_w = max(2, int(round(width * scale)))
    rect_h = max(2, int(round(height * scale)))
    return {
        "frame_offset": int(frame_offset),
        "x": int(round((width - rect_w) / 2.0 + x_shift)),
        "y": int(round((height - rect_h) / 2.0 + y_shift)),
        "width": rect_w,
        "height": rect_h,
        "opacity": 1.0,
        "rotation": round(float(rotation), 3),
    }


def _dedupe_sorted(keyframes: list[dict[str, Any]]) -> list[dict[str, Any]]:
    by_offset: dict[int, dict[str, Any]] = {}
    for keyframe in keyframes:
        by_offset[int(keyframe["frame_offset"])] = keyframe
    return [by_offset[offset] for offset in sorted(by_offset)]


def build_camera_fx_keyframes(
    effect: CameraFxKind,
    *,
    duration_frames: int,
    width: int,
    height: int,
    intensity: float = PUNCH_IN_INTENSITY,
    fps: int = 30,
) -> list[dict[str, Any]]:
    """Build scale keyframes (offsets relative to the fx window start)."""
    duration = max(1, int(duration_frames))
    last = duration - 1

    def sample(scale_at: Any, count: int = 9) -> list[dict[str, Any]]:
        points: list[dict[str, Any]] = []
        steps = max(2, min(count, duration))
        for step in range(steps):
            offset = (
                last
                if step == steps - 1
                else int(round(step * last / (steps - 1)))
            )
            frac = offset / last if last > 0 else 1.0
            points.append(
                _rect_keyframe(
                    offset,
                    width=width,
                    height=height,
                    scale=float(scale_at(frac)),
                )
            )
        return _dedupe_sorted(points)

    if effect == "zoom_in":
        return sample(lambda frac: 1.0 + (ZOOM_IN_END_SCALE - 1.0) * frac)
    if effect == "zoom_out":
        return sample(lambda frac: ZOOM_IN_END_SCALE - (ZOOM_IN_END_SCALE - 1.0) * frac)
    if effect == "punch_in":
        ramp = max(1, min(duration // 3, int(round(duration * 0.12)) or 1))
        return _dedupe_sorted(
            [
                _rect_keyframe(0, width=width, height=height, scale=1.0),
                _rect_keyframe(
                    min(ramp, last), width=width, height=height, scale=intensity
                ),
                _rect_keyframe(
                    max(0, last - ramp),
                    width=width,
                    height=height,
                    scale=intensity,
                ),
                _rect_keyframe(last, width=width, height=height, scale=1.0),
            ]
        )
    if effect == "punch_out":
        ramp = max(1, min(duration // 3, int(round(duration * 0.12)) or 1))
        return _dedupe_sorted(
            [
                _rect_keyframe(0, width=width, height=height, scale=intensity),
                _rect_keyframe(
                    min(ramp, last), width=width, height=height, scale=1.0
                ),
                _rect_keyframe(last, width=width, height=height, scale=1.0),
            ]
        )
    if effect == "drift_pan":
        rect_w = max(2, int(round(width * DRIFT_PAN_SCALE)))
        slack = max(0, rect_w - width)
        points = []
        steps = max(2, min(9, duration))
        for step in range(steps):
            offset = (
                last
                if step == steps - 1
                else int(round(step * last / (steps - 1)))
            )
            frac = offset / last if last > 0 else 1.0
            points.append(
                _rect_keyframe(
                    offset,
                    width=width,
                    height=height,
                    scale=DRIFT_PAN_SCALE,
                    x_shift=-slack * frac + slack / 2.0,
                )
            )
        return _dedupe_sorted(points)
    if effect == "jump_punch_in":
        return _dedupe_sorted(
            [
                _rect_keyframe(
                    0, width=width, height=height, scale=1.15
                ),
                _rect_keyframe(
                    last, width=width, height=height, scale=1.15
                ),
            ]
        )
    if effect == "snap_zoom_in":
        ramp = max(
            1,
            min(
                duration // 3,
                int(round(0.20 * max(1, int(fps)))),
            ),
        )
        return _dedupe_sorted(
            [
                _rect_keyframe(0, width=width, height=height, scale=1.0),
                _rect_keyframe(
                    min(ramp, last),
                    width=width,
                    height=height,
                    scale=1.14,
                ),
                _rect_keyframe(
                    max(0, last - ramp),
                    width=width,
                    height=height,
                    scale=1.14,
                ),
                _rect_keyframe(last, width=width, height=height, scale=1.0),
            ]
        )
    if effect == "snap_zoom_out":
        ramp = max(
            1,
            min(
                duration // 3,
                int(round(0.25 * max(1, int(fps)))),
            ),
        )
        return _dedupe_sorted(
            [
                _rect_keyframe(
                    0, width=width, height=height, scale=1.18
                ),
                _rect_keyframe(
                    min(ramp, last),
                    width=width,
                    height=height,
                    scale=1.0,
                ),
                _rect_keyframe(last, width=width, height=height, scale=1.0),
            ]
        )
    if effect == "micro_drift":
        steps = max(2, min(7, duration))
        points = []
        for step in range(steps):
            offset = (
                last
                if step == steps - 1
                else int(round(step * last / (steps - 1)))
            )
            frac = offset / last if last > 0 else 1.0
            points.append(
                _rect_keyframe(
                    offset,
                    width=width,
                    height=height,
                    scale=1.04,
                    x_shift=12.0 * math.sin(2 * math.pi * frac),
                    y_shift=8.0 * math.sin(4 * math.pi * frac),
                    rotation=0.3 * math.sin(2 * math.pi * frac + math.pi / 2),
                )
            )
        return _dedupe_sorted(points)
    raise ValueError("unknown_camera_fx_effect")


_fold = fold_text


def _sentence_text(sentence: EditedSentence) -> str:
    return sentence.text.strip() or " ".join(
        word.word for word in sentence.words
    )


def _broll_windows(
    broll_manifest: StageManifest | None,
) -> list[tuple[float, float]]:
    if broll_manifest is None:
        return []
    windows: list[tuple[float, float]] = []
    for asset in broll_manifest.assets:
        if not asset.approved:
            continue
        windows.append((float(asset.start_sec), float(asset.end_sec)))
    return windows


def _intersects_broll(
    start: float,
    end: float,
    windows: Sequence[tuple[float, float]],
) -> bool:
    return any(start < win_end and end > win_start for win_start, win_end in windows)


def _continuous_runs(
    sentences: list[EditedSentence],
) -> list[tuple[float, float]]:
    runs: list[tuple[float, float]] = []
    run_start: float | None = None
    run_end = 0.0
    previous_end: float | None = None
    for sentence in sentences:
        start = float(sentence.edited_start_sec)
        end = float(sentence.edited_end_sec)
        if previous_end is None or start - previous_end > 1.5:
            if run_start is not None:
                runs.append((run_start, run_end))
            run_start = start
        run_end = max(run_end, end)
        previous_end = end
    if run_start is not None:
        runs.append((run_start, run_end))
    return runs


def _snap_to_v1_boundaries(
    suggestions: list[CameraFxSuggestion],
    base_timeline: Any,
) -> list[CameraFxSuggestion]:
    """Snap fx edges to nearest V1 cut within 0.25 s."""
    profile = getattr(base_timeline, "profile", None)
    fps_num = int(getattr(profile, "fps_num", 0) or 0)
    fps_den = int(getattr(profile, "fps_den", 0) or 1)
    if fps_num <= 0 or fps_den <= 0:
        return suggestions
    fps = fps_num / fps_den
    boundaries: set[float] = {0.0}
    for track in getattr(base_timeline, "tracks", []) or []:
        if getattr(track, "kind", "") != "video":
            continue
        for clip in getattr(track, "clips", []) or []:
            start = clip.timeline_in_frame / fps
            boundaries.add(round(float(start), 6))
            boundaries.add(
                round(
                    float(
                        clip.timeline_in_frame
                        + clip.duration_frames
                    )
                    / fps,
                    6,
                )
            )
        break
    if not boundaries:
        return suggestions

    def snap(value: float) -> float:
        nearest = min(boundaries, key=lambda b: abs(b - value))
        return nearest if abs(nearest - value) <= 0.25 else value

    snapped: list[CameraFxSuggestion] = []
    for suggestion in suggestions:
        new_start = snap(float(suggestion.start_sec))
        new_end = snap(float(suggestion.end_sec))
        if new_end <= new_start:
            snapped.append(suggestion)
        else:
            snapped.append(
                suggestion.model_copy(
                    update={
                        "start_sec": round(new_start, 6),
                        "end_sec": round(new_end, 6),
                    }
                )
            )
    return snapped

def suggest_camera_fx(
    transcript: EditedTranscript,
    *,
    broll_manifest: StageManifest | None = None,
    base_timeline: Any = None,
    max_effects: int = 12,
    min_gap_sec: float = 18.0,
) -> list[CameraFxSuggestion]:
    """Suggest V1 camera effects from spoken content, avoiding B-roll."""
    if max_effects <= 0:
        return []
    duration = float(transcript.edited_duration_sec)
    if duration <= 0:
        return []
    sentences = sorted(
        transcript.sentences,
        key=lambda item: item.edited_start_sec,
    )
    if not sentences:
        return []
    broll_windows = _broll_windows(broll_manifest)

    def usable(start: float, end: float) -> bool:
        end = min(end, duration)
        if end - start < 0.5:
            return False
        return not _intersects_broll(start, end, broll_windows)

    candidates: list[tuple[float, float, CameraFxKind, str, float, list[str]]] = []

    def consider(
        start: float,
        end: float,
        effect: CameraFxKind,
        reason: str,
        score: float,
        signals: list[str],
    ) -> None:
        candidates.append(
            (float(start), float(end), effect, reason, score, signals)
        )

    last_index = len(sentences) - 1
    for index, sentence in enumerate(sentences):
        text = _sentence_text(sentence)
        folded = _fold(text)
        tokens = {
            token.strip(".,;:!?()[]{}\"'")
            for token in folded.split()
        }
        start = float(sentence.edited_start_sec)
        end = float(sentence.edited_end_sec)
        is_closing = index == last_index or any(
            marker in folded for marker in _CLOSING_MARKERS
        )
        is_turn = bool(tokens & _TURN_TERMS)
        is_question = "?" in text
        is_metric = any(character.isdigit() for character in text)
        is_hook = start < 30.0
        if is_closing and not is_turn:
            consider(start, end, "zoom_out", "closing", 3.0, ["closing"])
        elif is_turn:
            consider(
                start,
                end,
                "snap_zoom_out",
                "editorial_turn",
                4.0,
                ["turn"],
            )
        elif is_question:
            consider(
                start, end, "jump_punch_in", "question", 5.0, ["question"]
            )
        elif is_metric:
            consider(
                start, end, "jump_punch_in", "metric", 5.0, ["metric"]
            )
        elif is_hook:
            consider(
                start, end, "snap_zoom_in", "hook", 5.0, ["hook"]
            )

    for run_start, run_end in _continuous_runs(sentences):
        if run_end - run_start <= 20.0:
            continue
        consider(
            run_start,
            min(run_end, run_start + 40.0),
            "micro_drift",
            "continuous_speech",
            2.0,
            ["continuous"],
        )

    # Chronological greedy pass: earlier (then higher-score) candidates
    # win; min_gap and B-roll coverage prune the rest.
    candidates.sort(key=lambda item: (item[0], -item[4]))
    suggestions: list[CameraFxSuggestion] = []
    last_start: float | None = None
    for start, end, effect, reason, score, signals in candidates:
        if len(suggestions) >= max_effects:
            break
        end = min(end, duration)
        if not usable(start, end):
            continue
        if last_start is not None and start - last_start < min_gap_sec:
            continue
        suggestions.append(
            CameraFxSuggestion(
                start_sec=float(start),
                end_sec=float(end),
                effect=effect,
                reason=reason,
                score=score,
                signals=signals,
            )
        )
        last_start = float(start)

    suggestions.sort(key=lambda item: item.start_sec)
    selected = suggestions[:max_effects]
    if base_timeline is not None:
        selected = _snap_to_v1_boundaries(selected, base_timeline)
    return selected
