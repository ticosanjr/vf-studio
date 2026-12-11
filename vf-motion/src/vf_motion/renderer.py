"""Frame-by-frame alpha WebM rendering via the local system browser."""

from __future__ import annotations

import asyncio
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any
from uuid import uuid4

from vf_core.browser import find_windows_browser
from vf_core.ffmpeg import (
    CoreMediaError,
    MediaProbe,
    find_ffmpeg,
    kill_process_tree,
    probe_media,
    probe_webm_has_alpha,
)
from vf_core.kdenlive import KdenliveCornersSpec
from vf_core.progress import TaskProgress, compute_task_timeout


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
    """Compatibility wrapper over ``vf_core.probe_webm_has_alpha``."""
    return probe_webm_has_alpha(path)


_kill_process_tree = kill_process_tree


def _render_budget(
    total_frames: int,
    timeout_sec: float | None,
) -> float:
    if timeout_sec is not None:
        return float(timeout_sec)
    return compute_task_timeout(
        total_frames,
        base_sec=30.0,
        per_unit_sec=0.5,
        max_sec=240.0,
    )


def _launch_browser(playwright: object, executable: Path) -> object:
    chromium = playwright.chromium  # type: ignore[attr-defined]
    return chromium.launch(
        executable_path=str(executable),
        headless=True,
        args=["--no-sandbox", "--disable-gpu"],
    )


def _has_running_loop() -> bool:
    try:
        asyncio.get_running_loop()
    except RuntimeError:
        return False
    return True


class MotionBrowserSession:
    """One Playwright browser reused across multiple graphic renders.

    When entered from a thread with a running asyncio event loop
    (e.g. a FastMCP coroutine), launch, renders and close all run
    on a single dedicated worker thread -- the Playwright Sync API
    is not safe to drive from an event-loop thread. Without a
    running loop everything runs on the calling thread directly.
    """

    def __init__(self, *, browser_path: Path | None = None) -> None:
        self._browser_path = browser_path
        self._playwright_cm: Any = None
        self.browser: Any = None
        self._executor: ThreadPoolExecutor | None = None

    def _enter_sync(self) -> MotionBrowserSession:
        from playwright.sync_api import sync_playwright

        executable = self._browser_path or find_windows_browser()
        if executable is None:
            raise CoreMediaError(
                "local Edge/Chrome browser not found",
                code="browser_not_found",
            )
        self._playwright_cm = sync_playwright()
        playwright = self._playwright_cm.__enter__()
        self.browser = _launch_browser(playwright, executable)
        return self

    def _exit_sync(self) -> None:
        try:
            if self.browser is not None:
                try:
                    self.browser.close()
                except Exception:
                    pass
                self.browser = None
        finally:
            if self._playwright_cm is not None:
                try:
                    self._playwright_cm.__exit__(None, None, None)
                except Exception:
                    pass
                self._playwright_cm = None

    def _call_on_session_thread(self, func: Any, *args: Any, **kwargs: Any) -> Any:
        if self._executor is None:
            return func(*args, **kwargs)
        return self._executor.submit(func, *args, **kwargs).result()

    def __enter__(self) -> MotionBrowserSession:
        if not _has_running_loop():
            return self._enter_sync()
        self._executor = ThreadPoolExecutor(
            max_workers=1,
            thread_name_prefix="vf-motion-browser",
        )
        try:
            return self._executor.submit(self._enter_sync).result()
        except BaseException:
            self._executor.shutdown(wait=True)
            self._executor = None
            raise

    def __exit__(self, *_exc: Any) -> bool:
        executor = self._executor
        try:
            if executor is None:
                self._exit_sync()
            else:
                executor.submit(self._exit_sync).result()
        finally:
            if executor is not None:
                self._executor = None
                executor.shutdown(wait=True)
        return False


