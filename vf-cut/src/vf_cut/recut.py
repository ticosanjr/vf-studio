"""Recut project export and validation helpers.

The module is intentionally isolated from the decupagem pipeline and imports
only the standard library plus CutPlan.
"""

from __future__ import annotations

import json
import math
import os
import sqlite3
import struct
import tempfile
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from vf_cut.models import CutPlan

_SCHEMA_SQL = """
CREATE TABLE saves (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  json_data TEXT NOT NULL,
  version INTEGER NOT NULL,
  is_autosave BOOLEAN NOT NULL DEFAULT FALSE,
  hash TEXT NOT NULL,
  created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX idx_hash ON saves(hash);
CREATE INDEX idx_autosave ON saves(is_autosave);
CREATE INDEX idx_created_at ON saves(created_at);
"""

_SCHEMA_COLUMNS = [
    "id",
    "json_data",
    "version",
    "is_autosave",
    "hash",
    "created_at",
]
_SCHEMA_INDEXES = {"idx_hash", "idx_autosave", "idx_created_at"}


class RecutError(ValueError):
    """Raised when a .recutproj cannot be exported or validated."""

    def __init__(
        self,
        message: str,
        *,
        code: str = "recut_error",
        fix_hint: str = "",
        details: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(message)
        self.code = code
        self.fix_hint = fix_hint
        self.details = details or {}


_SIPHASH_MASK = 0xFFFFFFFFFFFFFFFF
_SIPHASH_V0 = 0x736F6D6570736575
_SIPHASH_V1 = 0x646F72616E646F6D
_SIPHASH_V2 = 0x6C7967656E657261
_SIPHASH_V3 = 0x7465646279746573


def _rotl64(value: int, bits: int) -> int:
    return ((value << bits) | (value >> (64 - bits))) & _SIPHASH_MASK


def _sipround(
    v0: int, v1: int, v2: int, v3: int
) -> tuple[int, int, int, int]:
    v0 = (v0 + v1) & _SIPHASH_MASK
    v1 = _rotl64(v1, 13)
    v1 ^= v0
    v0 = _rotl64(v0, 32)
    v2 = (v2 + v3) & _SIPHASH_MASK
    v3 = _rotl64(v3, 16)
    v3 ^= v2
    v0 = (v0 + v3) & _SIPHASH_MASK
    v3 = _rotl64(v3, 21)
    v3 ^= v0
    v2 = (v2 + v1) & _SIPHASH_MASK
    v1 = _rotl64(v1, 17)
    v1 ^= v2
    v2 = _rotl64(v2, 32)
    return v0, v1, v2, v3


def _siphash13(data: bytes, k0: int = 0, k1: int = 0) -> int:
    """SipHash-1-3 with one compression round and three final rounds."""
    v0 = k0 ^ _SIPHASH_V0
    v1 = k1 ^ _SIPHASH_V1
    v2 = k0 ^ _SIPHASH_V2
    v3 = k1 ^ _SIPHASH_V3

    full = len(data) // 8 * 8
    for index in range(0, full, 8):
        block = int.from_bytes(data[index : index + 8], "little")
        v3 ^= block
        v0, v1, v2, v3 = _sipround(v0, v1, v2, v3)
        v0 ^= block

    tail = (len(data) & 0xFF) << 56
    for index, byte in enumerate(data[full:]):
        tail |= byte << (8 * index)
    v3 ^= tail
    v0, v1, v2, v3 = _sipround(v0, v1, v2, v3)
    v0 ^= tail

    v2 ^= 0xFF
    for _ in range(3):
        v0, v1, v2, v3 = _sipround(v0, v1, v2, v3)
    return (v0 ^ v1 ^ v2 ^ v3) & _SIPHASH_MASK


def _xor32(value: int) -> int:
    return (
        (value & 0xFFFFFFFF) ^ ((value >> 32) & 0xFFFFFFFF)
    ) & 0xFFFFFFFF


def _recut_asset_id(abs_path: str) -> int:
    return _xor32(_siphash13(abs_path.encode("utf-8") + b"\xff"))


def _recut_stream_id(asset_id: int, stream_index: int) -> int:
    return _xor32(
        _siphash13(struct.pack("<QQ", asset_id, stream_index))
    )


def _resolve_absolute_source_path(
    plan: CutPlan,
    target_path: Path | None = None,
    source_path_override: Path | None = None,
) -> Path:
    """Resolve the original video to an absolute native path."""
    raw = (
        source_path_override
        if source_path_override is not None
        else Path(plan.source_path)
    )
    candidate = Path(raw).expanduser()
    if candidate.is_absolute():
        if candidate.is_file():
            return candidate.resolve()
        raise RecutError(
            f"source video not found: {candidate}",
            code="recut_source_missing",
            fix_hint="Confirme o caminho original do vídeo antes de exportar.",
        )

    bases: list[Path] = []
    if target_path is not None:
        target = Path(target_path).expanduser()
        bases.extend((target.parent, target.parent.parent))
    bases.append(Path.cwd())
    for base in bases:
        resolved = (base / candidate).resolve()
        if resolved.is_file():
            return resolved
    raise RecutError(
        f"relative source path could not be resolved: {candidate}",
        code="recut_relative_source_path",
        fix_hint=(
            "Use um cut_plan.json com source_path absoluto ou passe "
            "source_path_override."
        ),
        details={"source_path": str(candidate)},
    )


def _video_bit_rate(plan: CutPlan, source: Path) -> int:
    if plan.media.bit_rate > 0:
        return int(plan.media.bit_rate)
    if plan.media.duration_sec > 0:
        try:
            size = source.stat().st_size
        except OSError:
            size = 0
        value = int(size * 8 / plan.media.duration_sec)
        if value > 0:
            return value
    return 6_000_000


def _audio_samples(plan: CutPlan) -> int:
    if plan.media.audio_duration_samples > 0:
        return int(plan.media.audio_duration_samples)
    return int(
        round(
            plan.media.total_frames
            * plan.media.fps_den
            / plan.media.fps_num
            * plan.media.sample_rate
        )
    )


def _audio_frames(plan: CutPlan, audio_samples: int) -> int:
    frames = math.ceil(
        audio_samples
        * plan.media.fps_num
        / (plan.media.sample_rate * plan.media.fps_den)
    )
    return min(plan.media.total_frames, max(1, frames))


def _clamp_ranges(
    ranges: list[tuple[int, int]],
    audio_frames: int,
) -> list[tuple[int, int]]:
    clamped: list[tuple[int, int]] = []
    for start, end in ranges:
        start = max(0, min(start, audio_frames))
        end = max(0, min(end, audio_frames))
        if start < end:
            clamped.append((start, end))
    return clamped


def _merge_ranges(ranges: list[tuple[int, int]]) -> list[tuple[int, int]]:
    """Sort, clamp-empty and merge overlapping or adjacent ranges."""
    merged: list[tuple[int, int]] = []
    for start, end in sorted(ranges):
        if end <= start:
            continue
        if merged and start <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], end))
        else:
            merged.append((start, end))
    return merged


