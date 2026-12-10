"""NLE interchange writers for Resolve, Premiere and Kdenlive."""

from __future__ import annotations

import math
import re
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from typing import Literal
from urllib.parse import quote

from .models import SAMPLE_RATE, CutPlan, CutSegment

NleKind = Literal["resolve", "premiere", "kdenlive"]


class NleError(RuntimeError):
    """Raised when an NLE file cannot be written or validated."""


@dataclass(frozen=True)
class NleValidation:
    kind: NleKind
    path: str
    video_clips: int
    audio_clips: int
    quarantine_clips: int
    audio_offset_detected: bool
    ok: bool = True


def _format_fcpxml_time(value: Fraction) -> str:
    if value.denominator == 1:
        return f"{value.numerator}s"
    return f"{value.numerator}/{value.denominator}s"


def fcpxml_frames(frame: int, fps_num: int, fps_den: int) -> str:
    return _format_fcpxml_time(Fraction(frame * fps_den, fps_num))


def fcpxml_samples(sample: int) -> str:
    return _format_fcpxml_time(Fraction(sample, SAMPLE_RATE))


def _parse_time(value: str | None) -> float:
    if not value:
        return 0.0
    text = value.strip()
    if text.endswith("s"):
        text = text[:-1]
    if "/" in text:
        numerator, denominator = text.split("/", 1)
        try:
            return float(numerator) / float(denominator)
        except (ValueError, ZeroDivisionError):
            return 0.0
    try:
        return float(text)
    except ValueError:
        return 0.0


def _timebase(plan: CutPlan) -> int:
    return int(round(plan.media.fps_num / plan.media.fps_den))


def _ntsc(plan: CutPlan) -> str:
    return "TRUE" if plan.media.fps_den != 1 else "FALSE"


def pathurl(path: str | Path) -> str:
    """Build an XMEML pathurl, including Windows drive encoding."""
    text = str(path).replace("\\", "/")
    drive = re.match(r"^([A-Za-z]):/(.*)$", text)
    if drive:
        encoded = quote("/" + drive.group(2), safe="/")
        return f"file://localhost/{drive.group(1)}%3a{encoded}"

    posix = Path(path).resolve().as_posix()
    if not posix.startswith("/"):
        posix = "/" + posix
    return "file://localhost" + quote(posix, safe="/")


def _source_uri(path: str | Path) -> str:
    return Path(path).resolve().as_uri()


def _write_xml(root: ET.Element, output: Path, doctype: str | None = None) -> Path:
    ET.indent(root, space="  ")
    header = '<?xml version="1.0" encoding="UTF-8"?>\n'
    if doctype:
        header += f"<!DOCTYPE {doctype}>\n"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(header + ET.tostring(root, encoding="unicode") + "\n", encoding="utf-8")
    return output


def _segment_video_frames(segment: CutSegment) -> int:
    return segment.source_out_frame - segment.source_in_frame


def _samples_to_frames(sample: int, plan: CutPlan) -> int:
    return int(
        round(
            Fraction(
                sample * plan.media.fps_num,
                SAMPLE_RATE * plan.media.fps_den,
            )
        )
    )


def _append_rate(parent: ET.Element, plan: CutPlan) -> ET.Element:
    rate = ET.SubElement(parent, "rate")
    ET.SubElement(rate, "timebase").text = str(_timebase(plan))
    ET.SubElement(rate, "ntsc").text = _ntsc(plan)
    return rate


def _append_premiere_file(
    parent: ET.Element,
    plan: CutPlan,
    file_id: str,
) -> ET.Element:
    file_element = ET.SubElement(parent, "file", id=file_id)
    ET.SubElement(file_element, "name").text = Path(plan.source_path).name
    ET.SubElement(file_element, "pathurl").text = pathurl(plan.source_path)
    _append_rate(file_element, plan)
    ET.SubElement(file_element, "duration").text = str(plan.media.total_frames)

    media = ET.SubElement(file_element, "media")
    video = ET.SubElement(media, "video")
    video_characteristics = ET.SubElement(video, "samplecharacteristics")
    ET.SubElement(video_characteristics, "width").text = str(plan.media.width)
    ET.SubElement(video_characteristics, "height").text = str(plan.media.height)
    ET.SubElement(video_characteristics, "anamorphic").text = "FALSE"
    ET.SubElement(video_characteristics, "pixelaspectratio").text = "square"
    ET.SubElement(video_characteristics, "fielddominance").text = "none"

    audio = ET.SubElement(media, "audio")
    audio_characteristics = ET.SubElement(audio, "samplecharacteristics")
    ET.SubElement(audio_characteristics, "depth").text = "24"
    ET.SubElement(audio_characteristics, "samplerate").text = "48000"
    ET.SubElement(audio, "channelcount").text = "2"
    return file_element


