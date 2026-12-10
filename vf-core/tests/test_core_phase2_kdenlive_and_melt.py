from __future__ import annotations

import hashlib
import json
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

import numpy as np
import pytest

from vf_core.ffmpeg import find_ffmpeg, run_ffmpeg_safe
from vf_core.kdenlive import (
    KdenliveAsset,
    KdenliveClipItem,
    KdenliveProfile,
    KdenliveProjectSpec,
    KdenliveTrackSpec,
    KdenliveTransformKeyframe,
    KdenliveVolumeKeyframe,
    compile_kdenlive_project,
    compute_kdenlive_file_hash,
    frames_to_mlt_timecode,
    validate_kdenlive_file,
)
from vf_core.melt import find_melt, render_kdenlive_mp4


def _property(element: ET.Element, name: str) -> str:
    prop = element.find(f"property[@name='{name}']")
    return prop.text if prop is not None and prop.text is not None else ""


def _write_bytes(path: Path, size: int = 32) -> Path:
    path.write_bytes(b"x" * size)
    return path


def _ass_file(path: Path, *, start: str = "0:00:03.20") -> Path:
    path.write_text(
        "\n".join(
            [
                "[Script Info]",
                "ScriptType: v4.00+",
                "",
                "[Kdenlive Extradata]",
                "Version: 1.0",
                "",
                "[V4+ Styles]",
                (
                    "Format: Name, Fontname, Fontsize, PrimaryColour, "
                    "SecondaryColour, OutlineColour, BackColour, Bold, "
                    "Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, "
                    "Angle, BorderStyle, Outline, Shadow, Alignment, "
                    "MarginL, MarginR, MarginV, Encoding"
                ),
                (
                    "Style: Default,Arial,48,&H00FFFFFF,&H000000FF,"
                    "&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,2,1,"
                    "2,10,10,20,1"
                ),
                "",
                "[Events]",
                (
                    "Format: Layer, Start, End, Style, Name, MarginL, "
                    "MarginR, MarginV, Effect, Text"
                ),
                f"Dialogue: 0,{start},0:00:03.80,Default,,0,0,0,,"
                "Teste ação rápida",
                "",
            ]
        ),
        encoding="utf-8",
    )
    return path


def _profile(width: int, height: int, fps: int) -> KdenliveProfile:
    return KdenliveProfile(
        width=width,
        height=height,
        fps_num=fps,
        fps_den=1,
        description=f"{width}x{height} test",
        profile_id=f"test_{width}x{height}_{fps}",
    )


def test_frames_to_mlt_timecode_exact() -> None:
    cases = [
        (1, 25, 1, "00:00:00.040"),
        (25, 25, 1, "00:00:01.000"),
        (1, 30, 1, "00:00:00.033"),
        (30, 30, 1, "00:00:01.000"),
        (31, 30, 1, "00:00:01.033"),
        (1, 60, 1, "00:00:00.017"),
        (60, 60, 1, "00:00:01.000"),
        (1, 30000, 1001, "00:00:00.033"),
        (30000, 30000, 1001, "00:16:41.000"),
    ]
    for frame, fps_num, fps_den, expected in cases:
        assert (
            frames_to_mlt_timecode(frame, fps_num, fps_den) == expected
        )
    with pytest.raises(ValueError):
        frames_to_mlt_timecode(-1, 25, 1)
    with pytest.raises(ValueError):
        frames_to_mlt_timecode(1, 0, 1)


def test_compute_kdenlive_file_hash_rules(tmp_path: Path) -> None:
    small = tmp_path / "small.bin"
    small.write_bytes(b"abc")
    assert (
        compute_kdenlive_file_hash(small)
        == hashlib.md5(b"abc").hexdigest()
    )

    big = tmp_path / "big.bin"
    big.write_bytes(b"a" * 2_100_000)
    expected = hashlib.md5(
        big.read_bytes()[:1_000_000]
        + big.read_bytes()[-1_000_000:]
    ).hexdigest()
    assert compute_kdenlive_file_hash(big) == expected

    missing = tmp_path / "missing.bin"
    assert compute_kdenlive_file_hash(missing) == hashlib.md5(
        missing.as_posix().encode("utf-8")
    ).hexdigest()