def _source_removed_ranges(plan: CutPlan) -> list[tuple[int, int]]:
    """Return removed source-frame ranges as the complement of kept segments."""
    total_frames = plan.media.total_frames
    if total_frames <= 0:
        return []

    kept: list[tuple[int, int]] = []
    for segment in plan.segments:
        start = max(0, min(segment.source_in_frame, total_frames))
        end = max(0, min(segment.source_out_frame, total_frames))
        if end > start:
            kept.append((start, end))
    kept = _merge_ranges(kept)

    removed: list[tuple[int, int]] = []
    cursor = 0
    for start, end in kept:
        if start > cursor:
            removed.append((cursor, start))
        cursor = max(cursor, end)
    if cursor < total_frames:
        removed.append((cursor, total_frames))
    return removed


def _flat_manual_silence(ranges: list[tuple[int, int]]) -> list[int]:
    """Flatten frame ranges into Recut's [s0, e0, s1, e1, ...] vector."""
    flat: list[int] = []
    for start, end in ranges:
        flat.extend((start, end))
    return flat


def _silence_settings() -> dict[str, Any]:
    """Disable Recut's automatic silence detection."""
    return {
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


def _color_info() -> dict[str, Any]:
    return {
        "colorRange": 1,
        "colorSpace": 1,
        "colorTransfer": 1,
        "colorPrimaries": 1,
        "chromaLocation": 1,
        "isTemporary": False,
    }


def _framerate(plan: CutPlan) -> dict[str, Any]:
    return {
        "den": plan.media.fps_den,
        "ntsc": None,
        "num": plan.media.fps_num,
    }


def _time_base(plan: CutPlan) -> dict[str, int]:
    return {"den": plan.media.fps_num, "num": plan.media.fps_den}


def _video_stream(
    plan: CutPlan,
    asset: str,
    asset_id: int,
    bit_rate: int,
) -> dict[str, Any]:
    framerate = _framerate(plan)
    time_base = _time_base(plan)
    total_frames = plan.media.total_frames
    pixels = plan.media.width * plan.media.height
    stream_index = plan.media.video_stream_index
    return {
        "assetId": asset_id,
        "assetPath": asset,
        "audioChannels": None,
        "avgFramerate": framerate,
        "bitRate": int(bit_rate),
        "bitRatePerPixel": float(bit_rate) / float(pixels),
        "canDecode": True,
        "chromaLocation": 1,
        "colorPrimaries": 1,
        "colorRange": 1,
        "colorSpace": 1,
        "colorTransfer": 1,
        "displayHeight": plan.media.height,
        "displayWidth": plan.media.width,
        "duration": {
            "tbDen": time_base["den"],
            "tbNum": time_base["num"],
            "value": total_frames,
        },
        "framerate": framerate,
        "height": plan.media.height,
        "id": _recut_stream_id(asset_id, stream_index),
        "index": stream_index,
        "isPicture": False,
        "media": "VIDEO",
        "nbFrames": total_frames,
        "rFramerate": framerate,
        "rotation": 0,
        "sampleRate": None,
        "startTime": {
            "tbDen": time_base["den"],
            "tbNum": time_base["num"],
            "value": 0,
        },
        "timeBase": time_base,
        "width": plan.media.width,
    }


def _audio_stream(
    plan: CutPlan,
    asset: str,
    asset_id: int,
    audio_samples: int,
) -> dict[str, Any]:
    channels = plan.media.channels or 2
    stream_index = plan.media.audio_stream_index
    return {
        "assetId": asset_id,
        "assetPath": asset,
        "audioChannels": channels,
        "avgFramerate": None,
        "bitRate": None,
        "bitRatePerPixel": None,
        "canDecode": True,
        "chromaLocation": 0,
        "colorPrimaries": 2,
        "colorRange": 0,
        "colorSpace": 2,
        "colorTransfer": 2,
        "displayHeight": None,
        "displayWidth": None,
        "duration": {
            "tbDen": plan.media.sample_rate,
            "tbNum": 1,
            "value": audio_samples,
        },
        "framerate": None,
        "height": None,
        "id": _recut_stream_id(asset_id, stream_index),
        "index": stream_index,
        "isPicture": False,
        "media": "AUDIO",
        "nbFrames": (
            plan.media.audio_nb_frames
            or max(1, audio_samples // 1024)
        ),
        "rFramerate": None,
        "rotation": 0,
        "sampleRate": plan.media.sample_rate,
        "startTime": {"tbDen": plan.media.sample_rate, "tbNum": 1, "value": 0},
        "timeBase": {"den": plan.media.sample_rate, "num": 1},
        "width": None,
    }


def _clip(
    *,
    clip_id: int,
    track_id: int,
    media: str,
    stream: dict[str, Any],
    label: str,
    total_frames: int,
    segments: dict[str, Any] | None,
) -> dict[str, Any]:
    return {
        "id": clip_id,
        "start": {"fr": 0},
        "duration": {"fr": total_frames},
        "from": {"fr": 0},
        "end": {"fr": total_frames},
        "groupId": 1,
        "stream": stream,
        "segments": segments,
        "trackId": track_id,
        "media": media,
        "label": label,
    }


def _track(
    *,
    track_id: int,
    media: str,
    clip: dict[str, Any],
    y: int,
) -> dict[str, Any]:
    return {
        "id": track_id,
        "media": media,
        "clips": [clip],
        "muted": False,
        "hidden": False,
        "ignored": False,
        "height": 65,
        "y": y,
    }


def _build_recut_payload(
    plan: CutPlan,
    *,
    source_path: Path | None = None,
) -> dict[str, Any]:
    """Build the complete Recut JSON payload for a cut plan."""
    abs_source = (
        _resolve_absolute_source_path(plan)
        if source_path is None
        else Path(source_path).expanduser().resolve()
    )
    asset = str(abs_source)
    label = abs_source.name
    bit_rate = _video_bit_rate(plan, abs_source)
    asset_id = _recut_asset_id(asset)
    total_frames = plan.media.total_frames
    sample_rate = plan.media.sample_rate
    channels = plan.media.channels or 2
    audio_samples = _audio_samples(plan)
    audio_frames = _audio_frames(plan, audio_samples)
    manual_silence = _flat_manual_silence(
        _clamp_ranges(_source_removed_ranges(plan), audio_frames)
    )

    video_stream = _video_stream(plan, asset, asset_id, bit_rate)
    audio_stream = _audio_stream(plan, asset, asset_id, audio_samples)
    video_clip = _clip(
        clip_id=0,
        track_id=0,
        media="VIDEO",
        stream=video_stream,
        label=label,
        total_frames=total_frames,
        segments=None,
    )
    audio_clip = _clip(
        clip_id=1,
        track_id=1,
        media="AUDIO",
        stream=audio_stream,
        label=label,
        total_frames=audio_frames,
        segments={
            "fromFrame": 0,
            "duration": audio_frames,
            "streamId": audio_stream["id"],
            "manualSilence": manual_silence,
            "manualAudible": [],
            "mods": [],
        },
    )

    return {
        "timeline": {
            "assets": {"1": asset},
            "tracks": [
                _track(track_id=0, media="VIDEO", clip=video_clip, y=0),
                _track(track_id=1, media="AUDIO", clip=audio_clip, y=69),
            ],
            "frameRate": {
                "value": _framerate(plan),
                "isTemporary": False,
            },
            "sampleRate": {"value": sample_rate, "isTemporary": False},
            "audioChannels": {"value": channels, "isTemporary": False},
            "videoDimensions": {
                "width": plan.media.width,
                "height": plan.media.height,
                "isTemporary": False,
            },
            "colorInfo": _color_info(),
        },
        "playhead": {"fr": 0},
        "silenceSettings": _silence_settings(),
        "sections": {
            "sections": [],
            "sectionData": [],
            "secondsBetweenSections": 5,
        },
    }


def _compute_save_hash(json_text: str) -> str:
    """Return the native Recut save hash as unpadded lowercase hex."""
    return format(_siphash13(json_text.encode("utf-8")), "x")


def _sidecar_paths(path: Path) -> list[Path]:
    return [
        path.with_name(path.name + suffix)
        for suffix in ("-wal", "-shm", "-journal")
    ]


def _remove_sqlite_files(path: Path) -> None:
    for candidate in [path, *_sidecar_paths(path)]:
        try:
            candidate.unlink()
        except FileNotFoundError:
            pass


def _replace_output(
    temporary: Path,
    output: Path,
    *,
    auto_suffix_if_locked: bool,
) -> Path:
    candidates = [output]
    if auto_suffix_if_locked:
        candidates.extend(
            output.with_name(f"{output.stem}_{index}{output.suffix}")
            for index in range(2, 102)
        )
    for candidate in candidates:
        try:
            os.replace(temporary, candidate)
            return candidate
        except PermissionError as exc:
            if not auto_suffix_if_locked:
                raise RecutError(
                    "recut project is locked; close it in Recut before exporting again",
                    code="recut_output_locked",
                    fix_hint="Feche o .recutproj no Recut ou use auto_suffix_if_locked=True.",
                ) from exc
    raise RecutError(
        "recut project is locked; close it in Recut before exporting again",
        code="recut_output_locked",
        fix_hint="Feche o .recutproj no Recut ou use auto_suffix_if_locked=True.",
    )


def export_recut_project(
    plan: CutPlan,
    target_path: Path,
    *,
    source_path_override: Path | None = None,
    auto_suffix_if_locked: bool = True,
) -> Path:
    """Write a self-contained .recutproj with an absolute asset path."""
    target = Path(target_path).expanduser().resolve()
    target.parent.mkdir(parents=True, exist_ok=True)
    abs_source = _resolve_absolute_source_path(
        plan,
        target,
        source_path_override,
    )

    payload = _build_recut_payload(plan, source_path=abs_source)
    manual_silence = payload["timeline"]["tracks"][1]["clips"][0]["segments"][
        "manualSilence"
    ]
    json_text = json.dumps(
        payload, ensure_ascii=False, separators=(",", ":")
    )
    digest = _compute_save_hash(json_text)
    created_at = datetime.now(UTC).isoformat(
        sep=" ", timespec="milliseconds"
    )

    try:
        descriptor, temporary_name = tempfile.mkstemp(
            prefix=f".{target.name}.",
            suffix=".tmp",
            dir=str(target.parent),
        )
    except OSError as exc:
        raise RecutError(
            f"cannot write the recut project in: {target.parent}",
            code="recut_project_dir_not_writable",
            fix_hint="Dê permissão de escrita na pasta de destino.",
            details={"target_dir": str(target.parent)},
        ) from exc
    os.close(descriptor)
    temporary = Path(temporary_name)

    try:
        try:
            connection = sqlite3.connect(str(temporary))
            try:
                journal = connection.execute(
                    "PRAGMA journal_mode=DELETE"
                ).fetchone()
                if not journal or str(journal[0]).lower() != "delete":
                    raise RecutError(
                        "could not switch sqlite to journal_mode=DELETE",
                        code="recut_sqlite_error",
                    )
                connection.execute("PRAGMA synchronous=FULL")
                connection.execute("PRAGMA user_version=1")
                connection.executescript(_SCHEMA_SQL)
                connection.execute(
                    "INSERT INTO saves "
                    "(json_data, version, is_autosave, hash, created_at) "
                    "VALUES (?, ?, ?, ?, ?)",
                    (json_text, 1, 0, digest, created_at),
                )
                connection.commit()
            finally:
                connection.close()
        except RecutError:
            raise
        except sqlite3.Error as exc:
            raise RecutError(
                f"could not write sqlite project: {exc}",
                code="recut_sqlite_error",
            ) from exc

        report = validate_recut_file(
            temporary,
            expected_removed_count=len(manual_silence) // 2,
        )
        if not report.get("ok"):
            raise RecutError(
                str(report.get("error", "recut validation failed")),
                code=str(
                    report.get("error_code", "recut_validation_failed")
                ),
                details=(
                    report.get("details")
                    if isinstance(report.get("details"), dict)
                    else {}
                ),
            )
        return _replace_output(
            temporary,
            target,
            auto_suffix_if_locked=auto_suffix_if_locked,
        )
    finally:
        if temporary.exists():
            _remove_sqlite_files(temporary)


def _validate_recut_file(
    path: Path,
    *,
    expected_removed_count: int | None = None,
) -> dict[str, Any]:
    """Validate a .recutproj, raising RecutError on the first failure."""
    project = Path(path).expanduser().resolve()
    if not project.is_file():
        raise RecutError(
            f"recut project not found: {project}",
            code="recut_missing",
        )

    existing_sidecars = [
        candidate.name
        for candidate in _sidecar_paths(project)
        if candidate.exists()
    ]
    if existing_sidecars:
        raise RecutError(
            "recut project has sqlite sidecars; the file is not self-contained",
            code="recut_sidecar_present",
            fix_hint="Regere o .recutproj com journal_mode=DELETE.",
            details={"sidecars": existing_sidecars},
        )

    try:
        connection = sqlite3.connect(
            f"{project.as_uri()}?mode=ro", uri=True
        )
    except sqlite3.Error as exc:
        raise RecutError(
            f"cannot open recut project: {exc}",
            code="recut_invalid_sqlite",
        ) from exc

    try:
        try:
            integrity_row = connection.execute(
                "PRAGMA integrity_check"
            ).fetchone()
            integrity = str(integrity_row[0]) if integrity_row else ""
            if integrity.lower() != "ok":
                raise RecutError(
                    f"sqlite integrity_check failed: {integrity!r}",
                    code="recut_integrity_failed",
                    details={"integrity": integrity},
                )

            journal_row = connection.execute("PRAGMA journal_mode").fetchone()
            journal_mode = (
                str(journal_row[0]).lower() if journal_row else ""
            )
            if journal_mode != "delete":
                raise RecutError(
                    f"recut project must use journal_mode=DELETE, got {journal_mode!r}",
                    code="recut_invalid_journal_mode",
                    details={"journal_mode": journal_mode},
                )

            user_row = connection.execute(
                "PRAGMA user_version"
            ).fetchone()
            user_version = int(user_row[0]) if user_row else 0
            if user_version != 1:
                raise RecutError(
                    f"recut user_version must be 1, got {user_version}",
                    code="recut_invalid_user_version",
                    details={"user_version": user_version},
                )

            columns = [
                row[1]
                for row in connection.execute("PRAGMA table_info(saves)")
            ]
            if columns != _SCHEMA_COLUMNS:
                raise RecutError(
                    f"unexpected saves schema: {columns}",
                    code="recut_invalid_schema",
                    details={"columns": columns},
                )

            indexes = {
                row[1]
                for row in connection.execute("PRAGMA index_list(saves)")
            }
            missing_indexes = _SCHEMA_INDEXES - indexes
            if missing_indexes:
                raise RecutError(
                    f"missing saves indexes: {sorted(missing_indexes)}",
                    code="recut_invalid_schema",
                    details={"missing_indexes": sorted(missing_indexes)},
                )

            rows = connection.execute(
                "SELECT json_data, version, is_autosave, hash "
                "FROM saves ORDER BY id"
            ).fetchall()
        except sqlite3.DatabaseError as exc:
            raise RecutError(
                f"invalid sqlite project: {exc}",
                code="recut_invalid_sqlite",
            ) from exc
    finally:
        connection.close()

    if len(rows) != 1:
        raise RecutError(
            f"recut project must contain exactly one save, got {len(rows)}",
            code="recut_invalid_saves",
            details={"rows": len(rows)},
        )
    json_text, version, is_autosave, digest = rows[0]
    if int(version) != 1:
        raise RecutError(
            f"unexpected save version: {version}",
            code="recut_invalid_saves",
        )
    if bool(is_autosave):
        raise RecutError(
            "recut project contains an autosave row",
            code="recut_invalid_saves",
        )
    if not isinstance(json_text, str):
        raise RecutError(
            "recut json_data is not text",
            code="recut_invalid_saves",
        )
    try:
        payload = json.loads(json_text)
    except json.JSONDecodeError as exc:
        raise RecutError(
            f"invalid recut json_data: {exc}",
            code="recut_invalid_json",
        ) from exc
    if not isinstance(payload, dict):
        raise RecutError(
            "recut json_data must be an object",
            code="recut_invalid_json",
        )

    timeline = payload.get("timeline")
    if not isinstance(timeline, dict):
        raise RecutError(
            "recut project has no timeline",
            code="recut_invalid_payload",
        )
    tracks = timeline.get("tracks")
    if not isinstance(tracks, list) or len(tracks) < 2:
        raise RecutError(
            "recut project must have video and audio tracks",
            code="recut_invalid_payload",
        )
    if tracks[0].get("media") != "VIDEO" or tracks[1].get("media") != "AUDIO":
        raise RecutError(
            "recut track order must be VIDEO then AUDIO",
            code="recut_invalid_payload",
        )

    settings = payload.get("silenceSettings")
    if not isinstance(settings, dict):
        raise RecutError(
            "recut project has no silenceSettings",
            code="recut_invalid_payload",
        )
    threshold = settings.get("threshold")
    if (
        not isinstance(threshold, (int, float))
        or isinstance(threshold, bool)
        or threshold <= 0
    ):
        raise RecutError(
            f"silenceSettings.threshold must be > 0, got {threshold!r}",
            code="recut_invalid_threshold",
            details={"threshold": threshold},
        )

    assets = timeline.get("assets")
    if not isinstance(assets, dict) or not assets:
        raise RecutError(
            "recut project has no timeline assets",
            code="recut_invalid_payload",
        )
    asset = assets.get("1")
    if asset is None:
        asset = next(iter(assets.values()))
    if not isinstance(asset, str) or not asset:
        raise RecutError(
            f"recut asset path is invalid: {asset!r}",
            code="recut_invalid_asset",
        )
    asset_path = Path(asset).expanduser()
    if not asset_path.is_absolute():
        raise RecutError(
            f"recut asset path must be absolute, got {asset!r}",
            code="recut_relative_asset_path",
        )

    for track in tracks:
        clips = track.get("clips")
        if not isinstance(clips, list) or not clips:
            raise RecutError(
                "recut track has no clips",
                code="recut_invalid_payload",
            )
        for clip in clips:
            stream = clip.get("stream") if isinstance(clip, dict) else None
            if not isinstance(stream, dict) or stream.get("assetPath") != asset:
                raise RecutError(
                    "recut stream assetPath must match the absolute asset path",
                    code="recut_invalid_asset",
                )

    video_clip = tracks[0]["clips"][0]
    audio_clip = tracks[1]["clips"][0]
    video_stream = video_clip.get("stream")
    audio_stream = audio_clip.get("stream")
    if not isinstance(video_stream, dict) or not isinstance(
        audio_stream, dict
    ):
        raise RecutError(
            "recut clips have no streams",
            code="recut_invalid_payload",
        )

    if video_clip.get("segments") is not None:
        raise RecutError(
            "video clip must not contain manual segments",
            code="recut_invalid_payload",
        )

    bit_rate = video_stream.get("bitRate")
    if (
        not isinstance(bit_rate, int)
        or isinstance(bit_rate, bool)
        or bit_rate <= 0
    ):
        raise RecutError(
            f"video bitRate must be an integer > 0, got {bit_rate!r}",
            code="recut_invalid_bit_rate",
        )
    bit_rate_per_pixel = video_stream.get("bitRatePerPixel")
    if (
        not isinstance(bit_rate_per_pixel, (int, float))
        or isinstance(bit_rate_per_pixel, bool)
        or bit_rate_per_pixel <= 0
    ):
        raise RecutError(
            "video bitRatePerPixel must be numeric > 0, "
            f"got {bit_rate_per_pixel!r}",
            code="recut_invalid_bit_rate",
        )

    segments = audio_clip.get("segments")
    if not isinstance(segments, dict):
        raise RecutError(
            "audio clip has no segments",
            code="recut_invalid_payload",
        )
    manual_silence = segments.get("manualSilence")
    if not isinstance(manual_silence, list) or not all(
        isinstance(value, int) and not isinstance(value, bool)
        for value in manual_silence
    ):
        raise RecutError(
            "manualSilence must be a list of integers",
            code="recut_invalid_manual_silence",
        )
    if len(manual_silence) % 2:
        raise RecutError(
            "manualSilence must contain complete frame pairs",
            code="recut_invalid_manual_silence",
        )

    video_duration = video_clip.get("duration", {}).get("fr")
    audio_duration = audio_clip.get("duration", {}).get("fr")
    if (
        not isinstance(video_duration, int)
        or isinstance(video_duration, bool)
        or not isinstance(audio_duration, int)
        or isinstance(audio_duration, bool)
    ):
        raise RecutError(
            "clips have no integer duration",
            code="recut_invalid_payload",
        )
    if audio_duration > video_duration:
        raise RecutError(
            f"audio duration {audio_duration} exceeds video {video_duration}",
            code="recut_invalid_audio_duration",
        )
    duration = segments.get("duration")
    if not isinstance(duration, int) or isinstance(duration, bool):
        raise RecutError(
            "audio clip has no integer duration",
            code="recut_invalid_payload",
        )
    if duration != audio_duration:
        raise RecutError(
            "audio segments.duration must match the audio clip duration",
            code="recut_invalid_audio_duration",
            details={
                "segments_duration": duration,
                "audio_duration": audio_duration,
            },
        )

    removed_frames = 0
    last_end = -1
    for index in range(0, len(manual_silence), 2):
        start = manual_silence[index]
        end = manual_silence[index + 1]
        if start < 0 or end <= start or end > duration:
            raise RecutError(
                f"manualSilence pair out of range: {(start, end)}",
                code="recut_invalid_manual_silence",
            )
        if start < last_end:
            raise RecutError(
                f"manualSilence pairs overlap at {(start, end)}",
                code="recut_invalid_manual_silence",
            )
        last_end = end
        removed_frames += end - start

    pairs = len(manual_silence) // 2
    if (
        expected_removed_count is not None
        and pairs != expected_removed_count
    ):
        raise RecutError(
            "manualSilence count mismatch: "
            f"{pairs} != expected {expected_removed_count}",
            code="recut_invalid_manual_silence",
            details={
                "manual_silence_pairs": pairs,
                "expected_removed_count": expected_removed_count,
            },
        )

    computed_hash = _compute_save_hash(json_text)
    if str(digest) != computed_hash:
        raise RecutError(
            "saves.hash does not match SipHash-1-3(json_data)",
            code="recut_hash_mismatch",
            details={"stored": str(digest), "computed": computed_hash},
        )

    asset_id = video_stream.get("assetId")
    if not isinstance(asset_id, int) or isinstance(asset_id, bool):
        raise RecutError(
            "video assetId must be an integer",
            code="recut_invalid_asset_id",
        )
    if asset_id != _recut_asset_id(asset):
        raise RecutError(
            "video assetId does not match SipHash-1-3(assetPath + 0xff)",
            code="recut_invalid_asset_id",
            details={
                "asset_id": asset_id,
                "computed": _recut_asset_id(asset),
            },
        )

    video_index = video_stream.get("index")
    audio_index = audio_stream.get("index")
    if not isinstance(video_index, int) or isinstance(video_index, bool):
        raise RecutError(
            "video stream index must be an integer",
            code="recut_invalid_stream_id",
        )
    if not isinstance(audio_index, int) or isinstance(audio_index, bool):
        raise RecutError(
            "audio stream index must be an integer",
            code="recut_invalid_stream_id",
        )
    video_stream_id = video_stream.get("id")
    audio_stream_id = audio_stream.get("id")
    if video_stream_id != _recut_stream_id(asset_id, video_index):
        raise RecutError(
            "video stream id does not match SipHash-1-3(assetId, index)",
            code="recut_invalid_stream_id",
        )
    if audio_stream_id != _recut_stream_id(asset_id, audio_index):
        raise RecutError(
            "audio stream id does not match SipHash-1-3(assetId, index)",
            code="recut_invalid_stream_id",
        )
    if segments.get("streamId") != audio_stream_id:
        raise RecutError(
            "audio segments.streamId must match the audio stream id",
            code="recut_invalid_stream_id",
        )

    if not asset_path.is_file():
        raise RecutError(
            f"original video not found at the absolute asset path: {asset_path}",
            code="recut_asset_missing",
            fix_hint="Confirme o caminho absoluto do vídeo original.",
            details={"asset": asset, "project_dir": str(project.parent)},
        )

    remaining_sidecars = [
        candidate.name
        for candidate in _sidecar_paths(project)
        if candidate.exists()
    ]
    if remaining_sidecars:
        raise RecutError(
            "recut project created sqlite sidecars during validation",
            code="recut_sidecar_present",
            details={"sidecars": remaining_sidecars},
        )

    return {
        "ok": True,
        "path": str(project),
        "project_dir": str(project.parent),
        "asset": asset,
        "asset_exists": True,
        "same_folder": (
            project.parent.resolve() == asset_path.parent.resolve()
        ),
        "integrity": integrity,
        "journal_mode": journal_mode,
        "user_version": user_version,
        "asset_id": asset_id,
        "video_stream_id": video_stream_id,
        "audio_stream_id": audio_stream_id,
        "rows": 1,
        "version": int(version),
        "is_autosave": bool(is_autosave),
        "hash": str(digest),
        "hash_matches": str(digest) == _compute_save_hash(json_text),
        "manual_silence": manual_silence,
        "manual_silence_pairs": pairs,
        "removed_frames": removed_frames,
        "duration_frames": duration,
        "kept_frames": duration - removed_frames,
        "expected_removed_count": expected_removed_count,
        "sidecars": [],
    }


def validate_recut_file(
    path: Path,
    *,
    expected_removed_count: int | None = None,
) -> dict[str, Any]:
    """Validate a .recutproj and return ok=False with a specific code."""
    try:
        return _validate_recut_file(
            path, expected_removed_count=expected_removed_count
        )
    except RecutError as exc:
        return {
            "ok": False,
            "error_code": exc.code,
            "error": str(exc),
            "details": exc.details,
            "path": str(Path(path).expanduser().resolve()),
        }
