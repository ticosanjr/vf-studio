from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT))

from tools import vf_studio_setup  # noqa: E402


def _fake_workspace(tmp_path: Path) -> Path:
    root = tmp_path / "vf-studio"
    root.mkdir()
    shutil.copyfile(
        REPO_ROOT / "mcp_registry.json",
        root / "mcp_registry.json",
    )
    for name, guide in (
        ("vf-cut", "vf-cut/AGENTS.md"),
        ("vf-captions", "vf-captions/AGENTS.md"),
        ("vf-broll", "vf-broll/AGENTS.md"),
    ):
        project = root / name
        project.mkdir()
        guide_path = root / guide
        guide_path.parent.mkdir(parents=True, exist_ok=True)
        guide_path.write_text(
            f"# {name} guide\n",
            encoding="utf-8",
        )
    return root


def test_registry_has_all_packages_and_mcps() -> None:
    registry = vf_studio_setup.load_registry(REPO_ROOT)
    package_names = {
        package["name"] for package in registry["packages"]
    }
    assert package_names == {
        "vf-core",
        "vf-cut",
        "vf-captions",
        "vf-broll",
    }
    assert {
        mcp["name"] for mcp in registry["mcps"]
    } == {"vf-cut", "vf-captions", "vf-broll"}
    extras = {
        package["name"]: package["extras"]
        for package in registry["packages"]
    }
    assert extras["vf-core"] == ["asr"]
    assert extras["vf-cut"] == ["align"]
    assert extras["vf-captions"] == ["asr"]
    assert extras["vf-broll"] == []


def test_sync_and_health_commands_cover_all_packages() -> None:
    commands: list[list[str]] = []

    def runner(
        command: list[str],
        *,
        check: bool = True,
    ) -> subprocess.CompletedProcess[str]:
        commands.append(command)
        return subprocess.CompletedProcess(command, 0, "", "")

    vf_studio_setup.sync_packages(REPO_ROOT, runner=runner)
    vf_studio_setup.health_packages(REPO_ROOT, runner=runner)
    sync_commands = [
        command for command in commands if command[1] == "sync"
    ]
    health_commands = [
        command
        for command in commands
        if command[1] == "run" and command[-1] == "health"
    ]
    assert len(sync_commands) == 4
    assert len(health_commands) == 4
    assert sync_commands[0][-1] == "asr"
    assert "align" in sync_commands[1]
    assert sync_commands[2][-1] == "asr"
    assert "--extra" not in sync_commands[3]
    assert {"vf-core", "vf-cut", "vf-captions", "vf-broll"} == {
        command[-2] for command in health_commands
    }


