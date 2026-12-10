from __future__ import annotations

import json
import shutil
import sqlite3
from collections.abc import Callable
from pathlib import Path

import pytest

from vf_cut import models, recut


def _export(plan: models.CutPlan) -> Path:
    source_dir = Path(plan.source_path).parent
    return recut.export_recut_project(
        plan, source_dir / "decupado_recut.recutproj"
    )


def _rewrite_payload(
    project: Path, mutate: Callable[[dict], None]
) -> None:
    connection = sqlite3.connect(project)
    try:
        text = connection.execute(
            "SELECT json_data FROM saves ORDER BY id DESC LIMIT 1"
        ).fetchone()[0]
        payload = json.loads(text)
        mutate(payload)
        new_text = json.dumps(
            payload, ensure_ascii=False, separators=(",", ":")
        )
        connection.execute(
            "UPDATE saves SET json_data = ?, hash = ?",
            (new_text, recut._compute_save_hash(new_text)),
        )
        connection.commit()
    finally:
        connection.close()


def test_export_creates_valid_sqlite_project(
    make_cut_plan: Callable[..., models.CutPlan],
) -> None:
    plan = make_cut_plan()
    project = _export(plan)

    assert project.parent == Path(plan.source_path).resolve().parent
    assert project.is_file()
    assert not list(project.parent.glob("*.tmp"))

    report = recut.validate_recut_file(
        project, expected_removed_count=5
    )
    assert report["ok"] is True
    assert report["integrity"] == "ok"
    assert report["journal_mode"] == "delete"
    assert report["user_version"] == 1
    assert report["asset_id"] == recut._recut_asset_id(report["asset"])
    assert report["video_stream_id"] == recut._recut_stream_id(
        report["asset_id"], 0
    )
    assert report["audio_stream_id"] == recut._recut_stream_id(
        report["asset_id"], 1
    )
    assert report["rows"] == 1
    assert report["version"] == 1
    assert report["is_autosave"] is False
    assert report["asset"] == str(Path(plan.source_path).resolve())
    assert report["asset_exists"] is True
    assert report["same_folder"] is True
    assert report["hash_matches"] is True
    assert report["manual_silence"] == [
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
    assert report["manual_silence_pairs"] == 5
    assert report["removed_frames"] == 300
    assert report["duration_frames"] == 700
    assert report["kept_frames"] == 400
    assert report["sidecars"] == []

    for suffix in ("-wal", "-shm", "-journal"):
        assert not project.with_name(project.name + suffix).exists()

    connection = sqlite3.connect(project)
    try:
        user_version = connection.execute(
            "PRAGMA user_version"
        ).fetchone()[0]
        columns = [
            row[1] for row in connection.execute("PRAGMA table_info(saves)")
        ]
        indexes = {
            row[1] for row in connection.execute("PRAGMA index_list(saves)")
        }
        row = connection.execute(
            "SELECT json_data, version, is_autosave, hash, created_at "
            "FROM saves"
        ).fetchone()
    finally:
        connection.close()

    assert user_version == 1
    assert columns == recut._SCHEMA_COLUMNS
    assert recut._SCHEMA_INDEXES <= indexes
    assert row is not None
    json_text, version, is_autosave, digest, created_at = row
    assert version == 1
    assert is_autosave == 0
    assert recut._compute_save_hash(json_text) == digest
    assert created_at.endswith("+00:00")
    payload = json.loads(json_text)
    assert payload["silenceSettings"]["skipSilence"] is True
    assert payload["timeline"]["assets"] == {
        "1": str(Path(plan.source_path).resolve())
    }


def test_export_without_cuts_has_empty_manual_silence(
    make_cut_plan: Callable[..., models.CutPlan],
) -> None:
    plan = make_cut_plan(kept_ranges=((0, 700),))
    project = _export(plan)

    report = recut.validate_recut_file(
        project, expected_removed_count=0
    )
    assert report["manual_silence"] == []
    assert report["manual_silence_pairs"] == 0
    assert report["removed_frames"] == 0
    assert report["kept_frames"] == 700


def test_export_covers_first_and_last_frame(
    make_cut_plan: Callable[..., models.CutPlan],
) -> None:
    plan = make_cut_plan()
    project = _export(plan)
    report = recut.validate_recut_file(project)

    assert report["manual_silence"][:2] == [0, 50]
    assert report["manual_silence"][-2:] == [600, 700]


def test_project_can_move_without_breaking_absolute_asset(
    make_cut_plan: Callable[..., models.CutPlan],
    tmp_path: Path,
) -> None:
    plan = make_cut_plan(source_name="orig/source video.mp4")
    project = _export(plan)

    other = tmp_path / "other"
    other.mkdir()
    shutil.move(str(project), str(other / project.name))
    moved_project = other / project.name

    report = recut.validate_recut_file(moved_project)
    assert report["asset_exists"] is True
    assert report["same_folder"] is False
    assert report["project_dir"] == str(other.resolve())


def test_moving_video_breaks_absolute_asset(
    make_cut_plan: Callable[..., models.CutPlan],
    tmp_path: Path,
) -> None:
    plan = make_cut_plan()
    project = _export(plan)
    moved_video = tmp_path / "moved-video.mp4"
    shutil.move(str(Path(plan.source_path)), str(moved_video))

    report = recut.validate_recut_file(project)
    assert report["ok"] is False
    assert report["error_code"] == "recut_asset_missing"


def test_export_accepts_target_outside_video_folder(
    make_cut_plan: Callable[..., models.CutPlan],
    tmp_path: Path,
) -> None:
    plan = make_cut_plan()
    other = tmp_path / "other"
    other.mkdir()

    project = recut.export_recut_project(
        plan, other / "decupado_recut.recutproj"
    )

    assert project.parent == other.resolve()
    report = recut.validate_recut_file(project)
    assert report["asset"] == str(Path(plan.source_path).resolve())
    assert report["same_folder"] is False


def test_export_supports_spaces_and_accents(
    make_cut_plan: Callable[..., models.CutPlan],
) -> None:
    plan = make_cut_plan(source_name="pasta com espaço/vídeo acentuado.mp4")
    project = _export(plan)

    report = recut.validate_recut_file(project)
    assert report["asset"] == str(Path(plan.source_path).resolve())
    assert Path(report["asset"]).name == "vídeo acentuado.mp4"
    assert report["asset_exists"] is True


def test_export_resolves_legacy_relative_source_path(
    make_cut_plan: Callable[..., models.CutPlan],
) -> None:
    plan = make_cut_plan()
    legacy = plan.model_copy(update={"source_path": "source video.mp4"})
    target = Path(plan.source_path).parent / "legacy.recutproj"

    project = recut.export_recut_project(legacy, target)
    report = recut.validate_recut_file(project)

    assert report["asset"] == str(Path(plan.source_path).resolve())


def test_export_accepts_source_path_override(
    make_cut_plan: Callable[..., models.CutPlan],
) -> None:
    plan = make_cut_plan()
    broken = plan.model_copy(update={"source_path": "missing.mp4"})
    target = Path(plan.source_path).parent / "override.recutproj"

    project = recut.export_recut_project(
        broken,
        target,
        source_path_override=Path(plan.source_path),
    )
    report = recut.validate_recut_file(project)

    assert report["asset"] == str(Path(plan.source_path).resolve())


def test_locked_target_uses_suffix(
    make_cut_plan: Callable[..., models.CutPlan],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    plan = make_cut_plan()
    target = (
        Path(plan.source_path).parent / "decupado_recut.recutproj"
    ).resolve()
    real_replace = recut.os.replace

    def fake_replace(source: Path, destination: Path) -> None:
        if Path(destination) == target:
            raise PermissionError("locked by Recut")
        real_replace(source, destination)

    monkeypatch.setattr(recut.os, "replace", fake_replace)

    project = recut.export_recut_project(plan, target)

    assert project.name == "decupado_recut_2.recutproj"
    assert project.is_file()
    assert not target.exists()


def test_validation_rejects_wrong_removed_count(
    make_cut_plan: Callable[..., models.CutPlan],
) -> None:
    plan = make_cut_plan()
    project = _export(plan)

    report = recut.validate_recut_file(project, expected_removed_count=99)
    assert report["ok"] is False
    assert report["error_code"] == "recut_invalid_manual_silence"
    assert "count mismatch" in report["error"]


def test_validation_rejects_corrupt_database(tmp_path: Path) -> None:
    broken = tmp_path / "broken.recutproj"
    broken.write_bytes(b"this is not sqlite")

    report = recut.validate_recut_file(broken)
    assert report["ok"] is False
    assert report["error_code"] in {
        "recut_invalid_sqlite",
        "recut_integrity_failed",
    }


def test_golden_siphash_vectors() -> None:
    first = r"C:\Users\ticos\Downloads\15_49_05-2026_11_17.mp4"
    second = (
        r"C:\Users\ticos\Downloads\vf-cut-1.5.0-windows"
        r"\testes\16_17_59-2026_11_27.mp4"
    )

    first_asset = recut._recut_asset_id(first)
    assert first_asset == 3537252040
    assert recut._recut_stream_id(first_asset, 0) == 626464300
    assert recut._recut_stream_id(first_asset, 1) == 2874232219

    second_asset = recut._recut_asset_id(second)
    assert second_asset == 1448091129
    assert recut._recut_stream_id(second_asset, 0) == 2899637480
    assert recut._recut_stream_id(second_asset, 1) == 3153124813


def test_validation_rejects_user_version_zero(
    make_cut_plan: Callable[..., models.CutPlan],
) -> None:
    plan = make_cut_plan()
    project = _export(plan)
    connection = sqlite3.connect(project)
    try:
        connection.execute("PRAGMA user_version=0")
        connection.commit()
    finally:
        connection.close()

    report = recut.validate_recut_file(project)
    assert report["ok"] is False
    assert report["error_code"] == "recut_invalid_user_version"


def test_validation_rejects_relative_asset_path(
    make_cut_plan: Callable[..., models.CutPlan],
) -> None:
    plan = make_cut_plan()
    project = _export(plan)

    def make_relative(payload: dict) -> None:
        payload["timeline"]["assets"]["1"] = "source video.mp4"
        for track in payload["timeline"]["tracks"]:
            for clip in track["clips"]:
                clip["stream"]["assetPath"] = "source video.mp4"

    _rewrite_payload(project, make_relative)

    report = recut.validate_recut_file(project)
    assert report["ok"] is False
    assert report["error_code"] == "recut_relative_asset_path"


def test_validation_rejects_null_bit_rate(
    make_cut_plan: Callable[..., models.CutPlan],
) -> None:
    plan = make_cut_plan()
    project = _export(plan)

    def clear_bit_rate(payload: dict) -> None:
        payload["timeline"]["tracks"][0]["clips"][0]["stream"][
            "bitRate"
        ] = None

    _rewrite_payload(project, clear_bit_rate)

    report = recut.validate_recut_file(project)
    assert report["ok"] is False
    assert report["error_code"] == "recut_invalid_bit_rate"


def test_validation_rejects_zero_threshold(
    make_cut_plan: Callable[..., models.CutPlan],
) -> None:
    plan = make_cut_plan()
    project = _export(plan)

    def zero_threshold(payload: dict) -> None:
        payload["silenceSettings"]["threshold"] = 0.0

    _rewrite_payload(project, zero_threshold)

    report = recut.validate_recut_file(project)
    assert report["ok"] is False
    assert report["error_code"] == "recut_invalid_threshold"


def test_validation_rejects_wrong_hash(
    make_cut_plan: Callable[..., models.CutPlan],
) -> None:
    plan = make_cut_plan()
    project = _export(plan)
    connection = sqlite3.connect(project)
    try:
        connection.execute("UPDATE saves SET hash = 'deadbeef'")
        connection.commit()
    finally:
        connection.close()

    report = recut.validate_recut_file(project)
    assert report["ok"] is False
    assert report["error_code"] == "recut_hash_mismatch"


def test_validation_is_read_only(
    make_cut_plan: Callable[..., models.CutPlan],
) -> None:
    plan = make_cut_plan()
    project = _export(plan)
    before = project.read_bytes()

    recut.validate_recut_file(project)

    assert project.read_bytes() == before
    for suffix in ("-wal", "-shm", "-journal"):
        assert not project.with_name(project.name + suffix).exists()