def _rich_spec(tmp_path: Path) -> tuple[KdenliveProjectSpec, Path]:
    source = _write_bytes(tmp_path / "source.mp4")
    image = _write_bytes(tmp_path / "overlay.png")
    ass = _ass_file(tmp_path / "subtitles.ass")
    profile = _profile(1920, 1080, 60)
    spec = KdenliveProjectSpec(
        profile=profile,
        assets=[
            KdenliveAsset(
                asset_id="source",
                path=str(source),
                kind="video",
                duration_frames=240,
                width=1920,
                height=1080,
                fps_num=60,
                fps_den=1,
            ),
            KdenliveAsset(
                asset_id="overlay",
                path=str(image),
                kind="image",
                duration_frames=30,
                width=1920,
                height=1080,
            ),
        ],
        tracks=[
            KdenliveTrackSpec(
                name="V1",
                kind="video",
                clips=[
                    KdenliveClipItem(
                        asset_id="source",
                        timeline_in_frame=0,
                        source_in_frame=1800,
                        duration_frames=120,
                        av_group_key="group-1",
                        video_fade_in_frames=10,
                        video_fade_out_frames=10,
                        transform_keyframes=[
                            KdenliveTransformKeyframe(
                                frame_offset=0,
                                x=0,
                                y=0,
                                width=1920,
                                height=1080,
                            ),
                            KdenliveTransformKeyframe(
                                frame_offset=60,
                                x=100,
                                y=0,
                                width=1920,
                                height=1080,
                                opacity=0.8,
                            ),
                        ],
                    ),
                    KdenliveClipItem(
                        asset_id="overlay",
                        timeline_in_frame=150,
                        source_in_frame=0,
                        duration_frames=30,
                    ),
                ],
            ),
            KdenliveTrackSpec(
                name="A1",
                kind="audio",
                clips=[
                    KdenliveClipItem(
                        asset_id="source",
                        timeline_in_frame=0,
                        source_in_frame=1800,
                        duration_frames=120,
                        av_group_key="group-1",
                        fade_in_frames=10,
                        fade_out_frames=10,
                        volume_keyframes=[
                            KdenliveVolumeKeyframe(frame_offset=0, db=0.0),
                            KdenliveVolumeKeyframe(frame_offset=60, db=-6.0),
                        ],
                    )
                ],
            ),
        ],
        subtitle_ass_path=str(ass),
    )
    return spec, ass