def render_html_alpha_webm(
    html_content: str,
    output_webm: Path,
    *,
    width: int = 1920,
    height: int = 1080,
    fps: int = 30,
    duration_sec: float = 3.0,
    timeout_sec: float | None = None,
    progress_dir: Path | None = None,
    browser: Any = None,
) -> MediaProbe:
    """Render via worker thread when called inside an event loop."""
    if isinstance(browser, MotionBrowserSession):
        return browser._call_on_session_thread(
            _render_html_alpha_webm_sync,
            html_content,
            output_webm,
            width=width,
            height=height,
            fps=fps,
            duration_sec=duration_sec,
            timeout_sec=timeout_sec,
            progress_dir=progress_dir,
            browser=browser.browser,
        )
    if browser is not None:
        # A shared session browser must stay on its creating thread.
        return _render_html_alpha_webm_sync(
            html_content,
            output_webm,
            width=width,
            height=height,
            fps=fps,
            duration_sec=duration_sec,
            timeout_sec=timeout_sec,
            progress_dir=progress_dir,
            browser=browser,
        )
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
            timeout_sec=timeout_sec,
            progress_dir=progress_dir,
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
            timeout_sec=timeout_sec,
            progress_dir=progress_dir,
        ).result()


def _render_html_alpha_webm_sync(
    html_content: str,
    output_webm: Path,
    *,
    width: int = 1920,
    height: int = 1080,
    fps: int = 30,
    duration_sec: float = 3.0,
    timeout_sec: float | None = None,
    progress_dir: Path | None = None,
    browser: Any = None,
) -> MediaProbe:
    """Render HTML frames to an atomic VP9 yuva420p WebM with real alpha."""
    browser_path: Path | None = None
    if browser is None:
        browser_path = find_windows_browser()
        if browser_path is None:
            raise CoreMediaError(
                "local Edge/Chrome browser not found",
                code="browser_not_found",
            )
    if width <= 0 or height <= 0 or fps <= 0 or duration_sec <= 0:
        raise ValueError("invalid_render_size")
    effective_fps = min(int(fps), 30)
    dest = Path(output_webm).expanduser()
    if dest.suffix.lower() != ".webm":
        dest = dest.with_suffix(".webm")
    dest.parent.mkdir(parents=True, exist_ok=True)
    temporary = dest.with_name(
        f".{dest.stem}.{uuid4().hex}.tmp.webm"
    )
    total_frames = max(1, int(round(duration_sec * effective_fps)))
    budget = _render_budget(total_frames, timeout_sec)
    deadline = time.monotonic() + budget
    progress = TaskProgress(
        progress_dir if progress_dir is not None else dest.parent,
        "motion_render",
        total_frames,
    )
    progress.update(0, "motion_render_start")

    def _check_deadline() -> None:
        if time.monotonic() > deadline:
            raise TimeoutError("motion_render_timeout")

    ffmpeg = find_ffmpeg()
    process: subprocess.Popen[bytes] | None = None
    try:
        from contextlib import nullcontext

        from playwright.sync_api import sync_playwright

        owns_browser = browser is None
        playwright_cm = (
            sync_playwright() if owns_browser else nullcontext()
        )
        with playwright_cm as playwright:
            if owns_browser:
                assert browser_path is not None
                browser = _launch_browser(playwright, browser_path)
            try:
                _check_deadline()
                page = browser.new_page(
                    viewport={"width": int(width), "height": int(height)}
                )
                page.set_default_timeout(15000)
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
                        str(int(effective_fps)),
                        "-i",
                        "-",
                        "-c:v",
                        "libvpx-vp9",
                        "-pix_fmt",
                        "yuva420p",
                        "-auto-alt-ref",
                        "0",
                        "-row-mt",
                        "1",
                        "-cpu-used",
                        "4",
                        "-deadline",
                        "good",
                        "-b:v",
                        "0",
                        "-crf",
                        "30",
                        str(temporary),
                    ],
                    stdin=subprocess.PIPE,
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.PIPE,
                    start_new_session=True,
                )
                assert process.stdin is not None
                progress_step = min(
                    10, max(1, total_frames // 10)
                )
                last_progress_at = time.monotonic()
                for frame in range(total_frames):
                    _check_deadline()
                    now = time.monotonic()
                    if frame % progress_step == 0 or (
                        now - last_progress_at >= 1.0
                    ):
                        progress.update(frame, f"frame {frame + 1}")
                        last_progress_at = now
                    page.evaluate(
                        "t => window.__vfSetTime(t)",
                        frame / float(effective_fps),
                    )
                    png = page.screenshot(
                        type="png",
                        omit_background=True,
                    )
                    process.stdin.write(png)
                _check_deadline()
                progress.update(total_frames, "encoding webm")
                process.stdin.close()
                stderr = process.stderr.read() if process.stderr else b""
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    raise TimeoutError("motion_render_timeout")
                try:
                    return_code = process.wait(timeout=remaining)
                except subprocess.TimeoutExpired as exc:
                    raise TimeoutError(
                        "motion_render_timeout"
                    ) from exc
                progress.done("motion_render_done")
                if return_code != 0:
                    raise CoreMediaError(
                        "alpha webm encode failed: "
                        + stderr.decode("utf-8", errors="replace")[-500:],
                        code="ffmpeg_failed",
                    )
            finally:
                if owns_browser:
                    try:
                        browser.close()
                    except Exception:
                        pass
        probe = probe_media(temporary)
        if not probe.has_video or not probe_webm_has_alpha(temporary):
            raise ValueError("invalid_alpha_webm")
        temporary.replace(dest)
        return probe_media(dest)
    finally:
        _kill_process_tree(process)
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
    timeout_sec: float | None = None,
    progress_dir: Path | None = None,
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
            timeout_sec=timeout_sec,
            progress_dir=progress_dir,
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
            timeout_sec=timeout_sec,
            progress_dir=progress_dir,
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
    timeout_sec: float | None = None,
    progress_dir: Path | None = None,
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
    budget = _render_budget(total_frames, timeout_sec)
    deadline = time.monotonic() + budget
    progress = TaskProgress(
        progress_dir if progress_dir is not None else dest.parent,
        "motion_capture",
        total_frames,
    )
    progress.update(0, "motion_capture_start")

    def _check_deadline() -> None:
        if time.monotonic() > deadline:
            raise TimeoutError("motion_render_timeout")

    ffmpeg = find_ffmpeg()
    process: subprocess.Popen[bytes] | None = None
    try:
        from playwright.sync_api import sync_playwright

        with sync_playwright() as playwright:
            browser = _launch_browser(playwright, browser_path)
            try:
                _check_deadline()
                page = browser.new_page(
                    viewport={"width": int(width), "height": int(height)}
                )
                page.set_default_timeout(15000)
                page.goto(url, wait_until="domcontentloaded", timeout=15000)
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
                    start_new_session=True,
                )
                assert process.stdin is not None
                for frame in range(total_frames):
                    _check_deadline()
                    progress.update(frame, f"frame {frame + 1}")
                    moment = frame / float(fps)
                    page.evaluate(
                        "y => window.scrollTo(0, y)",
                        float(scroll_speed_px_s) * moment,
                    )
                    png = page.screenshot(type="png")
                    process.stdin.write(png)
                _check_deadline()
                progress.update(total_frames, "encoding mp4")
                process.stdin.close()
                stderr = process.stderr.read() if process.stderr else b""
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    raise TimeoutError("motion_render_timeout")
                try:
                    return_code = process.wait(timeout=remaining)
                except subprocess.TimeoutExpired as exc:
                    raise TimeoutError(
                        "motion_render_timeout"
                    ) from exc
                progress.done("motion_capture_done")
                if return_code != 0:
                    raise CoreMediaError(
                        "web scroll encode failed: "
                        + stderr.decode("utf-8", errors="replace")[-500:],
                        code="ffmpeg_failed",
                    )
            finally:
                try:
                    browser.close()
                except Exception:
                    pass
        probe = probe_media(temporary)
        if not probe.has_video:
            raise ValueError("invalid_scroll_mp4")
        temporary.replace(dest)
        return probe_media(dest)
    finally:
        _kill_process_tree(process)
        temporary.unlink(missing_ok=True)
