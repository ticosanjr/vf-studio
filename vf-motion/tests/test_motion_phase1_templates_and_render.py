from __future__ import annotations

import ast
import importlib.util
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
import pytest
from PIL import Image
from pydantic import ValidationError
from vf_core.browser import find_windows_browser
from vf_core.contracts import (
    AssetEntry,
    EditedSentence,
    EditedTranscript,
    EditedWord,
    StageManifest,
)
from vf_core.ffmpeg import (
    CoreMediaError,
    find_ffmpeg,
    probe_webm_has_alpha,
    run_ffmpeg_safe,
)

import vf_motion
import vf_motion.subject_matte as subject_matte
from vf_motion.camera_fx import (
    build_camera_fx_keyframes,
    suggest_camera_fx,
)
from vf_motion.models import (
    MotionGraphicSpec,
    MotionTemplateKind,
    Perspective25DSpec,
    TextBehindSpec,
)
from vf_motion.renderer import (
    perspective_preset_corners,
    render_html_alpha_webm,
)
from vf_motion.subject_matte import (
    matte_health_check,
    render_foreground_alpha_webm,
)
from vf_motion.templates import render_template

ROOT = Path(__file__).resolve().parents[1]
_ALLOWED_THIRD_PARTY = {
    "cv2",
    "fastmcp",
    "numpy",
    "PIL",
    "playwright",
    "pydantic",
    "vf_core",
    "rembg",
    "onnxruntime",
}

_ALL_KINDS: list[MotionTemplateKind] = [
    "kpi_counter",
    "bar_chart",
    "lower_third",
    "news_card",
    "kinetic_title",
    "callout_box",
]

_VALID_PARAMS: dict[str, dict] = {
    "kpi_counter": {
        "value_from": 0,
        "value_to": 42,
        "prefix": "R$ ",
        "suffix": "",
        "label": "receita",
        "accent_color": "#FFD60A",
    },
    "bar_chart": {
        "title": "Vendas",
        "bars": [
            {"label": "Jan", "value": 10},
            {"label": "Fev", "value": 20, "color": "#00C2FF"},
        ],
    },
    "lower_third": {
        "name": "Ana Silva",
        "role": "Especialista",
        "accent_color": "#FFD60A",
    },
    "news_card": {
        "source": "VF NEWS",
        "headline": "Mercado em alta",
        "highlight": "hoje",
        "accent_color": "#FFD60A",
    },
    "kinetic_title": {
        "title": "Título Grande",
        "subtitle": "subtítulo aqui",
        "accent_color": "#FFD60A",
    },
    "callout_box": {
        "badge": "NOVO",
        "text": "Veja este detalhe importante",
        "position": "top_right",
        "accent_color": "#FFD60A",
    },
}


def test_motion_isolated_from_sibling_packages() -> None:
    source_dir = Path(vf_motion.__file__).parent
    for path in sorted(source_dir.rglob("*.py")):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            modules: list[str] = []
            if isinstance(node, ast.Import):
                modules = [alias.name for alias in node.names]
            elif (
                isinstance(node, ast.ImportFrom)
                and node.module
                and node.level == 0
            ):
                modules = [node.module]
            for module in modules:
                top = module.split(".", 1)[0]
                assert top not in {
                    "vf_cut",
                    "vf_captions",
                    "vf_broll",
                    "vf_audio",
                    "vf_shorts",
                }
                assert (
                    top in sys.stdlib_module_names
                    or top in _ALLOWED_THIRD_PARTY
                ), f"{path}:{module}"


def test_all_templates_offline_with_virtual_clock() -> None:
    for kind in _ALL_KINDS:
        html = render_template(
            kind,
            _VALID_PARAMS[kind],
            width=640,
            height=360,
            duration_sec=2.0,
        )
        assert "window.__vfSetTime" in html
        assert "background: transparent" in html
        assert "http://" not in html
        assert "https://" not in html
        assert "cdn" not in html.lower()
        assert "requestAnimationFrame" not in html


