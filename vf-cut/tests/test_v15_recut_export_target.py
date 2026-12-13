from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

import pytest

from vf_cut import mcp_server, models, recut

ROOT = Path(__file__).resolve().parents[1]


def _write_plan(plan: models.CutPlan, tmp_path: Path) -> Path:
    work = tmp_path / "work"
    work.mkdir(exist_ok=True)
    (work / "cut_plan.json").write_text(
        plan.model_dump_json(indent=2), encoding="utf-8"
    )
    return work


def _outputs(result: dict[str, object]) -> dict[str, dict[str, object]]:
    return {
        str(item["target"]): item
        for item in result["outputs"]  # type: ignore[union-attr]
    }


def test_export_default_target_is_kdenlive(
    make_cut_plan: Callable[..., models.CutPlan],
    tmp_path: Path,
) -> None:
    plan = make_cut_plan()
    work = _write_plan(plan, tmp_path)

    result = mcp_server._export_impl(
        str(work), "", None, dry_run=True
    )

    targets = [
        item["target"]
        for item in result["outputs"]  # type: ignore[index]
    ]
    assert targets == ["kdenlive"]

    explicit = mcp_server._export_impl(
        str(work), "", list(mcp_server.EXPORT_TARGETS), dry_run=True
    )
    explicit_targets = [
        item["target"]
        for item in explicit["outputs"]  # type: ignore[index]
    ]
    assert "recut" in explicit_targets

    recut_output = _outputs(explicit)["recut"]
    assert recut_output["expected_clips"] == 4
    assert recut_output["expected_removed"] == 5
    assert recut_output["expected_asset"] == "source video.mp4"
    assert recut_output["project_dir"] == str(
        Path(plan.source_path).resolve().parent
    )


def test_export_four_projects_with_recut_beside_the_video(
    make_cut_plan: Callable[..., models.CutPlan],
    tmp_path: Path,
) -> None:
    plan = make_cut_plan()
    work = _write_plan(plan, tmp_path)
    exports = tmp_path / "exports"

    result = mcp_server._export_impl(
        str(work),
        str(exports),
        ["resolve", "premiere", "kdenlive", "recut"],
    )

    assert result["ok"] is True
    outputs = _outputs(result)
    assert set(outputs) == {"resolve", "premiere", "kdenlive", "recut"}
    assert all(item["valid"] is True for item in outputs.values())

    recut_output = outputs["recut"]
    recut_path = Path(str(recut_output["path"]))
    assert recut_path.name == "source video.recutproj"
    assert recut_path.parent == Path(plan.source_path).resolve().parent
    assert recut_path.is_file()
    assert recut_output["asset_reference"] == "absolute"
    asset = str(Path(plan.source_path).resolve())
    assert recut_output["asset"] == asset
    assert recut_output["asset_label"] == "source video.mp4"
    assert recut_output["same_folder"] is True
    assert recut_output["user_version"] == 1
    assert recut_output["asset_id"] == recut._recut_asset_id(asset)
    assert recut_output["video_stream_id"] == recut._recut_stream_id(
        recut_output["asset_id"], 0
    )
    assert recut_output["audio_stream_id"] == recut._recut_stream_id(
        recut_output["asset_id"], 1
    )
    assert "lado do video" in str(recut_output["note"])

    assert not (exports / "source video.recutproj").exists()
    assert (exports / "source video_resolve.fcpxml").is_file()
    assert (exports / "source video_premiere.xml").is_file()
    assert (exports / "source video_kdenlive.kdenlive").is_file()


def test_recut_uses_media_path_for_legacy_relative_source(
    make_cut_plan: Callable[..., models.CutPlan],
    tmp_path: Path,
) -> None:
    plan = make_cut_plan()
    legacy = plan.model_copy(update={"source_path": "source video.mp4"})
    work = _write_plan(legacy, tmp_path)

    result = mcp_server._export_impl(
        str(work), str(tmp_path / "exports"), ["recut"]
    )

    assert result["ok"] is True
    recut_output = _outputs(result)["recut"]
    asset = str(Path(plan.source_path).resolve())
    assert recut_output["asset"] == asset
    assert Path(str(recut_output["path"])).parent == Path(asset).parent


def test_recut_failure_does_not_block_other_projects(
    make_cut_plan: Callable[..., models.CutPlan],
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    plan = make_cut_plan()
    work = _write_plan(plan, tmp_path)
    exports = tmp_path / "exports"

    def explode(*args: object, **kwargs: object) -> Path:
        raise recut.RecutError(
            "forced recut failure",
            code="recut_test_failure",
            fix_hint="test hint",
        )

    monkeypatch.setattr(mcp_server.recut, "export_recut_project", explode)

    result = mcp_server._export_impl(
        str(work),
        str(exports),
        ["resolve", "premiere", "kdenlive", "recut"],
    )

    assert result["ok"] is False
    outputs = _outputs(result)
    assert outputs["recut"]["valid"] is False
    assert outputs["recut"]["error_code"] == "recut_test_failure"
    assert outputs["recut"]["fix_hint"] == "test hint"
    for target in ("resolve", "premiere", "kdenlive"):
        assert outputs[target]["valid"] is True


def test_recut_output_names_and_prefix_keep_the_video_folder(
    make_cut_plan: Callable[..., models.CutPlan],
    tmp_path: Path,
) -> None:
    plan = make_cut_plan()
    work = _write_plan(plan, tmp_path)

    result = mcp_server._export_impl(
        str(work),
        str(tmp_path / "exports"),
        ["recut"],
        output_names={"recut": "meu_recut.recutproj"},
        filename_prefix="pref_",
    )

    assert result["ok"] is True
    recut_output = _outputs(result)["recut"]
    path = Path(str(recut_output["path"]))
    assert path.name == "pref_meu_recut.recutproj"
    assert path.parent == Path(plan.source_path).resolve().parent
    assert path.is_file()


def test_recut_dry_run_reports_expected_removed_count(
    make_cut_plan: Callable[..., models.CutPlan],
    tmp_path: Path,
) -> None:
    plan = make_cut_plan()
    work = _write_plan(plan, tmp_path)

    result = mcp_server._export_impl(
        str(work), "", ["recut"], dry_run=True
    )

    recut_output = _outputs(result)["recut"]
    assert recut_output["expected_removed"] == 5
    assert recut_output["expected_asset"] == "source video.mp4"


def test_recut_error_payload_uses_recut_code_and_hint() -> None:
    payload = mcp_server._export_error_payload(
        "recut",
        recut.RecutError(
            "locked",
            code="recut_output_locked",
            fix_hint="close Recut",
        ),
    )

    assert payload["error_code"] == "recut_output_locked"
    assert payload["fix_hint"] == "close Recut"
    assert payload["valid"] is False


def test_agents_playbook_mentions_recut_within_line_limit() -> None:
    text = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    assert len(text.splitlines()) <= 70
    assert "recut" in text
    assert ".recutproj" in text
    assert "pasta do vídeo" in text