def test_compile_kdenlive_v11_schema_and_rules(tmp_path: Path) -> None:
    spec, ass = _rich_spec(tmp_path)
    output = tmp_path / "project.kdenlive"
    assert compile_kdenlive_project(spec, output) == output
    assert not list(tmp_path.glob(".*.tmp"))

    root = ET.parse(output).getroot()
    for entry in root.findall(".//entry"):
        assert entry.find("property[@name='kdenlive:id']") is not None
    assert root.get("version") == "7.43.0"
    assert root.get("root") == tmp_path.resolve().as_posix()
    profile = root.find("profile")
    assert profile is not None
    assert profile.get("display_aspect_num") == "16"
    assert profile.get("display_aspect_den") == "9"
    assert profile.get("frame_rate_num") == "60"

    main_bin = root.find("playlist[@id='main_bin']")
    assert main_bin is not None
    assert _property(main_bin, "kdenlive:docproperties.version") == "1.1"
    assert (
        _property(main_bin, "kdenlive:docproperties.kdenliveversion")
        == "26.08.2"
    )
    sequence = next(
        tractor
        for tractor in root.findall("tractor")
        if _property(tractor, "kdenlive:producer_type") == "17"
    )
    sequence_uuid = _property(sequence, "kdenlive:uuid")
    assert sequence_uuid.startswith("{")
    assert (
        _property(main_bin, "kdenlive:docproperties.activetimeline")
        == sequence_uuid
    )
    assert _property(sequence, "kdenlive:maxduration") == "180"
    assert _property(sequence, "kdenlive:duration") == "00:00:03.000"
    assert sequence.get("out") == "00:00:02.983"

    project_tractor = next(
        tractor
        for tractor in root.findall("tractor")
        if _property(tractor, "kdenlive:projectTractor") == "1"
    )
    assert project_tractor.get("id") == "tractor_project"
    assert project_tractor.find("track") is not None

    sequence_tracks = sequence.findall("track")
    assert [track.get("producer") for track in sequence_tracks] == [
        "producer0",
        "tractor1",
        "tractor2",
    ]
    audio_tractor = root.find("tractor[@id='tractor1']")
    video_tractor = root.find("tractor[@id='tractor2']")
    assert audio_tractor is not None
    assert video_tractor is not None
    assert _property(audio_tractor, "kdenlive:audio_track") == "1"
    assert _property(video_tractor, "kdenlive:audio_track") == ""
    assert [
        track.get("hide") for track in audio_tractor.findall("track")
    ] == ["video", "video"]
    assert [
        track.get("hide") for track in video_tractor.findall("track")
    ] == ["audio", "audio"]

    playlist0 = root.find("playlist[@id='playlist0']")
    assert playlist0 is not None
    audio_entry = playlist0.find("entry")
    assert audio_entry is not None
    assert audio_entry.get("producer") == "chain0_t1"
    assert audio_entry.get("in") == "00:00:30.000"
    assert audio_entry.get("out") == "00:00:31.983"
    audio_filter_ids = [
        _property(item, "kdenlive_id")
        for item in audio_entry.findall("filter")
    ]
    assert "fadein" in audio_filter_ids
    assert "fadeout" in audio_filter_ids
    assert "volume" in audio_filter_ids

    playlist2 = root.find("playlist[@id='playlist2']")
    assert playlist2 is not None
    blank = playlist2.find("blank")
    assert blank is not None
    assert blank.get("length") == "00:00:00.500"
    video_entry = playlist2.find("entry")
    assert video_entry is not None
    assert video_entry.get("producer") == "chain0_t2"
    video_filter_ids = [
        _property(item, "kdenlive_id")
        for item in video_entry.findall("filter")
    ]
    assert "fade_from_black" in video_filter_ids
    assert "fade_to_black" in video_filter_ids
    assert "qtblend" in video_filter_ids

    transform = next(
        item
        for item in video_entry.findall("filter")
        if _property(item, "mlt_service") == "qtblend"
    )
    rect = _property(transform, "rect")
    assert "00:00:30.000=" in rect
    assert "00:00:31.000=" in rect
    assert "00:00:00.000=" not in rect

    groups_raw = _property(
        sequence,
        "kdenlive:sequenceproperties.groups",
    )
    groups = json.loads(groups_raw)
    assert groups == [
        {
            "children": [
                {"data": "0:0:-1", "leaf": "clip", "type": "Leaf"},
                {"data": "1:0:-1", "leaf": "clip", "type": "Leaf"},
            ],
            "type": "AVSplit",
        }
    ]

    subtitle_file = Path(ass).resolve().as_posix()
    assert _property(
        sequence,
        "kdenlive:sequenceproperties.subtitlesList",
    ) == json.dumps(
        [{"file": subtitle_file, "id": 0, "name": "Subtitles"}],
        ensure_ascii=False,
    )
    subtitle_filter = next(
        item
        for item in sequence.findall("filter")
        if _property(item, "mlt_service") == "avfilter.subtitles"
    )
    assert _property(subtitle_filter, "av.filename") == subtitle_file
    assert (
        _property(
            root.find("chain[@id='chain0']"),
            "resource",
        )
        == "source.mp4"
    )

    report = validate_kdenlive_file(output)
    assert report == {
        "ok": True,
        "version": "1.1",
        "audio_tracks": 1,
        "video_tracks": 1,
        "audio_clips": 1,
        "video_clips": 2,
        "subtitle_file": subtitle_file,
        "total_frames": 180,
    }


def test_compile_vertical_profile_and_absolute_paths(
    tmp_path: Path,
) -> None:
    source = _write_bytes(tmp_path / "vertical.mp4")
    spec = KdenliveProjectSpec(
        profile=_profile(1080, 1920, 30),
        assets=[
            KdenliveAsset(
                asset_id="source",
                path=str(source),
                kind="video",
                duration_frames=90,
            )
        ],
        tracks=[
            KdenliveTrackSpec(
                name="A1",
                kind="audio",
                clips=[
                    KdenliveClipItem(
                        asset_id="source",
                        timeline_in_frame=0,
                        source_in_frame=0,
                        duration_frames=90,
                    )
                ],
            ),
            KdenliveTrackSpec(
                name="V1",
                kind="video",
                clips=[
                    KdenliveClipItem(
                        asset_id="source",
                        timeline_in_frame=0,
                        source_in_frame=0,
                        duration_frames=90,
                    )
                ],
            ),
        ],
    )
    output = tmp_path / "vertical.kdenlive"
    compile_kdenlive_project(
        spec,
        output,
        use_relative_inside_root=False,
    )
    root = ET.parse(output).getroot()
    profile = root.find("profile")
    assert profile is not None
    assert profile.get("display_aspect_num") == "9"
    assert profile.get("display_aspect_den") == "16"
    chain = root.find("chain[@id='chain0']")
    assert chain is not None
    assert _property(chain, "resource") == source.resolve().as_posix()
    report = validate_kdenlive_file(output)
    assert report["audio_tracks"] == 1
    assert report["video_tracks"] == 1
    assert report["audio_clips"] == 1
    assert report["video_clips"] == 1