def test_templates_are_responsive_portrait_9x16() -> None:
    for kind in _ALL_KINDS:
        portrait = render_template(
            kind,
            _VALID_PARAMS[kind],
            width=1080,
            height=1920,
            duration_sec=2.0,
        )
        assert "stage portrait" in portrait
        assert ".stage.portrait" in portrait
        assert "window.__vfSetTime" in portrait

        landscape = render_template(
            kind,
            _VALID_PARAMS[kind],
            width=1920,
            height=1080,
            duration_sec=2.0,
        )
        assert "stage portrait" not in landscape


def test_render_portrait_alpha_webm_real_browser(
    tmp_path: Path,
) -> None:
    if find_windows_browser() is None:
        pytest.skip("no local Edge/Chrome browser found")
    html_content = render_template(
        "kpi_counter",
        _VALID_PARAMS["kpi_counter"],
        width=1080,
        height=1920,
        duration_sec=1.0,
    )
    output = tmp_path / "kpi_portrait.webm"
    probe = render_html_alpha_webm(
        html_content,
        output,
        width=1080,
        height=1920,
        fps=10,
        duration_sec=1.0,
    )
    assert (probe.width, probe.height) == (1080, 1920)
    frame = _extract_png_rgba(output, 0.5, tmp_path)
    assert frame.shape == (1920, 1080, 4)
    assert int(frame[:, :, 3].min()) == 0


def test_template_escapes_xss_text() -> None:
    html = render_template(
        "kinetic_title",
        {
            "title": "<script>alert(1)</script>",
            "subtitle": "<img src=x onerror=alert(2)>",
            "accent_color": "#FFD60A",
        },
    )
    assert "<script>alert(1)</script>" not in html
    assert "&lt;script&gt;alert(1)&lt;/script&gt;" in html
    assert "<img src=x onerror=alert(2)>" not in html


def test_graphic_spec_validation() -> None:
    spec = MotionGraphicSpec(
        template="bar_chart",
        params=_VALID_PARAMS["bar_chart"],
    )
    assert spec.duration_sec == 3.5
    with pytest.raises(ValidationError):
        MotionGraphicSpec(
            template="bar_chart",
            params={"title": "Vazio", "bars": []},
        )
    with pytest.raises(ValidationError):
        MotionGraphicSpec(template="kpi_counter", params={})
    with pytest.raises(ValueError, match="unknown_motion_template"):
        render_template(
            "nope",  # type: ignore[arg-type]
            {},
        )


def test_perspective_presets() -> None:
    left = perspective_preset_corners("tilt_left")
    right = perspective_preset_corners("tilt_right")
    assert (left.tl_x, left.tl_y) == (0.12, 0.22)
    assert (left.tr_x, left.tr_y) == (0.88, 0.05)
    assert (right.tl_y, right.bl_y) == (0.05, 0.95)
    assert left.feather == 0.1
    with pytest.raises(ValueError, match="unknown_perspective_preset"):
        perspective_preset_corners("spin")
    custom = Perspective25DSpec(preset="custom", corners=left)
    assert custom.corners is not None
    with pytest.raises(ValidationError):
        Perspective25DSpec(preset="custom")
    with pytest.raises(ValueError, match="matte_window_too_long"):
        TextBehindSpec(
            start_sec=0.0,
            end_sec=12.0,
            text="Título longo demais",
        )


def _extract_png_rgba(
    video: Path,
    seconds: float,
    tmp_path: Path,
) -> np.ndarray:
    ffmpeg = find_ffmpeg()
    raw = tmp_path / f"alpha-{seconds:.2f}.png"
    subprocess.run(
        [
            ffmpeg,
            "-y",
            "-c:v",
            "libvpx-vp9",
            "-i",
            str(video),
            "-ss",
            str(seconds),
            "-frames:v",
            "1",
            str(raw),
        ],
        check=True,
        capture_output=True,
        timeout=60,
    )
    with Image.open(raw) as image:
        return np.asarray(image.convert("RGBA"))


