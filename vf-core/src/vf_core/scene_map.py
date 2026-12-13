"""Per-segment face/screen analysis of the edited timeline."""

from __future__ import annotations

import statistics
from functools import lru_cache
from pathlib import Path
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator

from .contracts import JobState, read_json_model, write_json_atomic
from .envelope import BaseTimeline
from .ffmpeg import CoreMediaError


class SceneSegment(BaseModel):
    model_config = ConfigDict(extra="forbid")

    start_sec: float = Field(ge=0.0)
    end_sec: float = Field(ge=0.0)
    source_start_sec: float = Field(default=0.0, ge=0.0)
    source_end_sec: float = Field(default=0.0, ge=0.0)
    cx: float = 0.5
    cy: float = 0.5
    bw: float = 0.0
    bh: float = 0.0
    has_face: bool = False
    in_corner: bool = False
    is_screen_recording: bool = False
    edge_density: float = 0.0

    @model_validator(mode="after")
    def _check_bounds(self) -> SceneSegment:
        if self.end_sec < self.start_sec:
            raise ValueError("end_sec must be >= start_sec")
        return self


class SceneMap(BaseModel):
    model_config = ConfigDict(extra="forbid")

    schema_version: Literal[1] = 1
    source_video: str = ""
    segments: list[SceneSegment] = Field(default_factory=list)


def _classify_segment(
    *,
    cx: float,
    cy: float,
    bw: float,
    has_face: bool,
    edge_density: float,
) -> tuple[bool, bool]:
    """Return ``(in_corner, is_screen_recording)`` for one segment."""
    in_corner = bool(
        has_face
        and bw < 0.22
        and (cx <= 0.28 or cx >= 0.72)
        and cy <= 0.45
    )
    dense_ui = edge_density >= 0.06 and (not has_face or bw < 0.16)
    return in_corner, bool(in_corner or dense_ui)


def _import_cv2() -> Any:
    try:
        import cv2
    except ImportError as exc:
        raise CoreMediaError(
            "opencv_unavailable: install opencv-python to build scene maps",
            code="opencv_unavailable",
        ) from exc
    return cv2


@lru_cache(maxsize=1)
def _load_face_cascade() -> Any | None:
    """Haar face cascade loaded once (None when unavailable)."""
    cv2 = _import_cv2()
    cascade_path = (
        Path(cv2.data.haarcascades)
        / "haarcascade_frontalface_default.xml"
    )
    cascade = cv2.CascadeClassifier(str(cascade_path))
    if cascade.empty():
        return None
    return cascade


def _detect_face(cv2: Any, frame: Any) -> tuple[float, float, float, float, bool]:
    height, width = frame.shape[:2]
    if width <= 0 or height <= 0:
        return 0.5, 0.5, 0.0, 0.0, False
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    cascade = _load_face_cascade()
    if cascade is None:
        return 0.5, 0.5, 0.0, 0.0, False
    faces = cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)
    if len(faces) == 0:
        return 0.5, 0.5, 0.0, 0.0, False
    x, y, w, h = max(faces, key=lambda box: int(box[2]) * int(box[3]))
    return (
        (float(x) + float(w) / 2.0) / float(width),
        (float(y) + float(h) / 2.0) / float(height),
        float(w) / float(width),
        float(h) / float(height),
        True,
    )


def _edge_density(cv2: Any, frame: Any) -> float:
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 50, 150)
    if edges.size == 0:
        return 0.0
    return float((edges > 0).mean())