def _append_link(
    parent: ET.Element,
    reference: str,
    mediatype: Literal["video", "audio"],
    clip_index: int,
) -> None:
    link = ET.SubElement(parent, "link")
    ET.SubElement(link, "linkclipref").text = reference
    ET.SubElement(link, "mediatype").text = mediatype
    ET.SubElement(link, "trackindex").text = "1"
    ET.SubElement(link, "clipindex").text = str(clip_index)
    ET.SubElement(link, "groupindex").text = "1"


def write_resolve(plan: CutPlan, output_path: str | Path) -> Path:
    fps_num = plan.media.fps_num
    fps_den = plan.media.fps_den
    output = Path(output_path)

    root = ET.Element("fcpxml", version="1.10")
    resources = ET.SubElement(root, "resources")
    ET.SubElement(
        resources,
        "format",
        id="r1",
        name=f"FFVideoFormat{plan.media.height}p{_timebase(plan)}",
        frameDuration=f"{fps_den}/{fps_num}s",
        width=str(plan.media.width),
        height=str(plan.media.height),
    )
    asset = ET.SubElement(
        resources,
        "asset",
        id="r2",
        name=Path(plan.source_path).name,
        start="0s",
        duration=fcpxml_frames(plan.media.total_frames, fps_num, fps_den),
        hasVideo="1",
        hasAudio="1",
        format="r1",
        audioSources="1",
        audioChannels=str(max(plan.media.channels, 1)),
        audioRate="48000",
    )
    ET.SubElement(
        asset,
        "media-rep",
        kind="original-media",
        src=_source_uri(plan.source_path),
    )

    library = ET.SubElement(root, "library")
    event = ET.SubElement(library, "event", name="vf-cut")
    project = ET.SubElement(event, "project", name="vf-cut")
    sequence = ET.SubElement(
        project,
        "sequence",
        format="r1",
        duration=fcpxml_frames(
            plan.segments[-1].timeline_out_frame, fps_num, fps_den
        ),
        tcStart="0s",
        tcFormat="NDF",
        audioLayout="stereo",
        audioRate="48k",
    )
    spine = ET.SubElement(sequence, "spine")

    for segment in plan.segments:
        clip = ET.SubElement(
            spine,
            "asset-clip",
            ref="r2",
            name=segment.clip_id,
            lane="0",
            offset=fcpxml_frames(segment.timeline_in_frame, fps_num, fps_den),
            start=fcpxml_frames(segment.source_in_frame, fps_num, fps_den),
            duration=fcpxml_frames(
                _segment_video_frames(segment), fps_num, fps_den
            ),
            audioStart=fcpxml_samples(segment.audio_source_in_sample),
            audioDuration=fcpxml_samples(
                segment.audio_source_out_sample - segment.audio_source_in_sample
            ),
            audioRole="dialogue",
        )

        if segment.fade_in_samples or segment.fade_out_samples:
            volume = ET.SubElement(clip, "adjust-volume", amount="0dB")
            duration = Fraction(
                _segment_video_frames(segment) * fps_den, fps_num
            )
            if segment.fade_in_samples:
                ET.SubElement(
                    volume,
                    "param",
                    name="amount",
                    key="0s",
                    value="-96dB",
                )
                ET.SubElement(
                    volume,
                    "param",
                    name="amount",
                    key=fcpxml_samples(segment.fade_in_samples),
                    value="0dB",
                )
            if segment.fade_out_samples:
                fade_out_start = max(
                    Fraction(0),
                    duration - Fraction(segment.fade_out_samples, SAMPLE_RATE),
                )
                ET.SubElement(
                    volume,
                    "param",
                    name="amount",
                    key=_format_fcpxml_time(fade_out_start),
                    value="0dB",
                )
                ET.SubElement(
                    volume,
                    "param",
                    name="amount",
                    key=_format_fcpxml_time(duration),
                    value="-96dB",
                )

        ET.SubElement(
            clip,
            "marker",
            start="0s",
            duration=f"{fps_den}/{fps_num}s",
            value=segment.clip_id,
        )

    for index, removed in enumerate(plan.removed_segments):
        ET.SubElement(
            spine,
            "asset-clip",
            ref="r2",
            name=f"Quarantine {index:03d}",
            lane="1",
            enabled="0",
            offset="0s",
            start=fcpxml_samples(removed.source_in_sample),
            duration=fcpxml_samples(
                removed.source_out_sample - removed.source_in_sample
            ),
            audioStart=fcpxml_samples(removed.source_in_sample),
            audioDuration=fcpxml_samples(
                removed.source_out_sample - removed.source_in_sample
            ),
        )

    return _write_xml(root, output, "fcpxml")