def test_render_html_alpha_webm_real_browser(tmp_path: Path) -> None:
    if find_windows_browser() is None:
        pytest.skip("no local Edge/Chrome browser found")
    html_content = render_template(
        "kpi_counter",
        _VALID_PARAMS["kpi_counter"],
        width=640,
        height=360,
        duration_sec=2.0,
    )
    output = tmp_path / "kpi.webm"
    probe = render_html_alpha_webm(
        html_content,
        output,
        width=640,
        height=360,
        fps=10,
        duration_sec=2.0,
    )
    assert probe.has_video is True
    # ffprobe reports yuv420p + alpha_mode=1 for VP9a; alpha is
    # verified by decoding with libvpx in _extract_png_rgba below
    assert probe.pix_fmt in {"yuva420p", "yuv420p"}
    early = _extract_png_rgba(output, 0.2, tmp_path)
    late = _extract_png_rgba(output, 1.2, tmp_path)
    assert early.shape == late.shape == (360, 640, 4)
    assert int(early[:, :, 3].min()) == 0
    assert int(early[:, :, 3].max()) > 50
    assert int(late[:, :, 3].max()) > 200
    diff = np.abs(
        early.astype(np.int16) - late.astype(np.int16)
    ).max(axis=2)
    assert float((diff > 10).mean()) > 0.001


