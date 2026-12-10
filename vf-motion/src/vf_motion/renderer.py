"""Frame-by-frame alpha WebM rendering via the local system browser."""

from __future__ import annotations

import subprocess
from pathlib import Path
from uuid import uuid4

from vf_core.browser import find_windows_browser
from vf_core.ffmpeg import (
    CoreMediaError,
    MediaProbe,
    find_ffmpeg,
    probe_media,
)
from vf_core.kdenlive import KdenliveCornersSpec


def perspective_preset_corners(
    preset: str,
    *,
    feather: float = 0.1,
) -> KdenliveCornersSpec:
    """Return fixed 2.5D corner presets (tilt_left / tilt_right)."""
    if preset == "tilt_left":
        return KdenliveCornersSpec(
            tl_x=0.12,
            tl_y=0.22,
            tr_x=0.88,
            tr_y=0.05,
            br_x=0.88,
            br_y=0.95,
            bl_x=0.12,
            bl_y=0.78,
            feather=feather,
        )
    if preset == "tilt_right":
        return KdenliveCornersSpec(
            tl_x=0.12,
            tl_y=0.05,
            tr_x=0.88,
            tr_y=0.22,
            br_x=0.88,
            br_y=0.78,
            bl_x=0.12,
            bl_y=0.95,
            feather=feather,
        )
    raise ValueError("unknown_perspective_preset")


def _webm_has_alpha(path: Path) -> bool:
    """Decode one frame with libvpx (native VP9 decoder drops alpha)."""
    try:
        probe = probe_media(path)
    except Exception:
        return False
    if not probe.has_video or probe.width <= 0 or probe.height <= 0:
        return False
    try:
        ffmpeg = find_ffmpeg()
        completed = subprocess.run(
            [
                ffmpeg,
                "-y",
                "-c:v",
                "libvpx-vp9",
                "-i",
                str(path),
                "-frames:v",
                "1",
                "-f",
                "rawvideo",
                "-pix_fmt",
                "rgba",
                "-",
            ],
            capture_output=True,
            timeout=120,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired):
        return False
    if completed.returncode != 0:
        return False
    expected = probe.width * probe.height * 4
    raw = completed.stdout[:expected]
    if len(raw) < expected:
        return False
    alpha = raw[3::4]
    return bool(alpha) and min(alpha) < 250


def _launch_browser(playwright: object, executable: Path) -> object:
    chromium = playwright.chromium  # type: ignore[attr-defined]
    return chromium.launch(
        executable_path=str(executable),
        headless=True,
        args=["--no-sandbox", "--disable-gpu"],
    )


def render_html_alpha_webm(
    html_content: str,
    output_webm: Path,
    *,
    width: int = 1920,
    height: int = 1080,
    fps: int = 30,
    duration_sec: float = 3.0,
) -> MediaProbe:
    """Render via worker thread when called inside an event loop."""
    import asyncio

    try:
        asyncio.get_running_loop()
    except RuntimeError:
        return _render_html_alpha_webm_sync(
            html_content,
            output_webm,
            width=width,
            height=height,
            fps=fps,
            duration_sec=duration_sec,
        )
    from concurrent.futures import ThreadPoolExecutor

    with ThreadPoolExecutor(max_workers=1) as executor:
        return executor.submit(
            _render_html_alpha_webm_sync,
            html_content,
            output_webm,
            width=width,
            height=height,
            fps=fps,
            duration_sec=duration_sec,
        ).result()


def _render_html_alpha_webm_sync(
    html_content: str,
    output_webm: Path,
    *,
    width: int = 1920,
    height: int = 1080,
    fps: int = 30,
    duration_sec: float = 3.0,
) -> MediaProbe:
    """Render HTML frames to an atomic VP9 yuva420p WebM with real alpha."""
    browser_path = find_windows_browser()
    if browser_path is None:
        raise CoreMediaError(
            "local Edge/Chrome browser not found",
            code="browser_not_found",
        )
    if width <= 0 or height <= 0 or fps <= 0 or duration_sec <= 0:
        raise ValueError("invalid_render_size")
    dest = Path(output_webm).expanduser()
    if dest.suffix.lower() != ".webm":
        dest = dest.with_suffix(".webm")
    dest.parent.mkdir(parents=True, exist_ok=True)
    temporary = dest.with_name(
        f".{dest.stem}.{uuid4().hex}.tmp.webm"
    )
    total_frames = max(1, int(round(duration_sec * fps)))
    ffmpeg = find_ffmpeg()
    process: subprocess.Popen[bytes] | None = None
    try:
        from playwright.sync_api import sync_playwright

        with sync_playwright() as playwright:
            browser = _launch_browser(playwright, browser_path)
            try:
                page = browser.new_page(
                    viewport={"width": int(width), "height": int(height)}
                )
                page.set_content(
                    html_content,
                    wait_until="domcontentloaded",
                )
                process = subprocess.Popen(
                    [
                        ffmpeg,
                        "-y",
                        "-f",
                        "image2pipe",
                        "-vcodec",
                        "png",
                        "-r",
                        str(int(fps)),
                        "-i",
                        "-",
                        "-c:v",
                        "libvpx-vp9",
                        "-pix_fmt",
                        "yuva420p",
                        "-auto-alt-ref",
                        "0",
                        "-b:v",
                        "0",
                        "-crf",
                        "30",
                        str(temporary),
                    ],
                    stdin=subprocess.PIPE,
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.PIPE,
                )
                assert process.stdin is not None
                for frame in range(total_frames):
                    page.evaluate(
                        "t => window.__vfSetTime(t)",
                        frame / float(fps),
                    )
                    png = page.screenshot(
                        type="png",
                        omit_background=True,
                    )
                    process.stdin.write(png)
                process.stdin.close()
                stderr = process.stderr.read() if process.stderr else b""
                return_code = process.wait(timeout=300)
                if return_code != 0:
                    raise CoreMediaError(
                        "alpha webm encode failed: "
                        + stderr.decode("utf-8", errors="replace")[-500:],
                        code="ffmpeg_failed",
                    )
            finally:
                browser.close()
        probe = probe_media(temporary)
        if not probe.has_video or not _webm_has_alpha(temporary):
            raise ValueError("invalid_alpha_webm")
        temporary.replace(dest)
        return probe_media(dest)
    finally:
        if process is not None and process.poll() is None:
            process.kill()
        temporary.unlink(missing_ok=True)