def _minimal_spec(tmp_path: Path) -> KdenliveProjectSpec:
    source = _write_bytes(tmp_path / "source.mp4")
    return KdenliveProjectSpec(
        profile=_profile(1280, 720, 30),
        assets=[
            KdenliveAsset(
                asset_id="source",
                path=str(source),
                kind="video",
                duration_frames=120,
            )
        ],
        tracks=[
            KdenliveTrackSpec(
                name="A1",
                kind="audio",
                clips=[
                    KdenliveClipItem(
                        asset_id="source",
                        timeline_in_frame=0,
                        source_in_frame=0,
                        duration_frames=120,
                    )
                ],
            ),
            KdenliveTrackSpec(
                name="V1",
                kind="video",
                clips=[
                    KdenliveClipItem(
                        asset_id="source",
                        timeline_in_frame=0,
                        source_in_frame=0,
                        duration_frames=120,
                    )
                ],
            ),
        ],
    )


def test_track_overlap_and_invalid_subtitles(tmp_path: Path) -> None:
    source = _write_bytes(tmp_path / "source.mp4")
    overlap = KdenliveProjectSpec(
        profile=_profile(1280, 720, 30),
        assets=[
            KdenliveAsset(
                asset_id="source",
                path=str(source),
                kind="video",
                duration_frames=120,
            )
        ],
        tracks=[
            KdenliveTrackSpec(name="A1", kind="audio"),
            KdenliveTrackSpec(
                name="V1",
                kind="video",
                clips=[
                    KdenliveClipItem(
                        asset_id="source",
                        timeline_in_frame=0,
                        source_in_frame=0,
                        duration_frames=60,
                    ),
                    KdenliveClipItem(
                        asset_id="source",
                        timeline_in_frame=30,
                        source_in_frame=60,
                        duration_frames=60,
                    ),
                ],
            ),
        ],
    )
    with pytest.raises(ValueError, match="kdenlive_track_overlap"):
        compile_kdenlive_project(
            overlap,
            tmp_path / "overlap.kdenlive",
        )

    missing_ass = _minimal_spec(tmp_path)
    missing_ass.subtitle_ass_path = str(tmp_path / "missing.ass")
    with pytest.raises(ValueError, match="invalid_subtitle_ass"):
        compile_kdenlive_project(
            missing_ass,
            tmp_path / "missing_ass.kdenlive",
        )

    invalid_ass = tmp_path / "invalid.ass"
    invalid_ass.write_text("[Script Info]\n", encoding="utf-8")
    invalid_spec = _minimal_spec(tmp_path)
    invalid_spec.subtitle_ass_path = str(invalid_ass)
    with pytest.raises(ValueError, match="invalid_subtitle_ass"):
        compile_kdenlive_project(
            invalid_spec,
            tmp_path / "invalid_ass.kdenlive",
        )


def test_validation_fails_closed(tmp_path: Path) -> None:
    output = tmp_path / "valid.kdenlive"
    compile_kdenlive_project(_minimal_spec(tmp_path), output)
    root = ET.parse(output).getroot()
    main_bin = root.find("playlist[@id='main_bin']")
    assert main_bin is not None
    version = main_bin.find(
        "property[@name='kdenlive:docproperties.version']"
    )
    assert version is not None
    version.text = "1.0"
    broken = tmp_path / "broken.kdenlive"
    ET.ElementTree(root).write(broken, encoding="utf-8")
    with pytest.raises(ValueError, match="docversion"):
        validate_kdenlive_file(broken)


def _make_real_mp4(path: Path) -> Path:
    ffmpeg = find_ffmpeg()
    run_ffmpeg_safe(
        [
            ffmpeg,
            "-y",
            "-f",
            "lavfi",
            "-i",
            "color=c=blue:s=1280x720:d=4:r=30",
            "-f",
            "lavfi",
            "-i",
            "sine=frequency=440:sample_rate=48000:duration=4",
            "-shortest",
            "-c:v",
            "libx264",
            "-preset",
            "ultrafast",
            "-pix_fmt",
            "yuv420p",
            "-c:a",
            "aac",
            "-b:a",
            "128k",
            "-ar",
            "48000",
            "-ac",
            "2",
            str(path),
        ],
        timeout=120.0,
        stage="test_melt_base",
    )
    return path