def test_render_without_browser_fails_closed(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(
        "vf_motion.renderer.find_windows_browser",
        lambda: None,
    )
    with pytest.raises(CoreMediaError, match="browser"):
        try:
            render_html_alpha_webm(
                "<html></html>",
                tmp_path / "x.webm",
            )
        except CoreMediaError as exc:
            assert exc.code == "browser_not_found"
            raise


def _make_blue_video(path: Path) -> Path:
    ffmpeg = find_ffmpeg()
    path.parent.mkdir(parents=True, exist_ok=True)
    run_ffmpeg_safe(
        [
            ffmpeg,
            "-y",
            "-f",
            "lavfi",
            "-i",
            "color=c=blue:s=320x180:d=3:r=30",
            "-f",
            "lavfi",
            "-i",
            "sine=frequency=440:sample_rate=48000:duration=3",
            "-shortest",
            "-c:v",
            "libx264",
            "-preset",
            "ultrafast",
            "-pix_fmt",
            "yuv420p",
            "-c:a",
            "aac",
            str(path),
        ],
        timeout=120.0,
        stage="motion_matte_video",
    )
    return path


def test_foreground_matte_with_segment_fn(tmp_path: Path) -> None:
    video = _make_blue_video(tmp_path / "presenter.mp4")

    def segment(frame: np.ndarray) -> np.ndarray:
        mask = np.zeros(frame.shape[:2], dtype=np.uint8)
        mask[45:135, 80:240] = 255
        return mask

    output = tmp_path / "foreground.webm"
    probe = render_foreground_alpha_webm(
        video,
        0.0,
        1.0,
        output,
        fps=10,
        segment_frame_fn=segment,
    )
    assert probe.has_video is True
    assert probe.pix_fmt in {"yuva420p", "yuv420p"}
    frame = _extract_png_rgba(output, 0.2, tmp_path)
    assert int(frame[90, 160, 3]) > 200
    assert int(frame[5, 5, 3]) == 0

    with pytest.raises(ValueError, match="matte_window_too_long"):
        render_foreground_alpha_webm(
            video,
            0.0,
            12.0,
            tmp_path / "too_long.webm",
            segment_frame_fn=segment,
        )


def test_foreground_matte_missing_dependency_fails_closed(
    tmp_path: Path,
) -> None:
    if importlib.util.find_spec("rembg") is not None:
        pytest.skip("rembg installed; missing-dependency path not testable")
    video = _make_blue_video(tmp_path / "presenter2.mp4")
    with pytest.raises(RuntimeError, match="matte_dependency_missing"):
        render_foreground_alpha_webm(
            video,
            0.0,
            1.0,
            tmp_path / "nope.webm",
        )


def test_matte_timeout_slow_segment_fn(tmp_path: Path) -> None:
    video = _make_blue_video(tmp_path / "slow_presenter.mp4")

    def slow_segment(frame: np.ndarray) -> np.ndarray:
        time.sleep(1.0)
        return np.zeros(frame.shape[:2], dtype=np.uint8)

    started = time.monotonic()
    with pytest.raises(TimeoutError, match="matte_timeout"):
        render_foreground_alpha_webm(
            video,
            0.0,
            1.0,
            tmp_path / "slow.webm",
            fps=10,
            segment_frame_fn=slow_segment,
            timeout_sec=0.5,
        )
    assert time.monotonic() - started < 2.0


def test_matte_init_timeout_slow_session_creation(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    video = _make_blue_video(tmp_path / "init_presenter.mp4")
    # The rembg session now runs in a killable subprocess worker, so
    # the fake must be importable by that subprocess via PYTHONPATH.
    fake_dir = tmp_path / "fake_rembg_pkg"
    fake_dir.mkdir()
    (fake_dir / "rembg.py").write_text(
        "\n".join(
            [
                "import time",
                "",
                "def new_session(_name):",
                "    time.sleep(2.0)",
                "    return object()",
                "",
                "def remove(*args, **kwargs):",
                "    return None",
            ]
        )
        + "\n",
        encoding="utf-8",
    )
    monkeypatch.setenv("PYTHONPATH", str(fake_dir))

    started = time.monotonic()
    with pytest.raises(TimeoutError, match="matte_timeout"):
        render_foreground_alpha_webm(
            video,
            0.0,
            1.0,
            tmp_path / "init.webm",
            fps=10,
            init_timeout_sec=0.2,
            allow_matte_download=True,
        )
    assert time.monotonic() - started < 2.0


def test_matte_downscale_640_keeps_original_dimensions(
    tmp_path: Path,
) -> None:
    path = tmp_path / "big_presenter.mp4"
    run_ffmpeg_safe(
        [
            find_ffmpeg(),
            "-y",
            "-f",
            "lavfi",
            "-i",
            "color=c=blue:s=1280x720:d=1:r=10",
            "-c:v",
            "libx264",
            "-preset",
            "ultrafast",
            "-pix_fmt",
            "yuv420p",
            str(path),
        ],
        timeout=120.0,
        stage="motion_matte_big_video",
    )
    seen_shapes: list[tuple[int, ...]] = []

    def segment(frame: np.ndarray) -> np.ndarray:
        seen_shapes.append(frame.shape)
        mask = np.zeros(frame.shape[:2], dtype=np.uint8)
        mask[90:270, 200:440] = 255
        return mask

    output = tmp_path / "big_foreground.webm"
    probe = render_foreground_alpha_webm(
        path,
        0.0,
        1.0,
        output,
        fps=10,
        segment_frame_fn=segment,
    )
    assert probe.width == 1280
    assert probe.height == 720
    assert seen_shapes
    assert all(shape == (360, 640, 3) for shape in seen_shapes)
    frame = _extract_png_rgba(output, 0.2, tmp_path)
    assert frame.shape == (720, 1280, 4)
    assert int(frame[360, 640, 3]) > 200
    assert int(frame[5, 5, 3]) == 0


def test_motion_render_timeout_is_fast_and_typed(tmp_path: Path) -> None:
    if find_windows_browser() is None:
        pytest.skip("no local Edge/Chrome browser found")
    html_content = render_template(
        "kinetic_title",
        {"title": "Timeout"},
        width=320,
        height=180,
        duration_sec=2.0,
    )
    started = time.monotonic()
    with pytest.raises(TimeoutError, match="motion_render_timeout"):
        render_html_alpha_webm(
            html_content,
            tmp_path / "slow.webm",
            width=320,
            height=180,
            fps=10,
            duration_sec=5.0,
            timeout_sec=0.5,
        )
    assert time.monotonic() - started < 10.0


def test_matte_health_check_never_downloads() -> None:
    payload = matte_health_check(smoke_test=True)
    assert set(payload) >= {
        "ok",
        "rembg_available",
        "onnxruntime_available",
        "model_cached",
        "model_path",
        "smoke_tested",
    }
    assert payload["model_path"].endswith("u2net_human_seg.onnx")
    if not payload["model_cached"]:
        assert payload["smoke_tested"] is False
        assert payload["smoke_error"] == "matte_not_ready"


def test_camera_fx_keyframes_shapes() -> None:
    width, height, frames = 1280, 720, 90

    def widths(effect: str) -> list[int]:
        return [
            int(item["width"])
            for item in build_camera_fx_keyframes(
                effect,  # type: ignore[arg-type]
                duration_frames=frames,
                width=width,
                height=height,
            )
        ]

    zoom_in = widths("zoom_in")
    assert zoom_in[0] == width
    assert zoom_in[-1] == int(round(width * 1.12))
    zoom_out = widths("zoom_out")
    assert zoom_out[0] == int(round(width * 1.12))
    assert zoom_out[-1] == width
    punch_in = widths("punch_in")
    assert punch_in[0] == width
    assert max(punch_in) == int(round(width * 1.14))
    assert punch_in[-1] == width
    punch_out = widths("punch_out")
    assert punch_out[0] == int(round(width * 1.14))
    assert punch_out[-1] == width
    drift = build_camera_fx_keyframes(
        "drift_pan",
        duration_frames=frames,
        width=width,
        height=height,
    )
    assert {int(item["width"]) for item in drift} == {
        int(round(width * 1.06))
    }
    assert int(drift[0]["x"]) > int(drift[-1]["x"])
    for item in drift:
        assert int(item["x"]) <= 0
        assert int(item["x"]) + int(item["width"]) >= width
    all_kfs = build_camera_fx_keyframes(
        "zoom_in", duration_frames=frames, width=width, height=height
    )
    offsets = [int(item["frame_offset"]) for item in all_kfs]
    assert offsets == sorted(set(offsets))
    assert offsets[-1] <= frames - 1


def _fx_sentence(
    sentence_id: int,
    start: float,
    text: str,
) -> EditedSentence:
    tokens = text.split()
    share = 4.0 / len(tokens)
    return EditedSentence(
        id=sentence_id,
        edited_start_sec=start,
        edited_end_sec=start + 4.0,
        source_start_sec=start,
        source_end_sec=start + 4.0,
        text=text,
        words=[
            EditedWord(
                word=token,
                edited_start_sec=start + index * share,
                edited_end_sec=start + (index + 1) * share,
                source_start_sec=start + index * share,
                source_end_sec=start + (index + 1) * share,
            )
            for index, token in enumerate(tokens)
        ],
    )


def _fx_transcript(
    specs: list[tuple[float, str]],
    *,
    duration: float,
) -> EditedTranscript:
    return EditedTranscript(
        source_video="/tmp/source.mp4",
        width=1280,
        height=720,
        fps_num=30,
        fps_den=1,
        edited_duration_sec=duration,
        sentences=[
            _fx_sentence(index, start, text)
            for index, (start, text) in enumerate(specs)
        ],
    )


def _broll_manifest(
    assets: list[tuple[float, float, bool]],
) -> StageManifest:
    return StageManifest(
        stage="broll",
        base_video="/tmp/source.mp4",
        assets=[
            AssetEntry(
                asset_id=f"broll_{index}",
                stage="broll",
                kind="video",
                path="/tmp/broll.mp4",
                start_sec=start,
                end_sec=end,
                duration_sec=end - start,
                approved=approved,
            )
            for index, (start, end, approved) in enumerate(assets)
        ],
        created_at_utc="2026-12-10T00:00:00Z",
    )


def test_suggest_camera_fx_rules_and_broll_avoidance() -> None:
    transcript = _fx_transcript(
        [
            (0.0, "gancho inicial forte aqui"),
            (20.0, "mas o segredo revela um erro"),
            (45.0, "sao 42 itens finais agora"),
            (75.0, "pergunta importante para voce?"),
            (110.0, "em resumo e isso tudo"),
            (140.0, "fechamento final obrigado"),
        ],
        duration=150.0,
    )
    broll = _broll_manifest(
        [
            (75.0, 79.0, True),
            (20.0, 24.0, False),
        ]
    )

    suggestions = suggest_camera_fx(transcript, broll_manifest=broll)

    by_start = {round(item.start_sec): item.effect for item in suggestions}
    assert by_start[0] == "punch_in"
    assert by_start[20] == "zoom_in"
    assert by_start[45] == "punch_in"
    assert 75 not in by_start
    assert by_start[110] == "zoom_out"
    assert by_start[140] == "zoom_out"


def test_suggest_camera_fx_all_broll_covered_returns_empty() -> None:
    transcript = _fx_transcript(
        [
            (0.0, "linha calma continua aqui"),
            (4.0, "linha calma continua sempre"),
            (8.0, "linha calma continua ainda"),
        ],
        duration=12.0,
    )
    broll = _broll_manifest([(0.0, 12.0, True)])

    assert suggest_camera_fx(transcript, broll_manifest=broll) == []


def test_suggest_camera_fx_drift_pan_on_continuous_speech() -> None:
    specs = [
        (100.0 + index * 4.0, "linha calma continua sempre")
        for index in range(11)
    ]
    transcript = _fx_transcript(specs, duration=150.0)

    suggestions = suggest_camera_fx(transcript)

    effects = [item.effect for item in suggestions]
    assert "drift_pan" in effects
    drift = next(item for item in suggestions if item.effect == "drift_pan")
    assert drift.start_sec == pytest.approx(100.0)
    assert drift.end_sec > drift.start_sec + 25.0


def test_matte_preflight_not_cached_fails_fast(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    video = _make_blue_video(tmp_path / "preflight.mp4")
    monkeypatch.setattr(
        subject_matte, "_rembg_available", lambda: True
    )
    monkeypatch.setattr(
        subject_matte, "matte_model_cached", lambda: False
    )
    started = time.monotonic()
    with pytest.raises(
        FileNotFoundError, match="matte_model_not_cached"
    ):
        render_foreground_alpha_webm(
            video,
            0.0,
            1.0,
            tmp_path / "preflight.webm",
            fps=10,
        )
    assert time.monotonic() - started < 0.5


def test_matte_worker_timeout_kills_subprocess(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    video = _make_blue_video(tmp_path / "worker_slow.mp4")
    fake_dir = tmp_path / "fake_rembg_slow"
    fake_dir.mkdir()
    (fake_dir / "rembg.py").write_text(
        "\n".join(
            [
                "import time",
                "",
                "def new_session(_name):",
                "    return object()",
                "",
                "def remove(*args, **kwargs):",
                "    time.sleep(5.0)",
                "    return None",
            ]
        )
        + "\n",
        encoding="utf-8",
    )
    monkeypatch.setenv("PYTHONPATH", str(fake_dir))
    started = time.monotonic()
    with pytest.raises(TimeoutError, match="matte_timeout"):
        render_foreground_alpha_webm(
            video,
            0.0,
            1.0,
            tmp_path / "worker_slow.webm",
            fps=10,
            timeout_sec=0.5,
            init_timeout_sec=10.0,
            allow_matte_download=True,
        )
    assert time.monotonic() - started < 2.0


def test_render_html_alpha_webm_fps_cap_and_has_alpha(
    tmp_path: Path,
) -> None:
    if find_windows_browser() is None:
        pytest.skip("no local Edge/Chrome browser found")
    html_content = render_template(
        "kinetic_title",
        {"title": "Cap"},
        width=320,
        height=180,
        duration_sec=1.0,
    )
    output = tmp_path / "capped.webm"
    probe = render_html_alpha_webm(
        html_content,
        output,
        width=320,
        height=180,
        fps=60,
        duration_sec=1.0,
    )
    assert probe.fps_den > 0
    assert probe.fps_num / probe.fps_den <= 30.0
    assert probe.total_frames <= 31
    assert probe_webm_has_alpha(output) is True
