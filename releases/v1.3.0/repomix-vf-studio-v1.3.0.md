This file is a merged representation of a subset of the codebase, containing files not matching ignore patterns, combined into a single document by Repomix.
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

## Notes
- Some files may have been excluded based on .gitignore rules and Repomix's configuration
- Binary files are not included in this packed representation. Please refer to the Repository Structure section for a complete list of file paths, including binary files
- Files matching these patterns are excluded: releases/**, repomix-*.md
- Files matching patterns in .gitignore are excluded
- Files matching default ignore patterns are excluded
- Content has been compressed - code blocks are separated by ⋮---- delimiter
- Files are sorted by Git change count (files with more changes are at the bottom)

# Directory Structure
````
tools/
  __init__.py
  vf_studio_setup.py
vf-captions/
  src/
    vf_captions/
      __init__.py
      ass_writer.py
      chunker.py
      cli.py
      mcp_server.py
      models.py
      pipeline.py
      presets.py
      setup_local.py
  tests/
    test_captions_phase1_ass.py
    test_captions_phase2_kdenlive_e2e.py
    test_captions_phase3_mcp_cli_setup.py
  AGENTS.md
  instalar_vf_captions.bat
  preparar_pasta_vf_captions.bat
  pyproject.toml
  README.md
vf-core/
  src/
    vf_core/
      __init__.py
      audio.py
      browser.py
      cli.py
      contracts.py
      envelope.py
      ffmpeg.py
      fonts.py
      kdenlive.py
      melt.py
      nvenc.py
      review.py
      setup_local.py
      transcript.py
  tests/
    test_core_phase1_media.py
    test_core_phase2_kdenlive_and_melt.py
    test_core_phase3_transcript_review_cli.py
    test_core_phase4_envelope.py
    test_setup_local.py
    test_studio_setup.py
  instalar_vf_core.bat
  preparar_pasta_vf_core.bat
  pyproject.toml
  README.md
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
      recut.py
      render.py
      setup_local.py
      verify.py
  tests/
    manual/
      recut_validation_report.py
    conftest.py
    test_phase1_asr_media.py
    test_phase3_render.py
    test_phase4_nle_and_mcp.py
    test_phase5_setup_local.py
    test_smoke.py
    test_v11_media_cuda_pyav.py
    test_v11_render_singlepass.py
    test_v12_agents_contract.py
    test_v12_failfast_and_health.py
    test_v12_fps_sync_and_resume.py
    test_v12_mcp_progress_and_e2e.py
    test_v14_e2e_glossary_and_profiles.py
    test_v14_linear_norm_and_glossary.py
    test_v15_phase1_fixture.py
    test_v15_recut_export_target.py
    test_v15_recut_exporter.py
    test_v15_recut_payload.py
    test_v15_risky_cuts_and_qsin.py
    test_v151_media_metadata.py
    test_v20_acoustic.py
    test_v20_golden_benchmark.py
    test_v21_api_cli_and_defaults.py
    test_v30_asr_batches.py
    test_v30_clips.py
    test_v30_e2e_preview_gain.py
    test_v30_mcp_clips.py
    test_v30_models.py
    test_v30_planner_clips.py
    test_v31_fricative_s_protection.py
    test_v31_models_contract.py
    test_v31_no_empty_delete_and_planner.py
    test_v31_read_coverage_gate.py
    test_v31_recut_gate_clips.py
    test_v32_asr_25s_and_rescue.py
    test_v32_long_gaps_and_health.py
    test_v32_models_contract.py
    test_v32_triple_gate_and_trims.py
    test_v33_editorial_guards_and_glossary.py
    test_v33_hallucinations_and_glossary.py
    test_v33_installers_and_cleanup.py
    test_v33_mechanics_and_trims.py
    test_v33_models_contract.py
    test_v33_visual_and_av_offset.py
    test_v34_asr_hallucinations_and_sample.py
    test_v34_gate_guards_caches_and_bats.py
    test_v34_planner_bugs_and_trims.py
    test_v35_clips_and_hotwords_echo.py
    test_v35_gate_and_editorial_guards.py
    test_v35_verify_and_llm_ergonomics.py
    test_v36_export_verify_gate.py
    test_v36_gate_excision_and_continuity.py
    test_v36_verify_and_clips.py
    test_v37_isolated_asr_and_hotwords.py
    test_v37_restart_direction_and_boundaries.py
    test_v37_verify_no_bypass.py
    test_v38_fuzzy_restart_verify_and_guards.py
    test_v38_tail_protection_and_surgical_fade.py
    test_v39_tail_whisper_take_and_repeats.py
    test_v391_stabilization.py
    test_v40_aligner_and_clean_cuts.py
    test_v40_clean_gate_and_verify.py
    test_v41_aligner_gpu_and_inviolable_guards.py
    test_v42_windows_ctc_and_editorial_fixes.py
    test_v43_refactor_and_polish.py
    test_v44_bridge_and_kdenlive26.py
    test_v44_concurrency_and_verify_safety.py
    test_v44_editorial_regression_guards.py
    test_v44_restart_verify_and_valleys.py
  AGENTS.md
  instalar_vf_cut.bat
  preparar_pasta_vf_cut.bat
  pyproject.toml
  README.md
.gitignore
instalar_vf_studio.bat
mcp_registry.json
MIGRATION.md
PLAN-2b-vf-captions.md
preparar_pasta_vf_studio.bat
README.md
````

# Files

## File: tools/__init__.py
````python
"""Workspace-level tooling for vf-studio."""
````

## File: tools/vf_studio_setup.py
````python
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
project = base / str(package["path"])
⋮----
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
temporary = path.with_name(f".{path.name}.tmp")
⋮----
def _mcp_command(root: Path, mcp: dict[str, Any]) -> list[str]
⋮----
project = root / str(mcp["project"])
⋮----
lines = [
⋮----
target = Path(target_dir).expanduser().resolve()
⋮----
selected = [
available = [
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
guides_dir = target / "MCP_GUIDES"
guides: list[str] = []
⋮----
guide = base / str(mcp["guide"])
⋮----
destination = guides_dir / f"{mcp['name']}-AGENTS.md"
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
````

## File: vf-captions/src/vf_captions/__init__.py
````python
"""vf-captions: selective Kdenlive karaoke captions."""
⋮----
__version__ = "1.0.0"
⋮----
__all__ = ["__version__"]
````

## File: vf-captions/src/vf_captions/ass_writer.py
````python
"""Kdenlive 26.08.2-native ASS writer and SRT sidecar."""
⋮----
HighlightMode = Literal["active_word", "karaoke_fill"]
⋮----
def escape_ass_text(text: str) -> str
⋮----
"""Escape ASS control characters and literal line breaks."""
escaped = (
⋮----
def format_ass_time(seconds: float) -> str
⋮----
total_cs = int(round(max(0.0, seconds) * 100.0))
⋮----
def format_srt_time(seconds: float) -> str
⋮----
total_ms = int(round(max(0.0, seconds) * 1000.0))
⋮----
text = word.text.upper() if chunk.preset.uppercase else word.text
⋮----
groups: dict[int, list[CaptionWordTiming]] = {}
⋮----
events: list[tuple[float, float, str, str]] = []
⋮----
lines = _line_groups(chunk)
⋮----
rendered_lines: list[str] = []
⋮----
parts: list[str] = []
⋮----
text = _rendered_word(word, chunk)
⋮----
color = chunk.preset.active_ass_color
⋮----
color = chunk.preset.primary_ass_color
⋮----
start = active.start_sec
end = max(active.end_sec, start + 0.01)
⋮----
lines: list[str] = []
⋮----
centis = max(1, int(round((word.end_sec - word.start_sec) * 100)))
⋮----
def _style_line(chunk: CaptionChunk, highlight_mode: HighlightMode) -> str
⋮----
preset = chunk.preset
⋮----
primary = preset.active_ass_color
secondary = preset.primary_ass_color
⋮----
primary = preset.primary_ass_color
⋮----
bold = "-1" if preset.bold else "0"
⋮----
events = _karaoke_events(chunks)
⋮----
events = _active_word_events(chunks)
⋮----
presets: list[CaptionChunk] = []
seen: set[str] = set()
⋮----
canvas = chunks[0].preset
styles = "\n".join(
default_styles = ",".join(chunk.preset.name for chunk in presets)
dialogues = "\n".join(
⋮----
def render_srt(chunks: Sequence[CaptionChunk]) -> str
⋮----
blocks: list[str] = []
⋮----
lines = [
⋮----
def _atomic_write(path: Path, text: str) -> None
⋮----
target = Path(path)
⋮----
temporary = target.with_name(
⋮----
ass_text = render_ass(chunks, highlight_mode)
srt_text = render_srt(chunks)
⋮----
def validate_ass_file(path: Path) -> bool
⋮----
text = Path(path).read_text(encoding="utf-8-sig")
⋮----
required = (
````

## File: vf-captions/src/vf_captions/chunker.py
````python
"""Selective word-range chunking for karaoke captions."""
⋮----
MIN_WORD_SEC = 0.06
MIN_WORD_CS_SEC = 0.01
⋮----
parsed = [
ordered = sorted(parsed, key=lambda item: item.start_sec)
⋮----
update: dict[str, object] = {}
⋮----
text = sentence.text.strip()
⋮----
tokens = text.split()
total_chars = sum(len(token) for token in tokens) or 1
start = sentence.edited_start_sec
end = sentence.edited_end_sec
duration = max(0.0, end - start)
result: list[tuple[str, float, float]] = []
elapsed = 0.0
⋮----
share = len(token) / total_chars * duration
word_start = start + elapsed
⋮----
selected: list[tuple[str, float, float, CaptionStylePreset]] = []
⋮----
midpoint = (start + end) / 2.0
chosen = _chosen_range(midpoint, ranges)
⋮----
style = resolve_preset(
⋮----
normalised: list[tuple[str, float, float, CaptionStylePreset]] = []
previous_end = 0.0
⋮----
start = max(start, previous_end)
end = max(end, start + MIN_WORD_SEC)
⋮----
next_start = selected[index + 1][1]
end = min(end, max(start + MIN_WORD_CS_SEC, next_start))
⋮----
end = start + MIN_WORD_CS_SEC
⋮----
previous_end = end
⋮----
"""Filter transcript words by ranges and group them into caption chunks."""
project_width = width or transcript.width
project_height = height or transcript.height
parsed_ranges = _normalise_ranges(ranges)
⋮----
parsed_ranges = [
selected = _selected_words(
normalised = _normalise_words(selected)
⋮----
chunks: list[CaptionChunk] = []
current_words: list[CaptionWordTiming] = []
current_style: CaptionStylePreset | None = None
line_index = 0
line_words = 0
line_chars = 0
⋮----
def flush() -> None
⋮----
current_words = []
current_style = None
⋮----
current_style = style
separator = 1 if line_words > 0 else 0
line_too_long = (
````

## File: vf-captions/src/vf_captions/cli.py
````python
"""Command line interface for vf-captions."""
⋮----
def _parse_range(raw: str) -> dict[str, Any]
⋮----
parts = raw.split(":")
⋮----
payload: dict[str, Any] = {
⋮----
def _print(payload: dict[str, Any]) -> int
⋮----
def main(argv: list[str] | None = None) -> int
⋮----
parser = argparse.ArgumentParser(prog="vf-captions")
subparsers = parser.add_subparsers(dest="command", required=True)
⋮----
presets_parser = subparsers.add_parser("presets")
⋮----
generate_parser = subparsers.add_parser("generate")
⋮----
render_parser = subparsers.add_parser("render")
⋮----
args = parser.parse_args(argv)
⋮----
ranges = [
⋮----
glossary = [
````

## File: vf-captions/src/vf_captions/mcp_server.py
````python
"""FastMCP server for selective Kdenlive captions."""
⋮----
mcp = FastMCP("vf-captions", version=__version__)
⋮----
_FIX_HINTS = {
⋮----
def _error_code(exc: Exception) -> str
⋮----
message = str(exc)
⋮----
def _tool_error(fn: Callable[..., Any], exc: Exception) -> dict[str, Any]
⋮----
code = _error_code(exc)
⋮----
def tool_guard(fn: Callable[..., Any]) -> Callable[..., Any]
⋮----
signature = inspect.signature(fn)
⋮----
@wraps(fn)
    def guarded(*args: Any, **kwargs: Any) -> dict[str, Any]
⋮----
guarded.__signature__ = signature  # type: ignore[attr-defined]
⋮----
def _health_payload() -> dict[str, Any]
⋮----
ffmpeg: str | None = None
ffprobe: str | None = None
nvenc_payload: dict[str, object] | None = None
⋮----
ffmpeg = find_ffmpeg()
⋮----
ffprobe = find_ffprobe()
⋮----
nvenc_payload = asdict(probe_nvenc())
⋮----
melt = find_melt()
⋮----
def run_self_check() -> dict[str, Any]
⋮----
"""Return the health payload used by installers and setup_local."""
⋮----
@tool_guard
def captions_health_impl(work_dir: str = "") -> dict[str, Any]
⋮----
"""Report FFmpeg, melt, NVENC, fonts, ASR and package versions."""
⋮----
@mcp.tool
def captions_health(work_dir: str = "") -> dict[str, Any]
⋮----
"""List the six caption presets, optionally filtered by orientation."""
presets = list_presets(orientation)
⋮----
"""Generate a Kdenlive-first caption project without intermediate MP4."""
result = generate_captions_project(
⋮----
"""Render a caption .kdenlive to MP4 explicitly via melt."""
result = render_captions_kdenlive(
⋮----
def main(argv: list[str] | None = None) -> int
⋮----
parser = argparse.ArgumentParser(prog="vf-captions-mcp")
⋮----
args = parser.parse_args(argv)
⋮----
payload = run_self_check()
````

## File: vf-captions/src/vf_captions/models.py
````python
"""Pydantic contracts for selective caption generation."""
⋮----
class CaptionRange(BaseModel)
⋮----
model_config = ConfigDict(extra="forbid")
⋮----
start_sec: float = Field(ge=0.0)
end_sec: float = Field(gt=0.0)
preset: str = ""
⋮----
@model_validator(mode="after")
    def _check_bounds(self) -> CaptionRange
⋮----
class CaptionWordTiming(BaseModel)
⋮----
text: str = Field(
⋮----
end_sec: float = Field(ge=0.0)
line_index: int = Field(default=0, ge=0)
⋮----
@model_validator(mode="after")
    def _check_bounds(self) -> CaptionWordTiming
⋮----
class CaptionChunk(BaseModel)
⋮----
words: list[CaptionWordTiming] = Field(min_length=1)
⋮----
preset: CaptionStylePreset
⋮----
@model_validator(mode="after")
    def _check_bounds(self) -> CaptionChunk
⋮----
class CaptionPlan(BaseModel)
⋮----
schema_version: Literal[1] = 1
source_video: str = ""
width: int = Field(gt=0)
height: int = Field(gt=0)
fps_num: int = Field(default=30, gt=0)
fps_den: int = Field(default=1, gt=0)
preset: str = "auto"
highlight_mode: Literal["active_word", "karaoke_fill"] = "active_word"
chunks: list[CaptionChunk] = Field(default_factory=list)
dialogue_count: int = Field(default=0, ge=0)
⋮----
class CaptionGenerateResult(BaseModel)
⋮----
kdenlive_path: str = ""
ass_path: str = ""
srt_path: str = ""
manifest_path: str = ""
job_state_path: str = ""
caption_plan_path: str = ""
preset_used: str = ""
chunk_count: int = Field(default=0, ge=0)
⋮----
transcript_origin: str = ""
````

## File: vf-captions/src/vf_captions/pipeline.py
````python
"""Kdenlive-first caption pipeline with opt-in MP4 rendering."""
⋮----
HighlightMode = Literal["active_word", "karaoke_fill"]
⋮----
def _resolve_path(base: Path, raw: str) -> Path
⋮----
path = Path(raw).expanduser()
⋮----
raw = (
⋮----
path = _resolve_path(job_path.parent, raw)
⋮----
transcript = read_json_model(path, EditedTranscript)
⋮----
base_path = _resolve_path(
base = read_json_model(base_path, BaseTimeline)
⋮----
name = project_name
⋮----
name = name[: -len(".kdenlive")]
⋮----
job = read_json_model(job_path, JobState)
update: dict[str, str] = {}
⋮----
value = getattr(job, field)
⋮----
copied = job.model_copy(update=update)
target = output_dir / job_path.name
⋮----
base = base_timeline_from_video(video_path)
base_path = output_dir / "base_timeline.json"
⋮----
job = JobState(
job_path = output_dir / "job_state.json"
⋮----
names: list[str] = []
⋮----
name = chunk.preset.name
⋮----
output = Path(output_dir)
⋮----
job_path = _prepare_job_copy(
⋮----
video = Path(str(video_path)).expanduser().resolve()
⋮----
chunks = build_caption_chunks(
stem = _project_stem(job, project_name)
kdenlive_path = output / f"{stem}.kdenlive"
ass_path = Path(str(kdenlive_path) + ".ass")
srt_path = output / f"{stem}.srt"
⋮----
total_dialogues = dialogue_count(chunks, highlight_mode)
first_start = chunks[0].start_sec
last_end = chunks[-1].end_sec
caption_plan = CaptionPlan(
plan_path = output / "assets" / "captions" / "captions_plan.json"
⋮----
manifest = StageManifest(
manifest_path = output / "manifests" / "captions.json"
⋮----
project = Path(kdenlive_path)
output = (
````

## File: vf-captions/src/vf_captions/presets.py
````python
"""Caption style presets for 16:9 and 9:16 Kdenlive projects."""
⋮----
ASS_COLOR_PATTERN = r"^&H[0-9A-Fa-f]{8}$"
⋮----
class CaptionStylePreset(BaseModel)
⋮----
model_config = ConfigDict(extra="forbid", frozen=True)
⋮----
name: str = Field(min_length=1)
orientation: Literal["16:9", "9:16"]
width: int = Field(gt=0)
height: int = Field(gt=0)
font_name: str = Field(min_length=1)
font_size: int = Field(gt=0)
bold: bool = False
uppercase: bool = False
primary_ass_color: str = Field(pattern=ASS_COLOR_PATTERN)
active_ass_color: str = Field(pattern=ASS_COLOR_PATTERN)
back_ass_color: str = Field(
border_style: int = Field(default=1, ge=1, le=3)
outline: float = Field(default=2.0, ge=0.0)
shadow: float = Field(default=1.0, ge=0.0)
alignment: int = Field(default=2, ge=1, le=9)
margin_v: int = Field(default=76, ge=0)
margin_l: int = Field(default=140, ge=0)
margin_r: int = Field(default=140, ge=0)
max_words_per_line: int = Field(default=6, gt=0)
max_lines: int = Field(default=2, gt=0)
max_chars_per_line: int = Field(default=42, gt=0)
⋮----
PRESETS: dict[str, CaptionStylePreset] = {
⋮----
presets = list(PRESETS.values())
⋮----
_FONT_ALIASES = {
⋮----
def _font_roots() -> list[Path]
⋮----
home = Path.home()
⋮----
def _installed_font_keys() -> set[str]
⋮----
keys: set[str] = set()
⋮----
def _font_available(name: str, installed: set[str]) -> bool
⋮----
key = name.casefold().replace(" ", "").replace("-", "")
aliases = _FONT_ALIASES.get(key, (key,))
⋮----
def preset_fonts_status() -> dict[str, bool]
⋮----
installed = _installed_font_keys()
names = {"Arial", "Segoe UI", "Impact"}
````

## File: vf-captions/src/vf_captions/setup_local.py
````python
"""Register vf-captions in a local OpenCode workspace, never globally."""
⋮----
class SetupError(RuntimeError)
⋮----
"""Raised when local caption registration cannot proceed safely."""
⋮----
def _global_config_dirs() -> list[Path]
⋮----
roots = [(Path.home() / ".config" / "opencode").resolve()]
appdata = os.environ.get("APPDATA")
⋮----
def _project_root() -> Path | None
⋮----
pyproject = parent / "pyproject.toml"
⋮----
text = pyproject.read_text(encoding="utf-8")
⋮----
def _mcp_command() -> list[str]
⋮----
root = _project_root()
⋮----
def _guide_source() -> Path
⋮----
repository_guide = Path(__file__).resolve().parents[2] / "AGENTS.md"
⋮----
packaged_guide = Path(__file__).resolve().parent / "AGENTS.md"
⋮----
def _read_config(path: Path) -> dict[str, Any]
⋮----
text = path.read_text(encoding="utf-8-sig")
⋮----
payload = json.loads(text)
⋮----
def _write_config(path: Path, payload: dict[str, Any]) -> None
⋮----
"""Register the vf-captions MCP server in ``target_dir/opencode.json``."""
target = Path(target_dir).expanduser().resolve()
⋮----
config_path = target / "opencode.json"
backup_path = target / "opencode.json.bak"
warnings: list[str] = []
backup: str | None = None
⋮----
payload = _read_config(config_path)
mcp_config = payload.get("mcp")
⋮----
mcp_config = {}
⋮----
backup = str(backup_path.resolve())
⋮----
payload = {
mcp_config = payload["mcp"]
⋮----
existing = mcp_config.get("vf-captions")
entry: dict[str, Any] = (
environment = entry.get("environment")
⋮----
environment = dict(environment)
⋮----
environment = {}
⋮----
guide_source = _guide_source()
agents_path = target / "AGENTS.md"
guide_path = target / "VF_CAPTIONS_GUIDE.md"
agents_created: str | None = None
guide_created: str | None = None
⋮----
agents_created = str(agents_path.resolve())
⋮----
guide_created = str(guide_path.resolve())
⋮----
check = run_self_check() if self_check else None
⋮----
def main(argv: list[str] | None = None) -> int
⋮----
parser = argparse.ArgumentParser(prog="vf-captions-setup-local")
⋮----
args = parser.parse_args(argv)
⋮----
summary = run(
````

## File: vf-captions/tests/test_captions_phase1_ass.py
````python
edited_words = [
sentence = EditedSentence(
⋮----
def test_caption_models_and_range_validation() -> None
⋮----
valid = CaptionRange(start_sec=1.0, end_sec=2.0)
⋮----
def test_presets_exact_values_and_auto() -> None
⋮----
bold = PRESETS["yt_bold_karaoke"]
⋮----
short = PRESETS["short_opus_yellow"]
⋮----
box = PRESETS["yt_minimal_box"]
⋮----
status = preset_fonts_status()
⋮----
def test_captions_do_not_import_vf_cut() -> None
⋮----
source_dir = Path(vf_captions.__file__).parent
⋮----
tree = ast.parse(path.read_text(encoding="utf-8"))
⋮----
modules: list[str] = []
⋮----
modules = [alias.name for alias in node.names]
⋮----
modules = [node.module]
⋮----
def test_range_selectivity_and_preset_override() -> None
⋮----
transcript = _transcript(
chunks = build_caption_chunks(
words = [
⋮----
overridden = build_caption_chunks(
preset_names = {
⋮----
overridden_words = {
⋮----
def _dialogue_rows(ass_text: str) -> list[list[str]]
⋮----
def _ass_seconds(value: str) -> float
⋮----
def test_active_word_events_are_sequential_and_kdenlive_ready() -> None
⋮----
ass_text = render_ass(chunks, "active_word")
rows = _dialogue_rows(ass_text)
⋮----
def test_karaoke_fill_preserves_accents_and_srt() -> None
⋮----
transcript = _transcript(words)
⋮----
ass_text = render_ass(chunks, "karaoke_fill")
⋮----
srt_text = render_srt(chunks)
⋮----
def test_escape_and_empty_events(tmp_path: Path) -> None
⋮----
transcript = _transcript([("{chaves}", 1.0, 1.5)])
chunks = build_caption_chunks(transcript, preset="yt_clean")
ass_text = render_ass(chunks)
⋮----
outside = build_caption_chunks(
⋮----
ass_path = tmp_path / "empty.ass"
srt_path = tmp_path / "empty.srt"
⋮----
def test_long_timestamps_and_write_validation(tmp_path: Path) -> None
⋮----
transcript = _transcript([("ok", 0.0, 0.5)])
⋮----
ass_path = tmp_path / "captions.ass"
srt_path = tmp_path / "captions.srt"
⋮----
raw = ass_path.read_bytes()
⋮----
invalid = tmp_path / "invalid.ass"
⋮----
def test_minimum_word_duration_and_fallback_distribution() -> None
⋮----
transcript = _transcript([("curta", 1.0, 1.0)])
⋮----
word = chunks[0].words[0]
⋮----
fallback_sentence = EditedSentence(
fallback = EditedTranscript(
fallback_chunks = build_caption_chunks(
fallback_words = [
````

## File: vf-captions/tests/test_captions_phase2_kdenlive_e2e.py
````python
ffmpeg = find_ffmpeg()
⋮----
sentence = EditedSentence(
⋮----
duration = 60
profile = KdenliveProfile(
asset = KdenliveAsset(
clips = [
⋮----
video = _make_video(
work = tmp_path / "work 2b"
⋮----
base = _base_timeline(video)
base_path = work / "base_timeline.json"
⋮----
words = [
transcript = _transcript(
transcript_path = work / "edited_transcript.json"
⋮----
job = JobState(
job_path = work / "job_state.json"
⋮----
raw = tmp_path / f"frame-{seconds:.2f}.rgb"
⋮----
data = np.frombuffer(raw.read_bytes(), dtype=np.uint8)
⋮----
diff = np.abs(
⋮----
result = generate_captions_project(
⋮----
report = validate_kdenlive_file(Path(result.kdenlive_path))
⋮----
plan = read_json_model(
⋮----
selected = {
⋮----
job = read_json_model(Path(result.job_state_path), JobState)
⋮----
original = read_json_model(work / "job_state.json", JobState)
⋮----
generated_job = read_json_model(
baseline_job = JobState(
baseline_job_path = tmp_path / "baseline_job.json"
⋮----
baseline_project = compile_envelope_kdenlive(
baseline_mp4 = tmp_path / "baseline.mp4"
caption_mp4 = tmp_path / "captions_render.mp4"
⋮----
baseline_duration = probe_media(baseline_mp4).duration_sec
⋮----
outside = (0.4, 3.6)
inside = (1.5, 2.5)
⋮----
baseline_frame = _extract_rgb(
caption_frame = _extract_rgb(
⋮----
word_one = _extract_rgb(
word_two = _extract_rgb(
⋮----
transcript_path = tmp_path / "vertical_transcript.json"
⋮----
output = tmp_path / "vertical out"
⋮----
ass_text = Path(result.ass_path).read_text(encoding="utf-8")
⋮----
rendered = render_captions_kdenlive(
````

## File: vf-captions/AGENTS.md
````markdown
# vf-captions v1.0 — Legendas karaoke Kdenlive-first

Você opera o `vf-captions` via MCP. O padrão é **modo `2b`**: trabalhe sobre
`job_state.json` + `edited_transcript.json` e **não gere MP4**.

## Pergunta única no início

Confirme apenas: pasta do projeto (`job_state.json`) ou vídeo avulso, ranges
seletivos (`1.0:3.0`, opcional `:preset`), orientação (16:9/9:16) e se quer
`active_word` (padrão) ou `karaoke_fill`.

## Fluxo obrigatório

1. `captions_health`: confira FFmpeg/ffprobe, `melt_ok`, fontes e ASR.
2. `captions_presets`: escolha `yt_*` (16:9) ou `short_*` (9:16). Use `auto`
   quando não houver preferência.
3. `captions_generate`:
   - modo `2b`: informe `job_state_path`;
   - vídeo avulso: informe `video_path` (e `transcript_path` se existir);
   - `ranges` seletivos; fora deles nenhuma legenda é emitida;
   - `highlight_mode="active_word"` ou `"karaoke_fill"`;
   - `preset="auto"`, `max_words_per_line`/`max_lines`/`uppercase` opcionais.
4. Confira no retorno: `kdenlive_path`, `ass_path`, `srt_path`,
   `preset_used`, `chunk_count`, `dialogue_count` e `job_state_path`.
5. Só gere MP4 se o usuário pedir explicitamente:
   `captions_render` com `mode="preview"` ou `"final"` e `use_nvenc`.

## Regras

- **Nunca** chame `captions_render` no fluxo normal; `2b` não cria `.mp4`.
- Legenda é seletiva por `ranges`; não invente ranges sem o usuário pedir.
- 16:9: `yt_clean`, `yt_bold_karaoke`, `yt_minimal_box`.
- 9:16: `short_opus_yellow`, `short_opus_green`, `short_clean_white`.
- Não sobrescreva `AGENTS.md` existente do `vf-cut`; use o guia local.
- Preserve `opencode.json` local; nunca altere o config global.
- `captions_generate` atualiza `job_state.json` adicionando `captions` sem
  remover `cut`/`broll`/outros manifestos.
- Em erro, use `error_code`/`fix_hint`; não apague artefatos.
- Ao terminar, mostre paths gerados, preset, ranges, contagem de chunks e
  diálogos, e se o render foi opt-in.
````

## File: vf-captions/pyproject.toml
````toml
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project]
name = "vf-captions"
version = "1.0.0"
description = "Kdenlive-native selective karaoke captions for VF Studio"
requires-python = ">=3.11"
dependencies = [
    "fastmcp>=2.12,<3",
    "numpy>=1.26",
    "pydantic>=2.8",
    "vf-core",
]

[project.optional-dependencies]
asr = ["vf-core[asr]"]

[dependency-groups]
dev = [
    "pytest>=8.3",
    "ruff>=0.8",
]

[project.scripts]
vf-captions = "vf_captions.cli:main"
vf-captions-mcp = "vf_captions.mcp_server:main"

[tool.uv.sources]
vf-core = { path = "../vf-core", editable = true }

[tool.hatch.build.targets.wheel]
packages = ["src/vf_captions"]

[tool.hatch.build.targets.wheel.force-include]
"AGENTS.md" = "vf_captions/AGENTS.md"

[tool.pytest.ini_options]
testpaths = ["tests"]
addopts = "-q"
markers = [
    "integration: tests that require melt or long media jobs",
]

[tool.ruff]
line-length = 100
target-version = "py311"
src = ["src", "tests"]

[tool.ruff.lint]
select = ["E", "F", "I", "UP", "B"]

[tool.ruff.lint.isort]
known-first-party = ["vf_captions"]
````

## File: vf-core/src/vf_core/audio.py
````python
"""Loudness measurement, two-pass normalization and WAV reading."""
⋮----
def _extract_last_json(text: str) -> dict[str, object]
⋮----
start = text.rfind("{")
end = text.rfind("}")
⋮----
payload = json.loads(text[start : end + 1])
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
cleaned: list[Path] = []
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
````

## File: vf-core/src/vf_core/browser.py
````python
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
````

## File: vf-core/src/vf_core/envelope.py
````python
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
av_group_key = str(meta.get("av_group_key") or entry.asset_id)
⋮----
def _next_track_number(existing: set[str], prefix: str) -> int
⋮----
numbers = [
⋮----
buckets: list[tuple[KdenliveTrackSpec, list[tuple[int, int]]]] = []
⋮----
asset_id = _unique_id(
entry_kind = _asset_kind(entry) or kind
⋮----
end = start + duration
clip = _clip_from_entry(
target: KdenliveTrackSpec | None = None
⋮----
target = track
⋮----
number = _next_track_number(existing_names, prefix)
name = f"{prefix}{number}"
⋮----
target = KdenliveTrackSpec(
⋮----
def _asset_kind(entry: AssetEntry) -> Literal["video", "audio", "image"] | None
⋮----
"""Compile a cumulative Kdenlive project from a JobState envelope."""
⋮----
base = _load_base_timeline(job, job_path)
assets = [asset.model_copy(deep=True) for asset in base.assets]
tracks = [track.model_copy(deep=True) for track in base.tracks]
used_asset_ids = {asset.asset_id for asset in assets}
existing_names = {track.name for track in tracks}
subtitle_ass_path = ""
video_entries: list[tuple[str, AssetEntry]] = []
audio_entries: list[tuple[str, AssetEntry]] = []
⋮----
manifest_path = _resolve_from_job(job_path, raw_manifest)
⋮----
manifest = read_json_model(manifest_path, StageManifest)
stage = manifest.stage
approved = [
⋮----
subtitle = next(
⋮----
subtitle_ass_path = str(
⋮----
assets_out: list[KdenliveAsset] = []
audio_tracks = _allocate_tracks(
⋮----
assets_out = []
video_tracks = _allocate_tracks(
⋮----
spec = KdenliveProjectSpec(
````

## File: vf-core/src/vf_core/fonts.py
````python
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
target_dir = Path(work_dir) / "fonts"
⋮----
available: dict[str, Path] = {}
⋮----
copied = 0
seen: set[str] = set()
⋮----
key = name.casefold()
⋮----
source = available.get(key)
⋮----
destination = target_dir / source.name
````

## File: vf-core/src/vf_core/melt.py
````python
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
popen_kwargs: dict[str, object] = {
⋮----
process = subprocess.Popen(
⋮----
**popen_kwargs,  # type: ignore[arg-type]
⋮----
deadline = time.monotonic() + timeout
stderr = ""
⋮----
remaining = deadline - time.monotonic()
⋮----
def _profile_fps(project_path: Path) -> tuple[int, int]
⋮----
profile = ET.parse(project_path).getroot().find("profile")
⋮----
fps_num = int(profile.get("frame_rate_num", "25"))
fps_den = int(profile.get("frame_rate_den", "1"))
⋮----
probe = probe_nvenc()
⋮----
"""Render a validated Kdenlive project to MP4 through melt."""
project = Path(project_path).resolve()
validation = validate_kdenlive_file(project)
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
````

## File: vf-core/src/vf_core/setup_local.py
````python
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
def run(target_dir: str | Path, *, create: bool = False) -> dict[str, Any]
⋮----
target = Path(target_dir).expanduser().resolve()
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
args = parser.parse_args(argv)
⋮----
summary = run(args.target_dir, create=args.create)
````

## File: vf-core/tests/test_core_phase3_transcript_review_cli.py
````python
ROOT = Path(__file__).resolve().parents[1]
⋮----
ffmpeg = find_ffmpeg()
output = tmp_path / name
command = [
⋮----
def _transcript(video: Path, *, text: str = "ola mundo") -> EditedTranscript
⋮----
words = [
sentence = EditedSentence(
⋮----
def test_discover_transcript_path_precedence(tmp_path: Path) -> None
⋮----
video = tmp_path / "clip.mp4"
⋮----
specific = tmp_path / "clip_edited_transcript.json"
generic = tmp_path / "edited_transcript.json"
work = tmp_path / "work" / "edited_transcript.json"
⋮----
explicit = tmp_path / "explicit.json"
⋮----
transcript = _transcript(video)
path = tmp_path / "clip_edited_transcript.json"
⋮----
def unexpected_factory() -> object
⋮----
def test_resolve_transcript_error_contracts(tmp_path: Path) -> None
⋮----
invalid = tmp_path / "clip_edited_transcript.json"
⋮----
class _FakeModel
⋮----
def __init__(self) -> None
⋮----
segment = SimpleNamespace(
⋮----
video = _make_mp4(tmp_path)
model = _FakeModel()
work = tmp_path / "work"
⋮----
words = transcript.sentences[0].words
⋮----
with_audio = _make_mp4(tmp_path, name="with_audio.mp4")
⋮----
silent = _make_mp4(tmp_path, name="silent.mp4", audio=False)
⋮----
project = tmp_path / "project"
⋮----
items = [
output = build_review_html(project, items)
text = output.read_text(encoding="utf-8")
⋮----
clip = project / "clip.mp4"
⋮----
def _raise_relpath(*args: object, **kwargs: object) -> str
⋮----
output = build_review_html(
⋮----
transcript = _transcript(
transcript_path = tmp_path / "source_edited_transcript.json"
⋮----
output = tmp_path / "checks" / "transcript_check.html"
result = build_transcript_check_html(
text = result.read_text(encoding="utf-8")
⋮----
def test_public_api_reexports() -> None
⋮----
health = subprocess.run(
⋮----
health_payload = json.loads(health.stdout)
⋮----
output = tmp_path / "transcript_check.html"
check = subprocess.run(
⋮----
payload = json.loads(check.stdout)
⋮----
def test_cli_check_transcript_error_code(tmp_path: Path) -> None
⋮----
result = subprocess.run(
⋮----
payload = json.loads(result.stdout)
⋮----
def test_cli_render_kdenlive_invalid_project(tmp_path: Path) -> None
⋮----
source = tmp_path / "source.mp4"
⋮----
spec = KdenliveProjectSpec(
output = compile_kdenlive_project(
````

## File: vf-core/tests/test_core_phase4_envelope.py
````python
def _profile() -> KdenliveProfile
⋮----
def _base_timeline(tmp_path: Path) -> tuple[BaseTimeline, Path]
⋮----
source = tmp_path / "source.mp4"
⋮----
profile = _profile()
asset = KdenliveAsset(
clips = [
timeline = BaseTimeline(
path = tmp_path / "base_timeline.json"
⋮----
def _ass_file(tmp_path: Path) -> Path
⋮----
path = tmp_path / "captions.ass"
⋮----
job = JobState(
path = tmp_path / "job_state.json"
⋮----
path = tmp_path / "manifests" / name
⋮----
def _make_mp4(tmp_path: Path, name: str = "video.mp4") -> Path
⋮----
ffmpeg = find_ffmpeg()
output = tmp_path / name
⋮----
def _make_audio_only(tmp_path: Path) -> Path
⋮----
path = tmp_path / "audio.wav"
⋮----
video = _make_mp4(tmp_path)
timeline = base_timeline_from_video(video)
⋮----
source = Path(str(_timeline.source_video))
ass = _ass_file(tmp_path)
manifest = _manifest(
manifest_path = _write_manifest(
⋮----
output = tmp_path / "envelope.kdenlive"
⋮----
report = validate_kdenlive_file(output)
⋮----
root = ET.parse(output).getroot()
main_bin = root.find("playlist[@id='main_bin']")
⋮----
sequence = next(
groups = sequence.find(
⋮----
output = tmp_path / "fallback.kdenlive"
⋮----
source = Path(timeline.source_video)
broll_path = tmp_path / "manifests" / "broll.json"
⋮----
manifest_path = tmp_path / "manifests" / "captions.json"
kdenlive_path = tmp_path / "captions.kdenlive"
updated = upsert_stage_manifest(
⋮----
again = upsert_stage_manifest(
⋮----
ignored = tmp_path / "ignored.mp4"
⋮----
approved = tmp_path / "approved.mp4"
⋮----
broll = _manifest(
captions = _manifest(
broll_path = _write_manifest(tmp_path, "broll.json", broll)
captions_path = _write_manifest(
⋮----
output = tmp_path / "filtered.kdenlive"
⋮----
output = tmp_path / "empty_captions.kdenlive"
⋮----
first = tmp_path / "first.mp4"
⋮----
second = tmp_path / "second.mp4"
⋮----
third = tmp_path / "third.mp4"
⋮----
audio_path = tmp_path / "music.wav"
⋮----
audio = _manifest(
⋮----
audio_manifest_path = _write_manifest(
⋮----
output = tmp_path / "layered.kdenlive"
⋮----
services = {
⋮----
def test_public_envelope_api() -> None
````

## File: vf-core/tests/test_setup_local.py
````python
def test_setup_local_creates_workspace(tmp_path) -> None
⋮----
target = tmp_path / "projeto"
⋮----
summary = setup_local.run(target, create=True)
⋮----
payload = json.loads((target / "vf_core.json").read_text(encoding="utf-8"))
⋮----
def test_setup_local_requires_create(tmp_path) -> None
⋮----
def test_setup_local_refuses_global_opencode_config() -> None
````

## File: vf-core/tests/test_studio_setup.py
````python
REPO_ROOT = Path(__file__).resolve().parents[2]
⋮----
from tools import vf_studio_setup  # noqa: E402
⋮----
def _fake_workspace(tmp_path: Path) -> Path
⋮----
root = tmp_path / "vf-studio"
⋮----
project = root / name
⋮----
guide_path = root / guide
⋮----
def test_registry_has_all_packages_and_mcps() -> None
⋮----
registry = vf_studio_setup.load_registry(REPO_ROOT)
package_names = {
⋮----
extras = {
⋮----
def test_sync_and_health_commands_cover_all_packages() -> None
⋮----
commands: list[list[str]] = []
⋮----
sync_commands = [
health_commands = [
⋮----
home = tmp_path / "home"
⋮----
workspace = _fake_workspace(tmp_path)
target = tmp_path / "project"
⋮----
summary = vf_studio_setup.register_mcps(
⋮----
payload = json.loads(
⋮----
entry = payload["mcp"]["vf-captions"]
⋮----
second = vf_studio_setup.register_mcps(
⋮----
summary = vf_studio_setup.create_quick_test(workspace)
⋮----
result = vf_studio_setup.install_all(
⋮----
global_dir = home / ".config" / "opencode"
⋮----
def test_unified_bats_and_wrappers_contract() -> None
⋮----
installer = (REPO_ROOT / "instalar_vf_studio.bat").read_text(
preparer = (
lowered = installer.lower()
⋮----
prepared = preparer.lower()
⋮----
install_wrapper = (
prepare_wrapper = (
````

## File: vf-core/pyproject.toml
````toml
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project]
name = "vf-core"
version = "1.0.0"
description = "Shared media, transcript and review primitives for VF tools"
readme = "README.md"
requires-python = ">=3.11"
dependencies = [
    "numpy>=1.26",
    "pydantic>=2.8",
]

[project.optional-dependencies]
asr = ["faster-whisper>=1.1"]

[dependency-groups]
dev = [
    "pytest>=8.3",
    "ruff>=0.8",
]

[project.scripts]
vf-core = "vf_core.cli:main"

[tool.hatch.build.targets.wheel]
packages = ["src/vf_core"]

[tool.pytest.ini_options]
testpaths = ["tests"]
addopts = "-q"

[tool.ruff]
line-length = 100
target-version = "py311"
src = ["src", "tests"]

[tool.ruff.lint]
select = ["E", "F", "I", "UP", "B"]

[tool.ruff.lint.isort]
known-first-party = ["vf_core"]
````

## File: vf-cut/src/vf_cut/__init__.py
````python
"""vf-cut: standalone AI rough-cut engine."""
⋮----
__version__ = "4.4.1"
````

## File: vf-cut/src/vf_cut/acoustic.py
````python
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
````

## File: vf-cut/src/vf_cut/aligner.py
````python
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
temporary = path.with_name(path.name + ".tmp")
⋮----
"""Align only clips that will receive trims; preserve all other clips."""
⋮----
result = [clip.model_copy(deep=True) for clip in clips]
selected = {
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
````

## File: vf-cut/src/vf_cut/asr.py
````python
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
def _detect_internal_restart(text: str) -> bool
⋮----
"""Return True when a repeated phrase restarts after a pause marker."""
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
tokens = _normalize_tokens(text)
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
"""Sample three real speech windows without persisting ASR output."""
⋮----
speech = [
⋮----
anchors = sorted(
max_slice_samples = int(round(max_slice_sec * ASR_SAMPLE_RATE))
max_total_samples = max_slice_samples * 3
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
````

## File: vf-cut/src/vf_cut/benchmark.py
````python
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
````

## File: vf-cut/src/vf_cut/cli.py
````python
"""Thin command-line entrypoint for vf-cut."""
⋮----
def _json(value: object) -> str
⋮----
def _parse_json(value: str, label: str) -> Any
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
analyze = subparsers.add_parser("analyze")
⋮----
plan = subparsers.add_parser("plan")
⋮----
export = subparsers.add_parser("export")
⋮----
def main(argv: list[str] | None = None) -> int
⋮----
args = _build_parser().parse_args(argv)
⋮----
payload = _health_impl(args.work_dir)
⋮----
payload = _analyze_impl(
⋮----
payload = _plan_impl(
⋮----
targets: list[ExportTarget] | None = (
payload = _export_impl(
````

## File: vf-cut/src/vf_cut/clips.py
````python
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
````

## File: vf-cut/src/vf_cut/media.py
````python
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
def _kill_process_tree(process: subprocess.Popen[str]) -> None
⋮----
"""Run FFmpeg/ffprobe without inheriting the MCP stdin or blocking pipes."""
⋮----
command = _with_stdin_guards(argv)
preview = _command_preview(command)
popen_kwargs: dict[str, object] = {
⋮----
process = subprocess.Popen(command, **popen_kwargs)  # type: ignore[arg-type]
⋮----
deadline = time.monotonic() + timeout
⋮----
remaining = deadline - time.monotonic()
⋮----
completed = subprocess.CompletedProcess(
⋮----
tail = _stderr_tail(completed.stderr or "")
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
temporary = path.with_name(f".{path.name}.tmp")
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
raw_wav = work / ".analysis_16k.raw.wav"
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
raw = handle.readframes(handle.getnframes())
⋮----
raw = raw[: len(raw) - (len(raw) % 2)]
samples = np.frombuffer(raw, dtype="<i2").astype(np.float32) / 32768.0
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
def _parse_rate(value: object) -> tuple[int, int]
⋮----
num = int(numerator)
den = int(denominator) if separator else 1
⋮----
def _as_float(value: object, default: float = 0.0) -> float
⋮----
return float(value)  # type: ignore[arg-type]
⋮----
def _as_int(value: object, default: int = 0) -> int
⋮----
return int(value)  # type: ignore[arg-type]
⋮----
parsed = _as_int(value)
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
def probe_media(path: str | Path) -> MediaInfo
⋮----
source = Path(path).resolve()
⋮----
ffprobe = find_ffprobe()
completed = _run(
payload = json.loads(completed.stdout)
streams = payload.get("streams", [])
format_info = payload.get("format", {})
⋮----
format_info = {}
⋮----
video = next(
⋮----
audio = next(
⋮----
duration = _as_float(payload.get("format", {}).get("duration"))
⋮----
duration = _as_float(video.get("duration"))
⋮----
total_frames = _as_int(video.get("nb_frames"))
⋮----
total_frames = int(round(duration * fps_num / fps_den))
⋮----
width = _as_int(video.get("width"))
height = _as_int(video.get("height"))
⋮----
sample_rate = _as_int(audio.get("sample_rate"), 0) if audio is not None else 48000
⋮----
sample_rate = 48000
channels = _as_int(audio.get("channels"), 0) if audio is not None else 0
audio_samples = _audio_duration_samples(audio, sample_rate)
⋮----
output = Path(output_path).resolve()
⋮----
duration_sec = probe_media(source).duration_sec
temporary = output.with_name(f".{output.stem}.tmp{output.suffix}")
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
base = [
⋮----
args = [
⋮----
crf = cq if quality == "preview" and cq is not None else (
⋮----
def _extract_last_json(text: str) -> dict[str, object]
⋮----
start = text.rfind("{")
end = text.rfind("}")
⋮----
payload = json.loads(text[start : end + 1])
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
measured = measure_loudness(
correction = target_lufs - measured
⋮----
corrected = output.with_name(f".{output.stem}.corrected{output.suffix}")
⋮----
temporary = corrected
⋮----
first = _measure_loudness_payload(
required = {
missing = required.difference(first)
⋮----
temporary = output.with_name(f".{output.stem}.tmp.wav")
filter_graph = (
⋮----
corrected = output.with_name(f".{output.stem}.corrected.wav")
````

## File: vf-cut/src/vf_cut/models.py
````python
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
````

## File: vf-cut/src/vf_cut/planner_build.py
````python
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
````

## File: vf-cut/src/vf_cut/planner_gates.py
````python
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
start_word = token_owners[aborted_start_token]
end_word = token_owners[aborted_end_token]
⋮----
expected_start = clip.words[start_word].text
expected_end = clip.words[end_word].text
⋮----
all_tokens = _clip_text_tokens(clip.text)
snippet_left = " ".join(
snippet_right = " ".join(all_tokens[aborted_end_token:])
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
unique: list[ResidualRepetition] = []
seen: set[tuple[str, tuple[int, ...]]] = set()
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
````

## File: vf-cut/src/vf_cut/planner_trims.py
````python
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
````

## File: vf-cut/src/vf_cut/planner.py
````python
"""Deterministic cut planning: spans, RMS guard, quantization and J/L cuts."""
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
⋮----
wav_path = work / "analysis_16k.wav"
⋮----
audio_16k = load_wav_16k_float32(wav_path)
hf_rms = compute_hf_rms_db_10ms(audio_16k)
⋮----
aligner_error = (
build = _build_clip_plan(
⋮----
source_noise_floor_db = estimate_noise_floor_db(rms)
source_hf_floor_db = estimate_hf_noise_floor_db(
````

## File: vf-cut/src/vf_cut/recut.py
````python
"""Recut project export and validation helpers.

The module is intentionally isolated from the decupagem pipeline and imports
only the standard library plus CutPlan.
"""
⋮----
_SCHEMA_SQL = """
⋮----
_SCHEMA_COLUMNS = [
_SCHEMA_INDEXES = {"idx_hash", "idx_autosave", "idx_created_at"}
⋮----
class RecutError(ValueError)
⋮----
"""Raised when a .recutproj cannot be exported or validated."""
⋮----
_SIPHASH_MASK = 0xFFFFFFFFFFFFFFFF
_SIPHASH_V0 = 0x736F6D6570736575
_SIPHASH_V1 = 0x646F72616E646F6D
_SIPHASH_V2 = 0x6C7967656E657261
_SIPHASH_V3 = 0x7465646279746573
⋮----
def _rotl64(value: int, bits: int) -> int
⋮----
v0 = (v0 + v1) & _SIPHASH_MASK
v1 = _rotl64(v1, 13)
⋮----
v0 = _rotl64(v0, 32)
v2 = (v2 + v3) & _SIPHASH_MASK
v3 = _rotl64(v3, 16)
⋮----
v0 = (v0 + v3) & _SIPHASH_MASK
v3 = _rotl64(v3, 21)
⋮----
v2 = (v2 + v1) & _SIPHASH_MASK
v1 = _rotl64(v1, 17)
⋮----
v2 = _rotl64(v2, 32)
⋮----
def _siphash13(data: bytes, k0: int = 0, k1: int = 0) -> int
⋮----
"""SipHash-1-3 with one compression round and three final rounds."""
v0 = k0 ^ _SIPHASH_V0
v1 = k1 ^ _SIPHASH_V1
v2 = k0 ^ _SIPHASH_V2
v3 = k1 ^ _SIPHASH_V3
⋮----
full = len(data) // 8 * 8
⋮----
block = int.from_bytes(data[index : index + 8], "little")
⋮----
tail = (len(data) & 0xFF) << 56
⋮----
def _xor32(value: int) -> int
⋮----
def _recut_asset_id(abs_path: str) -> int
⋮----
def _recut_stream_id(asset_id: int, stream_index: int) -> int
⋮----
"""Resolve the original video to an absolute native path."""
raw = (
candidate = Path(raw).expanduser()
⋮----
bases: list[Path] = []
⋮----
target = Path(target_path).expanduser()
⋮----
resolved = (base / candidate).resolve()
⋮----
def _video_bit_rate(plan: CutPlan, source: Path) -> int
⋮----
size = source.stat().st_size
⋮----
size = 0
value = int(size * 8 / plan.media.duration_sec)
⋮----
def _audio_samples(plan: CutPlan) -> int
⋮----
def _audio_frames(plan: CutPlan, audio_samples: int) -> int
⋮----
frames = math.ceil(
⋮----
clamped: list[tuple[int, int]] = []
⋮----
start = max(0, min(start, audio_frames))
end = max(0, min(end, audio_frames))
⋮----
def _merge_ranges(ranges: list[tuple[int, int]]) -> list[tuple[int, int]]
⋮----
"""Sort, clamp-empty and merge overlapping or adjacent ranges."""
merged: list[tuple[int, int]] = []
⋮----
def _source_removed_ranges(plan: CutPlan) -> list[tuple[int, int]]
⋮----
"""Return removed source-frame ranges as the complement of kept segments."""
total_frames = plan.media.total_frames
⋮----
kept: list[tuple[int, int]] = []
⋮----
start = max(0, min(segment.source_in_frame, total_frames))
end = max(0, min(segment.source_out_frame, total_frames))
⋮----
kept = _merge_ranges(kept)
⋮----
removed: list[tuple[int, int]] = []
cursor = 0
⋮----
cursor = max(cursor, end)
⋮----
def _flat_manual_silence(ranges: list[tuple[int, int]]) -> list[int]
⋮----
"""Flatten frame ranges into Recut's [s0, e0, s1, e1, ...] vector."""
flat: list[int] = []
⋮----
def _silence_settings() -> dict[str, Any]
⋮----
"""Disable Recut's automatic silence detection."""
⋮----
def _color_info() -> dict[str, Any]
⋮----
def _framerate(plan: CutPlan) -> dict[str, Any]
⋮----
def _time_base(plan: CutPlan) -> dict[str, int]
⋮----
framerate = _framerate(plan)
time_base = _time_base(plan)
⋮----
pixels = plan.media.width * plan.media.height
stream_index = plan.media.video_stream_index
⋮----
channels = plan.media.channels or 2
stream_index = plan.media.audio_stream_index
⋮----
"""Build the complete Recut JSON payload for a cut plan."""
abs_source = (
asset = str(abs_source)
label = abs_source.name
bit_rate = _video_bit_rate(plan, abs_source)
asset_id = _recut_asset_id(asset)
⋮----
sample_rate = plan.media.sample_rate
⋮----
audio_samples = _audio_samples(plan)
audio_frames = _audio_frames(plan, audio_samples)
manual_silence = _flat_manual_silence(
⋮----
video_stream = _video_stream(plan, asset, asset_id, bit_rate)
audio_stream = _audio_stream(plan, asset, asset_id, audio_samples)
video_clip = _clip(
audio_clip = _clip(
⋮----
def _compute_save_hash(json_text: str) -> str
⋮----
"""Return the native Recut save hash as unpadded lowercase hex."""
⋮----
def _sidecar_paths(path: Path) -> list[Path]
⋮----
def _remove_sqlite_files(path: Path) -> None
⋮----
candidates = [output]
⋮----
"""Write a self-contained .recutproj with an absolute asset path."""
target = Path(target_path).expanduser().resolve()
⋮----
abs_source = _resolve_absolute_source_path(
⋮----
payload = _build_recut_payload(plan, source_path=abs_source)
manual_silence = payload["timeline"]["tracks"][1]["clips"][0]["segments"][
json_text = json.dumps(
digest = _compute_save_hash(json_text)
created_at = datetime.now(UTC).isoformat(
⋮----
temporary = Path(temporary_name)
⋮----
connection = sqlite3.connect(str(temporary))
⋮----
journal = connection.execute(
⋮----
report = validate_recut_file(
⋮----
"""Validate a .recutproj, raising RecutError on the first failure."""
project = Path(path).expanduser().resolve()
⋮----
existing_sidecars = [
⋮----
connection = sqlite3.connect(
⋮----
integrity_row = connection.execute(
integrity = str(integrity_row[0]) if integrity_row else ""
⋮----
journal_row = connection.execute("PRAGMA journal_mode").fetchone()
journal_mode = (
⋮----
user_row = connection.execute(
user_version = int(user_row[0]) if user_row else 0
⋮----
columns = [
⋮----
indexes = {
missing_indexes = _SCHEMA_INDEXES - indexes
⋮----
rows = connection.execute(
⋮----
payload = json.loads(json_text)
⋮----
timeline = payload.get("timeline")
⋮----
tracks = timeline.get("tracks")
⋮----
settings = payload.get("silenceSettings")
⋮----
threshold = settings.get("threshold")
⋮----
assets = timeline.get("assets")
⋮----
asset = assets.get("1")
⋮----
asset = next(iter(assets.values()))
⋮----
asset_path = Path(asset).expanduser()
⋮----
clips = track.get("clips")
⋮----
stream = clip.get("stream") if isinstance(clip, dict) else None
⋮----
video_clip = tracks[0]["clips"][0]
audio_clip = tracks[1]["clips"][0]
video_stream = video_clip.get("stream")
audio_stream = audio_clip.get("stream")
⋮----
bit_rate = video_stream.get("bitRate")
⋮----
bit_rate_per_pixel = video_stream.get("bitRatePerPixel")
⋮----
segments = audio_clip.get("segments")
⋮----
manual_silence = segments.get("manualSilence")
⋮----
video_duration = video_clip.get("duration", {}).get("fr")
audio_duration = audio_clip.get("duration", {}).get("fr")
⋮----
duration = segments.get("duration")
⋮----
removed_frames = 0
last_end = -1
⋮----
start = manual_silence[index]
end = manual_silence[index + 1]
⋮----
last_end = end
⋮----
pairs = len(manual_silence) // 2
⋮----
computed_hash = _compute_save_hash(json_text)
⋮----
asset_id = video_stream.get("assetId")
⋮----
video_index = video_stream.get("index")
audio_index = audio_stream.get("index")
⋮----
video_stream_id = video_stream.get("id")
audio_stream_id = audio_stream.get("id")
⋮----
remaining_sidecars = [
⋮----
"""Validate a .recutproj and return ok=False with a specific code."""
````

## File: vf-cut/src/vf_cut/render.py
````python
"""Render preview/final MP4 files from a CutPlan with separate A/V tracks."""
⋮----
MACRO_BLOCK_SIZE = 8
AUDIO_BITRATE = {"preview": "128k", "final": "192k"}
TARGET_PREVIEW_FPS = 30.0
⋮----
_WORK_DIR_LOCKS: dict[Path, threading.Lock] = {}
_WORK_DIR_LOCKS_GUARD = threading.Lock()
_P = ParamSpec("_P")
_R = TypeVar("_R")
⋮----
def _work_dir_lock(work: Path) -> threading.Lock
⋮----
key = work.resolve()
⋮----
lock = _WORK_DIR_LOCKS.get(key)
⋮----
lock = threading.Lock()
⋮----
@wraps(func)
    def wrapper(*args: _P.args, **kwargs: _P.kwargs) -> _R
⋮----
work_dir = kwargs.get("work_dir")
⋮----
class RenderError(MediaError)
⋮----
"""Raised when FFmpeg cannot produce a valid render."""
⋮----
@dataclass(frozen=True)
class StreamInfo
⋮----
video_duration: float
audio_duration: float
nb_frames: int
fps_num: int
fps_den: int
width: int
height: int
integrated_lufs: float
true_peak: float
⋮----
ProgressCallback = Callable[[str, int, int], None]
⋮----
candidates = [output]
⋮----
def _render_timeout(default: float = 900.0) -> float
⋮----
raw = os.environ.get("VF_CUT_FFMPEG_TIMEOUT", "")
⋮----
configured = float(raw)
⋮----
configured = 0.0
⋮----
def _render_workers() -> int
⋮----
raw = os.environ.get("VF_CUT_RENDER_WORKERS", "")
⋮----
configured = int(raw)
⋮----
configured = 2
⋮----
@lru_cache(maxsize=1)
def _encoder_probe() -> NvencProbe
⋮----
def _absolute_posix(path: str | Path) -> str
⋮----
def _concat_line(path: Path) -> str
⋮----
escaped = _absolute_posix(path).replace("'", "'\\''")
⋮----
def _write_concat(paths: list[Path], output: Path) -> None
⋮----
def _segment_duration_seconds(segment: CutSegment, fps_num: int, fps_den: int) -> float
⋮----
frames = segment.source_out_frame - segment.source_in_frame
⋮----
def _audio_duration_seconds(segment: CutSegment) -> float
⋮----
def _frame_counts(plan: CutPlan, output_fps: float) -> list[int]
⋮----
fps_num = plan.media.fps_num
fps_den = plan.media.fps_den
cumulative_seconds = 0.0
emitted = 0
counts: list[int] = []
⋮----
target = round(cumulative_seconds * output_fps)
count = max(1, target - emitted)
⋮----
def _probe_video_block(path: Path) -> tuple[float, int]
⋮----
ffprobe = find_ffprobe()
completed = _run(
payload = json.loads(completed.stdout)
streams = payload.get("streams", [])
stream = streams[0] if streams else {}
format_duration = float(
duration = float(stream.get("duration", format_duration) or format_duration)
frames = int(stream.get("nb_read_frames") or stream.get("nb_frames") or 0)
⋮----
stat = source.stat()
payload = {
encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"))
⋮----
tolerance = max(2.0 / output_fps, 0.08)
expected_duration = expected_frames / output_fps
⋮----
duration = _segment_duration_seconds(segment, fps_num, fps_den)
source_fps = fps_num / fps_den
output_fps = float(preview_fps) if mode == "preview" else source_fps
chain = f"trim=start=0:end={duration:.9f},setpts=PTS-STARTPTS"
⋮----
# One or two cloned tail frames absorb rounding in 60 -> 30 fps.
⋮----
def _audio_chain(segment: CutSegment) -> str
⋮----
duration = _audio_duration_seconds(segment)
fade_in = segment.fade_in_samples / SAMPLE_RATE
fade_out = segment.fade_out_samples / SAMPLE_RATE
chain = f"atrim=start=0:end={duration:.9f},asetpts=PTS-STARTPTS"
⋮----
results: dict[int, Path] = {}
⋮----
path = render_one(tasks[0])
⋮----
completed = 0
executor = ThreadPoolExecutor(max_workers=min(_render_workers(), len(tasks)))
futures = {
⋮----
block_index = futures[future]
⋮----
ffmpeg = find_ffmpeg()
⋮----
output_fps = (
target_height = preview_height if mode == "preview" else plan.media.height
render_preset = preview_preset if mode == "preview" else ""
render_cq = preview_cq if mode == "preview" else 0
quality: Literal["preview", "final"] = "preview" if mode == "preview" else "final"
reused_indices: set[int] = set()
tasks: list[tuple[int, list[CutSegment], list[int]]] = []
⋮----
expected_frames = sum(counts)
digest = _block_digest(
output = work_dir / f"block_{block_index:03d}_{digest}.mp4"
⋮----
tmp_block = work_dir / (
command = [
filter_parts: list[str] = []
labels: list[str] = []
⋮----
source_in = segment.source_in_frame * fps_den / fps_num
⋮----
label = f"v{input_index}"
chain = _video_chain(
⋮----
filter_parts = [f"[0:v]{chain}[outv]"]
⋮----
encoder = nvenc_args(
⋮----
results = _run_block_tasks(
⋮----
outputs: list[Path] = []
⋮----
block = plan.segments[start : start + MACRO_BLOCK_SIZE]
output = work_dir / f"audio_block_{block_index:02d}.wav"
⋮----
source_in = segment.audio_source_in_sample / SAMPLE_RATE
⋮----
label = f"a{input_index}"
⋮----
filter_parts = [f"[0:a]{_audio_chain(block[0])}[outa]"]
⋮----
def probe_stream_durations(path: str | Path) -> tuple[float, float]
⋮----
video = next(
audio = next(
⋮----
format_duration = float(payload.get("format", {}).get("duration", 0.0) or 0.0)
video_duration = float(video.get("duration", format_duration) or format_duration)
audio_duration = float(audio.get("duration", format_duration) or format_duration)
⋮----
def _parse_rate(value: object) -> tuple[int, int]
⋮----
num = int(numerator)
den = int(denominator) if separator else 1
⋮----
def probe_stream_info(path: str | Path) -> StreamInfo
⋮----
video_duration = float(
audio_duration = float(
⋮----
video_tolerance = max(2.0 / target_fps, 0.08)
⋮----
source = Path(plan.source_path).resolve()
⋮----
output = Path(output_path).resolve()
⋮----
work = Path(work_dir).resolve()
⋮----
temporary: Path | None = output.with_name(
cancel_event = threading.Event()
⋮----
frame_counts = _frame_counts(plan, output_fps)
expected_frames = sum(frame_counts)
total_blocks = (len(plan.segments) + MACRO_BLOCK_SIZE - 1) // MACRO_BLOCK_SIZE
⋮----
free_bytes = min(
estimated_mb = max(
required_bytes = max(500 * 1024 * 1024, int(2 * estimated_mb * 1024 * 1024))
⋮----
probe = _encoder_probe()
⋮----
video_only = work / "video_only.mp4"
⋮----
audio_blocks = _render_audio_blocks(
audio_raw = work / "audio_raw.wav"
⋮----
audio_for_mux = audio_raw
⋮----
audio_preview = work / "audio_preview.wav"
⋮----
audio_for_mux = audio_preview
⋮----
audio_final = work / "audio_final.wav"
⋮----
audio_for_mux = audio_final
⋮----
preview_filter = ""
⋮----
preview_filter = (
⋮----
info = probe_stream_info(temporary)
⋮----
actual_output = _replace_output(
temporary = None
````

## File: vf-cut/src/vf_cut/setup_local.py
````python
"""Register vf-cut in a local OpenCode workspace, never in the global config."""
⋮----
class SetupError(RuntimeError)
⋮----
"""Raised when local workspace registration cannot proceed safely."""
⋮----
def _global_config_dir() -> Path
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
def _read_config(path: Path) -> dict[str, Any]
⋮----
text = path.read_text(encoding="utf-8-sig")
⋮----
payload = json.loads(text)
⋮----
def _write_config(path: Path, payload: dict[str, Any]) -> None
⋮----
"""Register the vf-cut MCP server in ``target_dir/opencode.json``."""
target = Path(target_dir).expanduser().resolve()
global_dir = _global_config_dir()
⋮----
config_path = target / "opencode.json"
backup_path = target / "opencode.json.bak"
warnings: list[str] = []
backup: str | None = None
⋮----
payload = _read_config(config_path)
mcp_config = payload.get("mcp")
⋮----
mcp_config = {}
⋮----
backup = str(backup_path.resolve())
⋮----
payload = {
mcp_config = payload["mcp"]
⋮----
existing_vf_cut = mcp_config.get("vf-cut")
vf_cut_entry: dict[str, Any] = (
environment = vf_cut_entry.get("environment")
⋮----
environment = dict(environment)
⋮----
environment = {}
⋮----
guide_source = _guide_source()
agents_path = target / "AGENTS.md"
guide_path = target / "VF_CUT_GUIDE.md"
agents_created: str | None = None
guide_created: str | None = None
⋮----
agents_created = str(agents_path.resolve())
⋮----
guide_created = str(guide_path.resolve())
⋮----
check = run_self_check() if self_check else None
⋮----
def main(argv: list[str] | None = None) -> int
⋮----
parser = argparse.ArgumentParser(prog="vf-cut-setup-local")
⋮----
args = parser.parse_args(argv)
⋮----
summary = run(
````

## File: vf-cut/src/vf_cut/verify.py
````python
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
requested_device = (
compute_type = "float16" if requested_device == "cuda" else "int8"
chunks = _build_verify_chunks(audio, mapping)
⋮----
def attempt(device: str, selected_compute: str)
⋮----
model = asr._build_clip_model(
heard: list[dict[str, object]] = []
texts: list[str] = []
⋮----
chunk = audio[chunk_start:chunk_end]
kwargs: dict[str, object] = {
⋮----
chunk_offset = chunk_start / VERIFY_SAMPLE_RATE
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
repetitions: list[dict[str, object]] = []
clips_by_id = {clip.clip_id: clip for clip in clips}
tokens = [
⋮----
token = tokens[index]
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
⋮----
left_content = [
⋮----
right_head = right_tokens[: len(left_tokens) + 3]
matched = _ordered_token_match_count(
ratio = matched / len(left_tokens)
⋮----
right_content = [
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
"""Audit the edited audio without mutating the cut plan."""
started = time.perf_counter()
work = Path(work_dir)
⋮----
kept_clips = _kept_clips(clips, plan)
⋮----
dead = _dead_silences(
⋮----
repetitions = _heard_repetitions(heard, mapping, kept_clips)
existing_pairs: set[tuple[int, ...]] = set()
⋮----
clip_ids = item.get("clip_ids")
⋮----
pair = (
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
````

## File: vf-cut/tests/manual/recut_validation_report.py
````python
"""Validate a .recutproj before and after opening it in Recut.

This is the Phase 6 manual-validation helper. It never edits the project; it
only reads SQLite/JSON and prints a report that can be attached to the release
checklist.

Examples:
    uv run python tests/manual/recut_validation_report.py \
        --project "C:\\Videos\\decupado_recut.recutproj" \
        --plan "C:\\Videos\\vf-cut\\work\\cut_plan.json"

    uv run python tests/manual/recut_validation_report.py \
        --project "C:\\Videos\\recut-saved.recutproj" \
        --baseline "C:\\Videos\\decupado_recut.recutproj" \
        --plan "C:\\Videos\\vf-cut\\work\\cut_plan.json"
"""
⋮----
def _expected_removed(plan_path: Path) -> tuple[int, Path]
⋮----
plan = CutPlan.model_validate_json(
⋮----
problems: list[str] = []
⋮----
def main(argv: list[str] | None = None) -> int
⋮----
parser = argparse.ArgumentParser(
⋮----
args = parser.parse_args(argv)
⋮----
project = Path(args.project).expanduser().resolve()
expected_removed = args.expected_removed
expected_video = (
⋮----
expected_removed = plan_removed
expected_video = expected_video or plan_video
⋮----
report = _load_report(project, expected_removed)
⋮----
baseline = (
⋮----
actual_asset = report.get("asset")
⋮----
payload = {
⋮----
output = Path(args.json).expanduser()
````

## File: vf-cut/tests/conftest.py
````python
@pytest.fixture(scope="session")
def ffmpeg() -> str
⋮----
path = shutil.which("ffmpeg")
⋮----
@pytest.fixture(scope="session")
def ffprobe() -> str
⋮----
path = shutil.which("ffprobe")
⋮----
@pytest.fixture
def make_mp4(tmp_path: Path, ffmpeg: str) -> Callable[..., Path]
⋮----
output = tmp_path / name
⋮----
video_src = f"testsrc2=size={size}:rate={fps}:duration={seconds}"
command = [
⋮----
@pytest.fixture
def make_cut_plan(tmp_path: Path) -> Callable[..., models.CutPlan]
⋮----
"""Build a valid hard-cut plan with 4 kept and 5 removed ranges."""
⋮----
source = tmp_path / source_name
⋮----
ranges = list(
⋮----
removed: list[tuple[int, int]] = []
cursor = 0
⋮----
cursor = max(cursor, end)
⋮----
segments: list[models.CutSegment] = []
timeline_cursor = 0
⋮----
duration = source_out - source_in
timeline_in = timeline_cursor
timeline_out = timeline_in + duration
source_in_sample = models.frame_to_sample(
source_out_sample = models.frame_to_sample(
⋮----
timeline_cursor = timeline_out
⋮----
removed_segments = [
total_samples = models.frame_to_sample(
media = models.MediaInfo(
````

## File: vf-cut/tests/test_phase1_asr_media.py
````python
def _media() -> models.MediaInfo
⋮----
duration_samples = models.frame_to_sample(tl_out, 30, 1) - models.frame_to_sample(
⋮----
total = models.frame_to_sample(segments[-1].timeline_out_frame, 30, 1)
⋮----
def test_profiles_match_spec_table() -> None
⋮----
expected = {
⋮----
def test_resolve_profile_overrides_and_pad_floor() -> None
⋮----
profile = models.resolve_profile(
⋮----
def test_frame_to_sample_2997_is_exact_and_monotonic() -> None
⋮----
previous = -1
⋮----
sample = models.frame_to_sample(frame, 30000, 1001)
⋮----
previous = sample
⋮----
def test_cut_segment_forbids_extra_fields() -> None
⋮----
def test_cut_plan_accepts_contiguous_hard_cut() -> None
⋮----
plan = _plan(
⋮----
def test_cut_plan_rejects_lipsync_drift() -> None
⋮----
def test_cut_plan_rejects_video_gap_between_segments() -> None
⋮----
def test_cut_plan_rejects_offset_flag_with_hard_mode() -> None
⋮----
pcm = np.clip(samples, -32768, 32767).astype("<i2")
⋮----
def test_probe_media_reads_real_mp4(make_mp4) -> None
⋮----
path = make_mp4(seconds=2.0, size="320x180", fps=30, audio="sine")
info = media.probe_media(path)
⋮----
def test_probe_media_without_audio(make_mp4) -> None
⋮----
path = make_mp4(seconds=1.0, audio="none")
⋮----
def test_extract_analysis_wav_is_16k_mono_s16(make_mp4, tmp_path: Path) -> None
⋮----
video = make_mp4(seconds=1.0)
output = tmp_path / "analysis_16k.wav"
result = media.extract_analysis_wav(video, output)
⋮----
def test_compute_rms_db_10ms_tone_and_silence(tmp_path: Path) -> None
⋮----
sample_rate = 16000
t = np.arange(sample_rate, dtype=np.float64) / sample_rate
samples = np.zeros(sample_rate, dtype=np.float64)
tone = 0.5 * 32767.0 * np.sin(2.0 * np.pi * 1000.0 * t[sample_rate // 2 :])
⋮----
wav = _write_wav(tmp_path / "tone.wav", samples, sample_rate=sample_rate)
⋮----
rms = media.compute_rms_db_10ms(wav)
⋮----
def test_compute_rms_db_10ms_truncates_partial_window(tmp_path: Path) -> None
⋮----
samples = np.zeros(16000 + 37, dtype=np.float64)
wav = _write_wav(tmp_path / "partial.wav", samples)
⋮----
def test_probe_nvenc_contract() -> None
⋮----
probe = media.probe_nvenc()
⋮----
args = media.nvenc_args(probe, quality="preview")
⋮----
def test_source_avoids_forbidden_ffmpeg_flags() -> None
⋮----
source = Path(__file__).resolve().parents[1] / "src"
text = "\n".join(path.read_text(encoding="utf-8") for path in source.rglob("*.py"))
⋮----
def test_normalize_loudness_2pass_hits_target(tmp_path: Path, ffprobe: str) -> None
⋮----
t = np.arange(sample_rate * 5, dtype=np.float64) / sample_rate
samples = 0.1 * 32767.0 * np.sin(2.0 * np.pi * 440.0 * t)
source = _write_wav(tmp_path / "quiet.wav", samples, sample_rate=sample_rate)
output = tmp_path / "normalized.wav"
⋮----
measured = media.normalize_loudness_2pass(source, output, target_lufs=-16.0)
⋮----
completed = subprocess.run(
stream = json.loads(completed.stdout)["streams"][0]
⋮----
def test_detect_cuda_returns_bool() -> None
````

## File: vf-cut/tests/test_phase3_render.py
````python
@pytest.fixture(scope="module")
def source_video(tmp_path_factory, ffmpeg: str) -> Path
⋮----
directory = tmp_path_factory.mktemp("phase3_source")
path = directory / "fonte com espaços.mp4"
target = path.resolve()
⋮----
@pytest.fixture(scope="module")
def plans(source_video: Path) -> dict[str, models.CutPlan]
⋮----
info = media.probe_media(source_video)
clips = [
rms = np.full(int(round(info.duration_sec * 100)), -60.0)
result: dict[str, models.CutPlan] = {}
⋮----
plan = planner.build_plan(
⋮----
def _audio_codec(ffprobe: str, path: Path) -> str
⋮----
completed = subprocess.run(
⋮----
plan = plans[cut_mode]
base = tmp_path / "pasta com espaços"
work = base / f"work_{render_mode}_{cut_mode}"
output = base / f"{render_mode}_{cut_mode}.mp4"
⋮----
result = render.render_mp4(
⋮----
mode=render_mode,  # type: ignore[arg-type]
⋮----
output_info = media.probe_media(output)
⋮----
target_fps = (
⋮----
measured = media.measure_loudness(output)
⋮----
text = (work / concat_name).read_text(encoding="utf-8")
lines = [line for line in text.splitlines() if line.startswith("file ")]
⋮----
raw = line.removeprefix("file '").removesuffix("'")
⋮----
def test_duration_gate_rejects_mismatch() -> None
````

## File: vf-cut/tests/test_smoke.py
````python
def test_version() -> None
⋮----
def test_ffmpeg_is_available(ffmpeg: str) -> None
⋮----
def test_make_mp4_fixture(make_mp4: Callable[..., Path]) -> None
⋮----
media = make_mp4(seconds=1.0)
````

## File: vf-cut/tests/test_v11_media_cuda_pyav.py
````python
class _FakeInfo
⋮----
language = "en"
language_probability = 0.95
duration = 1.0
⋮----
class _FakeWord
⋮----
word = " hello"
start = 0.0
end = 0.5
probability = 0.9
⋮----
class _FakeSegment
⋮----
end = 1.0
text = " hello"
words = [_FakeWord()]
⋮----
class _FakeModel
⋮----
def __init__(self) -> None
⋮----
def transcribe(self, audio: object, **kwargs: object)
⋮----
video = make_mp4(seconds=1.0, audio="sine")
work = tmp_path / "work"
⋮----
first = media.ensure_analysis_assets(video, work)
⋮----
analysis = json.loads((work / "analysis.json").read_text(encoding="utf-8"))
⋮----
rms = np.load(work / "rms_10ms.npy")
⋮----
wav_mtime = (work / "analysis_16k.wav").stat().st_mtime_ns
rms_mtime = (work / "rms_10ms.npy").stat().st_mtime_ns
⋮----
def fail_if_ffmpeg(*args: object, **kwargs: object) -> None
⋮----
second = media.ensure_analysis_assets(video, work)
⋮----
wav = media.extract_analysis_wav(video, tmp_path / "analysis_16k.wav")
audio = media.load_wav_16k_float32(wav)
⋮----
code = (
completed = subprocess.run(
⋮----
def test_windows_cuda_registration_is_noop_on_linux() -> None
⋮----
calls: list[int] = []
````

## File: vf-cut/tests/test_v11_render_singlepass.py
````python
def _plan(source: Path) -> models.CutPlan
⋮----
info = media.probe_media(source)
clips = [
⋮----
source = make_mp4(
plan = _plan(source)
⋮----
preview_output = tmp_path / "preview 480.mp4"
preview_work = tmp_path / "render preview"
⋮----
preview = render.probe_stream_info(preview_output)
⋮----
final_output = tmp_path / "final 1080.mp4"
final_work = tmp_path / "render final"
⋮----
final = render.probe_stream_info(final_output)
````

## File: vf-cut/tests/test_v12_agents_contract.py
````python
ROOT = Path(__file__).resolve().parents[1]
⋮----
def test_agents_playbook_is_short_and_complete() -> None
⋮----
text = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
⋮----
required = (
````

## File: vf-cut/tests/test_v12_failfast_and_health.py
````python
def _plan_for_source(source: Path) -> models.CutPlan
⋮----
info = media.probe_media(source)
clips = [
rms = np.full(int(round(info.duration_sec * 100)), -60.0)
plan = planner.build_plan(
⋮----
def test_run_ffmpeg_safe_cancels_long_process(ffmpeg: str) -> None
⋮----
cancel_event = threading.Event()
⋮----
def request_cancel() -> None
⋮----
started = time.perf_counter()
⋮----
elapsed = time.perf_counter() - started
⋮----
def test_run_ffmpeg_safe_enforces_timeout(ffmpeg: str) -> None
⋮----
def test_run_ffmpeg_safe_returns_structured_error(ffmpeg: str) -> None
⋮----
def test_run_block_tasks_stops_siblings_fast(ffmpeg: str) -> None
⋮----
tasks = [(index, [], []) for index in range(6)]
⋮----
first_started = threading.Event()
⋮----
def work(task: tuple[int, list, list]) -> Path
⋮----
block_index = task[0]
⋮----
source = make_mp4("cleanup.mp4", seconds=12.0, size="640x360")
plan = _plan_for_source(source)
work = source.parent / "cleanup_render" / "preview"
output = source.parent / "preview-cleanup.mp4"
real_run = render._run
⋮----
def flaky_run(command: list[str], **kwargs: object) -> object
⋮----
stage = str(kwargs.get("stage", ""))
⋮----
def deny(*args: object, **kwargs: object) -> None
⋮----
def test_tool_guard_returns_error_code_and_hint() -> None
⋮----
def timed_out() -> dict[str, object]
⋮----
guarded = mcp_server.tool_guard(timed_out)
payload = guarded()
⋮----
def invalid() -> dict[str, object]
⋮----
invalid_payload = mcp_server.tool_guard(invalid)()
⋮----
def test_cut_health_runs_real_ffmpeg(tmp_path: Path) -> None
⋮----
work = tmp_path / "health_work"
result = mcp_server._health_impl(str(work))
````

## File: vf-cut/tests/test_v12_fps_sync_and_resume.py
````python
ODD_DURATIONS = [
⋮----
@pytest.fixture(scope="module")
def source60(tmp_path_factory, ffmpeg: str) -> Path
⋮----
directory = tmp_path_factory.mktemp("v12_fps_source")
path = directory / "fonte 60 fps.mp4"
⋮----
info = media.probe_media(source)
chosen = durations or ODD_DURATIONS
clips: list[models.AtomicClip] = []
cursor = 0.4
⋮----
rms = np.full(int(round(info.duration_sec * 100)), -60.0)
plan = planner.build_plan(
⋮----
@pytest.fixture(scope="module")
def plan60(source60: Path) -> models.CutPlan
⋮----
output = tmp_path / "preview 30.mp4"
work = tmp_path / "work 30"
stats: dict[str, object] = {}
⋮----
expected = sum(render._frame_counts(plan60, 30.0))
stream = render.probe_stream_info(output)
⋮----
work = tmp_path / "work_resume"
first_stats: dict[str, object] = {}
second_stats: dict[str, object] = {}
⋮----
plan = _plan(
⋮----
output = tmp_path / f"{cut_mode}.mp4"
⋮----
directory = tmp_path / "pasta d'agua"
⋮----
source = directory / "fonte d'agua.mp4"
⋮----
plan = _plan(source, durations=[0.667, 0.417, 0.900, 0.333])
⋮----
work = directory / "work d'agua"
output = directory / "preview d'agua.mp4"
⋮----
concat_text = (work / "video_concat.txt").read_text(encoding="utf-8")
⋮----
work = tmp_path / "export_work"
⋮----
targets = ["preview", "preview", "resolve", "premiere", "kdenlive"]
⋮----
dry = mcp_server._export_impl(
⋮----
targets,  # type: ignore[arg-type]
⋮----
real_render = mcp_server.render.render_mp4
⋮----
def flaky_render(plan, path, **kwargs):  # type: ignore[no-untyped-def]
⋮----
result = mcp_server._export_impl(
⋮----
outputs = {item["target"]: item for item in result["outputs"]}
⋮----
def test_manifest_cache_requires_current_version(tmp_path: Path) -> None
⋮----
video = tmp_path / "source.mp4"
⋮----
work = tmp_path / "work"
⋮----
stat = video.stat()
manifest = {
manifest_path = work / "manifest.json"
````

## File: vf-cut/tests/test_v12_mcp_progress_and_e2e.py
````python
def _make_speech_video(ffmpeg: str, path: Path) -> None
⋮----
audio_sources = [
command = [
filter_parts = []
labels = []
⋮----
@pytest.mark.integration
def test_mcp_progress_and_full_e2e(tmp_path: Path, ffmpeg: str) -> None
⋮----
video = tmp_path / "entrada 180.mp4"
⋮----
work = tmp_path / "work"
exports = tmp_path / "exports"
progress_events: list[tuple[float, float | None, str | None]] = []
⋮----
async def run() -> dict[str, object]
⋮----
health = await client.call_tool(
⋮----
analyze = await client.call_tool(
⋮----
transcript = await client.call_tool(
⋮----
plan = await client.call_tool(
⋮----
export = await client.call_tool(
⋮----
result = asyncio.run(run())
⋮----
preview_output = next(
⋮----
preview = media.probe_media(exports / "entrada 180_preview.mp4")
````

## File: vf-cut/tests/test_v14_e2e_glossary_and_profiles.py
````python
def _make_speech_video(ffmpeg: str, path: Path) -> None
⋮----
phrases = [
audio_sources: list[str] = []
⋮----
command = [
filter_parts = []
labels = []
⋮----
video = tmp_path / "entrada v14.mp4"
⋮----
work = tmp_path / "work_v14"
⋮----
async def run() -> tuple[dict, dict, dict]
⋮----
analyze = await client.call_tool(
transcript = await client.call_tool(
results = {}
⋮----
plan = await client.call_tool(
outputs = tmp_path / f"out_{profile}"
export = await client.call_tool(
⋮----
preview = outputs / "entrada v14_preview.mp4"
⋮----
info = media.probe_media(preview)
````

## File: vf-cut/tests/test_v14_linear_norm_and_glossary.py
````python
def _write_synthetic_wav(path: Path, *, seconds: float = 4.0) -> None
⋮----
rate = 16000
samples = int(rate * seconds)
time_axis = np.arange(samples) / rate
signal = 0.04 * np.sin(2 * np.pi * 440 * time_axis)
half = samples // 2
⋮----
pcm = (np.clip(signal, -1.0, 1.0) * 32767).astype("<i2")
⋮----
def _read_wav_float32(path: Path) -> np.ndarray
⋮----
raw = handle.readframes(handle.getnframes())
⋮----
def _rms_db(samples: np.ndarray) -> float
⋮----
def test_normalize_analysis_wav_linear_preserves_snr(tmp_path: Path) -> None
⋮----
raw = tmp_path / "raw.wav"
output = tmp_path / "analysis_16k.wav"
⋮----
metrics = media.normalize_analysis_wav_linear(raw, output)
⋮----
before = _read_wav_float32(raw)
after = _read_wav_float32(output)
half = min(before.size, after.size) // 2
before_snr = _rms_db(before[:half]) - _rms_db(before[half:])
after_snr = _rms_db(after[:half]) - _rms_db(after[half:])
⋮----
def test_build_initial_prompt_prioritizes_and_deduplicates() -> None
⋮----
prompt = asr.build_initial_prompt(
⋮----
def test_build_initial_prompt_respects_char_limit() -> None
⋮----
terms = [f"termo_incomum_{index}" for index in range(200)]
prompt = asr.build_initial_prompt("en", terms, "semiconductors")
⋮----
video = make_mp4("norm.mp4", seconds=2.0, size="320x180")
work = tmp_path / "work"
⋮----
assets = media.ensure_analysis_assets(video, work)
⋮----
payload = json.loads(
⋮----
cached = media.ensure_analysis_assets(video, work)
⋮----
def test_manifest_cache_invalidates_when_prompt_changes(tmp_path: Path) -> None
⋮----
video = tmp_path / "source.mp4"
⋮----
prompt = "Assunto e termos deste vídeo: NVIDIA"
prompt_hash = hashlib.sha256(prompt.encode("utf-8")).hexdigest()
stat = video.stat()
manifest = {
manifest_path = work / "manifest.json"
⋮----
video = make_mp4("analyze.mp4", seconds=1.5, size="320x180")
⋮----
captured: dict[str, object] = {}
clip = models.AtomicClip(
⋮----
def fake_transcribe(clips, audio, **kwargs)
⋮----
result = mcp_server._analyze_impl(
⋮----
prompt = str(captured["initial_prompt"])
⋮----
transcript = json.loads(
````

## File: vf-cut/tests/test_v15_phase1_fixture.py
````python
plan = make_cut_plan()
⋮----
kept_frames = sum(
removed_frames = sum(
````

## File: vf-cut/tests/test_v15_recut_export_target.py
````python
ROOT = Path(__file__).resolve().parents[1]
⋮----
def _write_plan(plan: models.CutPlan, tmp_path: Path) -> Path
⋮----
work = tmp_path / "work"
⋮----
def _outputs(result: dict[str, object]) -> dict[str, dict[str, object]]
⋮----
for item in result["outputs"]  # type: ignore[union-attr]
⋮----
plan = make_cut_plan()
work = _write_plan(plan, tmp_path)
⋮----
result = mcp_server._export_impl(
⋮----
targets = [
⋮----
for item in result["outputs"]  # type: ignore[index]
⋮----
recut_output = _outputs(result)["recut"]
⋮----
exports = tmp_path / "exports"
⋮----
outputs = _outputs(result)
⋮----
recut_output = outputs["recut"]
recut_path = Path(str(recut_output["path"]))
⋮----
asset = str(Path(plan.source_path).resolve())
⋮----
legacy = plan.model_copy(update={"source_path": "source video.mp4"})
work = _write_plan(legacy, tmp_path)
⋮----
def explode(*args: object, **kwargs: object) -> Path
⋮----
path = Path(str(recut_output["path"]))
⋮----
def test_recut_error_payload_uses_recut_code_and_hint() -> None
⋮----
payload = mcp_server._export_error_payload(
⋮----
def test_agents_playbook_mentions_recut_within_line_limit() -> None
⋮----
text = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
````

## File: vf-cut/tests/test_v15_recut_exporter.py
````python
def _export(plan: models.CutPlan) -> Path
⋮----
source_dir = Path(plan.source_path).parent
⋮----
connection = sqlite3.connect(project)
⋮----
text = connection.execute(
payload = json.loads(text)
⋮----
new_text = json.dumps(
⋮----
plan = make_cut_plan()
project = _export(plan)
⋮----
report = recut.validate_recut_file(
⋮----
user_version = connection.execute(
columns = [
indexes = {
row = connection.execute(
⋮----
payload = json.loads(json_text)
⋮----
plan = make_cut_plan(kept_ranges=((0, 700),))
⋮----
report = recut.validate_recut_file(project)
⋮----
plan = make_cut_plan(source_name="orig/source video.mp4")
⋮----
other = tmp_path / "other"
⋮----
moved_project = other / project.name
⋮----
report = recut.validate_recut_file(moved_project)
⋮----
moved_video = tmp_path / "moved-video.mp4"
⋮----
project = recut.export_recut_project(
⋮----
plan = make_cut_plan(source_name="pasta com espaço/vídeo acentuado.mp4")
⋮----
legacy = plan.model_copy(update={"source_path": "source video.mp4"})
target = Path(plan.source_path).parent / "legacy.recutproj"
⋮----
project = recut.export_recut_project(legacy, target)
⋮----
broken = plan.model_copy(update={"source_path": "missing.mp4"})
target = Path(plan.source_path).parent / "override.recutproj"
⋮----
target = (
real_replace = recut.os.replace
⋮----
def fake_replace(source: Path, destination: Path) -> None
⋮----
project = recut.export_recut_project(plan, target)
⋮----
report = recut.validate_recut_file(project, expected_removed_count=99)
⋮----
def test_validation_rejects_corrupt_database(tmp_path: Path) -> None
⋮----
broken = tmp_path / "broken.recutproj"
⋮----
report = recut.validate_recut_file(broken)
⋮----
def test_golden_siphash_vectors() -> None
⋮----
first = r"C:\Users\ticos\Downloads\15_49_05-2026_11_17.mp4"
second = (
⋮----
first_asset = recut._recut_asset_id(first)
⋮----
second_asset = recut._recut_asset_id(second)
⋮----
def make_relative(payload: dict) -> None
⋮----
def clear_bit_rate(payload: dict) -> None
⋮----
def zero_threshold(payload: dict) -> None
⋮----
before = project.read_bytes()
````

## File: vf-cut/tests/test_v15_recut_payload.py
````python
merged: list[tuple[int, int]] = []
⋮----
removed: list[tuple[int, int]] = []
cursor = 0
⋮----
cursor = max(cursor, end)
⋮----
def _flat(ranges: list[tuple[int, int]]) -> list[int]
⋮----
def _media(duration: float = 10.0, fps: int = 30) -> models.MediaInfo
⋮----
def _clip(clip_id: int, start: float, end: float) -> models.AtomicClip
⋮----
plan = make_cut_plan()
⋮----
ranges = recut._source_removed_ranges(plan)
⋮----
kept_frames = sum(
removed_frames = sum(end - start for start, end in ranges)
⋮----
plan = make_cut_plan(kept_ranges=((0, 700),))
⋮----
def test_j_cut_uses_source_frames_not_timeline_frames() -> None
⋮----
media = _media()
plan = planner.build_plan(
⋮----
source_ranges = _complement(
timeline_ranges = _complement(
⋮----
payload = recut._build_recut_payload(
manual_silence = payload["timeline"]["tracks"][1]["clips"][0]["segments"][
audio_frames = recut._audio_frames(
expected_source = _flat(
⋮----
payload = recut._build_recut_payload(plan)
⋮----
timeline = payload["timeline"]
asset = str(Path(plan.source_path).resolve())
⋮----
video_clip = video_track["clips"][0]
audio_clip = audio_track["clips"][0]
⋮----
video_stream = video_clip["stream"]
⋮----
audio_stream = audio_clip["stream"]
⋮----
plan = make_cut_plan(source_name="vídeo com acento.mp4")
⋮----
media = plan.media.model_copy(
plan = plan.model_copy(update={"media": media})
⋮----
audio_clip = payload["timeline"]["tracks"][1]["clips"][0]
segments = audio_clip["segments"]
⋮----
video_clip = payload["timeline"]["tracks"][0]["clips"][0]
⋮----
def test_save_hash_is_stable_and_short() -> None
⋮----
first = recut._compute_save_hash('{"a": 1}')
⋮----
def test_recut_module_imports_are_isolated() -> None
⋮----
module_path = Path(recut.__file__)
tree = ast.parse(module_path.read_text(encoding="utf-8"))
imported: set[str] = set()
⋮----
forbidden = {
⋮----
allowed_roots = {
````

## File: vf-cut/tests/test_v15_risky_cuts_and_qsin.py
````python
ROOT = Path(__file__).resolve().parents[1]
⋮----
def _rms(total_frames: int, value: float = -60.0) -> np.ndarray
⋮----
bins = total_frames * 60 // 100 + 2
⋮----
def _edge_index(frame: int) -> int
⋮----
def _clips_with_word() -> list[models.AtomicClip]
⋮----
word = models.Word(
⋮----
plan = make_cut_plan()
rms = _rms(plan.media.total_frames)
⋮----
before = plan.model_dump(mode="json")
risky = planner.audit_risky_cuts(
after = plan.model_dump(mode="json")
⋮----
item = risky[0]
⋮----
rms = _rms(plan.media.total_frames, -55.0)
⋮----
plan = make_cut_plan(kept_ranges=((0, 700),))
rms = _rms(plan.media.total_frames, -14.0)
⋮----
clips = _clips_with_word()
⋮----
plan_with_risks = plan.model_copy(update={"risky_cuts": risky})
⋮----
review = (tmp_path / "review_script.md").read_text(encoding="utf-8")
⋮----
clean_review = (tmp_path / "review_script.md").read_text(encoding="utf-8")
⋮----
risky = models.RiskyCut(
plan_with_risks = plan.model_copy(update={"risky_cuts": [risky]})
⋮----
payload = mcp_server._plan_impl(
⋮----
def test_agents_mentions_risky_cuts_within_line_limit() -> None
⋮----
text = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
⋮----
def _tight_plan(video: Path) -> models.CutPlan
⋮----
info = media.probe_media(video)
clips = [
rms = np.full(int(round(info.duration_sec * 100)), -60.0)
⋮----
video = make_mp4(name="qsin_chain.mp4", seconds=3.0)
plan = _tight_plan(video)
segment = next(
⋮----
chain = render._audio_chain(segment)
⋮----
video = make_mp4(name="qsin_render.mp4", seconds=3.0)
⋮----
output = tmp_path / "qsin_render.mp4"
work = tmp_path / "qsin_work"
⋮----
result = render.render_mp4(
⋮----
fps = plan.media.fps_num / plan.media.fps_den
````

## File: vf-cut/tests/test_v151_media_metadata.py
````python
video = make_mp4(name="metadata.mp4", seconds=2.0)
info = media.probe_media(video)
⋮----
source = tmp_path / "fake.mp4"
⋮----
payload = {
⋮----
info = media.probe_media(source)
⋮----
def test_media_info_legacy_defaults() -> None
⋮----
info = models.MediaInfo(
````

## File: vf-cut/tests/test_v20_acoustic.py
````python
def _bins(count: int, value: float = -55.0) -> np.ndarray
⋮----
def test_estimate_noise_floor_uses_percentile_8() -> None
⋮----
rms = _bins(100, -18.0)
⋮----
def test_find_valley_midpoint_uses_plateau_center() -> None
⋮----
rms = _bins(300, -18.0)
⋮----
valley = acoustic.find_valley_midpoint(rms, 1.0, 2.0)
⋮----
def test_find_valley_midpoint_rejects_short_or_low_contrast() -> None
⋮----
short = _bins(300, -18.0)
⋮----
low = _bins(300, -25.0)
⋮----
def test_snap_clip_boundaries_protects_attack_and_tail() -> None
⋮----
rms = _bins(300)
⋮----
def test_snap_clip_boundaries_protects_hf_fricative_tail() -> None
⋮----
rms = _bins(300, -55.0)
hf = _bins(300, -70.0)
⋮----
def test_acoustic_edge_cases_are_safe() -> None
⋮----
empty = np.array([], dtype=np.float64)
````

## File: vf-cut/tests/test_v20_golden_benchmark.py
````python
def _plan(make_cut_plan: Callable[..., models.CutPlan]) -> models.CutPlan
⋮----
def _rms(plan: models.CutPlan, *, silent_frames: int = 0) -> np.ndarray
⋮----
bins = int(plan.media.total_frames / 60 * 100) + 2
rms = np.full(bins, -60.0)
⋮----
start = int(segment.source_in_frame / 60 * 100)
end = int(segment.source_out_frame / 60 * 100)
⋮----
def test_perfect_plan_passes(make_cut_plan) -> None
⋮----
plan = _plan(make_cut_plan)
golden = benchmark.GoldenFixture(
⋮----
metrics = benchmark.evaluate_plan_against_golden(
⋮----
def test_mutilated_word_fails(make_cut_plan) -> None
⋮----
def test_leaked_repetition_fails(make_cut_plan) -> None
⋮----
def test_dead_air_fails(make_cut_plan) -> None
⋮----
rms = _rms(plan, silent_frames=100)
⋮----
metrics = benchmark.evaluate_plan_against_golden(plan, rms, golden)
⋮----
def test_empty_plan_fails_without_crash(make_cut_plan) -> None
⋮----
plan = _plan(make_cut_plan).model_copy(
````

## File: vf-cut/tests/test_v21_api_cli_and_defaults.py
````python
ROOT = Path(__file__).resolve().parents[1]
⋮----
def test_public_mcp_analyze_exposes_clip_parameters() -> None
⋮----
parameters = mcp_server.cut_analyze.parameters
⋮----
def test_cut_transcript_uses_seconds_not_samples(tmp_path: Path) -> None
⋮----
work = tmp_path / "work"
⋮----
payload = mcp_server._transcript_impl(str(work), 0, 40)
clip = payload["clips"][0]
⋮----
def test_default_output_names_use_video_stem_and_do_not_collide() -> None
⋮----
first = mcp_server._resolve_output_name(
second = mcp_server._resolve_output_name(
⋮----
def test_output_names_and_prefix_keep_priority() -> None
⋮----
def test_defaults_disable_preview_normalization_and_cap_true_peak() -> None
⋮----
render_params = inspect.signature(render.render_mp4).parameters
export_params = inspect.signature(mcp_server._export_impl).parameters
loudness_params = inspect.signature(
⋮----
plan = make_cut_plan(
clips = [
⋮----
review = (tmp_path / "review_script.md").read_text(encoding="utf-8")
⋮----
audit = planner._render_audit(
⋮----
def test_cli_health_returns_json_with_code_mtime() -> None
⋮----
result = subprocess.run(
⋮----
payload = json.loads(result.stdout)
````

## File: vf-cut/tests/test_v30_asr_batches.py
````python
kind=kind,  # type: ignore[arg-type]
⋮----
def _audio(seconds: float) -> np.ndarray
⋮----
class _Word
⋮----
def __init__(self, word: str, start: float, end: float) -> None
⋮----
class _Segment
⋮----
class _FakeModel
⋮----
def __init__(self, batches: list[list[_Segment]]) -> None
⋮----
def transcribe(self, audio: np.ndarray, **kwargs: object)
⋮----
result: list[list[_Segment]] = []
⋮----
words: list[_Word] = []
⋮----
word_start = start + 0.10 + index * 0.12
⋮----
clip = _clip(clip_id, 0.0, seconds)
audio = _audio(seconds)
⋮----
tokens = text.split()
step = seconds / max(1, len(tokens))
words = [
model = _FakeModel(
result = asr.transcribe_clips(
⋮----
def test_pack_clip_batches_limits_and_anchor_windows() -> None
⋮----
clips = [
audio = _audio(45.0)
⋮----
batches = asr.pack_clip_batches(
windows = [window for _, batch in batches for window in batch]
⋮----
def test_words_are_anchored_in_order_and_non_speech_is_not_sent() -> None
⋮----
audio = _audio(43.0)
batches = asr.pack_clip_batches(clips, audio)
model = _FakeModel(_segments_for_batches(batches))
⋮----
def test_hallucination_and_filler_flags() -> None
⋮----
hallucination = _transcribe_text(
⋮----
filler = _transcribe_text("né gente")
⋮----
def test_internal_stutter_is_informative_and_never_deletes_text() -> None
⋮----
stutter = _transcribe_text("do do Zuckerberg")
⋮----
clip = _transcribe_text(text)
⋮----
def test_retake_candidate_groups_and_numbered_lists_do_not() -> None
⋮----
audio = _audio(17.0)
⋮----
windows = batches[0][1]
⋮----
word_start = start + 0.1 + offset * 0.2
⋮----
numbered = [
numbered_windows = asr.pack_clip_batches(numbered, audio)[0][1]
numbered_words: list[_Word] = []
⋮----
tokens = ("1", "comprar", "leite") if clip_id == 0 else ("2", "comprar", "leite")
⋮----
numbered_model = _FakeModel(
numbered_result = asr.transcribe_clips(
````

## File: vf-cut/tests/test_v30_clips.py
````python
def _rms(seconds: float, value: float = -80.0) -> np.ndarray
⋮----
def _audio(seconds: float) -> np.ndarray
⋮----
def _vad(*segments: tuple[float, float])
⋮----
ranges = [
⋮----
def fake(audio, vad_options=None, sampling_rate=16000)
⋮----
def test_long_thought_pause_is_not_a_clip() -> None
⋮----
audio = _audio(8.0)
rms = _rms(8.0)
⋮----
result = clips.detect_atomic_clips(
⋮----
def test_internal_rms_valley_does_not_fragment_speech() -> None
⋮----
audio = _audio(2.0)
rms = _rms(2.0)
⋮----
def test_short_or_shallow_dip_keeps_single_clip() -> None
⋮----
def test_snap_expands_soft_consonant_and_tail() -> None
⋮----
clip = result[0]
⋮----
def test_loud_non_speech_block_is_preserved_and_short_noise_dropped() -> None
⋮----
long_audio = _audio(23.0)
long_rms = _rms(23.0, -6.0)
long_clips = clips.detect_atomic_clips(
⋮----
short_audio = _audio(1.0)
short_rms = _rms(1.0)
⋮----
short_clips = clips.detect_atomic_clips(
⋮----
def test_960s_clip_uses_exact_48k_sample_and_is_monotonic() -> None
⋮----
audio = _audio(960.0)
rms = _rms(960.0)
⋮----
def test_all_silent_audio_returns_empty() -> None
````

## File: vf-cut/tests/test_v30_e2e_preview_gain.py
````python
captured: list[str] = []
⋮----
def fake_run(command, **kwargs)
⋮----
filter_index = captured.index("-af")
⋮----
source = make_mp4("preview_gain_source.mp4", seconds=3.0)
info = media.probe_media(source)
⋮----
clip = models.AtomicClip(
plan = planner.build_plan(
output = tmp_path / "preview_gain.mp4"
⋮----
preview = render.probe_stream_info(output)
⋮----
source_video = make_mp4(
video = tmp_path / "e2e_v3_padded.mp4"
⋮----
work = tmp_path / "work"
exports = tmp_path / "exports"
⋮----
async def run() -> tuple[dict, dict, dict, dict, dict]
⋮----
health = await client.call_tool(
analyze = await client.call_tool(
transcript = await client.call_tool(
plan = await client.call_tool(
export = await client.call_tool(
⋮----
review = (work / "review_script.md").read_text(encoding="utf-8")
⋮----
outputs = {item["target"]: item for item in export["outputs"]}
⋮----
preview = render.probe_stream_info(outputs["preview"]["path"])
````

## File: vf-cut/tests/test_v30_mcp_clips.py
````python
video = make_mp4("clips.mp4", seconds=2.0, size="320x180")
work = tmp_path / "work"
clip = models.AtomicClip(
⋮----
result = mcp_server._analyze_impl(
⋮----
transcript = json.loads(
⋮----
state = json.loads(
⋮----
page = mcp_server._transcript_impl(str(work), 0, 40)
⋮----
cached = mcp_server._analyze_impl(
⋮----
def test_transcript_clip_pagination(tmp_path: Path) -> None
⋮----
clips = [
⋮----
page = mcp_server._transcript_impl(str(work), 0, 2, overlap=1)
````

## File: vf-cut/tests/test_v30_models.py
````python
def _media() -> models.MediaInfo
⋮----
def test_atomic_clip_validates_bounds_and_defaults() -> None
⋮----
clip = models.AtomicClip(
⋮----
def test_review_flag_accepts_planned_kinds() -> None
⋮----
flag = models.ReviewFlag(
⋮----
def test_cut_plan_v3_clip_fields_default_empty() -> None
⋮----
plan = models.CutPlan(
⋮----
def test_profiles_match_v31_table() -> None
⋮----
expected = {
⋮----
profile = models.AGGRESSIVENESS_PROFILES[name]  # type: ignore[index]
⋮----
def test_media_info_exposes_applied_gain_db() -> None
⋮----
video = make_mp4("gain.mp4", seconds=1.0)
work = tmp_path / "work"
⋮----
assets = media.ensure_analysis_assets(video, work)
⋮----
payload = json.loads((work / "media.json").read_text(encoding="utf-8"))
````

## File: vf-cut/tests/test_v30_planner_clips.py
````python
def _media(duration: float = 20.0, fps: int = 30) -> models.MediaInfo
⋮----
kind=kind,  # type: ignore[arg-type]
⋮----
flags=flags or [],  # type: ignore[arg-type]
⋮----
def _rms(duration: float, value: float = -80.0) -> np.ndarray
⋮----
rms = np.full(int(round(duration * 100)), value, dtype=np.float64)
⋮----
work = root / "work"
⋮----
def test_three_clips_make_three_silent_segments_and_profiles_are_monotonic() -> None
⋮----
media = _media(18.0)
clips = [
rms = _rms(18.0)
⋮----
plans = {
⋮----
aggressiveness=name,  # type: ignore[arg-type]
⋮----
def test_adjacent_kept_clips_merge_without_useless_cut() -> None
⋮----
media = _media(10.0)
⋮----
plan = planner.build_plan(
⋮----
def test_non_speech_audio_is_kept_and_flagged(tmp_path: Path) -> None
⋮----
media = _media(25.0)
⋮----
work = _work(tmp_path, media, clips, _rms(25.0, -6.0))
⋮----
plan = planner.build_cut_plan(work)
⋮----
review = (work / "review_script.md").read_text(encoding="utf-8")
⋮----
def test_internal_stutter_survives_and_is_only_a_review_flag() -> None
⋮----
media = _media(8.0)
⋮----
def test_retake_gate_and_merge_mode(tmp_path: Path) -> None
⋮----
media = _media(20.0)
⋮----
work = _work(tmp_path, media, clips, _rms(20.0))
⋮----
blocked = planner.build_cut_plan(work)
⋮----
merged = planner.build_cut_plan(
⋮----
diff = (work / "dropped_clips_diff.md").read_text(encoding="utf-8")
⋮----
def test_dry_run_does_not_write_any_file(tmp_path: Path) -> None
⋮----
clips = [_clip(0, 1.0, 2.0, text="um")]
work = _work(tmp_path, media, clips, _rms(10.0))
⋮----
before = {
⋮----
plan = planner.build_cut_plan(work, dry_run=True)
⋮----
after = {
````

## File: vf-cut/tests/test_v31_fricative_s_protection.py
````python
SAMPLE_RATE_16K = 16000
⋮----
rng = np.random.default_rng(seed)
count = max(1, int(round(seconds * SAMPLE_RATE_16K)))
noise = rng.standard_normal(count)
spectrum = np.fft.rfft(noise)
frequencies = np.fft.rfftfreq(count, 1.0 / SAMPLE_RATE_16K)
⋮----
filtered = np.fft.irfft(spectrum, n=count)
target = 10.0 ** (rms_dbfs / 20.0)
current = float(np.sqrt(np.mean(filtered * filtered)))
⋮----
def _synthetic_vowel_and_s() -> np.ndarray
⋮----
room = _band_noise(1.5, 20.0, 7500.0, -66.0, seed=7)
times = np.arange(int(0.5 * SAMPLE_RATE_16K)) / SAMPLE_RATE_16K
vowel = (0.10 * np.sin(2.0 * np.pi * 400.0 * times)).astype(np.float32)
fricative = _band_noise(0.14, 4000.0, 6000.0, -44.0, seed=11)
⋮----
def test_hf_detector_separates_fricative_from_low_vowel() -> None
⋮----
audio = _synthetic_vowel_and_s()
hf = acoustic.compute_hf_rms_db_10ms(audio)
floor = acoustic.estimate_hf_noise_floor_db(hf)
⋮----
fricative = float(np.median(hf[105:112]))
vowel = float(np.median(hf[60:90]))
⋮----
def test_hf_noise_floor_ignores_digital_silence_and_clamps() -> None
⋮----
values = np.full(100, -58.0, dtype=np.float64)
⋮----
def test_hf_detector_is_deterministic_and_handles_partial_frames() -> None
⋮----
audio = np.zeros(160 * 3 + 37, dtype=np.float32)
first = acoustic.compute_hf_rms_db_10ms(audio)
second = acoustic.compute_hf_rms_db_10ms(audio)
````

## File: vf-cut/tests/test_v31_models_contract.py
````python
def test_atomic_clip_v31_protection_fields_default() -> None
⋮----
clip = models.AtomicClip(
⋮----
def test_atomic_clip_v31_vad_speech_prob_is_a_probability() -> None
⋮----
def test_clip_and_review_flags_accept_v31_kinds() -> None
⋮----
flag = models.ReviewFlag(
````

## File: vf-cut/tests/test_v31_no_empty_delete_and_planner.py
````python
flags=flags or [],  # type: ignore[arg-type]
⋮----
def _media(duration: float = 8.0, fps: int = 30) -> models.MediaInfo
⋮----
def _rms(duration: float, value: float = -60.0) -> np.ndarray
⋮----
def _audio(seconds: float) -> np.ndarray
⋮----
class _Word
⋮----
def __init__(self, word: str, start: float, end: float) -> None
⋮----
class _Segment
⋮----
class _FakeModel
⋮----
def __init__(self, segments: list[_Segment]) -> None
⋮----
def transcribe(self, audio: np.ndarray, **kwargs: object)
⋮----
def _transcribe_clip(clip: models.AtomicClip) -> models.AtomicClip
⋮----
audio = _audio((clip.end_sample - clip.start_sample) / models.SAMPLE_RATE)
empty = _Segment("", 0.0, audio.size / 16000.0, [])
model = _FakeModel([empty, empty])
result = asr.transcribe_clips(
⋮----
clip = _clip(0, 0.0, seconds)
audio = _audio(seconds)
tokens = text.split()
step = seconds / max(1, len(tokens))
words = [
model = _FakeModel(
⋮----
def test_empty_text_with_high_vad_is_kept_as_empty_asr_check() -> None
⋮----
result = _transcribe_clip(_clip(0, 0.0, 0.4, vad_speech_prob=0.85))
⋮----
def test_empty_text_with_low_vad_and_short_duration_is_hallucination() -> None
⋮----
result = _transcribe_clip(_clip(0, 0.0, 0.4, vad_speech_prob=0.10))
⋮----
def test_empty_text_with_low_vad_but_long_duration_is_kept() -> None
⋮----
result = _transcribe_clip(_clip(0, 0.0, 2.0, vad_speech_prob=0.10))
⋮----
def test_internal_restart_is_informative_and_keeps_text() -> None
⋮----
result = _transcribe_text("Quando der... Quando der problema")
⋮----
def test_stutter_without_restart_marker_is_not_internal_restart() -> None
⋮----
result = _transcribe_text("do do Zuckerberg")
⋮----
def test_default_batches_stay_within_25_seconds_and_use_050_separator() -> None
⋮----
clips = [
audio = _audio(33.0)
⋮----
batches = asr.pack_clip_batches(clips, audio)
⋮----
first_windows = batches[0][1]
⋮----
def test_mmss_d_never_emits_sixty_tenths() -> None
⋮----
def test_audit_risky_cuts_uses_real_clip_id_and_edge_word() -> None
⋮----
media = _media(4.0)
clip = _clip(7, 1.0, 1.5, text="as cidades finais")
rms = _rms(4.0)
plan = planner.build_plan(
segment = plan.segments[-1]
edge_sample = models.frame_to_sample(
⋮----
risky = planner.audit_risky_cuts(
⋮----
def test_clip_plan_counts_protected_edges() -> None
⋮----
def test_auto_drop_retakes_does_not_drop_partial_three_word_clip() -> None
⋮----
def test_auto_drop_retakes_drops_full_similar_take() -> None
⋮----
kinds = {flag.kind for flag in plan.review_flags}
⋮----
review = (tmp_path / "review_script.md").read_text(encoding="utf-8")
⋮----
def test_clip_review_script_uses_real_risky_clip_id(tmp_path) -> None
⋮----
clip = _clip(3, 1.0, 1.5, text="as cidades finais")
⋮----
plan = plan.model_copy(update={"risky_cuts": risky})
````

## File: vf-cut/tests/test_v31_read_coverage_gate.py
````python
def _write_transcript(work: Path, count: int) -> None
⋮----
clips = [
⋮----
def _write_minimal_work(work: Path, count: int = 5) -> None
⋮----
media = models.MediaInfo(
⋮----
clips = json.loads(
⋮----
def _read_state(work: Path) -> dict[str, object]
⋮----
def test_pagination_records_read_state_and_completes(tmp_path: Path) -> None
⋮----
work = tmp_path / "work"
⋮----
first = mcp_server._transcript_impl(str(work), 0, 40)
⋮----
state = _read_state(work)
⋮----
second = mcp_server._transcript_impl(str(work), 35, 40)
⋮----
third = mcp_server._transcript_impl(str(work), 70, 40)
⋮----
def test_changed_transcript_resets_stale_read_state(tmp_path: Path) -> None
⋮----
second = mcp_server._transcript_impl(str(work), 0, 40)
⋮----
payload = _plan(work, require_full_read=True)
⋮----
def test_cut_plan_passes_after_full_read(tmp_path: Path) -> None
⋮----
dry_work = tmp_path / "dry"
⋮----
dry = _plan(dry_work, require_full_read=True, dry_run=True)
⋮----
unchecked_work = tmp_path / "unchecked"
⋮----
unchecked = _plan(unchecked_work, require_full_read=False)
⋮----
def test_analyze_exposes_v31_silence_parameters() -> None
⋮----
parameters = inspect.signature(
⋮----
def test_public_analyze_exposes_v31_silence_parameters() -> None
⋮----
properties = mcp_server.cut_analyze.parameters["properties"]
⋮----
def test_public_cut_plan_requires_full_read_by_default() -> None
⋮----
properties = mcp_server.cut_plan.parameters["properties"]
⋮----
def test_recut_export_reports_project_beside_source(tmp_path: Path) -> None
⋮----
payload = mcp_server._export_impl(
⋮----
recut_output = next(
````

## File: vf-cut/tests/test_v31_recut_gate_clips.py
````python
SAMPLE_RATE_16K = 16000
⋮----
def _audio(seconds: float) -> np.ndarray
⋮----
def _rms(seconds: float, value: float = -80.0) -> np.ndarray
⋮----
def _probs(seconds: float, value: float = 1.0) -> np.ndarray
⋮----
rng = np.random.default_rng(seed)
count = max(1, int(round(seconds * SAMPLE_RATE_16K)))
noise = rng.standard_normal(count)
spectrum = np.fft.rfft(noise)
frequencies = np.fft.rfftfreq(count, 1.0 / SAMPLE_RATE_16K)
⋮----
filtered = np.fft.irfft(spectrum, n=count)
target = 10.0 ** (rms_dbfs / 20.0)
current = float(np.sqrt(np.mean(filtered * filtered)))
⋮----
def _rms_from_audio(audio: np.ndarray) -> np.ndarray
⋮----
frame = 160
usable = (audio.size // frame) * frame
frames = audio[:usable].reshape(-1, frame).astype(np.float64)
rms = np.sqrt(np.mean(frames * frames, axis=1))
⋮----
def test_quiet_s_tail_is_preserved_by_dual_band_gate() -> None
⋮----
room = _band_noise(1.5, 20.0, 7500.0, -66.0, seed=3)
times = np.arange(int(0.5 * SAMPLE_RATE_16K)) / SAMPLE_RATE_16K
vowel = (0.10 * np.sin(2.0 * np.pi * 400.0 * times)).astype(np.float32)
fricative = _band_noise(0.14, 4000.0, 6000.0, -44.0, seed=5)
audio = np.concatenate(
rms = _rms_from_audio(audio)
⋮----
result = clips.detect_atomic_clips(
⋮----
clip = result[0]
⋮----
def test_continuous_six_second_speech_is_one_block() -> None
⋮----
rms = _rms(6.0, -20.0)
⋮----
def test_pure_breath_splits_only_long_blocks() -> None
⋮----
rms = _rms(8.0, -20.0)
⋮----
probs = _probs(8.0)
⋮----
def test_manual_silence_threshold_overrides_auto_calibration() -> None
⋮----
rms = _rms(1.0, -30.0)
⋮----
automatic = clips.detect_atomic_clips(
manual = clips.detect_atomic_clips(
⋮----
def test_long_thought_pause_becomes_zero_blocks() -> None
⋮----
def test_internal_rms_valley_never_fragments_continuous_speech() -> None
⋮----
rms = _rms(2.0)
⋮----
def test_low_vad_long_audio_is_non_speech_and_short_noise_is_dropped() -> None
⋮----
long = clips.detect_atomic_clips(
⋮----
short_rms = _rms(1.0)
⋮----
short = clips.detect_atomic_clips(
⋮----
def test_audible_fragment_shorter_than_min_audible_is_dropped() -> None
⋮----
rms = _rms(1.0)
````

## File: vf-cut/tests/test_v32_asr_25s_and_rescue.py
````python
def _clip(clip_id: int, start: float, end: float) -> models.AtomicClip
⋮----
def _audio(seconds: float) -> np.ndarray
⋮----
class _Word
⋮----
class _Segment
⋮----
class _FakeModel
⋮----
def __init__(self, segments: list[_Segment]) -> None
⋮----
def transcribe(self, audio: np.ndarray, **kwargs: object)
⋮----
def test_default_batches_stay_within_25_seconds() -> None
⋮----
clips = [
⋮----
batches = asr.pack_clip_batches(clips, _audio(48.0))
⋮----
windows = [window for _, batch in batches for window in batch]
⋮----
def test_single_clip_longer_than_limit_goes_alone() -> None
⋮----
batches = asr.pack_clip_batches(clips, _audio(37.0))
⋮----
def test_words_are_stored_with_absolute_timestamps() -> None
⋮----
clips = [_clip(0, 0.0, 1.0), _clip(1, 2.0, 3.0)]
model = _FakeModel(
⋮----
result = asr.transcribe_clips(
⋮----
first = result.clips[0]
second = result.clips[1]
⋮----
def test_rescue_recovers_under_transcribed_clip() -> None
⋮----
clip = _clip(0, 1.0, 4.4)
⋮----
rescued = result.clips[0]
⋮----
def test_rescue_recovers_empty_short_clip() -> None
⋮----
clip = _clip(0, 0.0, 0.6)
⋮----
def test_rescue_is_not_called_when_word_density_is_sufficient() -> None
⋮----
clip = _clip(0, 0.0, 2.0)
⋮----
def test_rescue_keeps_empty_clip_when_nothing_is_recovered() -> None
````

## File: vf-cut/tests/test_v32_long_gaps_and_health.py
````python
def _words(text: str, start_sec: float) -> list[models.Word]
⋮----
words: list[models.Word] = []
cursor = start_sec
⋮----
end_sec = start_sec + max(0.5, len(words) * 0.2 + 0.4)
⋮----
def _media(duration_sec: float) -> models.MediaInfo
⋮----
work = root / "work"
⋮----
media = _media(duration_sec)
⋮----
payload = {
⋮----
clips = [_clip(0, 0.0, "numa entrevista para o podcast")]
work = _write_work(
⋮----
compact = mcp_server._transcript_impl(str(work), 0, 40)
⋮----
full = mcp_server._transcript_impl(
⋮----
words = full["clips"][0]["words"]
⋮----
left = _clip(
right = _clip(
rms = np.full(800, -20.0, dtype=np.float64)
⋮----
blocked = _plan(work, dry_run=True)
⋮----
trimmed = _plan(
⋮----
export = mcp_server._export_impl(
⋮----
def test_cut_plan_exposes_long_silent_gaps(tmp_path: Path) -> None
⋮----
clips = [
⋮----
payload = _plan(work)
⋮----
review = (work / "review_script.md").read_text(encoding="utf-8")
⋮----
def test_cut_health_runs_vad_on_non_empty_audio(tmp_path: Path) -> None
⋮----
result = mcp_server._health_impl(str(tmp_path / "work"))
⋮----
vad = result["vad"]
````

## File: vf-cut/tests/test_v32_models_contract.py
````python
def _media() -> models.MediaInfo
⋮----
def _word(index: int, start: float, end: float, text: str) -> models.Word
⋮----
def test_atomic_clip_v32_words_default_empty_and_accepts_words() -> None
⋮----
clip = models.AtomicClip(
⋮----
words = [
clip_with_words = models.AtomicClip(
⋮----
def test_clip_trim_requires_at_least_one_boundary() -> None
⋮----
end_trim = models.ClipTrim(
⋮----
start_trim = models.ClipTrim(
⋮----
both = models.ClipTrim(
⋮----
def test_long_silent_gap_validates_bounds() -> None
⋮----
gap = models.LongSilentGap(
⋮----
def test_residual_repetition_accepts_v32_kinds_and_action() -> None
⋮----
residual = models.ResidualRepetition(
⋮----
def test_cut_plan_v32_fields_default_empty() -> None
⋮----
plan = models.CutPlan(
````

## File: vf-cut/tests/test_v32_triple_gate_and_trims.py
````python
def _words(text: str, start_sec: float) -> list[models.Word]
⋮----
words: list[models.Word] = []
cursor = start_sec
⋮----
def _clip(clip_id: int, start_sec: float, text: str) -> models.AtomicClip
⋮----
words = _words(text, start_sec)
end_sec = start_sec + max(0.5, len(words) * 0.2)
⋮----
words = _words_with_gap(
end_sec = start_sec + max(0.5, len(words) * 0.2 + 0.4)
⋮----
def test_fragmented_retake_groups_aborted_takes_before_full_take() -> None
⋮----
fragments = [
full = _clip(
⋮----
residuals = _gate([*fragments, full])
⋮----
kinds = {residual.kind for residual in residuals}
⋮----
covered = {
⋮----
def test_containment_retake_catches_short_aborted_take() -> None
⋮----
clips = [
⋮----
residuals = _gate(clips)
⋮----
def test_boundary_overlap_suggests_exact_trim_index() -> None
⋮----
left = _clip(
right = _clip(
⋮----
residuals = _gate([left, right])
⋮----
boundary = [
⋮----
action = boundary[0].suggested_action
⋮----
def test_boundary_overlap_uses_trim_when_left_has_context() -> None
⋮----
def test_gate_triple_ignores_functional_short_clips_and_ordinals() -> None
⋮----
def test_gate_triple_respects_ninety_second_window() -> None
⋮----
text = "o governo bloqueou a venda do produto sem explicação"
⋮----
def test_apply_clip_trims_uses_safe_valley() -> None
⋮----
text = (
clip = _clip_with_gap(
rms = np.full(400, -20.0, dtype=np.float64)
⋮----
def test_apply_clip_trims_reverts_without_safe_valley() -> None
⋮----
text = "o avião da companhia aérea Nenhuma companhia aérea"
⋮----
def test_apply_clip_trims_force_cuts_flat_valley() -> None
⋮----
def test_clip_trim_requires_words_and_valid_index() -> None
⋮----
no_words = models.AtomicClip(
⋮----
clip = _clip(2, 0.0, "uma duas tres")
⋮----
media = models.MediaInfo(
⋮----
plan = planner.build_plan(
⋮----
review = (tmp_path / "review_script.md").read_text(encoding="utf-8")
⋮----
def test_trim_resolves_boundary_overlap_and_opens_gate() -> None
⋮----
left = _clip_with_gap(
⋮----
rms = np.full(800, -20.0, dtype=np.float64)
⋮----
untrimmed = planner.build_plan(
⋮----
trimmed = planner.build_plan(
⋮----
def test_force_trim_sets_fifteen_ms_minimum_fade() -> None
⋮----
minimum = int(0.006 * models.SAMPLE_RATE)
````

## File: vf-cut/tests/test_v33_editorial_guards_and_glossary.py
````python
def _words(text: str, start_sec: float = 0.0) -> list[models.Word]
⋮----
words: list[models.Word] = []
cursor = start_sec
⋮----
words = _words(text, start_sec)
⋮----
flags=flags or [],  # type: ignore[arg-type]
⋮----
def _media(duration_sec: float = 120.0) -> models.MediaInfo
⋮----
work = root / "work"
⋮----
media = _media(duration_sec)
⋮----
payload = {"clips": [clip.model_dump(mode="json") for clip in clips]}
⋮----
left = _clip(1, 0.0, left_text)
right = _clip(2, 4.0, right_text)
⋮----
unique = _clip(
kept = _clip(1, 30.0, "outro assunto diferente sem relação")
work = _write_work(tmp_path, [unique, kept], duration_sec=60.0)
⋮----
blocked = mcp_server._plan_impl(
⋮----
export = mcp_server._export_impl(
⋮----
confirmed = mcp_server._plan_impl(
⋮----
export_after = mcp_server._export_impl(
⋮----
def test_hallucination_and_filler_drops_do_not_warn() -> None
⋮----
hallucination = _clip(
filler = _clip(
kept = _clip(1, 30.0, "conteúdo principal do episódio")
plan = planner.build_plan(
⋮----
def test_broken_continuity_after_dropped_clips() -> None
⋮----
previous = _clip(7, 0.0, "Essa parte termina bem.")
first_drop = _clip(8, 3.0, "curto")
second_drop = _clip(9, 5.0, "curto")
current = _clip(10, 8.0, "essa evolução mostra o resultado")
⋮----
warning = plan.broken_continuity_warnings[0]
⋮----
clips = [
work = _write_work(tmp_path, clips, duration_sec=100.0)
⋮----
def _boom(*args: object, **kwargs: object) -> object
⋮----
payload = mcp_server._plan_impl(
⋮----
review = (work / "review_script.md").read_text(encoding="utf-8")
⋮----
work = tmp_path / "work"
⋮----
video = make_mp4("sample_only.mp4", seconds=2.0, size="320x180")
⋮----
clip = _clip(0, 0.2, "Sam Altman e Anthropic", end_sec=1.8)
captured: dict[str, object] = {}
⋮----
sampled = mcp_server._analyze_impl(
⋮----
full = mcp_server._analyze_impl(
````

## File: vf-cut/tests/test_v33_hallucinations_and_glossary.py
````python
def test_isolated_hallucination_phrases_are_flagged() -> None
⋮----
clips = [
⋮----
def test_non_isolated_short_phrase_is_not_a_hallucination() -> None
⋮----
def test_short_real_word_is_not_a_hallucination() -> None
⋮----
clips = [_clip(0, 0.0, 0.6, "Hoje")]
⋮----
def test_long_real_phrase_is_protected_from_hallucination() -> None
⋮----
class _GlossaryModel
⋮----
def __init__(self) -> None
⋮----
def transcribe(self, audio: np.ndarray, **kwargs: object)
⋮----
def test_sample_clips_for_glossary_caps_audio() -> None
⋮----
audio = np.zeros(200 * 16000, dtype=np.float32)
⋮----
model = _GlossaryModel()
⋮----
result = asr.sample_clips_for_glossary(
⋮----
def test_sample_clips_for_glossary_without_speech() -> None
````

## File: vf-cut/tests/test_v33_mechanics_and_trims.py
````python
def _clip(clip_id: int, start: float, end: float) -> models.AtomicClip
⋮----
words: list[models.Word] = []
cursor = 0.0
⋮----
words = _words_with_gaps(text, gaps)
⋮----
def test_tight_padding_preserves_profile_pads() -> None
⋮----
first = _clip(1, 1.0, 2.0)
second = _clip(2, 4.0, 5.0)
groups = [
⋮----
intervals = planner._clip_padded_intervals(
⋮----
def test_trimmed_edges_receive_zero_padding() -> None
⋮----
def test_clip_trim_applies_start_and_end_together() -> None
⋮----
clip = _clip_with_gaps(
rms = np.full(300, -20.0, dtype=np.float64)
⋮----
def test_force_trim_with_overlapping_words_never_reverts() -> None
⋮----
clip = models.AtomicClip(
⋮----
def test_force_trim_sets_at_least_15ms_fade() -> None
⋮----
clip = _clip_with_gaps(12, "um dois tres quatro", {2})
media = models.MediaInfo(
⋮----
plan = planner.build_plan(
⋮----
base = plan.profile.crossfade_ms * 48
⋮----
def test_trim_with_both_boundaries_reverts_atomically() -> None
````

## File: vf-cut/tests/test_v33_models_contract.py
````python
def _media() -> models.MediaInfo
⋮----
def _gap() -> models.LongSilentGap
⋮----
def test_clip_trim_accepts_start_end_or_both() -> None
⋮----
start = models.ClipTrim(
end = models.ClipTrim(
both = models.ClipTrim(
⋮----
def test_atomic_clip_trim_flags_default_false() -> None
⋮----
clip = models.AtomicClip(
⋮----
def test_long_silent_gap_visual_fields() -> None
⋮----
gap = _gap()
⋮----
checked = gap.model_copy(
⋮----
def test_short_boundary_echo_residual_is_accepted() -> None
⋮----
residual = models.ResidualRepetition(
⋮----
def test_aborted_clip_residual_is_accepted() -> None
⋮----
def test_v33_warning_models_and_plan_defaults() -> None
⋮----
destructive = models.DestructiveDropWarning(
broken = models.BrokenContinuityWarning(
⋮----
plan = models.CutPlan(
⋮----
def test_verify_summary_defaults_and_plan_field() -> None
⋮----
summary = models.VerifySummary()
````

## File: vf-cut/tests/test_v33_visual_and_av_offset.py
````python
def _rms_with_block() -> np.ndarray
⋮----
rms = np.full(200, -80.0, dtype=np.float64)
⋮----
def _probs(n_bins: int) -> np.ndarray
⋮----
static = tmp_path / "static.mp4"
⋮----
animated = make_mp4("animated.mp4", seconds=2.0, audio="none")
⋮----
def test_av_start_offset_shifts_clips_by_1440_samples() -> None
⋮----
rms = _rms_with_block()
audio = np.zeros(32000, dtype=np.float32)
⋮----
base = clips.detect_atomic_clips(
shifted = clips.detect_atomic_clips(
⋮----
def test_negative_av_offset_clamps_at_zero() -> None
````

## File: vf-cut/tests/test_v34_asr_hallucinations_and_sample.py
````python
def _words(count: int, *, start_sec: float = 0.3) -> list[SimpleNamespace]
⋮----
words: list[SimpleNamespace] = []
⋮----
start = start_sec + index * 0.03
⋮----
class _FakeSegmentModel
⋮----
def transcribe(self, audio: np.ndarray, **kwargs: object)
⋮----
segment = SimpleNamespace(
info = SimpleNamespace(
⋮----
def test_impossible_speech_rate_is_hallucination() -> None
⋮----
rapid_22 = _clip(
rapid_14 = _clip(
⋮----
def test_short_credit_and_noise_tokens_are_hallucinations() -> None
⋮----
clips = [
⋮----
def test_um_and_e_isso_are_not_hallucinations() -> None
⋮----
def test_rescue_rejects_impossible_speech_rate() -> None
⋮----
clip = _clip(0, 0.0, 0.5, "")
model = _FakeSegmentModel(_words(6))
audio = np.zeros(int(0.5 * asr.ASR_SAMPLE_RATE), dtype=np.float32)
⋮----
def test_rescue_disables_hotwords_for_short_clips() -> None
⋮----
short = _clip(0, 0.0, 0.8, "")
long = _clip(1, 0.0, 1.5, "")
short_model = _FakeSegmentModel([])
long_model = _FakeSegmentModel([])
short_audio = np.zeros(int(0.8 * asr.ASR_SAMPLE_RATE), dtype=np.float32)
long_audio = np.zeros(int(1.5 * asr.ASR_SAMPLE_RATE), dtype=np.float32)
⋮----
def test_rescue_skips_crisper_backend() -> None
⋮----
class _BoomModel
⋮----
def transcribe(self, *args: object, **kwargs: object)
⋮----
clip = _clip(0, 0.0, 1.5, "")
⋮----
def test_rescue_rejects_high_compression_segment() -> None
⋮----
model = _FakeSegmentModel(
⋮----
def test_isolated_clip_at_end_is_isolated() -> None
⋮----
previous = _clip(0, 0.0, 1.0, "frase anterior completa")
last = _clip(1, 1.05, 1.6, "Tchau.")
⋮----
class _SampleModel
⋮----
def __init__(self, text: str = "Sam Altman e Anthropic") -> None
⋮----
clips: list[models.AtomicClip] = []
cursor = 0.0
⋮----
clip_duration = first_duration if index == 0 else duration
⋮----
def test_sample_glossary_uses_three_real_windows_and_skips_cta() -> None
⋮----
clips = _sample_clips(30)
audio = np.zeros(
⋮----
start = (clip.start_sample * asr.ASR_SAMPLE_RATE) // models.SAMPLE_RATE
end = (clip.end_sample * asr.ASR_SAMPLE_RATE) // models.SAMPLE_RATE
⋮----
model = _SampleModel()
⋮----
result = asr.sample_clips_for_glossary(
⋮----
def test_sample_glossary_short_video_does_not_duplicate_clips() -> None
⋮----
clips = _sample_clips(2, duration=5.0, first_duration=5.0)
⋮----
clips = _sample_clips(1)
⋮----
def _factory(model_size: str, *, device: str, compute_type: str)
````

## File: vf-cut/tests/test_v34_planner_bugs_and_trims.py
````python
def _media(duration: float = 10.0) -> models.MediaInfo
⋮----
def test_trimmed_edge_is_never_merged_back() -> None
⋮----
left = _clip(1, 1.0, 2.0)
⋮----
right = _clip(2, 2.05, 3.0)
⋮----
groups = planner._clip_groups(
⋮----
def test_force_trim_with_overlapping_words_uses_real_min_rms() -> None
⋮----
words = [
clip = _clip(0, 0.0, 1.0, words=words)
rms = np.full(100, -20.0, dtype=np.float64)
⋮----
def test_expected_start_word_mismatch_fails_closed() -> None
⋮----
def test_expected_end_word_mismatch_fails_closed() -> None
⋮----
def test_padding_does_not_invade_dropped_neighbor() -> None
⋮----
clips = [
dropped = {11}
⋮----
intervals = planner._clip_padded_intervals(
⋮----
def test_j_cut_exposes_real_last_word_for_handle_check() -> None
⋮----
plan = planner.build_plan(
⋮----
def test_merge_remove_then_add_trim_upserts_same_clip() -> None
⋮----
clip = _clip(45, 0.0, 1.5, words=words)
⋮----
def _gate(clips: list[models.AtomicClip]) -> list[models.ResidualRepetition]
⋮----
def test_portuguese_number_words_match_digits() -> None
⋮----
left = _clip(
right = _clip(
⋮----
residuals = _gate([left, right])
⋮----
def test_aborted_clip_is_blocking() -> None
⋮----
residuals = _gate(clips)
⋮----
def test_short_boundary_bridge_and_final_particle() -> None
⋮----
bridged = [
particle = [
⋮----
residuals = _gate(bridged + particle)
⋮----
def test_destructive_trim_triggers_warning() -> None
⋮----
source = _clip(60, 0.0, 6.0, words=words)
keeper = _clip(61, 30.0, 35.0, text="outro assunto sem relacao")
⋮----
def test_broken_continuity_handles_comma_and_ignores_hallucination() -> None
⋮----
previous = _clip(
dropped = _clip(75, 2.0, 4.0, text="clipe removido")
current = _clip(
⋮----
hallucination = _clip(
⋮----
clean = _clip(
⋮----
result = planner._broken_continuity_warnings(
⋮----
def test_gap_visual_cache_avoids_repeated_probe(tmp_path, monkeypatch) -> None
⋮----
gap_count = len(plan.long_silent_gaps)
calls: list[tuple[float, float]] = []
⋮----
def _probe(path, start, end, **kwargs)
⋮----
first = planner._probe_long_silent_gaps(plan, tmp_path)
⋮----
cache_path = tmp_path / "gap_visual_cache.json"
⋮----
second = planner._probe_long_silent_gaps(plan, tmp_path)
⋮----
unchecked = plan.model_copy(
dry = planner._probe_long_silent_gaps(
⋮----
repaired = planner._probe_long_silent_gaps(plan, tmp_path)
⋮----
def _write_work(root, clips: list[models.AtomicClip]) -> Path
⋮----
work = root / "work"
⋮----
media = _media(20.0)
⋮----
payload = {"clips": [clip.model_dump(mode="json") for clip in clips]}
⋮----
def test_auto_retake_is_labeled_in_dropped_diff(tmp_path) -> None
⋮----
first = _clip(0, 1.0, 3.0, text="mesma frase completa com palavras")
⋮----
keeper = _clip(1, 4.0, 6.0, text="mesma frase completa com palavras")
⋮----
work = _write_work(tmp_path, [first, keeper])
⋮----
plan = planner.build_cut_plan(
⋮----
review = (work / "dropped_clips_diff.md").read_text(encoding="utf-8")
⋮----
def test_hallucination_count_includes_already_discarded_clip(tmp_path) -> None
⋮----
hallucination = _clip(0, 1.0, 2.0, text="Tchau.")
⋮----
keeper = _clip(1, 4.0, 6.0, text="conteudo real do video")
work = _write_work(tmp_path, [hallucination, keeper])
````

## File: vf-cut/tests/test_v35_clips_and_hotwords_echo.py
````python
SAMPLE_RATE_16K = 16000
⋮----
def _audio(seconds: float) -> np.ndarray
⋮----
def _rms(seconds: float, value: float) -> np.ndarray
⋮----
def _probs(seconds: float, value: float) -> np.ndarray
⋮----
def test_hard_low_vad_is_discarded_not_promoted_to_speech() -> None
⋮----
result = clips.detect_atomic_clips(
⋮----
def test_loud_low_vad_is_non_speech_audio() -> None
⋮----
def test_normal_vad_stays_speech() -> None
⋮----
def test_hotwords_echo_is_hallucination() -> None
⋮----
hotwords = (
clip = _clip(
⋮----
def test_real_sentence_with_hotwords_is_not_echo() -> None
⋮----
def test_short_impossible_phrases_are_hallucinations() -> None
⋮----
clips = [
⋮----
def test_two_fast_real_words_are_not_hallucination() -> None
⋮----
clip = _clip(0, 0.4, "Muito bom")
⋮----
def test_hotwords_echo_none_is_false() -> None
````

## File: vf-cut/tests/test_v35_gate_and_editorial_guards.py
````python
def _media(duration: float = 20.0) -> models.MediaInfo
⋮----
def _clip(clip_id: int, start: float, text: str) -> models.AtomicClip
⋮----
words = [
⋮----
def _gate(clips: list[models.AtomicClip]) -> list[models.ResidualRepetition]
⋮----
def test_number_tokens_are_compared_as_subsets() -> None
⋮----
def test_um_and_uma_are_not_numbers() -> None
⋮----
def test_fragmented_numbers_catch_decimal_retake() -> None
⋮----
right = _clip(
fragments = [
⋮----
residuals = _gate([*fragments, right])
⋮----
def test_containment_ignores_article_uma() -> None
⋮----
left = _clip(
⋮----
residuals = _gate([left, right])
⋮----
def test_boundary_numbers_only_use_the_edge_window() -> None
⋮----
def test_universal_one_word_echo_preserves_accents() -> None
⋮----
cases = [
⋮----
left = _clip_with_words(1, 0.0, left_text)
right = _clip(2, 5.0, right_text)
⋮----
echo = next(
⋮----
def test_accent_difference_does_not_trigger_echo() -> None
⋮----
left = _clip(1, 0.0, "comecou do zero e")
right = _clip(2, 5.0, "é praticamente tudo novo")
⋮----
def test_short_aborted_clip_with_comma() -> None
⋮----
left = _clip(112, 0.0, "enquanto a IA,")
right = _clip(113, 5.0, "agora quando a IA ganha escala")
⋮----
def test_consecutive_drop_group_triggers_warning() -> None
⋮----
dropped = [
keeper = _clip(100, 10.0, "conteudo principal do episodio")
⋮----
warnings = planner._destructive_drop_warnings(
⋮----
def test_take_order_inversion_triggers_warning() -> None
⋮----
earlier = _clip(
later = _clip(
⋮----
def test_take_order_inversion_is_inviolable() -> None
⋮----
def test_build_plan_take_order_inversion_is_inviolable() -> None
⋮----
plan = planner.build_plan(
⋮----
def test_audit_and_review_show_confirmation_ids(tmp_path) -> None
⋮----
clips = [
⋮----
audit = planner._render_audit(
⋮----
review = (tmp_path / "review_script.md").read_text(encoding="utf-8")
````

## File: vf-cut/tests/test_v35_verify_and_llm_ergonomics.py
````python
def _media(duration: float = 4.0) -> models.MediaInfo
⋮----
def _clip() -> models.AtomicClip
⋮----
class _FakeModel
⋮----
def __init__(self) -> None
⋮----
def transcribe(self, audio: np.ndarray, **kwargs: object)
⋮----
words = [
segment = SimpleNamespace(
info = SimpleNamespace(
⋮----
plan = planner.build_plan(
before = [segment.model_dump(mode="json") for segment in plan.segments]
audio = np.zeros(4 * 16000, dtype=np.float32)
⋮----
summary = verify.run_read_only_verify(
⋮----
script = (tmp_path / "verify_script.md").read_text(encoding="utf-8")
⋮----
after = [segment.model_dump(mode="json") for segment in plan.segments]
⋮----
payload = {
⋮----
samples = (
⋮----
work = tmp_path / "work"
flagged = models.AtomicClip(
normal = models.AtomicClip(
⋮----
payload = mcp_server._transcript_impl(str(work), 0, 40)
⋮----
clips = payload["clips"]
⋮----
def test_analyze_default_min_silence_is_220() -> None
⋮----
parameters = inspect.signature(
⋮----
clip = models.AtomicClip(
⋮----
payload = _plan_payload(
⋮----
summary = payload["verify_summary"]
⋮----
saved = json.loads(
⋮----
def _unexpected(*args: object, **kwargs: object) -> None
⋮----
payload = _plan_payload(work, dry_run=True, verify_audio=True)
⋮----
def test_verify_audio_requires_analysis_wav(tmp_path: Path) -> None
````

## File: vf-cut/tests/test_v36_export_verify_gate.py
````python
def _source(tmp_path: Path) -> Path
⋮----
path = tmp_path / "source.mp4"
⋮----
def _plan(tmp_path: Path) -> models.CutPlan
⋮----
source = _source(tmp_path)
clip = models.AtomicClip(
media = models.MediaInfo(
⋮----
dead = dead_silences or []
repetitions = heard_repetitions or []
⋮----
def test_public_cut_export_requires_verify_by_default() -> None
⋮----
properties = mcp_server.cut_export.parameters["properties"]
⋮----
def test_export_blocks_when_verify_was_not_run(tmp_path: Path) -> None
⋮----
work = tmp_path / "work"
plan = _plan(tmp_path)
⋮----
payload = _export(work, tmp_path)
⋮----
def test_export_blocks_stale_verify_signature(tmp_path: Path) -> None
⋮----
def test_export_blocks_pending_dead_silences(tmp_path: Path) -> None
⋮----
summary = _valid_summary(
⋮----
def test_export_blocks_unconfirmed_heard_repetitions(tmp_path: Path) -> None
⋮----
def test_confirmed_keep_does_not_bypass_verify(tmp_path: Path) -> None
⋮----
def test_export_allows_confirm_verify_clip(tmp_path: Path) -> None
⋮----
def test_export_dry_run_skips_verify_gate(tmp_path: Path) -> None
⋮----
payload = _export(work, tmp_path, dry_run=True)
⋮----
def test_verify_passed_requires_signature_and_no_pending(tmp_path: Path) -> None
⋮----
def test_cut_plan_rejects_excision_without_word_proof(tmp_path: Path) -> None
````

## File: vf-cut/tests/test_v36_gate_excision_and_continuity.py
````python
def _words_with_gaps(text: str, gaps: set[int]) -> list[models.Word]
⋮----
words: list[models.Word] = []
cursor = 0.0
⋮----
def _clip(clip_id: int, start: float, text: str) -> models.AtomicClip
⋮----
def _gate(clips: list[models.AtomicClip]) -> list[models.ResidualRepetition]
⋮----
def _media(duration: float = 3.0) -> models.MediaInfo
⋮----
def test_excision_removes_middle_words_and_returns_range() -> None
⋮----
clip = _clip_with_gaps(
trim = models.ClipTrim(
⋮----
def test_multiple_excisions_are_applied_in_reverse_order() -> None
⋮----
def test_overlapping_excisions_raise() -> None
⋮----
def test_excision_word_mismatch_is_atomic() -> None
⋮----
before = clip.model_copy(deep=True)
⋮----
def test_excision_removes_internal_restart_flag() -> None
⋮----
text = (
clip = _clip_with_gaps(5, text, set(), flags=["INTERNAL_RESTART"])
⋮----
def test_short_boundary_echo_blocks_e_to_e() -> None
⋮----
left = _clip(91, 0.0, "vai a público e")
right = _clip(92, 5.0, "e fala agora")
⋮----
residuals = _gate([left, right])
⋮----
def test_short_boundary_echo_does_not_block_e_to_accented_e() -> None
⋮----
left = _clip(1, 0.0, "comecou do zero e")
right = _clip(2, 5.0, "é praticamente tudo novo")
⋮----
def test_short_boundary_echo_skips_initial_article() -> None
⋮----
left = _clip(13, 0.0, "treinamento.")
right = _clip(14, 5.0, "o treinamento em cima da mesa")
⋮----
echo = next(
⋮----
def test_short_boundary_echo_detects_phonetic_stumble() -> None
⋮----
left = _clip_with_gaps(40, "esquecer o nome tecto.", set())
right = _clip(41, 5.0, "técnico, tá?")
⋮----
def test_boundary_overlap_detects_content_tail_to_head() -> None
⋮----
left = _clip_with_gaps(
right = _clip(
⋮----
overlap = next(
⋮----
clip = _clip_with_gaps(clip_id, text, set(), flags=["INTERNAL_RESTART"])
⋮----
residuals = _gate([clip])
⋮----
internal = [
⋮----
action = internal[0].suggested_action
⋮----
ranges = action.get("excise_ranges")
⋮----
action["trim_start_at_word_index"]  # type: ignore[arg-type]
⋮----
plan = planner.build_plan(
⋮----
def test_broken_continuity_detects_dangling_connector() -> None
⋮----
clips = [
⋮----
warnings = planner._broken_continuity_warnings(clips, {84})
⋮----
def test_broken_continuity_detects_anaphoric_pronoun() -> None
⋮----
warnings = planner._broken_continuity_warnings(clips, {77})
⋮----
work = tmp_path / "work"
⋮----
media = _media()
clip = _clip_with_gaps(1, "um dois tres", set())
⋮----
payload = {"clips": [clip.model_dump(mode="json")]}
⋮----
captured: dict[str, object] = {}
⋮----
def fake_verify(*args, **kwargs)
⋮----
plan = planner.build_cut_plan(
⋮----
def test_build_plan_with_excision_splits_segment_and_uses_fade() -> None
⋮----
gap = plan.segments[1].audio_source_in_sample - (
````

## File: vf-cut/tests/test_v36_verify_and_clips.py
````python
def _media() -> models.MediaInfo
⋮----
def _plan(**overrides: object) -> models.CutPlan
⋮----
values: dict[str, object] = {
⋮----
def test_cut_plan_version_is_40() -> None
⋮----
def test_cut_plan_rejects_old_version() -> None
⋮----
def test_cut_plan_has_confirm_verify_clip_ids() -> None
⋮----
plan = _plan()
⋮----
def test_clip_excision_validates_bounds_and_defaults() -> None
⋮----
excision = models.ClipExcision(
⋮----
def test_clip_trim_accepts_excise_ranges_alone_or_combined() -> None
⋮----
alone = models.ClipTrim(clip_id=63, excise_ranges=[excision])
combined = models.ClipTrim(
⋮----
def test_residual_accepts_internal_restart() -> None
⋮----
residual = models.ResidualRepetition(
⋮----
def test_verify_summary_has_plan_signature() -> None
⋮----
summary = models.VerifySummary()
⋮----
rng = np.random.default_rng(seed)
count = max(1, int(round(seconds * 16000)))
noise = rng.standard_normal(count)
spectrum = np.fft.rfft(noise)
frequencies = np.fft.rfftfreq(count, 1.0 / 16000)
⋮----
filtered = np.fft.irfft(spectrum, n=count)
target = 10.0 ** (rms_dbfs / 20.0)
current = float(np.sqrt(np.mean(filtered * filtered)))
⋮----
def _rms_from_audio(audio: np.ndarray) -> np.ndarray
⋮----
frame = 160
usable = (audio.size // frame) * frame
frames = audio[:usable].reshape(-1, frame).astype(np.float64)
rms = np.sqrt(np.mean(frames * frames, axis=1))
⋮----
def test_isolated_glitch_bridges_short_pause() -> None
⋮----
rms = np.full(200, -40.0, dtype=np.float64)
⋮----
probs = np.zeros(200, dtype=np.float64)
⋮----
result = clips.detect_atomic_clips(
⋮----
def test_quiet_s_tail_is_not_bridged() -> None
⋮----
room = _band_noise(1.5, 20.0, 7500.0, -66.0, seed=3)
times = np.arange(int(0.5 * 16000)) / 16000
vowel = (0.10 * np.sin(2.0 * np.pi * 400.0 * times)).astype(np.float32)
fricative = _band_noise(0.10, 4000.0, 6000.0, -44.0, seed=5)
audio = np.concatenate(
rms = _rms_from_audio(audio)
⋮----
start = models.seconds_to_samples(start_sec)
⋮----
def test_short_journal_phrase_is_hallucination() -> None
⋮----
clip = _asr_clip(0, 0.0, 0.36, "Jornal Brasil Atual.")
⋮----
def test_desculpa_and_beijo_are_isolated_hallucinations() -> None
⋮----
desculpa = _asr_clip(0, 10.0, 1.8, "Desculpa")
beijo = _asr_clip(1, 20.0, 0.5, "Beijo.")
⋮----
def test_short_two_word_clip_between_silences_is_hallucination() -> None
⋮----
before = _asr_clip(0, 0.0, 1.0, "conteudo anterior")
target = _asr_clip(1, 11.0, 0.4, "É isso.")
after = _asr_clip(2, 21.4, 0.6, "conteudo seguinte")
⋮----
def _segmented_plan() -> models.CutPlan
⋮----
clip = models.AtomicClip(
⋮----
def test_plan_signature_is_deterministic_and_changes_with_plan() -> None
⋮----
plan = _segmented_plan()
signature = verify.compute_plan_signature(plan)
⋮----
changed_segments = [
⋮----
def _mapping_for_seconds(seconds: list[float]) -> list[dict[str, object]]
⋮----
mapping: list[dict[str, object]] = []
cursor = 0
⋮----
end = cursor + int(round(duration * 16000))
⋮----
cursor = end
⋮----
def test_verify_chunks_follow_segment_boundaries() -> None
⋮----
audio = np.zeros(60 * 16000, dtype=np.float32)
mapping = _mapping_for_seconds([8.0] * 7 + [4.0])
⋮----
chunks = verify._build_verify_chunks(audio, mapping)
⋮----
def test_verify_chunks_split_long_segment_at_valley() -> None
⋮----
audio = np.zeros(40 * 16000, dtype=np.float32)
mapping = _mapping_for_seconds([40.0])
⋮----
def test_transcribe_stitched_uses_segment_chunks(monkeypatch) -> None
⋮----
class Recorder
⋮----
def __init__(self) -> None
⋮----
def transcribe(self, chunk: np.ndarray, **kwargs: object)
⋮----
info = SimpleNamespace(
⋮----
recorder = Recorder()
⋮----
def test_dead_silences_use_source_noise_floor() -> None
⋮----
audio = np.full(2 * 16000, 0.008, dtype=np.float32)
mapping = _mapping_for_seconds([2.0])
⋮----
def test_kept_clips_exclude_dropped_ids() -> None
⋮----
clips = [
plan = _plan(dropped_clip_ids=[20])
⋮----
kept = verify._kept_clips(clips, plan)
⋮----
def test_junction_lines_ignore_dropped_clips() -> None
⋮----
mapping = [
⋮----
lines = verify._junction_lines(
⋮----
def test_heard_repetitions_ignore_que_que_and_add_actions() -> None
⋮----
mapping = _mapping_for_seconds([4.0])
que_que = [
repeated = [
⋮----
que_que_reps = verify._heard_repetitions(que_que, mapping)
repeated_reps = verify._heard_repetitions(repeated, mapping)
⋮----
ngram = [
⋮----
def test_heard_repetitions_ignore_rhetorical_contrast() -> None
⋮----
mapping = _mapping_for_seconds([6.0])
words = (
heard = [
⋮----
repetitions = verify._heard_repetitions(heard, mapping)
````

## File: vf-cut/tests/test_v37_isolated_asr_and_hotwords.py
````python
kind=kind,  # type: ignore[arg-type]
⋮----
def _audio(seconds: float) -> np.ndarray
⋮----
class _Word
⋮----
def __init__(self, word: str, start: float, end: float) -> None
⋮----
class _Segment
⋮----
class _FakeIsolatedModel
⋮----
def __init__(self, segments_per_call: list[list[_Segment]]) -> None
⋮----
def transcribe(self, audio: np.ndarray, **kwargs: object)
⋮----
segments = self.segments_per_call.pop(0)
⋮----
def _isolated_segment(text: str, start: float = 0.30) -> _Segment
⋮----
words = []
⋮----
word_start = start + index * 0.20
⋮----
def test_isolate_clips_calls_model_once_per_speech_clip() -> None
⋮----
clips = [
model = _FakeIsolatedModel(
⋮----
result = asr.transcribe_clips(
⋮----
clip = _clip(0, 0.0, 38.0)
⋮----
def test_isolate_clips_skips_non_speech_clips() -> None
⋮----
def _unexpected_factory(*args: object, **kwargs: object) -> None
⋮----
def test_hotwords_echo_does_not_delete_real_speech() -> None
⋮----
clip = models.AtomicClip(
⋮----
def test_pure_hotwords_dump_is_still_hallucination() -> None
⋮----
text = (
⋮----
def test_hotwords_echo_respects_duration_limit() -> None
⋮----
def test_detect_internal_restart_mid_clause() -> None
⋮----
def test_detect_internal_restart_keeps_classic_prefix() -> None
⋮----
def test_detect_internal_restart_does_not_flag_new_sentence() -> None
⋮----
def test_isolate_clips_false_keeps_batch_mode(monkeypatch) -> None
⋮----
words = [
model = _FakeIsolatedModel([[_Segment("um dois tres quatro cinco seis", words)]])
````

## File: vf-cut/tests/test_v37_restart_direction_and_boundaries.py
````python
def _words(text: str) -> list[models.Word]
⋮----
words: list[models.Word] = []
cursor = 0.0
⋮----
def _media(duration: float = 6.0) -> models.MediaInfo
⋮----
def _gate(clips: list[models.AtomicClip]) -> list[models.ResidualRepetition]
⋮----
residuals = _gate([clip])
internal = [
⋮----
action = internal[0].suggested_action
⋮----
trim = models.ClipTrim(
⋮----
for item in action["excise_ranges"]  # type: ignore[union-attr]
⋮----
action["trim_start_at_word_index"]  # type: ignore[arg-type]
⋮----
clip = _clip(clip_id, text)
⋮----
action = _internal_action(clip)
fixed = _apply_action(clip, action)
⋮----
def test_internal_restart_c88_excises_left_abort() -> None
⋮----
clip = _clip(
⋮----
excisions = action["excise_ranges"]
⋮----
def test_internal_restart_c89_excises_left_abort() -> None
⋮----
def test_internal_restart_start_zero_uses_trim_start() -> None
⋮----
clip = _clip(90, "Quando der, Quando der problema")
⋮----
def test_exact_two_word_echo_blocks_even_stopwords() -> None
⋮----
left = _clip(40, "a conversa terminou de um", flags=[])
right = _clip(41, "De um lado a Anthropic quer regras", flags=[])
⋮----
residuals = _gate([left, right])
⋮----
echo = next(
⋮----
def test_repeated_prefix_with_number_correction_blocks() -> None
⋮----
left = _clip(80, "a gente passou 10 anos", flags=[])
right = _clip(81, "A gente passou muitos anos", flags=[])
⋮----
def test_repeated_prefix_with_inserted_word_blocks() -> None
⋮----
left = _clip(89, "Vamos debater aqui embaixo, vamos", flags=[])
right = _clip(90, "debater aqui nos comentários", flags=[])
⋮----
def test_comma_before_trailing_particle_does_not_overtrim() -> None
⋮----
left = _clip(
right = _clip(85, "você tivesse um botão", flags=[])
⋮----
def test_dangling_article_after_drop_blocks_and_warns() -> None
⋮----
left = _clip(84, "agora eu quero saber o", flags=[], start=0.0)
dropped = _clip(85, "trecho descartado", flags=[], start=6.0)
right = _clip(86, "Você acha que funciona", flags=[], start=12.0)
⋮----
warnings = planner._broken_continuity_warnings(
⋮----
aborted = next(
⋮----
def test_build_plan_persists_confirm_verify_clip_ids() -> None
⋮----
clip = _clip(81, "cuidando para ninguém usar", flags=[])
other = _clip(82, "outro trecho mantido", flags=[], start=6.0)
⋮----
plan = planner.build_plan(
⋮----
def test_merge_preserves_confirm_verify_clip_ids(tmp_path) -> None
⋮----
work = tmp_path / "work"
⋮----
media = _media()
⋮----
payload = {"clips": [clip.model_dump(mode="json")]}
⋮----
first = planner.build_cut_plan(
second = planner.build_cut_plan(
⋮----
def test_audit_and_review_show_confirm_verify_ids(tmp_path) -> None
⋮----
audit = planner._render_audit(
⋮----
review = (tmp_path / "review_script.md").read_text(encoding="utf-8")
⋮----
def test_has_internal_restart_matches_mid_clause_cases() -> None
````

## File: vf-cut/tests/test_v37_verify_no_bypass.py
````python
def _clip(text: str) -> models.AtomicClip
⋮----
words = [
⋮----
def _mapping() -> list[dict[str, object]]
⋮----
def _heard(text: str, start: float = 0.0) -> list[dict[str, object]]
⋮----
def test_verify_ignores_stopword_only_repetition() -> None
⋮----
heard = _heard("se você acha que se você acha que")
⋮----
repetitions = verify._heard_repetitions(
⋮----
def test_verify_detects_real_repetition_with_numbered_words() -> None
⋮----
clip = _clip("Vamos debater aqui nos comentários")
heard = _heard(
⋮----
ngram = [
⋮----
numbered = ngram[0]["numbered_words"]
⋮----
def test_cut_plan_and_cli_expose_verify_confirmation() -> None
⋮----
properties = mcp_server.cut_plan.parameters["properties"]
⋮----
args = cli._build_parser().parse_args(
⋮----
def test_verify_detects_soltou_real_repetition() -> None
````

## File: vf-cut/tests/test_v38_fuzzy_restart_verify_and_guards.py
````python
def _words(text: str) -> list[models.Word]
⋮----
words: list[models.Word] = []
⋮----
start = index * 0.20
⋮----
def _media() -> models.MediaInfo
⋮----
def _gate(clips: list[models.AtomicClip]) -> list[models.ResidualRepetition]
⋮----
trim = models.ClipTrim(
⋮----
for item in action["excise_ranges"]  # type: ignore[union-attr]
⋮----
action["trim_start_at_word_index"]  # type: ignore[arg-type]
⋮----
def test_asr_detects_restart_with_inserted_stopword() -> None
⋮----
text = (
⋮----
def test_planner_detects_restart_with_inserted_stopword() -> None
⋮----
def test_planner_excises_left_take_with_inserted_stopword() -> None
⋮----
clip = _clip(81, text)
⋮----
residuals = _gate([clip])
internal = [
⋮----
action = internal[0].suggested_action
⋮----
fixed = _apply_action(clip, action)
⋮----
def test_fuzzy_restart_span_starts_at_left_clause() -> None
⋮----
left = ["cuidando", "que", "ninguem", "precisasse"]
right = ["cuidando", "para", "ninguem", "usar"]
⋮----
span = planner._find_internal_restart_span(left, right)
⋮----
def test_fuzzy_restart_does_not_match_unrelated_clause() -> None
⋮----
left = ["cuidando", "para", "que", "ninguem", "precisasse"]
right = ["outra", "frase", "completamente", "diferente"]
⋮----
def _mapping() -> list[dict[str, object]]
⋮----
def _heard(text: str) -> list[dict[str, object]]
⋮----
def test_edit_sec_maps_back_to_source_sec() -> None
⋮----
def test_verify_fuzzy_restart_c81_has_discard_suggestion() -> None
⋮----
repetitions = verify._heard_repetitions(
⋮----
fuzzy = [
⋮----
suggestion = fuzzy[0]["discard_range_suggestion"]
⋮----
def test_short_retake_c17_c18_is_blocked() -> None
⋮----
left = _clip(17, "Já se inscreve!", flags=[])
right = _clip(
⋮----
residuals = _gate([left, right])
⋮----
def test_short_exact_prefix_without_content_blocks() -> None
⋮----
left = _clip(17, "E aí?", flags=[])
right = _clip(18, "E aí vamos ver", flags=[])
⋮----
def test_unique_content_guard_catches_c98() -> None
⋮----
dropped = _clip(
kept = _clip(
⋮----
warnings = planner._destructive_drop_warnings(
⋮----
def test_exclusive_date_guard_catches_c4() -> None
⋮----
kept = _clip(5, "a Cognition", flags=[])
⋮----
def test_zero_and_one_are_not_exclusive_numeric_data() -> None
⋮----
dropped = _clip(4, "1 0", flags=[])
kept = _clip(5, "outro clipe", flags=[])
⋮----
def test_verify_ngram_restart_has_discard_suggestion() -> None
⋮----
text = "Vamos debater aqui nos comentários vamos debater aqui"
clip = _clip(1, text, flags=[])
⋮----
ngram = [
````

## File: vf-cut/tests/test_v38_tail_protection_and_surgical_fade.py
````python
def test_min_rms_cut_end_never_enters_previous_word() -> None
⋮----
rms = np.full(200, -20.0, dtype=np.float64)
⋮----
clip = _clip()
lower = models.seconds_to_samples(1.0)
upper = models.seconds_to_samples(1.2)
⋮----
candidate = planner._min_rms_cut(
⋮----
def test_min_rms_cut_start_never_enters_next_word() -> None
⋮----
def test_tail_protected_cut_preserves_decay_and_breath() -> None
⋮----
rms = np.full(200, -60.0, dtype=np.float64)
⋮----
hf = np.full(200, -75.0, dtype=np.float64)
⋮----
candidate = planner._tail_protected_cut(
⋮----
def test_tail_protected_cut_handles_touching_words() -> None
⋮----
clip = _clip(next_start=1.005)
⋮----
def test_trim_end_applies_tail_protection() -> None
⋮----
clip = _clip(next_start=1.12)
⋮----
def test_excision_left_edge_applies_tail_protection() -> None
⋮----
clip = models.AtomicClip(
⋮----
def _plan_clip(clip_id: int, start: float) -> models.AtomicClip
⋮----
words = []
⋮----
word_start = start + index * 0.20
⋮----
def _media(duration: float) -> models.MediaInfo
⋮----
def test_surgical_fade_only_on_forced_edge() -> None
⋮----
clips = [
plan = planner.build_plan(
⋮----
base = plan.profile.crossfade_ms * 48
⋮----
def test_verify_discard_range_snaps_to_valley() -> None
⋮----
rms = np.full(1000, -60.0, dtype=np.float64)
⋮----
ranges = [
⋮----
def test_verify_discard_range_forces_fades() -> None
````

## File: vf-cut/tests/test_v39_tail_whisper_take_and_repeats.py
````python
def test_punctuation_only_low_vad_is_hallucination() -> None
⋮----
clip = _clip(0, 0.0, 2.0, ".", vad=0.10)
⋮----
def test_punctuation_only_high_vad_is_empty_check() -> None
⋮----
clip = _clip(0, 0.0, 2.0, ".", vad=0.80)
⋮----
def test_empty_text_long_low_vad_remains_empty_check() -> None
⋮----
clip = _clip(0, 0.0, 2.0, "", vad=0.10)
⋮----
clip = _clip(0, 0.0, duration, text)
⋮----
def _normal_speech_clips() -> list[models.AtomicClip]
⋮----
def test_isolated_whisper_below_median_is_hallucination() -> None
⋮----
whisper = _clip(5, 20.0, 21.0, "Controle", peak_db=-26.0)
⋮----
def test_loud_punchline_is_not_whisper_hallucination() -> None
⋮----
punchline = _clip(5, 20.0, 20.8, "Absurdo!", peak_db=-7.0, vad=0.95)
⋮----
def test_whisper_filter_requires_five_speech_clips() -> None
⋮----
whisper = _clip(0, 0.0, 1.0, "Controle", peak_db=-26.0)
⋮----
def test_unpunctuated_repeat_span_is_detected() -> None
⋮----
tokens = asr._normalize_tokens(
⋮----
def test_unpunctuated_new_sentence_is_not_restart() -> None
⋮----
def _words_at(text: str, start: float = 0.0) -> list[models.Word]
⋮----
word_list = words if words is not None else _words_at(text, start)
duration = max(1.0, len(word_list) * 0.2 + 0.5)
⋮----
def test_tail_protected_cut_does_not_add_breath_when_rms_rises() -> None
⋮----
clip = models.AtomicClip(
rms = np.full(200, -60.0, dtype=np.float64)
⋮----
hf = np.full(200, -75.0, dtype=np.float64)
⋮----
candidate = planner._tail_protected_cut(
⋮----
def test_tail_protected_cut_uses_syllable_valley_without_pause() -> None
⋮----
rms = np.full(200, -20.0, dtype=np.float64)
⋮----
def test_short_boundary_echo_prefers_trimming_right_start() -> None
⋮----
left = _planner_clip(
right = _planner_clip(
rms = np.full(300, -20.0, dtype=np.float64)
⋮----
residuals = _residuals([left, right], rms_db_10ms=rms)
echo = next(
⋮----
def _control_words() -> list[models.Word]
⋮----
def test_content_echo_after_terminal_is_allowed() -> None
⋮----
def test_single_word_question_echo_blocks() -> None
⋮----
def test_long_sentence_content_echo_after_terminal_is_allowed() -> None
⋮----
left = _planner_clip(expected_clip_id, left_text)
⋮----
residuals = _residuals([left, right])
⋮----
def test_content_tail_head_match_accepts_two_content_plus_phonetic_third() -> None
⋮----
left = _planner_clip(71, "velocidade na resposta na página")
⋮----
overlap = next(
⋮----
def test_planner_detects_unpunctuated_internal_restart() -> None
⋮----
text = "e o negócio escreve e o negócio escreve e testa"
clip = _planner_clip(9, text, flags=["INTERNAL_RESTART"])
⋮----
residuals = _residuals([clip])
internal = next(
⋮----
trim = models.ClipTrim(
⋮----
def test_aborted_clip_trims_trailing_preposition() -> None
⋮----
c10 = _planner_clip(
following = _planner_clip(
⋮----
residuals = _residuals([c10, following])
item = next(
⋮----
def test_take_order_inversion_includes_aborted_later_take() -> None
⋮----
earlier = _planner_clip(
later = _planner_clip(
⋮----
warnings = planner._destructive_drop_warnings(
⋮----
def _split_media() -> models.MediaInfo
⋮----
def test_review_and_verify_slice_text_for_split_clip(tmp_path) -> None
⋮----
words = [
clip = _planner_clip(
plan = planner.build_plan(
⋮----
review = (tmp_path / "review_script.md").read_text(encoding="utf-8")
⋮----
mapping = [
lines = verify._junction_lines([clip], mapping)
⋮----
def test_clip_text_in_range_falls_back_without_words() -> None
⋮----
clip = _clip(1, 0.0, 1.0, "texto")
⋮----
def test_verify_skips_credit_segment(monkeypatch) -> None
⋮----
class CreditModel
⋮----
def transcribe(self, chunk: np.ndarray, **kwargs: object)
⋮----
segments = [
⋮----
audio = np.zeros(2 * 16000, dtype=np.float32)
````

## File: vf-cut/tests/test_v391_stabilization.py
````python
def _words(text: str, start: float) -> list[models.Word]
⋮----
words = _words(text, start)
⋮----
def test_junction_lines_convert_16k_mapping_to_48k_words() -> None
⋮----
left = _clip(
right = _clip(
mapping = [
⋮----
lines = verify._junction_lines([left, right], mapping)
⋮----
def test_repeated_ahem_is_hallucination() -> None
⋮----
clip = _clip(0, 0.0, 0.8, "Ahem, ahem.")
⋮----
def test_e_ai_isolated_by_one_second_is_hallucination() -> None
⋮----
previous = _clip(0, 0.0, 1.0, "fala anterior")
target = _clip(1, 2.0, 4.0, "E aí")
⋮----
def test_e_ai_in_continuous_dialogue_is_not_hallucination() -> None
⋮----
target = _clip(1, 1.2, 3.2, "E aí")
⋮----
def test_tail_peak_to_peak_ignores_early_whisper_end() -> None
⋮----
clip = _clip(1, 0.5, 1.2, "x")
rms = np.full(120, -60.0, dtype=np.float64)
⋮----
hf = np.full(120, -75.0, dtype=np.float64)
⋮----
candidate = planner._tail_protected_cut(
⋮----
def test_c17_c18_stopword_echo_does_not_block() -> None
⋮----
left = _planner_clip(
right = _planner_clip(
⋮----
residuals = _gate([left, right])
⋮----
def test_c82_c83_terminal_period_blocks_offset_echo() -> None
⋮----
def test_c40_c41_phonetic_stumble_never_trims_right() -> None
⋮----
rms = np.full(400, -60.0, dtype=np.float64)
⋮----
residuals = _gate([left, right], rms_db_10ms=rms)
echo = next(
⋮----
words = source.words[start_word:]
⋮----
def test_excise_ranges_unique_content_warns() -> None
⋮----
source = _planner_clip(
working = _working_clip(source, 8)
trim = models.ClipTrim(
⋮----
warnings = planner._destructive_drop_warnings(
⋮----
def test_discard_range_unique_content_warns() -> None
⋮----
discard = models.DiscardRange(
⋮----
def test_confirmed_unique_cta_stays_blocked() -> None
⋮----
cta = _planner_clip(
⋮----
def test_confirmed_cta_group_stays_blocked() -> None
⋮----
first = _planner_clip(
second = _planner_clip(
⋮----
def test_tail_peak_fallback_does_not_crash() -> None
⋮----
clip = _clip(1, 0.0, 1.0, "x")
rms = np.full(100, -20.0, dtype=np.float64)
hf = np.full(100, -75.0, dtype=np.float64)
⋮----
def test_confirmed_sponsor_block_is_released() -> None
⋮----
sponsor = _planner_clip(
⋮----
def test_excise_covered_retake_does_not_warn() -> None
⋮----
working = _working_clip(source, 6)
````

## File: vf-cut/tests/test_v40_aligner_and_clean_cuts.py
````python
def _vocab() -> dict[str, int]
⋮----
characters = "abcdefghijklmnopqrstuvwxyz"
⋮----
class _Tokenizer
⋮----
def __init__(self, vocab: dict[str, int]) -> None
⋮----
def get_vocab(self) -> dict[str, int]
⋮----
class _Processor
⋮----
def __call__(self, audio: np.ndarray, **kwargs: object)
⋮----
class _Model
⋮----
def __init__(self, logits: np.ndarray) -> None
⋮----
def __call__(self, **kwargs: object)
⋮----
logits = np.full((frames, vocab_size), -10.0, dtype=np.float32)
path = [blank_id]
⋮----
token = path[frame] if frame < len(path) else blank_id
⋮----
def _tokens_for(text: str, vocab: dict[str, int]) -> list[int]
⋮----
normalized = aligner._normalize_word_for_ctc(text)
⋮----
def load(model_id: str, device: str)
⋮----
def test_viterbi_align_tokens_finds_exact_frames() -> None
⋮----
vocab = _vocab()
token_ids = [vocab["a"], vocab["b"]]
logits = _logits_from_path(token_ids, 7, len(vocab))
log_probs = logits - np.logaddexp.reduce(
⋮----
spans = aligner._viterbi_align_tokens(
⋮----
def test_align_clip_words_corrects_120ms_shift() -> None
⋮----
token_ids = _tokens_for("teste", vocab)
logits = _logits_from_path(token_ids, 21, len(vocab))
processor = _Processor(vocab)
model = _Model(logits)
expected_start = int(round(1 * (16000 / 21) * 3))
expected_end = int(round(10 * (16000 / 21) * 3))
shift = models.seconds_to_samples(0.12)
word = models.Word(
clip = models.AtomicClip(
⋮----
aligned = aligner.align_clip_words(
⋮----
def test_align_clip_words_preserves_numbers_and_symbols() -> None
⋮----
texts = ["2.1", "N8N", "100%"]
token_ids: list[int] = []
⋮----
logits = _logits_from_path(
⋮----
words = [
⋮----
def test_align_clips_for_trims_only_selected_and_cache_hit(tmp_path) -> None
⋮----
calls = {"count": 0}
⋮----
def loader(model_id: str, device: str)
⋮----
first = models.AtomicClip(
second = models.AtomicClip(
audio = np.zeros(2 * 16000, dtype=np.float32)
⋮----
def fail_loader(model_id: str, device: str)
⋮----
def test_align_clips_for_trims_empty_ids_is_noop(tmp_path) -> None
⋮----
def test_align_clip_words_edge_cases() -> None
⋮----
empty = models.AtomicClip(
⋮----
short_audio = models.AtomicClip(
````

## File: vf-cut/tests/test_v40_clean_gate_and_verify.py
````python
def _words(text: str, start: float = 0.0) -> list[models.Word]
⋮----
words = _words(text, start)
⋮----
def _media(duration: float = 4.0) -> models.MediaInfo
⋮----
def test_internal_restart_ignores_stopword_only_and_contrast() -> None
⋮----
stopword_only = (
contrast = "Um agente não, um agente ele trabalha"
⋮----
def test_terminal_single_word_echo_blocks() -> None
⋮----
residuals = _gate(
⋮----
def test_terminal_two_token_phrase_echo_is_allowed() -> None
⋮----
def test_terminal_two_word_echo_still_blocks() -> None
⋮----
left = _clip(
right = _clip(
⋮----
residuals = _gate([left, right])
⋮----
def test_phonetic_stumble_still_trims_left_not_right() -> None
⋮----
left = _clip(40, "Pode esquecer o nome tecto.")
right = _clip(41, "Técnico, tá? Esses testes", start=3.0)
rms = np.full(400, -60.0, dtype=np.float64)
⋮----
residuals = _gate([left, right], rms_db_10ms=rms)
echo = next(
⋮----
def test_start_protected_boundary_keeps_attack_cushion() -> None
⋮----
dropped = models.Word(
kept = models.Word(
clip = models.AtomicClip(
rms = np.full(120, -20.0, dtype=np.float64)
hf = np.full(120, -75.0, dtype=np.float64)
⋮----
candidate = planner._start_protected_boundary(
⋮----
def test_forced_fade_is_six_ms_on_tight() -> None
⋮----
clip = _clip(1, "um dois tres", start=1.0)
plan = planner.build_plan(
⋮----
def test_containment_catches_c85_c86() -> None
⋮----
def test_confirm_drop_threshold_is_five_words() -> None
⋮----
cta = _clip(
warnings = planner._destructive_drop_warnings(
⋮----
def test_confirm_drop_sponsor_is_released() -> None
⋮----
sponsor = _clip(
⋮----
work = root / "work"
⋮----
media = _media(duration_sec)
⋮----
payload = {"clips": [clip.model_dump(mode="json") for clip in clips]}
⋮----
clip = _clip(1, "um dois tres", start=0.2)
work = _write_work(tmp_path, [clip])
⋮----
plan = planner.build_cut_plan(
⋮----
response = mcp_server._plan_impl(
⋮----
def _heard(text: str, start: float = 0.0) -> list[dict[str, object]]
⋮----
def _mapping(clip_id: int, duration: float) -> list[dict[str, object]]
⋮----
def test_heard_repetitions_accepts_four_words_with_one_content() -> None
⋮----
heard = [
⋮----
repetitions = verify._heard_repetitions(
⋮----
def test_heard_repetitions_ignores_generic_three_gram() -> None
⋮----
def test_heard_repetitions_flags_autocorrection_c63() -> None
⋮----
heard = _heard(
⋮----
item = next(
⋮----
def test_autocorrection_cannot_be_confirmed() -> None
⋮----
item = {
plan = SimpleNamespace(
⋮----
pending = mcp_server._unconfirmed_verify_repetitions(plan)
⋮----
def test_genuine_anaphora_can_be_confirmed() -> None
⋮----
def test_junction_text_detects_c4_c5_echo() -> None
⋮----
items = verify._junction_text_repetitions(
⋮----
def test_junction_text_detects_c85_c86_retake() -> None
⋮----
def test_health_impl_exposes_aligner() -> None
⋮----
payload = mcp_server._health_impl()
````

## File: vf-cut/tests/test_v41_aligner_gpu_and_inviolable_guards.py
````python
def _vocab() -> dict[str, int]
⋮----
characters = "abcdefghijklmnopqrstuvwxyz"
⋮----
def _accent_vocab() -> dict[str, int]
⋮----
class _Tokenizer
⋮----
def __init__(self, vocab: dict[str, int]) -> None
⋮----
def get_vocab(self) -> dict[str, int]
⋮----
class _Processor
⋮----
def __call__(self, audio: np.ndarray, **kwargs: object)
⋮----
class _Model
⋮----
def __init__(self, logits: np.ndarray) -> None
⋮----
def __call__(self, **kwargs: object)
⋮----
class _MoveTensor
⋮----
def __init__(self, value: np.ndarray) -> None
⋮----
def to(self, device: object)
⋮----
class _DeviceProcessor
⋮----
tensor = _MoveTensor(
⋮----
class _DeviceModel
⋮----
def parameters(self)
⋮----
def __call__(self, **inputs: object)
⋮----
class _FailingModel
⋮----
logits = np.full((frames, vocab_size), -10.0, dtype=np.float32)
path = [blank_id]
⋮----
token = path[frame] if frame < len(path) else blank_id
⋮----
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
best = score[frame - 1, state]
previous = state
⋮----
best = score[frame - 1, state - 1]
previous = state - 1
⋮----
best = score[frame - 1, state - 2]
previous = state - 2
token = states[state]
⋮----
end_candidates = [state_count - 1]
⋮----
end_state = max(
⋮----
path = [0] * frames
⋮----
previous = int(back[frame, path[frame]])
⋮----
spans: list[tuple[int, int]] = []
⋮----
token_state = 2 * token_index + 1
token_frames = [
⋮----
def _tokens_for(text: str, vocab: dict[str, int]) -> list[int]
⋮----
normalized = aligner._normalize_word_for_ctc(text)
⋮----
tokens = text.split()
words = [
⋮----
def _audio(seconds: float = 1.0) -> np.ndarray
⋮----
def test_v41_package_version() -> None
⋮----
def test_v41_cut_plan_keeps_version_4_and_adds_aligner_error() -> None
⋮----
fields = models.CutPlan.model_fields
⋮----
def test_v41_project_root_finds_source_checkout() -> None
⋮----
root = setup_local._project_root()
⋮----
def test_v41_isolated_low_confidence_clip_becomes_hallucination() -> None
⋮----
clips = [
⋮----
def test_v41_isolated_clip_without_low_confidence_stays_clean() -> None
⋮----
def test_v41_low_confidence_clip_without_gap_stays_clean() -> None
⋮----
def test_v41_take_order_inversion_survives_confirmation() -> None
⋮----
cases = [
⋮----
earlier = _clip(earlier_id, earlier_text, start=0.0)
later = _clip(later_id, later_text, start=5.0)
⋮----
warnings = planner._destructive_drop_warnings(
⋮----
def test_v41_trim_start_inversion_is_detected() -> None
⋮----
trim = models.ClipTrim(
⋮----
def test_v41_trim_start_stopword_echo_is_ignored() -> None
⋮----
earlier = _clip(31, "vai a público e", start=0.0)
later = _clip(32, "e fala", start=5.0)
⋮----
def test_v41_confirmed_unique_content_blocks_at_five_words() -> None
⋮----
clip = _clip(clip_id, text)
⋮----
def test_v41_confirmed_unique_content_four_words_is_released() -> None
⋮----
clip = _clip(91, "alfa bravo charlie delta")
⋮----
def test_v41_single_word_terminal_echo_c3_blocks() -> None
⋮----
def test_v41_aligner_moves_inputs_to_model_device() -> None
⋮----
vocab = _vocab()
logits = _logits_from_path(
processor = _DeviceProcessor(vocab)
model = _DeviceModel(logits)
⋮----
aligned = aligner.align_clip_words(
⋮----
def test_v41_aligner_accepts_model_without_parameters() -> None
⋮----
def test_v41_ctc_tokens_use_delimiter_and_native_accents() -> None
⋮----
vocab = _accent_vocab()
⋮----
def test_v41_ctc_tokens_fold_accents_when_native_missing() -> None
⋮----
vocab = {
⋮----
def test_v41_align_clip_words_uses_accented_ctc_and_delimiter() -> None
⋮----
clip = _clip(text="ação público")
⋮----
processor = _Processor(vocab)
model = _Model(logits)
⋮----
def test_v41_vectorized_viterbi_matches_reference() -> None
⋮----
rng = np.random.default_rng(20261205)
token_ids = [1, 1, 2, 2, 3]
⋮----
logits = rng.normal(size=(16, 8))
log_probs = logits - np.logaddexp.reduce(
⋮----
def test_v41_probe_aligner_runs_forward_on_model_device() -> None
⋮----
probe = aligner.probe_aligner(
⋮----
probe = aligner.probe_aligner()
⋮----
def test_v41_aligner_falls_back_to_cpu_once() -> None
⋮----
calls: list[str] = []
⋮----
def loader(model_id: str, device: str)
⋮----
def test_v41_aligner_fail_closed_rolls_back_and_reports_error() -> None
⋮----
clip = _clip()
⋮----
def test_v41_aligner_empty_trims_is_noop() -> None
⋮----
def fail_loader(model_id: str, device: str)
⋮----
def test_v41_unload_aligner_models_clears_cache() -> None
````

## File: vf-cut/tests/test_v43_refactor_and_polish.py
````python
tokens = text.split()
words = [
⋮----
end = start + max(1.0, len(words) * 0.2 + 0.6)
⋮----
def _gate(clips: list[models.AtomicClip])
⋮----
def _tail_clip() -> models.AtomicClip
⋮----
rms = np.full(int(length_sec * 100), -20.0, dtype=np.float64)
start = int(round(valley_sec * 100))
⋮----
def test_v43_aligned_pause_uses_deep_valley() -> None
⋮----
clip = _tail_clip()
lower = models.seconds_to_samples(0.8)
upper = models.seconds_to_samples(1.12)
rms = _pause_rms(valley_sec=0.98)
⋮----
result = planner._tail_protected_cut(
⋮----
def test_v43_aligned_short_pause_uses_deep_valley() -> None
⋮----
upper = models.seconds_to_samples(0.9)
rms = _pause_rms(valley_sec=0.86)
⋮----
def test_v43_aligned_glued_speech_keeps_floor() -> None
⋮----
upper = models.seconds_to_samples(0.81)
⋮----
def test_v43_trim_end_clears_aborted_when_clean() -> None
⋮----
clip = models.AtomicClip(
⋮----
def test_v43_trim_end_keeps_aborted_on_trailing_preposition() -> None
⋮----
def test_v43_trim_end_keeps_aborted_on_ellipsis() -> None
⋮----
def test_v43_planner_trims_has_no_planner_import() -> None
⋮----
source = Path(planner_trims.__file__).read_text(encoding="utf-8")
⋮----
def test_v43_planner_reports_and_build_have_no_planner_import() -> None
⋮----
source = Path(module.__file__).read_text(encoding="utf-8")
⋮----
def test_v43_planner_is_compact_orchestrator() -> None
⋮----
source = Path(planner.__file__).read_text(encoding="utf-8")
⋮----
def test_v43_planner_reexports_report_and_build_symbols() -> None
⋮----
def test_v43_planner_reexports_trim_symbols() -> None
⋮----
def test_v43_discourse_echo_trim_start_is_exempt() -> None
⋮----
previous = _words_clip(40, "Técnico", start=0.0)
clip = _words_clip(41, "Técnico, tá? Esses testes", start=2.0)
⋮----
warnings = planner._destructive_drop_warnings(
⋮----
def test_v43_aborted_vad_split_does_not_trigger() -> None
⋮----
left = _words_clip(
right = _words_clip(
⋮----
residuals = _gate([left, right])
⋮----
def test_v43_aborted_trailing_preposition_still_triggers() -> None
⋮----
item = next(
⋮----
def test_v43_two_token_boundary_far_from_edge_does_not_block() -> None
⋮----
left = _words_clip(12, "coisas ruins agora", start=0.0)
⋮----
residuals = planner._boundary_residuals([left, right], set())
⋮----
def test_v43_c18_zero_coverage_blocks() -> None
⋮----
clip = _words_clip(
⋮----
confirmed = planner._destructive_drop_warnings(
⋮----
def test_v43_local_coverage_does_not_join_scattered_words() -> None
⋮----
dropped = _words_clip(92, "alfa bravo charlie", start=0.0)
content = planner._clip_content_tokens(
kept = [
⋮----
local = planner._local_window_coverage(
union = planner._union_window_coverage(
⋮----
def test_v43_long_ellipsis_prefers_trim_tail() -> None
⋮----
residuals = planner._aborted_clip_residuals([clip], set())
````

## File: vf-cut/tests/test_v44_concurrency_and_verify_safety.py
````python
tokens = text.split()
step = (end_sec - start_sec) / max(1, len(tokens))
words = [
⋮----
def _media(tmp_path: Path, duration: float = 4.0) -> models.MediaInfo
⋮----
source = tmp_path / "source.mp4"
⋮----
def _clips() -> list[models.AtomicClip]
⋮----
def _write_wav(path: Path) -> None
⋮----
samples = (
⋮----
payload = {
⋮----
def _write_plan(work: Path, plan: models.CutPlan) -> None
⋮----
info = _media(tmp_path)
clips = _clips()
plan = planner.build_plan(
⋮----
work = tmp_path / "work"
⋮----
def _patch_aligner(monkeypatch, clips: list[models.AtomicClip]) -> None
⋮----
def _patch_verify(monkeypatch, clips: list[models.AtomicClip]) -> None
⋮----
def _plan_for_source(source: Path) -> models.CutPlan
⋮----
info = media.probe_media(source)
clip = _word_clip(1, "teste de exportacao", 0.1, info.duration_sec - 0.1)
⋮----
source_a = make_mp4("a.mp4", seconds=1.0)
source_b = make_mp4("b.mp4", seconds=1.6)
shared_out = tmp_path / "shared_out"
plans: list[models.CutPlan] = []
works: list[Path] = []
⋮----
plan = _plan_for_source(source)
work = tmp_path / f"work_{source.stem}"
⋮----
def export(work: Path) -> dict[str, object]
⋮----
results = list(executor.map(export, works))
⋮----
output_paths = [
⋮----
Path(result["outputs"][0]["path"])  # type: ignore[index]
⋮----
source = make_mp4("same.mp4", seconds=1.2)
⋮----
work = tmp_path / "render_work"
outputs = [tmp_path / "one.mp4", tmp_path / "two.mp4"]
⋮----
def render_one(output: Path) -> Path
⋮----
rendered = list(executor.map(render_one, outputs))
⋮----
info = render.probe_stream_info(path)
⋮----
plan = planner.build_cut_plan(work, verify_audio=True)
⋮----
plan = planner.build_cut_plan(
````

## File: vf-cut/tests/test_v44_editorial_regression_guards.py
````python
tokens = text.split()
words = [
⋮----
def _gate(clips: list[models.AtomicClip])
⋮----
def test_c56_containment_any_position_blocks() -> None
⋮----
left = _clip(56, "O que faz?")
right = _clip(
⋮----
residuals = _gate([left, right])
⋮----
def test_c88_short_alphanumeric_article_echo_blocks() -> None
⋮----
left = _clip(88, "você pode instalar o N8N")
right = _clip(90, "um N8N e criar agentes", start=2.0)
⋮----
echo = next(
⋮----
def test_c90_ellipsis_restart_trims_left_tail() -> None
⋮----
left = _clip(90, "24 horas por dia, até quando...")
right = _clip(91, "até enquanto você dorme...", start=2.0)
⋮----
aborted = next(
⋮----
def test_c98_boundary_overlap_with_number_blocks() -> None
⋮----
left = _clip(
⋮----
def test_c61_ellipsis_conjunction_trims_left_tail() -> None
⋮----
left = _clip(61, "sem encostar num teclado nenhum e...")
⋮----
def test_c89_unique_content_drop_blocks() -> None
⋮----
left = _clip(88, "contexto anterior", start=0.0)
dropped = _clip(
right = _clip(90, "contexto posterior", start=4.0)
⋮----
warnings = planner._destructive_drop_warnings(
⋮----
def test_c34_unique_content_drop_blocks() -> None
⋮----
left = _clip(33, "contexto anterior", start=0.0)
⋮----
right = _clip(35, "contexto posterior", start=4.0)
⋮----
def test_c69_aborted_trim_blocks_even_when_confirmed() -> None
⋮----
source = _clip(
trim = models.ClipTrim(
⋮----
def test_c10_aborted_zero_coverage_blocks() -> None
⋮----
clip = _clip(
⋮----
def test_c58_aborted_date_retake_is_exempt() -> None
⋮----
dropped = _clip(58, "O fim de novembro e...")
kept = _clip(
⋮----
def test_c120_lowercase_continuity_blocks_without_terminal() -> None
⋮----
previous = _clip(120, "Aquele chatbot numa tela branca ou preta")
dropped = [
current = _clip(124, "etapa dessa evolução,", start=4.0)
⋮----
warnings = planner._broken_continuity_warnings(
⋮----
def test_aborted_residual_without_words_does_not_raise() -> None
⋮----
clip = models.AtomicClip(
⋮----
residuals = planner._aborted_clip_residuals([clip], set())
````

## File: vf-cut/tests/test_v44_restart_verify_and_valleys.py
````python
tokens = text.split()
words = [
⋮----
end = start + max(1.0, len(words) * 0.2 + 0.6)
⋮----
def _heard(text: str) -> list[dict[str, object]]
⋮----
def _mapping() -> list[dict[str, object]]
⋮----
def test_asr_finds_fuzzy_restart_without_punctuation() -> None
⋮----
text = (
⋮----
span = asr._find_unpunctuated_repeat_span(
⋮----
def test_asr_rejects_unrelated_and_contrast_restarts() -> None
⋮----
def test_verify_fuzzy_restart_keeps_second_take() -> None
⋮----
clip = _clip(81, text)
⋮----
repetitions = verify._heard_repetitions(
⋮----
fuzzy = next(
suggestion = fuzzy["discard_range_suggestion"]
⋮----
def test_verify_junction_blocks_short_prefix_subsequence() -> None
⋮----
left = _clip(56, "O que faz?")
right = _clip(57, "O que faz tudo isso funcionar...", start=2.0)
⋮----
items = verify._junction_text_repetitions(
⋮----
def test_verify_junction_blocks_article_echo() -> None
⋮----
left = _clip(88, "você pode instalar o N8N")
right = _clip(90, "um N8N e criar agentes", start=2.0)
⋮----
def test_verify_junction_blocks_content_overlap_with_number() -> None
⋮----
left = _clip(
right = _clip(
⋮----
def test_aligned_tail_uses_shallow_valley_and_stops_before_peak() -> None
⋮----
clip = _clip(80, "palpiteiro novo", end=1.5)
lower = models.seconds_to_samples(0.8)
upper = models.seconds_to_samples(0.9)
rms = np.full(200, -20.0, dtype=np.float64)
⋮----
result = planner._tail_protected_cut(
````

## File: vf-cut/AGENTS.md
````markdown
# vf-cut v4.4.1 — Core Separado + Gate Blindado
Você opera o motor `vf-cut` via MCP. Trabalhe dentro da pasta do vídeo.
## Pergunta única no início (NUNCA pergunte depois)
Padrão do usuário: `aggressiveness="tight"`, `cut_mode="hard"`; Retakes: remover takes repetidos mantendo o último (padrão); patrocínio e `[FILLER]` mantidos; silêncios e B-roll mudo cortados; `targets=["preview", "recut"]` com `preview_height=480` (para tela de código/terminal use `preview_height=720`).
1. Confirme em **um único bloco curto** apenas o que faltar: vídeo(s) + tema/glossário e se mantém o padrão acima. Sem glossário, rode `cut_analyze(..., sample_only=True)` (~4 s), extraia 15–35 termos de `sample_text` e repita com `glossary=[...]`.
2. Se o usuário já passou o vídeo e pediu o padrão, **execute direto**.
## Fluxo obrigatório (autônomo após o início)
0. `cut_health(work_dir)`: confira FFmpeg, CUDA, NVENC, disco, `vad_ok`, `code_mtime`, `vad`, `aligner.ok`, `aligner.probe.ok`, `aligner.probe.device_used` e `forward_ok`; se `ok: false` ou `aligner.probe.ok: false`, pare e mostre `error_code`/`aligner.probe.error`.
1. `cut_analyze(video_path, work_dir, language, model_size="large-v3", asr_backend="faster_whisper", min_silence_ms=220, silence_threshold_db=None, glossary=[...], topic="...")`.
   A transcrição usa `isolate_clips=True` (1 clipe por chamada). `force=True` só se o vídeo mudar. Leia `clip_count`, `speech_clip_count`, `non_speech_clip_count`, `editorial_counts`.
2. `cut_transcript(work_dir, offset=0, limit=40, overlap=5, include_words=False)`.
   Leia 100% (`start_sec`/`end_sec`) até `next_offset == null` e `read_progress.complete == true`. Flags: `HALLUCINATION`, `EMPTY_ASR_CHECK`, `INTERNAL_RESTART`, `FILLER`, `ABORTED`, `RETAKE_CANDIDATE`, `INTERNAL_STUTTER`, `NON_SPEECH_AUDIO`.
   Clipes flagados trazem `numbered_words` (`0:palavra 1:palavra`) e `internal_restart`.
3. Regra 2B: em todo `INTERNAL_RESTART`, copie o `suggested_action` com `excise_ranges`; use `numbered_words` + `trim_clips` (`expected_start_word`/`expected_end_before_word`) se faltar.
4. `cut_plan(..., dry_run=True)` primeiro. Confira `profile_used`, `residual_repetitions`, `internal_restart`, `destructive_drop_warnings`, `broken_continuity_warnings`, `long_silent_gaps`, `risky_cuts_count`, `retake_issues_count`, `aligned_clip_ids` e `aligner_error`. Se `aligner_error` não for nulo, **pare** e reporte o texto exato; não continue sem alinhamento. `short_boundary_echo`/`boundary_overlap` são bloqueantes. Use `update_mode="merge"` com `add_discard_clip_ids`, `confirm_keep_clip_ids`, `add_trim_clips` e `excise_ranges`.
   Se `destructive_drop_warnings` apontar conteúdo único/data, **aparar ou restaurar**; só use `confirm_drop_clip_ids` para retake 100% coberto. `confirm_drop_clip_ids` **não** libera inversão de take, inversão via `trim_start` nem conteúdo único `>= 5`; eco de 1 palavra após `.!?` é bloqueante. Gaps `long_silent_gaps`/`active_visual_broll`: cortar automaticamente. Repita até `repetition_gate_passed == true` e sem avisos pendentes.
5. Leia `dropped_clips_diff.md`, `review_flags` e `review_script.md` (`[EDIT` | SRC], `C{id}`): `## Cortes Arriscados` e demais seções.
6. Segunda passada: rode `cut_plan(..., update_mode="merge", verify_audio=True, dry_run=False)`. Leia 100% de `verify_script.md` (`## Problemas Ouvidos`, `## Emendas para Conferência`). Para cada `pending_heard_repetitions`, use `numbered_words` + `trim_clips`/`excise_ranges`/`discard_clip_ids`; se o trecho não estiver em `clip.words`, aplique `discard_range_suggestion` em `discard_ranges`. **Proibido** usar `confirm_verify_clip_ids` em autocorreção/troca de palavra (`autocorrection: true`); só em ênfase retórica idêntica, e liste no relatório final. Repita até `verify_passed == true`.
7. `cut_export(work_dir, output_dir, targets=["preview", "recut"], preview_height=480, preview_fps=30, output_names=None, filename_prefix="")`.
   A tool usa `require_verify=True` e bloqueia se `verify_passed != true`, `repetition_gate_passed == false` ou houver aviso destrutivo. `recut` grava `<video_stem>.recutproj` ao lado do vídeo original; não mova o `.recutproj`. `cleanup_temp=False` preserva blocos.
## Regras
- Não faça perguntas depois do bloco inicial; execute até o export.
- Nunca exporte com `repetition_gate_passed == false` ou `verify_passed != true`.
- `cut_plan.json` é a fonte da verdade; use caminhos absolutos.
- Não faça perguntas depois do início; use `confirm_drop_clip_ids` só para retake 100% coberto (nunca para inversão/conteúdo único) e `confirm_verify_clip_ids` só para ênfase retórica idêntica, sempre listando no relatório final.
- Em grupos de retake, se o último take é completo, descarte os takes anteriores fragmentados em vez de aparar o início do último take.
- `dry_run=True` não persiste estado; envie a lista completa ou use `dry_run=False` com `update_mode="merge"`. Em trims de fala colada, use `force=True`.
- Nunca descarte clipe único para contornar aviso de `trim_start`; apara a cauda do clipe anterior. Renders concorrentes no `cut_export` são isolados por `work_dir`.
- Também são bloqueantes: sujeito apagado antes de pronome anafórico, eco com `, tá?`/`, né?`, prefixo curto `2..4` e overlap `14/24`.
- Se `ok: false`, leia `error_code` e `fix_hint`; não apague arquivos.
- Ao terminar, mostre `profile_used`, flags, gate, `applied_trims`, `long_silent_gaps`, `verify_summary`, avisos e saídas.
````

## File: vf-cut/pyproject.toml
````toml
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project]
name = "vf-cut"
version = "4.4.1"
description = "Standalone AI rough-cut engine with MCP tools"
readme = "README.md"
requires-python = ">=3.11"
dependencies = [
    "av>=11,<19",
    "fastmcp>=2.12,<3",
    "faster-whisper>=1.1",
    "numpy>=1.26",
    "nvidia-cublas-cu12>=12.4,<12.9.3; sys_platform == 'win32'",
    "nvidia-cudnn-cu12>=9.1; sys_platform == 'win32'",
    "pydantic>=2.8",
    "vf-core",
]

[project.optional-dependencies]
cuda = [
    "nvidia-cublas-cu12>=12.4,<12.9.3",
    "nvidia-cudnn-cu12>=9.1",
]
crisper = [
    "torch>=2.5",
    "transformers>=4.48",
]
align = [
    "torch>=2.5",
    "transformers>=4.48",
]

[project.scripts]
vf-cut = "vf_cut.cli:main"
vf-cut-mcp = "vf_cut.mcp_server:main"
vf-cut-benchmark = "vf_cut.benchmark:main"

[dependency-groups]
dev = [
    "pytest>=8.3",
    "ruff>=0.8",
]

[[tool.uv.index]]
name = "pytorch-cu128"
url = "https://download.pytorch.org/whl/cu128"
explicit = true

[tool.uv.sources]
torch = { index = "pytorch-cu128" }
vf-core = { path = "../vf-core", editable = true }

[tool.hatch.build.targets.wheel]
packages = ["src/vf_cut"]

[tool.hatch.build.targets.wheel.force-include]
"AGENTS.md" = "vf_cut/AGENTS.md"

[tool.pytest.ini_options]
testpaths = ["tests"]
addopts = "-q"
markers = [
    "integration: tests that download models or run long FFmpeg jobs",
]

[tool.ruff]
line-length = 100
target-version = "py311"
src = ["src", "tests"]

[tool.ruff.lint]
select = ["E", "F", "I", "UP", "B"]

[tool.ruff.lint.isort]
known-first-party = ["vf_cut"]
````

## File: instalar_vf_studio.bat
````batch
@echo off
setlocal enabledelayedexpansion
chcp 65001 >nul
cd /d "%~dp0"
set "PYTHONUTF8=1"
set "PYTHONIOENCODING=utf-8"

echo ============================================
echo  vf-studio v1.3.0 - instalador unificado
echo ============================================

where uv >nul 2>nul
if errorlevel 1 (
    echo [1/5] uv nao encontrado. Instalando...
    powershell -NoProfile -ExecutionPolicy ByPass -Command "irm https://astral.sh/uv/install.ps1 | iex"
    if errorlevel 1 (
        echo ERRO: falha ao instalar o uv.
        pause
        exit /b 1
    )
    set "PATH=!USERPROFILE!\.local\bin;!PATH!"
    where uv >nul 2>nul
    if errorlevel 1 (
        echo ERRO: uv foi instalado, mas nao esta no PATH desta sessao.
        echo Feche e abra este instalador novamente.
        pause
        exit /b 1
    )
) else (
    echo [1/5] uv encontrado.
)

echo [2/5] Encerrando MCPs antigos...
taskkill /F /IM vf-cut-mcp.exe >nul 2>nul
taskkill /F /IM vf-captions-mcp.exe >nul 2>nul

where ffmpeg >nul 2>nul
if not errorlevel 1 (
    where ffprobe >nul 2>nul
    if not errorlevel 1 goto :ffmpeg_ready
)

echo [3/5] FFmpeg/ffprobe nao encontrados. Tentando instalar com winget...
where winget >nul 2>nul
if errorlevel 1 (
    echo ERRO: winget indisponivel.
    echo Instale manualmente com: winget install Gyan.FFmpeg
    pause
    exit /b 1
)
winget install Gyan.FFmpeg -e --accept-source-agreements --accept-package-agreements --silent
if errorlevel 1 (
    echo ERRO: winget nao conseguiu instalar o FFmpeg.
    echo Instale manualmente com: winget install Gyan.FFmpeg
    pause
    exit /b 1
)
set "PATH=!LOCALAPPDATA!\Microsoft\WinGet\Links;!PATH!"
where ffmpeg >nul 2>nul
if errorlevel 1 (
    echo FFmpeg foi instalado, mas nao esta no PATH desta sessao.
    echo Feche e abra este instalador novamente.
    pause
    exit /b 1
)
where ffprobe >nul 2>nul
if errorlevel 1 (
    echo ffprobe nao encontrado apos instalar o FFmpeg.
    pause
    exit /b 1
)

:ffmpeg_ready
echo [3/5] FFmpeg e ffprobe encontrados.

echo [4/5] Sincronizando vf-core, vf-cut e vf-captions...
uv run --no-project python "%~dp0tools\vf_studio_setup.py" install
if errorlevel 1 (
    echo ERRO: a instalacao unificada falhou.
    pause
    exit /b 1
)

echo [5/5] Workspace instalado e TesteRapido configurado.
echo.
echo Para preparar outra pasta de edicao, execute:
echo   preparar_pasta_vf_studio.bat "C:\Caminho\Da\Sua\Pasta"
echo.
pause
endlocal
exit /b 0
````

## File: mcp_registry.json
````json
{
  "schema_version": 1,
  "packages": [
    {
      "name": "vf-core",
      "path": "vf-core",
      "extras": ["asr"],
      "health_entry": "vf-core"
    },
    {
      "name": "vf-cut",
      "path": "vf-cut",
      "extras": ["align"],
      "health_entry": "vf-cut"
    },
    {
      "name": "vf-captions",
      "path": "vf-captions",
      "extras": ["asr"],
      "health_entry": "vf-captions"
    }
  ],
  "mcps": [
    {
      "name": "vf-cut",
      "project": "vf-cut",
      "extras": ["align"],
      "entry": "vf-cut-mcp",
      "guide": "vf-cut/AGENTS.md"
    },
    {
      "name": "vf-captions",
      "project": "vf-captions",
      "extras": ["asr"],
      "entry": "vf-captions-mcp",
      "guide": "vf-captions/AGENTS.md"
    }
  ]
}
````

## File: PLAN-2b-vf-captions.md
````markdown
## TL;DR

* **Objetivo:** Evoluir o workspace `vf-studio` (`vf-core` + `vf-cut`) para operar 100% em **modo `2b` Kdenlive-first sem MP4 intermediário** (clipes brutos recortados em V1/A1 + compilador cumulativo `envelope.py` + `AVSplit` 0-based) e implementar o novo pacote irmão **`vf-captions` v1.0** (legendas karaoke `.ass` seletivas 16:9/9:16 nativas do Kdenlive 26.08.2, MCP + CLI + instaladores locais).


* **Plano:** 5 fases em ordem sequencial (`Fase 1` -> `Fase 5`).
* **Critério global de pronto:** `ruff check src tests` e `pytest -q` com exit code `0` e `0 failed` nos três pacotes (`vf-core`, `vf-cut`, `vf-captions`), sem geração automática de `.mp4` no fluxo normal, com provas reais via `melt.exe` nos testes automatizados.

## Protocolo de Execução (OpenCode | DeepSeek V4.1 Flash 1017)

* Execute 1 fase por sessão limpa, respeitando estritamente a ordem numérica (`Fase 1` -> `Fase 5`).
* Leia SOMENTE os arquivos listados em `LER` e `EDITAR` da fase atual antes de editar.
* **Proibido:** tocar arquivos fora da lista; truncar código (`...`, `TODO`, `pass`, placeholders); silenciar exceções; desativar, pular ou enfraquecer testes/linters; adicionar dependências não listadas; implementar qualquer síntese procedural de áudio/SFX/música; mockar `ffmpeg`/`ffprobe`/`melt` nos testes de mídia; escrever o nome proibido de flag NVENC com underscore em qualquer arquivo sob `src/`; tocar no `opencode.json` global (`~/.config/opencode/` ou `%APPDATA%\opencode`); criar abstrações fora do especificado.
* **Qualidade obrigatória no escopo tocado:** funções curtas e coesas, *early returns*, DRY, tipagem estrita, remoção de código morto e imports não usados.
* **Circuit Breaker:** Execute a validação exata ao final da fase. Em falha, faça no máximo 2 tentativas de correção focada. Persistindo o erro, PARE imediatamente e retorne: arquivo, linha, causa provável e output bruto do erro.

## Fase 1: `vf-core` — Fix `AVSplit` 0-based, `BaseTimeline`, `envelope.py` e Limpeza [P0]

### TL;DR

Corrige os índices `AVSplit` de `1`-based para `0`-based em `vf-core/src/vf_core/kdenlive.py`, adiciona `BaseTimeline` e o compilador cumulativo de Pasta-Envelope (`envelope.py`) suportando trilhas cortadas (`2b`, sem MP4 intermediário) e `.mp4` avulso (`2C`), e remove duplicatas obsoletas de testes/docs.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-core/src/vf_core/kdenlive.py` | Inspecionar construção de `groups` (`AVSplit`), `KdenliveProjectSpec`, `compile_kdenlive_project` |
| LER | `vf-core/src/vf_core/contracts.py` | Inspecionar `JobState`, `StageManifest`, `AssetEntry`, `write_json_atomic`, `read_json_model` |
| LER | `vf-core/src/vf_core/ffmpeg.py` | Usar `probe_media` no fallback `.mp4` avulso |
| LER | `vf-core/tests/test_core_phase1_media.py` | Conferir cobertura antes de remover duplicata |
| LER | `vf-core/tests/test_phase1_core_media.py` | Verificar se há algum teste único a migrar antes de remover |
| LER | `vf-core/tests/test_core_phase2_kdenlive_and_melt.py` | Conferir asserções atuais de `groups` (`AVSplit`) |
| LER | `vf-core/tests/test_core_phase3_transcript_review_cli.py` | Conferir cobertura antes de remover duplicata |
| LER | `vf-core/tests/test_phase2_transcript_and_review.py` | Verificar se há algum teste único a migrar antes de remover |
| EDITAR | `vf-core/src/vf_core/contracts.py` | Adicionar `base_timeline_path: str = ""` em `JobState` |
| EDITAR | `vf-core/src/vf_core/kdenlive.py` | Corrigir `track_index` de `AVSplit` para `0`-based (mantendo `b_track` `1`-based nas `<transition>`) |
| CRIAR | `vf-core/src/vf_core/envelope.py` | `BaseTimeline`, `base_timeline_from_video`, `upsert_stage_manifest`, `compile_envelope_kdenlive` |
| EDITAR | `vf-core/src/vf_core/__init__.py` | Reexportar `BaseTimeline`, `base_timeline_from_video`, `upsert_stage_manifest`, `compile_envelope_kdenlive` |
| EDITAR | `vf-core/tests/test_core_phase2_kdenlive_and_melt.py` | Atualizar/travar asserção `AVSplit` 0-based (`"0:<frame>:-1"` áudio e `"1:<frame>:-1"` vídeo) |
| CRIAR | `vf-core/tests/test_core_phase4_envelope.py` | Testes de `BaseTimeline` multi-clipe (sem MP4 intermediário), fallback `.mp4` avulso, mesclagem de manifestos (`captions`, `broll`, `audio`) e preservação de estágios |
| REMOVER | `vf-core/tests/test_phase1_core_media.py` | Duplicata integral de `test_core_phase1_media.py` (migrar antes qualquer caso único se existir) |
| REMOVER | `vf-core/tests/test_phase2_transcript_and_review.py` | Duplicata integral de `test_core_phase3_transcript_review_cli.py` (migrar antes qualquer caso único se existir) |
| REMOVER | `PLAN.md` | Plano legado de layout pacote único na raiz, divergente do layout `vf-core/` + `vf-cut/` |
| NÃO TOCAR | `vf-cut/*` | Alterações no `vf-cut` ficam isoladas na Fase 2 |

**Contratos e Invariantes:**

* **`AVSplit` 0-based em `vf-core/src/vf_core/kdenlive.py`:** No `Sequence Tractor`, `kdenlive:sequenceproperties.groups` referencia trilhas com índice `0`-based na ordem das trilhas ordenadas (`0..A-1` para trilhas de áudio, `A..A+V-1` para trilhas de vídeo), ex.: com 1 áudio + 1 vídeo, `"0:<timeline_in>:-1"` (áudio) e `"1:<timeline_in>:-1"` (vídeo). As `<transition>` mantêm `a_track="0"` (`black_track`) e `b_track="1".."A+V"`.


* **`JobState` (`vf-core/src/vf_core/contracts.py`):** adicionar campo retrocompatível `base_timeline_path: str = ""` (mantendo `extra="forbid"`).
* **`vf-core/src/vf_core/envelope.py`:**
* `BaseTimeline(BaseModel)` (`ConfigDict(extra="forbid")`): `schema_version: Literal[1] = 1`, `source_video: str = Field(min_length=1)`, `edited_duration_sec: float = Field(ge=0.0)`, `profile: KdenliveProfile`, `assets: list[KdenliveAsset]`, `tracks: list[KdenliveTrackSpec]`.
* `base_timeline_from_video(video_path: Path) -> BaseTimeline`: executa `probe_media(video_path)`, falha fail-closed com `CoreMediaError(code="invalid_video")` se `not probe.has_video or probe.total_frames <= 0`, e monta `BaseTimeline` com 1 asset e trilhas `A1` (se `probe.has_audio`, senão trilha `A1` vazia para cumprir invariante de `KdenliveProjectSpec`) + `V1` com 1 clipe integral `[0, total_frames)`.
* `upsert_stage_manifest(job_state_path: Path, manifest: StageManifest, manifest_path: Path, *, kdenlive_path: Path | None = None) -> JobState`: grava `manifest` atomicamente em `manifest_path`, lê `JobState`, adiciona `manifest.stage` em `completed_stages` sem duplicatas, registra `manifests[manifest.stage] = str(manifest_path.resolve())`, atualiza `kdenlive_path` se informado (preservando `source_video`, `base_video`, `base_timeline_path`, `edited_transcript_path` e todos os outros manifestos), e grava `JobState` atomicamente.
* `compile_envelope_kdenlive(job_state_path: Path, output_kdenlive_path: Path, *, sequence_name: str = "Sequence 1", use_relative_inside_root: bool = False) -> Path`:
1. Lê `JobState` em `job_state_path`.
2. Carrega `BaseTimeline` de `job_state.base_timeline_path` quando preenchido (modo `2b`: mantém todos os clipes individuais do vídeo bruto em `V1`/`A1`, sem exigir `base_video` `.mp4`); se `base_timeline_path` for vazio, usa `base_timeline_from_video(Path(job_state.base_video or job_state.source_video))`.
3. Lê cada `StageManifest` listado em `job_state.manifests` (ignorando assets com `approved is False`, falhando fail-closed com `FileNotFoundError("manifest_missing")` se o caminho listado em `job_state.manifests` não existir):
* `stage == "captions"`: seleciona o `AssetEntry` com `kind == "subtitle"` e extensão `.ass` como `subtitle_ass_path`.
* `stage in {"broll", "motion"}`: adiciona novos `KdenliveAsset` (`video` ou `image`) + clipes em trilhas de vídeo adicionais ordenadas por `z_hint` (`V2`, `V3`, ...), aplicando `meta.get("transform_keyframes")` e fades se presentes.
* `stage == "audio"`: adiciona novos `KdenliveAsset` (`audio`) + clipes em trilhas de áudio adicionais (`A2`, `A3`, ...) aplicando `meta.get("volume_keyframes")` e fades se presentes.


4. Compila atomicamente via `compile_kdenlive_project(spec, output_kdenlive_path, use_relative_inside_root=use_relative_inside_root)`.





**Passos (ordem estrita):**

1. Ler os 8 arquivos listados em `LER`; se `test_phase1_core_media.py` ou `test_phase2_transcript_and_review.py` tiver algum teste único ausente nos equivalentes `test_core_phase*`, migrar esse teste antes da remoção.
2. Editar `vf-core/src/vf_core/contracts.py` adicionando `base_timeline_path: str = ""` em `JobState`.
3. Editar `vf-core/src/vf_core/kdenlive.py` corrigindo o índice `AVSplit` para `0`-based.
4. Criar `vf-core/src/vf_core/envelope.py` e atualizar `vf-core/src/vf_core/__init__.py`.
5. Remover `vf-core/tests/test_phase1_core_media.py`, `vf-core/tests/test_phase2_transcript_and_review.py` e `PLAN.md`.
6. Atualizar `vf-core/tests/test_core_phase2_kdenlive_and_melt.py` (travar `AVSplit` 0-based) e criar `vf-core/tests/test_core_phase4_envelope.py` validando: modo `2b` com `BaseTimeline` de 2 cortes e `base_video=""` + manifesto `captions` gerando `.kdenlive` v1.1 válido; modo `.mp4` avulso com `base_timeline_path=""`; `upsert_stage_manifest` preservando estágios prévios (`cut`, `broll`) ao adicionar `captions`; rejeição de `manifest_missing` e assets `approved=False` ignorados.

**Edge Cases e Erros Previstos:**

* `JobState` com `base_timeline_path=""` e `base_video=""` apontando para `source_video` inexistente -> `FileNotFoundError` / `CoreMediaError` fail-closed.
* `StageManifest` de `captions` com `assets=[]` -> compila `.kdenlive` válido com `subtitle_ass_path=""`.
* Dois `AssetEntry` no mesmo `z_hint` com tempos sobrepostos -> alocar automaticamente em nova trilha de vídeo superior ou falhar com `kdenlive_track_overlap` somente quando na mesma trilha explícita.
* Isolamento AST: `vf-core` continua com `0` imports de `vf_cut`.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-core && uv sync --group dev && uv run ruff check src tests && uv run pytest -q`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff` e `0 failed` em toda a suíte `vf-core`.

## Fase 2: Ponte `2b` Sem MP4 no `vf-cut` (`base_timeline.json` + `job_state.json`) [P0]

### TL;DR

Refatora `vf-cut/src/vf_cut/nle.py` para expor `build_kdenlive_spec()` e `build_base_timeline()` sem duplicação (DRY) e atualiza `mcp_server.py` para emitir `<stem>_base_timeline.json`, `<stem>_edited_transcript.json` e `<stem>_job_state.json` em `output_dir` mesmo quando `cut_export` rodar apenas `targets=["kdenlive"]` (sem gerar `.mp4`).

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-core/src/vf_core/envelope.py` | Usar `BaseTimeline` e `compile_envelope_kdenlive` |
| LER | `vf-cut/src/vf_cut/nle.py` | Extrair `build_kdenlive_spec` e `build_base_timeline` (DRY) |
| LER | `vf-cut/src/vf_cut/mcp_server.py` | Inspecionar `_bridge_export_artifacts` e `_export_impl` |
| LER | `vf-cut/tests/test_v44_bridge_and_kdenlive26.py` | Verificar testes existentes de ponte e `AVSplit` |
| LER | `vf-cut/tests/test_v44_bridge_contract.py` | Verificar se há algum teste único antes de consolidar duplicata |
| LER | `vf-cut/tests/test_phase4_nle_and_mcp.py` | Conferir asserções de Kdenlive |
| EDITAR | `vf-cut/src/vf_cut/nle.py` | Adicionar `build_kdenlive_spec(plan)` e `build_base_timeline(plan)` usados por `write_kdenlive()` |
| EDITAR | `vf-cut/src/vf_cut/mcp_server.py` | Em `_bridge_export_artifacts()`, emitir `base_timeline.json`, `edited_transcript.json` e `job_state.json` em `output_dir` e `work/` mesmo sem alvo MP4 (`targets=["kdenlive"]` ou `["kdenlive", "recut"]`) |
| EDITAR | `vf-cut/tests/test_v44_bridge_and_kdenlive26.py` | Atualizar asserção `AVSplit` 0-based e adicionar teste E2E `2b` (`targets=["kdenlive"]` sem MP4 -> `job_state.json` + `base_timeline.json` -> recompilação por `vf_core.envelope.compile_envelope_kdenlive` + render real via `melt.exe`) |
| REMOVER | `vf-cut/tests/test_v44_bridge_contract.py` | Consolidar qualquer teste único em `test_v44_bridge_and_kdenlive26.py` para eliminar duplicação |
| NÃO TOCAR | `vf-cut/src/vf_cut/{asr,aligner,clips,acoustic,verify,render,recut,planner,planner_trims,planner_gates,planner_build,planner_reports,setup_local}.py` | Motor de decupagem, render e Recut preservados intactos |
| NÃO TOCAR | `vf-cut/AGENTS.md`, `vf-cut/README.md`, `vf-cut/*.bat` | Protegidos por testes contratuais v3.3/v4.2 |

**Contratos e Invariantes:**

* `vf_cut.nle.build_kdenlive_spec(plan: CutPlan) -> KdenliveProjectSpec`: constrói `KdenliveProjectSpec` com `profile` real do vídeo, asset `source` absoluto e trilhas `A1` + `V1` (reaproveitando `_kdenlive_audio_clips` e `_kdenlive_video_clips`). `write_kdenlive(plan, output_path)` apenas delega para `compile_kdenlive_project(build_kdenlive_spec(plan), Path(output_path), use_relative_inside_root=False)`.
* `vf_cut.nle.build_base_timeline(plan: CutPlan) -> BaseTimeline`: deriva de `build_kdenlive_spec(plan)` com `source_video=str(Path(plan.source_path).expanduser().resolve())` e `edited_duration_sec=plan.edited_duration_sec`.
* `_bridge_export_artifacts()` em `vf-cut/src/vf_cut/mcp_server.py`:
* Determina o prefixo seguro por vídeo (sem colisão em exports concorrentes no mesmo `output_dir`): se existir `primary` MP4 (`final` ou `preview`), usa `primary_path.stem`; senão, se existir alvo `kdenlive` com `ok == True`, usa `Path(kdenlive["path"]).stem`; senão usa `Path(plan.source_path).stem`.
* Quando `(work / "edited_transcript.json").is_file()`:
* Grava `work / "base_timeline.json"` e `output / f"{artifact_stem}_base_timeline.json"` via `write_json_atomic(build_base_timeline(plan))`;
* Grava `output / f"{artifact_stem}_edited_transcript.json"` (atualizando `edited_video` se houver `primary` MP4, ou mantendo `edited_video=""` quando não houver MP4);
* Grava `work / "job_state.json"` e `output / f"{artifact_stem}_job_state.json"` com `completed_stages=["cut"]`, `source_video`, `base_video` (`""` quando sem MP4), `base_timeline_path`, `edited_transcript_path` e `kdenlive_path`;
* Retorna no payload de `_export_impl` as chaves `"edited_transcript_path"`, `"base_timeline_path"` e `"job_state_path"` (mantendo 100% das chaves já existentes).





**Passos (ordem estrita):**

1. Ler os 6 arquivos listados em `LER`; migrar qualquer teste único de `test_v44_bridge_contract.py` para `test_v44_bridge_and_kdenlive26.py`.
2. Editar `vf-cut/src/vf_cut/nle.py` adicionando `build_kdenlive_spec()` e `build_base_timeline()`.
3. Editar `vf-cut/src/vf_cut/mcp_server.py` atualizando `_bridge_export_artifacts()` para o modo `2b` sem MP4.
4. Remover `vf-cut/tests/test_v44_bridge_contract.py` e atualizar `vf-cut/tests/test_v44_bridge_and_kdenlive26.py` cobrindo:
* `AVSplit` 0-based (`"0:..."` e `"1:..."`);
* `cut_export(..., targets=["kdenlive"])` sem gerar nenhum `.mp4` em `output_dir`, confirmando existência e validade de `<stem>_base_timeline.json`, `<stem>_edited_transcript.json` e `<stem>_job_state.json` com `base_video == ""`;
* Recompilação desse `job_state.json` via `vf_core.envelope.compile_envelope_kdenlive()` + render real via `melt.exe` confirmando duração editada correta;
* Exports concorrentes no mesmo `output_dir` (com MP4 e apenas `targets=["kdenlive"]`) sem colisão de arquivos.



**Edge Cases e Erros Previstos:**

* `cut_export(targets=["recut"])` sem `kdenlive` nem MP4 -> ainda grava `base_timeline.json` e `job_state.json` válidos sem falhar.
* `cut_export(dry_run=True)` -> não grava `base_timeline.json`, `edited_transcript.json` nem `job_state.json`.
* `test_v44_concurrency_and_verify_safety.py`, `test_v15_recut_payload.py` e `test_phase4_nle_and_mcp.py` -> devem continuar 100% verdes.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-cut && uv sync --extra align && uv run ruff check src tests && uv run pytest -q`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff` e `0 failed` em 100% da suíte `vf-cut`.

## Fase 3: Criar `vf-captions` v1.0 — Pacote, Presets 16:9 / 9:16 e Motor Karaoke `.ass` [P0]

### TL;DR

Cria o pacote irmão `vf-captions/` (conectado ao `../vf-core` editável), seus contratos Pydantic, os 6 presets 16:9/9:16 com fontes nativas Windows, o chunker seletivo por faixas de tempo (`ranges`) e o escritor `.ass` no formato exato do Kdenlive 26.08.2 (`[Kdenlive Extradata]`) + `.srt`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-core/src/vf_core/contracts.py` | Alinhar campos exatos de `EditedTranscript`, `EditedSentence`, `EditedWord` |
| LER | `vf-core/pyproject.toml` | Espelhar configuração `hatchling`, `ruff` e `pytest` do workspace |
| CRIAR | `vf-captions/pyproject.toml` | Pacote `vf-captions` (`vf-core` editável `../vf-core`, `fastmcp>=2.12,<3`, `numpy>=1.26`, `pydantic>=2.8`; extra `asr = ["vf-core[asr]"]`; dev `pytest`, `ruff`) |
| CRIAR | `vf-captions/src/vf_captions/__init__.py` | Exportar `__version__ = "1.0.0"` |
| CRIAR | `vf-captions/src/vf_captions/models.py` | Schemas `ConfigDict(extra="forbid")`: `CaptionRange`, `CaptionWordTiming`, `CaptionChunk`, `CaptionPlan`, `CaptionGenerateResult` |
| CRIAR | `vf-captions/src/vf_captions/presets.py` | 6 presets (3 horizontal 16:9, 3 vertical 9:16 com safe zone `margin_v=420`), checagem de fontes instaladas no SO e `resolve_preset("auto", w, h)` |
| CRIAR | `vf-captions/src/vf_captions/chunker.py` | Filtro seletivo de `ranges` + agrupamento em `list[CaptionChunk]` com normalização monotônica |
| CRIAR | `vf-captions/src/vf_captions/ass_writer.py` | Escritor `.ass` nativo do Kdenlive 26.08.2 (`[Kdenlive Extradata]`, `active_word` e `karaoke_fill`) + `.srt` + `validate_ass_file()` |
| CRIAR | `vf-captions/tests/test_captions_phase1_ass.py` | Testes de modelos, presets, isolamento AST (`0` imports de `vf_cut`), seletividade de `ranges`, modos `active_word`/`karaoke_fill`, acentos PT-BR, escape ASS e fail-closed |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*` | Pacotes irmãos congelados nesta fase |

**Contratos e Invariantes:**

* **Isolamento AST:** `vf-captions/src/vf_captions/` importa apenas stdlib, `pydantic`, `numpy`, `fastmcp` e `vf_core` (`0` imports de `vf_cut`).
* **Scripts em `vf-captions/pyproject.toml`:** `vf-captions = "vf_captions.cli:main"` e `vf-captions-mcp = "vf_captions.mcp_server:main"` (criados na Fase 5).
* **`presets.py`** — 6 presets com cores ASS `&HAABBGGRR` validadas por regex `^&H[0-9A-Fa-f]{8}$` e fontes padrão presentes no Windows (`Arial` / `Segoe UI` / `Impact`):
* 16:9 (`1920x1080`, `alignment=2`, `margin_v=76`, `margin_l=140`, `margin_r=140`):
* `yt_clean`: `Arial`, `font_size=56`, `bold=False`, `uppercase=False`, primária `&H00FFFFFF`, ativa `&H0000D7FF`, `border_style=1`, `outline=2.5`, `shadow=1.0`, `max_words_per_line=6`, `max_lines=2`, `max_chars_per_line=42`.
* `yt_bold_karaoke`: `Arial`, `font_size=66`, `bold=True`, `uppercase=True`, primária `&H00FFFFFF`, ativa `&H0000E5FF`, `border_style=1`, `outline=3.5`, `shadow=1.5`, `max_words_per_line=4`, `max_lines=1`, `max_chars_per_line=26`.
* `yt_minimal_box`: `Segoe UI`, `font_size=52`, `bold=False`, `uppercase=False`, primária `&H00FFFFFF`, ativa `&H0000D7FF`, `back_ass_color=&H80000000`, `border_style=3`, `outline=6.0`, `shadow=0.0`, `max_words_per_line=6`, `max_lines=2`, `max_chars_per_line=42`.


* 9:16 (`1080x1920`, `alignment=2`, `margin_v=420`, `margin_l=90`, `margin_r=90`):
* `short_opus_yellow`: `Arial`, `font_size=84`, `bold=True`, `uppercase=True`, primária `&H00FFFFFF`, ativa `&H0000E5FF`, `border_style=1`, `outline=4.0`, `shadow=2.0`, `max_words_per_line=3`, `max_lines=2`, `max_chars_per_line=18`.
* `short_opus_green`: `Arial`, `font_size=84`, `bold=True`, `uppercase=True`, primária `&H00FFFFFF`, ativa `&H0055FF33`, `border_style=1`, `outline=4.0`, `shadow=2.0`, `max_words_per_line=3`, `max_lines=2`, `max_chars_per_line=18`.
* `short_clean_white`: `Segoe UI`, `font_size=72`, `bold=True`, `uppercase=False`, primária `&H00FFFFFF`, ativa `&H00F8BD38`, `border_style=1`, `outline=3.0`, `shadow=1.5`, `max_words_per_line=4`, `max_lines=2`, `max_chars_per_line=22`.


* `resolve_preset(preset_name: str, width: int, height: int) -> CaptionStylePreset`: `"auto"` -> `short_opus_yellow` se `height > width`, senão `yt_bold_karaoke`; desconhecido -> `ValueError("unknown_caption_preset")`.


* **`chunker.py::build_caption_chunks(...)`:** 
* `ranges == ()`: cobre `[0.0, transcript.edited_duration_sec]`.
* `ranges != ()`: rejeita sobreposição (`ValueError("overlapping_caption_ranges")`), ordena por `start_sec`, inclui **somente** palavras cujo ponto médio `(edited_start_sec + edited_end_sec) / 2` cai dentro de algum `[r.start_sec, r.end_sec]`, aplicando `r.preset` se informado.
* Fallback quando `sentence.words == []` e `sentence.text.strip()`: distribui `[edited_start_sec, edited_end_sec]` linearmente entre `text.split()` proporcional ao comprimento de caracteres.
* Garante `word.end_sec >= word.start_sec + 0.06` (clampado ao início da próxima palavra) e `chunk[i+1].start_sec >= chunk[i].end_sec` (zero sobreposição de `Dialogue`).


* **`ass_writer.py`** — cabeçalho compatível com Kdenlive 26.08.2:


* `[Script Info]`: `; Script generated by vf-captions 1.0.0`, `LayoutResX`, `LayoutResY`, `PlayResX`, `PlayResY`, `ScaledBorderAndShadow: yes`, `ScriptType: v4.00+`, `WrapStyle: 0`, `YCbCr Matrix: None`.
* `[Kdenlive Extradata]`: `MaxLayer: 0` e `DefaultStyles: <lista separada por vírgula dos estilos usados>`.
* `[V4+ Styles]`: 1 `Style:` por preset usado (formato de 23 colunas idêntico ao Kdenlive 26.08.2; `Bold` = `-1` ou `0`).
* `[Events]`:
* `highlight_mode == "active_word"` (padrão): para cada palavra `k` do chunk, emite 1 `Dialogue:` no slot `[slot_start_k, slot_end_k]` sem lacunas nem sobreposição, destacando palavra `k` com `{\c<active_ass_color>\fscx108\fscy108}` e as demais com `{\c<primary_ass_color>\fscx100\fscy100}` (`\N` entre linha 1 e 2).
* `highlight_mode == "karaoke_fill"`: 1 `Dialogue:` por chunk usando `{\kf<cs>}` por palavra com `SecondaryColour = primary_ass_color` e `PrimaryColour = active_ass_color`.


* `escape_ass_text()`: escapa `\`, `{`, `}` e quebras literais `\r`/`\n`.
* Fail-closed: `dialogue_count == 0` -> `ValueError("empty_ass_events")`.
* `write_captions_files()`: grava `.ass` e `.srt` atomicamente em UTF-8 sem BOM e executa `validate_ass_file(ass_path)`.





**Passos (ordem estrita):**

1. Ler `vf-core/src/vf_core/contracts.py` e `vf-core/pyproject.toml`.
2. Criar `vf-captions/pyproject.toml`, `vf-captions/src/vf_captions/__init__.py`, `models.py` e `presets.py`.
3. Criar `vf-captions/src/vf_captions/chunker.py` e `ass_writer.py`.
4. Criar `vf-captions/tests/test_captions_phase1_ass.py` validando: isolamento AST, os 6 presets + `"auto"`, `CaptionRange` invertido/sobreposto, seletividade por `ranges` (0 eventos fora das faixas), override de preset por range, cabeçalho `[Kdenlive Extradata]`, `active_word` sequencial sem sobreposição, `karaoke_fill`, acentos PT-BR (`"ação, público, já, órgão, é, à"`), escape de `{chaves}` e `empty_ass_events`.

**Edge Cases e Erros Previstos:**

* `CaptionRange(start_sec=5.0, end_sec=5.0)` ou `end_sec < start_sec` -> `ValidationError("range_invalid_bounds")`.
* `ranges` sem nenhuma palavra dentro -> `ValueError("empty_ass_events")`, sem gravar `.ass` vazio.
* Palavra com `start_sec == end_sec` -> duração mínima `0.06 s` (clampada à próxima palavra) e `>= 1 cs` no `\kf`.
* Timestamps `>= 3600 s` -> formatados como `1:01:01.25` (ASS) e `01:01:01,250` (SRT).

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-captions && uv sync --group dev && uv run ruff check src tests && uv run pytest tests/test_captions_phase1_ass.py -q`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff` e `0 failed`.

## Fase 4: Pipeline Kdenlive-First do `vf-captions` (Envelope `2b` Sem MP4 + `.mp4` Avulso + E2E Real `melt.exe`) [P0]

### TL;DR

Implementa `vf-captions/src/vf_captions/pipeline.py` conectando o motor `.ass` ao `vf_core.envelope` (modo `2b` lendo `job_state.json` + `base_timeline.json` sem gerar `.mp4`, e modo `.mp4` avulso `2C`) e comprova com `melt.exe` real em teste automatizado que o karaoke seletivo acende dinamicamente palavra a palavra dentro do range e altera 0 pixels fora do range.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-core/src/vf_core/envelope.py` | Usar `BaseTimeline`, `base_timeline_from_video`, `upsert_stage_manifest`, `compile_envelope_kdenlive` |
| LER | `vf-core/src/vf_core/transcript.py` | Usar `resolve_transcript` no modo `.mp4` avulso (`2C`) |
| LER | `vf-core/src/vf_core/melt.py` | Usar `render_kdenlive_mp4` no render opt-in e no teste E2E real |
| LER | `vf-captions/src/vf_captions/{models,presets,chunker,ass_writer}.py` | Integrar geração de `.ass`/`.srt` |
| CRIAR | `vf-captions/src/vf_captions/pipeline.py` | `generate_captions_project()` (Kdenlive-first, sem gerar MP4 por padrão) e `render_captions_kdenlive()` (opt-in explícito via `melt.exe`) |
| CRIAR | `vf-captions/tests/test_captions_phase2_kdenlive_e2e.py` | Testes E2E reais com FFmpeg + `melt.exe` em modo `2b` multi-corte (sem MP4 intermediário) e modo `9:16`, comprovando pixel-diff seletivo e troca de destaque karaoke entre palavra 1 e palavra 2 |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* `generate_captions_project(*, output_dir: Path, job_state_path: Path | None = None, video_path: Path | None = None, transcript_path: Path | None = None, preset: str = "auto", ranges: Sequence[CaptionRange | dict[str, Any]] = (), highlight_mode: Literal["active_word", "karaoke_fill"] = "active_word", max_words_per_line: int = 0, max_lines: int = 0, uppercase: bool | None = None, language: str = "pt", glossary: Sequence[str] = (), allow_fallback_asr: bool = True, project_name: str = "") -> CaptionGenerateResult`:
* **Exige entrada válida:** precisa de `job_state_path` OU `video_path` (se ambos ausentes -> `ValueError("missing_caption_input")`).
* **Modo Envelope `2b` (`job_state_path` informado):**
1. Carrega `JobState` via `read_json_model(job_state_path, JobState)`.
2. Carrega `EditedTranscript` de `transcript_path` (se informado) ou `job_state.edited_transcript_path` (fail-closed `FileNotFoundError("transcript_not_found")` se ausente).
3. Determina resolução/FPS do projeto a partir de `BaseTimeline` (`job_state.base_timeline_path`) se existir, senão de `EditedTranscript` (`width`, `height`, `fps_num`, `fps_den`). **Não** exige existência de `base_video` `.mp4` e **não** gera nenhum `.mp4`.
4. Define nome do projeto Kdenlive: `<project_name>.kdenlive` (padrão `<stem>_captions.kdenlive` em `output_dir`) e sidecar `<kdenlive_path>.ass` (`<stem>_captions.kdenlive.ass`) + `<stem>_captions.srt` + `assets/captions/captions_plan.json`.


5. Grava `manifests/captions.json` (`StageManifest(stage="captions", base_video=job_state.base_video or job_state.source_video, assets=[AssetEntry(asset_id="captions_ass", stage="captions", kind="subtitle", path=str(ass_path.resolve()), start_sec=first_start, end_sec=last_end, duration_sec=last_end-first_start, z_hint=40, ...)], kdenlive_path=str(kdenlive_path.resolve()), ...)`).
6. Atualiza `job_state_path` (ou `output_dir / job_state_path.name` se `output_dir != job_state_path.parent`) via `upsert_stage_manifest()`, preservando `cut` e quaisquer outros manifestos existentes.
7. Compila o `.kdenlive` cumulativo via `compile_envelope_kdenlive(updated_job_state_path, kdenlive_path)`.


* **Modo Standalone `.mp4` avulso (`job_state_path is None` e `video_path` informado):**
1. Resolve transcrição via `resolve_transcript(video_path, transcript_path=transcript_path, work_dir=output_dir / "work", language=language, glossary=glossary, allow_fallback_asr=allow_fallback_asr)`.
2. Cria `base_timeline.json` via `base_timeline_from_video(video_path)` e `job_state.json` inicial em `output_dir`, seguindo então exatamente os mesmos passos 4–7 acima (DRY — zero duplicação entre modo `2b` e modo `.mp4`).


* **Garantia `2b`:** `generate_captions_project()` **nunca** invoca `melt.exe` nem gera arquivo `.mp4`.


* `render_captions_kdenlive(kdenlive_path: Path, output_mp4_path: Path | None = None, *, mode: Literal["preview", "final"] = "final", use_nvenc: bool = True, auto_suffix_if_locked: bool = True) -> MeltRenderResult`:
* Renderização opt-in explícita delegando diretamente para `vf_core.melt.render_kdenlive_mp4()`.





**Passos (ordem estrita):**

1. Ler os módulos listados de `vf-core` e `vf-captions`.
2. Implementar `vf-captions/src/vf_captions/pipeline.py` (usando fluxo unificado DRY para ambos os modos).
3. Criar `vf-captions/tests/test_captions_phase2_kdenlive_e2e.py` com **FFmpeg + `melt.exe` reais (zero mocks de mídia)**:
* **Teste E2E `2b` multi-corte sem MP4 intermediário:** cria vídeo bruto `6.0 s` (`1280x720@30`, fundo azul + áudio senoide), cria `BaseTimeline` mantendo 2 cortes `[0.5–2.5 s]` e `[3.5–5.5 s]` (`4.0 s` editados, `base_video=""`), cria `edited_transcript.json` cobrindo `0.0–4.0 s` (`"Primeiro teste ação rápida agora"`) e `job_state.json` com `completed_stages=["cut"]`;
* Roda `generate_captions_project(..., ranges=[{"start_sec": 1.0, "end_sec": 3.0}], highlight_mode="active_word")`:
* Afirma que **zero** arquivos `.mp4` foram criados em `output_dir`;
* Afirma `validate_kdenlive_file(result.kdenlive_path)["ok"] is True`, `video_clips == 2`, `audio_clips == 2`, `subtitle_file == ass_path.resolve().as_posix()`;
* Afirma que `job_state.json` preservou `"cut"` e adicionou `"captions"`;


* Chama `render_captions_kdenlive()` (somente no teste via `melt.exe` real; pular subteste apenas se `find_melt() is None`) e comprova por extração de frames RGB + NumPy:
* Duração final `≈ 4.0 s` (`<= 0.20 s` de tolerância);
* Frame `t=0.4 s` e `t=3.6 s` (fora do range): `changed_ratio < 0.0005` vs render sem legenda;
* Frame `t=1.5 s` e `t=2.5 s` (dentro do range): `changed_ratio > 0.003` vs fundo base;
* Frame no meio da palavra 1 dentro do range difere do frame no meio da palavra 2 (`changed_ratio > 0.0005`), provando que o destaque karaoke `active_word` realmente muda de cor/escala no `melt.exe`.


* **Teste 9:16:** vídeo vertical `720x1280@30` (`3.0 s`) em modo standalone `.mp4` com `preset="auto"` -> seleciona `short_opus_yellow`, gera `.kdenlive` `720x1280` + `.ass` com `PlayResX: 1080 / PlayResY: 1920` e valida no `melt.exe`.



**Edge Cases e Erros Previstos:**

* Chamada sem `job_state_path` nem `video_path` -> `ValueError("missing_caption_input")`.
* `job_state.json` com `manifests={"broll": ...}` pré-existente -> preservado intacto em `job_state.json` e recompilado junto no `.kdenlive`.
* Caminho com espaços e acentos (`C:\...\vídeo ação\`) -> `av.filename` em POSIX sem corromper acentos e validado no `melt.exe`.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-captions && uv run ruff check src tests && uv run pytest tests/test_captions_phase1_ass.py tests/test_captions_phase2_kdenlive_e2e.py -q`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff` e `0 failed` (com render real via `melt.exe` passando no Windows).

## Fase 5: MCP, CLI, Instaladores Locais e `AGENTS.md` do `vf-captions` [P1]

### TL;DR

Expõe as 4 tools MCP do `vf-captions` (`captions_health`, `captions_presets`, `captions_generate`, `captions_render`), o CLI `vf-captions`, os instaladores Windows isolados (`instalar_vf_captions.bat` / `preparar_pasta_vf_captions.bat`) e o `AGENTS.md` enxuto, fechando com validação global dos 3 pacotes do workspace.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-captions/src/vf_captions/pipeline.py` | Conectar `generate_captions_project` e `render_captions_kdenlive` |
| LER | `vf-captions/src/vf_captions/presets.py` | Conectar `list_presets` e checagem de fontes do SO |
| LER | `vf-cut/src/vf_cut/setup_local.py` | Espelhar padrão exato de registro local no `opencode.json` (preservando outros MCPs e bloqueando global) |
| LER | `vf-cut/instalar_vf_cut.bat` | Espelhar padrão de instalador Windows UTF-8 |
| LER | `vf-cut/preparar_pasta_vf_cut.bat` | Espelhar padrão de preparador de pasta com strip de barras invertidas |
| CRIAR | `vf-captions/src/vf_captions/mcp_server.py` | Servidor FastMCP stdio (`vf-captions`) com 4 tools + `@tool_guard` estruturado |
| CRIAR | `vf-captions/src/vf_captions/cli.py` | CLI `vf-captions` (`health`, `presets`, `generate`, `render`) |
| CRIAR | `vf-captions/src/vf_captions/setup_local.py` | Registra `"vf-captions"` apenas em `<TARGET_DIR>/opencode.json` (preservando `"vf-cut"` e outros MCPs, `.bak`, `PYTHONUTF8=1`, bloqueando global) |
| CRIAR | `vf-captions/instalar_vf_captions.bat` | Instalador Windows 1-clique (`uv sync`, FFmpeg/ffprobe, `vf-captions health`) |
| CRIAR | `vf-captions/preparar_pasta_vf_captions.bat` | Registra `vf-captions` localmente na pasta de edição escolhida |
| CRIAR | `vf-captions/AGENTS.md` | Playbook enxuto (`<= 55` linhas) para o OpenCode (modo `2b` sem MP4 por padrão, ranges seletivos, 16:9/9:16) |
| CRIAR | `vf-captions/README.md` | Documentação curta de instalação, CLI e 4 tools MCP |
| CRIAR | `vf-captions/tests/test_captions_phase3_mcp_cli_setup.py` | Testes das 4 tools MCP, CLI subprocesso, `setup_local.py` isolado no Windows (`HOME` + `USERPROFILE`), `.bat` e contrato de `AGENTS.md` |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **4 Tools MCP em `vf-captions/src/vf_captions/mcp_server.py`:**
1. `captions_health(work_dir: str = "") -> dict[str, Any]`: retorna `ok`, `version`, `vf_core_version`, `ffmpeg`, `ffprobe`, `melt_path`, `melt_ok`, `nvenc`, `preset_fonts_status`, `asr_available`.
2. `captions_presets(orientation: Literal["all", "16:9", "9:16"] = "all") -> dict[str, Any]`: retorna lista detalhada dos presets.
3. `captions_generate(output_dir: str, job_state_path: str = "", video_path: str = "", transcript_path: str = "", preset: str = "auto", ranges: list[dict[str, Any]] | None = None, highlight_mode: Literal["active_word", "karaoke_fill"] = "active_word", max_words_per_line: int = 0, max_lines: int = 0, uppercase: bool | None = None, language: str = "pt", glossary: list[str] | None = None, allow_fallback_asr: bool = True, project_name: str = "") -> dict[str, Any]`: executa `generate_captions_project()` (zero `.mp4` gerado) e retorna `ok`, `kdenlive_path`, `ass_path`, `srt_path`, `manifest_path`, `job_state_path`, `preset_used`, `chunk_count`, `dialogue_count`, `transcript_origin`.
4. `captions_render(kdenlive_path: str, output_mp4_path: str = "", mode: Literal["preview", "final"] = "final", use_nvenc: bool = True, auto_suffix_if_locked: bool = True) -> dict[str, Any]`: export opt-in de `.mp4` via `render_captions_kdenlive()`.


* **`@tool_guard`:** mapeia erros para `{"ok": False, "error_code": ..., "message": ..., "fix_hint": ...}` cobrindo `missing_caption_input`, `unknown_caption_preset`, `overlapping_caption_ranges`, `empty_ass_events`, `transcript_not_found`, `asr_dependency_missing`, `invalid_transcript_schema`, `melt_not_found`, `output_file_locked`, `validation_error`, `media_error`.
* **`setup_local.py`:** lê `opencode.json` com `utf-8-sig`, gera `opencode.json.bak`, preserva integralmente `"vf-cut"` e quaisquer outros MCPs, grava UTF-8 sem BOM com `"PYTHONUTF8": "1"` e `"PYTHONIOENCODING": "utf-8"`, recusa `~/.config/opencode` e `%APPDATA%\opencode` com `SetupError("global_config_forbidden")`, e copia `VF_CAPTIONS_GUIDE.md` se `AGENTS.md` já existir (nunca sobrescreve `AGENTS.md` existente do `vf-cut`).

**Passos (ordem estrita):**

1. Ler os 5 arquivos listados em `LER`.
2. Implementar `vf-captions/src/vf_captions/mcp_server.py`, `cli.py` e `setup_local.py`.
3. Criar `vf-captions/instalar_vf_captions.bat`, `preparar_pasta_vf_captions.bat`, `AGENTS.md` (`<= 55` linhas citando apenas as 4 tools registradas) e `README.md`.
4. Criar `vf-captions/tests/test_captions_phase3_mcp_cli_setup.py` validando:
* Registro das 4 tools no FastMCP + execução real de `captions_health`, `captions_presets("9:16")`, `captions_generate` (confirmando 0 `.mp4` gerado e `.kdenlive` válido) e erro estruturado `unknown_caption_preset`;
* Subprocesso `uv run vf-captions health` retornando `"ok": true`;
* `setup_local.py` (isolando `HOME` e `USERPROFILE` via `monkeypatch`) preservando `opencode.json` com UTF-8 BOM + `"vf-cut"` existente + `AGENTS.md` existente (gravando `VF_CAPTIONS_GUIDE.md`) e recusando config global;
* Conteúdo obrigatório dos `.bat` e `AGENTS.md <= 55` linhas.


5. Executar a validação global nos 3 pacotes (`vf-core`, `vf-cut` e `vf-captions`).

**Edge Cases e Erros Previstos:**

* Pasta de edição já preparada com `preparar_pasta_vf_cut.bat` (já contém `opencode.json` com `"vf-cut"` e `AGENTS.md`) -> `preparar_pasta_vf_captions.bat` preserva `"vf-cut"`, adiciona `"vf-captions"` e grava guia separado `VF_CAPTIONS_GUIDE.md` sem sobrescrever `AGENTS.md`.
* `stderr` em console Windows `cp1252` com acentos PT-BR -> protegido com `errors="replace"`.
* `captions_generate` com `.mp4` sem `edited_transcript.json` e `allow_fallback_asr=False` -> retorna `{"ok": false, "error_code": "transcript_not_found", ...}`.

**Validação (PASS/FAIL):**

* **Comando:**
```bash
(cd vf-core && uv run ruff check src tests && uv run pytest -q) && (cd vf-cut && uv run ruff check src tests && uv run pytest -q) && (cd vf-captions && uv sync --group dev && uv run ruff check src tests && uv run pytest -q && uv run vf-captions health)

```


* **PASS:** Exit code `0`, `All checks passed!` no `ruff` e `0 failed` nos 3 pacotes (`vf-core`, `vf-cut`, `vf-captions`) + `vf-captions health` com `"ok": true`.
````

## File: preparar_pasta_vf_studio.bat
````batch
@echo off
setlocal enabledelayedexpansion
chcp 65001 >nul
cd /d "%~dp0"
set "PYTHONUTF8=1"
set "PYTHONIOENCODING=utf-8"

echo ============================================
echo  vf-studio v1.3.0 - preparar pasta de edicao
echo ============================================

where uv >nul 2>nul
if errorlevel 1 (
    echo ERRO: uv nao encontrado. Rode instalar_vf_studio.bat primeiro.
    pause
    exit /b 1
)

set "TARGET_DIR=%~1"
if not defined TARGET_DIR (
    set /p "TARGET_DIR=Digite o caminho completo da pasta de edicao: "
)
if not defined TARGET_DIR (
    echo ERRO: caminho da pasta de edicao vazio.
    pause
    exit /b 1
)
set "TARGET_DIR=%TARGET_DIR:"=%"
:strip_slash
if "%TARGET_DIR:~-1%"=="\" if not "%TARGET_DIR:~-2%"==":\" (
    set "TARGET_DIR=%TARGET_DIR:~0,-1%"
    goto :strip_slash
)

echo Sincronizando pacotes e registrando todos os MCPs em "%TARGET_DIR%"...
uv run --no-project python "%~dp0tools\vf_studio_setup.py" prepare "%TARGET_DIR%" --create
if errorlevel 1 (
    echo ERRO: o registro local dos MCPs falhou.
    pause
    exit /b 1
)

echo Concluido.
echo Abra o OpenCode dentro de "%TARGET_DIR%" e reinicie a sessao.
pause
endlocal
exit /b 0
````

## File: vf-captions/tests/test_captions_phase3_mcp_cli_setup.py
````python
ROOT = Path(__file__).resolve().parents[1]
⋮----
source = tmp_path / "source.mp4"
⋮----
words = [
sentence = EditedSentence(
transcript = EditedTranscript(
transcript_path = tmp_path / "edited_transcript.json"
⋮----
base = BaseTimeline(
base_path = tmp_path / "base_timeline.json"
⋮----
job = JobState(
job_path = tmp_path / "job_state.json"
⋮----
tools = asyncio.run(mcp_server.mcp.get_tools())
⋮----
async def _run() -> tuple[dict, dict, dict]
⋮----
health = await client.call_tool("captions_health", {})
presets = await client.call_tool(
generated = await client.call_tool(
⋮----
report = validate_kdenlive_file(
⋮----
async def _run() -> dict
⋮----
result = await client.call_tool(
⋮----
payload = asyncio.run(_run())
⋮----
def test_cli_health_subprocess() -> None
⋮----
result = subprocess.run(
⋮----
payload = json.loads(result.stdout)
⋮----
home = tmp_path / "home"
⋮----
target = tmp_path / "project"
⋮----
original_agents = "# existing vf-cut guide\n"
⋮----
config = {
⋮----
summary = setup_local.run(
⋮----
persisted = json.loads(
⋮----
entry = persisted["mcp"]["vf-captions"]
⋮----
global_dir = home / ".config" / "opencode"
⋮----
def test_bat_installers_and_agents_contract() -> None
⋮----
workspace = ROOT.parent
install_wrapper = (ROOT / "instalar_vf_captions.bat").read_text(
prepare_wrapper = (
unified_install = (
unified_prepare = (
agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
readme = (ROOT / "README.md").read_text(encoding="utf-8")
⋮----
lowered_install = unified_install.lower()
⋮----
lowered_prepare = unified_prepare.lower()
````

## File: vf-captions/instalar_vf_captions.bat
````batch
@echo off
setlocal
chcp 65001 >nul
for %%I in ("%~dp0..") do set "ROOT=%%~fI"
echo vf-captions v1.0.0 - wrapper do instalador unificado vf-studio
if not exist "%ROOT%\instalar_vf_studio.bat" (
    echo ERRO: pacote isolado detectado. Use o bundle vf-studio unificado.
    pause
    exit /b 1
)
call "%ROOT%\instalar_vf_studio.bat" %*
exit /b %errorlevel%
````

## File: vf-captions/preparar_pasta_vf_captions.bat
````batch
@echo off
setlocal
chcp 65001 >nul
for %%I in ("%~dp0..") do set "ROOT=%%~fI"
echo vf-captions v1.0.0 - wrapper do preparador unificado vf-studio
if not exist "%ROOT%\preparar_pasta_vf_studio.bat" (
    echo ERRO: pacote isolado detectado. Use o bundle vf-studio unificado.
    pause
    exit /b 1
)
call "%ROOT%\preparar_pasta_vf_studio.bat" %*
exit /b %errorlevel%
````

## File: vf-captions/README.md
````markdown
# vf-captions v1.0

Legendas karaoke seletivas, nativas do Kdenlive 26.08.2, para projetos
Kdenlive-first (`2b`, sem MP4 intermediário) ou vídeos avulsos (`2C`).

## Instalação

O fluxo oficial é o instalador unificado da raiz
(`instalar_vf_studio.bat`), que instala `vf-core[asr]`, `vf-cut[align]` e
`vf-captions[asr]`, valida os três e cria `TesteRapido/` com todos os MCPs.
Os bats deste pacote são wrappers de compatibilidade.

1. No Windows, execute `instalar_vf_studio.bat` na raiz do bundle.
2. Para preparar outra pasta de edição:
   ```bat
   preparar_pasta_vf_studio.bat "C:\Edicao\MeuProjeto"
   ```

O instalador unificado roda `uv sync`, valida FFmpeg/ffprobe, executa os
health checks e registra todos os MCPs.

## CLI

```bash
vf-captions health
vf-captions presets --orientation 9:16
vf-captions generate --output-dir ./captions \
  --job-state ./work/job_state.json \
  --range 1.0:3.0 --highlight-mode active_word
vf-captions render ./captions/projeto.kdenlive ./captions/preview.mp4 --mode preview
```

`generate` **não** gera MP4. `render` é sempre opt-in e usa `melt`.

## MCP (4 tools)

- `captions_health` — FFmpeg, melt, NVENC, fontes, ASR e versões.
- `captions_presets` — 6 presets 16:9/9:16.
- `captions_generate` — gera `.ass`/`.srt`, manifesto e `.kdenlive`.
- `captions_render` — render opt-in via `melt`.

## Presets

- 16:9: `yt_clean`, `yt_bold_karaoke`, `yt_minimal_box`.
- 9:16: `short_opus_yellow`, `short_opus_green`, `short_clean_white`.
- `auto`: vertical → `short_opus_yellow`; horizontal → `yt_bold_karaoke`.

## Desenvolvimento

```bash
uv sync --group dev
uv run ruff check src tests
uv run pytest -q
```
````

## File: vf-core/src/vf_core/cli.py
````python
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
def main(argv: list[str] | None = None) -> int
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
args = parser.parse_args(argv)
⋮----
payload = _health(
````

## File: vf-core/src/vf_core/ffmpeg.py
````python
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
def _kill_process_tree(process: subprocess.Popen[str]) -> None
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
def probe_media(path: str | Path) -> MediaProbe
⋮----
source = Path(path).resolve()
⋮----
ffprobe = find_ffprobe()
⋮----
payload = json.loads(completed.stdout)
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
````

## File: vf-core/src/vf_core/kdenlive.py
````python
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
⋮----
start = max(source_in, source_out - duration + 1)
end = source_out
⋮----
kdenlive_id = "fadeout"
fade_filter = ET.SubElement(
⋮----
duration = (
⋮----
fade_tc = frames_to_mlt_timecode(
⋮----
alpha = f"00:00:00.000=0;{fade_tc}=1"
kdenlive_id = "fade_from_black"
⋮----
alpha = f"00:00:00.000=1;{fade_tc}=0"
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
level_parts: list[str] = []
⋮----
levels = ";".join(level_parts)
volume_filter = ET.SubElement(
⋮----
playlist = ET.SubElement(parent, "playlist", id=playlist_id)
⋮----
cursor = 0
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
subtitle_file = subtitle_path.resolve().as_posix()
⋮----
transition = ET.SubElement(
⋮----
master_filter = ET.SubElement(
⋮----
subtitle_filter = ET.SubElement(
⋮----
main_bin = ET.SubElement(root, "playlist", id="main_bin")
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
def validate_kdenlive_file(path: Path) -> dict[str, Any]
⋮----
"""Validate the generated Kdenlive document and return a compact report."""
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
⋮----
total_frames = int(
⋮----
"""Compile a project atomically and validate it before replacing output."""
output = Path(output_path)
⋮----
root = _build_project_tree(
temporary = output.with_name(f".{output.name}.{uuid4().hex}.tmp")
````

## File: vf-core/src/vf_core/nvenc.py
````python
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
````

## File: vf-core/src/vf_core/review.py
````python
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
uri = html.escape(_asset_uri(local_path, project_dir), quote=True)
⋮----
base = Path(project_dir).resolve()
validated = _validated_items(base, items)
cards: list[str] = []
⋮----
clock = (
context = (
metadata = " · ".join(
asset_id = html.escape(item.asset_id, quote=True)
⋮----
document = f"""<!doctype html>
output = base / output_name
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
````

## File: vf-core/src/vf_core/transcript.py
````python
"""Transcript discovery and dual 2C resolution."""
⋮----
path = Path(explicit_path)
⋮----
video = Path(video_path)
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
````

## File: vf-core/tests/test_core_phase1_media.py
````python
def _transcript() -> EditedTranscript
⋮----
word = EditedWord(
sentence = EditedSentence(
⋮----
def test_vf_core_does_not_import_vf_cut() -> None
⋮----
source_dir = Path(vf_core.__file__).parent
⋮----
tree = ast.parse(path.read_text(encoding="utf-8"))
⋮----
modules: list[str] = []
⋮----
modules = [alias.name for alias in node.names]
⋮----
modules = [node.module]
⋮----
def test_contracts_are_strict_and_roundtrip(tmp_path: Path) -> None
⋮----
transcript = _transcript()
⋮----
target = tmp_path / "nested" / "edited_transcript.json"
⋮----
bom_path = target.parent / "bom.json"
⋮----
manifest = StageManifest(
⋮----
loaded_manifest = read_json_model(
⋮----
job = JobState(
⋮----
loaded_job = read_json_model(tmp_path / "job_state.json", JobState)
⋮----
def _make_mp4(tmp_path: Path) -> Path
⋮----
ffmpeg = find_ffmpeg()
output = tmp_path / "sample.mp4"
⋮----
def test_probe_media_reports_full_metadata(tmp_path: Path) -> None
⋮----
source = _make_mp4(tmp_path)
probe = probe_media(source)
⋮----
short_args = build_filter_complex_args(
⋮----
long_graph = "null," * 1300
long_args = build_filter_complex_args(
⋮----
temporary = tmp_path / "temporary.mp4"
target = tmp_path / "target.mp4"
⋮----
original_replace = os.replace
⋮----
def locked_replace(source_path: object, target_path: object) -> None
⋮----
temporary = tmp_path / "temporary_2.mp4"
⋮----
temporary = tmp_path / "temporary_3.mp4"
⋮----
def test_run_ffmpeg_safe_timeout() -> None
⋮----
def test_nvenc_probe_and_args() -> None
⋮----
probe = probe_nvenc()
⋮----
preview = nvenc_args(probe, quality="preview", preset="p1", cq=28)
final = nvenc_args(probe, quality="final", preset="p4", cq=19)
⋮----
def test_source_avoids_forbidden_flags_and_procedural_audio() -> None
⋮----
text = "\n".join(
⋮----
time = np.arange(int(seconds * sample_rate), dtype=np.float64)
signal = amplitude * np.sin(2.0 * np.pi * frequency * time / sample_rate)
⋮----
raw = (signal * 32767.0).astype("<i2").tobytes()
⋮----
values = np.clip(
raw = b"".join(
⋮----
def test_loudness_and_wav_readers(tmp_path: Path) -> None
⋮----
source = tmp_path / "source.wav"
normalized = tmp_path / "normalized.wav"
⋮----
result = normalize_loudness_2pass(
⋮----
wav24 = tmp_path / "source24.wav"
⋮----
same_path = tmp_path / "same.wav"
⋮----
def test_fonts_and_browser(tmp_path: Path) -> None
⋮----
fonts_dir = prepare_isolated_fonts_dir(tmp_path / "work")
fonts = list(fonts_dir.glob("*.ttf"))
⋮----
browser = find_windows_browser()
````

## File: vf-core/tests/test_core_phase2_kdenlive_and_melt.py
````python
def _property(element: ET.Element, name: str) -> str
⋮----
prop = element.find(f"property[@name='{name}']")
⋮----
def _write_bytes(path: Path, size: int = 32) -> Path
⋮----
def _ass_file(path: Path, *, start: str = "0:00:03.20") -> Path
⋮----
def _profile(width: int, height: int, fps: int) -> KdenliveProfile
⋮----
def test_frames_to_mlt_timecode_exact() -> None
⋮----
cases = [
⋮----
def test_compute_kdenlive_file_hash_rules(tmp_path: Path) -> None
⋮----
small = tmp_path / "small.bin"
⋮----
big = tmp_path / "big.bin"
⋮----
expected = hashlib.md5(
⋮----
missing = tmp_path / "missing.bin"
⋮----
def _rich_spec(tmp_path: Path) -> tuple[KdenliveProjectSpec, Path]
⋮----
source = _write_bytes(tmp_path / "source.mp4")
image = _write_bytes(tmp_path / "overlay.png")
ass = _ass_file(tmp_path / "subtitles.ass")
profile = _profile(1920, 1080, 60)
spec = KdenliveProjectSpec(
⋮----
def test_compile_kdenlive_v11_schema_and_rules(tmp_path: Path) -> None
⋮----
output = tmp_path / "project.kdenlive"
⋮----
root = ET.parse(output).getroot()
⋮----
profile = root.find("profile")
⋮----
main_bin = root.find("playlist[@id='main_bin']")
⋮----
sequence = next(
sequence_uuid = _property(sequence, "kdenlive:uuid")
⋮----
project_tractor = next(
⋮----
sequence_tracks = sequence.findall("track")
⋮----
audio_tractor = root.find("tractor[@id='tractor1']")
video_tractor = root.find("tractor[@id='tractor2']")
⋮----
playlist0 = root.find("playlist[@id='playlist0']")
⋮----
audio_entry = playlist0.find("entry")
⋮----
audio_filter_ids = [
⋮----
playlist2 = root.find("playlist[@id='playlist2']")
⋮----
blank = playlist2.find("blank")
⋮----
video_entry = playlist2.find("entry")
⋮----
video_filter_ids = [
⋮----
transform = next(
rect = _property(transform, "rect")
⋮----
groups_raw = _property(
groups = json.loads(groups_raw)
⋮----
subtitle_file = Path(ass).resolve().as_posix()
⋮----
subtitle_filter = next(
⋮----
report = validate_kdenlive_file(output)
⋮----
source = _write_bytes(tmp_path / "vertical.mp4")
⋮----
output = tmp_path / "vertical.kdenlive"
⋮----
chain = root.find("chain[@id='chain0']")
⋮----
def _minimal_spec(tmp_path: Path) -> KdenliveProjectSpec
⋮----
def test_track_overlap_and_invalid_subtitles(tmp_path: Path) -> None
⋮----
overlap = KdenliveProjectSpec(
⋮----
missing_ass = _minimal_spec(tmp_path)
⋮----
invalid_ass = tmp_path / "invalid.ass"
⋮----
invalid_spec = _minimal_spec(tmp_path)
⋮----
def test_validation_fails_closed(tmp_path: Path) -> None
⋮----
output = tmp_path / "valid.kdenlive"
⋮----
version = main_bin.find(
⋮----
broken = tmp_path / "broken.kdenlive"
⋮----
def _make_real_mp4(path: Path) -> Path
⋮----
ffmpeg = find_ffmpeg()
⋮----
def _make_png(path: Path) -> Path
⋮----
def _extract_rgb(path: Path, seconds: float, tmp_path: Path) -> np.ndarray
⋮----
raw = tmp_path / f"frame-{seconds:.2f}.rgb"
⋮----
data = np.frombuffer(raw.read_bytes(), dtype=np.uint8)
⋮----
base = _make_real_mp4(tmp_path / "base.mp4")
image = _make_png(tmp_path / "red.png")
ass = _ass_file(tmp_path / "e2e.ass")
⋮----
project = tmp_path / "e2e.kdenlive"
⋮----
output = tmp_path / "e2e.mp4"
result = render_kdenlive_mp4(
⋮----
blue_frame = _extract_rgb(output, 1.5, tmp_path)
red_frame = _extract_rgb(output, 2.5, tmp_path)
subtitle_frame = _extract_rgb(output, 3.5, tmp_path)
red_mask = (
⋮----
changed = (
````

## File: vf-core/instalar_vf_core.bat
````batch
@echo off
setlocal
chcp 65001 >nul
for %%I in ("%~dp0..") do set "ROOT=%%~fI"
echo vf-core v1.0.0 - wrapper do instalador unificado vf-studio
if not exist "%ROOT%\instalar_vf_studio.bat" (
    echo ERRO: pacote isolado detectado. Use o bundle vf-studio unificado.
    pause
    exit /b 1
)
call "%ROOT%\instalar_vf_studio.bat" %*
exit /b %errorlevel%
````

## File: vf-core/preparar_pasta_vf_core.bat
````batch
@echo off
setlocal
chcp 65001 >nul
for %%I in ("%~dp0..") do set "ROOT=%%~fI"
echo vf-core v1.0.0 - wrapper do preparador unificado vf-studio
if not exist "%ROOT%\preparar_pasta_vf_studio.bat" (
    echo ERRO: pacote isolado detectado. Use o bundle vf-studio unificado.
    pause
    exit /b 1
)
call "%ROOT%\preparar_pasta_vf_studio.bat" %*
exit /b %errorlevel%
````

## File: vf-core/README.md
````markdown
# vf-core v1.0.0

Biblioteca compartilhada de primitivas de mídia, contratos de transcrição e
revisão para as ferramentas VF.

## Instalação e preparação

O fluxo oficial é o instalador unificado da raiz
(`instalar_vf_studio.bat`), que sincroniza `vf-core[asr]`, `vf-cut[align]` e
`vf-captions[asr]`, valida os três e cria `TesteRapido/` com todos os MCPs.
Os bats deste pacote são wrappers de compatibilidade.

O `vf-core` é instalado e preparado separadamente do `vf-cut`.

1. **Instalar o core (uma única vez):**
   dê duplo clique em `instalar_vf_core.bat`.
   O script instala/valida `uv`, roda `uv sync --extra asr`, verifica
   FFmpeg/ffprobe e executa `vf-core health`.

2. **Preparar uma pasta de trabalho:**
   ```bat
   preparar_pasta_vf_core.bat "C:\Edicao\MeuProjetoCore"
   ```
   A pasta recebe `work/`, `output/`, `vf_core.json` e
   `VF_CORE_GUIDE.md`. O script não registra MCP e não altera
   `~/.config/opencode/`.

## Escopo

- Contratos Pydantic universais (`EditedTranscript`, `StageManifest`, `JobState`)
- FFmpeg/ffprobe seguros, NVENC, fontes isoladas, loudness e leitura WAV
- Transcrição dual `2C`, `review.html` e verificador visual de sincronia
- CLI `vf-core`

## Comandos

```bash
vf-core health
vf-core check-transcript video.mp4 --transcript edited_transcript.json
```

## Desenvolvimento

```bash
uv sync --group dev
uv run ruff check src tests
uv run pytest -q
```
````

## File: vf-cut/src/vf_cut/planner_reports.py
````python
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
````

## File: vf-cut/tests/test_phase4_nle_and_mcp.py
````python
def _media() -> models.MediaInfo
⋮----
def _plan(cut_mode: models.CutMode = "j_cut") -> models.CutPlan
⋮----
media = _media()
clips = [
⋮----
def test_nle_writers_emit_expected_clips_and_offsets(tmp_path: Path) -> None
⋮----
plan = _plan("j_cut")
resolve = nle.write_resolve(plan, tmp_path / "resolve.fcpxml")
premiere = nle.write_premiere(plan, tmp_path / "premiere.xml")
kdenlive = nle.write_kdenlive(plan, tmp_path / "kdenlive.kdenlive")
⋮----
resolve_validation = nle.validate_nle_file(
⋮----
premiere_validation = nle.validate_nle_file(
⋮----
kdenlive_validation = nle.validate_nle_file(
⋮----
resolve_root = ET.parse(resolve).getroot()
⋮----
premiere_root = ET.parse(premiere).getroot()
⋮----
video_items = premiere_root.findall(".//video/track/clipitem")
audio_items = premiere_root.findall(".//audio/track/clipitem")
⋮----
kdenlive_root = ET.parse(kdenlive).getroot()
main_bin = kdenlive_root.find(".//playlist[@id='main_bin']")
⋮----
version = main_bin.find(
⋮----
sequence = next(
⋮----
project_tractor = next(
⋮----
audio_tractor = kdenlive_root.find("tractor[@id='tractor1']")
video_tractor = kdenlive_root.find("tractor[@id='tractor2']")
⋮----
audio_entries = kdenlive_root.findall(
video_entries = kdenlive_root.findall(
⋮----
services = {
⋮----
def test_nle_hard_cut_has_no_audio_offset(tmp_path: Path) -> None
⋮----
plan = _plan("hard")
⋮----
validation = nle.validate_nle_file(
⋮----
path,  # type: ignore[arg-type]
kind,  # type: ignore[arg-type]
⋮----
def test_nle_validator_rejects_wrong_clip_count(tmp_path: Path) -> None
⋮----
def test_pathurl_encodes_windows_drive_and_spaces() -> None
⋮----
def test_tools_are_registered() -> None
⋮----
tools = asyncio.run(mcp_server.mcp.get_tools())
⋮----
def test_check_flag_prints_json_and_exits_zero() -> None
⋮----
completed = subprocess.run(
⋮----
payload = json.loads(completed.stdout)
⋮----
def test_agents_md_is_compact_and_covers_flow() -> None
⋮----
path = Path(__file__).resolve().parents[1] / "AGENTS.md"
text = path.read_text(encoding="utf-8")
⋮----
def test_tool_guard_returns_error_json(tmp_path: Path) -> None
⋮----
async def _call() -> dict
⋮----
result = await client.call_tool(
⋮----
data = asyncio.run(_call())
⋮----
def _make_speech_video(ffmpeg: str, path: Path) -> None
⋮----
audio_sources = [
command = [
filter_parts = []
labels = []
⋮----
@pytest.mark.integration
def test_e2e_four_tools_j_cut(tmp_path: Path, ffmpeg: str) -> None
⋮----
video = tmp_path / "entrada com espaços.mp4"
⋮----
work = tmp_path / "work"
exports = tmp_path / "exports"
⋮----
async def _run() -> tuple[dict, dict, dict, dict, dict, dict]
⋮----
analyze = await client.call_tool(
cached = await client.call_tool(
page = await client.call_tool(
transcript = await client.call_tool(
plan = await client.call_tool(
export = await client.call_tool(
⋮----
progress = json.loads((work / "progress.json").read_text(encoding="utf-8"))
⋮----
stem = "entrada com espaços"
````

## File: vf-cut/tests/test_phase5_setup_local.py
````python
SOURCE_AGENTS = Path(__file__).resolve().parents[1] / "AGENTS.md"
⋮----
target = tmp_path / "projeto com espaços"
⋮----
summary = setup_local.run(target, create=True, self_check=False)
⋮----
config_path = target / "opencode.json"
raw = config_path.read_bytes()
⋮----
config = json.loads(raw.decode("utf-8"))
⋮----
vf_cut = config["mcp"]["vf-cut"]
⋮----
target = tmp_path / "projeto"
⋮----
config = json.loads(config_path.read_text(encoding="utf-8"))
⋮----
repo = tmp_path / "repo"
⋮----
config = json.loads(
⋮----
def test_preserve_bom_other_mcp_and_existing_agents(tmp_path: Path) -> None
⋮----
original = {
original_bytes = b"\xef\xbb\xbf" + json.dumps(
⋮----
summary = setup_local.run(target, self_check=False)
⋮----
updated = json.loads((target / "opencode.json").read_text(encoding="utf-8"))
⋮----
guide = target / "VF_CUT_GUIDE.md"
⋮----
def test_missing_target_requires_create(tmp_path: Path) -> None
⋮----
target = tmp_path / "nao-existe"
⋮----
def test_refuses_global_config_target(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None
⋮----
home = tmp_path / "home"
⋮----
global_dir = home / ".config" / "opencode"
⋮----
sentinel = global_dir / "sentinel.txt"
⋮----
before = sorted(path.name for path in global_dir.iterdir())
⋮----
after = sorted(path.name for path in global_dir.iterdir())
⋮----
def test_invalid_existing_json_fails_closed(tmp_path: Path) -> None
⋮----
def test_module_cli_registers_local_workspace(tmp_path: Path) -> None
⋮----
target = tmp_path / "cli"
completed = subprocess.run(
payload = json.loads(completed.stdout)
⋮----
def test_unified_installer_bat_contains_required_steps() -> None
⋮----
bat = (
lowered = bat.lower()
````

## File: vf-cut/tests/test_v33_installers_and_cleanup.py
````python
ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT = ROOT.parent
⋮----
def test_installer_is_a_wrapper_for_unified_workspace_installer() -> None
⋮----
text = (ROOT / "instalar_vf_cut.bat").read_text(encoding="utf-8")
lowered = text.lower()
⋮----
def test_prepare_folder_is_a_wrapper_for_unified_preparer() -> None
⋮----
text = (ROOT / "preparar_pasta_vf_cut.bat").read_text(encoding="utf-8")
⋮----
def test_legacy_docs_acceptance_and_release_notes_are_gone() -> None
⋮----
removed_in_package = (
⋮----
old_specs = list(REPO_ROOT.glob("especificacao-vf-cut-v*.md"))
old_plans = list(REPO_ROOT.glob("plano-implementacao-vf-cut-v*.md"))
⋮----
def test_pyproject_has_no_aligner_extra_or_qwen() -> None
⋮----
payload = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
raw = (ROOT / "pyproject.toml").read_text(encoding="utf-8").lower()
⋮----
optional = payload["project"].get("optional-dependencies", {})
⋮----
def test_source_has_no_dead_qwen_references() -> None
⋮----
text = path.read_text(encoding="utf-8").lower()
⋮----
def test_readme_documents_v33_and_both_installers() -> None
⋮----
text = (ROOT / "README.md").read_text(encoding="utf-8")
````

## File: vf-cut/tests/test_v34_gate_guards_caches_and_bats.py
````python
def _clip() -> models.AtomicClip
⋮----
def _result(clip: models.AtomicClip) -> asr.ClipTranscriptionResult
⋮----
video = make_mp4("glossary.mp4", seconds=2.0, size="320x180")
work = tmp_path / "work"
clip = _clip()
captured: dict[str, object] = {}
⋮----
def _transcribe(clips, audio, **kwargs)
⋮----
result = mcp_server._analyze_impl(
⋮----
manifest = (work / "manifest.json").read_text(encoding="utf-8")
⋮----
video = make_mp4("raw-cache.mp4", seconds=2.0, size="320x180")
⋮----
calls = 0
⋮----
def _detect(*args, **kwargs)
⋮----
video = make_mp4("raw-cache-invalidate.mp4", seconds=2.0, size="320x180")
⋮----
def test_plan_requires_trim_word_proofs(tmp_path: Path) -> None
⋮----
def test_installer_requires_both_ffmpeg_and_ffprobe() -> None
⋮----
root = Path(__file__).resolve().parents[1]
text = (root.parent / "instalar_vf_studio.bat").read_text(
nested = (
⋮----
def test_prepare_folder_strips_trailing_backslashes() -> None
⋮----
text = (root.parent / "preparar_pasta_vf_studio.bat").read_text(
⋮----
def test_agents_documents_v34_trim_proof_and_retakes() -> None
⋮----
text = (root / "AGENTS.md").read_text(encoding="utf-8")
⋮----
def test_readme_documents_sample_cache_behavior() -> None
⋮----
text = (root / "README.md").read_text(encoding="utf-8")
````

## File: vf-cut/tests/test_v42_windows_ctc_and_editorial_fixes.py
````python
ROOT = Path(__file__).resolve().parents[1]
⋮----
def test_v42_version_and_cache_version() -> None
⋮----
def test_v42_aligner_source_has_no_autoprocessor_or_kenlm() -> None
⋮----
source = Path(aligner.__file__).read_text(encoding="utf-8")
⋮----
def test_v42_pyproject_has_no_pyctcdecode_or_kenlm() -> None
⋮----
raw = (ROOT / "pyproject.toml").read_text(encoding="utf-8").lower()
⋮----
calls: dict[str, object] = {}
⋮----
class FakeFeatureExtractor
⋮----
@classmethod
        def from_pretrained(cls, model_id: str) -> str
⋮----
class FakeTokenizer
⋮----
class FakeProcessor
⋮----
class FakeModel
⋮----
def __init__(self) -> None
⋮----
def to(self, device: str)
⋮----
def eval(self)
⋮----
class FakeAutoModel
⋮----
@classmethod
        def from_pretrained(cls, model_id: str) -> FakeModel
⋮----
class FakeAutoProcessor
⋮----
@classmethod
        def from_pretrained(cls, model_id: str) -> object
⋮----
fake_transformers = types.ModuleType("transformers")
⋮----
target = tmp_path / "projeto"
⋮----
config = json.loads(
⋮----
config_path = target / "opencode.json"
⋮----
config = json.loads(config_path.read_text(encoding="utf-8"))
vf_cut = config["mcp"]["vf-cut"]
⋮----
def test_v42_unified_installer_sets_utf8_and_kills_mcps() -> None
⋮----
text = (
lowered = text.lower()
⋮----
def test_v42_installers_show_version_441() -> None
⋮----
text = (ROOT / name).read_text(encoding="utf-8")
⋮----
tokens = text.split()
words = [
⋮----
def _gate(clips, rms_db_10ms=None)
⋮----
clip = models.AtomicClip(
rms = np.full(200, -60.0, dtype=np.float64)
⋮----
def test_v42_aligned_tail_never_recuts_inside_kept_word() -> None
⋮----
legacy = planner._tail_protected_cut(
fixed = planner._tail_protected_cut(
⋮----
def test_v42_aligned_tail_floor_without_audio() -> None
⋮----
def test_v42_apply_clip_trims_respects_aligned_floor() -> None
⋮----
def test_v42_group_coverage_uses_kept_union_within_90s() -> None
⋮----
group = [
kept = [
dropped_ids = {clip.clip_id for clip in group}
⋮----
warnings = planner._destructive_drop_warnings(
⋮----
def test_v42_coverage_window_default_is_90s() -> None
⋮----
near = _drop_clip(1, "palavra", start=80.0)
far = _drop_clip(2, "palavra", start=100.0)
⋮----
def test_v42_long_aborted_clip_is_inviolable() -> None
⋮----
clip = _drop_clip(76, text, flags=["ABORTED"])
⋮----
manual = planner._destructive_drop_warnings(
confirmed = planner._destructive_drop_warnings(
⋮----
def test_v42_anaphoric_subject_guard_blocks_c77() -> None
⋮----
dropped = _drop_clip(77, "As empresas de IA,", start=0.0)
kept = _drop_clip(78, "Elas chegaram no limite", start=2.0)
⋮----
def test_v42_anaphoric_subject_guard_ignores_known_subject() -> None
⋮----
previous = _drop_clip(
dropped = _drop_clip(77, "As empresas de IA,", start=2.0)
kept = _drop_clip(78, "Elas chegaram no limite", start=4.0)
⋮----
def test_v42_anaphoric_subject_guard_ignores_non_anaphoric_start() -> None
⋮----
kept = _drop_clip(78, "O mercado chegou no limite", start=2.0)
⋮----
def test_v42_anaphoric_subject_guard_ignores_repeated_content() -> None
⋮----
dropped = _drop_clip(99, "ele entende o treino", start=0.0)
kept = _drop_clip(
⋮----
def test_v42_discourse_tag_echo_blocks_c40() -> None
⋮----
left = _drop_clip(
right = _drop_clip(
⋮----
residuals = _gate([left, right])
echo = next(
⋮----
def test_v42_discourse_tag_echo_ignores_c72_c73() -> None
⋮----
def test_v42_single_word_c3_still_drops_left() -> None
⋮----
left = _drop_clip(3, "Absurdo.", start=0.0)
right = _drop_clip(4, "Absurdo, né gente?", start=2.0)
⋮----
def test_v42_short_exact_prefix_blocks_c56() -> None
⋮----
left = _drop_clip(56, "O que faz?", start=0.0)
⋮----
def test_v42_short_exact_prefix_blocks_que_e() -> None
⋮----
left = _drop_clip(41, "que é", start=0.0)
right = _drop_clip(42, "que é isso", start=2.0)
⋮----
def test_v42_verify_short_prefix_blocks() -> None
⋮----
items = verify._junction_text_repetitions(
⋮----
def test_v42_verify_short_boundary_echo_blocks() -> None
⋮----
left = _drop_clip(41, "vai que é", start=0.0)
⋮----
def test_v42_content_overlap_14_24_blocks_c98_c101() -> None
⋮----
def test_v42_verify_content_overlap_14_24_blocks() -> None
⋮----
def test_v42_trailing_preposition_trims_last_word() -> None
⋮----
clip = _drop_clip(
following = _drop_clip(32, "próximo passo", start=2.2)
rms = np.full(600, -20.0, dtype=np.float64)
⋮----
residuals = _gate([clip, following], rms_db_10ms=rms)
item = next(
⋮----
def test_v42_force_only_without_safe_valley() -> None
⋮----
action = {
safe_rms = np.full(100, -20.0, dtype=np.float64)
⋮----
flat_rms = np.full(100, -20.0, dtype=np.float64)
⋮----
safe = planner._ensure_trim_force(
flat = planner._ensure_trim_force(
````

## File: vf-cut/tests/test_v44_bridge_and_kdenlive26.py
````python
tokens = text.split()
step = (end_sec - start_sec) / max(1, len(tokens))
words = [
⋮----
def _fake_media(tmp_path: Path) -> models.MediaInfo
⋮----
source = tmp_path / "source.mp4"
⋮----
payload = {
⋮----
info = media.probe_media(source)
clips = [
work = tmp_path / f"work_{source.stem}"
⋮----
plan = planner.build_cut_plan(
⋮----
info = _fake_media(tmp_path)
⋮----
plan = planner.build_plan(
transcript = planner_reports.build_edited_transcript(plan, clips)
⋮----
clip_sentences = [
⋮----
source = make_mp4("dry.mp4", seconds=1.0)
⋮----
work = tmp_path / "work_dry"
⋮----
source = tmp_path / f"plan_{cut_mode}.mp4"
⋮----
info = models.MediaInfo(
⋮----
plan = _plan_60(tmp_path, cut_mode=cut_mode)
project = nle.write_kdenlive(
report = validate_kdenlive_file(project)
⋮----
root = ET.parse(project).getroot()
profile = root.find("profile")
⋮----
main_bin = root.find("playlist[@id='main_bin']")
⋮----
version = main_bin.find(
⋮----
sequence = next(
⋮----
project_tractor = next(
⋮----
groups = json.loads(
⋮----
children = group["children"]
⋮----
audio_filter_ids = {
⋮----
validation = nle.validate_nle_file(
⋮----
source = make_mp4(
⋮----
project = nle.write_kdenlive(plan, tmp_path / "render.kdenlive")
output = tmp_path / "render.mp4"
result = render_kdenlive_mp4(
rendered = Path(result.output_path)
⋮----
probe = media.probe_media(rendered)
⋮----
source = make_mp4("kdenlive_only.mp4", seconds=1.0)
⋮----
output = tmp_path / "kdenlive_only"
payload = mcp_server._export_impl(
⋮----
job_path = Path(str(payload["job_state_path"]))
transcript_path = Path(
base_path = Path(str(payload["base_timeline_path"]))
⋮----
job = read_json_model(job_path, JobState)
⋮----
base = read_json_model(base_path, BaseTimeline)
⋮----
transcript = read_json_model(
⋮----
source = make_mp4("recut_only.mp4", seconds=1.0)
⋮----
output = tmp_path / "recut_only"
⋮----
job = read_json_model(
⋮----
base = read_json_model(
⋮----
source = make_mp4("dry_export.mp4", seconds=1.0)
⋮----
output = tmp_path / "dry_export"
⋮----
source = make_mp4("envelope2b.mp4", seconds=2.0)
⋮----
output = tmp_path / "envelope2b"
⋮----
project = compile_envelope_kdenlive(
⋮----
source_a = make_mp4("a.mp4", seconds=1.2)
source_b = make_mp4("b.mp4", seconds=1.0)
⋮----
shared_output = tmp_path / "shared"
⋮----
payloads = list(
⋮----
transcript_paths = {
base_paths = {
job_paths = {
⋮----
preview_job = read_json_model(
kdenlive_job = read_json_model(
⋮----
preview_mp4 = Path(preview_job.base_video)
⋮----
preview_transcript = read_json_model(
kdenlive_transcript = read_json_model(
⋮----
html_path = tmp_path / "transcript_check.html"
result = build_transcript_check_html(
text = result.read_text(encoding="utf-8")
````

## File: vf-cut/instalar_vf_cut.bat
````batch
@echo off
setlocal
chcp 65001 >nul
for %%I in ("%~dp0..") do set "ROOT=%%~fI"
echo vf-cut v4.4.1 - wrapper do instalador unificado vf-studio
if not exist "%ROOT%\instalar_vf_studio.bat" (
    echo ERRO: pacote isolado detectado. Use o bundle vf-studio unificado.
    pause
    exit /b 1
)
call "%ROOT%\instalar_vf_studio.bat" %*
exit /b %errorlevel%
````

## File: vf-cut/preparar_pasta_vf_cut.bat
````batch
@echo off
setlocal
chcp 65001 >nul
for %%I in ("%~dp0..") do set "ROOT=%%~fI"
echo vf-cut v4.4.1 - wrapper do preparador unificado vf-studio
if not exist "%ROOT%\preparar_pasta_vf_studio.bat" (
    echo ERRO: pacote isolado detectado. Use o bundle vf-studio unificado.
    pause
    exit /b 1
)
call "%ROOT%\preparar_pasta_vf_studio.bat" %*
exit /b %errorlevel%
````

## File: vf-cut/README.md
````markdown
# vf-cut v4.4.1

Motor standalone de decupagem **Clipe-Primeiro / Silêncio-Primeiro** para
vídeos falados. Detecta fala com gate dual-band, transcreve apenas os clipes,
planeja cortes determinísticos, aplica guardas editoriais e exporta MP4,
Projetos NLE e Recut.

## Instalação em 2 passos

O fluxo oficial é o instalador unificado da raiz
(`instalar_vf_studio.bat`), que instala `vf-core[asr]`, `vf-cut[align]` e
`vf-captions[asr]`, valida os três e configura `TesteRapido/` com todos os
MCPs. Os bats deste pacote são wrappers de compatibilidade.

1. **Instalar o motor (uma única vez):**
   dê duplo clique em `instalar_vf_cut.bat`.
   O script instala/valida `uv`, roda `uv sync --extra align`, verifica
   FFmpeg/ffprobe e executa `vf-cut health`. O health agora prova um forward
   real do CTC e mostra `aligner.probe.ok`/`device_used`; ele **não** pergunta
   pasta de projeto e **não** instala Qwen.

2. **Preparar cada pasta de edição:**
   execute:
   ```bat
   preparar_pasta_vf_cut.bat "C:\Edicao\Meu Video"
   ```
   Sem argumento, o script pede o caminho. Ele registra o MCP apenas em
   `<pasta>\opencode.json`, copia o `AGENTS.md` e preserva configurações
   existentes.

Requisitos: Windows 11 x64 ou Linux, Python >= 3.11, `uv`, FFmpeg/ffprobe no
PATH e internet na primeira execução. O modelo Whisper `large-v3` é baixado no
primeiro `cut_analyze`.

No Windows, o instalador encerra `vf-cut-mcp.exe`, seta `PYTHONUTF8=1` e
`PYTHONIOENCODING=utf-8` e grava essas variáveis no `opencode.json`; o
`setup_local.py` preserva outras configurações existentes.

## Arquitetura real v4.4.1

1. **Gate Recut dual-band** (`clips.py`): RMS + fricativas `2,5–7,5 kHz`,
   snap acústico, proteção de `/s/` final, offset A/V OBS clampado em
   `[-0,5, 0,5] s` e preservação de blocos `non_speech_audio`.
2. **Auto-Glossário** (`asr.py`): com `sample_only=True`, transcreve até
   três fatias reais de ~30 s (`<= 90 s`), devolve `sample_text` e reutiliza
   WAV/RMS. No modo amostra (`sample_only=True`), não grava
   `transcript.json`; a análise completa reutiliza WAV/RMS e `raw_clips.json`.
3. **Whisper `large-v3` + alinhador CTC** (`asr.py`/`aligner.py`):
   transcrição isolada por clipe (`isolate_clips=True`, 1 chamada por clipe,
   pad de `0,25 s`), split de clipe `> 25 s` no vale RMS, resgate de clipes
   subtranscritos, alucinações isoladas (`Tchau`, `Aham`, `Ahem, ahem`,
   `Cof, cof`, `Teste`, `E aí` isolado, créditos), pontuação isolada,
   sussurros e timestamps absolutos. Nos clipes aparados, `aligner.py`
   realinha fonemas com wav2vec2 CTC: monta `Wav2Vec2Processor` com
   `Wav2Vec2FeatureExtractor` + `Wav2Vec2CTCTokenizer` (sem `AutoProcessor`,
   `pyctcdecode` ou `kenlm`), move os inputs para o device real do modelo,
   usa Viterbi vetorizado, separador `|` e acentos nativos PT-BR, cache em
   memória + `aligned_words.json`, fallback único CUDA → CPU e
   `aligner_error` explícito. Em clipes alinhados, o corte de cauda nunca
   recua antes de `lower`; a extensão pós-spike vai até `+60 ms` e para no 1º
   mínimo local.
4. **Planner modular + Gate Triplo** (`planner.py`, `planner_trims.py`,
   `planner_gates.py`, `planner_reports.py` e `planner_build.py`): retakes,
   `short_boundary_echo` com offsets `0..2`, `destructive_drop_warnings`
   fail-closed e `broken_continuity_warnings`. Inversão de take (inclusive via
   `trim_start`) é inviolável; conteúdo editorial único exige `>= 5` palavras
   para confirmação de descarte; eco de 1 palavra após `.!?` é bloqueante.
   Cobertura de descarte usa janelas locais de clipes mantidos
   (`max_adjacent=2` para clipe único e `3` para grupos); `ABORTED` longo é
   inviolável; sujeito antes de pronome anafórico, eco com `, tá?`/`, né?`,
   prefixo exato `2..4` e overlap `14/24` também bloqueiam.
5. **`trim_clips` + `excise_ranges`**: corte no início, fim, ambos ou no
   meio do clipe; validação fail-closed de `expected_start_word`/
   `expected_end_before_word`; `_tail_protected_cut` usa vale físico
   pico-a-pico entre a palavra mantida e a descartada, preserva decaimento
   RMS/HF, adiciona cushion de até `+35 ms` na cauda e `15 ms` no ataque, sem
   invadir a palavra vizinha; fade normal `5 ms` e fade forçado `6 ms` no
   `tight`; padding nunca re-invade a borda aparada. Em fala colada sem vale
   seguro, `suggested_action` inclui `force: True`; preposição suspensa
   (`no...`, `do...`) sugere `trim_end` apenas da última palavra.
6. **Silêncios longos**: gaps `>= 30 s` recebem probe visual
   `static_pause` / `active_visual_broll` fora de `dry_run`.
7. **Verificação read-only** (`verify.py`): `cut_plan(..., verify_audio=True)`
   costura o áudio editado em RAM só em fronteiras de segmento, mede
   silêncios mortos `>= 0,45 s`, roda Whisper sem cortar nada e grava
   `verify_report.json` + `verify_script.md` com problemas ouvidos, emendas e
   o roteiro contínuo para a 2ª passada da LLM. As emendas fatiam o texto em
   48 kHz, sem `[sem texto]` falso. A checagem textual de junção detecta
   ecos/retakes mesmo quando o Whisper deduplica (`junction_echo`/
   `junction_retake`). `plan_signature` detecta plano alterado depois do
   verify; pendências de repetição trazem `numbered_words`, `fuzzy_restart` e
   `discard_range_suggestion` em `source_sec`. A checagem de junção também
   cobre prefixo curto `2..4` e overlap `14/24`. Autocorreção com troca de
   palavra (`autocorrection: true`) é inviolável e não pode ser liberada por
   `confirm_verify_clip_ids`.
8. **Gate de exportação**: `cut_plan` retorna `verify_passed`; a tool pública
   `cut_export` usa `require_verify=True` e bloqueia com `verify_not_run` ou
   `verify_issues_pending` até o verify passar limpo. `confirm_verify_clip_ids`
   é separado de `confirmed_keep_clip_ids`, só deve ser usado em ênfase
   retórica idêntica e nunca em autocorreção; liste no relatório final.
   Guardas adicionais: retake curto, conteúdo único/data exclusiva,
   `excise_ranges`/`discard_ranges` e CTA editorial único.
9. **Exportação** (`render.py` e `nle.py`): preview/final MP4, Resolve,
   Premiere, Kdenlive e Recut com validação de frames, loudness e offsets.
10. **Autonomia**: `AGENTS.md` define um único bloco inicial com
    `tight` + `hard` + `preview` + `recut`; depois disso, zero perguntas até
    o export.

### Planner modular v4.3.0

`planner.py` ficou como orquestrador (<= 650 linhas) e delega para módulos sem
import circular: `planner_trims.py` (cortes acústicos e trims),
`planner_gates.py` (gate triplo, guardas e cobertura), `planner_reports.py`
(auditoria, review script e CSV) e `planner_build.py` (quantização, grupos,
J/L-cut e montagem do `CutPlan`). Todos os símbolos continuam re-exportados
por `vf_cut.planner`.

Ajustes editoriais/acústicos da v4.3.0:

1. Vale CTC ampliado até 300 ms em pausas reais.
2. Eco discursivo de 1 conteúdo + tag não bloqueia `trim_start`.
3. `ABORTED` é removido após `trim_end` que deixa a frase limpa.
4. Split VAD colado em preposição não dispara `trailing_preposition`.
5. Match contíguo de 2 tokens só bloqueia quando está na borda real.
6. Cobertura local por clipes adjacentes + guarda para clipe único com 0% de
   cobertura.
7. `prefer_trim_tail` orienta o corte de cauda em clipes longos com `...`.

### Correções v4.4.0

1. Exports concorrentes usam lock por `work_dir`, blocos atômicos e temporários
   com UUID; o MP4 final não colide no mesmo `output_dir`.
2. `cut_plan(verify_audio=True)` faz auto-merge do plano salvo e preserva
   `discard_ranges` com `reason="range"` no `update_mode="merge"`.
3. Reinício interno fuzzy sem pontuação (`C81`) e
   `discard_range_suggestion` preservam integralmente o 2º take.
4. `verify._junction_text_repetitions` fecha os escapes `C56→C57`,
   `C88→C90` e `C98→C101`.
5. Vale alinhado aceita queda menor que 3 dB e não avança sobre RMS crescente.
6. `planner_gates` blinda `C56`, `C88`, `C90`, `C98`, `C61`, `C89`, `C34`,
   `C69`, `C10`, `C58` e `C120→C124`.

### Instaladores separados v4.4.1

O core e o cut têm instaladores e pastas independentes:

- **vf-core:** `instalar_vf_core.bat` e `preparar_pasta_vf_core.bat`
  instalam/validam o `vf-core` e criam `work/`, `output/`, `vf_core.json` e
  `VF_CORE_GUIDE.md`, sem registrar MCP e sem tocar no `opencode.json` global.
- **vf-cut:** `instalar_vf_cut.bat` e `preparar_pasta_vf_cut.bat` continuam
  responsáveis pelo motor de decupagem, MCP local e projeto de edição.

A ponte entre os dois é feita pelos arquivos `edited_transcript.json` e
`job_state.json` gerados no `cut_plan`/`cut_export`.

**Aplicando o preset v4.4.1:** rode `instalar_vf_cut.bat` e
`preparar_pasta_vf_cut.bat` uma vez; depois rode
`cut_health(work_dir, probe_aligner=True)` e confirme `aligner.probe.ok: true`.
O `opencode.json` deve conter `PYTHONUTF8=1` e `PYTHONIOENCODING=utf-8`.
Use `cut_analyze(..., force=True)` se o extra `align` tiver mudado; nas
próximas execuções o cache do ASR é reutilizado.

## Tools MCP

| Tool | Função |
| --- | --- |
| `cut_health` | FFmpeg, CUDA/NVENC, disco, Silero VAD, `code_mtime` e probe real do alinhador CTC (`aligner.probe.ok`/`device_used`). |
| `cut_analyze` | Detecta clipes e transcreve fala; aceita `sample_only`. |
| `cut_transcript` | Lista clipes com `start_sec`/`end_sec`, flags e palavras. |
| `cut_plan` | Gate Triplo, `excise_ranges`, gaps visuais, `verify_audio`, `verify_passed`, `confirm_verify_clip_ids`, `aligned_clip_ids`, `aligner_error` e `dry_run`. |
| `cut_export` | Preview, final, 3 NLEs e Recut; `require_verify=True` bloqueia gates pendentes. |

O playbook operacional está em `AGENTS.md`.

## CLI

```bash
vf-cut health
vf-cut analyze video.mp4 ./work --language pt --model-size large-v3
vf-cut analyze video.mp4 ./work --sample-only
vf-cut analyze video.mp4 ./work --glossary "Sam Altman" --glossary "Anthropic"
vf-cut plan ./work --dry-run
vf-cut plan ./work --verify-audio
vf-cut plan ./work --discard-clip-id 3
vf-cut plan ./work --update-mode merge --add-discard-clip-id 7
vf-cut plan ./work --confirm-verify-clip-id 12
vf-cut export ./work --output-dir ./exports
```

### Benchmark

```bash
uv run python -m vf_cut.benchmark \
  --video video.mp4 \
  --golden tests/fixtures/golden.json \
  --aggressiveness balanced
```

O comando grava `benchmark_report.json` e `benchmark_report.md`.

## Instalação manual

```bash
uv sync --extra align
uv run vf-cut health
```

O alinhador CTC usa o extra `align` (PyTorch + transformers) e monta o
processor com `Wav2Vec2FeatureExtractor` + `Wav2Vec2CTCTokenizer`; não usa
`pyctcdecode` nem `kenlm`. Há fallback CPU, mas CUDA é recomendado para os
clipes aparados. O backend opcional `crisper_whisper` usa:

```bash
uv sync --extra crisper
```

## Validação

```bash
uv run ruff check src tests
uv run pytest -q
uv run vf-cut health
uv sync --dry-run --extra align --python-platform x86_64-pc-windows-msvc
```
````

## File: .gitignore
````
# Python
__pycache__/
*.py[cod]
.venv/
*.egg-info/
dist/
build/
.pytest_cache/
.ruff_cache/
.mypy_cache/
.coverage
htmlcov/

# vf-cut runtime artifacts
vf-cut/work/
vf-cut/out/
vf-cut/render/
vf-cut/exports/

# generated by instalar_vf_studio.bat
TesteRapido/

# OS / editors
.DS_Store
Thumbs.db
.idea/
.vscode/
````

## File: MIGRATION.md
````markdown
# Migração vf-cut → vf-studio

## Origem

| Item | Valor |
| --- | --- |
| Repositório de origem | [`ticosanjr/vf-cut`](https://github.com/ticosanjr/vf-cut) |
| Commit | [`f02a7e0`](https://github.com/ticosanjr/vf-cut/commit/f02a7e0) |
| Mensagem | `docs: clarify v4.4.1 core extraction layout` |
| Data do commit | 2026-12-08 22:40:47 +0100 |
| Tag de origem | `v4.4.1` |
| Versões | vf-cut **4.4.1** + vf-core **1.0.0** |

## Estratégia

- Repositório Git novo, branch `main`, com **um único commit inicial**.
- Snapshot dos diretórios `vf-core/` e `vf-cut/` no estado de `f02a7e0`,
  sem histórico, tags ou releases anteriores.
- Release inicial do `vf-studio` como `v1.0.0`, reutilizando as notas,
  checksums e assets já validados do vf-cut v4.4.1.
- Nenhuma tag ou release antiga do `vf-cut` (`v1.0.0`…`v4.4.0`) foi
  transportada.

## O que veio

- `vf-core/` completo (código, testes, instaladores, `pyproject.toml`,
  `uv.lock` e README).
- `vf-cut/` completo (código, testes, instaladores, `AGENTS.md`,
  `pyproject.toml`, `uv.lock` e README).
- `.gitignore` do workspace.
- `releases/` com apenas o release atual: notas, `SHA256SUMS-v4.4.1.txt` e
  os seis assets (wheels, source distributions e zips Windows).

## O que não veio

- Histórico Git, tags e releases antigos do `vf-cut`.
- `repomix-vf-cut-*.md` das versões anteriores.
- Artefatos locais ignorados: `.venv/`, `dist/`, `__pycache__/`,
  `.pytest_cache/`, `.ruff_cache/` e saídas de runtime.

## Mapa de versões

| vf-studio | vf-cut | vf-core |
| --- | --- | --- |
| `v1.0.0` | `4.4.1` | `1.0.0` |

Os pacotes mantêm seus próprios nomes e versões (`vf_cut` 4.4.1 e
`vf_core` 1.0.0); `v1.0.0` identifica o snapshot do workspace.

## Verificação

- A árvore de `vf-core/` e `vf-cut/` é idêntica ao commit `f02a7e0` do
  `vf-cut`, desconsiderando artefatos ignorados.
- Os checksums dos assets foram validados com
  `sha256sum -c SHA256SUMS-v4.4.1.txt` antes da publicação.

## Pós-migração

- `releases/repomix-vf-studio-v1.0.0.md` — pacote de contexto Repomix do
  workspace completo (README, MIGRATION, vf-core e vf-cut), gerado após a
  criação do repositório.
````

## File: vf-core/src/vf_core/__init__.py
````python
"""vf-core: shared media, transcript and review primitives."""
⋮----
__version__ = "1.0.0"
⋮----
__all__ = [
````

## File: vf-core/src/vf_core/contracts.py
````python
"""Universal Pydantic contracts and atomic JSON I/O."""
⋮----
T = TypeVar("T", bound=BaseModel)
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
license: str = "unknown"
source_url: str = ""
approved: bool = True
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
⋮----
completed_stages: list[str] = Field(default_factory=list)
skipped_stages: list[str] = Field(default_factory=list)
manifests: dict[str, str] = Field(default_factory=dict)
⋮----
class ReviewItem(BaseModel)
⋮----
kind: Literal["video", "image", "audio", "card"]
local_path: str = Field(min_length=1)
⋮----
spoken_context: str = ""
title: str = ""
note: str = ""
license: str = ""
provider: str = ""
⋮----
target = Path(path)
⋮----
payload = (
temporary = target.with_name(
⋮----
def read_json_model(path: Path, model_cls: type[T]) -> T
⋮----
text = Path(path).read_text(encoding="utf-8-sig")
````

## File: vf-cut/src/vf_cut/mcp_server.py
````python
"""FastMCP server exposing the four vf-cut tools."""
⋮----
Aggressiveness = Literal["relaxed", "balanced", "tight"]
CutMode = Literal["hard", "j_cut", "l_cut"]
ExportTarget = Literal[
⋮----
EXPORT_TARGETS: tuple[ExportTarget, ...] = (
⋮----
mcp = FastMCP("vf-cut", version=__version__)
_PROGRESS_LOCK = threading.Lock()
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
video = Path(video_path).resolve()
⋮----
work = Path(work_dir).resolve()
⋮----
glossary_terms = [term for term in (glossary or []) if term.strip()]
resolved_prompt = initial_prompt.strip()
hotwords_used = build_hotwords(glossary_terms, topic)
prompt_sha256 = hashlib.sha256(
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
transcription = transcribe_clips(
clips_out = transcription.clips
clips_payload = [
speech_count = sum(clip.kind == "speech" for clip in clips_out)
editorial_counts = transcription.editorial_counts
transcript = {
⋮----
analysis_payload = json.loads(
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
page = clips_payload[offset : offset + limit]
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
read_progress = _record_read_state(work, transcript, page_ids)
⋮----
def _validate_trim_word_proofs(trims: Sequence[ClipTrim]) -> None
⋮----
summary = plan.verify_summary
⋮----
confirmed = set(plan.confirm_verify_clip_ids)
pending: list[dict[str, object]] = []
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
blocked = _incomplete_read_payload(work)
⋮----
ranges = (
trim_models = (
add_trim_models = [
⋮----
plan = planner.build_cut_plan(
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
def _load_plan(work: Path) -> CutPlan
⋮----
plan_path = work / "cut_plan.json"
⋮----
def _export_error_payload(target: str, exc: Exception) -> dict[str, object]
⋮----
code = exc.code or "recut_error"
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
source = (
name = _resolve_output_name(
source_dir = Path(source).expanduser().resolve().parent
⋮----
def _resolve_recut_source(plan: CutPlan, work: Path) -> Path | None
⋮----
candidate = Path(raw).expanduser()
⋮----
candidate = work / candidate
⋮----
work_transcript = work / "edited_transcript.json"
result = {
⋮----
kdenlive = next(
kdenlive_path = (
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
base_timeline = nle.build_base_timeline(plan)
work_base = work / "base_timeline.json"
out_base = output / f"{artifact_stem}_base_timeline.json"
⋮----
transcript = read_json_model(work_transcript, EditedTranscript)
transcript = transcript.model_copy(
⋮----
out_transcript = (
⋮----
job = JobState(
job_path = output / f"{artifact_stem}_job_state.json"
⋮----
plan = _load_plan(work)
stem = Path(plan.source_path).stem
⋮----
verify_gate = _verify_gate_payload(plan)
⋮----
selected = list(dict.fromkeys(targets or EXPORT_TARGETS))
unknown = set(selected).difference(EXPORT_TARGETS)
⋮----
outputs: list[dict[str, object]] = []
⋮----
output = Path(output_dir).resolve() if output_dir else work / "exports"
⋮----
def emit(stage: str, current: int, total: int) -> None
⋮----
path = _resolve_output_path(
render_stats: dict[str, object] = {}
render_work = work / "_render" / f"{target}_{stem}"
⋮----
path = render.render_mp4(
info = probe_media(path)
stream = render.probe_stream_info(path)
target_fps = _target_fps(plan, target, preview_fps)
expected_frames = int(
checks = {
⋮----
source_override = _resolve_recut_source(plan, work)
path = _resolve_recut_path(
path = recut.export_recut_project(
validation_payload = recut.validate_recut_file(path)
⋮----
notes: list[str] = []
⋮----
recut_output: dict[str, object] = {
⋮----
kind = "resolve"
⋮----
kind = "premiere"
⋮----
kind = "kdenlive"
⋮----
validation = nle.validate_nle_file(
⋮----
kind,  # type: ignore[arg-type]
⋮----
validation_payload = asdict(validation)
⋮----
bridge = _bridge_export_artifacts(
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
probe: dict[str, object] | None = None
⋮----
probe = aligner.probe_aligner()
⋮----
result: dict[str, object] = {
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
"""Return a compact transcript with 40-clip pages by default."""
effective_overlap = min(overlap, max(0, limit - 1))
⋮----
"""Build cut_plan.json and cut_audit.md from the analyzed transcript."""
⋮----
"""Render MP4s and write/validate Resolve, Premiere, Kdenlive and Recut."""
⋮----
"""Prove that FFmpeg, ffprobe, NVENC and the MCP subprocess path work."""
⋮----
def main(argv: list[str] | None = None) -> int
⋮----
parser = argparse.ArgumentParser(prog="vf-cut-mcp")
⋮----
args = parser.parse_args(argv)
````

## File: vf-cut/src/vf_cut/nle.py
````python
"""NLE interchange writers for Resolve, Premiere and Kdenlive."""
⋮----
NleKind = Literal["resolve", "premiere", "kdenlive"]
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
def _format_fcpxml_time(value: Fraction) -> str
⋮----
def fcpxml_frames(frame: int, fps_num: int, fps_den: int) -> str
⋮----
def fcpxml_samples(sample: int) -> str
⋮----
def _parse_time(value: str | None) -> float
⋮----
text = value.strip()
⋮----
text = text[:-1]
⋮----
def _timebase(plan: CutPlan) -> int
⋮----
def _ntsc(plan: CutPlan) -> str
⋮----
def pathurl(path: str | Path) -> str
⋮----
"""Build an XMEML pathurl, including Windows drive encoding."""
text = str(path).replace("\\", "/")
drive = re.match(r"^([A-Za-z]):/(.*)$", text)
⋮----
encoded = quote("/" + drive.group(2), safe="/")
⋮----
posix = Path(path).resolve().as_posix()
⋮----
posix = "/" + posix
⋮----
def _source_uri(path: str | Path) -> str
⋮----
def _write_xml(root: ET.Element, output: Path, doctype: str | None = None) -> Path
⋮----
header = '<?xml version="1.0" encoding="UTF-8"?>\n'
⋮----
def _segment_video_frames(segment: CutSegment) -> int
⋮----
def _samples_to_frames(sample: int, plan: CutPlan) -> int
⋮----
def _append_rate(parent: ET.Element, plan: CutPlan) -> ET.Element
⋮----
rate = ET.SubElement(parent, "rate")
⋮----
file_element = ET.SubElement(parent, "file", id=file_id)
⋮----
media = ET.SubElement(file_element, "media")
video = ET.SubElement(media, "video")
video_characteristics = ET.SubElement(video, "samplecharacteristics")
⋮----
audio = ET.SubElement(media, "audio")
audio_characteristics = ET.SubElement(audio, "samplecharacteristics")
⋮----
link = ET.SubElement(parent, "link")
⋮----
def write_resolve(plan: CutPlan, output_path: str | Path) -> Path
⋮----
fps_num = plan.media.fps_num
fps_den = plan.media.fps_den
output = Path(output_path)
⋮----
root = ET.Element("fcpxml", version="1.10")
resources = ET.SubElement(root, "resources")
⋮----
asset = ET.SubElement(
⋮----
library = ET.SubElement(root, "library")
event = ET.SubElement(library, "event", name="vf-cut")
project = ET.SubElement(event, "project", name="vf-cut")
sequence = ET.SubElement(
spine = ET.SubElement(sequence, "spine")
⋮----
clip = ET.SubElement(
⋮----
volume = ET.SubElement(clip, "adjust-volume", amount="0dB")
duration = Fraction(
⋮----
fade_out_start = max(
⋮----
def write_premiere(plan: CutPlan, output_path: str | Path) -> Path
⋮----
root = ET.Element("xmeml", version="4")
sequence = ET.SubElement(root, "sequence", id="sequence-1")
⋮----
media = ET.SubElement(sequence, "media")
video = ET.SubElement(media, "video", explodedTracks="true")
video_format = ET.SubElement(video, "format")
video_characteristics = ET.SubElement(video_format, "samplecharacteristics")
⋮----
video_track = ET.SubElement(video, "track")
⋮----
audio = ET.SubElement(media, "audio", explodedTracks="true")
audio_format = ET.SubElement(audio, "format")
audio_characteristics = ET.SubElement(audio_format, "samplecharacteristics")
⋮----
audio_track = ET.SubElement(audio, "track")
⋮----
video_duration = segment.timeline_out_frame - segment.timeline_in_frame
video_clip = ET.SubElement(
⋮----
audio_start = _samples_to_frames(
audio_end = _samples_to_frames(
audio_in = _samples_to_frames(segment.audio_source_in_sample, plan)
audio_out = _samples_to_frames(segment.audio_source_out_sample, plan)
⋮----
audio_end = audio_start + 1
⋮----
audio_out = audio_in + 1
⋮----
audio_clip = ET.SubElement(
⋮----
source_track = ET.SubElement(audio_clip, "sourcetrack")
⋮----
fade_frames = max(
transition = ET.SubElement(audio_track, "transitionitem")
⋮----
effect = ET.SubElement(transition, "effect")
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
clips = root.findall(".//spine/asset-clip")
video_clips = [clip for clip in clips if clip.get("lane") in (None, "0")]
quarantine = [clip for clip in clips if clip.get("lane") == "1"]
audio_clips = len(video_clips)
threshold = 0.0 if expect_audio_offset is True else 1e-4
detected = any(
⋮----
video_items = root.findall(".//video/track/clipitem")
audio_items = root.findall(".//audio/track/clipitem")
threshold = 0 if expect_audio_offset is True else 1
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
⋮----
file_path = Path(path)
⋮----
root = ET.parse(file_path).getroot()
````

## File: README.md
````markdown
# VF Studio

Workspace único das ferramentas de edição VF:

| Componente | Versão | Papel |
| --- | --- | --- |
| [`vf-core`](vf-core/README.md) | 1.0.0 | Primitivas compartilhadas de mídia, contratos de transcrição e revisão |
| [`vf-cut`](vf-cut/README.md) | 4.4.1 | Motor standalone de decupagem com MCP, planner e export NLE/Recut |
| [`vf-captions`](vf-captions/README.md) | 1.0.0 | Legendas karaoke seletivas `.ass`/`.srt` nativas do Kdenlive |

## Origem

Este repositório é um snapshot de
[`ticosanjr/vf-cut`](https://github.com/ticosanjr/vf-cut) no commit
[`f02a7e0`](https://github.com/ticosanjr/vf-cut/commit/f02a7e0)
(`docs: clarify v4.4.1 core extraction layout`), que corresponde a
**vf-cut 4.4.1 + vf-core 1.0.0**.

O histórico Git anterior, as tags e os releases antigos do `vf-cut` **não**
foram transportados. Veja [MIGRATION.md](MIGRATION.md).

## Estrutura

```text
vf-studio/
├── instalar_vf_studio.bat          # instalador único
├── preparar_pasta_vf_studio.bat    # preparador único
├── mcp_registry.json               # pacotes + MCPs disponíveis
├── tools/vf_studio_setup.py        # motor compartilhado
├── TesteRapido/                    # criado pelo instalador
├── vf-core/                        # biblioteca compartilhada
├── vf-cut/                         # motor de decupagem
├── vf-captions/                    # legendas karaoke Kdenlive-first
└── releases/                       # uma pasta por versão, no máximo 3
```

## Instalação

O fluxo oficial é único para todo o workspace. Os `.bat` dentro dos pacotes
são apenas wrappers de compatibilidade.

### Windows

1. Baixe o bundle único `vf-studio-v1.3.0-windows.zip` em
   [`releases/v1.3.0/`](releases/v1.3.0/) e extraia.
2. Execute **`instalar_vf_studio.bat`** uma única vez.
   Ele instala `vf-core[asr]`, `vf-cut[align]` e `vf-captions[asr]`, valida
   FFmpeg/ffprobe e registra todos os MCPs.
3. O instalador cria `TesteRapido/` já com `opencode.json`, guias e todos os
   MCPs para teste imediato.
4. Para outra pasta, execute:
   ```bat
   preparar_pasta_vf_studio.bat "C:\Caminho\Da\Sua\Pasta"
   ```
   Ele registra **todos** os MCPs do `mcp_registry.json` naquela pasta.

### Python wheels

```bash
uv pip install vf_core-1.0.0-py3-none-any.whl
uv pip install vf_cut-4.4.1-py3-none-any.whl
uv pip install vf_captions-1.0.0-py3-none-any.whl
vf-core health
vf-cut health
vf-captions health
```

Consulte [`vf-core/README.md`](vf-core/README.md),
[`vf-cut/README.md`](vf-cut/README.md) e
[`vf-captions/README.md`](vf-captions/README.md) para requisitos, comandos e
fluxo de edição.

## Release

O release atual é [`v1.3.0`](https://github.com/ticosanjr/vf-studio/releases/tag/v1.3.0):
**vf-studio v1.3.0 — instalador único + TesteRapido**, com `vf-core` 1.0.0,
`vf-cut` 4.4.1 e `vf-captions` 1.0.0. Assets e checksums em
[`releases/v1.3.0/`](releases/v1.3.0/); o histórico fica nas pastas por
versão em [`releases/`](releases/).

Cada release exige um repomix novo e mantém no máximo 3 versões em
`releases/`.
````
