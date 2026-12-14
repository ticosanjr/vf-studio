This file is a merged representation of a subset of the codebase, containing specifically included files and files not matching ignore patterns, combined into a single document by Repomix.
The content has been processed where content has been compressed (code blocks are separated by ⋮---- delimiter).

# File Summary

## Purpose
This file contains a packed representation of a subset of the repository's contents that is considered the most important context.
It is designed to be easily consumable by AI systems for analysis, code review,
or other automated processes.

## File Format
The content is organized as follows:
1. This summary section
2. Repository information
3. Directory structure
4. Repository files (if enabled)
5. Multiple file entries, each consisting of:
  a. A header with the file path (## File: path/to/file)
  b. The full contents of the file in a code block

## Usage Guidelines
- This file should be treated as read-only. Any changes should be made to the
  original repository files, not this packed version.
- When processing this file, use the file path to distinguish
  between different files in the repository.
- Be aware that this file may contain sensitive information. Handle it with
  the same level of security as you would the original repository.
- Pay special attention to the Repository Description. These contain important context and guidelines specific to this project.

## Notes
- Some files may have been excluded based on .gitignore rules and Repomix's configuration
- Binary files are not included in this packed representation. Please refer to the Repository Structure section for a complete list of file paths, including binary files
- Only files matching these patterns are included: vf-core/src/**/*.py, vf-cut/src/**/*.py, tools/*.py, mcp_registry.json, vf-cut/AGENTS.md
- Files matching these patterns are excluded: **/tests/**, releases/**, TesteRapido/**, .venv/**
- Files matching patterns in .gitignore are excluded
- Files matching default ignore patterns are excluded
- Content has been compressed - code blocks are separated by ⋮---- delimiter
- Files are sorted by Git change count (files with more changes are at the bottom)

# User Provided Header
# vf-studio — repomix src core+cut (codigo-fonte completo, sem testes)

# Directory Structure
```
tools/
  __init__.py
  configure_apis.py
  fetch_assets.py
  vf_studio_setup.py
vf-core/
  src/
    vf_core/
      __init__.py
      approved_media.py
      audio.py
      browser.py
      cli.py
      contracts.py
      env.py
      envelope.py
      ffmpeg.py
      fonts.py
      kdenlive.py
      mcp_common.py
      melt.py
      nvenc.py
      profiles.py
      progress.py
      qa_sheet.py
      review.py
      scene_map.py
      setup_local.py
      themes.py
      timeline_occupancy.py
      transcript.py
      validator.py
      video_cache.py
      workspace.py
vf-cut/
  src/
    vf_cut/
      __init__.py
      acoustic.py
      aligner.py
      asr.py
      benchmark.py
      cli.py
      clips.py
      mcp_server.py
      media.py
      models.py
      nle.py
      planner_build.py
      planner_gates.py
      planner_reports.py
      planner_trims.py
      planner.py
      setup_local.py
      verify.py
  AGENTS.md
mcp_registry.json
```

# Files

## File: tools/__init__.py
```python
"""Workspace-level tooling for vf-studio."""
```

## File: vf-core/src/vf_core/approved_media.py
```python
"""Approved-media libraries (``~/.vf-studio/approved/{sfx,music,broll}``)."""
⋮----
ApprovedSourceMode = Literal["auto", "approved_only", "online_only"]
ApprovedKind = Literal["sfx", "music", "broll"]
MediaFilter = Literal["all", "video", "image", "audio"]
⋮----
_AUDIO_EXTENSIONS = {".wav", ".mp3", ".ogg", ".flac", ".m4a", ".opus"}
_VIDEO_EXTENSIONS = {".mp4", ".mkv", ".webm", ".mov"}
_IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp"}
_EXTENSIONS_BY_FILTER: dict[str, set[str]] = {
⋮----
def default_approved_root() -> Path
⋮----
"""Persistent per-user approved-media root."""
⋮----
"""Resolve the approved dir for ``kind`` by precedence.

    explicit_dir -> ``$VF_STUDIO_APPROVED_DIR/<kind>`` ->
    ``<search_from>/approved/<kind>`` (when it exists) ->
    ``~/.vf-studio/approved/<kind>``.
    """
⋮----
env_root = os.environ.get("VF_STUDIO_APPROVED_DIR", "").strip()
⋮----
base = Path(search_from).expanduser()
⋮----
base = base.parent
local = base / "approved" / kind
⋮----
"""Deterministic valid media files in the approved dir.

    Hidden files, ``.tmp`` leftovers and zero-byte files are
    ignored. Missing directories return ``[]``.
    """
directory = resolve_approved_dir(
⋮----
extensions = _EXTENSIONS_BY_FILTER[media_filter]
found: list[Path] = []
```

## File: vf-core/src/vf_core/browser.py
```python
"""Browser discovery for local HTML review pages."""
⋮----
def find_windows_browser() -> Path | None
⋮----
candidates: list[Path] = []
⋮----
roots = [
relative = (
⋮----
found = shutil.which(name)
```

## File: vf-core/src/vf_core/mcp_common.py
```python
"""Optional DRY helpers shared by the sibling MCP servers."""
⋮----
F = TypeVar("F", bound=Callable[..., Any])
⋮----
def _coerce_job(source: JobState | Path | str | None) -> JobState | None
⋮----
path = Path(source).expanduser()
⋮----
except Exception:  # noqa: BLE001 - optional bus lookup
⋮----
"""Resolve the channel profile for a job (bus-first precedence).

    Explicit argument wins, then ``JobState.channel_profile``, then
    the package default. Unknown names fall back to ``default``
    instead of raising, keeping MCP tools resilient.
    """
wanted = str(explicit or "").strip()
⋮----
job = _coerce_job(source)
⋮----
wanted = str(job.channel_profile or "").strip()
⋮----
wanted = str(default or "default").strip() or "default"
⋮----
"""Load the edited transcript referenced by a job, if present."""
⋮----
target = Path(job.edited_transcript_path).expanduser()
⋮----
target = Path(job.project_dir).expanduser() / target
⋮----
"""Wrap an MCP tool so exceptions become structured payloads.

    Success results pass through untouched (signatures and payload
    shapes are preserved). Failures return
    ``{"ok": False, "error_code": ..., "error": ...}`` where the
    code comes from ``CoreMediaError.code``, a substring match in
    ``error_codes`` or ``"error"``.
    """
mapping = dict(error_codes or {})
⋮----
def _code_for(exc: Exception) -> str
⋮----
message = str(exc)
⋮----
def decorator(func: F) -> F
⋮----
@wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any
⋮----
except Exception as exc:  # noqa: BLE001 - MCP guard boundary
⋮----
return wrapper  # type: ignore[return-value]
```

## File: vf-core/src/vf_core/themes.py
```python
"""Global brand themes shared by vf-motion and vf-captions."""
⋮----
_HEX_RE = re.compile(r"^#[0-9A-Fa-f]{6}$")
_SAFE_NAME_RE = re.compile(r"^[A-Za-z0-9_-]+$")
⋮----
class BrandTheme(BaseModel)
⋮----
model_config = ConfigDict(extra="forbid", frozen=True)
⋮----
name: str
description: str = ""
accent_color: str = Field(pattern=r"^#[0-9A-Fa-f]{6}$")
secondary_color: str = Field(pattern=r"^#[0-9A-Fa-f]{6}$")
bg_rgba: str = "rgba(15, 23, 42, 0.90)"
border_rgba: str = "rgba(148, 163, 184, 0.25)"
text_color: str = "#F8FAFC"
muted_color: str = "#94A3B8"
font_family: str = "Segoe UI, Arial, sans-serif"
caption_font: str = "Montserrat"
caption_active_hex: str = Field(
⋮----
_BUILTIN_THEMES: dict[str, BrandTheme] = {
⋮----
def list_brand_themes() -> list[BrandTheme]
⋮----
"""Return the built-in brand theme presets."""
⋮----
def hex_to_ass_color(hex_color: str) -> str
⋮----
"""Convert ``#RRGGBB`` to ASS ``&H00BBGGRR`` (BGR order)."""
value = str(hex_color or "").strip()
⋮----
def _repo_root() -> Path
⋮----
def _load_theme_file(path: Path) -> BrandTheme
⋮----
payload = json.loads(path.read_text(encoding="utf-8-sig"))
⋮----
"""Load a theme by precedence: explicit path, local, repo, builtin."""
candidate_name = str(name or "default").strip() or "default"
⋮----
explicit = Path(theme_path).expanduser()
⋮----
base = Path(search_from).expanduser()
⋮----
base = base.parent
explicit = base / explicit
⋮----
local_path = base / "brand_theme.json"
⋮----
repo_path = _repo_root() / "themes" / f"{candidate_name}.json"
⋮----
theme = _BUILTIN_THEMES.get(candidate_name)
```

## File: vf-cut/src/vf_cut/acoustic.py
```python
"""Acoustic primitives: noise floor, valleys and boundary snap."""
⋮----
BIN_SECONDS = 0.01
BIN_SAMPLES = SAMPLE_RATE // 100
⋮----
@dataclass(frozen=True, slots=True)
class ValleyMidpoint
⋮----
split_sec: float
valley_db: float
contrast_db: float
duration_ms: float
safe_to_cut: bool
⋮----
def _finite_values(rms_db_10ms: np.ndarray) -> np.ndarray
⋮----
values = np.asarray(rms_db_10ms, dtype=np.float64)
⋮----
def estimate_noise_floor_db(rms_db_10ms: np.ndarray) -> float
⋮----
"""Return a calibrated noise floor in ``[-65.0, -45.0]`` dBFS.

    Digital silence (a zeroed float buffer) clamps to ``-80 dBFS`` at the
    RMS stage. Ignoring values at or below ``-75 dBFS`` prevents that floor
    from becoming the reference for ``risky_cuts`` and masking real speech.
    """
finite = _finite_values(rms_db_10ms)
valid = finite[finite > -75.0]
⋮----
percentile = float(np.percentile(valid, 8))
⋮----
"""Measure fricative-band energy per 10 ms frame at 16 kHz.

    The band covers ``/s, z, f, ʃ/`` while excluding room rumble below
    ``1 kHz``. A Hann-windowed 160-sample frame gives 100 Hz bins; Parseval
    is applied with the one-sided factor of two for the interior bins.
    """
audio = np.asarray(audio_16k, dtype=np.float64)
⋮----
frame_samples = 160
⋮----
usable = (audio.size // frame_samples) * frame_samples
frames = audio[:usable].reshape(-1, frame_samples)
window = np.hanning(frame_samples)
bin_hz = 16000.0 / frame_samples
chunk_frames = 20_000
db_chunks: list[np.ndarray] = []
⋮----
chunk = frames[offset : offset + chunk_frames] * window
spectrum = np.fft.rfft(chunk, axis=1)
low_bin = max(0, int(np.ceil(low_hz / bin_hz)))
high_bin = min(
⋮----
band = spectrum[:, low_bin : high_bin + 1]
band_power = 2.0 * np.sum(np.abs(band) ** 2, axis=1)
denominator = frame_samples * float(np.sum(window * window))
mean_square = band_power / denominator
db = 10.0 * np.log10(np.maximum(mean_square, 1e-16))
⋮----
def estimate_hf_noise_floor_db(hf_rms_db_10ms: np.ndarray) -> float
⋮----
"""Estimate the room floor in the fricative band.

    Digital silence is ignored and the result is clamped to
    ``[-75.0, -52.0]`` dBFS so a quiet room cannot make every ``/s/``
    look like speech.
    """
values = np.asarray(hf_rms_db_10ms, dtype=np.float64)
⋮----
finite = values[np.isfinite(values)]
⋮----
percentile = float(np.percentile(valid, 10))
⋮----
def _fallback_valley(start_sec: float, end_sec: float) -> ValleyMidpoint
⋮----
"""Find the center of the longest low plateau inside a search window."""
⋮----
start_index = max(0, int(round(start_sec * 100)))
end_index = min(values.size, int(round(end_sec * 100)))
⋮----
window = values[start_index:end_index]
finite = window[np.isfinite(window)]
⋮----
window = np.where(np.isfinite(window), window, float(np.min(finite)))
⋮----
min_db = float(np.min(window))
plateau_threshold = min_db + 2.0
low = window <= plateau_threshold
⋮----
runs: list[tuple[int, int]] = []
run_start: int | None = None
⋮----
run_start = index
⋮----
run_start = None
⋮----
min_positions = set(np.where(window == min_db)[0].tolist())
candidates = [
⋮----
candidates = runs
⋮----
split_index = start_index + (run_start + run_end) // 2
split_sec = split_index * BIN_SECONDS
duration_ms = (run_end - run_start + 1) * BIN_SECONDS * 1000
⋮----
left = window[:run_start]
right = window[run_end + 1 :]
peaks: list[float] = []
⋮----
contrast_db = max(
safe_to_cut = contrast_db >= 6.0 and duration_ms >= 50.0
⋮----
"""Expand external boundaries while either band is above its threshold.

    Broadband RMS protects voiced attacks and tails. The fricative band
    (2.5–7.5 kHz) protects quiet ``/s, z, f, ʃ/`` sounds that sit 20–30 dB
    below the vowel and would otherwise be cut by a broadband-only gate.
    """
⋮----
hf_values: np.ndarray | None = None
⋮----
candidate = np.asarray(hf_rms_db_10ms, dtype=np.float64)
⋮----
hf_values = candidate
⋮----
close_threshold = float(noise_floor_db) + close_margin_db
hf_threshold: float | None = None
⋮----
hf_floor = (
hf_threshold = hf_floor + 9.0
⋮----
start_sample = max(0, min(int(start_sample), media_samples))
end_sample = max(start_sample, min(int(end_sample), media_samples))
⋮----
def active(index: int) -> bool
⋮----
value = values[index]
⋮----
hf_value = hf_values[index]
⋮----
left_limit = max(0, max_expand_left_ms // 10)
right_limit = max(0, max_expand_right_ms // 10)
new_start = start_sample
new_end = end_sample
⋮----
start_bin = start_sample // BIN_SAMPLES
⋮----
left_bins = 1
index = start_bin - 1
⋮----
new_start = max(0, start_sample - left_bins * BIN_SAMPLES)
⋮----
end_bin = max(0, (end_sample - 1) // BIN_SAMPLES)
⋮----
right_bins = 1
index = end_bin + 1
⋮----
new_end = min(media_samples, end_sample + right_bins * BIN_SAMPLES)
⋮----
protected_left = new_start < start_sample
protected_right = new_end > end_sample
```

## File: vf-cut/src/vf_cut/benchmark.py
```python
"""Golden benchmark for objective cut-quality metrics."""
⋮----
Aggressiveness = Literal["relaxed", "balanced", "tight"]
⋮----
class GoldenFixture(BaseModel)
⋮----
model_config = ConfigDict(extra="forbid")
⋮----
kept_intervals_sec: list[tuple[float, float]] = Field(default_factory=list)
protected_words: list[dict[str, Any]] = Field(default_factory=list)
forbidden_repetitions: list[dict[str, Any]] = Field(default_factory=list)
⋮----
class GoldenBenchmarkMetrics(BaseModel)
⋮----
mutilated_words_pct: float
boundary_mae_ms: float
leaked_repetitions_pct: float
residual_dead_air_sec_per_min: float
passed: bool
⋮----
def _kept_intervals(plan: CutPlan) -> list[tuple[float, float]]
⋮----
intervals: list[tuple[float, float]] = []
⋮----
start = frame_to_sample(
end = frame_to_sample(
⋮----
mutilated = 0
⋮----
start = float(item.get("start_sec", 0.0))
end = float(item.get("end_sec", 0.0))
duration = end - start
⋮----
overlaps = [
⋮----
covered = sum(right - left for left, right in overlaps)
⋮----
first_start = min(left for left, _ in overlaps)
last_end = max(right for _, right in overlaps)
⋮----
plan_bounds = sorted(
golden_bounds = sorted(
⋮----
remaining = list(plan_bounds)
errors: list[float] = []
⋮----
nearest = min(remaining, key=lambda item: abs(item - boundary))
⋮----
leaked = 0
⋮----
overlap = sum(
⋮----
values = getattr(rms_db_10ms, "size", 0)
⋮----
threshold = estimate_noise_floor_db(rms_db_10ms) + 4.5
dead_frames = 0
⋮----
start_index = max(0, int(start * 100))
end_index = min(len(rms_db_10ms), int(end * 100))
run = 0
⋮----
value = float(rms_db_10ms[index])
⋮----
dead_seconds = dead_frames * 0.01
⋮----
intervals = _kept_intervals(plan)
mutilated = _mutilated_words_pct(
boundary = _boundary_mae_ms(intervals, golden.kept_intervals_sec)
leaked = _leaked_repetitions_pct(
dead_air = _dead_air_sec_per_min(plan, intervals, rms_db_10ms)
passed = (
⋮----
def _load_golden(path: Path) -> GoldenFixture
⋮----
def _load_plan(path: Path) -> CutPlan
⋮----
asr_backend=backend,  # type: ignore[arg-type]
⋮----
plan = _load_plan(work / "cut_plan.json")
rms = np.load(work / "rms_10ms.npy", allow_pickle=False)
metrics = evaluate_plan_against_golden(
⋮----
payload = {
⋮----
lines = ["# Golden Benchmark", ""]
⋮----
def main(argv: list[str] | None = None) -> int
⋮----
parser = argparse.ArgumentParser(prog="vf-cut-benchmark")
⋮----
args = parser.parse_args(argv)
⋮----
video = Path(args.video).expanduser().resolve()
golden = Path(args.golden).expanduser().resolve()
root = (
⋮----
runs = [
⋮----
runs = runs[:1]
results: dict[str, GoldenBenchmarkMetrics] = {}
⋮----
work = root / label
⋮----
aggressiveness=args.aggressiveness,  # type: ignore[arg-type]
```

## File: vf-cut/src/vf_cut/clips.py
```python
"""Atomic-clip detection: Recut-style silence gate with fricative protection."""
⋮----
RMS_BIN_SECONDS = 0.01
RMS_BIN_SAMPLES_16K = 160
MIN_BREATH_SUBBLOCK_SEC = 0.400
DISCARD_LOW_VAD_SEC = 0.800
RMS_CLOSE_MARGIN_DB = 4.5
HF_FLOOR_MARGIN_DB = 6.0
HF_ACTIVE_MARGIN_DB = 9.0
LOW_VAD_PROB = 0.25
HARD_LOW_VAD_PROB = 0.18
GLITCH_BRIDGE_MAX_BINS = 2
GLITCH_BRIDGE_RMS_MARGIN_DB = 12.0
GLITCH_BRIDGE_HF_MARGIN_DB = 12.0
GLITCH_BRIDGE_MAX_VAD_PROB = 0.25
⋮----
@dataclass(frozen=True, slots=True)
class _SnappedBlock
⋮----
start: int
end: int
protected_left: bool
protected_right: bool
⋮----
def _rms_bin_to_16k(index: int) -> int
⋮----
def _rms_bin_to_48k(index: int) -> int
⋮----
def _samples_16k_to_48k(sample: int) -> int
⋮----
def _probability_bins(values: Any, n_bins: int) -> np.ndarray
⋮----
probs = np.asarray(values, dtype=np.float64).reshape(-1)
⋮----
probs = np.nan_to_num(probs, nan=0.0, posinf=1.0, neginf=0.0)
probs = np.clip(probs, 0.0, 1.0)
⋮----
indices = np.minimum(
⋮----
segments = _call_vad(vad_fn, audio, None)
probs = np.zeros(n_bins, dtype=np.float64)
⋮----
start = int(segment["start"])
end = int(segment["end"])
⋮----
start_bin = max(0, min(n_bins, start // RMS_BIN_SAMPLES_16K))
end_bin = max(
⋮----
def _silero_probabilities(audio: np.ndarray) -> np.ndarray
⋮----
except Exception as exc:  # pragma: no cover - depends on installation
⋮----
model = get_vad_model()
padded = audio.astype(np.float32, copy=False)
remainder = (-padded.size) % 512
⋮----
padded = np.pad(padded, (0, remainder))
⋮----
def _align_hf(hf_rms_db_10ms: np.ndarray, n_bins: int) -> np.ndarray
⋮----
values = np.asarray(hf_rms_db_10ms, dtype=np.float64)
⋮----
intervals: list[tuple[int, int]] = []
cursor = 0
index = 0
total = silent.size
⋮----
run_start = index
⋮----
cursor = index
⋮----
bridged = np.asarray(silent, dtype=bool).copy()
total = bridged.size
⋮----
run_end = index
⋮----
values = rms[run_start:run_end]
hf_values = hf[run_start:run_end]
prob_values = probs[run_start:run_end]
⋮----
min_breath_bins = max(1, int(round(min_breath_ms / 10.0)))
min_sub_bins = max(
hf_limit = hf_floor + HF_FLOOR_MARGIN_DB
runs: list[tuple[int, int]] = []
run_start: int | None = None
⋮----
is_breath = bool(
⋮----
run_start = None
⋮----
cuts: list[int] = []
⋮----
midpoint = (run_start + run_end) // 2
⋮----
pieces: list[tuple[int, int]] = []
cursor = start
⋮----
cursor = cut
⋮----
value = rms[index]
⋮----
hf_value = hf[index]
⋮----
blocks: list[_SnappedBlock] = []
bin_48k = SAMPLE_RATE // 100
⋮----
original_start = _rms_bin_to_48k(start_bin)
original_end = _rms_bin_to_48k(end_bin)
⋮----
left_bin = original_start // bin_48k - 1
⋮----
start = original_start
protected_left = False
right_bin = (original_end - 1) // bin_48k + 1
⋮----
end = original_end
protected_right = False
⋮----
ordered = sorted(blocks, key=lambda item: (item.start, item.end))
result: list[_SnappedBlock] = []
⋮----
previous = result[-1]
midpoint = (previous.end + block.start) // 2
previous_end = max(previous.start, midpoint)
block_start = max(block.start, midpoint)
⋮----
"""Detect speech and loud non-speech clips before transcription.

    The returned clips are in 48 kHz samples, ordered and non-overlapping.
    The gate combines broadband RMS with a 2.5–7.5 kHz fricative band, so a
    quiet final ``/s/`` keeps the block open. ``vad_threshold`` remains only
    for API compatibility during the v3.1 transition.
    """
⋮----
audio = np.asarray(audio_16k, dtype=np.float32)
⋮----
rms = np.asarray(rms_db_10ms, dtype=np.float64)
⋮----
noise_floor = estimate_noise_floor_db(rms)
hf = _align_hf(compute_hf_rms_db_10ms(audio), rms.size)
hf_floor = estimate_hf_noise_floor_db(hf)
threshold = (
hf_threshold = hf_floor + HF_ACTIVE_MARGIN_DB
rms_silent = ~np.isfinite(rms) | (rms <= threshold)
hf_silent = ~np.isfinite(hf) | (hf <= hf_threshold)
silent = rms_silent & hf_silent
probs = _vad_probabilities(
silent = _bridge_isolated_glitches(
⋮----
intervals = _audible_intervals(
⋮----
split: list[tuple[int, int]] = []
⋮----
audio_size_48k = _samples_16k_to_48k(audio.size)
blocks = _resolve_overlaps(
⋮----
clips: list[AtomicClip] = []
⋮----
offset_sec = max(-0.5, min(float(av_start_offset_sec), 0.5))
offset_samples = int(round(offset_sec * SAMPLE_RATE))
last_end = 0
⋮----
start_bin = max(0, min(rms.size - 1, block.start // bin_48k))
⋮----
values = rms[start_bin:end_bin]
finite = values[np.isfinite(values)]
peak = float(np.max(finite)) if finite.size else -80.0
clip_start = max(
clip_end = max(
⋮----
last_end = clip_end
duration = (clip_end - clip_start) / SAMPLE_RATE
block_probs = probs[start_bin:end_bin]
vad_prob = (
⋮----
kind = "non_speech_audio"
flags = ["NON_SPEECH_AUDIO"]
⋮----
kind = "speech"
flags = []
⋮----
kind=kind,  # type: ignore[arg-type]
⋮----
flags=flags,  # type: ignore[arg-type]
```

## File: tools/fetch_assets.py
```python
"""Opt-in asset fetcher: matte weights and approved-media folders.

100% opt-in: ``--status`` and ``--init-approved`` never download
anything. ``--fetch-matte`` downloads ``u2net_human_seg.onnx`` into
the rembg cache (``$U2NET_HOME`` or ``~/.u2net``) only when called
explicitly, writing through a UUID temp file + atomic replace.
"""
⋮----
MATTE_FILENAME = "u2net_human_seg.onnx"
MATTE_URL = (
_APPROVED_KINDS = ("sfx", "music", "broll")
⋮----
def matte_cache_path() -> Path
⋮----
"""Path of the cached rembg human-segmentation weights."""
env_home = os.environ.get("U2NET_HOME", "").strip()
⋮----
def _approved_root() -> Path
⋮----
env_root = os.environ.get("VF_STUDIO_APPROVED_DIR", "").strip()
⋮----
def _default_http_get(url: str, dest: Path) -> None
⋮----
request = urllib.request.Request(
⋮----
def init_approved(root: Path | None = None) -> dict[str, Any]
⋮----
"""Create the three approved-media folders (idempotent)."""
base = Path(root).expanduser() if root else _approved_root()
created: list[str] = []
⋮----
folder = base / kind
⋮----
readme = folder / "LEIA-ME.txt"
⋮----
"""Download the matte weights explicitly (atomic, validated)."""
dest = matte_cache_path()
expected_sha = os.environ.get(
⋮----
temporary = dest.with_name(
getter = http_get_fn or _default_http_get
⋮----
size = temporary.stat().st_size if temporary.is_file() else 0
⋮----
digest = hashlib.sha256(
⋮----
def assets_status(root: Path | None = None) -> dict[str, Any]
⋮----
"""Report approved-media counts and matte cache state."""
⋮----
counts: dict[str, int] = {}
⋮----
matte = matte_cache_path()
⋮----
def _default_open_dir(path: Path) -> None
⋮----
"""Open a folder in the OS file manager (best-effort)."""
⋮----
os.startfile(path)  # noqa: S606 - opt-in local folder open
⋮----
parser = argparse.ArgumentParser(prog="fetch_assets")
⋮----
args = parser.parse_args(argv)
root = (
explicit = bool(
should_open = (
⋮----
payload = init_approved(root)
⋮----
payload = fetch_matte(force=bool(args.force))
⋮----
payload = assets_status(root)
⋮----
# No flags: create the three approved roots, show status.
init_payload = init_approved(root)
⋮----
target = (
```

## File: vf-core/src/vf_core/fonts.py
```python
"""Isolated OS font discovery and copying."""
⋮----
_DEFAULT_FONT_NAMES = (
⋮----
def _font_dirs() -> list[Path]
⋮----
home = Path.home()
⋮----
roots = [
⋮----
@lru_cache(maxsize=1)
def _discover_font_files() -> dict[str, Path]
⋮----
"""Map casefolded .ttf filenames to paths (scanned once)."""
available: dict[str, Path] = {}
⋮----
stack = [root]
⋮----
current = stack.pop()
⋮----
entries = sorted(
⋮----
target_dir = Path(work_dir) / "fonts"
⋮----
available = _discover_font_files()
copied = 0
seen: set[str] = set()
⋮----
key = name.casefold()
⋮----
source = available.get(key)
⋮----
destination = target_dir / source.name
```

## File: vf-core/src/vf_core/nvenc.py
```python
"""NVENC capability probing and encoder argument builders."""
⋮----
@dataclass(frozen=True)
class NvencProbe
⋮----
available: bool
encoder: str
aq: bool
reason: str
⋮----
def _short_reason(error: BaseException, limit: int = 300) -> str
⋮----
text = " ".join(str(error).split())
⋮----
@lru_cache(maxsize=1)
def probe_nvenc() -> NvencProbe
⋮----
ffmpeg = find_ffmpeg()
base = [
⋮----
effective_cq = (
args = [
⋮----
crf = (
```

## File: vf-core/src/vf_core/audio.py
```python
"""Loudness measurement, two-pass normalization and WAV reading."""
⋮----
def _extract_last_json(text: str) -> dict[str, object]
⋮----
start = text.rfind("{")
end = text.rfind("}")
⋮----
payload = json.loads(text[start : end + 1])
⋮----
def _pre_filter_prefix(pre_filter: str) -> str
⋮----
cleaned = str(pre_filter or "").strip()
⋮----
ffmpeg = find_ffmpeg()
completed = run_ffmpeg_safe(
⋮----
def measure_loudness(path: Path) -> tuple[float, float]
⋮----
payload = _measure_payload(
⋮----
source = Path(source_path)
output = Path(output_path)
⋮----
first = _measure_payload(
required = {
missing = required.difference(first)
⋮----
temporary = output.with_name(
cleaned: list[Path] = [temporary]
⋮----
graph = (
⋮----
applied_gain = 0.0
correction = target_lufs - measured
⋮----
corrected = output.with_name(
⋮----
temporary = corrected
applied_gain = correction
⋮----
channels = handle.getnchannels()
sample_width = handle.getsampwidth()
frame_rate = handle.getframerate()
raw = handle.readframes(handle.getnframes())
⋮----
values = np.frombuffer(raw, dtype="<i2").astype(np.float32)
⋮----
usable = len(raw) - (len(raw) % 3)
octets = np.frombuffer(
values = (
values = np.where(
⋮----
values = np.frombuffer(raw, dtype="<i4").astype(np.float32)
⋮----
values = values.reshape(-1, channels).mean(axis=1)
```

## File: vf-core/src/vf_core/scene_map.py
```python
"""Per-segment face/screen analysis of the edited timeline."""
⋮----
class SceneSegment(BaseModel)
⋮----
model_config = ConfigDict(extra="forbid")
⋮----
start_sec: float = Field(ge=0.0)
end_sec: float = Field(ge=0.0)
source_start_sec: float = Field(default=0.0, ge=0.0)
source_end_sec: float = Field(default=0.0, ge=0.0)
cx: float = 0.5
cy: float = 0.5
bw: float = 0.0
bh: float = 0.0
has_face: bool = False
in_corner: bool = False
is_screen_recording: bool = False
edge_density: float = 0.0
⋮----
@model_validator(mode="after")
    def _check_bounds(self) -> SceneSegment
⋮----
class SceneMap(BaseModel)
⋮----
schema_version: Literal[1] = 1
source_video: str = ""
segments: list[SceneSegment] = Field(default_factory=list)
⋮----
"""Return ``(in_corner, is_screen_recording)`` for one segment."""
in_corner = bool(
dense_ui = edge_density >= 0.06 and (not has_face or bw < 0.16)
⋮----
def _import_cv2() -> Any
⋮----
@lru_cache(maxsize=1)
def _load_face_cascade() -> Any | None
⋮----
"""Haar face cascade loaded once (None when unavailable)."""
cv2 = _import_cv2()
cascade_path = (
cascade = cv2.CascadeClassifier(str(cascade_path))
⋮----
def _detect_face(cv2: Any, frame: Any) -> tuple[float, float, float, float, bool]
⋮----
gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
cascade = _load_face_cascade()
⋮----
faces = cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)
⋮----
def _edge_density(cv2: Any, frame: Any) -> float
⋮----
edges = cv2.Canny(gray, 50, 150)
⋮----
"""Analyze each edited ``V1`` segment with one light OpenCV pass.

    Samples the source frame at each segment midpoint, detects the
    largest face (Haar cascade) and edge density, and classifies
    screen-recording segments. The capture handle is always
    released. Raises ``CoreMediaError("opencv_unavailable")`` when
    OpenCV is not installed.
    """
⋮----
profile = base_timeline.profile
fps = profile.fps_num / max(1, profile.fps_den)
video_track = next(
⋮----
scene_map = SceneMap(source_video=str(base_timeline.source_video))
⋮----
capture = cv2.VideoCapture(str(base_timeline.source_video))
segments: list[SceneSegment] = []
⋮----
ordered = sorted(
⋮----
edited_start = clip.timeline_in_frame / fps
source_start = clip.source_in_frame / fps
duration_sec = clip.duration_frames / fps
⋮----
sample_offsets = [max(0, clip.duration_frames // 2)]
⋮----
sample_offsets = []
rel_sec = 2.25
⋮----
samples: list[dict[str, float]] = []
⋮----
density_i = 0.0
⋮----
density_i = _edge_density(cv2, frame)
⋮----
# Group consecutive samples by screen-recording flag;
# group bounds sit at midpoints between sample instants.
groups: list[list[dict[str, float]]] = []
⋮----
boundaries = [0.0]
⋮----
rel_start = boundaries[group_index]
rel_end = boundaries[group_index + 1]
face_samples = [
⋮----
cx_g = statistics.median(
cy_g = statistics.median(
bw_g = statistics.median(
bh_g = statistics.median(
⋮----
scene_map = SceneMap(
⋮----
"""Load a scene map from a job or direct path; ``None`` if absent."""
⋮----
target = Path(source.scene_map_path).expanduser()
⋮----
target = Path(source.project_dir).expanduser() / target
⋮----
path = Path(source).expanduser()
⋮----
payload = _json.loads(path.read_text(encoding="utf-8-sig"))
⋮----
job = JobState.model_validate(payload)
except Exception:  # noqa: BLE001 - sniffing only
```

## File: vf-core/src/vf_core/setup_local.py
```python
"""Prepare a local vf-core workspace without touching global config."""
⋮----
class SetupError(RuntimeError)
⋮----
"""Raised when the local vf-core workspace cannot be prepared."""
⋮----
def _global_config_dir() -> Path
⋮----
def _guide_text() -> str
⋮----
def _default_global_config_dirs() -> list[Path]
⋮----
roots = [(Path.home() / ".config" / "opencode").resolve()]
appdata = os.environ.get("APPDATA")
⋮----
def default_global_config_dirs() -> list[Path]
⋮----
"""Global OpenCode config dirs that must never be written to."""
⋮----
"""Walk up from ``module_file`` to the dir owning ``package_name``.

    Matches the first ancestor (closest first) whose
    ``pyproject.toml`` declares ``name = "<package_name>"``.
    """
name_re = re.compile(
⋮----
pyproject = parent / "pyproject.toml"
⋮----
text = pyproject.read_text(encoding="utf-8")
⋮----
"""Build the MCP launch command (uv project or module fallback).

    ``entry_point`` is the console script (e.g. ``vf-motion-mcp``);
    the fallback derives the ``<pkg>.mcp_server`` module from it.
    """
⋮----
command = ["uv", "run", "--project", str(project_root)]
⋮----
entry = str(entry_point)
⋮----
module = entry
⋮----
base = entry[: -len("-mcp")] if entry.endswith("-mcp") else entry
module = base.replace("-", "_") + ".mcp_server"
⋮----
def find_package_guide(module_file: str | Path) -> Path
⋮----
"""Locate a package ``AGENTS.md`` guide from its module file."""
start = Path(module_file).expanduser().resolve()
⋮----
repository_guide = start.parents[2] / "AGENTS.md"
⋮----
packaged_guide = start.parent / "AGENTS.md"
⋮----
def _read_mcp_config(path: Path) -> tuple[dict[str, Any], bool]
⋮----
"""Read opencode.json preserving whether a UTF-8 BOM was present."""
⋮----
raw = path.read_bytes()
⋮----
had_bom = raw.startswith(codecs.BOM_UTF8)
⋮----
payload = json.loads(raw.decode("utf-8-sig"))
⋮----
"""Register one MCP server in a local OpenCode workspace (DRY core).

    Mirrors the per-package ``setup_local.run`` contract: refuses
    global config dirs, backs up ``opencode.json`` before writing,
    preserves other servers/environment, injects UTF-8 env vars,
    preserves BOM when present, and never overwrites an existing
    ``AGENTS.md`` (writes the package guide instead).
    """
target = Path(target_dir).expanduser().resolve()
global_dirs = (
⋮----
resolved_global = Path(global_dir).resolve()
⋮----
config_path = target / "opencode.json"
backup_path = target / "opencode.json.bak"
warnings: list[str] = []
backup: str | None = None
had_bom = False
⋮----
mcp_config = payload.get("mcp")
⋮----
mcp_config = {}
⋮----
backup = str(backup_path.resolve())
⋮----
payload = {"$schema": "https://opencode.ai/config.json", "mcp": {}}
mcp_config = payload["mcp"]
⋮----
existing = mcp_config.get(server_name)
entry: dict[str, Any] = dict(existing) if isinstance(existing, dict) else {}
environment = entry.get("environment")
environment = dict(environment) if isinstance(environment, dict) else {}
⋮----
guide_source = guide_source_fn()
upper_name = server_name.replace("-", "_").upper()
short_name = (
guide_name = guide_filename or f"VF_{short_name}_GUIDE.md"
agents_path = target / "AGENTS.md"
guide_path = target / guide_name
agents_created: str | None = None
guide_created: str | None = None
⋮----
agents_created = str(agents_path.resolve())
⋮----
guide_created = str(guide_path.resolve())
⋮----
check = (
guide_key = f"{server_name.replace('-', '_')}_guide"
⋮----
"""Shared argparse CLI for per-package setup_local wrappers."""
parser = argparse.ArgumentParser(prog=prog)
⋮----
args = parser.parse_args(argv)
display = prog.removesuffix("-setup-local")
⋮----
summary = register_fn(
except Exception as exc:  # noqa: BLE001 - CLI reports, never raises
⋮----
def run(target_dir: str | Path, *, create: bool = False) -> dict[str, Any]
⋮----
global_dir = _global_config_dir()
⋮----
work_dir = target / "work"
output_dir = target / "output"
⋮----
config_path = target / "vf_core.json"
payload = {
⋮----
guide_path = target / "VF_CORE_GUIDE.md"
⋮----
def main(argv: list[str] | None = None) -> int
⋮----
parser = argparse.ArgumentParser(prog="vf-core-setup-local")
⋮----
summary = run(args.target_dir, create=args.create)
```

## File: vf-core/src/vf_core/timeline_occupancy.py
```python
"""Single source of truth for occupied timeline windows."""
⋮----
OccupancyTrack = Literal[
⋮----
class OccupancyInterval(BaseModel)
⋮----
model_config = ConfigDict(extra="forbid")
⋮----
track: OccupancyTrack
start_sec: float = Field(ge=0.0)
end_sec: float = Field(ge=0.0)
⋮----
@model_validator(mode="after")
    def _check_bounds(self) -> OccupancyInterval
⋮----
def _band_for_z(z_hint: int) -> OccupancyTrack
⋮----
"""Merge overlapping/touching ``(start, end)`` windows, sorted."""
ordered = sorted(
merged: list[tuple[float, float]] = []
⋮----
"""Return the parts of ``windows`` not covered by ``blockers``."""
blocking = merge_windows(blockers)
remaining: list[tuple[float, float]] = []
⋮----
segments = [(float(start), float(end))]
⋮----
pieces: list[tuple[float, float]] = []
⋮----
segments = pieces
⋮----
class TimelineOccupancy(BaseModel)
⋮----
"""Occupied windows per logical track, built from a job state."""
⋮----
windows: list[OccupancyInterval] = Field(default_factory=list)
⋮----
wanted = set(tracks) if tracks else None
⋮----
free = subtract_windows(
⋮----
def _job_path_for_job(job: JobState) -> Path
⋮----
root = Path(job.project_dir).expanduser()
⋮----
state_dir = root / "_dados" / "state"
⋮----
candidates = sorted(state_dir.glob("*_job_state.json"))
⋮----
path = Path(raw).expanduser()
⋮----
bases = [project_dir, job_path.parent] if project_dir else [
candidates = [base / path for base in bases if base is not None]
⋮----
"""Build occupancy from a job's manifests and scene map.

    Accepts a ``JobState`` instance or a path to its JSON file.
    Missing manifests/scene map simply contribute no windows.
    """
⋮----
job = source
job_path = _job_path_for_job(job)
⋮----
job_path = Path(source).expanduser()
job = read_json_model(job_path, JobState)
project_dir = Path(job.project_dir).expanduser()
windows: list[OccupancyInterval] = []
⋮----
manifest_path = _resolve_from_job(
⋮----
manifest = read_json_model(manifest_path, StageManifest)
⋮----
camera_fx = (manifest.meta or {}).get("v1_camera_fx")
⋮----
fx_start = float(item.get("start_sec") or 0.0)
fx_end = float(item.get("end_sec") or 0.0)
⋮----
scene_path = _resolve_from_job(
⋮----
payload = json.loads(
⋮----
payload = None
```

## File: vf-core/src/vf_core/video_cache.py
```python
"""Shared per-video cache (``_vf_cache/``) reused across projects.

One Whisper/decupagem/scene-map/dialogue analysis per source
video, keyed by a deterministic fingerprint of the file bytes, so
every format/project derived from the same video reuses the same
verified base instead of re-running the expensive stages.
"""
⋮----
_FINGERPRINT_CHUNK = 1_048_576
⋮----
_SHARED_CACHE_DISABLED_VALUES = {"1", "true", "yes", "on"}
⋮----
_PRUNE_MARKER_DIRS = ("cut_work", "base_export", "audio_cache")
⋮----
def is_shared_cache_disabled() -> bool
⋮----
"""True when ``VF_STUDIO_DISABLE_SHARED_CACHE`` opts out of ``_vf_cache/``."""
value = os.environ.get(
⋮----
def compute_video_fingerprint(video_path: Path) -> str
⋮----
"""SHA-256 streaming of the whole ``video_path`` file (1 MiB blocks).

    Independent of ``mtime_ns``, path or file name: the same bytes
    copied elsewhere hash identically, and flipping a single byte
    anywhere in the file changes the fingerprint.
    """
path = Path(video_path).expanduser()
⋮----
digest = hashlib.sha256()
⋮----
def video_cache_dir_name(video_path: Path, fingerprint: str) -> str
⋮----
stem = Path(video_path).stem or "video"
⋮----
def resolve_video_cache_dir(video_path: Path) -> Path
⋮----
"""``$VF_STUDIO_VIDEO_CACHE_DIR/<stem>_<fp12>`` or beside the video."""
video = Path(video_path).expanduser()
fingerprint = compute_video_fingerprint(video)
name = video_cache_dir_name(video, fingerprint)
env_value = os.environ.get("VF_STUDIO_VIDEO_CACHE_DIR", "").strip()
⋮----
def video_cache_index_path(cache_dir: Path) -> Path
⋮----
def read_video_cache_index(cache_dir: Path) -> dict[str, Any]
⋮----
path = video_cache_index_path(Path(cache_dir))
⋮----
payload = json.loads(path.read_text(encoding="utf-8-sig"))
⋮----
"""Merge ``updates`` into ``cache_index.json`` atomically.

    When the shared cache is disabled, nothing is read from or
    written to ``_vf_cache/``; the proposed updates are echoed back
    with ``reason="shared_cache_disabled"`` so callers keep working.
    """
⋮----
cache = Path(cache_dir)
⋮----
index = read_video_cache_index(cache)
⋮----
def _cache_dir_size(path: Path) -> int
⋮----
total = 0
⋮----
def _is_cache_child(path: Path) -> bool
⋮----
"""Evict stale/oversized per-video cache entries under ``cache_root``.

    Fail-closed: only direct child directories that look like cache
    entries (``cache_index.json`` or a ``cut_work``/``base_export``/
    ``audio_cache`` marker) are ever considered; loose files and
    unrelated folders are left untouched. Entries older than
    ``max_age_days`` (by directory mtime) go first, then the oldest
    remaining entries until the total fits ``max_total_gb``.
    ``dry_run`` computes the same payload without deleting.
    """
root = Path(cache_root).expanduser()
empty: dict[str, Any] = {
⋮----
now = time.time()
max_age_sec = float(max_age_days) * 86400.0
max_total_bytes = int(float(max_total_gb) * (1024**3))
entries: list[tuple[Path, int, float]] = []
⋮----
mtime = child.stat().st_mtime
⋮----
removed: list[str] = []
kept: list[str] = []
freed_bytes = 0
remaining_bytes = 0
survivors: list[tuple[Path, int, float]] = []
⋮----
total_survivors = sum(size for _child, size, _mtime in survivors)
⋮----
"""Append/replace the verified base entry for a decupagem key."""
⋮----
bases = [
⋮----
def audio_cache_path(video_path: Path, cache_key: str) -> Path
⋮----
"""Deterministic WAV cache slot for a dialogue fingerprint key."""
safe_key = re.sub(r"[^A-Za-z0-9_-]", "-", str(cache_key)).strip("-_")
⋮----
safe_key = hashlib.sha256(
⋮----
"""Global shared media pool dir (``$VF_STUDIO_MEDIA_POOL_DIR/<kind>``
    or ``~/.vf-studio/pool/<kind>``), created on demand."""
⋮----
env_value = os.environ.get(
root = (
pool = root / kind
⋮----
"""Mirror ``scene_map_path`` into ``<cache>/base_export/``."""
cache_dir = resolve_video_cache_dir(Path(video_path).expanduser())
dest = cache_dir / "base_export" / "scene_map.json"
source = Path(scene_map_path).expanduser()
⋮----
index = read_video_cache_index(cache_dir)
available: list[dict[str, Any]] = []
⋮----
bases = index.get("bases", [])
⋮----
base_export = Path(str(entry.get("base_export") or ""))
⋮----
base_export = cache_dir / base_export
⋮----
"""Clone a verified cached decupagem into ``output_dir/_dados/``.

    Returns a cache-miss payload (never raises for a miss) when no
    verified base exists for the current video fingerprint; an
    edited source file changes the fingerprint and therefore
    misses instead of reusing a stale transcript.
    """
⋮----
video = Path(video_path).expanduser().resolve()
⋮----
cache_dir = resolve_video_cache_dir(video)
⋮----
base_export = _find_verified_base(
⋮----
output = Path(output_dir).expanduser().resolve()
layout = ensure_project_layout(output)
copied: dict[str, Path] = {}
⋮----
source = base_export / name
⋮----
target = layout.state_dir / name
⋮----
script_source = base_export / "edited_script.txt"
⋮----
profile_name = channel_profile or "default"
⋮----
profile = load_channel_profile(profile_name)
resolved_hide_v1 = (
⋮----
profile_name = "default"
resolved_hide_v1 = False if hide_v1 is None else bool(hide_v1)
base_meta: dict[str, Any] = {}
meta_source = base_export / "base_meta.json"
⋮----
parsed_meta = json.loads(
⋮----
base_meta = parsed_meta
⋮----
base_meta = {}
raw_corrections = base_meta.get("text_corrections")
text_corrections = (
raw_glossary = base_meta.get("glossary")
glossary = (
⋮----
def _copied_path(name: str) -> str
⋮----
target = copied.get(name)
⋮----
stem = video.stem or "video"
job = JobState(
job_path = layout.state_dir / f"{stem}_job_state.json"
```

## File: vf-cut/src/vf_cut/aligner.py
```python
"""On-demand phonetic CTC alignment for trimmed clips."""
⋮----
ALIGNER_SAMPLE_RATE = 16000
ALIGNER_PAD_SEC = 0.15
ALIGNER_CACHE_VERSION = "4.2"
ALIGNER_MODELS: dict[str, str] = {
⋮----
_ALIGNER_CACHE: dict[tuple[str, str], tuple[Any, Any]] = {}
⋮----
class AlignerError(RuntimeError)
⋮----
"""Raised when CTC alignment cannot complete."""
⋮----
_PT_DIGITS = (
_PT_TENS = {
⋮----
def aligner_status() -> dict[str, object]
⋮----
"""Return optional CTC aligner availability without loading a model."""
torch_ok = importlib.util.find_spec("torch") is not None
transformers_ok = (
cuda = False
⋮----
cuda = bool(torch.cuda.is_available())
⋮----
torch_ok = False
⋮----
ok = torch_ok and transformers_ok
result: dict[str, object] = {
⋮----
def unload_aligner_models() -> None
⋮----
"""Drop cached CTC models and release CUDA memory when available."""
⋮----
def _fold_text(text: str) -> str
⋮----
normalized = unicodedata.normalize("NFKD", text.casefold())
⋮----
def _number_to_pt(value: int) -> str
⋮----
prefix = _PT_TENS[tens]
⋮----
def _normalize_word_for_ctc(text: str) -> str
⋮----
"""Keep letters and accents, spelling digits in Portuguese."""
parts: list[str] = []
⋮----
chunk = match.group()
⋮----
candidates = (
seen: set[str] = set()
⋮----
token_id = vocab.get(candidate)
⋮----
token_ids: list[int] = []
word_specs: list[tuple[int, int]] = []
delimiter_raw = vocab.get("|")
delimiter_id = (
⋮----
normalized = _normalize_word_for_ctc(word.text)
word_ids: list[int] = []
⋮----
token_id = _ctc_char_id(character, vocab, blank_id)
⋮----
"""Return one (start, end_exclusive) frame span per CTC token."""
probs = np.asarray(log_probs, dtype=np.float64)
tokens = list(token_ids)
⋮----
states = [blank_id]
⋮----
state_count = len(states)
⋮----
score = np.full((frames, state_count), -np.inf, dtype=np.float64)
back = np.full((frames, state_count), -1, dtype=np.int16)
⋮----
states_arr = np.asarray(states, dtype=np.int64)
state_indices = np.arange(state_count, dtype=np.int64)
skip_mask = np.zeros(state_count, dtype=bool)
⋮----
valid_states = (states_arr >= 0) & (states_arr < vocab_size)
clipped_states = np.clip(states_arr, 0, vocab_size - 1)
⋮----
previous_scores = score[frame - 1]
stay = previous_scores
step1 = np.full(state_count, -np.inf, dtype=np.float64)
⋮----
step2 = np.full(state_count, -np.inf, dtype=np.float64)
⋮----
candidates = np.stack((stay, step1, step2), axis=0)
best_index = np.argmax(candidates, axis=0)
best = np.take_along_axis(
previous = state_indices - best_index
valid = np.isfinite(best) & valid_states
⋮----
end_candidates = [state_count - 1]
⋮----
end_state = max(
⋮----
path = [0] * frames
⋮----
previous = int(back[frame, path[frame]])
⋮----
path_arr = np.asarray(path, dtype=np.int64)
spans: list[tuple[int, int]] = []
⋮----
token_state = 2 * token_index + 1
token_frames = np.flatnonzero(path_arr == token_state)
⋮----
def _inference_context()
⋮----
def _resolve_device(device: str) -> str
⋮----
def _model_device(model: Any) -> Any
⋮----
parameters = getattr(model, "parameters", None)
⋮----
first = next(iter(parameters()), None)
⋮----
def _move_inputs_to_device(inputs: Any, device: Any) -> Any
⋮----
move = getattr(inputs, "to", None)
⋮----
target = _resolve_device(device)
cached = _ALIGNER_CACHE.get((model_id, target))
⋮----
feature_extractor = Wav2Vec2FeatureExtractor.from_pretrained(model_id)
tokenizer = Wav2Vec2CTCTokenizer.from_pretrained(model_id)
processor = Wav2Vec2Processor(
model = AutoModelForCTC.from_pretrained(model_id)
effective = target
⋮----
model = model.to(target)
⋮----
effective = "cpu"
model = model.to("cpu")
⋮----
actual = _model_device(model)
actual_key = str(actual) if actual is not None else effective
value = (model, processor)
⋮----
sample_16k = slice_start + frame * frame_samples
⋮----
start = max(clip.start_sample, min(start_sample, clip.end_sample - 1))
end = max(start + 1, min(end_sample, clip.end_sample))
⋮----
"""Align clip.words to audio with a wav2vec2 CTC model."""
⋮----
audio = np.asarray(audio_16k, dtype=np.float32)
⋮----
start_16k = max(
end_16k = min(
⋮----
pad = int(round(ALIGNER_PAD_SEC * ALIGNER_SAMPLE_RATE))
slice_start = max(0, start_16k - pad)
slice_end = min(audio.size, end_16k + pad)
segment = audio[slice_start:slice_end]
⋮----
model_id = ALIGNER_MODELS.get(
⋮----
tokenizer = getattr(processor, "tokenizer", None)
⋮----
vocab = tokenizer.get_vocab()
⋮----
blank_id = getattr(tokenizer, "pad_token_id", 0)
⋮----
blank_id = 0
⋮----
inputs = processor(
inputs = _move_inputs_to_device(inputs, _model_device(model))
⋮----
outputs = model(**inputs)
logits = getattr(outputs, "logits", outputs)
⋮----
logits = logits.detach().cpu().float().numpy()
logits = np.asarray(logits, dtype=np.float64)
⋮----
logits = logits[0]
⋮----
log_probs = logits - np.logaddexp.reduce(
⋮----
spans = _viterbi_align_tokens(
⋮----
frame_samples = segment.size / log_probs.shape[0]
aligned: list[Word | None] = [None] * len(clip.words)
⋮----
start_frame = spans[start_token][0]
end_frame = spans[start_token + token_count - 1][1]
⋮----
previous_end = clip.start_sample
⋮----
previous_end = aligned[previous].end_sample
⋮----
next_start = clip.end_sample
⋮----
next_start = aligned[following].start_sample
⋮----
next_start = min(clip.end_sample, previous_end + 1)
midpoint = (previous_end + next_start) // 2
start = max(clip.start_sample, min(previous_end, midpoint))
end = max(start + 1, min(next_start, clip.end_sample))
⋮----
result: list[Word] = []
⋮----
candidate = aligned[word_index]
⋮----
start = max(previous_end, candidate.start_sample)
end = max(start + 1, candidate.end_sample)
⋮----
start = max(clip.start_sample, clip.end_sample - 1)
end = clip.end_sample
⋮----
end = min(clip.end_sample, start + 1)
⋮----
previous_end = end
⋮----
def _cache_key(clip: AtomicClip, model_id: str) -> str
⋮----
digest = hashlib.sha256(
⋮----
def _read_cache(path: Path) -> dict[str, list[dict[str, object]]]
⋮----
payload = json.loads(path.read_text(encoding="utf-8"))
⋮----
entries = payload.get("entries")
⋮----
result: dict[str, list[dict[str, object]]] = {}
⋮----
"""Align only clips that will receive trims; preserve all other clips."""
⋮----
result = [clip.model_copy(deep=True) for clip in clips]
selected = {
# Tokenless clips ("." / "...") can never produce CTC tokens:
# skip only those, keeping every valid clip aligned.
_tokenless = {
⋮----
cache_path = (
entries = _read_cache(cache_path) if cache_path is not None else {}
aligned_ids: list[int] = []
missing: list[int] = []
⋮----
clip = result[index]
key = _cache_key(clip, model_id)
cached = entries.get(key)
⋮----
words = [Word.model_validate(item) for item in cached]
⋮----
words = []
⋮----
available = (
⋮----
def load(dev: str) -> tuple[Any, Any]
⋮----
local_result = [clip.model_copy(deep=True) for clip in result]
local_entries = dict(entries)
local_aligned = list(aligned_ids)
⋮----
def loader(_mid: str, _dev: str) -> tuple[Any, Any]
⋮----
clip = local_result[index]
⋮----
words = align_clip_words(
⋮----
first_error = f"{type(exc).__name__}: {exc}"
⋮----
"""Run one real CTC forward pass to prove the aligner path works."""
status = aligner_status()
⋮----
started = time.perf_counter()
⋮----
audio = np.zeros(
⋮----
model_device = _model_device(model)
inputs = _move_inputs_to_device(inputs, model_device)
⋮----
shape = getattr(logits, "shape", None)
```

## File: vf-cut/src/vf_cut/models.py
```python
"""Pydantic models and exact rational helpers for vf-cut."""
⋮----
SAMPLE_RATE = 48000
⋮----
Aggressiveness = Literal["relaxed", "balanced", "tight"]
CutMode = Literal["hard", "j_cut", "l_cut"]
AsrBackend = Literal["faster_whisper", "crisper_whisper"]
RemovalReason = Literal["silence", "discard", "word", "trim", "retake", "range"]
ClipKind = Literal["speech", "non_speech_audio"]
ClipFlag = Literal[
ReviewFlagKind = Literal[
ResidualKind = Literal[
MIN_SEGMENT_MS = 150
⋮----
def _round_fraction(value: Fraction) -> int
⋮----
"""Round a positive Fraction half up."""
⋮----
"""Convert an integral frame boundary to an integral audio sample boundary."""
⋮----
"""Convert an audio sample boundary back to the nearest frame boundary."""
⋮----
def seconds_to_samples(seconds: float, sample_rate: int = SAMPLE_RATE) -> int
⋮----
"""Convert seconds to the nearest sample boundary."""
⋮----
def samples_to_seconds(sample: int, sample_rate: int = SAMPLE_RATE) -> float
⋮----
"""Convert a sample boundary to seconds."""
⋮----
class AggressivenessProfile(BaseModel)
⋮----
model_config = ConfigDict(extra="forbid", frozen=True)
⋮----
min_silence_ms: int = Field(ge=0)
max_pause_ms: int = Field(ge=0)
pad_before_ms: int = Field(ge=30)
pad_after_ms: int = Field(ge=50)
crossfade_ms: int = Field(ge=0)
⋮----
AGGRESSIVENESS_PROFILES: dict[Aggressiveness, AggressivenessProfile] = {
⋮----
"""Resolve a profile with optional overrides, failing closed on pad floors."""
⋮----
base = AGGRESSIVENESS_PROFILES[aggressiveness]
⋮----
values = base.model_dump()
overrides = {
⋮----
class MediaInfo(BaseModel)
⋮----
model_config = ConfigDict(extra="forbid")
⋮----
path: str = Field(min_length=1)
duration_sec: float = Field(gt=0)
width: int = Field(gt=0)
height: int = Field(gt=0)
fps_num: int = Field(gt=0)
fps_den: int = Field(gt=0)
sample_rate: int = Field(default=SAMPLE_RATE, gt=0)
channels: int = Field(default=0, ge=0)
total_frames: int = Field(ge=0)
has_audio: bool = False
bit_rate: int = Field(default=0, ge=0)
audio_duration_samples: int = Field(default=0, ge=0)
audio_nb_frames: int = Field(default=0, ge=0)
video_stream_index: int = Field(default=0, ge=0)
audio_stream_index: int = Field(default=1, ge=0)
video_start_time_sec: float = 0.0
audio_start_time_sec: float = 0.0
applied_gain_db: float = 0.0
⋮----
@property
    def fps(self) -> Fraction
⋮----
@property
    def duration_samples(self) -> int
⋮----
class Word(BaseModel)
⋮----
index: int = Field(ge=0)
text: str
start_sample: int = Field(ge=0)
end_sample: int = Field(gt=0)
probability: float | None = Field(default=None, ge=0.0, le=1.0)
low_confidence: bool = False
⋮----
@model_validator(mode="after")
    def _check_bounds(self) -> Word
⋮----
class AtomicClip(BaseModel)
⋮----
clip_id: int = Field(ge=0)
kind: ClipKind = "speech"
⋮----
peak_db: float = -20.0
text: str = ""
flags: list[ClipFlag] = Field(default_factory=list)
words: list[Word] = Field(default_factory=list)
retake_group: int | None = Field(default=None, ge=0)
no_speech_prob: float = Field(default=0.0, ge=0.0, le=1.0)
vad_speech_prob: float = Field(default=1.0, ge=0.0, le=1.0)
protected_left: bool = False
protected_right: bool = False
trimmed_left: bool = False
trimmed_right: bool = False
⋮----
@model_validator(mode="after")
    def _check_bounds(self) -> AtomicClip
⋮----
class ReviewFlag(BaseModel)
⋮----
kind: ReviewFlagKind
clip_ids: list[int] = Field(default_factory=list)
edit_sec: float | None = Field(default=None, ge=0.0)
source_start_sec: float = Field(ge=0.0)
source_end_sec: float = Field(gt=0.0)
snippet: str = ""
note: str = ""
⋮----
class ResidualRepetition(BaseModel)
⋮----
kind: ResidualKind
sentence_ids: list[int] = Field(default_factory=list)
word_refs: list[dict[str, int]] = Field(default_factory=list)
snippet: str
similarity: float = Field(default=1.0, ge=0.0, le=1.0)
suggested_action: dict[str, object] | None = None
⋮----
class ClipExcision(BaseModel)
⋮----
start_word_index: int = Field(ge=0)
end_before_word_index: int = Field(gt=0)
expected_start_word: str | None = None
expected_end_before_word: str | None = None
force: bool = True
⋮----
@model_validator(mode="after")
    def _check_bounds(self) -> ClipExcision
⋮----
class ClipTrim(BaseModel)
⋮----
trim_start_at_word_index: int | None = Field(default=None, ge=0)
trim_end_before_word_index: int | None = Field(default=None, ge=0)
excise_ranges: list[ClipExcision] = Field(default_factory=list)
⋮----
force: bool = False
⋮----
@model_validator(mode="after")
    def _check_boundary(self) -> ClipTrim
⋮----
has_start = self.trim_start_at_word_index is not None
has_end = self.trim_end_before_word_index is not None
⋮----
class LongSilentGap(BaseModel)
⋮----
duration_sec: float = Field(gt=0.0)
edit_sec: float = Field(ge=0.0)
reason: str = "silence"
visual_motion_score: float | None = Field(default=None, ge=0.0)
visual_kind: Literal[
⋮----
@model_validator(mode="after")
    def _check_bounds(self) -> LongSilentGap
⋮----
class DestructiveDropWarning(BaseModel)
⋮----
unique_content_words: int = Field(ge=1)
coverage_ratio: float = Field(ge=0.0, le=1.0)
⋮----
note: str
⋮----
@model_validator(mode="after")
    def _check_bounds(self) -> DestructiveDropWarning
⋮----
class BrokenContinuityWarning(BaseModel)
⋮----
previous_kept_clip_id: int | None = None
dropped_between_ids: list[int] = Field(default_factory=list)
starts_with: str
⋮----
class DiscardRange(BaseModel)
⋮----
start_sec: float | None = Field(default=None, ge=0.0)
end_sec: float | None = Field(default=None, ge=0.0)
start_sample: int | None = Field(default=None, ge=0)
end_sample: int | None = Field(default=None, ge=0)
reason: str = "manual_range"
⋮----
@model_validator(mode="after")
    def _check_range(self) -> DiscardRange
⋮----
has_seconds = self.start_sec is not None and self.end_sec is not None
has_samples = (
⋮----
def to_samples(self, sample_rate: int = SAMPLE_RATE) -> tuple[int, int]
⋮----
class RemovedSegment(BaseModel)
⋮----
source_in_sample: int = Field(ge=0)
source_out_sample: int = Field(gt=0)
reason: RemovalReason = "trim"
⋮----
@model_validator(mode="after")
    def _check_bounds(self) -> RemovedSegment
⋮----
class CutSegment(BaseModel)
⋮----
clip_id: str = Field(min_length=1)
⋮----
# Video (frame boundaries exact)
source_in_frame: int = Field(ge=0)
source_out_frame: int = Field(gt=0)
timeline_in_frame: int = Field(ge=0)
timeline_out_frame: int = Field(gt=0)
⋮----
# Audio (samples at 48000 Hz; shifted at joins for J/L-cut)
audio_source_in_sample: int = Field(ge=0)
audio_source_out_sample: int = Field(gt=0)
audio_timeline_in_sample: int = Field(ge=0)
audio_timeline_out_sample: int = Field(gt=0)
fade_in_samples: int = Field(ge=0)
fade_out_samples: int = Field(ge=0)
first_word_start_sample: int = Field(ge=0)
last_word_end_sample: int = Field(ge=0)
applied_join_in: CutMode = "hard"
⋮----
@model_validator(mode="after")
    def _check_bounds(self) -> CutSegment
⋮----
class RiskyCut(BaseModel)
⋮----
clip_id: str
edge: Literal["start", "end"]
⋮----
source_sec: float = Field(ge=0.0)
edge_db: float
margin_above_floor_db: float
nearby_word: str = ""
severity: Literal["advisory", "high"] = "advisory"
⋮----
class CutStats(BaseModel)
⋮----
segment_count: int = Field(default=0, ge=0)
removed_count: int = Field(default=0, ge=0)
applied_offsets_count: int = Field(default=0, ge=0)
skipped_offsets_count: int = Field(default=0, ge=0)
clamped_offsets_count: int = Field(default=0, ge=0)
rms_protected_edges: int = Field(default=0, ge=0)
auto_dropped_hallucinations: int = Field(default=0, ge=0)
auto_dropped_retakes: int = Field(default=0, ge=0)
⋮----
class VerifySummary(BaseModel)
⋮----
dead_silences_count: int = Field(default=0, ge=0)
dead_silences: list[dict[str, object]] = Field(default_factory=list)
heard_repetitions_count: int = Field(default=0, ge=0)
heard_repetitions: list[dict[str, object]] = Field(default_factory=list)
elapsed_sec: float = Field(default=0.0, ge=0.0)
verify_script_path: str = ""
verify_report_path: str = ""
plan_signature: str = ""
incremental_chunks_reused: int = Field(default=0, ge=0)
incremental_chunks_transcribed: int = Field(default=0, ge=0)
⋮----
class CutPlan(BaseModel)
⋮----
version: str = "4.0"
source_path: str = Field(min_length=1)
media: MediaInfo
aggressiveness: Aggressiveness
profile: AggressivenessProfile
cut_mode: CutMode
cut_offset_ms: int = Field(default=120, ge=0, le=500)
handle_check: bool = True
segments: list[CutSegment] = Field(default_factory=list)
removed_segments: list[RemovedSegment] = Field(default_factory=list)
total_timeline_samples: int = Field(ge=0)
edited_duration_sec: float = Field(ge=0)
stats: CutStats = Field(default_factory=CutStats)
repetition_gate_passed: bool = True
residual_repetitions: list[ResidualRepetition] = Field(default_factory=list)
aligned_clip_ids: list[int] = Field(default_factory=list)
skipped_tokenless_clip_ids: list[int] = Field(
auto_applied_actions: list[dict[str, object]] = Field(
verify_cached: bool = False
aligner_error: str | None = None
dropped_clip_ids: list[int] = Field(default_factory=list)
confirmed_keep_clip_ids: list[int] = Field(default_factory=list)
confirm_verify_clip_ids: list[int] = Field(default_factory=list)
review_flags: list[ReviewFlag] = Field(default_factory=list)
confirm_drop_clip_ids: list[int] = Field(default_factory=list)
destructive_drop_warnings: list[DestructiveDropWarning] = Field(
broken_continuity_warnings: list[BrokenContinuityWarning] = Field(
applied_trims: list[ClipTrim] = Field(default_factory=list)
reverted_trims: list[dict[str, object]] = Field(default_factory=list)
long_silent_gaps: list[LongSilentGap] = Field(default_factory=list)
offset_status: str = ""
risky_cuts: list[RiskyCut] = Field(default_factory=list)
verify_summary: VerifySummary | None = None
⋮----
@model_validator(mode="after")
    def _check_plan(self) -> CutPlan
⋮----
fps_num = self.media.fps_num
fps_den = self.media.fps_den
first = self.segments[0]
⋮----
video_shift = frame_to_sample(
audio_shift = (
⋮----
last = self.segments[-1]
expected_total = frame_to_sample(last.timeline_out_frame, fps_num, fps_den)
```

## File: vf-cut/src/vf_cut/planner_trims.py
```python
"""Acoustic trim helpers and shared planner text/restart utilities."""
⋮----
# Preserve the planner's v4.2 stopword behavior: "gente"/"acho" are
# content words for editorial gates even though ASR treats them as fillers.
_STOPWORDS = frozenset(_ASR_STOPWORDS - {"acho", "gente"})
⋮----
TAIL_ACTIVE_RMS_MARGIN_DB = 6.0
⋮----
TAIL_ACTIVE_HF_MARGIN_DB = 9.0
⋮----
TAIL_MAX_EXPAND_MS = 80
⋮----
TAIL_BREATH_MS = 35
⋮----
TAIL_NEXT_WORD_GUARD_MS = 15
⋮----
START_ATTACK_CUSHION_MS = 15
⋮----
FORCED_EDGE_FADE_MS = 6
⋮----
PEAK_PRE_GUARD_MS = 30
⋮----
PEAK_POST_GUARD_MS = 20
⋮----
PEAK_MAX_SHIFT_MS = 90
⋮----
VERIFY_DISCARD_SNAP_MS = 40
⋮----
class PlannerError(RuntimeError)
⋮----
"""Raised when a cut plan cannot be built from the available inputs."""
⋮----
def _normalize_tokens(text: str) -> list[str]
⋮----
folded = unicodedata.normalize("NFKD", text.casefold())
folded = "".join(
⋮----
def _merge_clip_trim(existing: ClipTrim, incoming: ClipTrim) -> ClipTrim
⋮----
"""Merge ``incoming`` into ``existing`` field by field (additive)."""
⋮----
start_index = incoming.trim_start_at_word_index
expected_start = incoming.expected_start_word
⋮----
expected_start = existing.expected_start_word
⋮----
start_index = existing.trim_start_at_word_index
⋮----
end_index = incoming.trim_end_before_word_index
expected_end = incoming.expected_end_before_word
⋮----
expected_end = existing.expected_end_before_word
⋮----
end_index = existing.trim_end_before_word_index
⋮----
merged_ranges = list(existing.excise_ranges)
⋮----
order: list[int] = []
by_id: dict[int, ClipTrim] = {}
⋮----
def _clip_text_tokens(text: str) -> list[str]
⋮----
candidate = max(lower, min(candidate, upper))
⋮----
threshold = hf_floor_db + 9.0
bin_samples = SAMPLE_RATE // 100
start_bin = max(0, lower // bin_samples)
end_bin = min(
last_high: int | None = None
⋮----
value = hf_rms_db[index]
⋮----
last_high = index
⋮----
protected = (last_high + 1) * bin_samples
⋮----
fallback = max(
⋮----
fifteen_ms = int(round(0.015 * SAMPLE_RATE))
fifty_ms = int(round(0.050 * SAMPLE_RATE))
⋮----
start = lower
end = upper
⋮----
start = max(clip.start_sample + 1, lower - fifteen_ms)
end = min(clip.end_sample - 1, upper + fifty_ms)
⋮----
start = max(clip.start_sample + 1, lower - fifty_ms)
end = min(clip.end_sample - 1, upper + fifteen_ms)
⋮----
start_bin = max(0, start // bin_samples)
end_bin = min(rms.size, end // bin_samples + 1)
⋮----
window = rms[start_bin:end_bin]
finite = np.isfinite(window)
⋮----
index = int(np.nanargmin(np.where(finite, window, np.inf)))
candidate = (start_bin + index) * bin_samples + bin_samples // 2
⋮----
step = bin_samples
breath = int(round(TAIL_BREATH_MS / 1000.0 * SAMPLE_RATE))
guard = int(
max_expand = int(
clip_start = clip.start_sample + 1
clip_end = clip.end_sample - 1
⋮----
index = sample // bin_samples
⋮----
value = float(values[index])
⋮----
rms_threshold = (
quiet_threshold = (
zero_pause_threshold = (
hf_threshold = (
⋮----
def rising_safe_position(start: int, end: int) -> int
⋮----
current = start
current_rms = value_at(rms, current)
⋮----
next_position = current + step
next_rms = value_at(rms, next_position)
⋮----
current = next_position
current_rms = next_rms
⋮----
def finish(position: int) -> int
⋮----
position = max(position, lower)
⋮----
search_end = min(
⋮----
valley = find_valley_midpoint(
lower_rms = value_at(rms, lower)
⋮----
position = int(
position = max(
⋮----
position = _hf_protected_cut(
⋮----
position = rising_safe_position(
dropped_mid = (
cap = min(
⋮----
current = position
⋮----
position = max(position, current)
⋮----
position = max(candidate, lower) if upper > lower else candidate
⋮----
hard_cap = upper - guard
⋮----
hard_cap = min(clip_end, position + 4 * step)
hard_cap = max(clip_start, hard_cap)
expand_limit = min(hard_cap, lower + max_expand)
⋮----
upper_value = value_at(rms, upper)
candidate_value = value_at(rms, candidate)
no_pause = (
⋮----
prev_start_bin = max(
prev_end_bin = min(
prev_slice = rms[
⋮----
prev_peak_bin = prev_start_bin + int(
drop_start_bin = max(
drop_end_bin = min(
drop_search_start = max(
drop_search_end = min(
⋮----
drop_slice = rms[
⋮----
drop_peak_bin = drop_search_start + int(
prev_peak_db = float(rms[prev_peak_bin])
drop_peak_db = float(rms[drop_peak_bin])
⋮----
previous_peak_sample = (
dropped_peak_sample = (
search_start = max(
⋮----
candidate = int(
candidate = _hf_protected_cut(
fade_limit = min(
target = min(
⋮----
next_position = min(
next_rms = value_at(
⋮----
candidate = next_position
⋮----
upper_rms = value_at(rms, upper)
⋮----
syllable_cap = min(
⋮----
candidate = _min_rms_cut(
⋮----
base_rms = value_at(rms, position)
candidate_quiet = (
⋮----
rms_active = active(
hf_active = active(
⋮----
position = min(position, hard_cap)
⋮----
can_breathe = (
⋮----
breath_cap = hard_cap
⋮----
breath_cap = min(breath_cap, upper - guard)
target = min(position + breath, breath_cap)
⋮----
next_position = min(position + step, target)
⋮----
position = next_position
⋮----
left = clip.words[left_index]
right = clip.words[right_index]
⋮----
dropped = clip.words[left_index]
kept = clip.words[right_index]
lower = dropped.end_sample
upper = kept.start_sample
position = candidate
⋮----
position = int(round(valley.split_sec * SAMPLE_RATE))
⋮----
cushion = int(
⋮----
position = max(position, lower + cushion)
⋮----
position = min(position, upper)
⋮----
actual = clip.words[index].text
preview = " ".join(
⋮----
def _expected_word_matches(actual: str, expected: str) -> bool
⋮----
_RESTART_SPLIT_RE = re.compile(r"(?:\.{3,}|…|[,;])\s*")
⋮----
left_tail = list(left_tokens[-8:])
right_head = list(right_tokens[:6])
right_content = [
⋮----
base = len(left_tokens) - len(left_tail)
⋮----
left_content = [
⋮----
matched = 0
limit = min(len(left_content), len(right_content))
⋮----
left_start = max(0, len(left_tokens) - 8)
⋮----
max_length = min(
⋮----
has_content = any(
⋮----
def _has_internal_restart(text: str) -> bool
⋮----
parts = [
⋮----
left_tokens = _clip_text_tokens(left)
right_tokens = _clip_text_tokens(right)
⋮----
previous = clip.words[left_index]
following = clip.words[right_index]
lower = previous.end_sample
upper = following.start_sample
contrast = 0.0
duration_ms = 0.0
⋮----
candidate = (lower + upper) // 2
⋮----
start_sec = lower / SAMPLE_RATE
end_sec = upper / SAMPLE_RATE
⋮----
candidate = int(round(valley.split_sec * SAMPLE_RATE))
contrast = valley.contrast_db
duration_ms = valley.duration_ms
⋮----
hf_lower = lower if upper > lower else clip.start_sample + 1
hf_upper = upper if upper > lower else clip.end_sample - 1
⋮----
candidate = max(
⋮----
working = [clip.model_copy(deep=True) for clip in clips]
by_id = {clip.clip_id: clip for clip in working}
rms = (
hf = (
hf_floor = estimate_hf_noise_floor_db(hf) if hf is not None else None
noise_floor = estimate_noise_floor_db(rms) if rms is not None else None
applied: list[ClipTrim] = []
reverted: list[dict[str, object]] = []
excised_ranges: list[DiscardRange] = []
used_excision = False
seen: set[int] = set()
aligned_ids = set(aligned_clip_ids or ())
⋮----
clip = by_id.get(trim.clip_id)
⋮----
original = clip.model_copy(deep=True)
aligned = clip.clip_id in aligned_ids
start_index = 0
end_index = len(clip.words)
⋮----
index = trim.trim_end_before_word_index
⋮----
candidate = _tail_protected_boundary(
⋮----
last_tokens = _clip_text_tokens(clip.text)
⋮----
end_index = index
⋮----
index = trim.trim_start_at_word_index
⋮----
candidate = _start_protected_boundary(
⋮----
start_index = index
⋮----
word_count = len(clip.words)
ranges: list[tuple[int, int]] = []
⋮----
original_start = excision.start_word_index
original_end = excision.end_before_word_index
⋮----
current_start = original_start - start_index
current_end = original_end - start_index
⋮----
check_index = (
⋮----
cut_end = _start_protected_boundary(
cut_start = _tail_protected_boundary(
⋮----
used_excision = True
⋮----
radius = int(
snapped_ranges: list[DiscardRange] = []
forced: set[int] = set()
⋮----
def snap(sample: int) -> int
⋮----
start_sec = max(0.0, (sample - radius) / SAMPLE_RATE)
end_sec = (sample + radius) / SAMPLE_RATE
⋮----
new_start = snap(start)
new_end = snap(end)
⋮----
_DANGLING_ARTICLES = frozenset(
⋮----
_TRAILING_PREPOSITIONS = frozenset(
⋮----
start_index = action.get("trim_start_at_word_index")
end_index = action.get("trim_end_before_word_index")
⋮----
lower = clip.words[start_index - 1].end_sample
upper = clip.words[start_index].start_sample
⋮----
lower = clip.words[end_index - 1].end_sample
upper = clip.words[end_index].start_sample
```

## File: tools/configure_apis.py
```python
"""Configure and test free API keys for the VF Studio providers.

Interactive menu (default) and CLI modes (``--status``, ``--set``,
``--unset``, ``--test``, ``--open``). Keys are read/written through
``vf_core.env`` helpers and are **never** printed in full — only
masked forms (``abcd...wxyz``) ever reach stdout/stderr.
"""
⋮----
HttpGetFn = Callable[..., Any]
⋮----
API_SPECS: tuple[dict[str, Any], ...] = (
⋮----
_SPEC_BY_ID = {str(spec["id"]): spec for spec in API_SPECS}
_SPEC_BY_ENV_KEY = {str(spec["env_key"]): spec for spec in API_SPECS}
⋮----
def _spec_by_id(provider_id: str) -> dict[str, Any]
⋮----
spec = _SPEC_BY_ID.get(str(provider_id or "").strip().casefold())
⋮----
def _normalise_key(value: str) -> str
⋮----
text = str(value or "").strip()
⋮----
text = text[1:-1].strip()
⋮----
# Runtime precedence: workspace .env > ~/.vf-studio/.env.
# Here env_path is the persistent/explicit file and
# fallback_path is the local workspace .env, so the local
# values merge last (empty values never shadow real ones).
values: dict[str, str] = {}
⋮----
def _merge(path: Path) -> None
⋮----
env_key = str(spec["env_key"])
⋮----
def _status_label(spec: dict[str, Any], values: dict[str, str]) -> str
⋮----
value = str(values.get(str(spec["env_key"])) or "")
⋮----
request = urllib.request.Request(
⋮----
class _Response
⋮----
def __init__(self, status_code: int) -> None
⋮----
http_error: urllib.error.HTTPError | None = None
⋮----
http_error = exc
⋮----
close_fn = getattr(http_error, "close", None)
⋮----
"""Test one API key; never echoes the key back."""
spec = _spec_by_id(provider_id)
provider = str(spec["id"])
secret = _normalise_key(str(key or ""))
quoted = urllib.parse.quote(secret, safe="")
url = str(spec["test_url"]).format(key=quoted)
headers: dict[str, str] = {}
kind = str(spec["header_kind"])
⋮----
fetch = http_get_fn or _default_http_get
⋮----
result = fetch(url, headers=headers, timeout=float(timeout_sec))
except Exception as exc:  # noqa: BLE001 - mapped to erro_rede
code = getattr(exc, "code", None)
⋮----
status = int(result[0]) if result else 0
⋮----
status = int(getattr(result, "status_code", 0) or 0)
⋮----
def _verdict(provider: str, status_code: int) -> dict[str, Any]
⋮----
message = "chave_invalida"
⋮----
message = "rate_limit"
⋮----
message = "erro_rede"
⋮----
message = f"http_{status_code}"
⋮----
values = _configured_values(env_path, fallback_path)
⋮----
"""Clear a key in the primary file and mirrored local .env.

    The mirror is only written when it actually contains the key,
    so an unset never creates stray ``KEY=`` lines locally.
    """
⋮----
"""Numbered interactive menu; returns 0 on exit."""
opener = open_fn or webbrowser.open
⋮----
values = _configured_values(env_path, mirror_path)
⋮----
choice = str(input_fn("Escolha: ") or "").strip().casefold()
⋮----
tested = 0
⋮----
result = test_provider_key(
⋮----
guide = (
⋮----
spec = API_SPECS[int(choice) - 1]
⋮----
answer = str(
⋮----
current = str(values.get(str(spec["env_key"])) or "")
⋮----
raw = str(
⋮----
normalised = _normalise_key(raw)
⋮----
parser = argparse.ArgumentParser(
⋮----
args = parser.parse_args(argv)
⋮----
mirror_path: Path | None = None
fallback_path: Path | None = None
⋮----
env_path = Path(args.env_file).expanduser()
⋮----
env_path = user_env_path()
local_env = resolve_workspace_env_path()
⋮----
mirror_path = local_env
fallback_path = local_env
⋮----
spec = _SPEC_BY_ENV_KEY.get(key.strip())
⋮----
normalised = _normalise_key(value)
⋮----
spec = _SPEC_BY_ENV_KEY.get(str(args.unset_key).strip())
⋮----
spec = _spec_by_id(str(args.open_provider))
⋮----
selected = list(API_SPECS)
explicit = False
⋮----
selected = [_spec_by_id(str(args.test))]
⋮----
explicit = True
⋮----
tested_ok = True
tested_any = False
⋮----
tested_any = True
⋮----
tested_ok = False
```

## File: vf-core/src/vf_core/melt.py
```python
"""Locate and run the Kdenlive ``melt`` renderer."""
⋮----
class MeltRenderResult(BaseModel)
⋮----
model_config = ConfigDict(extra="forbid")
⋮----
project_path: str = Field(min_length=1)
output_path: str = Field(min_length=1)
mode: Literal["preview", "final"]
codec: str = Field(min_length=1)
duration_sec: float = Field(ge=0.0)
total_frames: int = Field(ge=0)
nvenc: bool = False
warning: str | None = None
⋮----
def find_melt() -> Path | None
⋮----
"""Find melt in the override, PATH or usual Kdenlive locations."""
override = os.environ.get("VF_MELT_PATH")
⋮----
candidate = Path(override).expanduser()
⋮----
found = shutil.which(name)
⋮----
roots = [
⋮----
preview = _command_preview(argv)
stderr_file = tempfile.NamedTemporaryFile(
stderr_path = Path(stderr_file.name)
popen_kwargs: dict[str, object] = {
⋮----
process: subprocess.Popen[bytes] | None = None
timed_out = False
⋮----
process = subprocess.Popen(
⋮----
**popen_kwargs,  # type: ignore[arg-type]
⋮----
deadline = time.monotonic() + timeout
⋮----
remaining = deadline - time.monotonic()
⋮----
timed_out = True
⋮----
# stderr_file was closed in the finally above (Windows-safe
# unlink/read); close again defensively before touching the path.
⋮----
except Exception:  # noqa: BLE001 - already closed in finally
⋮----
stderr_text = ""
⋮----
stderr_text = stderr_path.read_text(
⋮----
def _fps_from_root(root: Any) -> tuple[int, int]
⋮----
profile = root.find("profile")
⋮----
fps_num = int(profile.get("frame_rate_num", "25"))
fps_den = int(profile.get("frame_rate_den", "1"))
⋮----
def _profile_fps(project_path: Path) -> tuple[int, int]
⋮----
root = ET.parse(project_path).getroot()
⋮----
probe = probe_nvenc()
⋮----
"""Render a validated Kdenlive project to MP4 through melt."""
project = Path(project_path).resolve()
⋮----
parsed_root = ET.parse(project).getroot()
⋮----
validation = validate_kdenlive_file(
⋮----
melt = find_melt()
⋮----
output = Path(output_path)
⋮----
total_frames = int(validation["total_frames"])
expected_duration = (
⋮----
temporary = output.parent / f".tmp.{uuid4().hex}.mp4"
command = [
environment = os.environ.copy()
⋮----
probe = probe_media(temporary)
tolerance = max(2.0 * fps_den / fps_num, 0.20)
```

## File: vf-cut/src/vf_cut/__init__.py
```python
"""vf-cut: standalone AI rough-cut engine."""
⋮----
__version__ = "5.2.0"
```

## File: vf-cut/src/vf_cut/setup_local.py
```python
"""Register vf-cut in a local OpenCode workspace, never in the global config."""
⋮----
class SetupError(RuntimeError)
⋮----
"""Raised when local workspace registration cannot proceed safely."""
⋮----
def _project_root() -> Path | None
⋮----
"""Return the source checkout root when vf-cut runs from a project."""
⋮----
pyproject = parent / "pyproject.toml"
⋮----
text = pyproject.read_text(encoding="utf-8")
⋮----
def _uv_available() -> bool
⋮----
def _mcp_command() -> list[str]
⋮----
project_root = _project_root()
⋮----
def _guide_source() -> Path
⋮----
repository_guide = Path(__file__).resolve().parents[2] / "AGENTS.md"
⋮----
packaged_guide = Path(__file__).resolve().parent / "AGENTS.md"
⋮----
"""Register the vf-cut MCP server in ``target_dir/opencode.json``.

    Delegates the shared registration mechanics to
    ``vf_core.setup_local.register_mcp_package`` (global-config
    refusal, backup, BOM preservation, guide handling), keeping
    the vf-cut public contract (``vf_cut_guide`` key, command and
    self-check) intact.
    """
target = Path(target_dir).expanduser().resolve()
⋮----
def main(argv: list[str] | None = None) -> int
⋮----
parser = argparse.ArgumentParser(prog="vf-cut-setup-local")
⋮----
args = parser.parse_args(argv)
⋮----
summary = run(
```

## File: vf-cut/AGENTS.md
```markdown
# vf-cut v5.2.0 — Kdenlive-first, cache compartilhado e gate blindado
Você opera o motor `vf-cut` via MCP. Trabalhe dentro da pasta do vídeo.
## Pergunta única no início (NUNCA pergunte depois)
Padrão do usuário: `aggressiveness="tight"`, `cut_mode="hard"`; Retakes: remover takes repetidos mantendo o último (padrão); patrocínio e `[FILLER]` mantidos; silêncios e B-roll mudo cortados; `targets=["kdenlive"]` (preview/final são opt-in; para tela de código/terminal use `preview_height=720`).
1. Confirme em **um único bloco curto** apenas o que faltar: vídeo(s) + tema/glossário e se mantém o padrão acima. Sem glossário, rode `cut_analyze(..., sample_only=True)` (~4 s), extraia 15–35 termos de `sample_text` e repita com `glossary=[...]`.
2. Se o usuário já passou o vídeo e pediu o padrão, **execute direto**.
## Fluxo obrigatório (autônomo após o início)
0. `cut_health(work_dir)`: confira FFmpeg, CUDA, NVENC, disco, `vad_ok`, `code_mtime`, `vad`, `aligner.ok`, `aligner.probe.ok`, `aligner.probe.device_used` e `forward_ok`; se `ok: false` ou `aligner.probe.ok: false`, pare e mostre `error_code`/`aligner.probe.error`.
1. `cut_analyze(video_path, work_dir, language, model_size="large-v3", asr_backend="faster_whisper", min_silence_ms=220, silence_threshold_db=None, glossary=[...], topic="...")`.
   A transcrição usa `isolate_clips=True` (1 clipe por chamada). `work_dir=""` resolve para o `_vf_cache/` do vídeo: se `reused_from_shared_cache=true`, o Whisper já rodou 1x para este vídeo — não repita. `force=True` só se o vídeo mudar. Leia `clip_count`, `speech_clip_count`, `non_speech_clip_count`, `editorial_counts`.
2. `cut_transcript(work_dir, offset=0, limit=40, overlap=5, include_words=False)`.
   Leia 100% (`start_sec`/`end_sec`) até `next_offset == null` e `read_progress.complete == true`. Flags: `HALLUCINATION`, `EMPTY_ASR_CHECK`, `INTERNAL_RESTART`, `FILLER`, `ABORTED`, `RETAKE_CANDIDATE`, `INTERNAL_STUTTER`, `NON_SPEECH_AUDIO`.
   Clipes flagados trazem `numbered_words` (`0:palavra 1:palavra`) e `internal_restart`.
3. Regra 2B: em todo `INTERNAL_RESTART`, copie o `suggested_action` com `excise_ranges`; use `numbered_words` + `trim_clips` (`expected_start_word`/`expected_end_before_word`) se faltar.
4. `cut_plan(..., dry_run=True)` primeiro. Confira `profile_used`, `residual_repetitions`, `internal_restart`, `destructive_drop_warnings`, `broken_continuity_warnings`, `long_silent_gaps`, `risky_cuts_count`, `retake_issues_count`, `aligned_clip_ids` e `aligner_error`. Se `aligner_error` não for nulo, **pare** e reporte o texto exato; não continue sem alinhamento. `short_boundary_echo`/`boundary_overlap` são bloqueantes. Use `auto_apply_safe_actions=True` (lote seguro com rollback; clipes recém-aparados são realinhados) e `align_scope="all_kept"` no plano final; `update_mode="merge"` com `add_discard_clip_ids`, `confirm_keep_clip_ids`, `add_trim_clips` e `excise_ranges`.
   Se `destructive_drop_warnings` apontar conteúdo único/data, **aparar ou restaurar**; só use `confirm_drop_clip_ids` para retake 100% coberto. `confirm_drop_clip_ids` **não** libera inversão de take, inversão via `trim_start` nem conteúdo único `>= 5`; eco de 1 palavra após `.!?` é bloqueante. Gaps `long_silent_gaps`/`active_visual_broll`: cortar automaticamente. Repita até `repetition_gate_passed == true` e sem avisos pendentes.
5. Leia `dropped_clips_diff.md`, `review_flags` e `review_script.md` (`[EDIT` | SRC], `C{id}`): `## Cortes Arriscados` e demais seções.
6. Segunda passada: rode `cut_plan(..., update_mode="merge", verify_audio=True, dry_run=False)`. Leia 100% de `verify_script.md` (`## Problemas Ouvidos`, `## Emendas para Conferência`). Para cada `pending_heard_repetitions`, use `numbered_words` + `trim_clips`/`excise_ranges`/`discard_clip_ids`; se o trecho não estiver em `clip.words`, aplique `discard_range_suggestion` em `discard_ranges`. **Proibido** usar `confirm_verify_clip_ids` em autocorreção/troca de palavra (`autocorrection: true`); só em ênfase retórica idêntica, e liste no relatório final. Repita até `verify_passed == true` (verify incremental por *source* ±3,0 s reutiliza chunks inalterados entre passadas).
7. `cut_export(work_dir, output_dir, targets=["kdenlive"], preview_height=480, preview_fps=30, output_names=None, filename_prefix="")` (estado/relatórios em `_dados/state` + `_dados/relatorios`; a base verificada é publicada no `_vf_cache/` para reuso).
   A tool usa `require_verify=True` e bloqueia se `verify_passed != true`, `repetition_gate_passed == false` ou houver aviso destrutivo. Arquivos finais usam `<video_stem>_kdenlive.kdenlive` (default) e `<video_stem>_preview.mp4`/`_final.mp4` só no opt-in, renderizados do `.kdenlive` via melt (sem melt: `error_code="melt_missing"`); targets legados são rejeitados com `unsupported_export_target`. `cleanup_temp=False` preserva blocos.
## Regras
- Não faça perguntas depois do bloco inicial; execute até o export.
- Nunca exporte com `repetition_gate_passed == false` ou `verify_passed != true`.
- `cut_plan.json` é a fonte da verdade; use caminhos absolutos. Áudio puro vira canvas `.mkv` preto; `text_corrections` no export corrige transcript+roteiro.
- Não faça perguntas depois do início; use `confirm_drop_clip_ids` só para retake 100% coberto (nunca para inversão/conteúdo único) e `confirm_verify_clip_ids` só para ênfase retórica idêntica, sempre listando no relatório final.
- Em grupos de retake, se o último take é completo, descarte os takes anteriores fragmentados em vez de aparar o início do último take.
- `dry_run=True` não persiste estado; envie a lista completa ou use `dry_run=False` com `update_mode="merge"`. Em trims de fala colada, use `force=True`.
- Nunca descarte clipe único para contornar aviso de `trim_start`; apara a cauda do clipe anterior. Renders concorrentes no `cut_export` são isolados por `work_dir`.
- Também são bloqueantes: sujeito apagado antes de pronome anafórico, eco com `, tá?`/`, né?`, prefixo curto `2..4` e overlap `14/24`.
- Se `ok: false`, leia `error_code` e `fix_hint`; não apague arquivos.
- Ao terminar, mostre `profile_used`, flags, gate, `applied_trims`, `long_silent_gaps`, `verify_summary`, avisos e saídas.
- No verify, eco de cauda em clipe longo sugere `trim_end_before_word_index` (não descarte); `cut_plan` com `update_mode="replace"` avisa `replace_dropped_previous_trims`.
```

## File: vf-core/src/vf_core/progress.py
```python
"""Proportional task timeouts and atomic heartbeat progress files."""
⋮----
"""Deadline scaled by work size: ``min(max, base + units * per_unit)``."""
⋮----
class TaskProgress
⋮----
"""Heartbeat writer for long tasks (atomic ``progress.json``)."""
⋮----
def _write(self, current: int, message: str) -> None
⋮----
# Serialized so concurrent ThreadPoolExecutor workers cannot
# interleave temp files or corrupt the heartbeat JSON.
⋮----
def _write_locked(self, current: int, message: str) -> None
⋮----
current = max(0, int(current))
percent = (
payload = {
payload_text = (
targets = [self.work_dir / self.filename]
⋮----
safe_stage = (
stage_target = (
⋮----
# Heartbeat is best-effort: a transiently locked file
# (antivirus/indexer) must not abort long renders.
⋮----
def update(self, current: int, message: str = "") -> None
⋮----
def done(self, message: str = "ok") -> None
```

## File: vf-cut/src/vf_cut/media.py
```python
"""FFmpeg/ffprobe helpers, RMS analysis and loudness normalization."""
⋮----
FFMPEG_INSTALL_HINT = (
NORM_VERSION = "linear_16lufs"
⋮----
class MediaError(RuntimeError)
⋮----
"""Raised when a media tool or media file cannot be used."""
⋮----
@dataclass(frozen=True)
class NvencProbe
⋮----
available: bool
encoder: str
aq: bool
reason: str
⋮----
@dataclass(frozen=True)
class AnalysisAssets
⋮----
media: MediaInfo
wav_path: Path
rms_path: Path
analysis_json: Path
cached: bool
input_lufs: float = 0.0
applied_gain_db: float = 0.0
output_lufs: float = 0.0
norm_version: str = NORM_VERSION
⋮----
@dataclass(frozen=True, slots=True)
class RmsValleySplit
⋮----
split_sec: float
valley_db: float
contrast_db: float
safe_to_cut: bool
duration_ms: float = 0.0
⋮----
_DLL_DIRECTORY_HANDLES: list[object] = []
_REGISTERED_DLL_DIRS: set[str] = set()
⋮----
"""Map a ``vf_core`` media error onto the vf-cut public type."""
code = getattr(exc, "code", "media_error")
⋮----
code = "media_error"
exit_match = re.search(r"\(exit (\d+)\)", str(exc))
⋮----
def find_ffmpeg() -> str
⋮----
def find_ffprobe() -> str
⋮----
def _command_preview(argv: list[str], limit: int = 500) -> str
⋮----
text = " ".join(argv)
⋮----
def _stderr_tail(text: str, lines: int = 15) -> str
⋮----
def _with_stdin_guards(argv: list[str]) -> list[str]
⋮----
def _kill_process_tree(process: subprocess.Popen[str]) -> None
⋮----
"""Run FFmpeg/ffprobe via ``vf_core`` without inheriting MCP stdin."""
⋮----
def _ffmpeg_timeout(duration_sec: float | None) -> int
⋮----
raw = os.environ.get("VF_CUT_FFMPEG_TIMEOUT", "")
⋮----
configured = int(raw)
⋮----
configured = 0
⋮----
def _write_json_atomic(path: Path, payload: object) -> None
⋮----
stat = source.stat()
⋮----
payload = json.loads(analysis_path.read_text(encoding="utf-8-sig"))
⋮----
source = Path(video_path).resolve()
work = Path(work_dir).resolve()
⋮----
wav_path = work / "analysis_16k.wav"
rms_path = work / "rms_10ms.npy"
media_path = work / "media.json"
analysis_path = work / "analysis.json"
cache_path = work / "analysis_cache.json"
⋮----
media_info = MediaInfo.model_validate_json(
⋮----
cached_payload = json.loads(
⋮----
cached_payload = {}
⋮----
media_info = probe_media(source)
⋮----
raw_wav = work / f".analysis_16k.{uuid4().hex}.raw.wav"
⋮----
metrics = normalize_analysis_wav_linear(raw_wav, wav_path)
⋮----
source_gain_db = metrics["applied_gain_db"]
⋮----
source_gain_db = max(-12.0, min(20.0, -16.0 - source_lufs))
⋮----
media_info = media_info.model_copy(
⋮----
rms = compute_rms_db_10ms(wav_path)
⋮----
payload = _analysis_cache_payload(
⋮----
def load_wav_16k_float32(wav_path: str | Path) -> np.ndarray
⋮----
source = Path(wav_path)
⋮----
channels = handle.getnchannels()
sample_width = handle.getsampwidth()
rate = handle.getframerate()
⋮----
def register_windows_cuda_dlls() -> list[str]
⋮----
directories: list[str] = []
⋮----
spec = importlib.util.find_spec(package_name)
⋮----
bin_dir = Path(location) / "bin"
⋮----
resolved = str(bin_dir.resolve())
⋮----
def _as_float(value: object, default: float = 0.0) -> float
⋮----
return float(value)  # type: ignore[arg-type]
⋮----
def _as_int(value: object, default: int = 0) -> int
⋮----
return int(value)  # type: ignore[arg-type]
⋮----
duration_ts = _as_int(audio.get("duration_ts"))
⋮----
duration = _as_float(audio.get("duration"))
⋮----
nb_frames = _as_int(audio.get("nb_frames"))
⋮----
"""Classify a long gap as static pause or active visual B-roll.

    Five 160x90 gray frames are extracted at 15%..85% of the gap. The mean
    absolute difference between consecutive frames is measured on 0..255.
    """
source = Path(video_path)
⋮----
sample_count = max(2, int(samples))
frames: list[np.ndarray] = []
⋮----
ffmpeg = find_ffmpeg()
⋮----
sample_sec = start_sec + (end_sec - start_sec) * float(
frame_path = Path(temp) / f"frame_{index:02d}.gray"
⋮----
data = frame_path.read_bytes()
⋮----
stacked = np.stack(frames).astype(np.float64)
score = float(np.mean(np.abs(np.diff(stacked, axis=0))))
kind: Literal["static_pause", "active_visual_broll"]
⋮----
kind = "static_pause"
⋮----
kind = "active_visual_broll"
⋮----
"""Re-read ffprobe streams for fields ``MediaProbe`` does not carry.

    Preserves ``video_start_time_sec``/``audio_start_time_sec`` and the
    audio duration/nb_frames metadata that ``MediaInfo`` requires,
    while the main probe itself is delegated to ``vf_core``.
    """
ffprobe = find_ffprobe()
completed = _run(
payload = json.loads(completed.stdout)
streams = payload.get("streams", []) if isinstance(payload, dict) else []
⋮----
streams = []
⋮----
def _pick(kind: str, index: int) -> dict[str, object] | None
⋮----
by_index = {
⋮----
video = _pick(
audio = _pick(
⋮----
def probe_media(path: str | Path) -> MediaInfo
⋮----
source = Path(path).resolve()
⋮----
core_probe = _core_probe_media(source)
⋮----
sample_rate = core_probe.sample_rate or 48000
audio_samples = _audio_duration_samples(audio, sample_rate)
⋮----
output = Path(output_path).resolve()
⋮----
duration_sec = probe_media(source).duration_sec
temporary = output.with_name(f".{output.stem}.{uuid4().hex}.tmp{output.suffix}")
⋮----
raw = handle.readframes(handle.getnframes())
⋮----
bytes_per_frame = 2 * channels
raw = raw[: len(raw) - (len(raw) % bytes_per_frame)]
samples = np.frombuffer(raw, dtype="<i2")
⋮----
samples = samples.reshape(-1, channels).mean(axis=1)
samples = samples.astype(np.float64)
⋮----
window = max(1, int(round(rate * window_ms / 1000.0)))
usable = (len(samples) // window) * window
⋮----
blocks = samples[:usable].reshape(-1, window)
rms = np.sqrt(np.mean(blocks * blocks, axis=1))
db = 20.0 * np.log10(np.maximum(rms, 1e-9) / 32768.0)
⋮----
"""Delegate valley detection to the acoustic plateau-midpoint helper."""
valley = find_valley_midpoint(
⋮----
def _short_reason(error: BaseException, limit: int = 300) -> str
⋮----
text = " ".join(str(error).split())
⋮----
def probe_nvenc() -> NvencProbe
⋮----
core_probe = _core_probe_nvenc()
⋮----
core_probe = _CoreNvencProbe(
⋮----
def _extract_last_json(text: str) -> dict[str, object]
⋮----
payload = _measure_loudness_payload(
⋮----
"""Apply a constant linear gain (no pumping) to the analysis WAV."""
source = Path(raw_wav)
output = Path(out_wav)
⋮----
gain_db = max(-12.0, min(20.0, target_lufs - input_lufs))
⋮----
source = Path(source_path)
output = Path(output_path)
⋮----
corrected_path: Path | None = None
⋮----
measured = measure_loudness(
correction = target_lufs - measured
⋮----
corrected = output.with_name(f".{output.stem}.{uuid4().hex}.corrected{output.suffix}")
corrected_path = corrected
⋮----
temporary = corrected
⋮----
result = _core_normalize_loudness_2pass(
measured = float(result["output_lufs"])
```

## File: vf-cut/src/vf_cut/nle.py
```python
"""Kdenlive writer for vf-cut plans (the only supported NLE target)."""
⋮----
NleKind = Literal["kdenlive"]
⋮----
class NleError(RuntimeError)
⋮----
"""Raised when an NLE file cannot be written or validated."""
⋮----
@dataclass(frozen=True)
class NleValidation
⋮----
kind: NleKind
path: str
video_clips: int
audio_clips: int
quarantine_clips: int
audio_offset_detected: bool
ok: bool = True
⋮----
def _samples_to_frames(sample: int, plan: CutPlan) -> int
⋮----
def _kdenlive_audio_clips(plan: CutPlan) -> list[KdenliveClipItem]
⋮----
clips: list[KdenliveClipItem] = []
previous_end = -1
⋮----
source_in = _samples_to_frames(
source_out = _samples_to_frames(
duration = max(1, source_out - source_in)
timeline_in = _samples_to_frames(
⋮----
timeline_in = max(timeline_in, previous_end)
previous_end = timeline_in + duration
⋮----
def _kdenlive_video_clips(plan: CutPlan) -> list[KdenliveClipItem]
⋮----
def build_kdenlive_spec(plan: CutPlan) -> KdenliveProjectSpec
⋮----
"""Build the canonical A1/V1 Kdenlive project spec for a plan."""
⋮----
def build_base_timeline(plan: CutPlan) -> BaseTimeline
⋮----
"""Derive a reusable base timeline from the Kdenlive project spec."""
spec = build_kdenlive_spec(plan)
⋮----
def write_kdenlive(plan: CutPlan, output_path: str | Path) -> Path
⋮----
def _mlt_timecode_ms(value: str) -> float
⋮----
parts = value.split(":")
⋮----
hours = int(parts[0])
minutes = int(parts[1])
seconds = float(parts[2])
⋮----
playlists = {
entries: list[ET.Element] = []
⋮----
is_audio = (
⋮----
playlist = playlists.get(track.get("producer", ""))
⋮----
report = validate_kdenlive_file(file_path)
⋮----
profile = root.find("profile")
⋮----
fps_num = int(profile.get("frame_rate_num", "25"))
fps_den = int(profile.get("frame_rate_den", "1"))
⋮----
tolerance_ms = (
audio_entries = _kdenlive_track_entries(root, audio=True)
video_entries = _kdenlive_track_entries(root, audio=False)
detected = any(
⋮----
"""Validate a Kdenlive file written by :func:`write_kdenlive`."""
⋮----
file_path = Path(path)
⋮----
root = ET.parse(file_path).getroot()
```

## File: vf-cut/src/vf_cut/planner_reports.py
```python
"""Markdown/CSV report rendering and artifact writers for cut planning."""
⋮----
RISKY_CUT_MARGIN_DB = 20.0
RISKY_CUT_ABSOLUTE_FLOOR_DB = -28.0
RISKY_CUT_MARGIN_CAP_DB = 65.0
⋮----
@dataclass(frozen=True)
class JoinDecision
⋮----
index: int
boundary_sample: int
requested: CutMode
applied: CutMode
delta_samples: int
reason: str
⋮----
@dataclass
class PlanBuild
⋮----
plan: CutPlan
decisions: list[JoinDecision]
clips: list[AtomicClip] = field(default_factory=list)
auto_retake_ids: list[int] = field(default_factory=list)
⋮----
def _clamp_seconds(value: float, upper: float) -> float
⋮----
aligned_ids = (
dropped = set(plan.dropped_clip_ids)
kept = [
duration = plan.edited_duration_sec
sentences: list[EditedSentence] = []
last_word_end = 0.0
last_sentence_end = 0.0
sentence_id = 0
⋮----
segment_source_in = segment.audio_source_in_sample
segment_source_out = segment.audio_source_out_sample
offset_samples = (
⋮----
clipped_clip_start = max(
clipped_clip_end = min(
⋮----
words: list[EditedWord] = []
⋮----
clipped_start = max(
clipped_end = min(
⋮----
edited_start = _clamp_seconds(
edited_end = _clamp_seconds(
edited_end = max(edited_start, edited_end)
⋮----
edited_start = last_word_end
⋮----
last_word_end = edited_end
⋮----
sentence_start = _clamp_seconds(
sentence_end = _clamp_seconds(
sentence_end = max(sentence_start, sentence_end)
⋮----
sentence_start = last_sentence_end
⋮----
text = (
⋮----
last_sentence_end = sentence_end
transcript = EditedTranscript(
⋮----
"""Pre-decupagem transcript: every speech clip in source time."""
⋮----
words = [
⋮----
"""Map 10 ms RMS bins exactly over the kept plan segments."""
rms = np.asarray(rms_db_10ms, dtype=np.float64).ravel()
samples_per_bin = max(1, SAMPLE_RATE // 100)
bins: list[float] = []
⋮----
start_bin = int(segment.audio_source_in_sample) // samples_per_bin
end_bin = int(
start_bin = max(0, min(start_bin, len(rms)))
end_bin = max(start_bin, min(end_bin, len(rms)))
⋮----
noise_floor = (
⋮----
transcript = build_edited_transcript(
⋮----
def _clip_edge_word(clip: AtomicClip, edge: str) -> str
⋮----
tokens = _clip_text_tokens(clip.text)
⋮----
"""List cut edges whose source energy is above the noise floor margin.

    This is a read-only audit: it never mutates segments, removed segments or
    the edited duration.
    """
⋮----
rms = np.asarray(rms_db_10ms, dtype=np.float64)
⋮----
floor = (
threshold = max(floor + margin_db, RISKY_CUT_ABSOLUTE_FLOOR_DB)
fps_num = plan.media.fps_num
fps_den = plan.media.fps_den
sample_rate = plan.media.sample_rate
bin_samples = max(1, sample_rate // 100)
total_frames = plan.media.total_frames
⋮----
risky: list[RiskyCut] = []
⋮----
edges = (
⋮----
source_sample = frame_to_sample(
index = source_sample // bin_samples
⋮----
edge_db = float(rms[index])
⋮----
edit_sample = frame_to_sample(
matched = _nearest_clip(clips, source_sample) if clips else None
⋮----
clip_id = f"C{matched.clip_id}"
nearby_word = _clip_edge_word(matched, edge)
⋮----
clip_id = segment.clip_id
nearby_word = ""
⋮----
def _format_seconds(sample: int) -> str
⋮----
def _render_audit(build: PlanBuild) -> str
⋮----
plan = build.plan
stats = plan.stats
lines = [
⋮----
gaps = sorted(
⋮----
duration = (
⋮----
def _mmss_d(seconds: float) -> str
⋮----
tenths = max(0, int(round(seconds * 10.0)))
⋮----
def _manifest_glossary(work_dir: Path) -> list[str]
⋮----
manifest_path = Path(work_dir) / "manifest.json"
⋮----
payload = _json.loads(
⋮----
raw = payload.get("glossary") if isinstance(payload, dict) else None
⋮----
plan_path = work_dir / "cut_plan.json"
audit_path = work_dir / "cut_audit.md"
⋮----
kept = {
⋮----
visual = gap.visual_kind
⋮----
visual = f"{visual} ({gap.visual_motion_score:.3f})"
⋮----
source_in = frame_to_sample(
source_out = frame_to_sample(
timeline_in = frame_to_sample(
timeline_out = frame_to_sample(
members = [
⋮----
text = _clip_text_in_range(clip, source_in, source_out)
⋮----
non_speech = [
⋮----
stutters = [
⋮----
empty_asr = [
⋮----
restarts = [
⋮----
word = risky.nearby_word or "[sem palavra próxima]"
⋮----
ordered = sorted(clips, key=lambda item: item.start_sample)
next_by_id: dict[int, AtomicClip | None] = {}
⋮----
diff_lines = [
⋮----
next_clip = next_by_id.get(clip.clip_id)
next_text = (
labels: list[str] = []
⋮----
reason = " + ".join(labels) if labels else "descartado manualmente"
⋮----
def _write_clip_csv(work_dir: Path, plan: CutPlan) -> None
⋮----
writer = csv.DictWriter(
```

## File: vf-cut/src/vf_cut/planner.py
```python
"""Deterministic cut planning: spans, RMS guard, quantization and J/L cuts."""
⋮----
aligner,  # noqa: F401  (re-exported: tests patch planner.aligner)
⋮----
# v4.3.0 compatibility re-exports
TAIL_ACTIVE_RMS_MARGIN_DB = planner_trims.TAIL_ACTIVE_RMS_MARGIN_DB
TAIL_ACTIVE_HF_MARGIN_DB = planner_trims.TAIL_ACTIVE_HF_MARGIN_DB
TAIL_MAX_EXPAND_MS = planner_trims.TAIL_MAX_EXPAND_MS
TAIL_BREATH_MS = planner_trims.TAIL_BREATH_MS
TAIL_NEXT_WORD_GUARD_MS = planner_trims.TAIL_NEXT_WORD_GUARD_MS
START_ATTACK_CUSHION_MS = planner_trims.START_ATTACK_CUSHION_MS
FORCED_EDGE_FADE_MS = planner_trims.FORCED_EDGE_FADE_MS
PEAK_PRE_GUARD_MS = planner_trims.PEAK_PRE_GUARD_MS
PEAK_POST_GUARD_MS = planner_trims.PEAK_POST_GUARD_MS
PEAK_MAX_SHIFT_MS = planner_trims.PEAK_MAX_SHIFT_MS
VERIFY_DISCARD_SNAP_MS = planner_trims.VERIFY_DISCARD_SNAP_MS
_STOPWORDS = planner_trims._STOPWORDS
_CONTRAST_NEGATORS = planner_trims._CONTRAST_NEGATORS
PlannerError = planner_trims.PlannerError
_normalize_tokens = planner_trims._normalize_tokens
_upsert_clip_trims = planner_trims._upsert_clip_trims
_clip_text_tokens = planner_trims._clip_text_tokens
_hf_protected_cut = planner_trims._hf_protected_cut
_min_rms_cut = planner_trims._min_rms_cut
_tail_protected_cut = planner_trims._tail_protected_cut
_tail_protected_boundary = planner_trims._tail_protected_boundary
_start_protected_boundary = planner_trims._start_protected_boundary
_restore_trimmed_clip = planner_trims._restore_trimmed_clip
_trim_word_mismatch = planner_trims._trim_word_mismatch
_expected_word_matches = planner_trims._expected_word_matches
_RESTART_SPLIT_RE = planner_trims._RESTART_SPLIT_RE
_restart_token_matches = planner_trims._restart_token_matches
_fuzzy_restart_match = planner_trims._fuzzy_restart_match
_find_internal_restart_span = planner_trims._find_internal_restart_span
_has_internal_restart = planner_trims._has_internal_restart
_boundary_cut = planner_trims._boundary_cut
_apply_clip_trims_ex = planner_trims._apply_clip_trims_ex
_apply_clip_trims = planner_trims._apply_clip_trims
_snap_verify_discard_ranges = planner_trims._snap_verify_discard_ranges
_DANGLING_ARTICLES = planner_trims._DANGLING_ARTICLES
_TRAILING_PREPOSITIONS = planner_trims._TRAILING_PREPOSITIONS
_ensure_trim_force = planner_trims._ensure_trim_force
⋮----
# v4.3.0 gate re-exports
DROP_COVERAGE_WINDOW_SEC = planner_gates.DROP_COVERAGE_WINDOW_SEC
_ORDINALS = planner_gates._ORDINALS
_PT_NUMBER_WORDS = planner_gates._PT_NUMBER_WORDS
_PT_MONTHS = planner_gates._PT_MONTHS
_clip_numbers_match = planner_gates._clip_numbers_match
_clip_number_tokens = planner_gates._clip_number_tokens
_clip_numbers_subset = planner_gates._clip_numbers_subset
_clip_ordinals_match = planner_gates._clip_ordinals_match
_is_content_token = planner_gates._is_content_token
_tokens_match = planner_gates._tokens_match
_clip_content_tokens = planner_gates._clip_content_tokens
_ordered_match_count = planner_gates._ordered_match_count
_containment_ratio = planner_gates._containment_ratio
_longest_common_run = planner_gates._longest_common_run
_word_index_for_token_index = planner_gates._word_index_for_token_index
_containment_residuals = planner_gates._containment_residuals
_fragmented_residuals = planner_gates._fragmented_residuals
_content_tail_head_match = planner_gates._content_tail_head_match
_boundary_residuals = planner_gates._boundary_residuals
_ISOLATED_TRAILING_TOKENS = planner_gates._ISOLATED_TRAILING_TOKENS
_CONTINUATION_STARTS = planner_gates._CONTINUATION_STARTS
_FINAL_PARTICLES = planner_gates._FINAL_PARTICLES
_LEADING_ARTICLES = planner_gates._LEADING_ARTICLES
_ANAPHORIC_STARTS = planner_gates._ANAPHORIC_STARTS
_DISCOURSE_ECHO_TAGS = planner_gates._DISCOURSE_ECHO_TAGS
_DANGLING_CONNECTORS = planner_gates._DANGLING_CONNECTORS
_DANGLING_BLOCKERS = planner_gates._DANGLING_BLOCKERS
_VALID_PT_TRAILING_SHORT = planner_gates._VALID_PT_TRAILING_SHORT
_SPONSOR_KEYWORDS = planner_gates._SPONSOR_KEYWORDS
_accent_token = planner_gates._accent_token
_phonetic_stumble = planner_gates._phonetic_stumble
_aborted_clip_residuals = planner_gates._aborted_clip_residuals
_ends_with_isolated_token = planner_gates._ends_with_isolated_token
_short_boundary_match = planner_gates._short_boundary_match
_content_prefix_match = planner_gates._content_prefix_match
_match_has_internal_punctuation = planner_gates._match_has_internal_punctuation
_boundary_contrast_db = planner_gates._boundary_contrast_db
_right_start_trim_action = planner_gates._right_start_trim_action
_max_single_clip_coverage = planner_gates._max_single_clip_coverage
_union_window_coverage = planner_gates._union_window_coverage
_local_window_coverage = planner_gates._local_window_coverage
_is_sponsor_text = planner_gates._is_sponsor_text
_trim_start_inversions = planner_gates._trim_start_inversions
_destructive_drop_warnings = planner_gates._destructive_drop_warnings
_broken_continuity_warnings = planner_gates._broken_continuity_warnings
_internal_restart_residuals = planner_gates._internal_restart_residuals
_clip_gate = planner_gates._clip_gate
_short_boundary_echo_residuals = planner_gates._short_boundary_echo_residuals
_clip_review_flags = planner_gates._clip_review_flags
⋮----
# v4.3.0 report re-exports
RISKY_CUT_MARGIN_DB = planner_reports.RISKY_CUT_MARGIN_DB
RISKY_CUT_ABSOLUTE_FLOOR_DB = planner_reports.RISKY_CUT_ABSOLUTE_FLOOR_DB
RISKY_CUT_MARGIN_CAP_DB = planner_reports.RISKY_CUT_MARGIN_CAP_DB
JoinDecision = planner_reports.JoinDecision
PlanBuild = planner_reports.PlanBuild
_nearest_clip = planner_reports._nearest_clip
_clip_edge_word = planner_reports._clip_edge_word
audit_risky_cuts = planner_reports.audit_risky_cuts
_format_seconds = planner_reports._format_seconds
_render_audit = planner_reports._render_audit
_mmss_d = planner_reports._mmss_d
_write_outputs = planner_reports._write_outputs
_clip_text_in_range = planner_reports._clip_text_in_range
_write_clip_review_artifacts = planner_reports._write_clip_review_artifacts
_write_clip_csv = planner_reports._write_clip_csv
⋮----
# v4.3.0 build re-exports
WORD_MARGIN_SAMPLES = planner_build.WORD_MARGIN_SAMPLES
MIN_SEGMENT_FRAMES = planner_build.MIN_SEGMENT_FRAMES
_HardCut = planner_build._HardCut
_FrameSpan = planner_build._FrameSpan
_Draft = planner_build._Draft
_clip = planner_build._clip
_subtract_interval = planner_build._subtract_interval
_floor_frame = planner_build._floor_frame
_min_segment_frames = planner_build._min_segment_frames
_ceil_frame = planner_build._ceil_frame
_initial_drafts = planner_build._initial_drafts
_apply_join = planner_build._apply_join
_apply_offsets = planner_build._apply_offsets
_removed_segments = planner_build._removed_segments
_long_silent_gaps = planner_build._long_silent_gaps
_load_atomic_clips = planner_build._load_atomic_clips
_safe_retake_drop = planner_build._safe_retake_drop
_clip_ids = planner_build._clip_ids
_clip_groups = planner_build._clip_groups
_clip_padded_intervals = planner_build._clip_padded_intervals
_subtract_clip_ranges = planner_build._subtract_clip_ranges
_build_clip_plan = planner_build._build_clip_plan
⋮----
"""Build a cut plan exclusively from atomic clips."""
⋮----
trims = [
trims = _upsert_clip_trims(trims, add_trim_clips)
⋮----
cache_path = Path(work_dir) / "gap_visual_cache.json"
source = Path(plan.source_path)
⋮----
stat = source.stat()
source_size = stat.st_size
source_mtime_ns = stat.st_mtime_ns
⋮----
source_size = 0
source_mtime_ns = 0
cached_gaps: dict[str, list[object]] = {}
⋮----
payload = json.loads(
⋮----
cached_gaps = payload["gaps"]
⋮----
cached_gaps = {}
⋮----
gaps: list[LongSilentGap] = []
updated_cache = dict(cached_gaps)
⋮----
key = (
cached = cached_gaps.get(key)
reprobe_unchecked = (
⋮----
result = plan.model_copy(update={"long_silent_gaps": gaps})
⋮----
payload = {
⋮----
"""Load a work directory, build the plan and write JSON + audit files."""
work = Path(work_dir)
⋮----
media_path = work / "media.json"
transcript_path = work / "transcript.json"
rms_path = work / "rms_10ms.npy"
⋮----
media = MediaInfo.model_validate_json(
raw_transcript = json.loads(
verify_language = raw_transcript.get("language") or "pt"
verify_model_size = raw_transcript.get("model_size") or "large-v3"
verify_asr_backend = (
verify_hotwords = raw_transcript.get("hotwords_used")
rms = np.load(rms_path, allow_pickle=False)
loaded_clips = (
⋮----
explicit_replace_args = any(
plan_path = work / "cut_plan.json"
effective_update_mode: Literal["replace", "merge"] = update_mode
⋮----
effective_update_mode = "merge"
⋮----
previous: CutPlan | None = None
previous_drop: list[int] = []
previous_keep: list[int] = []
previous_trims: list[ClipTrim] = []
previous_confirm_drop: list[int] = []
previous_confirm_verify: list[int] = []
⋮----
previous = CutPlan.model_validate_json(
⋮----
previous_drop = list(previous.dropped_clip_ids)
previous_keep = list(previous.confirmed_keep_clip_ids)
previous_trims = list(previous.applied_trims)
previous_confirm_drop = list(previous.confirm_drop_clip_ids)
previous_confirm_verify = list(previous.confirm_verify_clip_ids)
base_drop = list(
base_keep = list(
base_confirm_drop = list(
base_confirm_verify = list(
base_trims = (
⋮----
removed_trims = set(remove_trim_clip_ids)
base_trims = [
base_trims = _upsert_clip_trims(base_trims, add_trim_clips)
incoming_ranges = list(discard_ranges or ())
previous_ranges: list[DiscardRange] = []
⋮----
previous_ranges = [
resolved_discard_ranges = incoming_ranges
⋮----
seen_ranges: set[tuple[int, int]] = set()
merged_ranges: list[DiscardRange] = []
⋮----
key = item.to_samples()
⋮----
resolved_discard_ranges = merged_ranges
hf_rms: np.ndarray | None = None
planning_clips = loaded_clips
aligned_clip_ids: list[int] = []
aligner_error: str | None = None
_exclude_align = set(base_drop)
⋮----
_build_kwargs: dict[str, Any] = {
build = _build_clip_plan(**_build_kwargs)
⋮----
build = planner_build._auto_apply_and_realign(
planning_clips = build.clips or planning_clips
⋮----
wav_path = work / "analysis_16k.wav"
⋮----
build = planner_build._verify_plan_cached(
```

## File: tools/vf_studio_setup.py
```python
"""Shared package/MCP installer for the vf-studio Windows workspace."""
⋮----
Runner = Callable[..., subprocess.CompletedProcess[str]]
⋮----
class SetupError(RuntimeError)
⋮----
"""Raised when the workspace install/registration cannot proceed."""
⋮----
def workspace_root() -> Path
⋮----
def load_registry(root: Path | None = None) -> dict[str, Any]
⋮----
base = root or workspace_root()
path = base / "mcp_registry.json"
⋮----
payload = json.loads(path.read_text(encoding="utf-8"))
⋮----
def _version_key(suffix: str) -> tuple[int, ...]
⋮----
parts: list[int] = []
⋮----
digits = "".join(character for character in chunk if character.isdigit())
⋮----
def _resolve_package_dir(root: Path, declared_path: str) -> Path
⋮----
"""Resolve a registry package dir, accepting versioned folder names.

    Prefers the exact declared path (``vf-cut``); otherwise accepts the
    highest-version sibling ``vf-cut-*`` containing a ``pyproject.toml``
    (release bundles ship ``vf-cut-4.4.1``). Raises fail-closed.
    """
base = Path(root)
declared = str(declared_path)
exact = base / declared
⋮----
candidates: list[tuple[tuple[int, ...], Path]] = []
⋮----
suffix = candidate.name[len(declared) + 1 :]
⋮----
declared = str(mcp["project"])
guide = Path(str(mcp["guide"]))
⋮----
def _extras_args(extras: Sequence[str]) -> list[str]
⋮----
result: list[str] = []
⋮----
def _uv() -> str
⋮----
found = shutil.which("uv")
⋮----
registry = load_registry(base)
uv = _uv()
commands: list[list[str]] = []
⋮----
project = _resolve_package_dir(base, str(package["path"]))
command = [
⋮----
entry = package.get("health_entry")
⋮----
def _global_config_dirs() -> list[Path]
⋮----
roots = [(Path.home() / ".config" / "opencode").resolve()]
appdata = os.environ.get("APPDATA")
⋮----
def _is_global(target: Path) -> bool
⋮----
def _read_config(path: Path) -> dict[str, Any]
⋮----
text = path.read_text(encoding="utf-8-sig")
⋮----
payload = json.loads(text)
⋮----
def _write_config(path: Path, payload: dict[str, Any]) -> None
⋮----
had_bom = False
⋮----
had_bom = (
⋮----
temporary = path.with_name(
⋮----
delays = (0.02, 0.05, 0.10, 0.20)
⋮----
project = project_dir or _resolve_package_dir(
⋮----
lines = [
⋮----
name = str(recipe.get("name") or "")
⋮----
target = Path(target_dir).expanduser().resolve()
⋮----
resolved_profile = profile or "all"
⋮----
selected_names: list[str] | None = list(mcp_names)
⋮----
profiles = registry.get("profiles") or {}
⋮----
selected_names = [str(name) for name in profiles[profile]]
⋮----
selected_names = None
selected = [
⋮----
available: list[dict[str, Any]] = []
project_dirs: dict[str, Path] = {}
⋮----
project_dir = _resolve_package_dir(
⋮----
expected_names = [str(mcp["name"]) for mcp in selected]
⋮----
guide_source = _guide_source_path(
⋮----
config_path = target / "opencode.json"
backup_path = target / "opencode.json.bak"
backup: str | None = None
⋮----
payload = _read_config(config_path)
⋮----
backup = str(backup_path.resolve())
⋮----
payload = {
mcp_config = payload.get("mcp")
⋮----
mcp_config = {}
⋮----
existing = mcp_config.get(mcp["name"])
entry: dict[str, Any] = (
environment = entry.get("environment")
⋮----
environment = dict(environment)
⋮----
environment = {}
⋮----
written = _read_config(config_path)
written_mcp = written.get("mcp")
⋮----
guides_dir = target / "MCP_GUIDES"
guides: list[str] = []
⋮----
guide = _guide_source_path(
⋮----
destination = guides_dir / f"{mcp['name']}-AGENTS.md"
⋮----
installed_recipes: list[dict[str, Any]] = []
raw_recipes = registry.get("recipes") or []
⋮----
name = str(recipe.get("name") or "").strip()
source_rel = str(recipe.get("source") or "").strip()
description = str(recipe.get("description") or "")
⋮----
source = base / source_rel
⋮----
guide_dest = guides_dir / f"{name}.md"
⋮----
commands_dir = target / ".opencode" / "commands"
⋮----
command_dest = commands_dir / f"{name}.md"
body = source.read_text(encoding="utf-8")
⋮----
agents_path = target / "AGENTS.md"
agents_created: str | None = None
⋮----
agents_created = str(agents_path.resolve())
⋮----
target = base / "TesteRapido"
summary = register_mcps(target, root=base, create=True)
readme = target / "LEIA-ME.txt"
⋮----
synced = sync_packages(base, runner=runner)
checked = health_packages(base, runner=runner)
summary: dict[str, Any] = {
⋮----
synced = sync_packages(base, runner=runner) if sync else []
summary = register_mcps(
⋮----
def main(argv: list[str] | None = None) -> int
⋮----
parser = argparse.ArgumentParser(prog="vf-studio-setup")
subparsers = parser.add_subparsers(dest="command", required=True)
⋮----
install_parser = subparsers.add_parser("install")
⋮----
prepare_parser = subparsers.add_parser("prepare")
⋮----
args = parser.parse_args(argv)
⋮----
summary = install_all(
⋮----
summary = prepare_folder(
⋮----
summary = create_quick_test()
```

## File: vf-core/src/vf_core/env.py
```python
"""Workspace ``.env`` loading without leaking secret values."""
⋮----
_KEY_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")
⋮----
_THIRD_PARTY_WARNING_MODULE = r"^(?!vf_).*"
⋮----
def configure_clean_cli() -> None
⋮----
"""Keep CLI stderr clean: UTF-8/replace streams, no third-party noise.

    Suppresses ``DeprecationWarning`` raised outside ``vf_*`` packages and
    reconfigures stdout/stderr to UTF-8 with ``errors="replace"`` so
    PT-BR output never crashes on legacy consoles. Streams without a
    ``reconfigure`` method (captured/replaced streams) are left alone.
    """
⋮----
# authlib.deprecate registers simplefilter("always") for its
# DeprecationWarning subclass at import time; importing it
# first lets the ignore filter below (inserted at the front)
# win over that later "always" during FastMCP/authlib imports.
import authlib.deprecate  # noqa: F401
⋮----
reconfigure = getattr(stream, "reconfigure", None)
⋮----
def _start_dir(search_from: Path | None) -> Path
⋮----
candidate = Path(search_from).expanduser()
⋮----
def _candidate_dirs(search_from: Path | None) -> list[Path]
⋮----
dirs: list[Path] = []
⋮----
def add(path: Path) -> None
⋮----
resolved = path.resolve()
⋮----
current = _start_dir(search_from)
⋮----
parent = current.parent
⋮----
current = parent
⋮----
def _parse_env_file(path: Path) -> dict[str, str]
⋮----
values: dict[str, str] = {}
⋮----
line = raw_line.strip()
⋮----
line = line[len("export ") :].lstrip()
⋮----
key = key.strip()
⋮----
value = value.strip()
⋮----
value = value[1:-1]
⋮----
def mask_secret(value: str) -> str
⋮----
"""Mask a secret for display: empty, ``****`` or ``abcd...wxyz``."""
text = str(value or "")
⋮----
"""First existing ``.env`` in the workspace search dirs (or cwd target)."""
dirs = _candidate_dirs(search_from)
⋮----
candidate = directory / ".env"
⋮----
def upsert_env_key(env_path: Path, key: str, value: str) -> Path
⋮----
"""Atomically set ``key=value`` in an env file, preserving other lines.

    Comments and the order of unrelated lines are preserved. An empty
    value writes a bare ``KEY=`` line (removal semantics).
    """
⋮----
name = str(key or "").strip()
⋮----
text_value = str(value or "")
⋮----
target = Path(env_path).expanduser()
⋮----
lines = (
key_line_re = re.compile(
replaced = False
output_lines: list[str] = []
⋮----
replaced = True
⋮----
content = "\n".join(output_lines) + "\n"
⋮----
def user_env_path() -> Path
⋮----
"""Persistent per-user .env that survives studio updates."""
⋮----
def load_workspace_env(search_from: Path | None = None) -> list[str]
⋮----
"""Load the first ``.env`` found, filling only absent/empty values.

    Returns the names of the keys that were actually set (never values).
    """
⋮----
env_path = directory / ".env"
⋮----
loaded: list[str] = []
⋮----
loaded = _fill_from_user_env([])
⋮----
def _fill_from_user_env(loaded: list[str]) -> list[str]
⋮----
user_path = user_env_path()
⋮----
# Fill absent *and empty* values (an empty local KEY= must
# not shadow a real user value); never overwrite non-empty.
```

## File: vf-core/src/vf_core/ffmpeg.py
```python
"""Safe FFmpeg/ffprobe primitives and media probing."""
⋮----
FFMPEG_INSTALL_HINT = (
⋮----
class CoreMediaError(RuntimeError)
⋮----
"""Raised when a media tool or media file cannot be used."""
⋮----
class MediaProbe(BaseModel)
⋮----
"""Metadata extracted from a media file by ffprobe."""
⋮----
model_config = ConfigDict(extra="forbid")
⋮----
path: str = Field(min_length=1)
duration_sec: float = Field(ge=0.0)
width: int = Field(default=0, ge=0)
height: int = Field(default=0, ge=0)
fps_num: int = Field(default=0, ge=0)
fps_den: int = Field(default=1, gt=0)
total_frames: int = Field(default=0, ge=0)
has_video: bool = False
has_audio: bool = False
sample_rate: int = Field(default=0, ge=0)
channels: int = Field(default=0, ge=0)
bit_rate: int = Field(default=0, ge=0)
audio_bit_rate: int = Field(default=0, ge=0)
rotation: int = 0
display_width: int = Field(default=0, ge=0)
display_height: int = Field(default=0, ge=0)
video_stream_index: int = -1
audio_stream_index: int = -1
video_codec: str = ""
audio_codec: str = ""
pix_fmt: str = ""
file_size: int = Field(default=0, ge=0)
⋮----
def find_ffmpeg() -> str
⋮----
path = shutil.which("ffmpeg")
⋮----
def find_ffprobe() -> str
⋮----
path = shutil.which("ffprobe")
⋮----
def _command_preview(argv: list[str], limit: int = 500) -> str
⋮----
text = " ".join(argv)
⋮----
def _stderr_tail(text: str, lines: int = 15) -> str
⋮----
def _with_stdin_guards(argv: list[str]) -> list[str]
⋮----
command = list(argv)
executable = Path(command[0]).name.lower()
guards = ["-nostdin", "-hide_banner", "-nostats"]
⋮----
guards = ["-hide_banner"]
missing = [guard for guard in guards if guard not in command]
⋮----
def kill_process_tree(process: subprocess.Popen[Any] | None) -> None
⋮----
"""Kill a process tree; safe for ``None`` or finished processes."""
⋮----
except Exception:  # noqa: BLE001 - best-effort cleanup
⋮----
_kill_process_tree = kill_process_tree
⋮----
command = _with_stdin_guards(argv)
preview = _command_preview(command)
popen_kwargs: dict[str, object] = {
⋮----
process = subprocess.Popen(
⋮----
**popen_kwargs,  # type: ignore[arg-type]
⋮----
deadline = time.monotonic() + timeout
stdout = ""
stderr = ""
⋮----
remaining = deadline - time.monotonic()
⋮----
completed = subprocess.CompletedProcess(
⋮----
tail = _stderr_tail(completed.stderr or "")
⋮----
@lru_cache(maxsize=1)
def _supports_filter_complex_file() -> bool
⋮----
ffmpeg = find_ffmpeg()
⋮----
completed = run_ffmpeg_safe(
⋮----
directory = Path(work_dir)
⋮----
script_path = directory / name
temporary = script_path.with_name(
⋮----
source = Path(tmp_path)
target = Path(target_path)
⋮----
candidates = [target]
⋮----
delays = (0.02, 0.05, 0.10, 0.20, 0.40)
⋮----
# The real target gets a Windows-lock retry before falling
# back to suffixed names; suffixed candidates try once.
max_attempts = len(delays) + 1 if candidate_index == 0 else 1
⋮----
def _as_float(value: object, default: float = 0.0) -> float
⋮----
parsed = float(value)  # type: ignore[arg-type]
⋮----
def _as_int(value: object, default: int = 0) -> int
⋮----
return int(value)  # type: ignore[arg-type]
⋮----
def _parse_rate(value: object) -> tuple[int, int]
⋮----
text = str(value or "").strip()
⋮----
numerator = _as_int(numerator_text)
denominator = _as_int(denominator_text, 1)
⋮----
numerator = _as_int(text)
⋮----
def probe_webm_has_alpha(path: str | Path) -> bool
⋮----
"""True only for VP9a-style WebM with a real transparent frame.

    Requires the ``alpha_mode=1`` stream tag (or an alpha pixel
    format) from ffprobe *and* one frame decoded with ``libvpx-vp9``
    (the native VP9 decoder drops alpha) whose alpha channel is not
    fully opaque. Missing/corrupt files return ``False``.
    """
⋮----
source = Path(path).expanduser().resolve()
⋮----
ffprobe = find_ffprobe()
⋮----
payload = json.loads(completed.stdout)
streams = payload.get("streams") if isinstance(payload, dict) else None
⋮----
video_stream = next(
⋮----
width = _as_int(video_stream.get("width"))
height = _as_int(video_stream.get("height"))
⋮----
tags = video_stream.get("tags")
tag_ok = (
pix_fmt = str(video_stream.get("pix_fmt") or "")
⋮----
tag_ok = pix_fmt.startswith(
⋮----
decode_kwargs: dict[str, Any] = {
⋮----
decoded = subprocess.run(
⋮----
expected = width * height * 4
⋮----
alpha = np.frombuffer(
⋮----
def probe_media(path: str | Path) -> MediaProbe
⋮----
source = Path(path).resolve()
⋮----
streams = payload.get("streams", [])
format_info = payload.get("format", {})
⋮----
streams = []
⋮----
format_info = {}
video = next(
audio = next(
⋮----
duration = _as_float(format_info.get("duration"))
⋮----
duration = _as_float(video.get("duration"))
⋮----
duration = _as_float(audio.get("duration"))
⋮----
width = 0
height = 0
fps_num = 0
fps_den = 1
total_frames = 0
video_stream_index = -1
video_codec = ""
pix_fmt = ""
⋮----
width = _as_int(video.get("width"))
height = _as_int(video.get("height"))
⋮----
total_frames = _as_int(video.get("nb_frames"))
⋮----
total_frames = int(round(duration * fps_num / fps_den))
video_stream_index = _as_int(video.get("index"), -1)
video_codec = str(video.get("codec_name") or "")
pix_fmt = str(video.get("pix_fmt") or "")
⋮----
sample_rate = _as_int(audio.get("sample_rate"), 0) if audio else 48000
⋮----
sample_rate = 48000
channels = _as_int(audio.get("channels"), 0) if audio else 0
audio_stream_index = _as_int(audio.get("index"), -1) if audio else -1
audio_codec = str(audio.get("codec_name") or "") if audio else ""
audio_bit_rate = _as_int(audio.get("bit_rate"), 0) if audio else 0
⋮----
file_size = _as_int(format_info.get("size"), 0)
⋮----
file_size = source.stat().st_size
bit_rate = _as_int(format_info.get("bit_rate"), 0)
⋮----
bit_rate = _as_int(video.get("bit_rate"), 0)
⋮----
bit_rate = int(round(file_size * 8 / duration))
⋮----
rotation = 0
⋮----
_raw_rotation: Any = None
_tags = video.get("tags")
⋮----
_raw_rotation = _tags.get("rotate")
⋮----
_raw_rotation = _side.get("rotation")
⋮----
_degrees = int(round(float(_raw_rotation))) % 360
⋮----
_degrees = 0
rotation = (int(round(_degrees / 90.0)) % 4) * 90
⋮----
"""Wrap pure audio into a black-video ``.mkv`` (never ``.mp4``).

    Deterministic canvas for audio-only inputs: silent black video
    at the requested geometry plus the source audio (re-encoded to
    AAC), stopped at the audio end via ``-shortest``. Written to a
    UUID temp file and atomically replaced; the temp is always
    cleaned up in ``finally``.
    """
dest = Path(output_mkv).expanduser()
⋮----
source = Path(audio_path).expanduser()
⋮----
temporary = dest.with_name(
```

## File: vf-core/src/vf_core/review.py
```python
"""Static HTML review and transcript-sync check pages."""
⋮----
def _format_clock(seconds: float) -> str
⋮----
total = max(0, int(round(seconds)))
⋮----
def _asset_uri(path: Path, base_dir: Path) -> str
⋮----
resolved = path.resolve()
base = base_dir.resolve()
⋮----
relative = os.path.relpath(resolved, base)
⋮----
validated: list[tuple[ReviewItem, Path]] = []
⋮----
item = ReviewItem.model_validate(raw)
local = Path(item.local_path)
⋮----
local = project_dir / local
⋮----
uri = html.escape(_asset_uri(local_path, uri_base), quote=True)
⋮----
def _find_span(text: str, needle: str) -> tuple[int, int] | None
⋮----
"""Locate ``needle`` in ``text`` (exact, then case-insensitive)."""
⋮----
start = text.find(needle)
⋮----
lowered = text.casefold().find(needle.casefold())
⋮----
def _mark_highlight(text: str, needle: str) -> tuple[str, bool]
⋮----
span = _find_span(text, needle)
⋮----
def _context_markup(item: ReviewItem) -> str
⋮----
"""Spoken context with covered span and anchor word highlighted."""
base_text = item.spoken_context or item.covered_text
anchor = item.anchor_word
highlighted = False
inner = ""
⋮----
covered = item.covered_text
⋮----
start = base_text.index(covered)
before = base_text[:start]
after = base_text[start + len(covered):]
⋮----
covered_html = html.escape(covered)
inner = (
⋮----
inner = html.escape(base_text)
extras = ""
⋮----
options = '<option value="" selected>Original</option>'
usable = 0
⋮----
raw_path = str(
candidate_id = str(
⋮----
label = str(
uri = ""
⋮----
alt_path = Path(raw_path)
⋮----
alt_path = project_dir / alt_path
uri = _asset_uri(alt_path, uri_base)
⋮----
base = Path(project_dir).resolve()
output = base / output_name
uri_base = output.parent
validated = _validated_items(base, items)
cards: list[str] = []
⋮----
clock = (
context = _context_markup(item)
license_label = " ".join(
metadata = " · ".join(
source_link = ""
⋮----
source_href = html.escape(item.source_url, quote=True)
source_link = (
asset_id = html.escape(item.asset_id, quote=True)
slot_index = (
timecode = (
motion_badge = (
motion_options = ""
⋮----
selected = (
⋮----
motion_select = (
candidate_id = html.escape(item.candidate_id, quote=True)
local_path_attr = html.escape(item.local_path, quote=True)
alternatives = _alternatives_markup(
⋮----
document = f"""<!doctype html>
⋮----
video = Path(video_path)
⋮----
transcript = read_json_model(
output = Path(output_html)
⋮----
video_uri = html.escape(
rows: list[str] = []
⋮----
clock = _format_clock(sentence.edited_start_sec)
words = " ".join(
```

## File: vf-cut/src/vf_cut/planner_build.py
```python
"""Cut-plan construction: groups, padding, quantization and J/L cuts."""
⋮----
WORD_MARGIN_SAMPLES = int(0.04 * SAMPLE_RATE)
MIN_SEGMENT_FRAMES = 2
⋮----
@dataclass
class _HardCut
⋮----
start: int
end: int
reason: Literal["word", "discard", "range"]
⋮----
@dataclass
class _FrameSpan
⋮----
src_in: int
src_out: int
words: list[Word] = field(default_factory=list)
first_word: int = 0
last_word: int = 0
⋮----
@dataclass
class _Draft
⋮----
clip_id: str
src_in_frame: int
src_out_frame: int
tl_in_frame: int
tl_out_frame: int
audio_src_in: int
audio_src_out: int
audio_tl_in: int
audio_tl_out: int
first_word: int
last_word: int
applied_join_in: CutMode = "hard"
⋮----
def _clip(value: int, lower: int, upper: int) -> int
⋮----
pieces: list[tuple[int, int]] = []
⋮----
def _floor_frame(sample: int, fps_num: int, fps_den: int) -> int
⋮----
def _min_segment_frames(media: MediaInfo) -> int
⋮----
fps = media.fps_num / media.fps_den
required = math.ceil((MIN_SEGMENT_MS / 1000.0) * fps)
⋮----
def _ceil_frame(sample: int, fps_num: int, fps_den: int) -> int
⋮----
denominator = SAMPLE_RATE * fps_den
⋮----
drafts: list[_Draft] = []
timeline_cursor = 0
fps_num = media.fps_num
fps_den = media.fps_den
⋮----
duration_frames = frame_span.src_out - frame_span.src_in
timeline_in = timeline_cursor
timeline_out = timeline_cursor + duration_frames
audio_source_in = frame_to_sample(frame_span.src_in, fps_num, fps_den)
audio_timeline_in = frame_to_sample(timeline_in, fps_num, fps_den)
audio_timeline_out = frame_to_sample(timeline_out, fps_num, fps_den)
audio_source_out = audio_source_in + (audio_timeline_out - audio_timeline_in)
first_word = max(
last_word = max(
⋮----
timeline_cursor = timeline_out
⋮----
total = frame_to_sample(timeline_cursor, fps_num, fps_den)
⋮----
decisions: list[JoinDecision] = []
applied_count = 0
skipped_count = 0
clamped_count = 0
delta_base = cut_offset_ms * 48
crossfade = crossfade_ms * 48
media_samples = frame_to_sample(
⋮----
left = drafts[index]
right = drafts[index + 1]
boundary = left.audio_tl_out
⋮----
video_source_out = frame_to_sample(
video_source_in_next = frame_to_sample(
⋮----
delta = delta_base
reason = "ok"
⋮----
new_source_out = left.audio_src_out - delta
new_source_in_next = right.audio_src_in - delta
new_timeline_out = left.audio_tl_out - delta
⋮----
reason = "gap before next clip is smaller than offset"
⋮----
reason = "last word is too close to the cut"
⋮----
reason = "clip would be shorter than two fades"
⋮----
new_source_out = left.audio_src_out + delta
new_source_in_next = right.audio_src_in + delta
new_timeline_in_next = right.audio_tl_in + delta
⋮----
reason = "no source after clip"
⋮----
reason = "first word is too close to the cut"
⋮----
max_delta = min(
⋮----
delta = max(0, max_delta)
⋮----
kept = sorted(
gaps: list[tuple[int, int]] = []
cursor = 0
⋮----
cursor = max(cursor, end)
⋮----
removed: list[RemovedSegment] = []
⋮----
start_sample = frame_to_sample(start_frame, media.fps_num, media.fps_den)
end_sample = frame_to_sample(end_frame, media.fps_num, media.fps_den)
⋮----
reason = "trim"
⋮----
reason = cut.reason
⋮----
reason=reason,  # type: ignore[arg-type]
⋮----
gaps: list[LongSilentGap] = []
⋮----
duration = (
⋮----
edit_samples = 0
⋮----
source_out = frame_to_sample(
⋮----
timeline_in = frame_to_sample(
timeline_out = frame_to_sample(
⋮----
clips_path = work / "clips.json"
payload: object | None = None
⋮----
payload = json.loads(clips_path.read_text(encoding="utf-8-sig"))
⋮----
payload = raw_transcript.get("clips")
⋮----
raw_clips = payload.get("clips") if isinstance(payload, dict) else payload
⋮----
candidate_tokens = _clip_text_tokens(candidate.text)
keeper_tokens = _clip_text_tokens(keeper.text)
⋮----
similarity = SequenceMatcher(
⋮----
known = {clip.clip_id for clip in clips}
dropped = {
⋮----
confirmed = {
⋮----
auto_retakes = 0
auto_retake_ids: set[int] = set()
⋮----
groups: dict[int, list[AtomicClip]] = {}
⋮----
ordered = sorted(members, key=lambda item: item.start_sample)
keeper = ordered[-1]
⋮----
auto_hallucinations = sum(
⋮----
ordered = sorted(clips, key=lambda item: (item.start_sample, item.clip_id))
groups: list[list[object]] = []
last_kept_index: int | None = None
⋮----
previous_group = groups[-1]
previous_clip = previous_group[2][-1]  # type: ignore[index]
between_dropped = any(
gap = clip.start_sample - previous_clip.end_sample
⋮----
previous_group[2].append(clip)  # type: ignore[union-attr]
last_kept_index = index
⋮----
intervals: list[tuple[int, int, list[AtomicClip]]] = []
pad_before = pad_before_ms * SAMPLE_RATE // 1000
pad_after = pad_after_ms * SAMPLE_RATE // 1000
pad_total = pad_before + pad_after
pause_budget = max_pause_ms * SAMPLE_RATE // 1000
ordered = list(all_clips_ordered or ())
dropped = set(dropped_ids or ())
positions = {
⋮----
start = int(group[0])
end = int(group[1])
members = list(group[2])  # type: ignore[arg-type]
previous_neighbor: AtomicClip | None = None
next_neighbor: AtomicClip | None = None
⋮----
first_pos = positions.get(members[0].clip_id)
last_pos = positions.get(members[-1].clip_id)
⋮----
previous_neighbor = ordered[first_pos - 1]
⋮----
next_neighbor = ordered[last_pos + 1]
⋮----
previous_end = previous_neighbor.end_sample
⋮----
previous_end = 0
⋮----
previous_end = int(groups[index - 1][1]) if index > 0 else 0
⋮----
next_start = next_neighbor.start_sample
⋮----
next_start = media_samples
⋮----
next_start = (
left_gap = max(0, start - previous_end)
right_gap = max(0, next_start - end)
⋮----
left = 0
⋮----
left = min(pad_before, start)
⋮----
left = min(pad_before, left_gap // 2)
⋮----
right = 0
⋮----
right = min(pad_after, media_samples - end)
⋮----
right = min(pad_after, right_gap // 2)
neighbor_dropped = bool(
⋮----
extra = pause_budget - pad_total
⋮----
left_room = max(0, start - left)
⋮----
left_room = max(0, left_gap // 2 - left)
left_extra = min(extra // 2, left_room)
⋮----
right_room = max(0, media_samples - end - right)
⋮----
right_room = max(0, right_gap // 2 - right)
⋮----
sample_ranges = [item.to_samples() for item in ranges]
result: list[tuple[int, int, list[AtomicClip]]] = []
⋮----
fragments = [(start, end)]
⋮----
next_fragments: list[tuple[int, int]] = []
⋮----
fragments = next_fragments
⋮----
"""Align trim (or all kept) clips; dry-run reads cache only."""
planning_clips = list(loaded_clips)
aligned_clip_ids: list[int] = []
aligner_error: str | None = None
hf_rms = None
skipped_tokenless: list[int] = []
align_ids = {
⋮----
_skip_kwargs: dict[str, Any] = {}
⋮----
_params = _inspect.signature(
⋮----
_skip_kwargs = {"skipped_out": skipped_tokenless}
⋮----
_skip_kwargs = {}
⋮----
wav_path = work / "analysis_16k.wav"
⋮----
audio_16k = load_wav_16k_float32(wav_path)
hf_rms = compute_hf_rms_db_10ms(audio_16k)
⋮----
aligner_error = (
⋮----
cache_entries = aligner._read_cache(
⋮----
model_id = aligner.ALIGNER_MODELS.get(
aligned_clip_ids = [
⋮----
def _load_verify_cache(work: Path, plan: CutPlan) -> Any | None
⋮----
"""Reuse a cached verify summary when the plan signature matches."""
report_path = Path(work) / "verify_report.json"
⋮----
payload = json.loads(
summary = VerifySummary.model_validate(payload)
except Exception:  # noqa: BLE001 - corrupt cache: full verify
⋮----
"""Parse one deterministic suggested action into drops + trim."""
drops = [
trim = None
clip_id = action.get("clip_id")
⋮----
excisions = [
trim = ClipTrim(
⋮----
"""Apply deterministic suggested actions with rollback (<=3 passes).

    Each pass first tries the whole batch in a single rebuild;
    only when the batch would introduce destructive warnings or a
    take-order inversion does it fall back to per-action trials
    with individual rollback.
    """
applied: list[dict[str, Any]] = []
cur_drop = list(base_drop)
cur_trims = list(base_trims)
⋮----
def _trial(drop: list[int], trims: list[Any]) -> Any | None
⋮----
trial = _build_clip_plan(
⋮----
parsed = [
⋮----
batch_drop = list(
batch_trims = [
batch_trial = _trial(batch_drop, batch_trims)
⋮----
build = batch_trial
cur_drop = batch_drop
cur_trims = batch_trims
⋮----
progressed = False
⋮----
trial_drop = list(dict.fromkeys([*cur_drop, *drops]))
trial_trims = [*cur_trims]
⋮----
trial = _trial(trial_drop, trial_trims)
⋮----
build = trial
cur_drop = trial_drop
cur_trims = trial_trims
⋮----
progressed = True
⋮----
"""Auto-apply safe actions, then CTC-align newly trimmed clips."""
build = _auto_apply_safe_actions(
⋮----
missing = sorted(
wav_path = Path(work) / "analysis_16k.wav"
⋮----
skipped_extra: list[int] = []
⋮----
rebuilt = _build_clip_plan(
⋮----
"""Run verify or reuse the signature-matched cache."""
⋮----
cached = (
⋮----
profile = resolve_profile(
⋮----
kept_ids = {
⋮----
confirm_drop_ids = {
known_ids = {clip.clip_id for clip in clips}
confirm_verify_ids = sorted(
manual_drop_ids = {
⋮----
working_by_id = {
forced_cut_samples: set[int] = set()
⋮----
clip = working_by_id.get(trim.clip_id)
⋮----
groups = _clip_groups(
⋮----
intervals = _clip_padded_intervals(
intervals = _subtract_clip_ranges(
⋮----
min_frames = _min_segment_frames(media)
frame_spans: list[_FrameSpan] = []
⋮----
src_in = _clip(
src_out = _clip(
⋮----
src_in_sample = frame_to_sample(
src_out_sample = frame_to_sample(
first_content = (
last_content = (
first_content = max(
last_content = max(
⋮----
base_crossfade_ms = profile.crossfade_ms
forced_fade_ms = max(base_crossfade_ms, FORCED_EDGE_FADE_MS)
forced_window = int(round(0.040 * SAMPLE_RATE))
segments: list[CutSegment] = []
⋮----
duration = draft.audio_tl_out - draft.audio_tl_in
fade_in_ms = base_crossfade_ms
fade_out_ms = base_crossfade_ms
⋮----
fade_in_ms = forced_fade_ms
⋮----
fade_out_ms = forced_fade_ms
fade_in = min(
fade_out = min(
⋮----
hard_cuts = [
⋮----
removed_segments = _removed_segments(media, drafts, hard_cuts)
long_silent_gaps = _long_silent_gaps(
⋮----
review_flags = _clip_review_flags(working_clips, kept_ids)
⋮----
destructive_drop_warnings = _destructive_drop_warnings(
broken_continuity_warnings = _broken_continuity_warnings(
protected_edges = sum(
offset_status = (
plan = CutPlan(
risky_cuts = audit_risky_cuts(
⋮----
plan = plan.model_copy(update={"risky_cuts": risky_cuts})
```

## File: mcp_registry.json
```json
{
  "schema_version": 1,
  "packages": [
    {
      "name": "vf-core",
      "path": "vf-core",
      "extras": [
        "asr",
        "vision"
      ],
      "health_entry": "vf-core"
    },
    {
      "name": "vf-cut",
      "path": "vf-cut",
      "extras": [
        "align"
      ],
      "health_entry": "vf-cut"
    },
    {
      "name": "vf-captions",
      "path": "vf-captions",
      "extras": [
        "asr",
        "align"
      ],
      "health_entry": "vf-captions"
    },
    {
      "name": "vf-broll",
      "path": "vf-broll",
      "extras": [],
      "health_entry": "vf-broll"
    },
    {
      "name": "vf-audio",
      "path": "vf-audio",
      "extras": [],
      "health_entry": "vf-audio"
    },
    {
      "name": "vf-shorts",
      "path": "vf-shorts",
      "extras": [],
      "health_entry": "vf-shorts"
    },
    {
      "name": "vf-motion",
      "path": "vf-motion",
      "extras": [
        "matte"
      ],
      "health_entry": "vf-motion"
    }
  ],
  "mcps": [
    {
      "name": "vf-cut",
      "project": "vf-cut",
      "extras": [
        "align"
      ],
      "entry": "vf-cut-mcp",
      "guide": "vf-cut/AGENTS.md"
    },
    {
      "name": "vf-captions",
      "project": "vf-captions",
      "extras": [
        "asr",
        "align"
      ],
      "entry": "vf-captions-mcp",
      "guide": "vf-captions/AGENTS.md"
    },
    {
      "name": "vf-broll",
      "project": "vf-broll",
      "extras": [],
      "entry": "vf-broll-mcp",
      "guide": "vf-broll/AGENTS.md"
    },
    {
      "name": "vf-audio",
      "project": "vf-audio",
      "extras": [],
      "entry": "vf-audio-mcp",
      "guide": "vf-audio/AGENTS.md"
    },
    {
      "name": "vf-shorts",
      "project": "vf-shorts",
      "extras": [],
      "entry": "vf-shorts-mcp",
      "guide": "vf-shorts/AGENTS.md"
    },
    {
      "name": "vf-motion",
      "project": "vf-motion",
      "extras": [
        "matte"
      ],
      "entry": "vf-motion-mcp",
      "guide": "vf-motion/AGENTS.md"
    }
  ],
  "profiles": {
    "all": [
      "vf-cut",
      "vf-captions",
      "vf-broll",
      "vf-audio",
      "vf-shorts",
      "vf-motion"
    ],
    "youtube": [
      "vf-cut",
      "vf-captions",
      "vf-broll",
      "vf-audio",
      "vf-motion"
    ],
    "shorts": [
      "vf-cut",
      "vf-captions",
      "vf-broll",
      "vf-audio",
      "vf-shorts"
    ],
    "minimal": [
      "vf-cut",
      "vf-captions"
    ]
  },
  "recipes": [
    {
      "name": "teste-completo",
      "source": "recipes/teste_completo.md",
      "description": "Executa teste completo de todos os MCPs instalados sobre o video na pasta raiz"
    },
    {
      "name": "decupar",
      "source": "recipes/decupar.md",
      "description": "Decupa o video da pasta raiz em modo 2b sem gerar MP4"
    },
    {
      "name": "youtube",
      "source": "recipes/youtube.md",
      "description": "Monta o video longo completo em um unico kdenlive cumulativo"
    },
    {
      "name": "shorts",
      "source": "recipes/shorts.md",
      "description": "Cria 3 Shorts 9:16 distintos a partir do video longo"
    },
    {
      "name": "paula-simples",
      "source": "recipes/paula_simples.md",
      "description": "Video longo limpo so com voz, camera hibrida e legendas smart contidas"
    },
    {
      "name": "paula-full",
      "source": "recipes/paula_full.md",
      "description": "Video longo completo com B-roll denso, camera hibrida e legendas frequentes"
    },
    {
      "name": "dark-channel",
      "source": "recipes/dark_channel.md",
      "description": "Video faceless com B-roll cobrindo 100% e hide_v1, aceita audio puro"
    },
    {
      "name": "tech-demo",
      "source": "recipes/tech_demo.md",
      "description": "Demo tecnica com graficos de codigo e camera semantica"
    },
    {
      "name": "news-rapido",
      "source": "recipes/news_rapido.md",
      "description": "Video de noticias agil com camera hibrida e legendas frequentes"
    },
    {
      "name": "aula-limpa",
      "source": "recipes/aula_limpa.md",
      "description": "Aula direta so com voz tratada e capitulos para publicar"
    },
    {
      "name": "short-viral",
      "source": "recipes/short_viral.md",
      "description": "Short viral de apresentador com camera ativa e B-rolls rapidos"
    },
    {
      "name": "short-demo",
      "source": "recipes/short_demo.md",
      "description": "Short tecnico com tela embaixo e cards de codigo"
    },
    {
      "name": "short-split-broll",
      "source": "recipes/short_split_broll.md",
      "description": "Short dividido com B-roll rotativo na metade inferior"
    },
    {
      "name": "short-dark",
      "source": "recipes/short_dark.md",
      "description": "Short faceless com B-roll cobrindo 100% do video"
    }
  ]
}
```

## File: vf-core/src/vf_core/profiles.py
```python
"""Channel profiles: per-channel editorial defaults for the studio."""
⋮----
class ChannelProfile(BaseModel)
⋮----
model_config = ConfigDict(extra="forbid", frozen=True)
⋮----
name: str
description: str = ""
theme: str = "default"
caption_preset: str = "yt_bold_karaoke"
caption_size: CaptionSize = "pequena"
caption_position: CaptionPosition = "bottom"
caption_mode: Literal[
voice_polish: Literal["off", "clean", "broadcast"] = "clean"
ducking_mode: Literal["standard", "tight_adaptive"] = (
music_min_duration_sec: float = 60.0
broll_min_duration_sec: float = 2.5
broll_max_duration_sec: float = 5.5
speaker_x_hint: float | None = None
local_music_dir: str = ""
local_sfx_dir: str = ""
local_broll_dir: str = ""
default_glossary: list[str] = Field(default_factory=list)
smart_captions_per_min: float | None = None
smart_captions_window_sec: float = 60.0
captions_allow_over_broll: bool = False
camera_fx_enabled: bool = True
camera_fx_mode: Literal["semantic", "hybrid", "cadence"] = (
camera_fx_styles: list[str] = Field(default_factory=list)
broll_coverage_mode: Literal[
broll_slots_per_45s: int = 2
motion_graphics_enabled: bool = True
music_enabled: bool = True
sfx_enabled: bool = True
hide_v1: bool = False
⋮----
@model_validator(mode="after")
    def _check_broll_bounds(self) -> ChannelProfile
⋮----
_AI_TECH_GLOSSARY = [
⋮----
_BUILTIN_PROFILES: dict[str, ChannelProfile] = {
⋮----
def list_channel_profiles() -> list[ChannelProfile]
⋮----
"""Return the built-in channel profiles (default first)."""
⋮----
def _load_profile_file(path: Path) -> ChannelProfile
⋮----
payload = json.loads(path.read_text(encoding="utf-8-sig"))
⋮----
data: dict[str, Any] = dict(payload)
⋮----
def _repo_root() -> Path
⋮----
"""Load a channel profile by precedence.

    ``profile_path`` -> ``<search_from>/channel_profile.json`` ->
    ``<repo_root>/channels/<name>.json`` -> built-in preset.
    Unknown names raise ``ValueError("unknown_channel_profile")``.
    """
wanted = str(name or "default").strip() or "default"
⋮----
explicit = Path(profile_path).expanduser()
⋮----
base = Path(search_from).expanduser()
⋮----
base = base.parent
explicit = base / explicit
⋮----
local = (
⋮----
candidate = parent / "channels" / f"{wanted}.json"
⋮----
repo_file = _repo_root() / "channels" / f"{wanted}.json"
⋮----
builtin = _BUILTIN_PROFILES.get(wanted)
```

## File: vf-core/src/vf_core/transcript.py
```python
"""Transcript discovery and dual 2C resolution."""
⋮----
path = Path(explicit_path)
⋮----
video = Path(video_path)
_stems = [video.stem]
_stripped = video.stem
⋮----
_stripped = _stripped[: -len(_suffix)]
⋮----
candidates = (
⋮----
def _clamp(value: float, lower: float, upper: float) -> float
⋮----
duration = float(probe.duration_sec)
sentences: list[EditedSentence] = []
last_end = 0.0
⋮----
start = _clamp(
start = max(start, last_end)
end = _clamp(
words: list[EditedWord] = []
last_word_end = start
⋮----
word_start = _clamp(
word_start = max(word_start, last_word_end)
word_end = _clamp(
probability = getattr(word, "probability", 1.0)
⋮----
last_word_end = word_end
⋮----
last_end = end
⋮----
def fold_text(text: str) -> str
⋮----
"""NFKD-fold text for accent/case-insensitive comparisons."""
normalized = unicodedata.normalize(
⋮----
found = discover_transcript_path(video, transcript_path)
⋮----
probe = probe_media(video)
⋮----
model = model_factory()
⋮----
model = WhisperModel(
⋮----
wav_path = Path(handle.name)
⋮----
ffmpeg = find_ffmpeg()
⋮----
prompt = ", ".join(glossary) if glossary else None
result = model.transcribe(
segments = result[0] if isinstance(result, tuple) else result
transcript = _build_transcript(
⋮----
output = (
⋮----
class PhraseMatch(BaseModel)
⋮----
"""Deterministic phrase location inside an edited transcript."""
⋮----
model_config = ConfigDict(extra="forbid")
⋮----
query: str
matched_text: str
start_sec: float = Field(ge=0.0)
end_sec: float = Field(ge=0.0)
source_start_sec: float = Field(ge=0.0)
source_end_sec: float = Field(ge=0.0)
sentence_id: int = Field(ge=0)
word_start_index: int = Field(ge=0)
word_end_index: int = Field(ge=0)
timing_source: str = "whisper"
score: float = Field(default=1.0, ge=0.0, le=1.0)
⋮----
def _match_tokens(text: str) -> list[str]
⋮----
folded = fold_text(str(text or ""))
⋮----
"""Resolve a transcript from an instance, job state or path.

    ``which="source"`` reads ``source_transcript_path`` and
    returns ``None`` when it is unset/missing (no exception);
    ``which="edited"`` keeps the historical fail-closed lookup.
    """
⋮----
job = source
raw_path = (
⋮----
target = Path(raw_path).expanduser()
⋮----
target = Path(job.project_dir).expanduser() / target
⋮----
path = Path(source).expanduser()
⋮----
raw = _json.loads(path.read_text(encoding="utf-8-sig"))
⋮----
job = JobState.model_validate(raw)
⋮----
"""Locate a word/phrase in the transcript without guessing times.

    Exact folded matching runs first; fuzzy sliding windows
    (``SequenceMatcher``) fill the rest above ``min_score``. Word
    indices are global across the transcript. Returns ``[]`` when
    nothing clears ``min_score`` (never hallucinates timestamps).
    """
query_tokens = _match_tokens(query)
⋮----
data = _load_transcript_source(transcript, which=which)
⋮----
stream: list[tuple[str, int, EditedSentence, EditedWord]] = []
global_index = 0
⋮----
width = len(query_tokens)
⋮----
def _build(start_pos: int, score: float) -> PhraseMatch
⋮----
last = stream[start_pos + width - 1][3]
matched_words: list[str] = []
seen: set[int] = set()
⋮----
word_index = stream[pos][1]
⋮----
joined_query = " ".join(query_tokens)
scored: list[tuple[int, PhraseMatch]] = []
⋮----
window = [
⋮----
ratio = SequenceMatcher(
⋮----
# Greedy non-overlap selection: best scores claim their token
# spans first so fuzzy neighbours of an exact hit do not echo.
⋮----
claimed: list[tuple[int, int]] = []
matches: list[PhraseMatch] = []
⋮----
span = (start_pos, start_pos + width)
⋮----
def _rank(m: PhraseMatch) -> tuple[int, float, float]
⋮----
outside = 0
⋮----
outside = 1
⋮----
"""Compact readable script: one line per sentence, no word times."""
lines: list[str] = []
⋮----
text = " ".join(
⋮----
text = " ".join(str(sentence.text or "").split())
⋮----
total = int(float(sentence.edited_start_sec))
stamp = f"[{total // 60:02d}:{total % 60:02d}]"
⋮----
_PUNCT_ONLY = {",", ".", ";", ":", "!", "?", "%"}
_DECIMAL_JOIN = re.compile(r"^([.,])(\d.*)$")
⋮----
"""Glue broken decimals/punctuation; timestamps preserved."""
cleaned: list[EditedWord] = []
⋮----
word = original.model_copy(deep=True)
⋮----
folded_key = " ".join(_match_tokens(word.word))
⋮----
prev = cleaned[-1]
decimal = _DECIMAL_JOIN.match(word.word)
⋮----
"""Rewrite folded matches to canonical glossary spellings."""
folded_words = [
⋮----
folded_term = _match_tokens(" ".join(canonical))
width = len(folded_term)
⋮----
matched = False
⋮----
words = [w for w in words if w.word]
matched = True
⋮----
best_index: int | None = None
best_ratio = 0.0
second_ratio = 0.0
⋮----
ratio = SequenceMatcher(None, term_folded, folded).ratio()
⋮----
second_ratio = best_ratio
best_ratio = ratio
best_index = index
⋮----
second_ratio = ratio
⋮----
"""Fix broken decimals/punctuation and glossary spellings.

    Timestamps and sentence structure are preserved; only word and
    sentence texts change. Glossary matching is folded (accent/case
    insensitive) with a conservative fuzzy fallback for single
    tokens, rewriting matched words to the glossary spelling.
    """
result = transcript.model_copy(deep=True)
canonical_terms: list[list[str]] = []
⋮----
parts = str(term).split()
⋮----
folded_replacements = {
⋮----
text = re.sub(r" +([,.;:!?%])", r"\1", text)
⋮----
text = _replace_folded_phrase(
⋮----
pattern = r"\b" + r"\s+".join(
```

## File: vf-cut/src/vf_cut/cli.py
```python
"""Thin command-line entrypoint for vf-cut."""
⋮----
# Suppress third-party import-time warnings (FastMCP/authlib below)
# before they can reach stderr; main() re-applies the same setup.
⋮----
from . import __version__  # noqa: E402
from .mcp_server import (  # noqa: E402
⋮----
def _json(value: object) -> str
⋮----
def _parse_json(value: str, label: str) -> Any
⋮----
text = value
⋮----
path = Path(value[1:])
⋮----
text = path.read_text(encoding="utf-8-sig")
⋮----
def _parse_json_items(value: str, label: str) -> list[Any]
⋮----
parsed = _parse_json(value, label)
⋮----
def _parse_output_names(values: list[str]) -> dict[str, str]
⋮----
names: dict[str, str] = {}
⋮----
def _build_parser() -> argparse.ArgumentParser
⋮----
parser = argparse.ArgumentParser(prog="vf-cut")
⋮----
subparsers = parser.add_subparsers(dest="command", required=True)
⋮----
health = subparsers.add_parser("health")
⋮----
transcript = subparsers.add_parser("transcript")
⋮----
analyze = subparsers.add_parser("analyze")
⋮----
plan = subparsers.add_parser("plan")
⋮----
export = subparsers.add_parser("export")
⋮----
reuse = subparsers.add_parser("reuse-or-status")
⋮----
locate = subparsers.add_parser("locate-phrase")
⋮----
def main(argv: list[str] | None = None) -> int
⋮----
args = _build_parser().parse_args(argv)
⋮----
payload = _health_impl(
⋮----
payload = _transcript_impl(
⋮----
payload = _analyze_impl(
⋮----
payload = _reuse_or_status_impl(
⋮----
payload = _locate_phrase_impl(
⋮----
payload = _plan_impl(
⋮----
targets: list[ExportTarget] | None = (
payload = _export_impl(
⋮----
error_code = (
⋮----
error_code = "cli_error"
```

## File: vf-cut/src/vf_cut/verify.py
```python
"""Read-only verification of the edited audio and heard script."""
⋮----
detect_cuda_available = asr.detect_cuda_available
⋮----
VERIFY_SAMPLE_RATE = 16000
SCALE_48K = SAMPLE_RATE // VERIFY_SAMPLE_RATE
_GENERIC_VERIFY_WORDS = frozenset(
VERIFY_BATCH_SEC = 25.0
DEAD_SILENCE_MIN_SEC = 0.45
DEAD_RMS_MARGIN_DB = 4.5
DEAD_HF_MARGIN_DB = 9.0
VERIFY_FADE_SEC = 0.005
_WORD_RE = re.compile(r"[^\W_]+", re.UNICODE)
_LEADING_ARTICLES = frozenset({"o", "a", "os", "as", "um", "uma"})
⋮----
def _accent_token(text: str) -> str
⋮----
tokens = _WORD_RE.findall(text.casefold())
⋮----
def _rms_db_10ms(audio: np.ndarray) -> np.ndarray
⋮----
frame = 160
⋮----
usable = (audio.size // frame) * frame
frames = audio[:usable].astype(np.float64).reshape(-1, frame)
rms = np.sqrt(np.mean(frames * frames, axis=1))
⋮----
def compute_plan_signature(plan: CutPlan) -> str
⋮----
"""Return a deterministic signature for plan changes that affect verify."""
payload = {
encoded = json.dumps(
⋮----
dropped = set(plan.dropped_clip_ids)
⋮----
max_samples = max(1, int(round(max_sec * VERIFY_SAMPLE_RATE)))
groups: list[tuple[int, int]] = []
current_start: int | None = None
current_end = 0
⋮----
start = int(item["edit_start_sample"])
end = int(item["edit_end_sample"])
⋮----
current_start = start
current_end = end
⋮----
chunks: list[tuple[int, int]] = []
rms: np.ndarray | None = None
⋮----
cursor = start
⋮----
window_start_sec = (
window_end_sec = min(
⋮----
rms = _rms_db_10ms(audio)
valley = find_valley_midpoint(
split = int(round(valley.split_sec * VERIFY_SAMPLE_RATE))
split = max(cursor + 1, min(split, end - 1))
⋮----
cursor = split
⋮----
audio = np.asarray(audio_16k, dtype=np.float32)
parts: list[np.ndarray] = []
mapping: list[dict[str, object]] = []
edit_cursor = 0
fade = max(1, int(round(VERIFY_FADE_SEC * VERIFY_SAMPLE_RATE)))
⋮----
start = min(
end = min(
⋮----
chunk = audio[start:end].copy()
local_fade = min(fade, chunk.size // 2)
⋮----
ramp = np.linspace(0.0, 1.0, local_fade, dtype=np.float32)
⋮----
edit_start = edit_cursor
⋮----
sample = int(round(edit_sec * VERIFY_SAMPLE_RATE))
⋮----
return list(item["clip_ids"])  # type: ignore[arg-type]
⋮----
hf = np.asarray(compute_hf_rms_db_10ms(audio), dtype=np.float64)
size = min(rms.size, hf.size)
⋮----
rms = rms[:size]
hf = hf[:size]
rms_floor = (
hf_floor = (
silent = (rms <= rms_floor + DEAD_RMS_MARGIN_DB) & (
runs: list[tuple[int, int]] = []
start: int | None = None
⋮----
start = index
⋮----
start = None
⋮----
dead: list[dict[str, object]] = []
⋮----
duration = (end - start) * 0.01
⋮----
edit_sec = start * 0.01
⋮----
VERIFY_INCREMENTAL_MARGIN_SEC = 3.0
_VERIFY_CHUNKS_CACHE_VERSION = "5.0"
_VERIFY_CHUNKS_CACHE_NAME = "verify_chunks_cache.json"
⋮----
payload = json.dumps(
⋮----
def _chunk_audio_sha(chunk_audio: np.ndarray) -> str
⋮----
"""Dirty edited windows from *source* changes, in current coordinates.

    Fingerprints are ``(edit_start, edit_end, source_in, source_out)``
    sample tuples. A chunk must be re-transcribed when its segment is
    new/changed, when a *junction* (``source_out`` of one segment to
    ``source_in`` of the next) is new -- e.g. a middle clip dropped
    together with an earlier trim, even though the edited shift alone
    would misalign windows computed in previous coordinates -- or when
    the first/last source boundary moved. Every returned window is
    expressed in the *current* edited timeline (``curr_fingerprints``)
    with the ±3 s margin, merged when overlapping.
    """
margin = VERIFY_INCREMENTAL_MARGIN_SEC
rate = VERIFY_SAMPLE_RATE
⋮----
def _edit_window(start_sample: int, end_sample: int) -> tuple[float, float]
⋮----
prev_segments = {
prev_junctions = {
windows: list[tuple[float, float]] = []
⋮----
junction = (
⋮----
junction_sample = curr_fingerprints[index][1]
⋮----
last_end = curr_fingerprints[-1][1] / rate
⋮----
merged: list[tuple[float, float]] = []
⋮----
def _load_verify_chunks_cache(work: Path) -> dict[str, Any]
⋮----
payload = json.loads(
⋮----
raw_words = entry.get("words")
⋮----
words: list[dict[str, object]] = []
⋮----
rel_start = float(raw["rel_start_sec"])
rel_end = float(raw["rel_end_sec"])
⋮----
text = str(entry.get("text") or "")
⋮----
requested_device = (
compute_type = "float16" if requested_device == "cuda" else "int8"
chunks = _build_verify_chunks(audio, mapping)
⋮----
curr_fingerprints = _segment_fingerprints(mapping)
cache_valid = False
cached_chunks: dict[str, Any] = {}
entries: dict[str, Any] = {}
⋮----
work_path = Path(work_dir) if work_dir is not None else None
asr_key = _verify_asr_key(
⋮----
raw_cache = _load_verify_chunks_cache(work_path)
⋮----
cache_valid = True
raw_chunks = raw_cache.get("chunks")
⋮----
cached_chunks = raw_chunks
entries = dict(raw_chunks)
⋮----
prev_fingerprints: list[tuple[int, int, int, int]] = []
⋮----
tuple(int(v) for v in item)  # type: ignore[arg-type]
⋮----
prev_fingerprints = []
⋮----
windows = _changed_edit_windows(
⋮----
per_chunk: list[tuple[list[dict[str, object]], list[str]] | None] = [
dirty: list[int] = []
shas = [
⋮----
chunk_start_sec = chunk_start / VERIFY_SAMPLE_RATE
chunk_end_sec = chunk_end / VERIFY_SAMPLE_RATE
in_changed_window = any(
cached = (
⋮----
transcribed: dict[
⋮----
def attempt(device: str, selected_compute: str)
⋮----
model = asr._build_clip_model(
results: dict[
⋮----
chunk = audio[chunk_start:chunk_end]
kwargs: dict[str, object] = {
⋮----
chunk_offset = chunk_start / VERIFY_SAMPLE_RATE
heard: list[dict[str, object]] = []
texts: list[str] = []
rel_words: list[dict[str, object]] = []
⋮----
text = str(getattr(segment, "text", "")).strip()
⋮----
raw_words = list(getattr(segment, "words", None) or [])
⋮----
word = str(getattr(raw, "word", "")).strip()
⋮----
start = float(
end = float(
⋮----
tokens = _WORD_RE.findall(text)
⋮----
transcribed = asr._run_with_cpu_fallback(
⋮----
heard_all: list[dict[str, object]] = []
texts_all: list[str] = []
⋮----
result = per_chunk[index]
⋮----
result = transcribed[index]
⋮----
clip_ids = _clip_ids_at(mapping, edit_sec)
⋮----
window = tokens[max(0, index - 5) : index + length + 5]
⋮----
def _is_content_word(token: str) -> bool
⋮----
normalized = asr._normalize_tokens(token)
key = normalized[0] if normalized else token
⋮----
def _is_fuzzy_content(token: str) -> bool
⋮----
def _tokens_match(left: str, right: str) -> bool
⋮----
edit_start_raw = item.get("edit_start_sample")
edit_end_raw = item.get("edit_end_sample")
source_start_raw = item.get("source_start_sample")
⋮----
edit_start = int(edit_start_raw)
edit_end = int(edit_end_raw)
⋮----
source_start = int(source_start_raw)
⋮----
located = _edit_sec_to_source(mapping, edit_sec)
⋮----
first = _edit_sec_to_source(mapping, first_sec)
second = _edit_sec_to_source(mapping, second_sec)
⋮----
suggestion = _discard_range_suggestion(
⋮----
after_first = tokens[first_end : first_end + 2]
after_second = tokens[second_end : second_end + 2]
⋮----
numbered: dict[int, str] = {}
⋮----
clip = clips_by_id.get(clip_id)
⋮----
"""True for a lone repeated token right after strong punctuation.

    ``"Acabou. Acabou a reunião"`` heard across a stitch/ASR chunk
    boundary is a false positive: the previous word ends with ``.!?``
    and only that single token repeats (neighbours on both sides
    differ), so no content phrase is actually repeated.
    """
⋮----
previous_raw = str(heard[index - 1].get("word", "")).rstrip()
⋮----
token = tokens[index]
⋮----
repetitions: list[dict[str, object]] = []
clips_by_id = {clip.clip_id: clip for clip in clips}
tokens = [
⋮----
previous_sec = float(
edit_sec = float(heard[index].get("start_sec", 0.0) or 0.0)
phrase = (
⋮----
item: dict[str, object] = {
⋮----
content_positions: list[
⋮----
end = index + length
⋮----
gram = tuple(tokens[index:end])
⋮----
content_count = sum(
⋮----
content = [
⋮----
edit_sec = float(
phrase = " ".join(
⋮----
seen: set[tuple[tuple[str, ...], int]] = set()
⋮----
key = (gram, int(round(right_sec * 10)))
⋮----
clip_ids = _clip_ids_at(mapping, right_sec)
item = {
⋮----
starts = [
⋮----
second_pair = False
⋮----
second_pair = True
⋮----
second_start_sec = starts[second]
clip_ids = _clip_ids_at(mapping, second_start_sec)
⋮----
"""Slice clip words; both bounds must be in 48 kHz samples."""
⋮----
matched = 0
cursor = 0
⋮----
"""Trim suggestion for a short tail echo on a long left clip.

    Long clip (>= 8 words) whose repeated tail is < 50% of its
    words: suggest trimming before the first echoed word instead
    of dropping the whole clip. Falls back to ``fallback`` (drop)
    when the clip has no words or the echo is not a short tail.
    """
words = list(getattr(left_clip, "words", None) or [])
⋮----
cut_word = words[len(words) - echo_token_count]
⋮----
by_id = {clip.clip_id: clip for clip in clips}
items: list[dict[str, object]] = []
⋮----
left_entry = mapping[index - 1]
right_entry = mapping[index]
left_ids = list(left_entry["clip_ids"])  # type: ignore[arg-type]
right_ids = list(right_entry["clip_ids"])  # type: ignore[arg-type]
⋮----
left_text = " ".join(
right_text = " ".join(
left_tokens = asr._normalize_tokens(left_text)
right_tokens = asr._normalize_tokens(right_text)
⋮----
pair_ids = sorted({left_ids[-1], right_ids[0]})
edit_sec = (
numbered = _numbered_words_for_ids(pair_ids, by_id)
action = {"drop_clip_ids": [left_ids[-1]]}
left_clip = by_id.get(left_ids[-1])
⋮----
left_content = [
⋮----
right_head = right_tokens[: len(left_tokens) + 3]
matched = _ordered_token_match_count(
ratio = matched / len(left_tokens)
⋮----
right_content = [
_overlap_matched = _ordered_token_match_count(
⋮----
phrase = " ".join(right_text.split()[:24])
⋮----
matched_subsequence = False
⋮----
matched_subsequence = True
⋮----
phrase = " ".join(right_text.split()[:2])
⋮----
best = 0
⋮----
best = length
⋮----
left_slice = left_tokens[-length:]
⋮----
phrase = " ".join(right_text.split()[:best])
⋮----
lines: list[str] = []
⋮----
left_tail = " ".join(left_text.split()[-6:]) or "[sem texto]"
right_head = " ".join(right_text.split()[:6]) or "[sem texto]"
⋮----
left_label = (
right_label = (
⋮----
def _continuous_script(texts: Sequence[str]) -> str
⋮----
joined = " ".join(text.strip() for text in texts if text.strip())
⋮----
sentences = re.split(r"(?<=[.!?])\s+", joined)
paragraphs: list[str] = []
⋮----
"""Refine discard suggestions via a local word-level probe.

    When a heard repetition's phrase is absent from the clip's own
    words (restart inaudible to the main ASR pass), re-transcribe
    the source window around the edit point with word timestamps
    and pin ``discard_range_suggestion`` to the exact word edges.
    Any failure (no match, unsupported factory, empty audio)
    leaves the original suggestion untouched.
    """
⋮----
model: Any = None
probe_failed = False
⋮----
clip_ids_raw = item.get("clip_ids")
clip_ids = (
⋮----
phrase_raw = str(item.get("words") or item.get("snippet") or "")
phrase_tokens = [
⋮----
clip_tokens = [
span = len(_phrase_tokens)
⋮----
edit_sec = float(item.get("edit_sec") or 0.0)
⋮----
source_sec = located[0]
window_start_sec = max(0.0, source_sec - 4.0)
window_end_sec = source_sec + 4.0
start_sample = int(round(window_start_sec * VERIFY_SAMPLE_RATE))
end_sample = min(
⋮----
device = (
⋮----
window_audio = audio[start_sample:end_sample]
⋮----
probe_words: list[tuple[str, float, float]] = []
⋮----
text = str(
⋮----
except Exception:  # noqa: BLE001 - probe is best-effort refinement
probe_failed = True
⋮----
probe_tokens = [
span = len(phrase_tokens)
match_at = next(
⋮----
first_word = probe_words[match_at]
last_word = probe_words[match_at + span - 1]
⋮----
"""Audit the edited audio without mutating the cut plan."""
started = time.perf_counter()
work = Path(work_dir)
⋮----
kept_clips = _kept_clips(clips, plan)
⋮----
dead = _dead_silences(
incremental_stats: dict[str, int] = {}
⋮----
repetitions = _heard_repetitions(heard, mapping, kept_clips)
existing_pairs: set[tuple[int, ...]] = set()
⋮----
clip_ids = item.get("clip_ids")
⋮----
pair = (
⋮----
confirmed_ids = set(plan.confirm_verify_clip_ids)
⋮----
ids = (
autocorrection_pending = bool(
⋮----
elapsed = time.perf_counter() - started
⋮----
report_path = work / "verify_report.json"
script_path = work / "verify_script.md"
summary = VerifySummary(
⋮----
lines = [
⋮----
line = (
suggestion = item.get("discard_range_suggestion")
⋮----
junction_lines = _junction_lines(kept_clips, mapping)
```

## File: vf-core/src/vf_core/kdenlive.py
```python
"""Deterministic Kdenlive 26.08.2 (MLT 7.43.0) project compiler."""
⋮----
MLT_VERSION = "7.43.0"
KDENLIVE_VERSION = "26.08.2"
DOCUMENT_VERSION = "1.1"
KDENLIVE_SEQUENCE_TYPE = "17"
HASH_EDGE_BYTES = 1_000_000
HASH_FULL_LIMIT = 2_000_000
⋮----
_PROFILE_IDS = {
⋮----
class KdenliveProfile(BaseModel)
⋮----
"""Project profile with automatically reduced display aspect."""
⋮----
model_config = ConfigDict(extra="forbid")
⋮----
width: int = Field(gt=0)
height: int = Field(gt=0)
fps_num: int = Field(gt=0)
fps_den: int = Field(gt=0)
description: str = ""
profile_id: str = ""
colorspace: int = Field(default=709, ge=0)
⋮----
@property
    def display_aspect_num(self) -> int
⋮----
divisor = math.gcd(self.width, self.height)
⋮----
@property
    def display_aspect_den(self) -> int
⋮----
@property
    def resolved_profile_id(self) -> str
⋮----
known = _PROFILE_IDS.get(
⋮----
@property
    def resolved_description(self) -> str
⋮----
class KdenliveAsset(BaseModel)
⋮----
asset_id: str = Field(min_length=1)
path: str = Field(min_length=1)
kind: Literal["video", "audio", "image"]
duration_frames: int = Field(gt=0)
width: int = Field(default=0, ge=0)
height: int = Field(default=0, ge=0)
fps_num: int = Field(default=0, ge=0)
fps_den: int = Field(default=1, gt=0)
sample_rate: int = Field(default=48000, gt=0)
channels: int = Field(default=2, ge=0)
video_index: int = 0
audio_index: int = 1
bit_rate: int = Field(default=0, ge=0)
file_size: int = Field(default=0, ge=0)
⋮----
class KdenliveTransformKeyframe(BaseModel)
⋮----
frame_offset: int = Field(ge=0)
x: int
y: int
⋮----
opacity: float = Field(default=1.0, ge=0.0, le=1.0)
rotation: float = 0.0
⋮----
class KdenliveVolumeKeyframe(BaseModel)
⋮----
db: float
⋮----
class KdenliveCropSpec(BaseModel)
⋮----
left: int = Field(default=0, ge=0)
right: int = Field(default=0, ge=0)
top: int = Field(default=0, ge=0)
bottom: int = Field(default=0, ge=0)
⋮----
class KdenliveCornersSpec(BaseModel)
⋮----
tl_x: float = Field(ge=0.0, le=1.0)
tl_y: float = Field(ge=0.0, le=1.0)
tr_x: float = Field(ge=0.0, le=1.0)
tr_y: float = Field(ge=0.0, le=1.0)
br_x: float = Field(ge=0.0, le=1.0)
br_y: float = Field(ge=0.0, le=1.0)
bl_x: float = Field(ge=0.0, le=1.0)
bl_y: float = Field(ge=0.0, le=1.0)
feather: float = Field(default=0.0, ge=0.0, le=1.0)
⋮----
class KdenliveClipItem(BaseModel)
⋮----
timeline_in_frame: int = Field(ge=0)
source_in_frame: int = Field(ge=0)
⋮----
av_group_key: str = ""
fade_in_frames: int = Field(default=0, ge=0)
fade_out_frames: int = Field(default=0, ge=0)
video_fade_in_frames: int = Field(default=0, ge=0)
video_fade_out_frames: int = Field(default=0, ge=0)
transform_keyframes: list[KdenliveTransformKeyframe] = Field(
volume_keyframes: list[KdenliveVolumeKeyframe] = Field(
gain_db: float = Field(default=0.0, ge=-60.0, le=24.0)
crop: KdenliveCropSpec | None = None
corners: KdenliveCornersSpec | None = None
⋮----
class KdenliveTrackSpec(BaseModel)
⋮----
name: str = Field(min_length=1)
kind: Literal["audio", "video"]
clips: list[KdenliveClipItem] = Field(default_factory=list)
mute: bool = False
hide: bool = False
⋮----
class KdenliveProjectSpec(BaseModel)
⋮----
profile: KdenliveProfile
assets: list[KdenliveAsset]
tracks: list[KdenliveTrackSpec]
subtitle_ass_path: str = ""
sequence_name: str = "Sequence 1"
guides: list[KdenliveGuide] = Field(default_factory=list)
⋮----
@model_validator(mode="after")
    def _check_project(self) -> KdenliveProjectSpec
⋮----
asset_ids = [asset.asset_id for asset in self.assets]
⋮----
known = set(asset_ids)
⋮----
"""Convert an integral frame boundary to an MLT HH:MM:SS.mmm timecode."""
⋮----
total_ms = int(round((frame * fps_den * 1000) / fps_num))
⋮----
def compute_kdenlive_file_hash(path: Path) -> str
⋮----
"""Hash a Kdenlive referenced file using the edge rule for large files."""
file_path = Path(path)
⋮----
size = file_path.stat().st_size
⋮----
first = handle.read(HASH_EDGE_BYTES)
⋮----
last = handle.read(HASH_EDGE_BYTES)
⋮----
def _property(parent: ET.Element, name: str, value: object) -> None
⋮----
prop = ET.SubElement(parent, "property", name=name)
⋮----
path = Path(raw_path).expanduser()
⋮----
resolved = path.resolve()
⋮----
resolved = path
⋮----
def _asset_clip_type(asset: KdenliveAsset) -> str
⋮----
def _asset_file_size(asset: KdenliveAsset) -> int
⋮----
path = Path(asset.path).expanduser()
⋮----
out = frames_to_mlt_timecode(
⋮----
element = ET.SubElement(
⋮----
source_in = clip.source_in_frame
source_out = source_in + clip.duration_frames - 1
⋮----
duration = clip.fade_in_frames if fade_in else clip.fade_out_frames
⋮----
start = source_in
end = min(source_out, source_in + duration - 1)
level = (
kdenlive_id = "fadein"
gain_value = "0"
end_value = "1"
⋮----
start = max(source_in, source_out - duration + 1)
end = source_out
⋮----
kdenlive_id = "fadeout"
gain_value = "1"
end_value = "0"
fade_filter = ET.SubElement(
⋮----
"""Guides sorted by pos, deduplicated by (pos, comment)."""
seen: set[tuple[int, str]] = set()
serialized: list[dict[str, Any]] = []
⋮----
key = (guide.pos, guide.comment)
⋮----
duration = (
⋮----
end_tc = frames_to_mlt_timecode(
⋮----
alpha = (
kdenlive_id = "fade_from_black"
⋮----
kdenlive_id = "fade_to_black"
⋮----
rect_values: list[str] = []
rotation_values: list[str] = []
⋮----
frame = source_in + keyframe.frame_offset
timecode = frames_to_mlt_timecode(
⋮----
transform_filter = ET.SubElement(
⋮----
def _crop_active(clip: KdenliveClipItem) -> bool
⋮----
crop = clip.crop
⋮----
src_w = asset.width if asset is not None and asset.width > 0 else profile.width
src_h = (
crop_w = max(2, src_w - crop.left - crop.right)
crop_h = max(2, src_h - crop.top - crop.bottom)
crop_filter = ET.SubElement(entry, "filter", id=f"filter{filter_id}")
⋮----
corners = clip.corners
⋮----
corners_filter = ET.SubElement(
⋮----
coordinates = (
⋮----
level_parts: list[str] = []
⋮----
adjusted_db = max(
⋮----
levels = ";".join(level_parts)
⋮----
levels = f"{clip.gain_db:.2f}"
volume_filter = ET.SubElement(
⋮----
playlist = ET.SubElement(parent, "playlist", id=playlist_id)
⋮----
cursor = 0
⋮----
asset = assets.get(clip.asset_id) if assets else None
⋮----
gap = clip.timeline_in_frame - cursor
⋮----
entry = ET.SubElement(
⋮----
cursor = clip.timeline_in_frame + clip.duration_frames
⋮----
def _sorted_clips(clips: list[KdenliveClipItem]) -> list[KdenliveClipItem]
⋮----
ordered = sorted(clips, key=lambda clip: clip.timeline_in_frame)
previous_end = 0
⋮----
previous_end = clip.timeline_in_frame + clip.duration_frames
⋮----
tractor = ET.SubElement(
⋮----
hide_video = kind == "audio"
⋮----
audio_filter = ET.SubElement(
⋮----
gain_filter = ET.SubElement(
⋮----
audio: dict[str, tuple[int, KdenliveClipItem]] = {}
video: dict[str, tuple[int, KdenliveClipItem]] = {}
track_index = 0
⋮----
target = audio if track.kind == "audio" else video
⋮----
groups: list[dict[str, Any]] = []
⋮----
def _validate_subtitle_file(path: Path) -> None
⋮----
text = path.read_text(encoding="utf-8-sig")
⋮----
def _append_profile(root: ET.Element, profile: KdenliveProfile) -> None
⋮----
bin_info: dict[str, tuple[str, int, str]] = {}
⋮----
mlt_id = (
kdenlive_id = index + 4
control_uuid = f"{{{uuid4()}}}"
path_string = _asset_path(
⋮----
def _append_black_track(root: ET.Element, seq_out: str) -> None
⋮----
black_track = ET.SubElement(
⋮----
producers: dict[str, str] = {}
⋮----
asset = asset_by_id[asset_id]
⋮----
clone_id = f"{bin_mlt_id}_t{track_index}"
⋮----
asset_by_id = {asset.asset_id: asset for asset in spec.assets}
track_tractors: list[str] = []
track_transitions: list[tuple[str, int]] = []
⋮----
clips = _sorted_clips(track.clips)
producers = _clone_track_assets(
playlist_a = f"playlist{track_index * 2 - 2}"
playlist_b = f"playlist{track_index * 2 - 1}"
⋮----
empty_playlist = ET.SubElement(root, "playlist", id=playlist_b)
⋮----
tractor_id = f"tractor{track_index}"
⋮----
sequence = ET.SubElement(
⋮----
subtitle_file = ""
⋮----
subtitle_path = Path(spec.subtitle_ass_path).expanduser()
⋮----
sidecar_ass = subtitle_sidecar or subtitle_path
subtitle_file = sidecar_ass.resolve().as_posix()
⋮----
transition = ET.SubElement(
⋮----
master_filter = ET.SubElement(
⋮----
subtitle_filter = ET.SubElement(
⋮----
main_bin = ET.SubElement(root, "playlist", id="main_bin")
⋮----
sequence_entry = ET.SubElement(
⋮----
asset_entry = ET.SubElement(
⋮----
project_tractor = ET.SubElement(
⋮----
profile = spec.profile
output_dir = output_path.parent
ordered_tracks = [
total_frames = max(
total_frames = max(1, total_frames)
seq_out = frames_to_mlt_timecode(
duration_tc = frames_to_mlt_timecode(
sequence_uuid = f"{{{uuid4()}}}"
filter_ids = [0]
⋮----
root = ET.Element(
⋮----
bin_info = _append_bin_assets(
⋮----
def _property_text(parent: ET.Element, name: str) -> str
⋮----
prop = parent.find(f"property[@name='{name}']")
⋮----
"""Validate the generated Kdenlive document and return a compact report.

    ``parsed_root`` may carry an already-parsed XML tree (single-parse
    callers such as the final-project validator); when given, the file
    is not parsed again.
    """
⋮----
root = parsed_root
⋮----
root = ET.parse(path).getroot()
⋮----
main_bin = root.find("playlist[@id='main_bin']")
⋮----
version = _property_text(main_bin, "kdenlive:docproperties.version")
⋮----
project_tractors = [
⋮----
sequence = next(
⋮----
sequence_uuid = _property_text(sequence, "kdenlive:uuid")
active_timeline = _property_text(
⋮----
track_tractors = [
audio_track_tractors = [
video_track_tractors = [
playlists = {
⋮----
def _count_clips(tractors: list[ET.Element]) -> int
⋮----
total = 0
⋮----
playlist = playlists.get(track.get("producer", ""))
⋮----
audio_clips = _count_clips(audio_track_tractors)
video_clips = _count_clips(video_track_tractors)
⋮----
subtitles_raw = _property_text(
⋮----
subtitles = json.loads(subtitles_raw)
⋮----
subtitle_file = str(subtitles[0]["file"])
_resolved_subtitle = Path(subtitle_file).expanduser()
⋮----
_resolved_subtitle = path.parent / _resolved_subtitle
⋮----
total_frames = int(
⋮----
"""Compile a project atomically and validate it before replacing output."""
output = Path(output_path)
⋮----
_source_ass = Path(spec.subtitle_ass_path).expanduser()
⋮----
_sidecar = output.with_name(f"{output.name}.ass")
⋮----
_tmp_sidecar = _sidecar.with_name(
⋮----
root = _build_project_tree(
temporary = output.with_name(f".{output.name}.{uuid4().hex}.tmp")
```

## File: vf-cut/src/vf_cut/asr.py
```python
"""Speech recognition with faster-whisper and distant retake detection."""
⋮----
DEFAULT_CRISPER_MODEL = "nyralabs/CrisperWhisper2.0_large"
MAX_PLAUSIBLE_WPS = 8.5
MIN_TOKENS_FOR_WPS_CHECK = 5
MAX_COMPRESSION_RATIO = 2.4
⋮----
_WORD_RE = re.compile(r"[^\W_]+", re.UNICODE)
_TERMINAL_RE = re.compile(r'[.!?]["\')\]]*$')
_RESTART_BOUNDARY_RE = re.compile(r"(?:\.{3,}|…|[,;])\s*")
_CREDIT_RE = re.compile(
_PROMPT_PREFIXES = {
_PROMPT_MAX_CHARS = 850
_PROTECTED_MEANING_WORDS = frozenset(
PROTECTED_MEANING_WORDS = _PROTECTED_MEANING_WORDS
_ISOLATED_HALLUCINATION_RE = re.compile(
⋮----
terms: list[str] = []
seen: set[str] = set()
⋮----
def add_term(value: str) -> None
⋮----
cleaned = " ".join(value.split())
⋮----
key = cleaned.casefold()
⋮----
"""Build a concise prompt only from explicit episode vocabulary."""
⋮----
terms = _dedupe_terms(glossary, topic)
⋮----
prefix = _PROMPT_PREFIXES.get(
text = f"{prefix} {', '.join(terms)}"
⋮----
text = text[:max_chars].rstrip(" ,;:")
⋮----
"""Bias the decoder with vocabulary without contaminating its text."""
⋮----
text = ", ".join(terms)
⋮----
_FILLER_TOKENS = frozenset(
_EMPHATIC_ECHO_STOPLIST = frozenset(
_STOPWORDS = frozenset(
_CONTRAST_NEGATORS = frozenset({"nao", "nunca", "jamais"})
_PT_GRAMMAR_WORDS = frozenset(
_ORDINALS = frozenset(
⋮----
def detect_cuda_available() -> bool
⋮----
_MODEL_CACHE: dict[tuple[str, str, str], Any] = {}
_MODEL_LOCK = threading.Lock()
_HF_PIPELINE_CACHE: dict[tuple[str, str], Any] = {}
⋮----
def unload_asr_models() -> None
⋮----
_HF_PIPELINE_CACHE = {}
⋮----
key = (model_size, device, compute_type)
⋮----
model = _MODEL_CACHE.get(key)
⋮----
model = _load_model(
⋮----
class _HfWhisperAdapter
⋮----
def __init__(self, pipe: Any) -> None
⋮----
def transcribe(self, audio: np.ndarray, **kwargs: Any)
⋮----
language = kwargs.get("language")
generate_kwargs: dict[str, object] = {}
⋮----
result = self._pipe(
⋮----
result = result[0]
chunks = result.get("chunks") or [
segments = [
info = SimpleNamespace(
⋮----
local_path = Path(model_size).expanduser()
⋮----
model_id = (
key = (model_id, device)
⋮----
cached = _HF_PIPELINE_CACHE.get(key)
⋮----
selected_device = 0 if device == "cuda" else -1
pipe = pipeline(
adapter = _HfWhisperAdapter(pipe)
⋮----
def _common_prefix(left: list[str], right: list[str]) -> int
⋮----
count = 0
⋮----
def _impossible_speech_rate(token_count: int, duration_sec: float) -> bool
⋮----
hotword_tokens = {
⋮----
text_tokens = [
⋮----
matched = sum(token in hotword_tokens for token in text_tokens)
⋮----
def _restart_token_matches(left: str, right: str) -> bool
⋮----
left_tail = list(left_tokens[-8:])
right_head = list(right_tokens[:6])
right_content = [
⋮----
base = len(left_tokens) - len(left_tail)
⋮----
left_content = [
⋮----
matched = 0
limit = min(len(left_content), len(right_content))
⋮----
left_start = max(0, len(left_tokens) - 8)
⋮----
max_length = min(
⋮----
has_content = any(
⋮----
right_start = start + left_length
⋮----
left_span = tokens[start:right_start]
right_span = tokens[right_start : right_start + 6]
⋮----
cursor = 0
⋮----
"""Find a repeated 3-6 token phrase without a punctuation boundary."""
⋮----
left = tokens[position : position + length]
⋮----
right_start = position + length + gap
⋮----
right = tokens[right_start : right_start + length]
⋮----
"""Repeated-marker list items with disjoint contents.

    Enumeration pairs such as "nao tem MP4, nao tem arquivo de
    audio" or "outra guarda xicara, outra guarda cha" share a
    2-4 token marker but list different things; they are rhetoric,
    not a restarted take.
    """
prefix_len = 0
⋮----
_markers = {"nao", "nunca", "sem", "outra", "outro", "nenhum", "nem"}
⋮----
def _content(tokens: Sequence[str]) -> set[str]
⋮----
left_content = _content(left_tokens[prefix_len:])
right_content = _content(right_tokens[prefix_len:])
⋮----
def _detect_internal_restart(text: str) -> bool
⋮----
"""Return True when a repeated phrase restarts after a pause marker."""
tokens = _normalize_tokens(text)
span = _find_unpunctuated_repeat_span(tokens)
⋮----
span_len = span[1] - span[0]
repeated = tokens[span[0] : span[1]]
following = tokens[span[1] : span[1] + span_len]
is_enumeration = _is_enumeration_pair(
⋮----
parts = [
⋮----
left_tokens = _normalize_tokens(left)
right_tokens = _normalize_tokens(right)
⋮----
minimum_gap = int(0.5 * SAMPLE_RATE)
previous_gap = (
next_gap = (
⋮----
min_gap = int(round(min_gap_sec * SAMPLE_RATE))
⋮----
def _supports_hotwords(model: Any) -> bool
⋮----
parameters = inspect.signature(model.transcribe).parameters
⋮----
def _fold_text(text: str) -> str
⋮----
normalized = unicodedata.normalize("NFKD", text.lower())
⋮----
def _normalize_tokens(text: str) -> list[str]
⋮----
def _numbers_match(left: list[str], right: list[str]) -> bool
⋮----
def _ordinals_match(left: list[str], right: list[str]) -> bool
⋮----
ASR_SAMPLE_RATE = 16000
BATCH_MAX_TOTAL_SEC = 25.0
BATCH_MAX_SPEECH_SEC = BATCH_MAX_TOTAL_SEC
BATCH_SEPARATOR_SEC = 0.50
RESCUE_MIN_CLIP_SEC = 0.35
RESCUE_MIN_WORDS_PER_SEC = 0.80
RESCUE_PAD_SEC = 0.30
CLIP_MAP_TOLERANCE_SEC = 0.15
CLIP_MICRO_FADE_SEC = 0.003
ISOLATED_PAD_SEC = 0.25
ISOLATED_MAX_SLICE_SEC = 25.0
ISOLATED_HOTWORDS_MIN_SEC = 1.2
⋮----
@dataclass(frozen=True)
class ClipTranscriptionResult
⋮----
clips: list[AtomicClip]
language: str
language_probability: float
duration_sec: float
model_size: str
device: str
compute_type: str
device_used: str = ""
device_requested: str = ""
cuda_fallback_reason: str | None = None
batch_count: int = 0
editorial_counts: dict[str, int] = field(default_factory=dict)
⋮----
def _clip_tokens(text: str) -> list[str]
⋮----
text = str(getattr(raw_word, "word", "")).strip()
⋮----
start = float(getattr(raw_word, "start", 0.0) or 0.0)
end = float(getattr(raw_word, "end", start) or start)
relative_start = max(0.0, start - window_start_sec)
relative_end = max(relative_start, end - window_start_sec)
start_sample = clip.start_sample + seconds_to_samples(relative_start)
end_sample = clip.start_sample + seconds_to_samples(relative_end)
start_sample = max(
end_sample = max(
raw_probability = getattr(raw_word, "probability", None)
probability = (
⋮----
audio = np.asarray(audio_16k, dtype=np.float32)
pad_samples = int(round(RESCUE_PAD_SEC * ASR_SAMPLE_RATE))
⋮----
duration = (clip.end_sample - clip.start_sample) / SAMPLE_RATE
⋮----
start = max(
end = min(
⋮----
isolated = np.concatenate(
kwargs: dict[str, object] = {
⋮----
rescued: list[Word] = []
⋮----
compression = float(
⋮----
word = _map_word_to_clip(
⋮----
samples = np.asarray(audio[start:end], dtype=np.float32).copy()
fade = min(
⋮----
ramp = np.linspace(0.0, 1.0, fade, dtype=np.float32)
⋮----
"""Pack speech clips into <=25 s batches with synthetic silence."""
⋮----
separator = np.zeros(
batches: list[tuple[np.ndarray, list[tuple[int, float, float]]]] = []
parts: list[np.ndarray] = []
windows: list[tuple[int, float, float]] = []
current_sec = 0.0
⋮----
def flush() -> None
⋮----
parts = []
windows = []
⋮----
clip_audio = _pack_speech_clip(audio, clip)
⋮----
clip_sec = clip_audio.size / ASR_SAMPLE_RATE
⋮----
start_sec = current_sec
⋮----
ordered = sorted(clips, key=lambda item: item.start_sample)
previous_by_id = {
next_by_id = {
speech_peaks = [
median_speech_peak = (
⋮----
flags = list(dict.fromkeys(clip.flags))
text = clip.text.strip()
⋮----
previous = previous_by_id.get(clip.clip_id)
next_clip = next_by_id.get(clip.clip_id)
isolated = _is_isolated_clip(clip, previous, next_clip)
isolated_3s = _is_isolated_by_gap(
isolated_1s = _is_isolated_by_gap(
isolated_2s = _is_isolated_by_gap(
whisper_isolated = (
credit = bool(_CREDIT_RE.search(text))
numeric_only = bool(
espera_ai = bool(
e_ai_only = bool(
desculpa_only = bool(
beijo_only = bool(
cliche_limit = (
short_isolated = (
short_cliche = (
low_confidence_isolated = (
impossible_rate = _impossible_speech_rate(
hotwords_echo = _is_hotwords_echo(
_punct_only = bool(text) and all(
⋮----
flags = [flag for flag in flags if flag != "HALLUCINATION"]
⋮----
repeated = any(
⋮----
clip.flags = flags  # type: ignore[assignment]
⋮----
content_stop = _STOPWORDS
⋮----
ellipsis = text.endswith("...") or text.endswith("…")
terminal = bool(_TERMINAL_RE.search(text))
next_clip = next(
common = 0
⋮----
next_tokens = _normalize_tokens(next_clip.text)
content = {
next_content = {
common = len(content & next_content)
⋮----
flags = list(clip.flags)
⋮----
next_group = 0
⋮----
left = clips[left_index]
⋮----
left_tokens = _normalize_tokens(left.text)
⋮----
right = clips[right_index]
⋮----
right_tokens = _normalize_tokens(right.text)
⋮----
score = SequenceMatcher(
⋮----
prefix = _common_prefix(left_content, right_content)
⋮----
group = left.retake_group
⋮----
group = right.retake_group
⋮----
group = next_group
⋮----
flags = list(item.flags)
⋮----
item.flags = flags  # type: ignore[assignment]
⋮----
def _flag_counts(clips: Sequence[AtomicClip]) -> dict[str, int]
⋮----
counts: dict[str, int] = {}
⋮----
def _rms_db_10ms(audio: np.ndarray) -> np.ndarray
⋮----
frame = 160
⋮----
usable = (audio.size // frame) * frame
frames = audio[:usable].astype(np.float64).reshape(-1, frame)
rms = np.sqrt(np.mean(frames * frames, axis=1))
⋮----
max_samples = int(round(ISOLATED_MAX_SLICE_SEC * ASR_SAMPLE_RATE))
⋮----
rms = _rms_db_10ms(audio)
windows: list[tuple[int, int]] = []
cursor = start
⋮----
window_start_sec = (
window_end_sec = min(
valley = find_valley_midpoint(
split = int(round(valley.split_sec * ASR_SAMPLE_RATE))
split = max(cursor + 1, min(split, end - 1))
⋮----
cursor = split
⋮----
pad = int(round(ISOLATED_PAD_SEC * ASR_SAMPLE_RATE))
chunk = np.asarray(audio[start:end], dtype=np.float32)
⋮----
copies = [clip.model_copy(deep=True) for clip in clips]
words_by: dict[int, list[Word]] = {}
texts_by: dict[int, list[str]] = {}
no_speech_by: dict[int, float] = {}
first_info: Any | None = None
use_hotwords = bool(hotwords) and _supports_hotwords(model)
call_count = 0
⋮----
clip_start = (
windows = _isolated_windows(clip, audio)
⋮----
padded = _padded_clip_audio(audio, window_start, window_end)
⋮----
first_info = info
clip_offset_sec = (
window_start_sec = ISOLATED_PAD_SEC - clip_offset_sec
⋮----
seg_start = float(
seg_end = float(
⋮----
segment_words = list(
⋮----
no_speech = float(
mapped_any = False
⋮----
mapped_any = True
⋮----
text = str(
⋮----
clip_words = words_by.get(clip.clip_id, [])
segments_text = texts_by.get(clip.clip_id, [])
⋮----
counts = _flag_counts(copies)
info = first_info
⋮----
by_id = {clip.clip_id: clip for clip in copies}
⋮----
window_by_id = {
⋮----
seg_start = float(getattr(segment, "start", 0.0) or 0.0)
seg_end = float(getattr(segment, "end", seg_start) or seg_start)
⋮----
segment_words = list(getattr(segment, "words", None) or [])
⋮----
start = float(getattr(raw_word, "start", seg_start) or seg_start)
⋮----
clip_id = _clip_for_second(windows, (start + end) / 2.0)
⋮----
clip = by_id[clip_id]
window_start = window_by_id[clip_id][0]
⋮----
text = str(getattr(segment, "text", "")).strip()
clip_id = _clip_for_second(
⋮----
fallback = attempt("cpu", "int8")
⋮----
"""Sample real speech windows at five anchors without persisting ASR.

    Anchors sit at 10/30/50/70/90% of the speech clips; the total
    sampled audio stays under the legacy cap (90 s at the default
    30 s slice, hard ceiling of 100 s), so short videos keep every
    anchor while long ones stop adding slices once the cap is hit.
    """
⋮----
speech = [
⋮----
anchors = sorted(
max_slice_samples = int(round(max_slice_sec * ASR_SAMPLE_RATE))
max_total_samples = min(
⋮----
used_ids: set[int] = set()
total_samples = 0
⋮----
slice_parts: list[np.ndarray] = []
slice_samples = 0
index = anchor
⋮----
clip = speech[index]
⋮----
take = min(end - start, max_slice_samples - slice_samples)
⋮----
sample_audio = np.concatenate(parts)[:max_total_samples]
requested_device = (
compute_type = "float16" if requested_device == "cuda" else "int8"
⋮----
def attempt(device: str, selected_compute: str) -> str
⋮----
model = _build_clip_model(
⋮----
def _is_sentence_initial(text: str, start: int) -> bool
⋮----
prefix = text[:start].rstrip()
⋮----
_COMMON_VERBS_FOLDED = frozenset(
⋮----
_GLOSSARY_COMMON_FOLDED = frozenset(
_GLOSSARY_BLOCKED_FOLDED = frozenset(
_TRAILING_CONNECTOR_FOLDED = frozenset(
⋮----
"""Suggest glossary terms the transcript itself surfaced.

    Collects proper-name/acronym phrases (skipping lone sentence-initial
    capitals) plus frequent content words, excluding anything already
    in ``existing_glossary``. Proper phrases rank first, then content
    words by frequency; ordering is deterministic (count, first seen).
    """
⋮----
existing_keys = {
token_re = re.compile(r"[^\W_]+", re.UNICODE)
proper: dict[str, dict[str, Any]] = {}
content: dict[str, dict[str, Any]] = {}
sequence = 0
⋮----
entry = bucket.get(key)
⋮----
prepared: list[tuple[str, list[re.Match[str]]]] = []
lowercase_seen: set[str] = set()
⋮----
kind = clip.get("kind", "speech")
text = str(clip.get("text") or "")
⋮----
kind = getattr(clip, "kind", "speech")
text = getattr(clip, "text", "") or ""
⋮----
tokens = list(token_re.finditer(text))
⋮----
trimmed = list(run_matches)
⋮----
first = trimmed[0]
first_key_parts = _normalize_tokens(first.group())
first_key = first_key_parts[0] if first_key_parts else ""
⋮----
last_parts = _normalize_tokens(trimmed[-1].group())
⋮----
only_parts = _normalize_tokens(trimmed[0].group())
⋮----
acronym = (
qualifies = (
⋮----
surface = " ".join(match.group() for match in trimmed)
⋮----
key = " ".join(_normalize_tokens(surface))
⋮----
run: list[re.Match[str]] = []
⋮----
surface_token = match.group()
folded_parts = _normalize_tokens(surface_token)
is_connector = bool(folded_parts) and (
capitalized = (
⋮----
run = []
⋮----
surfaces: dict[str, str] = {}
⋮----
normalized = _normalize_tokens(match.group())
⋮----
surface = surfaces.get(token, token)
is_acronym = len(token) == 2 and surface.isupper()
⋮----
candidates: list[str] = []
seen_keys: set[str] = set()
⋮----
"""Transcribe only speech clips, one clip per call by default."""
⋮----
duration = audio.size / ASR_SAMPLE_RATE
speech_clips = [
batches = (
⋮----
hotwords = build_hotwords(glossary, topic)
⋮----
def attempt(device: str, selected_compute: str) -> ClipTranscriptionResult
⋮----
result = _transcribe_isolated_clips(
⋮----
result = _transcribe_batches(
```

## File: vf-cut/src/vf_cut/planner_gates.py
```python
"""Editorial gates, repetition detectors and drop warnings."""
⋮----
DROP_COVERAGE_WINDOW_SEC = 90.0
⋮----
_ORDINALS = frozenset(
⋮----
_PT_NUMBER_WORDS = {
⋮----
_PT_MONTHS = frozenset(
⋮----
def _clip_numbers_match(left: list[str], right: list[str]) -> bool
⋮----
def _clip_number_tokens(tokens: Sequence[str]) -> list[str]
⋮----
numbers: list[str] = []
⋮----
value = _PT_NUMBER_WORDS.get(token)
⋮----
def _clip_ordinals_match(left: list[str], right: list[str]) -> bool
⋮----
def _is_content_token(token: str) -> bool
⋮----
def _tokens_match(left: str, right: str) -> bool
⋮----
def _clip_content_tokens(tokens: Sequence[str]) -> list[str]
⋮----
def _ordered_match_count(small: Sequence[str], large: Sequence[str]) -> int
⋮----
max_window = max(len(small) * 2, len(small) + 2)
best = 0
⋮----
window = large[start : start + max_window]
small_index = 0
matched = 0
⋮----
best = max(best, matched)
⋮----
small_content = _clip_content_tokens(small_tokens)
large_content = _clip_content_tokens(large_tokens)
⋮----
matched = _ordered_match_count(small_content, large_content)
⋮----
best_length = 0
best_left = 0
best_right = 0
best_content = 0
⋮----
length = 0
content = 0
⋮----
best_length = length
best_left = left_index
best_right = right_index
best_content = content
⋮----
count = 0
⋮----
word_tokens = _normalize_tokens(word.text)
⋮----
residuals: list[ResidualRepetition] = []
⋮----
left_tokens = _clip_text_tokens(left.text)
⋮----
right = kept[right_index]
⋮----
right_tokens = _clip_text_tokens(right.text)
⋮----
matched_subsequence = False
⋮----
matched_subsequence = True
⋮----
left_content = [
⋮----
right_head = right_tokens[:12]
matched = sum(
ratio = matched / len(left_tokens)
⋮----
left_content = _clip_content_tokens(left_tokens)
⋮----
right_head = right_tokens[: len(left_tokens) + 3]
matched = _ordered_match_count(
⋮----
ratio = _containment_ratio(small_tokens, large_tokens)
⋮----
first_index = max(0, right_index - 8)
qualifying: list[tuple[int, float]] = []
⋮----
candidate = kept[index]
⋮----
candidate_tokens = _clip_text_tokens(candidate.text)
⋮----
ratio = _containment_ratio(candidate_tokens, right_tokens)
⋮----
group = kept[qualifying[0][0] : right_index]
⋮----
ids = [clip.clip_id for clip in group] + [right.clip_id]
similarity = sum(ratio for _, ratio in qualifying) / len(qualifying)
⋮----
left_window = list(left_tokens[-14:])
right_window = list(right_tokens[:24])
⋮----
right_content = [
matched_positions: list[int] = []
matched_tokens: set[str] = set()
⋮----
ordered_matches: list[tuple[int, int]] = []
right_cursor = 0
⋮----
right_cursor = right_position + 1
⋮----
matched_left = {item[0] for item in ordered_matches}
matched_right = {item[1] for item in ordered_matches}
phonetic_third = False
⋮----
phonetic_third = True
⋮----
first = min(item[0] for item in ordered_matches)
absolute = len(left_tokens) - len(left_window) + first
⋮----
total_content = len({token for _, token in left_content})
⋮----
first = min(matched_positions)
⋮----
right = kept[index + 1]
⋮----
right = kept[index + 2]
⋮----
left_tail = left_tokens[-14:]
right_head = right_tokens[:14]
edge_left_numbers = _clip_number_tokens(left_tokens[-6:])
edge_right_numbers = _clip_number_tokens(right_tokens[:6])
head_right_numbers = _clip_number_tokens(right_tokens[:24])
⋮----
edge_two_token = (
contiguous = (
content_match = _content_tail_head_match(
⋮----
full_left_numbers = set(
full_right_numbers = set(
⋮----
absolute_left_start = (
overlap_length = length
⋮----
action: dict[str, object] = {
⋮----
word_index = _word_index_for_token_index(
expected = (
⋮----
_pos = min(
word_index = int(left.words[_pos].index)
expected = left.words[_pos].text
⋮----
action = {"drop_clip_ids": [left.clip_id]}
⋮----
action = {
action = _ensure_trim_force(
⋮----
_ISOLATED_TRAILING_TOKENS = frozenset(
⋮----
_CONTINUATION_STARTS = frozenset(
⋮----
_FINAL_PARTICLES = frozenset(
⋮----
_LEADING_ARTICLES = frozenset(
⋮----
_ANAPHORIC_STARTS = frozenset(
⋮----
_DISCOURSE_ECHO_TAGS = frozenset(
⋮----
_DANGLING_CONNECTORS = frozenset(
⋮----
_DANGLING_BLOCKERS = frozenset(
_ABORT_CONTINUATION_JOINERS = _TRAILING_PREPOSITIONS | frozenset(
_TRAILING_ELLIPSIS_JOINERS = _TRAILING_PREPOSITIONS | frozenset(
⋮----
_VALID_PT_TRAILING_SHORT = frozenset(
⋮----
_SPONSOR_KEYWORDS = (
⋮----
def _accent_token(text: str) -> str
⋮----
tokens = re.findall(r"[^\W_]+", text.casefold())
⋮----
left_values = _clip_text_tokens(left_token)
⋮----
left = left_values[0]
⋮----
right_values = _clip_text_tokens(candidate)
⋮----
right = right_values[0]
⋮----
word_index = _word_index_for_token_index(clip, token_index)
⋮----
expected = next(
⋮----
text = clip.text.strip()
ellipsis = text.endswith(("...", "…"))
tokens = _clip_text_tokens(text)
⋮----
next_clip = kept[index + 1] if index + 1 < len(kept) else None
next_tokens = (
next_gap_sec = (
comma_abort = False
⋮----
content = [
comma_abort = any(
dangling_article = False
⋮----
dropped = dropped_ids or set()
dangling_article = any(
trailing_preposition = bool(
trailing_conjunction = bool(
ellipsis_restart_index: int | None = None
⋮----
ellipsis_restart_index = len(tokens) - 2
⋮----
ellipsis_restart_index = len(tokens) - 1
⋮----
repeated_start = False
⋮----
tail = tokens[-2:]
repeated_start = len(tail) >= 1 and all(
protected_trailing_short = (
truncated = len(tokens) <= 5 or (
⋮----
target_index = len(clip.words) - 1
⋮----
action = {"drop_clip_ids": [clip.clip_id]}
⋮----
action = _with_prefer_trim_tail(
⋮----
action = _trim_end_action_for_token(
⋮----
content = _clip_content_tokens(tokens)
⋮----
ids = [clip.clip_id]
⋮----
action: dict[str, object] = (
⋮----
def _ends_with_isolated_token(text: str) -> bool
⋮----
stripped = text.strip()
⋮----
maximum = min(3, len(left_tokens), len(right_tokens))
⋮----
window_start = max(0, len(left_tokens) - 6)
⋮----
anchored = start + length >= len(left_tokens) - 1
full_prefix = start == 0 and length >= 2
⋮----
first = _word_index_for_token_index(left, start)
last = _word_index_for_token_index(left, start + length - 1)
⋮----
start = clip.words[word_index - 1].end_sample
end = clip.words[word_index].start_sample
⋮----
start = clip.words[word_index].end_sample
end = clip.words[word_index + 1].start_sample
⋮----
margin = int(round(0.050 * SAMPLE_RATE))
window_start = max(0, start - margin)
window_end = end + margin
valley = find_valley_midpoint(
⋮----
left_contrast = _boundary_contrast_db(
right_contrast = _boundary_contrast_db(
⋮----
target = right.words[1]
⋮----
best = 0.0
⋮----
other_tokens = _clip_text_tokens(other.text)
⋮----
best = max(best, matched / len(content))
⋮----
window = int(round(window_sec * SAMPLE_RATE))
union_tokens: list[str] = []
⋮----
nearby = sorted(
⋮----
window_clips = nearby[index : index + span]
⋮----
tokens = [
⋮----
def _is_sponsor_text(text: str) -> bool
⋮----
normalized = " ".join(_normalize_tokens(text))
⋮----
warnings: list[DestructiveDropWarning] = []
ordered_kept = sorted(kept, key=lambda item: item.start_sample)
kept_by_id = {clip.clip_id for clip in ordered_kept}
⋮----
source = source_by_id.get(trim.clip_id)
⋮----
removed_words = source.words[: trim.trim_start_at_word_index]
⋮----
removed_tokens = [
removed_content = _clip_content_tokens(removed_tokens)
content_ok = len(removed_content) >= 2 or (
⋮----
previous: AtomicClip | None = None
⋮----
previous = candidate
⋮----
previous_tokens = _clip_text_tokens(previous.text)
containment = _containment_ratio(
matched = containment >= 0.55
⋮----
first_removed = removed_content[0]
last_previous = previous_tokens[-1]
matched = _tokens_match(
⋮----
kept = [
source_by_id = {
ordered = sorted(clips, key=lambda item: item.start_sample)
confirmed_drop = set(confirm_drop_ids)
eligible = {
inversion_eligible = {
⋮----
warned_ids: set[int] = set()
⋮----
groups: list[list[AtomicClip]] = []
current: list[AtomicClip] = []
⋮----
current = []
⋮----
coverage = _local_window_coverage(
⋮----
ids = [clip.clip_id for clip in group]
⋮----
clip_tokens = _clip_text_tokens(clip.text)
content = _clip_content_tokens(clip_tokens)
⋮----
inversion: tuple[float, AtomicClip] | None = None
⋮----
previous_content = _clip_content_tokens(previous_tokens)
⋮----
score = max(
⋮----
inversion = (score, previous)
⋮----
following_tokens = _clip_text_tokens(following.text)
⋮----
current_tokens = _clip_text_tokens(current.text)
current_content = [
⋮----
previous_kept: set[str] = set()
⋮----
previous_kept = set(_clip_text_tokens(other.text))
⋮----
following_set = set(following_tokens)
unseen = [
⋮----
tokens = _clip_text_tokens(clip.text)
⋮----
special = [
⋮----
nearby_tokens = {
exclusive = [
⋮----
clip_months = {
⋮----
coverage = _max_single_clip_coverage(
duration = (
⋮----
uncovered = len(content) - int(
⋮----
removed_words: list[Word] = []
⋮----
content = _clip_content_tokens(
⋮----
removed_text = " ".join(word.text for word in removed_words)
⋮----
removed_words = source.words[
⋮----
removed_text = " ".join(
⋮----
range_clips = source_clips or clips
⋮----
overlapping = [
⋮----
removed_words = [
⋮----
confirmed_groups: list[list[AtomicClip]] = []
current_confirmed: list[AtomicClip] = []
⋮----
current_confirmed = []
⋮----
text = " | ".join(clip.text for clip in group)
⋮----
warnings: list[BrokenContinuityWarning] = []
⋮----
dropped_between = [
⋮----
_current_tokens = set(_clip_text_tokens(current.text))
_dropped_all = [
⋮----
_covered = sum(
⋮----
previous_text = previous.text.strip()
previous_tokens = _clip_text_tokens(previous_text)
terminal = bool(re.search(r"[.!?…]\s*$", previous_text))
comma = bool(re.search(r",\s*$", previous_text))
dangling = bool(
dangling_article = bool(
tokens = _clip_text_tokens(current.text)
⋮----
starts_lower = current.text.lstrip()[:1].islower()
⋮----
starts_new = (
anaphoric = tokens[0] in _ANAPHORIC_STARTS
⋮----
continuation = (
⋮----
continuation = starts_lower or starts_new
⋮----
continuation = starts_lower
⋮----
continuation = starts_lower or anaphoric
⋮----
dropped_tokens = {
ordinal_dropped = bool(
anaphoric_start = (
note = (
⋮----
_RHETORICAL_PREFIX_TOKENS = frozenset(
⋮----
"""True for parallel rhetorical lists sharing a functional prefix."""
prefix_len = 0
⋮----
# Enumeration/anaphora with a repeated marker phrase (e.g.
# "nao tem MP4, nao tem arquivo de audio" or "outra guarda
# xicara, outra guarda cha"): complements are disjoint lists,
# never a retake -- even when the marker tokens are contentful.
def _enum_content(tokens: Sequence[str]) -> set[str]
⋮----
enum_left = _enum_content(left_tokens[prefix_len:])
enum_right = _enum_content(right_tokens[prefix_len:])
_enum_markers = {"nao", "nunca", "sem", "outra", "outro", "nenhum", "nem"}
⋮----
prefix = left_tokens[:prefix_len]
⋮----
# Tolerate one shared auxiliary verb right after the valid
# prefix (e.g. "voce nao vai conseguir ..."), as long as the
# main complements still diverge.
valid_len = 0
⋮----
# Keep prefix_len for content slicing: the tolerated shared
# auxiliary verb belongs to the prefix, not both contents.
left_content = set(
right_content = set(
⋮----
token_owners: list[int] = []
⋮----
offsets: list[tuple[int, list[str]]] = []
cursor = 0
⋮----
tokens = _clip_text_tokens(part)
⋮----
candidates: list[tuple[int, int]] = []
⋮----
left_tokens = offsets[index][1]
right_tokens = offsets[index + 1][1]
⋮----
span = _find_internal_restart_span(
⋮----
span = asr._find_unpunctuated_repeat_span(
⋮----
all_tokens = _clip_text_tokens(clip.text)
⋮----
span_len = span_end - span_start
is_enumeration = _is_rhetorical_parallelism(
⋮----
start_word = token_owners[aborted_start_token]
end_word = token_owners[aborted_end_token]
⋮----
expected_start = clip.words[start_word].text
expected_end = clip.words[end_word].text
start_original = clip.words[start_word].index
end_original = clip.words[end_word].index
⋮----
snippet_left = " ".join(
snippet_right = " ".join(all_tokens[aborted_end_token:])
⋮----
upper = len(clip.words) if allow_end else len(clip.words) - 1
⋮----
"""True when the trim point sits mid-phrase, not on a dangling tail.

    A dependent preposition in the last two words is a legitimate
    trailing trim (aborted takes, boundary echoes); one followed by
    two or more words is mid-phrase and trimming before it would
    truncate the sentence.
    """
⋮----
words = original.words
position = next(
⋮----
words = clip.words
position = resolved_index
⋮----
"""Positional index of a resolved trim index in its clip."""
value = int(resolved[0])
⋮----
"""Sync/drop suggested trim fields against original word indices.

    When ``original_clips_by_id`` is given (working clips already
    trimmed), indices are resolved by ``word.index`` on the original
    clip and ``expected_*_word`` is synced from that original word, so
    applying the suggestion on the untrimmed clip cannot mismatch.
    Without originals, legacy positional validation on the working
    clip applies. Invalid fields are removed; non-trim keys such as
    ``drop_clip_ids`` are kept.
    """
⋮----
validated: dict[str, object] = dict(action)
has_trim = any(
⋮----
raw_clip_id = validated.get("clip_id")
clip_id = (
clip = clips_by_id.get(clip_id) if clip_id is not None else None
⋮----
original = (
use_original = original is not None
⋮----
def resolve_trim(value: object) -> tuple[int, str] | None
⋮----
word = _word_by_original_index(original, value)
⋮----
positional = _valid_word_index(value, clip)
⋮----
resolved = resolve_trim(
⋮----
_pos = _positional_index(
_limit = (
⋮----
# Trimming before the first word keeps nothing: drop the clip.
⋮----
drops = validated.get("drop_clip_ids")
drop_list = list(drops) if isinstance(drops, list) else []
⋮----
# Cutting right before a dependent preposition mid-phrase
# would leave a truncated phrase ("Você teria coragem");
# drop the trim. Trailing-preposition tails (aborted
# takes, boundary echoes) are legitimate trims and stay.
⋮----
raw_ranges = validated.get("excise_ranges")
⋮----
ranges: list[dict[str, object]] = []
⋮----
raw_start = raw_range.get("start_word_index")
raw_end = raw_range.get("end_before_word_index")
⋮----
start_word = _word_by_original_index(
end_word = _word_by_original_index(original, raw_end)
⋮----
expected_end = (
cleaned = dict(raw_range)
⋮----
range_start = _valid_word_index(raw_start, clip)
range_end = _valid_word_index(
⋮----
end_check = (
⋮----
int(item["start_word_index"]),  # type: ignore[arg-type]
int(item["end_before_word_index"]),  # type: ignore[arg-type]
⋮----
non_overlapping: list[dict[str, object]] = []
last_end = -1
⋮----
range_start = int(cleaned["start_word_index"])  # type: ignore[arg-type]
⋮----
last_end = int(cleaned["end_before_word_index"])  # type: ignore[arg-type]
⋮----
still_has_trim = any(
⋮----
"""Flag trim suggestions that would drop unique content words.

    If the words a trim would remove contain >= 2 content tokens
    absent from the neighboring kept clips, mark the action with
    ``may_trigger_destructive_drop`` (and, for start trims, the
    safer ``trim_previous_clip_end`` alternative) up front.
    """
⋮----
clip_id = action.get("clip_id")
⋮----
clip = clips_by_id.get(clip_id)
⋮----
start_index = action.get("trim_start_at_word_index")
end_index = action.get("trim_end_before_word_index")
⋮----
removed = [
is_start_trim = True
⋮----
is_start_trim = False
⋮----
removed_tokens = {
⋮----
neighbor_tokens: set[str] = set()
⋮----
action = dict(action)
⋮----
dropped_ids = {
⋮----
warnings: list[ReviewFlag] = []
⋮----
left = kept[left_index]
⋮----
score = SequenceMatcher(
snippet = f"{left.text} | {right.text}"
⋮----
clips_by_id = {clip.clip_id: clip for clip in clips}
unique: list[ResidualRepetition] = []
seen: set[tuple[str, tuple[int, ...]]] = set()
suggested_drops: set[int] = set()
⋮----
validated_action = _validate_suggested_action(
validated_action = _annotate_destructive_trim(
⋮----
residual = residual.model_copy(
_action = validated_action or {}
_drops = {
_trim_clip = _action.get("clip_id")
⋮----
# Coherent resolution: keep the residual, but its
# action becomes the already-suggested drop.
validated_action = {
⋮----
_action = validated_action
_drops = {_trim_clip}
⋮----
# Prefer the drop (earlier/smaller take): convert any
# trim already kept for a dropped clip into the drop.
converted: list[ResidualRepetition] = []
⋮----
_item_action = item.suggested_action or {}
_item_clip = _item_action.get("clip_id")
⋮----
item = item.model_copy(
⋮----
unique = converted
⋮----
key = (residual.kind, tuple(residual.sentence_ids))
⋮----
flags: list[ReviewFlag] = []
⋮----
strong_terminal = bool(
raw_left = re.findall(r"[^\W_]+", left.text.casefold())
raw_right = re.findall(r"[^\W_]+", right.text.casefold())
edge_match: int | None = None
exact_edge_match = False
⋮----
left_edge = raw_left[-1]
⋮----
edge_match = 0
exact_edge_match = True
⋮----
edge_match = 1
⋮----
edge_match = _phonetic_stumble(
⋮----
# A lone trailing "um" repeated at the next clip start is
# ordinary article flow, not a stutter echo. (Other
# 1-word echoes — "o", "de um", terminal cases — keep
# blocking as established by the legacy guards.)
⋮----
right_first = (
discourse_tag = (
⋮----
target_index = 2 if discourse_tag else 1
⋮----
target = right.words[target_index]
⋮----
right_action = (
⋮----
right_action = _ensure_trim_force(
⋮----
action = (
⋮----
target = right
target_tokens = list(right_tokens)
bridge: AtomicClip | None = None
⋮----
bridge = right
target = kept[index + 2]
target_tokens = [
ids = {left.clip_id, target.clip_id}
⋮----
stripped_left = left.text.strip()
terminal = bool(re.search(r"[.!?]\s*$", stripped_left))
ellipsis = stripped_left.endswith(("...", "…"))
right_offsets = (
⋮----
start = 0
⋮----
candidate_tokens = target_tokens[right_offset:]
⋮----
prefix_match = _content_prefix_match(
⋮----
matched = left_tokens[start : start + length]
has_content = any(_is_content_token(token) for token in matched)
exact_edge_echo = (
short_left = len(left_tokens) <= 2
isolated = _ends_with_isolated_token(left.text)
trailing_particle = (
single_punctuation = (
⋮----
word_index = _word_index_for_token_index(left, start)
```

## File: vf-core/src/vf_core/qa_sheet.py
```python
"""Visual QA contact sheets rendered from real Kdenlive frames."""
⋮----
"""Single XML parse returning (root, fps_num, fps_den, total_frames)."""
⋮----
root = ET.parse(project).getroot()
⋮----
profile = root.find("profile")
⋮----
fps_num = int(profile.get("frame_rate_num", "25"))
fps_den = int(profile.get("frame_rate_den", "1"))
⋮----
report = validate_kdenlive_file(project, parsed_root=root)
total_frames = int(report.get("total_frames") or 0)
⋮----
total_frames = 0
⋮----
count = min(count, total_frames)
⋮----
indices = {
⋮----
def _melt_env(melt: Path) -> dict[str, str]
⋮----
environment = os.environ.copy()
⋮----
command = [
⋮----
mkv_path = Path(raw) / "project.mkv"
⋮----
timestamp = frame / fps if fps > 0 else 0.0
ffmpeg = find_ffmpeg()
⋮----
"""Adaptive budget: ``timeout_sec <= 0`` scales with work size."""
count = max(1, int(frame_count))
⋮----
budget = float(timeout_sec)
⋮----
budget = max(120.0, 20.0 * count + max(0.0, total_sec) * 0.05)
⋮----
payload = json.loads(
⋮----
path = Path(raw).expanduser()
⋮----
candidates = [Path(base) / path for base in bases]
⋮----
def _format_cell_timestamp(timestamp_sec: float) -> str
⋮----
total = max(0.0, float(timestamp_sec))
minutes = int(total // 60)
seconds = total % 60
⋮----
def _ass_time_to_sec(value: str) -> float | None
⋮----
parts = value.strip().split(":")
⋮----
hours = int(parts[0])
minutes = int(parts[1])
seconds = float(parts[2])
⋮----
"""First ``Dialogue`` window per ASS style in ``ass_path``."""
⋮----
lines = ass_path.read_text(
⋮----
windows: dict[str, tuple[float, float]] = {}
⋮----
parts = line[len("Dialogue:"):].split(",", 3)
⋮----
style = parts[3].split(",", 1)[0].strip() or "Default"
start = _ass_time_to_sec(parts[1])
end = _ass_time_to_sec(parts[2])
⋮----
"""Sample frames at real broll/motion/camera_fx asset windows.

    Motion assets are guaranteed: every approved motion item is
    sampled once at ``start + min(1.8, max(0.3, span * 0.45))``
    (middle of its static readable state) before any other
    samples are distributed, up to a 24-frame cap. Caption styles
    present in the active ``.ass`` each get one sample (up to 6)
    right after motion, without dropping mandatory motion frames.
    """
⋮----
job_path = Path(job_state_path).expanduser().resolve()
⋮----
job = json.loads(job_path.read_text(encoding="utf-8-sig"))
raw_manifests = job.get("manifests") if isinstance(job, dict) else None
⋮----
project_root = resolve_project_root(job_path)
total_sec = total_frames / fps if fps > 0 and total_frames > 0 else 0.0
⋮----
def _to_frame(ts: float) -> int
⋮----
clamped = max(0.0, ts)
⋮----
clamped = min(clamped, total_sec)
frame = int(round(clamped * fps)) if fps > 0 else 0
⋮----
frame = max(0, min(frame, total_frames - 1))
⋮----
motion_by_frame: dict[int, str] = {}
other_by_frame: dict[int, str] = {}
ass_candidates: list[Path] = []
⋮----
span = end - start
inset = min(0.3, span * 0.1)
⋮----
manifest_path = _resolve_under(
⋮----
assets = payload.get("assets")
⋮----
kind = str(asset.get("kind") or "")
⋮----
raw_asset_path = str(asset.get("path") or "")
⋮----
candidate = _resolve_under(
⋮----
start = float(asset.get("start_sec", 0.0))
end = float(asset.get("end_sec", 0.0))
⋮----
asset_id = str(asset.get("asset_id") or "asset")
⋮----
stable_ts = start + min(
sample_stamps = [stable_ts]
⋮----
sample_stamps = [
⋮----
ts = min(max(ts, start), end)
⋮----
meta = payload.get("meta")
camera_fx = meta.get("v1_camera_fx") if isinstance(meta, dict) else None
⋮----
start = float(item.get("start_sec", 0.0))
end = float(item.get("end_sec", 0.0))
⋮----
effect = str(item.get("effect") or "camera_fx")
⋮----
caption_samples: list[tuple[int, str]] = []
ass_path = next(
⋮----
raw_kdenlive = str(job.get("kdenlive_path") or "")
⋮----
kdenlive_candidate = _resolve_under(
ass_fallbacks = [
⋮----
legendas_dir = project_root / "_dados" / "legendas"
⋮----
ts = (start + end) / 2.0
⋮----
motion_ordered = sorted(motion_by_frame.items())
other_ordered = sorted(other_by_frame.items())
⋮----
cap = max(0, int(max_frames))
effective_cap = max(cap, min(24, len(motion_ordered)))
⋮----
effective_cap = max(effective_cap, min(24, len(motion_ordered) + len(other_ordered)))
caption_chosen: list[tuple[int, str]] = []
⋮----
caption_chosen = sorted(caption_samples)[:6]
effective_cap = max(
⋮----
picked = motion_ordered
⋮----
picked = [picked[len(picked) // 2]]
⋮----
idxs = {
picked = [
⋮----
remaining = (
chosen_other: list[tuple[int, str]] = []
⋮----
chosen_other = other_ordered
⋮----
chosen_other = [other_ordered[len(other_ordered) // 2]]
⋮----
chosen_other = [
⋮----
"""Extract real frames via melt and build a contact-sheet grid."""
project = Path(kdenlive_path).expanduser().resolve()
output = Path(output_dir).expanduser()
melt = find_melt()
⋮----
fps = fps_num / fps_den if fps_den else 30.0
_profile_el = _root.find("profile")
_canvas_w = (
_canvas_h = (
_is_portrait = _canvas_h > _canvas_w > 0
labelled: list[tuple[int, str]]
⋮----
frame_indices = [
⋮----
labelled = [(frame, f"frame {frame}") for frame in frame_indices]
⋮----
labelled = _directed_samples(
⋮----
labelled = [
⋮----
target_frames = min(
_total_sec_now = total_frames / fps if fps > 0 else 0.0
_first_third_only = bool(
⋮----
_existing_frames = {frame for frame, _l in labelled}
⋮----
_ts = _frac * _total_sec_now
_frame = max(
⋮----
total_sec_now = total_frames / fps if fps > 0 else 0.0
existing = {frame for frame, _label in labelled}
needed = target_frames - len(labelled)
span_count = max(needed * 3, needed)
⋮----
fraction = (
ts = fraction * total_sec_now
frame = int(round(ts * fps))
⋮----
frame_indices = [frame for frame, _label in labelled]
⋮----
total_sec = total_frames / fps if fps > 0 else 0.0
⋮----
job_payload = _load_job_payload(job_state_path)
reports_dir = (
extracted: list[tuple[int, Path, str]] = []
deadline = time.monotonic() + budget_sec
cancel_event = threading.Event()
⋮----
dest_png = frames_dir / f"frame{position:03d}.png"
⋮----
ok = _extract_frame_png(
⋮----
ok = _fallback_frame_via_mkv(
⋮----
kind = "timeout" if exc.code == "melt_timeout" else "error"
⋮----
retained = frames_dir / f"keep{position:03d}.png"
⋮----
return position, frame, label, "ok", retained  # type: ignore[return-value]
⋮----
frames_dir = Path(raw)
workers = max(1, min(3, len(labelled)))
results: dict[int, tuple[int, Path, str, str, Any]] = {}
⋮----
outcome = _extract_one(
⋮----
futures = {
⋮----
outcome = future.result()
⋮----
outcome = results.get(position)
⋮----
message = (
⋮----
sheet_path = _build_contact_sheet(
⋮----
report_path = _write_qa_report(
⋮----
cell_width = 480
⋮----
scale = cell_width / max(1, first_w)
cell_height = max(1, int(round(first_h * scale)))
columns = max(1, int(math.ceil(math.sqrt(len(extracted)))))
rows = int(math.ceil(len(extracted) / columns))
sheet = Image.new(
draw = ImageDraw.Draw(sheet)
⋮----
column = position % columns
row = position // columns
x0 = column * cell_width
y0 = row * (cell_height + 28)
⋮----
cell = image.convert("RGB").resize(
⋮----
sheet_path = output_dir / "qa_contact_sheet.png"
⋮----
safe_labels = list(labels or [])
rows = "".join(
document = (
report_path = output_dir / "qa_report.html"
⋮----
def _laplacian_variance(gray: Any) -> float
⋮----
"""Sharpness score without OpenCV (pure numpy Laplacian)."""
⋮----
arr = _np.asarray(gray, dtype=_np.float64)
⋮----
lap = (
⋮----
@lru_cache(maxsize=1)
def _load_face_cascade() -> Any | None
⋮----
"""Haar face cascade loaded once (None without OpenCV)."""
⋮----
import cv2 as _cv2  # noqa: PLC0415 - optional accel
⋮----
cascade = _cv2.CascadeClassifier(
⋮----
def _thumbnail_score(image: Image.Image) -> float
⋮----
gray = image.convert("L")
sharpness = _laplacian_variance(_np.asarray(gray))
mean = float(_np.asarray(gray, dtype=_np.float64).mean())
# Balanced exposure: full credit inside [40, 215], linear decay.
⋮----
exposure = 1.0
⋮----
exposure = max(0.0, mean / 40.0)
⋮----
exposure = max(0.0, (255.0 - mean) / 40.0)
score = float(_np.log1p(sharpness)) * (0.35 + 0.65 * exposure)
⋮----
cascade = _load_face_cascade()
⋮----
faces = cascade.detectMultiScale(
⋮----
except Exception:  # noqa: BLE001 - face term is optional
⋮----
def _cover_1920x1080(image: Image.Image) -> Image.Image
⋮----
target_ratio = 16.0 / 9.0
⋮----
ratio = width / max(1, height)
⋮----
new_width = int(height * target_ratio)
left = (width - new_width) // 2
cropped = image.crop(
⋮----
new_height = int(width / target_ratio)
top = (height - new_height) // 2
cropped = image.crop((0, top, width, top + new_height))
⋮----
"""Extract scored 1920x1080 thumbnail candidates from a video.

    Samples candidate frames (skipping B-roll/motion/screen windows
    from the job bus when available), scores sharpness + balanced
    exposure (+ frontal face when OpenCV exists), and writes the
    top ``count`` PNGs plus a contact sheet. Never writes MP4.
    """
source = Path(video_or_kdenlive_path).expanduser().resolve()
⋮----
count = max(1, int(count))
⋮----
probe = probe_media(source)
⋮----
duration = float(probe.duration_sec)
⋮----
blocked: list[tuple[float, float]] = []
⋮----
occupancy = load_timeline_occupancy(
blocked = occupancy.intervals(
⋮----
tracks=("V2", "V3", "screen_recording")  # type: ignore[arg-type]
⋮----
except Exception:  # noqa: BLE001 - blocking is best-effort
blocked = []
sample_total = min(count * 4, max(count, int(duration)))
⋮----
sample_total = count
stamps: list[float] = []
⋮----
at = duration * (index + 0.5) / sample_total
⋮----
stamps = [
thumbs_dir = (
⋮----
scored: list[tuple[float, float, Path]] = []
⋮----
raw_dir = Path(raw)
⋮----
probe_png = raw_dir / f"cand{index:03d}.png"
⋮----
score = _thumbnail_score(image)
⋮----
winners: list[tuple[float, Path]] = []
⋮----
written: list[Path] = []
⋮----
dest = thumbs_dir / f"thumb_{position:02d}.png"
⋮----
converted = _cover_1920x1080(
⋮----
sheet = _write_thumbnail_sheet(written, thumbs_dir)
⋮----
cols = 2
⋮----
rows = math.ceil(len(thumbs) / cols)
⋮----
resized = image.convert("RGB").resize(
⋮----
x = (index % cols) * cell_w
y = (index // cols) * cell_h
⋮----
dest = thumbs_dir / "thumbnails_sheet.png"
⋮----
"""Kdenlive variant: grab melt frames, then score like video."""
⋮----
frames = _sample_frame_indices(
⋮----
free_frames = [
⋮----
frames = free_frames
⋮----
scored: list[tuple[float, int, Path]] = []
⋮----
picked = scored[: max(1, int(count))]
```

## File: vf-core/src/vf_core/validator.py
```python
"""Final-project validation and attribution (CREDITS) generation.

Offline, read-only checks over a compiled ``.kdenlive`` plus its
JobState/manifests: structure (via ``validate_kdenlive_file``), zero
user filters carrying ``internal_added="237"``, every referenced file
present on disk, zero stray ``.mp4`` (mode ``2b``), the A1 loudness
summary from the audio manifest, and complete creator/license
attributions collected from the stage manifests.
"""
⋮----
USER_FILTER_SERVICES = {
⋮----
_MEDIA_EXTENSIONS = {
⋮----
def _resolve(raw: str, bases: list[Path]) -> Path
⋮----
path = Path(raw).expanduser()
⋮----
candidates = [Path(base) / path for base in bases]
⋮----
def _property_text(parent: ET.Element, name: str) -> str
⋮----
prop = parent.find(f"property[@name='{name}']")
⋮----
def _count_bad_user_filters(root: ET.Element | None) -> int
⋮----
count = 0
⋮----
service = _property_text(element, "mlt_service")
⋮----
# Disabled auto-generated filters (e.g. the default volume
# placeholder on every audio chain) legitimately carry
# internal_added in native Kdenlive XML; only enabled,
# user-editable filters must not.
⋮----
def _looks_like_file(raw: str) -> bool
⋮----
suffix = Path(raw).suffix.lower()
⋮----
def _resource_local_path(raw: str, base_dir: Path) -> Path | None
⋮----
parsed = urlparse(raw)
local = unquote(parsed.path)
⋮----
local = f"//{parsed.netloc}{local}"
⋮----
seen: dict[str, Path] = {}
⋮----
raw = (element.text or "").strip()
⋮----
local = _resource_local_path(raw, kdenlive_dir)
⋮----
local = _resource_local_path(subtitle_file.strip(), kdenlive_dir)
⋮----
def _load_json_object(path: Path) -> dict[str, Any]
⋮----
payload = json.loads(path.read_text(encoding="utf-8-sig"))
⋮----
def _float_or_none(value: Any) -> float | None
⋮----
number = float(value)
⋮----
def _bool_or_none(value: Any) -> bool | None
⋮----
references: list[tuple[str, list[Path]]] = []
assets = manifest.get("assets")
⋮----
raw = asset.get("path")
⋮----
meta = manifest.get("meta")
⋮----
raw_wav = meta.get("dialogue_wav_path")
⋮----
empty: dict[str, Any] = {
⋮----
merged: dict[str, Any] = dict(manifest)
⋮----
def _license_requires_attribution(label: str) -> bool
⋮----
normalized = " ".join(str(label or "").upper().split()).replace(
⋮----
"""Index broll/audio catalogs by resolved path and by basename."""
catalogs: dict[str, dict[str, Any]] = {}
seen_dirs: set[str] = set()
⋮----
catalog_dirs = [
⋮----
dir_key = str(Path(catalog_dir).expanduser())
⋮----
path = catalog_dir / name
⋮----
payload = _load_json_object(path.resolve())
⋮----
local = str(entry.get("local_path") or "")
⋮----
resolved = os.path.normcase(
⋮----
hit = catalogs.get(resolved)
⋮----
attributions: list[dict[str, str]] = []
incomplete: list[str] = []
⋮----
entry = {
⋮----
catalog_entry = _catalog_lookup(
⋮----
generated_exempt = (
provider_exempt = entry["provider"].strip().casefold() in {
unknown_license = entry["license"].strip().casefold() in {
⋮----
def _md_cell(value: str) -> str
⋮----
lines = [
⋮----
seen_credits: set[tuple[str, str, str]] = set()
⋮----
resolved_key = (
credit_key = (
⋮----
filename = Path(entry["path"]).name or entry["path"]
source = entry["source_url"]
source_cell = (
⋮----
def _xml_filter_property(element: ET.Element, name: str) -> str
⋮----
def _rect_values(rect_text: str) -> tuple[float, float, float, float] | None
⋮----
first = rect_text.split(";")[0]
values = first.split("=", 1)[-1].split()
⋮----
def _v1_entries(root: ET.Element) -> list[ET.Element]
⋮----
"""Entries of the first (V1) video tractor, as before."""
playlists_by_id = {
v1_playlists: list[ET.Element] = []
⋮----
track_elems = tractor.findall("track")
⋮----
v1_playlists = [
⋮----
entries: list[ET.Element] = []
⋮----
entries = root.findall(".//playlist/entry")
⋮----
def _producer_resources(root: ET.Element) -> dict[str, str]
⋮----
resources: dict[str, str] = {}
⋮----
element_id = element.get("id") or ""
⋮----
"""Return ``(letterbox_detected, double_crop_detected)``.

    Portrait projects only, V1 clips only. Letterbox: a
    landscape V1 clip with ``avfilter.crop`` but no full-height
    cover qtblend wide enough (``rect_w >= canvas_h * src_w /
    src_h * 0.90``) -- partial-height cover rects (legitimate
    split-screen presenter) never trigger it. Double crop:
    ``>= 2`` simultaneous qtblends or ``rect_w > 4 * canvas_w``.
    """
⋮----
profile = root.find("profile")
⋮----
canvas_w = int(profile.get("width") or 0)
canvas_h = int(profile.get("height") or 0)
⋮----
dims_by_key = dict(asset_dims or {})
resources = _producer_resources(root)
probed: dict[str, tuple[int, int] | None] = {}
⋮----
def _dims_for(entry: ET.Element) -> tuple[int, int] | None
⋮----
producer_id = entry.get("producer") or ""
raw = resources.get(producer_id, "")
⋮----
local = _resource_local_path(
⋮----
key = os.path.normcase(str(local.resolve()))
⋮----
name_key = f"name:{os.path.normcase(local.name)}"
⋮----
probe = probe_media(local)
⋮----
except Exception:  # noqa: BLE001 - dims are best-effort
⋮----
letterbox = False
double_crop = False
⋮----
has_crop = False
rects: list[tuple[float, float, float, float]] = []
⋮----
service = _xml_filter_property(item, "mlt_service")
⋮----
has_crop = True
⋮----
parsed = _rect_values(
⋮----
double_crop = True
⋮----
dims = _dims_for(entry)
⋮----
required_w = canvas_h * dims[0] / dims[1] * 0.90
full_height_rects = [
⋮----
letterbox = True
⋮----
def _short_double_crop_detected(root: ET.Element | None) -> bool
⋮----
"""True when a portrait V1 clip stacks multiple cover transforms."""
⋮----
raw = str(job.get("base_timeline_path") or "")
⋮----
base_path = _resolve(raw, bases)
⋮----
payload = _load_json_object(base_path)
⋮----
dims: dict[str, tuple[int, int]] = {}
⋮----
asset_path = str(asset.get("path") or "")
⋮----
width = int(asset.get("width") or 0)
height = int(asset.get("height") or 0)
⋮----
resolved = _resolve(asset_path, [base_path.parent, *bases])
⋮----
"""Return (broll coverage %, uncovered-gap count) for hide_v1 jobs."""
intervals: list[tuple[float, float]] = []
max_end = 0.0
⋮----
assets = payload.get("assets")
⋮----
start = float(asset.get("start_sec") or 0.0)
end = float(asset.get("end_sec") or 0.0)
⋮----
max_end = max(max_end, end)
span = max_end
base_raw = str(job.get("base_timeline_path") or "")
⋮----
base_path = _resolve(
⋮----
base_payload = _load_json_object(base_path)
span = max(
⋮----
merged: list[tuple[float, float]] = []
⋮----
start = max(0.0, start)
end = min(span, end)
⋮----
covered = sum(end - start for start, end in merged)
gaps = 0
cursor = 0.0
⋮----
cursor = max(cursor, end)
⋮----
"""Editorial sanity checks over motion/broll manifests.

    Verifies real alpha on motion WebMs, duplicated B-roll
    sources, 45 s window coverage (video/image) and V3/V4
    graphic overlaps.
    """
motion_missing_alpha: list[str] = []
source_counts: dict[str, int] = {}
broll_source_keys: set[str] = set()
motion_source_keys: set[str] = set()
broll_assets: list[dict[str, Any]] = []
v3_assets: list[tuple[str, float, float]] = []
v4_assets: list[tuple[str, float, float]] = []
⋮----
asset_id = str(asset.get("asset_id") or "")
raw_path = str(asset.get("path") or "")
⋮----
_resolved_motion = _resolve(
⋮----
resolved = _resolve(
⋮----
z_hint = int(asset.get("z_hint", 20))
⋮----
z_hint = 20
⋮----
key = os.path.normcase(str(resolved.resolve()))
⋮----
windows_total = int(math.ceil(max_end / 45.0)) if max_end > 0 else 0
windows_with_video = 0
windows_with_image = 0
⋮----
win_start = window_index * 45.0
win_end = win_start + 45.0
kinds = {
⋮----
overlaps: list[dict[str, Any]] = []
⋮----
overlap_start = max(v3_start, v4_start)
overlap_end = min(v3_end, v4_end)
⋮----
"""Validate a final cumulative project and (optionally) write reports.

    Never raises for validation failures: every failed check is
    reported in the returned dict with ``ok=False`` plus ``errors``.
    """
kdenlive = Path(kdenlive_path).expanduser().resolve()
job_path = Path(job_state_path).expanduser().resolve()
out_dir = (
errors: list[str] = []
warnings: list[str] = []
⋮----
job: dict[str, Any] = {}
job_ok = True
⋮----
job = _load_json_object(job_path)
⋮----
job_ok = False
⋮----
project_root = resolve_project_root(job_path)
⋮----
root: ET.Element | None = None
⋮----
root = ET.parse(kdenlive).getroot()
⋮----
root = None
⋮----
kdenlive_report: dict[str, Any] | None = None
kdenlive_ok = True
⋮----
kdenlive_report = validate_kdenlive_file(
⋮----
kdenlive_ok = False
⋮----
bad_filters = _count_bad_user_filters(root)
internal_added_ok = bad_filters == 0
⋮----
subtitle_file = ""
⋮----
subtitle_file = str(kdenlive_report.get("subtitle_file") or "")
⋮----
missing: list[str] = []
checked = 0
⋮----
manifests: list[tuple[str, Path, dict[str, Any]]] = []
raw_manifests = job.get("manifests")
manifest_map: dict[str, str] = (
audio_manifest_declared = "audio" in manifest_map
referenced_mp4: set[Path] = set()
motion_mp4_names: set[str] = set()
⋮----
manifest_path = _resolve(
⋮----
payload = _load_json_object(manifest_path)
⋮----
_raw = str(_asset.get("path") or "")
⋮----
files_ok = not missing
⋮----
source_video = str(job.get("source_video") or "")
source_resolved = (
mp4_files: list[str] = []
⋮----
rel_parts = candidate.relative_to(out_dir).parts
⋮----
rel_parts = ()
⋮----
mp4_ok = not require_zero_mp4 or not mp4_files
⋮----
audio_check = "missing"
⋮----
catalogs = _load_catalogs(
⋮----
video_track_roles: dict[str, str] = {}
⋮----
_z_by_band: dict[str, bool] = {}
⋮----
_assets = _payload.get("assets")
⋮----
_z = int(_asset.get("z_hint", 10))
⋮----
editorial_checks = _editorial_checks(
⋮----
_hide_v1_job = bool(job.get("hide_v1")) if isinstance(job, dict) else False
⋮----
_dark_blocked = bool(
⋮----
ok = bool(
⋮----
report_path: Path | None = None
credits_path: Path | None = None
⋮----
reports_dir = (
report_path = reports_dir / "final_validation_report.json"
credits_path = reports_dir / "CREDITS.md"
⋮----
result: dict[str, Any] = {
```

## File: vf-core/src/vf_core/workspace.py
```python
"""Project workspace helpers: search cache, dashboard and cache cleanup."""
⋮----
"""Write text atomically via a UUID temp file + ``os.replace``."""
target = Path(path)
⋮----
temporary = target.with_name(
delays = (0.02, 0.05, 0.10, 0.20, 0.40)
⋮----
_write_text_atomic = write_text_atomic
⋮----
"""Explicit arg > ``VF_STUDIO_CACHE_DIR`` > ``output/cache``."""
⋮----
env_value = os.environ.get("VF_STUDIO_CACHE_DIR", "").strip()
⋮----
"""Project root for a job file, project path or ``JobState``.

    Walks up from ``source`` to the parent of any ``_dados/``
    ancestor (layout-v2 paths such as ``_dados/state/<job>.json``
    or ``_dados/legendas/<stem>.ass``); legacy root-level files
    resolve to their own parent directory, and a directory resolves
    to itself.
    """
⋮----
path = Path(source).expanduser().resolve()
⋮----
"""True when the project uses the clean ``_dados/`` layout.

    A ``layout_version >= 2`` job always qualifies; otherwise the
    presence of ``_dados/`` under the resolved project root (or
    directly under ``output_dir``) decides. Layout-v1 projects
    without ``_dados/`` keep root-level behavior.
    """
⋮----
version: Any = None
⋮----
version = job.get("layout_version")
⋮----
version = getattr(job, "layout_version", None)
⋮----
root = Path(output_dir).expanduser()
⋮----
_JOB_PATH_FIELDS = (
⋮----
def _absolutize_job_paths(job: JobState, job_path: Path) -> JobState
⋮----
"""Resolve every path field of ``job`` against the project bases."""
bases = [resolve_project_root(job_path), job_path.parent]
⋮----
def _abs(raw: str) -> str
⋮----
candidate = Path(raw).expanduser()
⋮----
updates: dict[str, Any] = {}
⋮----
raw_value = str(getattr(job, field) or "")
resolved_value = _abs(raw_value)
⋮----
manifests = {
⋮----
"""Return the job state for ``output_dir`` without root copies.

    When the job already belongs to ``output_dir`` it is returned
    in place (never copied to a second ``job_state.json`` at the
    root). Otherwise it is copied into the `_dados/` state dir
    (layout-v2 projects) or the output root (legacy), with every
    path field absolutized against the source project.
    """
source_path = Path(job_path).expanduser().resolve()
output = Path(output_dir).expanduser().resolve()
⋮----
job = read_json_model(source_path, JobState)
updated = _absolutize_job_paths(job, source_path)
⋮----
dest_dir = ensure_project_layout(output).state_dir
⋮----
dest_dir = output
dest = dest_dir / source_path.name
⋮----
def _strip_final_suffix_local(stem: str) -> str
⋮----
result = str(stem)
⋮----
result = result[: -len("_final")]
⋮----
"""Return ``(final_path, stage_path)`` for a cumulative compile.

    Preserves an existing ``job.kdenlive_path`` basename (e.g.
    ``short_01.kdenlive``) inside ``output_dir`` when no explicit
    ``project_name`` is given; otherwise derives the canonical
    ``<stem>_final.kdenlive`` name. The stage snapshot goes to
    ``_dados/intermediarios/stages/`` for `_dados/` projects
    (or ``stages/`` legacy); without ``stage`` it equals final.
    """
⋮----
stem = _strip_final_suffix_local(project_name)
final_path = output / f"{stem}_final.kdenlive"
⋮----
final_path = output / Path(job.kdenlive_path).name
stem = _strip_final_suffix_local(final_path.name.removesuffix(".kdenlive"))
⋮----
stem = str(job.job_id)
final_path = output / f"{stem}.kdenlive"
⋮----
stem = Path(job.project_dir).name
⋮----
stem_source = (
stem = _strip_final_suffix_local(stem_source)
⋮----
stage_path = (
⋮----
stage_path = output / "stages" / f"{stem}_{stage}.kdenlive"
⋮----
class SearchCache
⋮----
"""Tiny JSON cache with per-entry TTL (default 24 h)."""
⋮----
def _load(self) -> dict[str, Any]
⋮----
stat = self.cache_path.stat()
⋮----
snapshot_key = (stat.st_mtime_ns, stat.st_size)
⋮----
payload = json.loads(
⋮----
payload = {}
⋮----
entries = self._load_locked().get("entries")
⋮----
entry = entries.get(f"{namespace}:{key}")
⋮----
saved_at = float(entry.get("saved_at", 0.0))
⋮----
items = entry.get("items")
⋮----
# Always re-read from disk so entries written by another
# instance/process sharing this cache file are preserved.
payload = self._load_locked(force_reload=True)
entries = payload.get("entries")
⋮----
entries = {}
now = time.time()
pruned: dict[str, Any] = {}
⋮----
def _relative_link(output_dir: Path, path: Path) -> str
⋮----
def _chapter_title(text: str) -> str
⋮----
"""Chapter title cut at a word boundary (<= 60 chars).

    Never ends mid-word or on a dangling connector/preposition.
    """
normalized = " ".join(str(text or "").split())
⋮----
cut = normalized[:60]
boundary = cut.rfind(" ")
⋮----
cut = cut[:boundary]
cut = cut.rstrip(",;:")
dangling = {
⋮----
last = cut.rsplit(" ", 1)[-1].casefold().strip(",;:.")
⋮----
cut = cut.rsplit(" ", 1)[0].rstrip(",;:")
⋮----
"""(timestamp, title) chapters spaced from the edited transcript."""
transcript_path: Path | None = None
duration = 0.0
⋮----
job_payload = json.loads(
⋮----
job_payload = {}
raw = (
⋮----
candidate = Path(job_state_path).parent / candidate
⋮----
transcript_path = candidate
⋮----
transcript = json.loads(
⋮----
transcript = {}
⋮----
duration = float(transcript.get("edited_duration_sec") or 0.0)
⋮----
sentences = transcript.get("sentences")
⋮----
chapters: list[tuple[str, str]] = [
last_chapter_at = 0.0
spacing = max(60.0, duration / 8.0)
⋮----
start = float(sentence.get("edited_start_sec") or 0.0)
⋮----
text = str(sentence.get("text") or "").strip()
title = _chapter_title(text)
⋮----
last_chapter_at = start
⋮----
"""Write ``YOUTUBE_UPLOAD.md`` (chapters + credits + summary)."""
output = Path(output_dir).expanduser()
⋮----
lines = ["# Upload — YouTube", ""]
⋮----
credits_candidates = [
credits_path = next(
⋮----
credits = credits_path.read_text(
⋮----
target = output / "YOUTUBE_UPLOAD.md"
⋮----
"""Write an offline ``dashboard.html`` linking the project artifacts."""
⋮----
job_info: dict[str, Any] = {}
⋮----
job_info = payload
⋮----
job_info = {}
⋮----
def links_for(patterns: list[str]) -> list[Path]
⋮----
found: list[Path] = []
⋮----
seen: set[str] = set()
unique: list[Path] = []
⋮----
finals = links_for(["*_final.kdenlive"])
kdenlives = links_for(["*.kdenlive"])
ordered_kdenlives = finals + [
qa_sheets = links_for(
thumb_sheets = links_for(
qa_sheets = qa_sheets + [
reviews = links_for(
shorts_dirs = sorted(
⋮----
def link_list(paths: list[Path]) -> str
⋮----
items = []
⋮----
href = html.escape(
⋮----
def shorts_list() -> str
⋮----
clips = sorted(directory.glob("*.kdenlive"))
sheets = sorted(directory.glob("qa_contact_sheet.png"))
⋮----
label = html.escape(directory.name)
⋮----
label = f'<a href="{href}">{label}</a>'
suffix = ""
upload_md = directory / "SHORTS_UPLOAD.md"
⋮----
upload_href = html.escape(
suffix = (
⋮----
sheet_href = html.escape(
⋮----
def _first_existing(candidates: list[Path]) -> Path
⋮----
optional_files = [
optional_items = []
⋮----
href = html.escape(_relative_link(output, path), quote=True)
⋮----
source_video = html.escape(str(job_info.get("source_video") or "—"))
stages = html.escape(
document = f"""<!doctype html>
⋮----
_REFERENCE_KEYS = {
⋮----
resolved = Path(value.replace("\\", "/")).expanduser()
⋮----
resolved = base / resolved
⋮----
resolved_key = str(resolved.resolve())
⋮----
resolved_key = str(resolved)
⋮----
"""Collect every media path referenced anywhere under a project.

    Recursively walks ``output_dir`` (including derived subfolders
    such as ``short_*``) reading manifests, job states, base
    timelines and ``<property name="resource">`` entries of every
    ``.kdenlive``. Corrupt auxiliary files are skipped safely.
    Returns ``(resolved_paths, basenames)`` norm-cased.
    """
⋮----
paths: set[str] = set()
names: set[str] = set()
⋮----
suffix = candidate.suffix.casefold()
⋮----
text = candidate.read_text(
⋮----
"""Remove unreferenced pool downloads and loose ``.tmp`` files."""
⋮----
manifests_dirs = [
⋮----
referenced_paths: set[str] = set()
referenced_names: set[str] = set()
manifest_paths = [
⋮----
resolved = Path(raw).expanduser()
⋮----
bases = [
resolved = next(
⋮----
assets = payload.get("assets")
⋮----
meta = payload.get("meta")
⋮----
preserved_names = {
candidates: list[Path] = []
⋮----
subdir = output / subdir_name
⋮----
removed: list[str] = []
kept = 0
freed_bytes = 0
remaining_bytes = 0
⋮----
def _size(path: Path) -> int
⋮----
relative = candidate.relative_to(output).as_posix()
⋮----
relative = candidate.name
⋮----
_REFRESH_ORDER = ("audio", "captions")
_REFRESH_CLI = {"audio": "vf-audio", "captions": "vf-captions"}
⋮----
"""Resolve the sibling replay command without importing it."""
command_name = _REFRESH_CLI[stage]
executable = shutil.which(command_name)
⋮----
sibling_dir = (
⋮----
"""Read ``meta["replay_spec"]`` from a stage manifest, if any."""
raw = (job.manifests or {}).get(stage)
⋮----
manifest_path = Path(raw).expanduser()
⋮----
manifest_path = job_path.parent / manifest_path
⋮----
spec = meta.get("replay_spec")
⋮----
"""Replay stale downstream stages via sibling CLIs (decoupled).

    Reads ``JobState.stale_stages`` (or an explicit ``stages`` list),
    replays ``audio`` then ``captions`` through their ``replay``
    subcommands when the stage manifest carries a
    ``meta["replay_spec"]``, clears refreshed stages from
    ``stale_stages`` and reports the rest as ``skipped``. Never
    imports sibling packages; ``runner`` is injectable for tests.
    """
job_path = Path(job_state_path).expanduser().resolve()
⋮----
job = read_json_model(job_path, JobState)
except Exception:  # noqa: BLE001 - reported, never raised
⋮----
stale = list(job.stale_stages or [])
wanted = list(stale if stages is None else stages)
triggers = {"broll", "motion"}
skipped: list[dict[str, str]] = [
ordered = [stage for stage in _REFRESH_ORDER if stage in wanted]
⋮----
# A broll/motion change refreshes whatever downstream
# stages are currently marked stale.
ordered = [stage for stage in _REFRESH_ORDER if stage in stale]
⋮----
run = runner if runner is not None else subprocess.run
refreshed: list[str] = []
⋮----
command = _refresh_command(stage, job_path)
⋮----
result = run(command)
except Exception as exc:  # noqa: BLE001 - reported per stage
⋮----
returncode = (
⋮----
remaining = [stage for stage in stale if stage not in refreshed]
⋮----
@dataclass(frozen=True)
class ProjectLayout
⋮----
"""Clean-folder layout: finals at root, everything else in ``_dados/``."""
⋮----
root: Path
dados_dir: Path
state_dir: Path
manifests_dir: Path
broll_dir: Path
motion_dir: Path
audio_dir: Path
legendas_dir: Path
revisao_dir: Path
relatorios_dir: Path
intermediarios_dir: Path
⋮----
def as_dict(self) -> dict[str, str]
⋮----
def ensure_project_layout(output_dir: Path | str) -> ProjectLayout
⋮----
"""Create the ``_dados/`` tree under ``output_dir`` (idempotent)."""
root = Path(output_dir).expanduser().resolve()
dados = root / "_dados"
layout = ProjectLayout(
⋮----
"""Locate ``filename`` in ``_dados/<category>/`` (legacy root fallback)."""
⋮----
clean_category = str(category).strip().strip("/")
dados_candidate = root / "_dados" / clean_category / filename
⋮----
legacy_candidate = root / filename
⋮----
def _tidy_target_dir(layout: ProjectLayout, path: Path) -> Path
⋮----
suffix = path.suffix.lower()
⋮----
def _unique_destination(target: Path) -> Path
⋮----
counter = 1
candidate = target.with_name(f"{target.stem}_{counter}{target.suffix}")
⋮----
candidate = target.with_name(
⋮----
def _job_state_score(payload: dict[str, Any]) -> int
⋮----
def _merge_job_state_into(dest: Path, incoming: Path) -> None
⋮----
"""Merge a root job state into the `_dados/state` one (no `_1`).

    The more advanced job (completed stages + manifests, then
    newest mtime) wins wholesale; completed/manifests are unioned
    and missing path fields are filled from the loser.
    """
⋮----
dest_payload = json.loads(
incoming_payload = json.loads(
⋮----
_shutil_move = shutil.move
⋮----
dest_score = _job_state_score(dest_payload)
incoming_score = _job_state_score(incoming_payload)
⋮----
merged = dict(winner)
completed = list(
⋮----
stale = [
⋮----
"""Move loose non-final files at the project root into ``_dados/``.

    Only final ``.kdenlive``/``.mp4`` files (and ``short_*``
    subfolders) stay at the root; everything else is filed under
    the clean layout categories.
    """
⋮----
layout = ensure_project_layout(root)
keep: set[Path] = set()
kdenlive_files = sorted(root.glob("*.kdenlive"))
⋮----
finals = [p for p in kdenlive_files if p.name.endswith("final.kdenlive")]
chosen = (
⋮----
# Native Kdenlive subtitle sidecars stay beside their project.
⋮----
sidecar = kept_path.with_name(f"{kept_path.name}.ass")
⋮----
moved: list[str] = []
⋮----
target = _unique_destination(layout.manifests_dir / child.name)
⋮----
dest_dir = layout.dados_dir / "assets" / child.name
⋮----
target = _unique_destination(dest_dir / grandchild.name)
⋮----
target = _unique_destination(layout.intermediarios_dir / "stages")
⋮----
dest = layout.state_dir / candidate.name
⋮----
target_dir = _tidy_target_dir(layout, candidate)
target = _unique_destination(target_dir / candidate.name)
⋮----
"""Accumulate a stage timing in ``_dados/state/run_metrics.json``."""
layout = ensure_project_layout(output_dir)
path = layout.state_dir / "run_metrics.json"
metrics: dict[str, Any] = {}
⋮----
payload = json.loads(path.read_text(encoding="utf-8-sig"))
⋮----
metrics = payload
⋮----
metrics = {}
stages = metrics.get("stages")
⋮----
stages = {}
entry = stages.get(stage)
⋮----
entry = {}
total = float(entry.get("elapsed_sec") or 0.0) + float(elapsed_sec)
count = int(entry.get("count") or 0) + 1
entry = {
⋮----
runs = metrics.get("runs")
⋮----
runs = []
⋮----
metrics = {"stages": stages, "runs": runs}
```

## File: vf-core/src/vf_core/contracts.py
```python
"""Universal Pydantic contracts and atomic JSON I/O."""
⋮----
T = TypeVar("T", bound=BaseModel)
⋮----
CaptionSize = Literal["pequena", "media", "grande"]
CaptionPosition = Literal["bottom", "lower_third", "center"]
⋮----
def validate_source_url(value: str) -> str
⋮----
"""Reject malformed/truncated source URLs (empty means unknown)."""
⋮----
class EditedWord(BaseModel)
⋮----
model_config = ConfigDict(extra="forbid")
⋮----
word: str
edited_start_sec: float = Field(ge=0.0)
edited_end_sec: float = Field(ge=0.0)
source_start_sec: float = Field(ge=0.0)
source_end_sec: float = Field(ge=0.0)
clip_id: str = ""
prob: float = Field(default=1.0, ge=0.0, le=1.0)
timing_source: Literal["whisper", "ctc"] = "whisper"
⋮----
@model_validator(mode="after")
    def _check_bounds(self) -> EditedWord
⋮----
class EditedSentence(BaseModel)
⋮----
id: int = Field(ge=0)
⋮----
text: str
words: list[EditedWord] = Field(default_factory=list)
⋮----
@model_validator(mode="after")
    def _check_bounds(self) -> EditedSentence
⋮----
class EditedTranscript(BaseModel)
⋮----
schema_version: Literal[1] = 1
origin: Literal["vf_cut", "fallback_asr"] = "vf_cut"
language: str = "pt"
source_video: str = Field(min_length=1)
edited_video: str = ""
fps_num: int = Field(gt=0)
fps_den: int = Field(gt=0)
width: int = Field(gt=0)
height: int = Field(gt=0)
edited_duration_sec: float = Field(ge=0.0)
sentences: list[EditedSentence] = Field(default_factory=list)
⋮----
class AssetEntry(BaseModel)
⋮----
asset_id: str = Field(pattern=r"^[a-zA-Z0-9_-]{1,64}$")
stage: Literal["captions", "broll", "motion", "audio", "shorts"]
kind: Literal["video", "image", "card", "audio", "music", "sfx", "subtitle"]
path: str = Field(min_length=1)
start_sec: float = Field(ge=0.0)
end_sec: float = Field(gt=0.0)
duration_sec: float = Field(gt=0.0)
z_hint: int = Field(default=10, ge=0, le=50)
has_alpha: bool = False
provider: str = "local"
creator: str = ""
license: str = "unknown"
license_version: str = ""
source_url: str = ""
approved: bool = True
screen_zone: Literal[
meta: dict[str, Any] = Field(default_factory=dict)
⋮----
@model_validator(mode="after")
    def _check_range(self) -> AssetEntry
⋮----
class StageManifest(BaseModel)
⋮----
base_video: str = Field(min_length=1)
assets: list[AssetEntry] = Field(default_factory=list)
kdenlive_path: str = ""
preview_path: str = ""
created_at_utc: str = Field(min_length=1)
⋮----
class JobState(BaseModel)
⋮----
job_id: str = Field(min_length=1)
project_dir: str = Field(min_length=1)
⋮----
base_video: str = ""
base_timeline_path: str = ""
edited_transcript_path: str = ""
source_transcript_path: str = ""
audio_envelope_path: str = ""
scene_map_path: str = ""
channel_profile: str = ""
hide_v1: bool = False
text_corrections: dict[str, str] = Field(default_factory=dict)
glossary: list[str] = Field(default_factory=list)
cut_aligned_words_path: str = ""
⋮----
completed_stages: list[str] = Field(default_factory=list)
skipped_stages: list[str] = Field(default_factory=list)
stale_stages: list[str] = Field(default_factory=list)
layout_version: int = 1
video_fingerprint: str = ""
manifests: dict[str, str] = Field(default_factory=dict)
⋮----
class AudioEnvelope(BaseModel)
⋮----
"""Edited-timeline RMS envelope shared via the JobState bus."""
⋮----
sample_rate: int = 16000
hop_ms: int = 10
noise_floor_db: float = -55.0
rms_db_10ms: list[float] = Field(default_factory=list)
⋮----
def _resolve_bus_path(job: JobState, raw: str) -> Path
⋮----
path = Path(raw).expanduser()
⋮----
"""Load the edited audio envelope referenced by a job, if any.

    Accepts a ``JobState``, a path to a job-state JSON or a direct
    path to an envelope JSON. Returns ``None`` when the bus field is
    empty or the file does not exist (never raises).
    """
⋮----
target = _resolve_bus_path(source, source.audio_envelope_path)
⋮----
path = Path(source).expanduser()
⋮----
payload = json.loads(path.read_text(encoding="utf-8-sig"))
⋮----
job = JobState.model_validate(payload)
⋮----
class ReviewItem(BaseModel)
⋮----
kind: Literal["video", "image", "audio", "card"]
local_path: str = Field(min_length=1)
⋮----
spoken_context: str = ""
title: str = ""
note: str = ""
⋮----
license: str = ""
⋮----
provider: str = ""
⋮----
motion: str = ""
slot_index: int = Field(default=-1)
candidate_id: str = ""
anchor_word: str = ""
anchor_word_sec: float | None = None
covered_text: str = ""
alternatives: list[dict[str, Any]] = Field(default_factory=list)
⋮----
@model_validator(mode="after")
    def _check_source_url(self) -> ReviewItem
⋮----
class KdenliveGuide(BaseModel)
⋮----
"""Native Kdenlive timeline guide marker."""
⋮----
pos: int = Field(ge=0)
comment: str = Field(min_length=1)
type: int = Field(default=0, ge=0, le=8)
⋮----
target = Path(path)
⋮----
payload = (
temporary = target.with_name(
⋮----
def read_json_model(path: Path, model_cls: type[T]) -> T
⋮----
text = Path(path).read_text(encoding="utf-8-sig")
```

## File: vf-core/src/vf_core/cli.py
```python
"""vf-core command line interface."""
⋮----
def _health(work_dir: Path | None) -> dict[str, object]
⋮----
ffmpeg_path: str | None = None
ffprobe_path: str | None = None
nvenc_payload: dict[str, object] | None = None
⋮----
ffmpeg_path = find_ffmpeg()
⋮----
ffprobe_path = find_ffprobe()
⋮----
nvenc_payload = asdict(probe_nvenc())
⋮----
nvenc_payload = None
⋮----
fonts_ok = False
temporary: tempfile.TemporaryDirectory | None = None
⋮----
temporary = tempfile.TemporaryDirectory()
font_root = Path(temporary.name)
⋮----
font_root = Path(work_dir)
⋮----
fonts_ok = True
⋮----
browser = find_windows_browser()
melt = find_melt()
asr_available = importlib.util.find_spec("faster_whisper") is not None
ok = bool(ffmpeg_path and ffprobe_path and fonts_ok)
⋮----
def _error_code(exc: Exception) -> str
⋮----
message = str(exc)
⋮----
def _check_transcript(args: argparse.Namespace) -> int
⋮----
video = Path(args.video)
transcript_path = (
⋮----
output = (
html_path = build_transcript_check_html(
payload = {
⋮----
def _render_kdenlive(args: argparse.Namespace) -> int
⋮----
result = render_kdenlive_mp4(
⋮----
payload = {"ok": True, **result.model_dump()}
⋮----
def _qa_sheet(args: argparse.Namespace) -> int
⋮----
payload = generate_qa_contact_sheet(
⋮----
def _validate_project(args: argparse.Namespace) -> int
⋮----
payload = validate_final_project(
⋮----
summary = {
⋮----
def _themes(args: argparse.Namespace) -> int
⋮----
themes = [theme.model_dump(mode="json") for theme in list_brand_themes()]
⋮----
def _dashboard(args: argparse.Namespace) -> int
⋮----
path = build_project_dashboard_html(
payload = {"ok": True, "dashboard_path": str(path.resolve())}
except Exception as exc:  # noqa: BLE001 - CLI reports, never raises
⋮----
def _clean_cache(args: argparse.Namespace) -> int
⋮----
payload = clean_project_cache(
⋮----
def _cache_status(args: argparse.Namespace) -> int
⋮----
cache_dir = resolve_video_cache_dir(video)
fingerprint = compute_video_fingerprint(video)
⋮----
index = read_video_cache_index(cache_dir)
bases = index.get("bases") if isinstance(index, dict) else []
⋮----
def _clone_base_job(args: argparse.Namespace) -> int
⋮----
payload = clone_cached_base_job(
⋮----
def _cache_prune(args: argparse.Namespace) -> int
⋮----
payload = prune_video_cache(
⋮----
def _organize_output(args: argparse.Namespace) -> int
⋮----
payload = tidy_project_output(Path(args.output_dir))
⋮----
def _refresh_downstream(args: argparse.Namespace) -> int
⋮----
payload = refresh_downstream_stages(Path(args.job_state))
⋮----
def _profiles(args: argparse.Namespace) -> int
⋮----
profiles = [
⋮----
def _locate_phrase(args: argparse.Namespace) -> int
⋮----
matches = locate_phrase(
⋮----
def _script(args: argparse.Namespace) -> int
⋮----
which = str(getattr(args, "which", "edited") or "edited")
⋮----
transcript = _load_transcript_source(
⋮----
Path(args.source), which=which  # type: ignore[arg-type]
⋮----
def _scene_map(args: argparse.Namespace) -> int
⋮----
job_path = Path(args.job_state).expanduser().resolve()
job = read_json_model(job_path, JobState)
project_root = resolve_project_root(job_path)
⋮----
def _resolve_raw(raw: str) -> Path
⋮----
candidate = Path(raw).expanduser()
⋮----
job = job.model_copy(
base = _load_base_timeline(job, job_path)
video_for_cache: Path | None = None
raw_video = job.source_video or base.source_video
⋮----
resolved_video = _resolve_raw(str(raw_video))
⋮----
video_for_cache = resolved_video
⋮----
output = Path(args.output).expanduser()
⋮----
output = project_root / "_dados" / "state" / "scene_map.json"
⋮----
output = _resolve_raw(job.scene_map_path)
⋮----
output = job_path.parent / "scene_map.json"
output = output.resolve()
cache_map: Path | None = None
⋮----
cache_map = (
force = bool(getattr(args, "force", False))
reused = False
⋮----
scene_map = load_scene_map(output)
reused = True
⋮----
scene_map = build_scene_map(base, output)
⋮----
except Exception:  # noqa: BLE001 - cache mirror is best-effort
⋮----
absolute_output = str(output.resolve())
⋮----
def _melt_path(args: argparse.Namespace) -> int
⋮----
payload = {"ok": bool(melt), "melt_path": str(melt or "")}
⋮----
def _extract_thumbnails(args: argparse.Namespace) -> int
⋮----
payload = extract_thumbnail_candidates(
⋮----
def _youtube_pack(args: argparse.Namespace) -> int
⋮----
path = build_youtube_upload_md(
payload = {"ok": True, "youtube_upload_path": str(path.resolve())}
⋮----
def _main_inner(argv: list[str] | None = None) -> int
⋮----
parser = argparse.ArgumentParser(prog="vf-core")
subparsers = parser.add_subparsers(dest="command", required=True)
⋮----
health_parser = subparsers.add_parser("health")
⋮----
check_parser = subparsers.add_parser("check-transcript")
⋮----
render_parser = subparsers.add_parser("render-kdenlive")
⋮----
validate_parser = subparsers.add_parser("validate-project")
⋮----
youtube_pack_parser = subparsers.add_parser("youtube-pack")
⋮----
dashboard_parser = subparsers.add_parser("dashboard")
⋮----
clean_parser = subparsers.add_parser("clean-cache")
⋮----
refresh_parser = subparsers.add_parser("refresh-downstream")
⋮----
cache_status_parser = subparsers.add_parser("cache-status")
⋮----
clone_parser = subparsers.add_parser("clone-base-job")
⋮----
cache_prune_parser = subparsers.add_parser("cache-prune")
⋮----
organize_parser = subparsers.add_parser("organize-output")
⋮----
locate_parser = subparsers.add_parser("locate-phrase")
⋮----
script_parser = subparsers.add_parser("script")
⋮----
scene_map_parser = subparsers.add_parser("scene-map")
⋮----
thumbs_parser = subparsers.add_parser("extract-thumbnails")
⋮----
qa_parser = subparsers.add_parser("qa-sheet")
⋮----
args = parser.parse_args(argv)
⋮----
payload = _health(
⋮----
def main(argv: list[str] | None = None) -> int
⋮----
"""CLI entrypoint; a closed downstream pipe is not an error."""
⋮----
devnull = os.open(os.devnull, os.O_WRONLY)
```

## File: vf-core/src/vf_core/envelope.py
```python
"""Cumulative Kdenlive envelope compiler for staged assets."""
⋮----
class BaseTimeline(BaseModel)
⋮----
model_config = ConfigDict(extra="forbid")
⋮----
schema_version: Literal[1] = 1
source_video: str = Field(min_length=1)
edited_duration_sec: float = Field(ge=0.0)
profile: KdenliveProfile
assets: list[KdenliveAsset] = Field(default_factory=list)
tracks: list[KdenliveTrackSpec] = Field(default_factory=list)
⋮----
def base_timeline_from_video(video_path: Path) -> BaseTimeline
⋮----
"""Build a two-track timeline preserving the whole source video."""
video = Path(video_path).expanduser().resolve()
probe = probe_media(video)
⋮----
duration_frames = probe.total_frames
profile = KdenliveProfile(
asset = KdenliveAsset(
clip = KdenliveClipItem(
audio_clips = [clip] if probe.has_audio else []
⋮----
"""Write a stage manifest and merge it into an existing JobState."""
job_path = Path(job_state_path)
manifest_file = Path(manifest_path)
⋮----
job = read_json_model(job_path, JobState)
completed = list(job.completed_stages)
⋮----
manifests = dict(job.manifests)
⋮----
update: dict[str, Any] = {
⋮----
updated = job.model_copy(update=update)
⋮----
def _resolve_from_job(job_path: Path, raw: str) -> Path
⋮----
path = Path(raw).expanduser()
⋮----
def _load_base_timeline(job: JobState, job_path: Path) -> BaseTimeline
⋮----
source = job.base_video or job.source_video
⋮----
def _frame_at(seconds: float, profile: KdenliveProfile) -> int
⋮----
def strip_final_suffix(stem: str) -> str
⋮----
"""Remove repeated trailing ``_final`` suffixes from a stem."""
result = str(stem)
⋮----
result = result[: -len("_final")]
⋮----
def canonical_final_kdenlive_path(output_dir: Path, stem: str) -> Path
⋮----
"""Single cumulative project path: ``<output_dir>/<stem>_final.kdenlive``."""
⋮----
def stage_kdenlive_path(output_dir: Path, stem: str, stage: str) -> Path
⋮----
"""Per-stage snapshot path (``_dados/intermediarios/stages/`` when
    the `_dados/` layout exists, else ``<output_dir>/stages/``)."""
⋮----
def _first_video_track(base: BaseTimeline) -> KdenliveTrackSpec | None
⋮----
"""Map an edited-timeline window to real source segments on ``V1``.

    Walks the clips of the first video track intersecting
    ``[start_sec, end_sec)`` (frame-accurate via the base profile fps)
    and returns contiguous segments with edited/source bounds, so mode
    ``2b`` consumers (shorts face tracking, motion text-behind) sample
    the *source* video exactly where the edited timeline shows it.
    Returns ``[]`` when nothing intersects (no video track / outside).
    """
⋮----
track = _first_video_track(base)
⋮----
fps = base.profile.fps_num / base.profile.fps_den
window_start = _frame_at(start_sec, base.profile)
window_end = _frame_at(end_sec, base.profile)
segments: list[dict[str, float]] = []
ordered = sorted(track.clips, key=lambda clip: clip.timeline_in_frame)
⋮----
clip_start = clip.timeline_in_frame
clip_end = clip_start + clip.duration_frames
start = max(clip_start, window_start)
end = min(clip_end, window_end)
⋮----
duration_sec = (end - start) / fps
source_start_sec = (
⋮----
def _unique_id(raw: str, used: set[str]) -> str
⋮----
candidate = raw
index = 2
⋮----
candidate = f"{raw}_{index}"
⋮----
start = _frame_at(entry.start_sec, profile)
end = _frame_at(entry.end_sec, profile)
⋮----
def _meta_int(meta: dict[str, Any], key: str, default: int = 0) -> int
⋮----
raw = meta.get(key, default)
⋮----
value = float(raw)
⋮----
def _crop_spec(raw: Any) -> KdenliveCropSpec | None
⋮----
def _corners_spec(raw: Any) -> KdenliveCornersSpec | None
⋮----
def _bin_key(kind: str, raw_path: str) -> tuple[str, str]
⋮----
resolved = Path(raw_path).expanduser().resolve().as_posix()
⋮----
raw = meta.get("transform_keyframes") or []
⋮----
raw = meta.get("volume_keyframes") or []
⋮----
meta = entry.meta
⋮----
video_index = -1
audio_index = _meta_int(meta, "audio_index", 0)
⋮----
video_index = 0
audio_index = -1
⋮----
video_index = _meta_int(meta, "video_index", 0)
audio_index = _meta_int(meta, "audio_index", 1)
⋮----
source_in = max(0, _meta_int(meta, "source_in_frame", 0))
asset_duration = _meta_int(meta, "asset_duration_frames", 0)
⋮----
excess = source_in + duration - asset_duration
⋮----
duration = max(1, asset_duration - source_in)
⋮----
source_in = min(
av_group_key = str(meta.get("av_group_key") or entry.asset_id)
⋮----
crop_spec = _crop_spec(meta.get("crop"))
# Legitimate split-screen / screen-speaker clips combine an
# avfilter.crop with an oversized cover transform; never
# discard transform keyframes based on width alone.
transform_keyframes = _transform_keyframes(meta)
⋮----
def _next_track_number(existing: set[str], prefix: str) -> int
⋮----
numbers = [
⋮----
bin_asset_ids = {}
buckets: list[tuple[KdenliveTrackSpec, list[tuple[int, int]]]] = []
⋮----
entry_kind = _asset_kind(entry) or kind
bin_key = _bin_key(entry_kind, entry.path)
known_asset_id = bin_asset_ids.get(bin_key)
⋮----
asset_id = known_asset_id
reused_asset = True
⋮----
asset_id = _unique_id(
⋮----
reused_asset = False
⋮----
end = start + duration
source_in = max(0, _meta_int(entry.meta, "source_in_frame", 0))
asset_frames = max(
clip = _clip_from_entry(
target: KdenliveTrackSpec | None = None
⋮----
target = track
⋮----
name = preferred_first_name
⋮----
number = _next_track_number(existing_names, prefix)
name = f"{prefix}{number}"
⋮----
target = KdenliveTrackSpec(
⋮----
def _asset_kind(entry: AssetEntry) -> Literal["video", "audio", "image"] | None
⋮----
total_frames = max(
⋮----
sample_rate = 48000
channels = 2
asset_frames = total_frames
⋮----
probe = probe_media(wav_path)
⋮----
probe = None
⋮----
sample_rate = max(1, probe.sample_rate or 48000)
channels = max(0, probe.channels or 2)
probed_frames = int(
asset_frames = max(asset_frames, probed_frames)
bin_key = _bin_key("audio", str(wav_path))
asset_id = bin_asset_ids.get(bin_key)
⋮----
asset_id = _unique_id("audio_dialogue_wav", used_asset_ids)
⋮----
dialogue_clip = KdenliveClipItem(
⋮----
prevailing: dict[str, Any] | None = None
inside: list[tuple[int, dict[str, Any]]] = []
⋮----
offset = int(raw.get("frame_offset", 0))
⋮----
global_frame = fx_start_frame + offset
⋮----
prevailing = raw
⋮----
remapped: list[KdenliveTransformKeyframe] = []
⋮----
candidate = _validated_keyframe(
⋮----
prevailing: KdenliveTransformKeyframe | None = None
inside: list[tuple[int, KdenliveTransformKeyframe]] = []
⋮----
global_frame = clip_start + int(keyframe.frame_offset)
⋮----
prevailing = keyframe
⋮----
"""Interpolated base rect ``(x, y, width, height)`` at an offset."""
⋮----
following: KdenliveTransformKeyframe | None = None
⋮----
following = keyframe
⋮----
first = base_keyframes[0]
⋮----
span = float(following.frame_offset - prevailing.frame_offset)
fraction = (float(frame_offset) - float(prevailing.frame_offset)) / span
fraction = min(1.0, max(0.0, fraction))
⋮----
"""Compose a camera-fx rect over a clip's base cover transform.

    ``scale = fx.width / W`` expands the base rect around the
    canvas center, then the fx translation is added -- a 1.14x
    zoom over a 3413x1920 cover stays 3891x2189 centered on the
    presenter instead of collapsing to canvas size.
    """
⋮----
canvas_w = float(profile.width)
canvas_h = float(profile.height)
scale = float(fx_keyframe.width) / canvas_w
new_w = max(1, int(round(base_w * scale)))
new_h = max(1, int(round(base_h * scale)))
new_x = int(
new_y = int(
⋮----
"""Split ``V1`` clips at camera-fx boundaries and attach keyframes.

    Items look like ``{"start_sec", "end_sec", "effect", "keyframes"}``
    with keyframe ``frame_offset`` relative to the fx window start.
    Overlapping items after the first are ignored. Total frames and
    ``source_in_frame`` continuity are preserved exactly.
    """
accepted: list[tuple[int, int, list[dict[str, Any]]]] = []
⋮----
start_sec = float(raw["start_sec"])
end_sec = float(raw["end_sec"])
⋮----
fx_start = _frame_at(start_sec, profile)
fx_end = _frame_at(end_sec, profile)
⋮----
raw_keyframes = raw.get("keyframes")
keyframes = (
⋮----
fps_value = profile.fps_num / max(1, profile.fps_den)
min_sliver_frames = max(12, int(round(0.20 * fps_value)))
new_clips: list[KdenliveClipItem] = []
ordered = sorted(
⋮----
# Snap fx edges that would leave < min_sliver orphan frames
# on either side of this clip into the clip edges.
clip_windows: list[tuple[int, int, int, list[dict[str, Any]]]] = []
⋮----
adj_start = fx_start
adj_end = fx_end
⋮----
adj_start = clip_start
⋮----
adj_end = clip_end
⋮----
boundaries = {clip_start, clip_end}
⋮----
ordered_bounds = sorted(boundaries)
⋮----
fx = next(
⋮----
fx_keyframes = _fx_segment_keyframes(
⋮----
base_keyframes = _remap_original_keyframes(
⋮----
fx_keyframes = [
⋮----
def _video_z_band(z_hint: int) -> str
⋮----
"""Logical video band for a ``z_hint`` (see envelope contract)."""
⋮----
def _broll_guide_comment(provider: str, query: str) -> str
⋮----
"""B-roll guide text <= 60 chars, word-boundary, quotes closed."""
⋮----
prefix = f'B-roll [{provider}] "'
budget = max(1, 60 - len(prefix) - 1)
text = query.strip()
⋮----
cut = text[:budget]
⋮----
cut = cut.rsplit(" ", 1)[0]
text = cut.rstrip()
⋮----
"""Native guides from manifests, capped prioritizing motion."""
typed: list[tuple[int, int, str]] = []
⋮----
pos = _frame_at(float(entry.start_sec), profile)
⋮----
meta = entry.meta or {}
provider = str(
query = str(
comment = _broll_guide_comment(provider, query)
⋮----
start_sec = float(raw.get("start_sec") or 0.0)
⋮----
effect = str(raw.get("effect") or "fx")
⋮----
priority = {0: 0, 2: 1, 3: 2, 1: 3}
ordered = sorted(typed, key=lambda item: (priority[item[1]], item[0]))
kept = ordered[:max_guides]
guides = [
⋮----
"""Split camera-fx items around V2 (B-roll) windows (frame-exact).

    Keyframe offsets are rebased per surviving sub-window so no
    `camera_fx` ever lands under B-roll regardless of stage order.
    """
fps = profile.fps_num / max(1, profile.fps_den)
windows = [
result: list[dict[str, Any]] = []
⋮----
start_frame = _frame_at(float(item["start_sec"]), profile)
end_frame = _frame_at(float(item["end_sec"]), profile)
⋮----
segments = [(start_frame, end_frame)]
⋮----
remaining: list[tuple[int, int]] = []
⋮----
segments = remaining
⋮----
raw_keyframes = item.get("keyframes")
⋮----
rebased: list[dict[str, Any]] = []
⋮----
global_frame = start_frame + offset
⋮----
prevailing = {
⋮----
"""Close ``<= 0.25 s`` gaps between consecutive V2 B-rolls.

    With ``hide_v1`` there is no presenter underneath, so any
    gap renders as a black flash; extending the previous clip
    (bounded by its available source) and shifting the next
    clip earlier keeps V2 frame-contiguous (zero ``<blank>``).
    """
⋮----
result = list(video_entries)
v2_ordered = sorted(
⋮----
gap = curr.start_sec - prev.end_sec
⋮----
prev_meta = dict(prev.meta or {})
asset_duration = _meta_int(prev_meta, "asset_duration_frames", 0)
source_in = _meta_int(prev_meta, "source_in_frame", 0)
⋮----
available_end = prev.start_sec + max(
new_end = min(curr.start_sec, available_end)
⋮----
new_end = curr.start_sec
⋮----
prev = prev.model_copy(
⋮----
remaining = curr.start_sec - new_end
⋮----
curr_meta = dict(curr.meta or {})
curr_source_in = _meta_int(
shift_frames = int(round(remaining * fps))
⋮----
curr = curr.model_copy(
⋮----
"""Drop black fades at glued B-roll seams on ``V2``.

    Consecutive V2 entries whose gap is ``<= 0.10 s`` (or entries
    with ``meta["transition"] == "cut"``) must not fade to/from
    black at the seam — otherwise back-to-back B-rolls flash
    black. Outer fades (first entry in, last entry out) and fades
    across real V1-visible gaps are preserved.
    """
strip_in: set[int] = set()
strip_out: set[int] = set()
⋮----
seam_limit = 0.25 if hide_v1 else 0.10
⋮----
result: list[tuple[str, AssetEntry]] = []
⋮----
is_cut = str((entry.meta or {}).get("transition") or "") == "cut"
⋮----
meta = dict(entry.meta or {})
⋮----
"""Compile a cumulative Kdenlive project from a JobState envelope."""
⋮----
base = _load_base_timeline(job, job_path)
assets = [asset.model_copy(deep=True) for asset in base.assets]
tracks = [track.model_copy(deep=True) for track in base.tracks]
⋮----
tracks = [
used_asset_ids = {asset.asset_id for asset in assets}
existing_names = {track.name for track in tracks}
bin_asset_ids: dict[tuple[str, str], str] = {
subtitle_ass_path = ""
video_entries: list[tuple[str, AssetEntry]] = []
music_entries: list[tuple[str, AssetEntry]] = []
sfx_entries: list[tuple[str, AssetEntry]] = []
dialogue_gain_db: float | None = None
dialogue_wav_raw: str = ""
camera_fx_items: list[dict[str, Any]] = []
⋮----
manifest_path = _resolve_from_job(job_path, raw_manifest)
⋮----
manifest = read_json_model(manifest_path, StageManifest)
raw_camera_fx = manifest.meta.get("v1_camera_fx")
⋮----
stage = manifest.stage
approved = [
⋮----
subtitle = next(
⋮----
subtitle_ass_path = str(
⋮----
raw_dialogue_wav = manifest.meta.get("dialogue_wav_path")
⋮----
dialogue_wav_raw = raw_dialogue_wav
raw_gain = manifest.meta.get("dialogue_gain_db")
⋮----
gain_value = float(raw_gain)  # type: ignore[arg-type]
⋮----
gain_value = 0.0
⋮----
dialogue_gain_db = max(
⋮----
assets_out: list[KdenliveAsset] = []
music_tracks = _allocate_tracks(
⋮----
assets_out = []
⋮----
sfx_tracks = _allocate_tracks(
⋮----
video_entries = sorted(
# Anticollision V2 x V3: B-roll clips overlapping motion
# windows (unless allow_broll_overlap) are trimmed to the
# longest free segment of >= 2.0 s, or suppressed entirely.
_v3_windows = sorted(
⋮----
_filtered: list[tuple[str, AssetEntry]] = []
⋮----
_segments = subtract_windows(
⋮----
_segments = [
⋮----
_meta = dict(_entry.meta or {})
⋮----
video_entries = _filtered
video_entries = _close_hide_v1_gaps(
video_entries = _strip_glued_v2_fades(
# Logical bands: z 1..14 (B-roll) -> V2, 15..25 (graphics /
# perspective / web_scroll / sign) -> V3, 26+ (presenter matte)
# -> V4. Bands never share a bucket track; V4 is only allocated
# when a >=26 entry exists. Overflow inside a band skips the
# reserved names of the other bands.
band_groups: dict[str, list[tuple[str, AssetEntry]]] = {
⋮----
reserved_video_names = {"V2", "V3", "V4"}
⋮----
band_entries = band_groups[band]
⋮----
band_reserved = reserved_video_names - {band}
band_tracks = _allocate_tracks(
⋮----
v2_windows = [
⋮----
camera_fx_items = _subtract_v2_windows(
⋮----
v1_index = next(
⋮----
spec = KdenliveProjectSpec(
```

## File: vf-cut/src/vf_cut/mcp_server.py
```python
"""FastMCP server exposing the four vf-cut tools."""
⋮----
from . import (  # noqa: F401
⋮----
Aggressiveness = Literal["relaxed", "balanced", "tight"]
CutMode = Literal["hard", "j_cut", "l_cut"]
ExportTarget = Literal["kdenlive", "preview", "final"]
⋮----
DEFAULT_EXPORT_TARGETS: tuple[ExportTarget, ...] = ("kdenlive",)
⋮----
EXPORT_TARGETS: tuple[ExportTarget, ...] = ("kdenlive", "preview", "final")
⋮----
mcp = FastMCP("vf-cut", version=__version__)
_PROGRESS_LOCK = threading.Lock()
_EXPORT_LOCKS: dict[str, threading.Lock] = {}
_EXPORT_LOCKS_GUARD = threading.Lock()
⋮----
def _work_dir_lock(work: Path) -> threading.Lock
⋮----
"""Return the lock serializing exports for one ``work_dir``."""
key = str(Path(work).expanduser().resolve())
⋮----
lock = _EXPORT_LOCKS.get(key)
⋮----
lock = threading.Lock()
⋮----
def _safe_stderr(message: str) -> None
⋮----
def _write_progress(work: Path, stage: str, current: int, total: int) -> None
⋮----
percent = round(100.0 * current / total, 1) if total > 0 else 0.0
payload = {
⋮----
temporary = work / ".progress.tmp"
⋮----
ProgressCallback = Callable[[str, int, int], None]
⋮----
future = asyncio.run_coroutine_threadsafe(
⋮----
loop = asyncio.get_running_loop()
⋮----
def progress(stage: str, current: int, total: int) -> None
⋮----
_FIX_HINTS = {
⋮----
def _tool_error(fn: Callable[..., dict[str, object]], exc: Exception) -> dict[str, object]
⋮----
code = exc.code or "media_error"
payload: dict[str, object] = {
⋮----
value = getattr(exc, key, None)
⋮----
code = "file_not_found"
⋮----
code = "output_file_locked"
⋮----
code = "merge_mode_requires_add_params"
⋮----
code = "validation_error"
⋮----
code = "internal_error"
⋮----
signature = inspect.signature(fn, eval_str=True)
⋮----
signature = inspect.signature(fn)
⋮----
hints = get_type_hints(fn, include_extras=True)
⋮----
hints = {}
⋮----
def tool_guard(fn: Callable[..., Any]) -> Callable[..., Any]
⋮----
@wraps(fn)
        async def async_guarded(*args: object, **kwargs: object) -> object
⋮----
async_guarded.__signature__ = signature  # type: ignore[attr-defined]
⋮----
@wraps(fn)
    def guarded(*args: object, **kwargs: object) -> dict[str, object]
⋮----
guarded.__signature__ = signature  # type: ignore[attr-defined]
⋮----
def _write_json(path: Path, payload: object) -> None
⋮----
def _write_json_atomic(path: Path, payload: object) -> None
⋮----
def _transcript_sha256(work: Path) -> str
⋮----
def _clip_ids_from_transcript(transcript: dict[str, object]) -> set[int]
⋮----
clips = transcript.get("clips")
⋮----
ids: set[int] = set()
⋮----
clip_id = clip.get("clip_id")
⋮----
def _read_state(work: Path) -> dict[str, object] | None
⋮----
path = work / "read_state.json"
⋮----
payload = json.loads(path.read_text(encoding="utf-8-sig"))
⋮----
def _state_read_ids(state: dict[str, object] | None) -> set[int]
⋮----
raw = state.get("read_clip_ids", [])
⋮----
ids = _clip_ids_from_transcript(transcript)
state: dict[str, object] = {
⋮----
all_ids = _clip_ids_from_transcript(transcript)
sha = _transcript_sha256(work)
state = _read_state(work)
⋮----
read_ids: set[int] = set()
⋮----
read_ids = _state_read_ids(state) & all_ids
⋮----
updated: dict[str, object] = {
⋮----
transcript = _load_transcript(work)
⋮----
missing = sorted(all_ids - read_ids)
⋮----
ordered = sorted(all_ids)
next_offset = ordered.index(missing[0])
⋮----
expected_prompt_hash = prompt_sha256 or hashlib.sha256(
manifest_path = work / "manifest.json"
required = (
⋮----
manifest = json.loads(manifest_path.read_text(encoding="utf-8-sig"))
⋮----
stat = video.stat()
⋮----
def _load_transcript(work: Path) -> dict[str, object]
⋮----
path = work / "transcript.json"
⋮----
def _av_start_offset_sec(info: object) -> float
⋮----
cache_path = work / "raw_clips.json"
key = _raw_clips_cache_key(
⋮----
payload = json.loads(
raw = payload.get("clips") if isinstance(payload, dict) else None
⋮----
clips = detect_atomic_clips(
⋮----
_AUDIO_ONLY_EXTENSIONS = {".wav", ".mp3", ".m4a", ".flac", ".ogg", ".opus"}
⋮----
def _is_pure_audio_input(path: Path) -> bool
⋮----
"""True for audio-only containers (no video stream)."""
⋮----
info = _core_probe(path)
⋮----
except Exception:  # noqa: BLE001 - probe is best-effort here
⋮----
def _canvas_for_audio(source: Path, work: Path) -> Path
⋮----
"""Black-video canvas for pure audio (cached by mtime)."""
canvas = work / f".{source.stem}_canvas.mkv"
⋮----
def _shared_cache_enabled() -> bool
⋮----
def _shared_cut_work(video: Path) -> Path
⋮----
_SHARED_CUT_FILES = (
⋮----
"""Copy a matching shared-cache analysis into ``work`` (no Whisper)."""
⋮----
shared = _shared_cut_work(video)
⋮----
meta_path = shared / "cut_cache_meta.json"
⋮----
meta = json.loads(meta_path.read_text(encoding="utf-8-sig"))
⋮----
"""Mirror a finished work-dir analysis into the shared cache."""
⋮----
source = work / name
⋮----
video = Path(video_path).resolve()
⋮----
work = Path(work_dir).resolve()
⋮----
work = _shared_cut_work(video)
⋮----
work = (Path.cwd() / "cut_work").resolve()
_is_shared_work = _shared_cache_enabled() and work == _shared_cut_work(
⋮----
glossary_terms = [term for term in (glossary or []) if term.strip()]
⋮----
profile = load_channel_profile(channel_profile)
⋮----
profile = None
⋮----
audio_only_input = _is_pure_audio_input(video)
⋮----
video = _canvas_for_audio(video, work)
resolved_prompt = initial_prompt.strip()
hotwords_used = build_hotwords(glossary_terms, topic)
prompt_sha256 = hashlib.sha256(
task_progress = TaskProgress(work, "analyze", 3)
⋮----
analysis_path = work / "analysis.json"
⋮----
assets = ensure_analysis_assets(video, work, force=force)
info = assets.media
audio = load_wav_16k_float32(assets.wav_path)
rms = np.load(assets.rms_path, allow_pickle=False)
av_offset = _av_start_offset_sec(info)
clips = _load_or_detect_raw_clips(
sample = sample_clips_for_glossary(
sample_text = str(sample.get("sample_text") or "")
pseudo_clips = (
post_candidates = extract_post_transcript_glossary_candidates(
⋮----
pseudo_clips,  # type: ignore[arg-type]
⋮----
reused_shared = False
⋮----
reused_shared = _hydrate_shared_cut_cache(
⋮----
clips_payload = transcript.get("clips", [])
⋮----
clips_payload = []
analysis_payload: dict[str, object] = {}
⋮----
loaded = json.loads(
⋮----
analysis_payload = loaded
⋮----
analysis_payload = {}
device_used = str(
speech_count = sum(
⋮----
clips_payload,  # type: ignore[arg-type]
⋮----
transcription = transcribe_clips(
clips_out = transcription.clips
clips_payload = [
speech_count = sum(clip.kind == "speech" for clip in clips_out)
editorial_counts = transcription.editorial_counts
transcript = {
⋮----
analysis_payload = json.loads(
⋮----
"""Report shared-cache status; optionally clone a verified base."""
video = Path(video_path).expanduser().resolve()
⋮----
fingerprint = compute_video_fingerprint(video)
cache_dir = resolve_video_cache_dir(video)
⋮----
index = read_video_cache_index(cache_dir)
bases = index.get("bases") if isinstance(index, dict) else []
⋮----
bases = []
def _entry_matches(entry: object) -> bool
⋮----
hit = any(_entry_matches(entry) for entry in bases)
available_bases = [
⋮----
cloned = clone_cached_base_job(
⋮----
def _compact_clip_words(clip: dict[str, object]) -> list[dict[str, object]]
⋮----
words = clip.get("words", [])
⋮----
compact: list[dict[str, object]] = []
⋮----
_NUMBERED_WORD_FLAGS = frozenset(
_NUMBERED_WORDS_MAX = 80
⋮----
def _numbered_words(clip: dict[str, object]) -> str
⋮----
parts: list[str] = []
⋮----
text = str(word.get("text", "")).strip()
⋮----
index = word.get("index", position)
⋮----
index = position
⋮----
overlap = min(5, max(0, limit - 1))
⋮----
clips_payload = transcript.get("clips")
⋮----
total = len(clips_payload)
⋮----
source_clips = [
⋮----
source_clips = list(clips_payload)
page = source_clips[offset : offset + limit]
next_offset = (
compact_clips: list[dict[str, object]] = []
filler_count = 0
⋮----
flags = clip.get("flags", [])
⋮----
flags = []
⋮----
start_sample = int(clip.get("start_sample", 0))
end_sample = int(clip.get("end_sample", start_sample))
⋮----
words = []
compact_clip: dict[str, object] = {
⋮----
numbered = _numbered_words(clip)
⋮----
next_step = None
⋮----
next_step = (
page_ids = [
⋮----
# Filtered review reads must never advance the
# require_full_read gate: report current progress
# without recording anything.
_all_ids = _clip_ids_from_transcript(transcript)
_state = _read_state(work)
_sha = _transcript_sha256(work)
⋮----
_read_ids: set[int] = set()
⋮----
_read_ids = _state_read_ids(_state) & _all_ids
read_progress = {
⋮----
read_progress = _record_read_state(
⋮----
def _validate_trim_word_proofs(trims: Sequence[ClipTrim]) -> None
⋮----
summary = plan.verify_summary
⋮----
confirmed_ids = set(plan.confirm_verify_clip_ids)
pending: list[dict[str, object]] = []
confirmed: list[dict[str, object]] = []
⋮----
clip_ids = item.get("clip_ids")
⋮----
clip_ids = []
⋮----
def _verify_passed(plan: CutPlan) -> bool
⋮----
def _verify_gate_payload(plan: CutPlan) -> dict[str, object] | None
⋮----
pending_repetitions = _unconfirmed_verify_repetitions(plan)
⋮----
pending_dead = list(summary.dead_silences)
⋮----
pending_dead = []
⋮----
def _sanitize_trim_dict(item: dict[str, object]) -> dict[str, object]
⋮----
"""Drop informative-only keys ClipTrim forbids (extra="forbid")."""
cleaned = dict(item)
⋮----
# Merge mode unions confirmations: treat the non-add fields
# as additions instead of rejecting them (discard/trim/drop
# still require the add_* params in merge mode).
add_confirm_verify_clip_ids = [
confirm_verify_clip_ids = None
⋮----
add_confirm_keep_clip_ids = [
confirm_keep_clip_ids = None
⋮----
_previous_trim_ids: set[int] = set()
⋮----
_previous_plan_path = work / "cut_plan.json"
⋮----
_previous_plan = CutPlan.model_validate_json(
_previous_trim_ids = {
⋮----
_previous_trim_ids = set()
verify_progress: TaskProgress | None = (
⋮----
blocked = _incomplete_read_payload(work)
⋮----
ranges = (
trim_models = (
add_trim_models = [
⋮----
plan = planner.build_cut_plan(
⋮----
next_steps: list[str] = []
⋮----
status = "needs_confirmation"
⋮----
status = "needs_review"
⋮----
status = "ok"
⋮----
status = "needs_cleanup"
⋮----
blocking_reasons: list[str] = []
⋮----
advisory_warnings: list[str] = []
⋮----
unchecked_gaps_count = sum(
⋮----
replace_dropped_previous_trims: list[int] = []
⋮----
replace_dropped_previous_trims = sorted(
⋮----
report_paths: dict[str, object] = {
⋮----
def _load_plan(work: Path) -> CutPlan
⋮----
plan_path = work / "cut_plan.json"
⋮----
def _export_error_payload(target: str, exc: Exception) -> dict[str, object]
⋮----
_PREFIX_OUTPUT_NAMES: dict[ExportTarget, str] = {
_DEFAULT_OUTPUT_SUFFIXES: dict[ExportTarget, str] = {
_TARGET_EXTENSIONS: dict[ExportTarget, str] = {
⋮----
name = output_names[target]
⋮----
# A prefix replaces the video stem, preserving the v1.3+ override.
name = f"{filename_prefix}{_PREFIX_OUTPUT_NAMES[target]}"
⋮----
name = f"{stem}{_DEFAULT_OUTPUT_SUFFIXES[target]}"
candidate = Path(name)
⋮----
name = f"{filename_prefix}{name}"
⋮----
name = f"{name}{_TARGET_EXTENSIONS[target]}"
⋮----
def _bus_hide_v1(bus: dict[str, object], profile_name: str) -> bool
⋮----
"""hide_v1 from audio-only input or the resolved profile."""
⋮----
except Exception:  # noqa: BLE001 - unknown profile: no hide
⋮----
work_transcript = work / "edited_transcript.json"
result = {
⋮----
kdenlive = next(
⋮----
_final_raw = str(kdenlive.get("final_path") or "")
kdenlive_path = str(
⋮----
kdenlive_path = ""
primary = next(
⋮----
primary_path = (
⋮----
artifact_stem = primary_path.stem
⋮----
artifact_stem = Path(kdenlive_path).stem
⋮----
artifact_stem = Path(plan.source_path).stem
⋮----
layout = ensure_project_layout(output)
base_timeline = nle.build_base_timeline(plan)
work_base = work / "base_timeline.json"
out_base = layout.state_dir / f"{artifact_stem}_base_timeline.json"
⋮----
transcript = read_json_model(work_transcript, EditedTranscript)
⋮----
transcript = sanitize_transcript_text(
transcript = transcript.model_copy(
⋮----
out_transcript = (
⋮----
out_script = layout.relatorios_dir / f"{artifact_stem}_edited_script.txt"
⋮----
bus = _bridge_bus_artifacts(
effective_profile = channel_profile or bus["channel_profile"]
aligned_words_path = work / "aligned_words.json"
job = JobState(
job_path = layout.state_dir / f"{artifact_stem}_job_state.json"
⋮----
def _load_work_clips(work: Path) -> list[AtomicClip]
⋮----
transcript_path = work / "transcript.json"
⋮----
raw_clips = payload.get("clips") if isinstance(payload, dict) else None
⋮----
clips: list[AtomicClip] = []
⋮----
except Exception:  # noqa: BLE001 - skip malformed clip
⋮----
"""Write source transcript + edited audio envelope artifacts."""
bus: dict[str, object] = {
⋮----
manifest = json.loads(
⋮----
manifest = {}
⋮----
raw_glossary = manifest.get("glossary")
⋮----
_state_dir = layout.state_dir if layout is not None else output
clips = _load_work_clips(work)
⋮----
source_transcript = planner_reports.build_source_transcript(
out_source = (
⋮----
rms_path = work / "rms_10ms.npy"
⋮----
rms = np.load(rms_path, allow_pickle=False)
except Exception:  # noqa: BLE001 - missing/corrupt rms is optional
rms = None
⋮----
envelope = planner_reports.build_edited_audio_envelope(
out_envelope = (
⋮----
"""Locate a phrase in the pre-cut transcript with clip mapping."""
⋮----
sentences: list[_Sentence] = []
offsets: list[tuple[AtomicClip, int]] = []
global_index = 0
⋮----
words = [
⋮----
media_payload: dict[str, object] = {}
media_path = work / "media.json"
⋮----
media_payload = loaded
⋮----
media_payload = {}
transcript = _Transcript(
matches = _core_locate_phrase(
payload_matches: list[dict[str, object]] = []
⋮----
clip = None
base = 0
⋮----
end_index = candidate_base + len(candidate.words)
⋮----
clip = candidate
base = candidate_base
⋮----
"""Publish a verified export as the shared ``base_export/``."""
⋮----
source = Path(plan.source_path).expanduser()
⋮----
cache_dir = resolve_video_cache_dir(source)
base_export = cache_dir / "base_export"
⋮----
copies = {
⋮----
scene_map_candidates = [work / "scene_map.json"]
⋮----
candidate = Path(str(raw)) if raw else None
⋮----
glossary: list[str] = []
⋮----
manifest_payload = json.loads(
⋮----
raw_glossary = manifest_payload.get("glossary")
⋮----
glossary = [str(term) for term in raw_glossary]
⋮----
glossary = []
⋮----
verify_ok = _verify_passed(plan)
⋮----
except Exception as exc:  # noqa: BLE001 - reported in payload
⋮----
"""Export serializing concurrent exports per ``work_dir``."""
⋮----
_export_started = time.perf_counter()
⋮----
selected = list(dict.fromkeys(targets or DEFAULT_EXPORT_TARGETS))
unsupported = [
⋮----
plan = _load_plan(work)
stem = Path(plan.source_path).stem
⋮----
verify_gate = _verify_gate_payload(plan)
⋮----
outputs: list[dict[str, object]] = []
⋮----
output = Path(output_dir).resolve() if output_dir else work / "exports"
⋮----
def emit(stage: str, current: int, total: int) -> None
⋮----
kdenlive_project_path: Path | None = None
⋮----
def _kdenlive_default_naming() -> bool
⋮----
def ensure_kdenlive_project() -> Path
⋮----
project_path = canonical_final_kdenlive_path(
⋮----
project_path = _resolve_output_path(
⋮----
project_path = work / "_render" / stem / f"{stem}.kdenlive"
⋮----
kdenlive_project_path = project_path
⋮----
def render_via_melt(path: Path, mode: str) -> Any
⋮----
project_path = ensure_kdenlive_project()
⋮----
mode=mode,  # type: ignore[arg-type]
⋮----
code = (
⋮----
path = _resolve_output_path(
⋮----
melt_result = render_via_melt(path, target)
actual_path = Path(str(melt_result.output_path))
info = probe_media(actual_path)
plan_fps = plan.media.fps_num / plan.media.fps_den
expected_frames = _expected_target_frames(
⋮----
except Exception:  # noqa: BLE001 - loudness is advisory
⋮----
checks = {
⋮----
path = ensure_kdenlive_project()
kind = "kdenlive"
⋮----
stage_path = (
⋮----
stage_path = output / "stages" / f"{stem}_cut.kdenlive"
final_path = canonical_final_kdenlive_path(output, stem)
⋮----
validation = nle.validate_nle_file(
⋮----
kind,  # type: ignore[arg-type]
⋮----
validation_payload = asdict(validation)
extra_output_fields: dict[str, object] = {}
⋮----
extra_output_fields = {
⋮----
bridge = _bridge_export_artifacts(
kdenlive_output = next(
⋮----
_stage_raw = str(kdenlive_output.get("stage_path") or "")
_stage_path = Path(_stage_raw) if _stage_raw else None
⋮----
_layout = ensure_project_layout(output)
_dest = _layout.intermediarios_dir / _stage_path.name
⋮----
shared_cache = _publish_shared_base(
⋮----
shared_cache = {
⋮----
def _executable_version(executable: str) -> str
⋮----
completed = run_ffmpeg_safe(
first_line = (completed.stdout or "").splitlines()
⋮----
def _code_mtime() -> str
⋮----
source_dir = Path(__file__).resolve().parent
mtimes = [
⋮----
def _rms_db_from_audio(audio_16k: np.ndarray) -> np.ndarray
⋮----
audio = np.asarray(audio_16k, dtype=np.float64)
frame = 160
usable = (audio.size // frame) * frame
⋮----
frames = audio[:usable].reshape(-1, frame)
rms = np.sqrt(np.mean(frames * frames, axis=1))
db = 20.0 * np.log10(np.maximum(rms, 1e-9))
⋮----
audio_path = temp_dir / "health_vad.wav"
⋮----
audio = load_wav_16k_float32(audio_path)
⋮----
sample_rate = 16000
duration = 1.5
times = np.arange(int(sample_rate * duration)) / sample_rate
carrier = (
envelope = 0.5 * (1.0 - np.cos(2.0 * np.pi * 4.0 * times))
audio = (carrier * (0.2 + 0.8 * envelope)).astype(np.float32)
⋮----
aligner_payload = aligner.aligner_status()
aligner_probe: dict[str, object] | None = None
⋮----
aligner_probe = aligner.probe_aligner()
⋮----
blocking_failures: list[str] = []
⋮----
result: dict[str, object] = {
⋮----
error_code = (
⋮----
temp_root: Path | None = None
temporary_dir: Path | None = None
⋮----
probe_file = work / ".vf_cut_health.tmp"
⋮----
temp_root = work
⋮----
temp_root = Path(tempfile.mkdtemp(prefix="vf-cut-health-"))
⋮----
ffmpeg = find_ffmpeg()
⋮----
ffprobe = find_ffprobe()
⋮----
probe = probe_nvenc()
⋮----
temporary_dir = Path(
vad_status: dict[str, object] = {"ok": False}
⋮----
rms = _rms_db_from_audio(vad_audio)
started = time.perf_counter()
vad_clips = detect_atomic_clips(
inference_ms = (time.perf_counter() - started) * 1000.0
active_frames = sum(
vad_status = {
⋮----
sample = temporary_dir / "health.mp4"
⋮----
elapsed = time.perf_counter() - started
⋮----
def run_self_check() -> dict[str, object]
⋮----
"""Extract media, detect atomic clips and transcribe only speech."""
⋮----
"""Report the shared video cache; clone a verified base if asked.

    With ``output_dir`` set and a verified base cached, clones it
    into the clean ``_dados/`` layout without running Whisper,
    planning or verification again.
    """
⋮----
"""Locate a word/phrase in the pre-cut transcript.

    Returns exact ``clip_id``/word indices plus ``numbered_words``
    so trims can be built without paging the full transcript.
    """
⋮----
"""Return a compact transcript with 40-clip pages by default.

    With ``only_flagged=True`` only clips with flags are returned
    (with ``numbered_words``) and the read state is never touched,
    so ``require_full_read`` in ``cut_plan`` is unaffected.
    """
effective_overlap = min(overlap, max(0, limit - 1))
⋮----
"""Build cut_plan.json and cut_audit.md from the analyzed transcript."""
⋮----
"""Write Kdenlive (default); preview/final render MP4 opt-in via melt."""
⋮----
"""Prove that FFmpeg, ffprobe, NVENC and the MCP subprocess path work."""
⋮----
def main(argv: list[str] | None = None) -> int
⋮----
parser = argparse.ArgumentParser(prog="vf-cut-mcp")
⋮----
args = parser.parse_args(argv)
```

## File: vf-core/src/vf_core/__init__.py
```python
"""vf-core: shared media, transcript and review primitives."""
⋮----
__version__ = "1.17.0"
⋮----
__all__ = [
```