def _make_png(path: Path) -> Path:
    ffmpeg = find_ffmpeg()
    run_ffmpeg_safe(
        [
            ffmpeg,
            "-y",
            "-f",
            "lavfi",
            "-i",
            "color=c=red:s=1280x720",
            "-frames:v",
            "1",
            str(path),
        ],
        timeout=60.0,
        stage="test_melt_png",
    )
    return path


def _extract_rgb(path: Path, seconds: float, tmp_path: Path) -> np.ndarray:
    ffmpeg = find_ffmpeg()
    raw = tmp_path / f"frame-{seconds:.2f}.rgb"
    subprocess.run(
        [
            ffmpeg,
            "-y",
            "-ss",
            str(seconds),
            "-i",
            str(path),
            "-frames:v",
            "1",
            "-f",
            "rawvideo",
            "-pix_fmt",
            "rgb24",
            str(raw),
        ],
        check=True,
        capture_output=True,
        timeout=60,
    )
    data = np.frombuffer(raw.read_bytes(), dtype=np.uint8)
    return data.reshape(720, 1280, 3)


def test_render_real_melt_with_image_and_subtitles(
    tmp_path: Path,
) -> None:
    if find_melt() is None:
        pytest.skip(
            "melt executable not found; set VF_MELT_PATH or install "
            "Kdenlive to run the real render test"
        )
    base = _make_real_mp4(tmp_path / "base.mp4")
    image = _make_png(tmp_path / "red.png")
    ass = _ass_file(tmp_path / "e2e.ass")
    spec = KdenliveProjectSpec(
        profile=_profile(1280, 720, 30),
        assets=[
            KdenliveAsset(
                asset_id="base",
                path=str(base),
                kind="video",
                duration_frames=120,
                width=1280,
                height=720,
                fps_num=30,
                fps_den=1,
            ),
            KdenliveAsset(
                asset_id="image",
                path=str(image),
                kind="image",
                duration_frames=30,
                width=1280,
                height=720,
            ),
        ],
        tracks=[
            KdenliveTrackSpec(
                name="A1",
                kind="audio",
                clips=[
                    KdenliveClipItem(
                        asset_id="base",
                        timeline_in_frame=0,
                        source_in_frame=0,
                        duration_frames=120,
                    )
                ],
            ),
            KdenliveTrackSpec(
                name="V1",
                kind="video",
                clips=[
                    KdenliveClipItem(
                        asset_id="base",
                        timeline_in_frame=0,
                        source_in_frame=0,
                        duration_frames=120,
                    )
                ],
            ),
            KdenliveTrackSpec(
                name="V2",
                kind="video",
                clips=[
                    KdenliveClipItem(
                        asset_id="image",
                        timeline_in_frame=60,
                        source_in_frame=0,
                        duration_frames=30,
                    )
                ],
            ),
        ],
        subtitle_ass_path=str(ass),
    )
    project = tmp_path / "e2e.kdenlive"
    compile_kdenlive_project(spec, project)
    output = tmp_path / "e2e.mp4"
    result = render_kdenlive_mp4(
        project,
        output,
        mode="preview",
    )
    assert Path(result.output_path).is_file()
    assert abs(result.duration_sec - 4.0) <= 0.20

    blue_frame = _extract_rgb(output, 1.5, tmp_path)
    red_frame = _extract_rgb(output, 2.5, tmp_path)
    subtitle_frame = _extract_rgb(output, 3.5, tmp_path)
    red_mask = (
        (red_frame[:, :, 0] > 150)
        & (red_frame[:, :, 1] < 100)
        & (red_frame[:, :, 2] < 100)
    )
    assert float(red_mask.mean()) > 0.5
    assert float(
        (
            (blue_frame[:, :, 0] > 150)
            & (blue_frame[:, :, 1] < 100)
            & (blue_frame[:, :, 2] < 100)
        ).mean()
    ) < 0.1
    changed = (
        np.abs(
            subtitle_frame.astype(np.int16)
            - blue_frame.astype(np.int16)
        )
        .max(axis=2)
        > 20
    )
    assert float(changed.mean()) > 0.002
