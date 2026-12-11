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
                        "whoosh",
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
                            "whoosh",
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
            "ambient instrumental",
            "electronic instrumental",
            "piano instrumental",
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
                "whoosh",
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
                    "click",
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
                    "chime",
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
                    "whoosh",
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
                            "whoosh",
                            "cut_transition",
                            ["cut"],
                        )
                    )

    # Uniform distribution: one cue per equal bucket across the whole
    # timeline, so late buckets are never starved by dense early anchors.
    valid_anchors = [
        anchor
        for anchor in anchors
        if 0 <= anchor[0] < duration
    ]
    accepted: list[tuple[float, float, str, str, list[str]]] = []
    fallback_queries = ("whoosh", "click", "chime", "bell")
    for bucket in range(max_sfx):
        bucket_start = duration * bucket / max_sfx
        bucket_end = duration * (bucket + 1) / max_sfx
        in_bucket = [
            anchor
            for anchor in valid_anchors
            if bucket_start <= anchor[0] < bucket_end
            or (bucket == max_sfx - 1 and anchor[0] == bucket_end)
        ]
        in_bucket.sort(key=lambda item: (-item[1], item[0]))
        chosen: tuple[float, float, str, str, list[str]] | None = None
        for anchor in in_bucket:
            if accepted and (
                anchor[0] - accepted[-1][0] < min_sfx_gap_sec
            ):
                continue
            chosen = anchor
            break
        if chosen is None:
            midpoint = (bucket_start + bucket_end) / 2.0
            if accepted:
                midpoint = max(
                    midpoint,
                    accepted[-1][0] + min_sfx_gap_sec,
                )
            if midpoint >= bucket_end or midpoint >= duration:
                continue
            chosen = (
                midpoint,
                1.0,
                fallback_queries[bucket % len(fallback_queries)],
                "uniform_distribution",
                ["uniform"],
            )
        accepted.append(chosen)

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
