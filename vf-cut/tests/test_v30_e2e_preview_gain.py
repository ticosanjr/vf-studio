from __future__ import annotations

import asyncio
import subprocess
from pathlib import Path

import numpy as np
import pytest
from fastmcp import Client

from vf_cut import mcp_server, media, models, planner, render


def test_mux_injects_audio_filter_before_aac(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    captured: list[str] = []

    def fake_run(command, **kwargs):
        captured.extend(str(item) for item in command)
        return None

    monkeypatch.setattr(render, "find_ffmpeg", lambda: "ffmpeg")
    monkeypatch.setattr(render, "_run", fake_run)

    render._mux(
        tmp_path / "video.mp4",
        tmp_path / "audio.wav",
        tmp_path / "out.mp4",
        bitrate="128k",
        audio_filter="volume=4.00dB,alimiter=limit=0.841395:level=false",
    )

    assert "-af" in captured
    filter_index = captured.index("-af")
    assert captured[filter_index + 1] == (
        "volume=4.00dB,alimiter=limit=0.841395:level=false"
    )
    assert captured.index("-af") < captured.index("-c:a")


@pytest.mark.integration
def test_preview_gain_reaches_minus_16_lufs_without_second_pass(
    make_mp4,
    tmp_path: Path,
) -> None:
    source = make_mp4("preview_gain_source.mp4", seconds=3.0)
    info = media.probe_media(source)
    input_lufs, _ = media.measure_loudness_details(source)
    clip = models.AtomicClip(
        clip_id=0,
        text="tom",
        start_sample=models.seconds_to_samples(0.1),
        end_sample=models.seconds_to_samples(2.9),
    )
    plan = planner.build_plan(
        media=info,
        clips=[clip],
        rms_db_10ms=np.full(int(round(info.duration_sec * 100)), -60.0),
        pad_before_ms=50,
        pad_after_ms=50,
    )
    output = tmp_path / "preview_gain.mp4"

    render.render_mp4(
        plan,
        output,
        mode="preview",
        work_dir=tmp_path / "work",
        preview_height=360,
        preview_fps=30,
        normalize_preview_audio=False,
        preview_gain_db=-16.0 - input_lufs,
    )

    preview = render.probe_stream_info(output)
    assert abs(preview.integrated_lufs - (-16.0)) <= 1.8
    assert abs(preview.video_duration - preview.audio_duration) <= 0.05


@pytest.mark.integration
def test_full_v3_pipeline_with_real_ffmpeg_and_preview_gain(
    make_mp4,
    tmp_path: Path,
) -> None:
    source_video = make_mp4(
        "e2e_v3.mp4",
        seconds=12.0,
        size="640x360",
        audio="flite",
        text=(
            "the final tests are all cities and the lists are complete"
        ),
    )
    video = tmp_path / "e2e_v3_padded.mp4"
    subprocess.run(
        [
            "ffmpeg",
            "-hide_banner",
            "-loglevel",
            "error",
            "-y",
            "-i",
            str(source_video),
            "-c:v",
            "copy",
            "-af",
            "apad=whole_dur=12",
            "-t",
            "12",
            "-c:a",
            "aac",
            str(video),
        ],
        check=True,
    )
    work = tmp_path / "work"
    exports = tmp_path / "exports"

    async def run() -> tuple[dict, dict, dict, dict, dict]:
        async with Client(mcp_server.mcp) as client:
            health = await client.call_tool(
                "cut_health", {"work_dir": str(work)}
            )
            analyze = await client.call_tool(
                "cut_analyze",
                {
                    "video_path": str(video),
                    "work_dir": str(work),
                    "language": "en",
                    "model_size": "tiny",
                    "force": True,
                },
            )
            transcript = await client.call_tool(
                "cut_transcript",
                {
                    "work_dir": str(work),
                    "offset": 0,
                    "limit": 40,
                    "overlap": 5,
                },
            )
            plan = await client.call_tool(
                "cut_plan",
                {
                    "work_dir": str(work),
                    "aggressiveness": "balanced",
                    "cut_mode": "hard",
                    "discard_clip_ids": [],
                    "confirm_keep_clip_ids": [],
                    "update_mode": "replace",
                    "verify_audio": True,
                },
            )
            export = await client.call_tool(
                "cut_export",
                {
                    "work_dir": str(work),
                    "output_dir": str(exports),
                    "targets": [
                        "preview",
                        "resolve",
                        "premiere",
                        "kdenlive",
                        "recut",
                    ],
                    "preview_height": 360,
                    "preview_fps": 30,
                },
            )
            return (
                health.data,
                analyze.data,
                transcript.data,
                plan.data,
                export.data,
            )

    health, analyze, transcript, plan, export = asyncio.run(run())

    assert health["ok"] is True
    assert health["vad_ok"] is True
    assert health["vad"]["checked_non_empty"] is True
    assert analyze["ok"] is True
    assert analyze["clip_count"] >= 1
    assert analyze["clip_count"] <= 6
    assert transcript["clips"]
    assert all("word_count" in clip for clip in transcript["clips"])
    assert transcript["read_progress"]["complete"] is True
    assert plan["ok"] is True
    assert plan["repetition_gate_passed"] is True
    assert plan["risky_cuts_count"] == 0
    assert plan["retake_issues_count"] == 0
    assert plan["applied_trims"] == []
    assert plan["long_silent_gaps"] == []
    assert plan["stats"]["rms_protected_edges"] >= 1
    assert (work / "dropped_clips_diff.md").is_file()
    review = (work / "review_script.md").read_text(encoding="utf-8")
    assert "## Blocos Sem Texto (Conferir)" in review
    assert "## Reinícios Internos (Revisar no Recut)" in review
    assert "C?" not in review
    assert export["ok"] is True
    outputs = {item["target"]: item for item in export["outputs"]}
    assert set(outputs) == {
        "preview",
        "resolve",
        "premiere",
        "kdenlive",
        "recut",
    }
    assert all(item["valid"] is True for item in outputs.values())
    assert outputs["recut"]["recut_saved_beside_source"] is True
    preview = render.probe_stream_info(outputs["preview"]["path"])
    assert abs(preview.integrated_lufs - (-16.0)) <= 1.8
    assert abs(preview.video_duration - preview.audio_duration) <= 0.05
    assert Path(str(outputs["recut"]["path"])).is_file()
