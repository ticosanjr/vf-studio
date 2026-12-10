from __future__ import annotations

import asyncio
import json
import subprocess
from pathlib import Path

import pytest
from fastmcp import Client
from vf_core.contracts import (
    EditedSentence,
    EditedTranscript,
    EditedWord,
    JobState,
    write_json_atomic,
)
from vf_core.envelope import BaseTimeline
from vf_core.kdenlive import (
    KdenliveAsset,
    KdenliveClipItem,
    KdenliveProfile,
    KdenliveTrackSpec,
    validate_kdenlive_file,
)

from vf_captions import mcp_server, setup_local

ROOT = Path(__file__).resolve().parents[1]


def _caption_job(
    tmp_path: Path,
) -> tuple[Path, Path, Path]:
    source = tmp_path / "source.mp4"
    source.write_bytes(b"vf-captions source")
    words = [
        EditedWord(
            word=text,
            edited_start_sec=start,
            edited_end_sec=end,
            source_start_sec=start,
            source_end_sec=end,
        )
        for text, start, end in (
            ("Primeiro", 0.1, 0.5),
            ("teste", 0.6, 1.0),
            ("ação", 1.1, 1.5),
            ("rápida", 1.6, 2.0),
            ("agora", 2.1, 2.5),
        )
    ]
    sentence = EditedSentence(
        id=0,
        edited_start_sec=0.1,
        edited_end_sec=2.5,
        source_start_sec=0.1,
        source_end_sec=2.5,
        text="Primeiro teste ação rápida agora",
        words=words,
    )
    transcript = EditedTranscript(
        source_video=str(source),
        width=1280,
        height=720,
        fps_num=30,
        fps_den=1,
        edited_duration_sec=3.0,
        sentences=[sentence],
    )
    transcript_path = tmp_path / "edited_transcript.json"
    write_json_atomic(transcript_path, transcript)
    base = BaseTimeline(
        source_video=str(source),
        edited_duration_sec=3.0,
        profile=KdenliveProfile(
            width=1280,
            height=720,
            fps_num=30,
            fps_den=1,
        ),
        assets=[
            KdenliveAsset(
                asset_id="source",
                path=str(source),
                kind="video",
                duration_frames=90,
                width=1280,
                height=720,
                fps_num=30,
                fps_den=1,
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
    base_path = tmp_path / "base_timeline.json"
    write_json_atomic(base_path, base)
    job = JobState(
        job_id="captions-job",
        project_dir=str(tmp_path),
        source_video=str(source),
        base_video="",
        base_timeline_path=str(base_path),
        edited_transcript_path=str(transcript_path),
        completed_stages=["cut"],
        manifests={},
    )
    job_path = tmp_path / "job_state.json"
    write_json_atomic(job_path, job)
    return job_path, transcript_path, tmp_path / "captions out"


def test_mcp_tools_registered_and_generate(
    tmp_path: Path,
) -> None:
    tools = asyncio.run(mcp_server.mcp.get_tools())
    assert set(tools) == {
        "captions_health",
        "captions_presets",
        "captions_generate",
        "captions_render",
    }
    job_path, _transcript_path, output = _caption_job(tmp_path)

    async def _run() -> tuple[dict, dict, dict]:
        async with Client(mcp_server.mcp) as client:
            health = await client.call_tool("captions_health", {})
            presets = await client.call_tool(
                "captions_presets",
                {"orientation": "9:16"},
            )
            generated = await client.call_tool(
                "captions_generate",
                {
                    "output_dir": str(output),
                    "job_state_path": str(job_path),
                    "preset": "yt_clean",
                    "ranges": [{"start_sec": 0.5, "end_sec": 2.6}],
                },
            )
            return health.data, presets.data, generated.data

    health, presets, generated = asyncio.run(_run())
    assert health["ok"] is True
    assert health["version"] == "1.0.0"
    assert health["vf_core_version"]
    assert health["preset_fonts_status"]
    assert len(presets["presets"]) == 3
    assert all(
        preset["orientation"] == "9:16"
        for preset in presets["presets"]
    )
    assert generated["ok"] is True
    assert generated["preset_used"] == "yt_clean"
    assert generated["chunk_count"] > 0
    assert generated["dialogue_count"] > 0
    assert not list(output.rglob("*.mp4"))
    report = validate_kdenlive_file(
        Path(generated["kdenlive_path"])
    )
    assert report["subtitle_file"] == Path(
        generated["ass_path"]
    ).resolve().as_posix()


def test_mcp_generate_structured_error(
    tmp_path: Path,
) -> None:
    job_path, _transcript_path, output = _caption_job(tmp_path)

    async def _run() -> dict:
        async with Client(mcp_server.mcp) as client:
            result = await client.call_tool(
                "captions_generate",
                {
                    "output_dir": str(output),
                    "job_state_path": str(job_path),
                    "preset": "bogus",
                },
            )
            return result.data

    payload = asyncio.run(_run())
    assert payload["ok"] is False
    assert payload["error_code"] == "unknown_caption_preset"
    assert payload["fix_hint"]


def test_cli_health_subprocess() -> None:
    result = subprocess.run(
        ["uv", "run", "vf-captions", "health"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    payload = json.loads(result.stdout)
    assert payload["ok"] is True
    assert payload["version"] == "1.0.0"
    assert "melt_ok" in payload
    assert "preset_fonts_status" in payload


def test_setup_local_preserves_vf_cut_and_agents(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    home = tmp_path / "home"
    home.mkdir()
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setenv("USERPROFILE", str(home))
    monkeypatch.setenv("APPDATA", str(home / "AppData" / "Roaming"))
    target = tmp_path / "project"
    target.mkdir()
    original_agents = "# existing vf-cut guide\n"
    (target / "AGENTS.md").write_text(
        original_agents,
        encoding="utf-8",
    )
    config = {
        "mcp": {
            "vf-cut": {
                "type": "local",
                "command": ["vf-cut-mcp"],
            }
        }
    }
    (target / "opencode.json").write_text(
        "\ufeff" + json.dumps(config),
        encoding="utf-8",
    )

    summary = setup_local.run(
        target,
        create=True,
        self_check=False,
    )
    assert summary["ok"] is True
    assert summary["backup"]
    persisted = json.loads(
        (target / "opencode.json").read_text(encoding="utf-8-sig")
    )
    assert "vf-cut" in persisted["mcp"]
    entry = persisted["mcp"]["vf-captions"]
    assert entry["type"] == "local"
    assert entry["enabled"] is True
    assert entry["environment"]["PYTHONUTF8"] == "1"
    assert entry["environment"]["PYTHONIOENCODING"] == "utf-8"
    assert (target / "AGENTS.md").read_text(encoding="utf-8") == (
        original_agents
    )
    assert (target / "VF_CAPTIONS_GUIDE.md").is_file()
    assert summary["vf_captions_guide"]
    assert not (target / "opencode.json").read_bytes().startswith(
        b"\xef\xbb\xbf"
    )

    global_dir = home / ".config" / "opencode"
    global_dir.mkdir(parents=True)
    with pytest.raises(
        setup_local.SetupError,
        match="global_config_forbidden",
    ):
        setup_local.run(global_dir, create=True, self_check=False)


def test_bat_installers_and_agents_contract() -> None:
    workspace = ROOT.parent
    install_wrapper = (ROOT / "instalar_vf_captions.bat").read_text(
        encoding="utf-8"
    )
    prepare_wrapper = (
        ROOT / "preparar_pasta_vf_captions.bat"
    ).read_text(encoding="utf-8")
    unified_install = (
        workspace / "instalar_vf_studio.bat"
    ).read_text(encoding="utf-8")
    unified_prepare = (
        workspace / "preparar_pasta_vf_studio.bat"
    ).read_text(encoding="utf-8")
    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for wrapper in (install_wrapper, prepare_wrapper):
        assert "v1.0.0" in wrapper
        assert "call" in wrapper.lower()
    assert "instalar_vf_studio.bat" in install_wrapper.lower()
    assert "preparar_pasta_vf_studio.bat" in prepare_wrapper.lower()

    lowered_install = unified_install.lower()
    assert 'set "pythonutf8=1"' in lowered_install
    assert 'set "pythonioencoding=utf-8"' in lowered_install
    assert "taskkill /f /im vf-captions-mcp.exe" in lowered_install
    assert "vf_studio_setup.py" in lowered_install
    assert "install" in lowered_install
    lowered_prepare = unified_prepare.lower()
    assert "%~1" in unified_prepare
    assert "set /p" in lowered_prepare
    assert "vf_studio_setup.py" in lowered_prepare
    assert "prepare" in lowered_prepare
    assert "pause" in lowered_prepare
    assert len(agents.splitlines()) <= 55
    for tool in (
        "captions_health",
        "captions_presets",
        "captions_generate",
        "captions_render",
    ):
        assert tool in agents
        assert tool in readme
    assert "2b" in agents
    assert "MP4" in agents or "mp4" in agents
    assert "ranges" in agents.lower()
    assert "16:9" in agents and "9:16" in agents
    assert "melt" in readme.lower()