def write_premiere(plan: CutPlan, output_path: str | Path) -> Path:
    output = Path(output_path)
    root = ET.Element("xmeml", version="4")
    sequence = ET.SubElement(root, "sequence", id="sequence-1")
    ET.SubElement(sequence, "name").text = "vf-cut"
    ET.SubElement(sequence, "duration").text = str(
        plan.segments[-1].timeline_out_frame
    )
    _append_rate(sequence, plan)

    media = ET.SubElement(sequence, "media")
    video = ET.SubElement(media, "video", explodedTracks="true")
    video_format = ET.SubElement(video, "format")
    video_characteristics = ET.SubElement(video_format, "samplecharacteristics")
    ET.SubElement(video_characteristics, "width").text = str(plan.media.width)
    ET.SubElement(video_characteristics, "height").text = str(plan.media.height)
    ET.SubElement(video_characteristics, "pixelaspectratio").text = "square"
    video_track = ET.SubElement(video, "track")

    audio = ET.SubElement(media, "audio", explodedTracks="true")
    audio_format = ET.SubElement(audio, "format")
    audio_characteristics = ET.SubElement(audio_format, "samplecharacteristics")
    ET.SubElement(audio_characteristics, "depth").text = "24"
    ET.SubElement(audio_characteristics, "samplerate").text = "48000"
    audio_track = ET.SubElement(audio, "track")

    for index, segment in enumerate(plan.segments):
        video_duration = segment.timeline_out_frame - segment.timeline_in_frame
        video_clip = ET.SubElement(
            video_track, "clipitem", id=f"video-{index}"
        )
        ET.SubElement(video_clip, "name").text = segment.clip_id
        ET.SubElement(video_clip, "duration").text = str(video_duration)
        _append_rate(video_clip, plan)
        ET.SubElement(video_clip, "start").text = str(
            segment.timeline_in_frame
        )
        ET.SubElement(video_clip, "end").text = str(
            segment.timeline_out_frame
        )
        ET.SubElement(video_clip, "in").text = str(segment.source_in_frame)
        ET.SubElement(video_clip, "out").text = str(segment.source_out_frame)
        _append_premiere_file(
            video_clip, plan, f"file-video-{index}"
        )
        _append_link(video_clip, f"audio-{index}", "audio", index + 1)

        audio_start = _samples_to_frames(
            segment.audio_timeline_in_sample, plan
        )
        audio_end = _samples_to_frames(
            segment.audio_timeline_out_sample, plan
        )
        audio_in = _samples_to_frames(segment.audio_source_in_sample, plan)
        audio_out = _samples_to_frames(segment.audio_source_out_sample, plan)
        if audio_end <= audio_start:
            audio_end = audio_start + 1
        if audio_out <= audio_in:
            audio_out = audio_in + 1

        audio_clip = ET.SubElement(
            audio_track, "clipitem", id=f"audio-{index}"
        )
        ET.SubElement(audio_clip, "name").text = segment.clip_id
        ET.SubElement(audio_clip, "duration").text = str(
            audio_end - audio_start
        )
        _append_rate(audio_clip, plan)
        ET.SubElement(audio_clip, "start").text = str(audio_start)
        ET.SubElement(audio_clip, "end").text = str(audio_end)
        ET.SubElement(audio_clip, "in").text = str(audio_in)
        ET.SubElement(audio_clip, "out").text = str(audio_out)
        _append_premiere_file(
            audio_clip, plan, f"file-audio-{index}"
        )
        source_track = ET.SubElement(audio_clip, "sourcetrack")
        ET.SubElement(source_track, "mediatype").text = "audio"
        ET.SubElement(source_track, "trackindex").text = "1"
        _append_link(audio_clip, f"video-{index}", "video", index + 1)

        if index < len(plan.segments) - 1:
            fade_frames = max(
                1,
                _samples_to_frames(segment.fade_out_samples, plan),
            )
            transition = ET.SubElement(audio_track, "transitionitem")
            ET.SubElement(transition, "name").text = "Cross Fade"
            effect = ET.SubElement(transition, "effect")
            ET.SubElement(effect, "name").text = "Cross Fade"
            ET.SubElement(effect, "effectid").text = "crossfade"
            ET.SubElement(effect, "effectcategory").text = "dissolve"
            ET.SubElement(effect, "effecttype").text = "transition"
            ET.SubElement(effect, "mediatype").text = "audio"
            ET.SubElement(transition, "start").text = str(
                max(0, audio_end - fade_frames)
            )
            ET.SubElement(transition, "end").text = str(
                audio_end + fade_frames
            )

    return _write_xml(root, output, "xmeml")