def build_scene_map(
    base_timeline: BaseTimeline,
    output_path: Path,
) -> SceneMap:
    """Analyze each edited ``V1`` segment with one light OpenCV pass.

    Samples the source frame at each segment midpoint, detects the
    largest face (Haar cascade) and edge density, and classifies
    screen-recording segments. The capture handle is always
    released. Raises ``CoreMediaError("opencv_unavailable")`` when
    OpenCV is not installed.
    """
    cv2 = _import_cv2()
    profile = base_timeline.profile
    fps = profile.fps_num / max(1, profile.fps_den)
    video_track = next(
        (
            track
            for track in base_timeline.tracks
            if track.name == "V1" and track.kind == "video"
        ),
        next(
            (
                track
                for track in base_timeline.tracks
                if track.kind == "video"
            ),
            None,
        ),
    )
    if video_track is None or not video_track.clips:
        scene_map = SceneMap(source_video=str(base_timeline.source_video))
        write_json_atomic(Path(output_path), scene_map)
        return scene_map
    capture = cv2.VideoCapture(str(base_timeline.source_video))
    segments: list[SceneSegment] = []
    try:
        if not capture.isOpened():
            raise CoreMediaError(
                "scene_map_video_unreadable",
                code="scene_map_video_unreadable",
            )
        ordered = sorted(
            video_track.clips, key=lambda clip: clip.timeline_in_frame
        )
        for clip in ordered:
            edited_start = clip.timeline_in_frame / fps
            source_start = clip.source_in_frame / fps
            duration_sec = clip.duration_frames / fps
            if duration_sec <= 8.0:
                sample_offsets = [max(0, clip.duration_frames // 2)]
            else:
                sample_offsets = []
                rel_sec = 2.25
                while rel_sec < duration_sec:
                    sample_offsets.append(
                        min(
                            clip.duration_frames - 1,
                            int(round(rel_sec * fps)),
                        )
                    )
                    rel_sec += 4.5
            samples: list[dict[str, float]] = []
            for offset in sample_offsets:
                capture.set(
                    cv2.CAP_PROP_POS_FRAMES,
                    int(clip.source_in_frame + offset),
                )
                ok, frame = capture.read()
                if not ok or frame is None:
                    cx_i, cy_i, bw_i, bh_i, face_i = (
                        0.5,
                        0.5,
                        0.0,
                        0.0,
                        False,
                    )
                    density_i = 0.0
                else:
                    cx_i, cy_i, bw_i, bh_i, face_i = _detect_face(
                        cv2, frame
                    )
                    density_i = _edge_density(cv2, frame)
                corner_i, screen_i = _classify_segment(
                    cx=cx_i,
                    cy=cy_i,
                    bw=bw_i,
                    has_face=face_i,
                    edge_density=density_i,
                )
                samples.append(
                    {
                        "rel_sec": offset / fps,
                        "cx": float(cx_i),
                        "cy": float(cy_i),
                        "bw": float(bw_i),
                        "bh": float(bh_i),
                        "has_face": 1.0 if face_i else 0.0,
                        "in_corner": 1.0 if corner_i else 0.0,
                        "is_screen": 1.0 if screen_i else 0.0,
                        "density": float(density_i),
                    }
                )
            # Group consecutive samples by screen-recording flag;
            # group bounds sit at midpoints between sample instants.
            groups: list[list[dict[str, float]]] = []
            for sample in samples:
                if (
                    groups
                    and groups[-1][-1]["is_screen"]
                    == sample["is_screen"]
                ):
                    groups[-1].append(sample)
                else:
                    groups.append([sample])
            boundaries = [0.0]
            for left, right in zip(groups, groups[1:], strict=False):
                boundaries.append(
                    (
                        left[-1]["rel_sec"] + right[0]["rel_sec"]
                    )
                    / 2.0
                )
            boundaries.append(duration_sec)
            for group_index, group in enumerate(groups):
                rel_start = boundaries[group_index]
                rel_end = boundaries[group_index + 1]
                face_samples = [
                    item for item in group if item["has_face"]
                ]
                if face_samples:
                    cx_g = statistics.median(
                        item["cx"] for item in face_samples
                    )
                    cy_g = statistics.median(
                        item["cy"] for item in face_samples
                    )
                    bw_g = statistics.median(
                        item["bw"] for item in face_samples
                    )
                    bh_g = statistics.median(
                        item["bh"] for item in face_samples
                    )
                else:
                    cx_g, cy_g, bw_g, bh_g = 0.5, 0.5, 0.0, 0.0
                segments.append(
                    SceneSegment(
                        start_sec=round(
                            float(edited_start + rel_start), 6
                        ),
                        end_sec=round(
                            float(edited_start + rel_end), 6
                        ),
                        source_start_sec=round(
                            float(source_start + rel_start), 6
                        ),
                        source_end_sec=round(
                            float(source_start + rel_end), 6
                        ),
                        cx=round(float(cx_g), 6),
                        cy=round(float(cy_g), 6),
                        bw=round(float(bw_g), 6),
                        bh=round(float(bh_g), 6),
                        has_face=bool(face_samples),
                        in_corner=any(
                            item["in_corner"] for item in group
                        ),
                        is_screen_recording=bool(
                            group[0]["is_screen"]
                        ),
                        edge_density=round(
                            float(
                                statistics.median(
                                    item["density"] for item in group
                                )
                            ),
                            6,
                        ),
                    )
                )
    finally:
        capture.release()
    scene_map = SceneMap(
        source_video=str(base_timeline.source_video),
        segments=segments,
    )
    write_json_atomic(Path(output_path), scene_map)
    return scene_map


def load_scene_map(
    source: JobState | Path | str,
) -> SceneMap | None:
    """Load a scene map from a job or direct path; ``None`` if absent."""
    if isinstance(source, JobState):
        if not source.scene_map_path:
            return None
        target = Path(source.scene_map_path).expanduser()
        if not target.is_absolute():
            target = Path(source.project_dir).expanduser() / target
        if not target.is_file():
            return None
        return read_json_model(target, SceneMap)
    path = Path(source).expanduser()
    if not path.is_file():
        return None
    import json as _json

    try:
        payload = _json.loads(path.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError):
        return None
    if isinstance(payload, dict) and (
        "job_id" in payload or "scene_map_path" in payload
    ):
        try:
            job = JobState.model_validate(payload)
        except Exception:  # noqa: BLE001 - sniffing only
            return None
        return load_scene_map(job)
    try:
        return SceneMap.model_validate(payload)
    except Exception:  # noqa: BLE001 - sniffing only
        return None