def test_register_mcps_preserves_vf_cut_and_builds_guides(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    home = tmp_path / "home"
    home.mkdir()
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setenv("USERPROFILE", str(home))
    monkeypatch.setenv("APPDATA", str(home / "AppData" / "Roaming"))
    workspace = _fake_workspace(tmp_path)
    target = tmp_path / "project"
    target.mkdir()
    (target / "opencode.json").write_text(
        "\ufeff"
        + json.dumps(
            {"mcp": {"vf-cut": {"type": "local", "command": ["old"]}}}
        ),
        encoding="utf-8",
    )
    summary = vf_studio_setup.register_mcps(
        target,
        root=workspace,
        create=True,
    )
    assert summary["ok"] is True
    assert summary["backup"]
    assert set(summary["mcps"]) == {
        "vf-cut",
        "vf-captions",
        "vf-broll",
    }
    payload = json.loads(
        (target / "opencode.json").read_text(encoding="utf-8-sig")
    )
    assert "vf-cut" in payload["mcp"]
    entry = payload["mcp"]["vf-captions"]
    assert entry["type"] == "local"
    assert entry["enabled"] is True
    assert entry["command"][0] == "uv"
    assert str(workspace / "vf-captions") in entry["command"]
    broll = payload["mcp"]["vf-broll"]
    assert broll["type"] == "local"
    assert broll["enabled"] is True
    assert str(workspace / "vf-broll") in broll["command"]
    assert broll["environment"]["PYTHONUTF8"] == "1"
    assert entry["environment"]["PYTHONUTF8"] == "1"
    assert (target / "AGENTS.md").is_file()
    assert (target / "MCP_GUIDES" / "vf-cut-AGENTS.md").is_file()
    assert (
        target / "MCP_GUIDES" / "vf-captions-AGENTS.md"
    ).is_file()
    assert (
        target / "MCP_GUIDES" / "vf-broll-AGENTS.md"
    ).is_file()
    assert not (target / "opencode.json").read_bytes().startswith(
        b"\xef\xbb\xbf"
    )
    second = vf_studio_setup.register_mcps(
        target,
        root=workspace,
        create=True,
    )
    assert second["ok"] is True
    assert (target / "AGENTS.md").is_file()


def test_quick_test_and_dry_run_install(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    home = tmp_path / "home"
    home.mkdir()
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setenv("USERPROFILE", str(home))
    workspace = _fake_workspace(tmp_path)
    summary = vf_studio_setup.create_quick_test(workspace)
    assert summary["quick_test_dir"] == str(
        (workspace / "TesteRapido").resolve()
    )
    assert (
        workspace / "TesteRapido" / "opencode.json"
    ).is_file()
    assert (workspace / "TesteRapido" / "LEIA-ME.txt").is_file()

    commands: list[list[str]] = []

    def runner(
        command: list[str],
        *,
        check: bool = True,
    ) -> subprocess.CompletedProcess[str]:
        commands.append(command)
        return subprocess.CompletedProcess(command, 0, "", "")

    result = vf_studio_setup.install_all(
        REPO_ROOT,
        runner=runner,
        quick_test=False,
    )
    assert result["ok"] is True
    assert len(result["synced"]) == 4
    assert len(result["health"]) == 4


def test_register_mcps_refuses_global_config(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    home = tmp_path / "home"
    home.mkdir()
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setenv("USERPROFILE", str(home))
    global_dir = home / ".config" / "opencode"
    global_dir.mkdir(parents=True)
    with pytest.raises(
        vf_studio_setup.SetupError,
        match="global_config_forbidden",
    ):
        vf_studio_setup.register_mcps(
            global_dir,
            root=REPO_ROOT,
            create=True,
        )


def test_unified_bats_and_wrappers_contract() -> None:
    installer = (REPO_ROOT / "instalar_vf_studio.bat").read_text(
        encoding="utf-8"
    )
    preparer = (
        REPO_ROOT / "preparar_pasta_vf_studio.bat"
    ).read_text(encoding="utf-8")
    lowered = installer.lower()
    for token in (
        "setlocal enabledelayedexpansion",
        'cd /d "%~dp0"',
        'set "pythonutf8=1"',
        'set "pythonioencoding=utf-8"',
        "where uv",
        "taskkill /f /im vf-cut-mcp.exe",
        "taskkill /f /im vf-captions-mcp.exe",
        "taskkill /f /im vf-broll-mcp.exe",
        "where ffmpeg",
        "where ffprobe",
        "winget install gyan.ffmpeg",
        "vf_studio_setup.py",
        "install",
        "preparar_pasta_vf_studio.bat",
        "pause",
    ):
        assert token.lower() in lowered
    prepared = preparer.lower()
    assert "%~1" in preparer
    assert "set /p" in prepared
    assert 'set "target_dir=%target_dir:"=%"' in prepared
    assert ":strip_slash" in prepared
    assert "vf_studio_setup.py" in prepared
    assert "prepare" in prepared
    assert "pause" in prepared

    for package, version, root_bat, root_prepare in (
        ("vf-core", "v1.0.0", "instalar_vf_studio.bat", "preparar_pasta_vf_studio.bat"),
        ("vf-cut", "v4.4.1", "instalar_vf_studio.bat", "preparar_pasta_vf_studio.bat"),
        ("vf-captions", "v1.0.0", "instalar_vf_studio.bat", "preparar_pasta_vf_studio.bat"),
        ("vf-broll", "v1.0.0", "instalar_vf_studio.bat", "preparar_pasta_vf_studio.bat"),
    ):
        install_wrapper = (
            REPO_ROOT / package / f"instalar_{package.replace('-', '_')}.bat"
        ).read_text(encoding="utf-8")
        prepare_wrapper = (
            REPO_ROOT
            / package
            / f"preparar_pasta_{package.replace('-', '_')}.bat"
        ).read_text(encoding="utf-8")
        assert version in install_wrapper
        assert version in prepare_wrapper
        assert root_bat in install_wrapper.lower()
        assert root_prepare in prepare_wrapper.lower()
        assert "call" in install_wrapper.lower()
        assert "call" in prepare_wrapper.lower()