def _aspect(width: int, height: int) -> tuple[int, int]:
    divisor = math.gcd(width, height)
    return width // divisor, height // divisor


def _append_kdenlive_property(
    parent: ET.Element,
    name: str,
    value: str,
) -> ET.Element:
    prop = ET.SubElement(parent, "property", name=name)
    prop.text = value
    return prop


def write_kdenlive(plan: CutPlan, output_path: str | Path) -> Path:
    output = Path(output_path)
    root = ET.Element(
        "mlt",
        **{
            "LC_NUMERIC": "C",
            "version": "7.22.0",
            "title": "vf-cut",
            "producer": "main_bin",
        },
    )
    aspect_num, aspect_den = _aspect(plan.media.width, plan.media.height)
    ET.SubElement(
        root,
        "profile",
        frame_rate_num=str(plan.media.fps_num),
        frame_rate_den=str(plan.media.fps_den),
        width=str(plan.media.width),
        height=str(plan.media.height),
        progressive="1",
        sample_aspect_num="1",
        sample_aspect_den="1",
        display_aspect_num=str(aspect_num),
        display_aspect_den=str(aspect_den),
        colorspace="709",
        description=f"{plan.media.width}x{plan.media.height} vf-cut",
    )

    chain = ET.SubElement(root, "chain", id="chain0", out=str(plan.media.total_frames - 1))
    _append_kdenlive_property(chain, "resource", Path(plan.source_path).resolve().as_posix())
    _append_kdenlive_property(chain, "mlt_service", "avformat-novalidate")
    _append_kdenlive_property(chain, "audio_index", "1")
    _append_kdenlive_property(chain, "video_index", "0")
    _append_kdenlive_property(chain, "mute_on_pause", "0")
    _append_kdenlive_property(chain, "set.test_audio", "0")
    _append_kdenlive_property(
        chain, "kdenlive:clipname", Path(plan.source_path).name
    )

    video_playlist = ET.SubElement(root, "playlist", id="playlist0")
    for segment in plan.segments:
        ET.SubElement(
            video_playlist,
            "entry",
            producer="chain0",
            **{
                "in": str(segment.source_in_frame),
                "out": str(segment.source_out_frame - 1),
            },
        )

    audio_playlist = ET.SubElement(root, "playlist", id="playlist1")
    for segment in plan.segments:
        audio_in = _samples_to_frames(segment.audio_source_in_sample, plan)
        audio_out = _samples_to_frames(segment.audio_source_out_sample, plan)
        if audio_out <= audio_in:
            audio_out = audio_in + 1
        ET.SubElement(
            audio_playlist,
            "entry",
            producer="chain0",
            **{"in": str(audio_in), "out": str(audio_out - 1)},
        )

    total_frames = plan.segments[-1].timeline_out_frame
    filter_element = ET.SubElement(
        audio_playlist,
        "filter",
        id="filter0",
        **{"in": "0", "out": str(total_frames - 1)},
    )
    _append_kdenlive_property(filter_element, "mlt_service", "volume")
    _append_kdenlive_property(filter_element, "level", "1")
    _append_kdenlive_property(filter_element, "window", "75")

    tractor = ET.SubElement(
        root,
        "tractor",
        id="tractor0",
        **{"in": "0", "out": str(total_frames - 1)},
    )
    _append_kdenlive_property(tractor, "kdenlive:trackheight", "67")
    _append_kdenlive_property(tractor, "kdenlive:timeline_active", "1")
    _append_kdenlive_property(tractor, "kdenlive:collapsed", "0")
    ET.SubElement(tractor, "track", hide="audio", producer="playlist0")
    ET.SubElement(tractor, "track", hide="video", producer="playlist1")

    mix = ET.SubElement(tractor, "transition", id="transition0")
    for name, value in (
        ("a_track", "0"),
        ("b_track", "1"),
        ("mlt_service", "mix"),
        ("always_active", "1"),
        ("sum", "1"),
    ):
        _append_kdenlive_property(mix, name, value)

    blend = ET.SubElement(tractor, "transition", id="transition1")
    for name, value in (
        ("a_track", "0"),
        ("b_track", "1"),
        ("mlt_service", "qtblend"),
        ("always_active", "1"),
    ):
        _append_kdenlive_property(blend, name, value)

    main_bin = ET.SubElement(root, "playlist", id="main_bin")
    _append_kdenlive_property(main_bin, "xml_retain", "1")
    ET.SubElement(
        main_bin,
        "entry",
        producer="chain0",
        **{"in": "0", "out": str(plan.media.total_frames - 1)},
    )

    return _write_xml(root, output)


