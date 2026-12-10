from __future__ import annotations

import ast
from collections.abc import Callable
from pathlib import Path

import numpy as np

from vf_cut import models, planner, recut


def _complement(
    intervals: list[tuple[int, int]], total: int
) -> list[tuple[int, int]]:
    merged: list[tuple[int, int]] = []
    for start, end in sorted(intervals):
        if end <= start:
            continue
        if merged and start <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], end))
        else:
            merged.append((start, end))
    removed: list[tuple[int, int]] = []
    cursor = 0
    for start, end in merged:
        if start > cursor:
            removed.append((cursor, start))
        cursor = max(cursor, end)
    if cursor < total:
        removed.append((cursor, total))
    return removed


def _flat(ranges: list[tuple[int, int]]) -> list[int]:
    return [value for pair in ranges for value in pair]


def _media(duration: float = 10.0, fps: int = 30) -> models.MediaInfo:
    return models.MediaInfo(
        path="/tmp/source.mp4",
        duration_sec=duration,
        width=320,
        height=180,
        fps_num=fps,
        fps_den=1,
        sample_rate=48000,
        channels=2,
        total_frames=int(round(duration * fps)),
        has_audio=True,
    )


def _clip(clip_id: int, start: float, end: float) -> models.AtomicClip:
    return models.AtomicClip(
        clip_id=clip_id,
        text=f"clip {clip_id}",
        start_sample=models.seconds_to_samples(start),
        end_sample=models.seconds_to_samples(end),
    )


def test_manual_silence_is_exact_complement(
    make_cut_plan: Callable[..., models.CutPlan],
) -> None:
    plan = make_cut_plan()

    ranges = recut._source_removed_ranges(plan)
    assert ranges == [
        (0, 50),
        (150, 200),
        (300, 350),
        (450, 500),
        (600, 700),
    ]
    assert recut._flat_manual_silence(ranges) == [
        0,
        50,
        150,
        200,
        300,
        350,
        450,
        500,
        600,
        700,
    ]

    kept_frames = sum(
        segment.source_out_frame - segment.source_in_frame
        for segment in plan.segments
    )
    removed_frames = sum(end - start for start, end in ranges)
    assert kept_frames + removed_frames == plan.media.total_frames


def test_video_without_cuts_has_empty_manual_silence(
    make_cut_plan: Callable[..., models.CutPlan],
) -> None:
    plan = make_cut_plan(kept_ranges=((0, 700),))

    assert recut._source_removed_ranges(plan) == []


def test_j_cut_uses_source_frames_not_timeline_frames() -> None:
    media = _media()
    plan = planner.build_plan(
        media=media,
        clips=[
            _clip(1, 1.0, 2.0),
            _clip(2, 4.0, 5.0),
            _clip(3, 7.0, 8.0),
        ],
        rms_db_10ms=np.full(int(media.duration_sec * 100), -60.0),
        cut_mode="j_cut",
        cut_offset_ms=120,
        pad_before_ms=150,
        pad_after_ms=150,
        min_silence_ms=100,
        max_pause_ms=400,
    )
    assert plan.cut_mode == "j_cut"
    assert plan.stats.applied_offsets_count >= 1

    source_ranges = _complement(
        [
            (segment.source_in_frame, segment.source_out_frame)
            for segment in plan.segments
        ],
        media.total_frames,
    )
    timeline_ranges = _complement(
        [
            (segment.timeline_in_frame, segment.timeline_out_frame)
            for segment in plan.segments
        ],
        plan.segments[-1].timeline_out_frame,
    )

    payload = recut._build_recut_payload(
        plan, source_path=Path(plan.source_path)
    )
    manual_silence = payload["timeline"]["tracks"][1]["clips"][0]["segments"][
        "manualSilence"
    ]
    audio_frames = recut._audio_frames(
        plan, recut._audio_samples(plan)
    )
    expected_source = _flat(
        recut._clamp_ranges(source_ranges, audio_frames)
    )

    assert manual_silence == expected_source
    assert manual_silence != _flat(timeline_ranges)


