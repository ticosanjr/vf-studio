from __future__ import annotations

from pathlib import Path

import numpy as np
import pytest

from vf_cut import media, models, planner, render


def _plan(source: Path) -> models.CutPlan:
    info = media.probe_media(source)
    clips = [
        models.AtomicClip(
            clip_id=index,
            text=f"take {index}",
            start_sample=models.seconds_to_samples(0.2 + index * 0.6),
            end_sample=models.seconds_to_samples(0.55 + index * 0.6),
        )
        for index in range(16)
    ]
    return planner.build_plan(
        media=info,
        clips=clips,
        rms_db_10ms=np.full(int(round(info.duration_sec * 100)), -60.0),
        pad_before_ms=100,
        pad_after_ms=100,
        min_silence_ms=100,
        max_pause_ms=300,
    )


@pytest.mark.integration
def test_single_pass_preview_and_final_60fps(
    make_mp4,
    tmp_path: Path,
) -> None:
    source = make_mp4(
        seconds=10.0,
        size="1920x1080",
        fps=60,
        audio="sine",
    )
    plan = _plan(source)
    assert len(plan.segments) == 16

    preview_output = tmp_path / "preview 480.mp4"
    preview_work = tmp_path / "render preview"
    render.render_mp4(
        plan,
        preview_output,
        mode="preview",
        work_dir=preview_work,
        preview_height=480,
        preview_fps=30,
        preview_preset="p1",
        preview_cq=28,
        normalize_preview_audio=True,
        cleanup_temp=True,
    )

    preview = render.probe_stream_info(preview_output)
    assert preview.width > 0
    assert preview.height == 480
    assert (preview.fps_num, preview.fps_den) == (30, 1)
    assert abs(preview.video_duration - plan.edited_duration_sec) <= 0.04
    assert abs(preview.audio_duration - preview.video_duration) <= 0.04
    assert abs(preview.nb_frames - round(plan.edited_duration_sec * 30)) <= 1
    assert abs(preview.integrated_lufs - (-16.0)) <= 1.2
    assert not preview_work.exists()

    final_output = tmp_path / "final 1080.mp4"
    final_work = tmp_path / "render final"
    render.render_mp4(
        plan,
        final_output,
        mode="final",
        work_dir=final_work,
        cleanup_temp=True,
    )

    final = render.probe_stream_info(final_output)
    assert final.width == 1920
    assert final.height == 1080
    assert (final.fps_num, final.fps_den) == (60, 1)
    assert abs(final.video_duration - plan.edited_duration_sec) <= 0.04
    assert abs(final.audio_duration - final.video_duration) <= 0.04
    assert abs(final.nb_frames - round(plan.edited_duration_sec * 60)) <= 1
    assert abs(final.integrated_lufs - (-16.0)) <= 1.2
    assert final.true_peak <= -1.0
    assert not final_work.exists()
