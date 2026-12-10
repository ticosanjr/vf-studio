"""Deterministic music-bed and SFX cue suggestion from timeline signals."""

from __future__ import annotations

import json
import re
from pathlib import Path

from vf_core.contracts import EditedSentence, EditedTranscript, StageManifest
from vf_core.envelope import BaseTimeline

from .models import AudioCueSuggestion

_NUMBER_RE = re.compile(r"\d")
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


def _sentence_text(sentence: EditedSentence) -> str:
    return sentence.text.strip() or " ".join(
        word.word for word in sentence.words
    )


def _captions_plan_anchors(
    captions_plan_path: Path | None,
) -> list[tuple[float, float, str, str, list[str]]]:
    if captions_plan_path is None:
        return []
    try:
        payload = json.loads(
            Path(captions_plan_path).read_text(encoding="utf-8-sig")
        )
    except (OSError, ValueError):
        return []
    if not isinstance(payload, dict):
        return []
    anchors: list[tuple[float, float, str, str, list[str]]] = []
    moments = payload.get("selected_moments")
    if isinstance(moments, list):
        for moment in moments:
            if not isinstance(moment, dict) or not moment.get("is_hook"):
                continue
            try:
                start = float(moment.get("start_sec", -1.0))
            except (TypeError, ValueError):
                continue
            if start >= 0:
                anchors.append(
                    (
                        start,
                        5.0,
                        "whoosh soft",
                        "captions_hook",
                        ["hook", "captions"],
                    )
                )
    if not anchors:
        chunks = payload.get("chunks")
        if isinstance(chunks, list) and chunks:
            first = chunks[0]
            if isinstance(first, dict):
                try:
                    start = float(first.get("start_sec", -1.0))
                except (TypeError, ValueError):
                    start = -1.0
                if start >= 0:
                    anchors.append(
                        (
                            start,
                            3.0,
                            "whoosh soft",
                            "captions_start",
                            ["captions"],
                        )
                    )
    return anchors


def suggest_audio_cues(
    transcript: EditedTranscript,
    *,
    base_timeline: BaseTimeline | None = None,
    broll_manifest: StageManifest | None = None,
    captions_plan_path: Path | None = None,
    max_sfx: int = 10,
    min_sfx_gap_sec: float = 6.0,
) -> list[AudioCueSuggestion]:
    """Suggest one music bed plus spaced SFX cues from timeline signals."""
    if min_sfx_gap_sec < 0:
        raise ValueError("invalid_min_gap")
    duration = float(transcript.edited_duration_sec)
    if duration <= 0:
        return []
    music = AudioCueSuggestion(
        start_sec=0.0,
        end_sec=duration,
        kind="music",
        suggested_queries=[
            "corporate ambient tech",
            "subtle lo-fi background",
        ],
        reason="background_bed",
        score=10.0,
        signals=["background_music"],
    )
    if max_sfx <= 0:
        return [music]

    anchors: list[tuple[float, float, str, str, list[str]]] = []
    sentences = sorted(
        transcript.sentences,
        key=lambda item: item.edited_start_sec,
    )
    if sentences:
        anchors.append(
            (
                sentences[0].edited_start_sec,
                5.0,
                "whoosh soft",
                "hook_start",
                ["hook"],
            )
        )
    for sentence in sentences:
        text = _sentence_text(sentence)
        start = float(sentence.edited_start_sec)
        if _NUMBER_RE.search(text):
            anchors.append(
                (
                    start,
                    3.0,
                    "pop click subtle",
                    "metric_moment",
                    ["metric"],
                )
            )
        tokens = {
            token.casefold().strip(".,;:!?()[]{}\"'")
            for token in text.split()
        }
        if tokens.intersection(_EDITORIAL_TERMS) or "?" in text or "!" in text:
            anchors.append(
                (
                    start,
                    3.0,
                    "riser short",
                    "editorial_turn",
                    ["editorial_turn"],
                )
            )
    if broll_manifest is not None:
        for asset in broll_manifest.assets:
            anchors.append(
                (
                    float(asset.start_sec),
                    4.0,
                    "whoosh soft",
                    "broll_transition",
                    ["broll"],
                )
            )
    anchors.extend(_captions_plan_anchors(captions_plan_path))
    if base_timeline is not None:
        video_track = next(
            (
                track
                for track in base_timeline.tracks
                if track.kind == "video"
            ),
            None,
        )
        if video_track is not None:
            fps_num = base_timeline.profile.fps_num
            fps_den = base_timeline.profile.fps_den
            for clip in sorted(
                video_track.clips,
                key=lambda item: item.timeline_in_frame,
            ):
                moment = clip.timeline_in_frame * fps_den / fps_num
                if moment > 0:
                    anchors.append(
                        (
                            float(moment),
                            2.0,
                            "whoosh soft",
                            "cut_transition",
                            ["cut"],
                        )
                    )

    accepted: list[tuple[float, float, str, str, list[str]]] = []
    for anchor in sorted(anchors, key=lambda item: (-item[1], item[0])):
        start = anchor[0]
        if start < 0 or start >= duration:
            continue
        if len(accepted) >= max_sfx:
            break
        if any(
            abs(start - chosen[0]) < min_sfx_gap_sec
            for chosen in accepted
        ):
            continue
        accepted.append(anchor)

    sfx_cues = [
        AudioCueSuggestion(
            start_sec=start,
            end_sec=min(duration, start + 1.5),
            kind="sfx",
            suggested_queries=[query],
            reason=reason,
            score=score,
            signals=signals,
        )
        for start, score, query, reason, signals in sorted(
            accepted,
            key=lambda item: item[0],
        )
    ]
    return [music, *sfx_cues]