def test_payload_matches_recut_contract(
    make_cut_plan: Callable[..., models.CutPlan],
) -> None:
    plan = make_cut_plan()
    payload = recut._build_recut_payload(plan)

    assert list(payload) == ["timeline", "playhead", "silenceSettings", "sections"]
    timeline = payload["timeline"]
    asset = str(Path(plan.source_path).resolve())
    assert timeline["assets"] == {"1": asset}
    assert timeline["frameRate"] == {
        "value": {"den": 1, "ntsc": None, "num": 60},
        "isTemporary": False,
    }
    assert timeline["sampleRate"] == {"value": 48000, "isTemporary": False}
    assert timeline["audioChannels"] == {"value": 2, "isTemporary": False}
    assert timeline["videoDimensions"] == {
        "width": 1920,
        "height": 1080,
        "isTemporary": False,
    }

    video_track, audio_track = timeline["tracks"]
    assert video_track["id"] == 0
    assert video_track["media"] == "VIDEO"
    assert video_track["y"] == 0
    assert audio_track["id"] == 1
    assert audio_track["media"] == "AUDIO"
    assert audio_track["y"] == 69

    video_clip = video_track["clips"][0]
    audio_clip = audio_track["clips"][0]
    assert video_clip["segments"] is None
    assert video_clip["label"] == "source video.mp4"
    assert video_clip["stream"]["assetPath"] == asset
    assert audio_clip["stream"]["assetPath"] == asset
    assert audio_clip["segments"]["manualSilence"] == [
        0,
        50,
        150,
        200,
        300,
        350,
        450,
        500,
        600,
        700,
    ]
    assert audio_clip["segments"]["manualAudible"] == []
    assert audio_clip["segments"]["mods"] == []

    video_stream = video_clip["stream"]
    assert video_stream["framerate"] == {"den": 1, "ntsc": None, "num": 60}
    assert video_stream["timeBase"] == {"den": 60, "num": 1}
    assert video_stream["duration"] == {"tbNum": 1, "tbDen": 60, "value": 700}
    assert video_stream["nbFrames"] == 700
    assert isinstance(video_stream["bitRate"], int)
    assert video_stream["bitRate"] > 0
    assert isinstance(video_stream["bitRatePerPixel"], float)
    assert video_stream["bitRatePerPixel"] > 0
    assert video_stream["index"] == 0

    audio_stream = audio_clip["stream"]
    assert audio_stream["timeBase"] == {"den": 48000, "num": 1}
    assert audio_stream["duration"] == {
        "tbNum": 1,
        "tbDen": 48000,
        "value": 560000,
    }
    assert audio_stream["nbFrames"] == max(1, 560000 // 1024)
    assert audio_stream["sampleRate"] == 48000
    assert audio_stream["audioChannels"] == 2

    assert payload["silenceSettings"] == {
        "threshold": 0.0001,
        "autoThreshold": False,
        "minDuration": 10.0,
        "paddingLeft": 0.0,
        "paddingRight": 0.0,
        "minAudible": 0,
        "skipSilence": True,
        "intensity": 2,
        "allOptionsOpen": False,
    }
    assert payload["playhead"] == {"fr": 0}
    assert payload["sections"] == {
        "sections": [],
        "sectionData": [],
        "secondsBetweenSections": 5,
    }


def test_asset_name_supports_spaces_and_accents(
    make_cut_plan: Callable[..., models.CutPlan],
) -> None:
    plan = make_cut_plan(source_name="vídeo com acento.mp4")
    payload = recut._build_recut_payload(plan)
    asset = str(Path(plan.source_path).resolve())

    assert payload["timeline"]["assets"] == {"1": asset}
    assert (
        payload["timeline"]["tracks"][0]["clips"][0]["stream"]["assetPath"]
        == asset
    )


def test_audio_duration_clamps_manual_silence(
    make_cut_plan: Callable[..., models.CutPlan],
) -> None:
    plan = make_cut_plan()
    media = plan.media.model_copy(
        update={
            "total_frames": 152289,
            "audio_duration_samples": 121830384,
            "audio_nb_frames": 70906,
        }
    )
    plan = plan.model_copy(update={"media": media})

    payload = recut._build_recut_payload(plan)
    audio_clip = payload["timeline"]["tracks"][1]["clips"][0]
    segments = audio_clip["segments"]

    assert audio_clip["duration"]["fr"] == 152288
    assert segments["duration"] == 152288
    assert max(segments["manualSilence"]) <= 152288
    assert segments["manualSilence"][-2:] == [600, 152288]
    assert audio_clip["stream"]["duration"]["value"] == 121830384
    assert audio_clip["stream"]["nbFrames"] == 70906


def test_nonstandard_stream_indexes_keep_stream_id(
    make_cut_plan: Callable[..., models.CutPlan],
) -> None:
    plan = make_cut_plan()
    media = plan.media.model_copy(
        update={"video_stream_index": 0, "audio_stream_index": 2}
    )
    plan = plan.model_copy(update={"media": media})

    payload = recut._build_recut_payload(plan)
    video_clip = payload["timeline"]["tracks"][0]["clips"][0]
    audio_clip = payload["timeline"]["tracks"][1]["clips"][0]

    assert video_clip["stream"]["index"] == 0
    assert audio_clip["stream"]["index"] == 2
    assert audio_clip["segments"]["streamId"] == audio_clip["stream"]["id"]


def test_save_hash_is_stable_and_short() -> None:
    first = recut._compute_save_hash('{"a": 1}')
    assert first == recut._compute_save_hash('{"a": 1}')
    assert first != recut._compute_save_hash('{"a": 2}')
    assert len(first) == 16
    int(first, 16)


def test_recut_module_imports_are_isolated() -> None:
    module_path = Path(recut.__file__)
    tree = ast.parse(module_path.read_text(encoding="utf-8"))
    imported: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imported.update(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            imported.add(node.module)

    forbidden = {
        "vf_cut.asr",
        "vf_cut.media",
        "vf_cut.planner",
        "vf_cut.pass2",
        "vf_cut.render",
        "vf_cut.nle",
        "vf_cut.mcp_server",
    }
    assert not imported & forbidden
    assert "vf_cut.models" in imported

    allowed_roots = {
        "__future__",
        "datetime",
        "json",
        "math",
        "os",
        "pathlib",
        "sqlite3",
        "struct",
        "tempfile",
        "typing",
        "vf_cut",
    }
    assert {name.split(".")[0] for name in imported} <= allowed_roots
