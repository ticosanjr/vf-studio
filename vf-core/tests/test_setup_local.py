from __future__ import annotations

import json

import pytest

from vf_core import setup_local


def test_setup_local_creates_workspace(tmp_path) -> None:
    target = tmp_path / "projeto"

    summary = setup_local.run(target, create=True)

    assert summary["ok"] is True
    assert (target / "work").is_dir()
    assert (target / "output").is_dir()
    assert (target / "VF_CORE_GUIDE.md").is_file()
    payload = json.loads((target / "vf_core.json").read_text(encoding="utf-8"))
    assert payload["tool"] == "vf-core"
    assert payload["version"] == "1.1.0"
    assert payload["project_dir"] == str(target.resolve())


def test_setup_local_requires_create(tmp_path) -> None:
    with pytest.raises(setup_local.SetupError):
        setup_local.run(tmp_path / "missing")


def test_setup_local_refuses_global_opencode_config() -> None:
    with pytest.raises(setup_local.SetupError):
        setup_local.run(
            setup_local._global_config_dir() / "projeto",
            create=True,
        )