def capture_web_scroll_mp4(
    url: str,
    output_mp4: Path,
    *,
    width: int = 1280,
    height: int = 720,
    fps: int = 30,
    duration_sec: float = 5.0,
    scroll_speed_px_s: float = 120.0,
) -> MediaProbe:
    """Capture scrolling via worker thread inside event loops."""
    import asyncio

    try:
        asyncio.get_running_loop()
    except RuntimeError:
        return _capture_web_scroll_mp4_sync(
            url,
            output_mp4,
            width=width,
            height=height,
            fps=fps,
            duration_sec=duration_sec,
            scroll_speed_px_s=scroll_speed_px_s,
        )
    from concurrent.futures import ThreadPoolExecutor

    with ThreadPoolExecutor(max_workers=1) as executor:
        return executor.submit(
            _capture_web_scroll_mp4_sync,
            url,
            output_mp4,
            width=width,
            height=height,
            fps=fps,
            duration_sec=duration_sec,
            scroll_speed_px_s=scroll_speed_px_s,
        ).result()


def _capture_web_scroll_mp4_sync(
    url: str,
    output_mp4: Path,
    *,
    width: int = 1280,
    height: int = 720,
    fps: int = 30,
    duration_sec: float = 5.0,
    scroll_speed_px_s: float = 120.0,
) -> MediaProbe:
    """Capture a scrolling web page screenshot sequence to MP4."""
    browser_path = find_windows_browser()
    if browser_path is None:
        raise CoreMediaError(
            "local Edge/Chrome browser not found",
            code="browser_not_found",
        )
    if width <= 0 or height <= 0 or fps <= 0 or duration_sec <= 0:
        raise ValueError("invalid_render_size")
    dest = Path(output_mp4).expanduser()
    if dest.suffix.lower() != ".mp4":
        dest = dest.with_suffix(".mp4")
    dest.parent.mkdir(parents=True, exist_ok=True)
    temporary = dest.with_name(
        f".{dest.stem}.{uuid4().hex}.tmp.mp4"
    )
    total_frames = max(1, int(round(duration_sec * fps)))
    ffmpeg = find_ffmpeg()
    process: subprocess.Popen[bytes] | None = None
    try:
        from playwright.sync_api import sync_playwright

        with sync_playwright() as playwright:
            browser = _launch_browser(playwright, browser_path)
            try:
                page = browser.new_page(
                    viewport={"width": int(width), "height": int(height)}
                )
                page.goto(url, wait_until="domcontentloaded", timeout=30000)
                process = subprocess.Popen(
                    [
                        ffmpeg,
                        "-y",
                        "-f",
                        "image2pipe",
                        "-vcodec",
                        "png",
                        "-r",
                        str(int(fps)),
                        "-i",
                        "-",
                        "-c:v",
                        "libx264",
                        "-preset",
                        "ultrafast",
                        "-pix_fmt",
                        "yuv420p",
                        str(temporary),
                    ],
                    stdin=subprocess.PIPE,
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.PIPE,
                )
                assert process.stdin is not None
                for frame in range(total_frames):
                    moment = frame / float(fps)
                    page.evaluate(
                        "y => window.scrollTo(0, y)",
                        float(scroll_speed_px_s) * moment,
                    )
                    png = page.screenshot(type="png")
                    process.stdin.write(png)
                process.stdin.close()
                stderr = process.stderr.read() if process.stderr else b""
                return_code = process.wait(timeout=300)
                if return_code != 0:
                    raise CoreMediaError(
                        "web scroll encode failed: "
                        + stderr.decode("utf-8", errors="replace")[-500:],
                        code="ffmpeg_failed",
                    )
            finally:
                browser.close()
        probe = probe_media(temporary)
        if not probe.has_video:
            raise ValueError("invalid_scroll_mp4")
        temporary.replace(dest)
        return probe_media(dest)
    finally:
        if process is not None and process.poll() is None:
            process.kill()
        temporary.unlink(missing_ok=True)
