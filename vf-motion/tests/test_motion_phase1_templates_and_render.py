from __future__ import annotations

import ast
import importlib.util
import subprocess
import sys
from pathlib import Path

import numpy as np
import pytest
from PIL import Image
from pydantic import ValidationError
from vf_core.browser import find_windows_browser
from vf_core.ffmpeg import CoreMediaError, find_ffmpeg, run_ffmpeg_safe

import vf_motion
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
from vf_motion.subject_matte import render_foreground_alpha_webm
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