def _validate_resolve(
    root: ET.Element,
    expected_clips: int,
    expect_audio_offset: bool | None,
) -> tuple[int, int, int, bool]:
    clips = root.findall(".//spine/asset-clip")
    video_clips = [clip for clip in clips if clip.get("lane") in (None, "0")]
    quarantine = [clip for clip in clips if clip.get("lane") == "1"]
    audio_clips = len(video_clips)
    threshold = 0.0 if expect_audio_offset is True else 1e-4
    detected = any(
        clip.get("audioStart") is not None
        and abs(
            _parse_time(clip.get("audioStart")) - _parse_time(clip.get("start"))
        )
        > threshold
        for clip in video_clips
    )
    return len(video_clips), audio_clips, len(quarantine), detected


def _validate_premiere(
    root: ET.Element,
    expected_clips: int,
    expect_audio_offset: bool | None,
) -> tuple[int, int, int, bool]:
    video_items = root.findall(".//video/track/clipitem")
    audio_items = root.findall(".//audio/track/clipitem")
    threshold = 0 if expect_audio_offset is True else 1
    detected = any(
        abs(int(video.findtext("start", "0")) - int(audio.findtext("start", "0")))
        > threshold
        for video, audio in zip(video_items, audio_items, strict=False)
    )
    return len(video_items), len(audio_items), 0, detected


def _validate_kdenlive(
    root: ET.Element,
    expected_clips: int,
    expect_audio_offset: bool | None,
) -> tuple[int, int, int, bool]:
    playlists = {
        playlist.get("id"): playlist for playlist in root.findall("playlist")
    }
    video_playlist = playlists.get("playlist0")
    audio_playlist = playlists.get("playlist1")
    if video_playlist is None or audio_playlist is None:
        raise NleError("Kdenlive file is missing playlist0/playlist1")
    video_entries = video_playlist.findall("entry")
    audio_entries = audio_playlist.findall("entry")
    threshold = 0 if expect_audio_offset is True else 1
    detected = any(
        abs(int(video.get("in", "0")) - int(audio.get("in", "0"))) > threshold
        or abs(int(video.get("out", "0")) - int(audio.get("out", "0"))) > threshold
        for video, audio in zip(video_entries, audio_entries, strict=False)
    )
    return len(video_entries), len(audio_entries), 0, detected


def validate_nle_file(
    path: str | Path,
    kind: NleKind,
    expected_clips: int,
    expect_audio_offset: bool | None = None,
) -> NleValidation:
    file_path = Path(path)
    try:
        root = ET.parse(file_path).getroot()
    except (ET.ParseError, OSError) as exc:
        raise NleError(f"cannot parse NLE file {file_path}: {exc}") from exc

    if kind == "resolve":
        video_clips, audio_clips, quarantine_clips, detected = _validate_resolve(
            root, expected_clips, expect_audio_offset
        )
    elif kind == "premiere":
        video_clips, audio_clips, quarantine_clips, detected = _validate_premiere(
            root, expected_clips, expect_audio_offset
        )
    elif kind == "kdenlive":
        video_clips, audio_clips, quarantine_clips, detected = _validate_kdenlive(
            root, expected_clips, expect_audio_offset
        )
    else:
        raise NleError(f"unknown NLE kind: {kind!r}")

    if video_clips != expected_clips or audio_clips != expected_clips:
        raise NleError(
            f"{kind} clip count mismatch: video {video_clips}, "
            f"audio {audio_clips}, expected {expected_clips}"
        )
    if expect_audio_offset is True and not detected:
        raise NleError(f"{kind} file has no audio offset for a J/L cut")
    if expect_audio_offset is False and detected:
        raise NleError(f"{kind} file unexpectedly has audio offsets")

    return NleValidation(
        kind=kind,
        path=str(file_path.resolve()),
        video_clips=video_clips,
        audio_clips=audio_clips,
        quarantine_clips=quarantine_clips,
        audio_offset_detected=detected,
    )
