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
- Only files matching these patterns are included: */src/**/*.py, tools/*.py, recipes/*.md, channels/*.json, themes/*.json, docs/*.md, mcp_registry.json, */AGENTS.md
- Files matching these patterns are excluded: **/tests/**, releases/**, TesteRapido/**, .venv/**
- Files matching patterns in .gitignore are excluded
- Files matching default ignore patterns are excluded
- Content has been compressed - code blocks are separated by ⋮---- delimiter
- Files are sorted by Git change count (files with more changes are at the bottom)

# User Provided Header
# vf-studio — repomix src-only (codigo-fonte completo, sem testes)

# Directory Structure
````
channels/
  aula_limpa.json
  bernardes_ai.json
  canal_principal.json
  dark_channel.json
  news_rapido.json
  paula_full.json
  paula_simples.json
  tech_demo.json
docs/
  APIS_E_CHAVES.md
  CHANNELS.md
  MIDIA_APROVADA.md
  THEMES.md
recipes/
  aula_limpa.md
  dark_channel.md
  decupar.md
  news_rapido.md
  paula_full.md
  paula_simples.md
  short_dark.md
  short_demo.md
  short_split_broll.md
  short_viral.md
  shorts.md
  tech_demo.md
  teste_completo.md
  youtube.md
themes/
  bernardes_ai.json
  canal_principal.json
tools/
  __init__.py
  configure_apis.py
  fetch_assets.py
  vf_studio_setup.py
vf-audio/
  src/
    vf_audio/
      __init__.py
      cli.py
      cues.py
      dialogue.py
      ducking.py
      mcp_server.py
      models.py
      pipeline.py
      providers.py
      setup_local.py
  AGENTS.md
vf-broll/
  src/
    vf_broll/
      __init__.py
      cli.py
      mcp_server.py
      models.py
      motion.py
      pipeline.py
      providers.py
      setup_local.py
      slot_selector.py
  AGENTS.md
vf-captions/
  src/
    vf_captions/
      __init__.py
      aligner.py
      ass_writer.py
      chunker.py
      cli.py
      mcp_server.py
      models.py
      pipeline.py
      presets.py
      setup_local.py
      smart_selector.py
  AGENTS.md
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
vf-motion/
  src/
    vf_motion/
      __init__.py
      camera_fx.py
      cli.py
      mcp_server.py
      models.py
      pipeline.py
      renderer.py
      setup_local.py
      subject_matte.py
      templates.py
  AGENTS.md
vf-shorts/
  src/
    vf_shorts/
      __init__.py
      cli.py
      face_tracker.py
      hook_selector.py
      mcp_server.py
      models.py
      pipeline.py
      setup_local.py
  AGENTS.md
mcp_registry.json
````

# Files

## File: docs/THEMES.md
````markdown
# Temas de marca (`BrandTheme`)

Os temas são a identidade visual compartilhada do VF Studio,
consumida pelo `vf-motion` (templates HTML) e pelo `vf-captions`
(cor ativa e fonte das legendas). O modelo vive em
`vf_core.themes.BrandTheme` e é imutável (`frozen=True`).

## Presets built-in

| Tema | Acento principal | Cor ativa da legenda | Uso |
| --- | --- | --- | --- |
| `default` | `#38BDF8` | `#FACC15` | Padrão neutro do VF Studio |
| `bernardes_ai` | `#38BDF8` | `#22D3EE` | Técnico escuro (Bernardes AI) |
| `canal_principal` | `#F59E0B` | `#EC4899` | Editorial vibrante do canal |

Listar via CLI/tool: `vf-core themes`.

## Campos do `BrandTheme`

| Campo | Default | Significado |
| --- | --- | --- |
| `name` | — | Identificador do tema |
| `description` | `""` | Texto livre |
| `accent_color` | — (`#RRGGBB`) | Cor principal (gráficos, destaques) |
| `secondary_color` | — (`#RRGGBB`) | Segunda cor de apoio (séries, fatias) |
| `bg_rgba` | `rgba(15, 23, 42, 0.90)` | Fundo translúcido dos cards |
| `border_rgba` | `rgba(148, 163, 184, 0.25)` | Borda translúcida |
| `text_color` | `#F8FAFC` | Texto principal |
| `muted_color` | `#94A3B8` | Texto secundário/kickers |
| `font_family` | `Segoe UI, Arial, sans-serif` | Fonte dos templates HTML |
| `caption_font` | `Montserrat` | Fonte preferencial das legendas |
| `caption_active_hex` | `#FACC15` (`#RRGGBB`) | Cor da palavra ativa na legenda |

## Como um tema é resolvido

`load_brand_theme(name, theme_path=None, search_from=None)` aplica
esta precedência:

1. `theme_path` explícito (arquivo JSON);
2. `<search_from>/brand_theme.json` (tema local do projeto);
3. `<raiz do repositório>/themes/<name>.json`;
4. preset built-in com esse nome.

Nome desconhecido levanta `ValueError("unknown_brand_theme")`;
JSON inválido levanta `ValueError("invalid_brand_theme: …")`.

## Perfis prontos

- `themes/bernardes_ai.json` — perfil `bernardes_ai` completo.
- `themes/canal_principal.json` — perfil `canal_principal` completo.

Copie um deles para a pasta do projeto como `brand_theme.json` para
torná-lo o tema local, ou passe o caminho direto
(`theme_path=".../meu-tema.json"`).

## Uso nas ferramentas

- **Motion**: `motion_apply`/`motion_render_graphic` aceitam
  `theme`/`theme_path`; as variáveis CSS `--vf-accent`,
  `--vf-accent-2`, `--vf-bg`, `--vf-border`, `--vf-text`,
  `--vf-muted` e `--vf-font` são injetadas nos templates. Um
  `accent_color` explícito em `params` tem prioridade sobre o tema.
- **Captions**: `captions_generate` aceita `theme`/`theme_path`;
  a cor ativa vira `hex_to_ass_color(theme.caption_active_hex)`
  (ordem BGR do ASS, ex.: `#38BDF8` → `&H00F8BD38`) e
  `theme.caption_font` lidera a lista de fontes do preset, só
  quando um tema é informado (sem tema, comportamento inalterado).

## Exemplo de tema customizado

```json
{
  "name": "meu_canal",
  "description": "Tema do meu canal",
  "accent_color": "#F59E0B",
  "secondary_color": "#EC4899",
  "caption_active_hex": "#FACC15"
}
```

Campos omitidos usam os defaults do modelo.
````

## File: themes/bernardes_ai.json
````json
{
  "name": "bernardes_ai",
  "description": "Técnico escuro (Bernardes AI)",
  "accent_color": "#38BDF8",
  "secondary_color": "#FACC15",
  "bg_rgba": "rgba(15, 23, 42, 0.90)",
  "border_rgba": "rgba(148, 163, 184, 0.25)",
  "text_color": "#F8FAFC",
  "muted_color": "#94A3B8",
  "font_family": "Segoe UI, Arial, sans-serif",
  "caption_font": "Montserrat",
  "caption_active_hex": "#22D3EE"
}
````

## File: themes/canal_principal.json
````json
{
  "name": "canal_principal",
  "description": "Editorial vibrante do canal principal",
  "accent_color": "#F59E0B",
  "secondary_color": "#38BDF8",
  "bg_rgba": "rgba(15, 23, 42, 0.90)",
  "border_rgba": "rgba(148, 163, 184, 0.25)",
  "text_color": "#F8FAFC",
  "muted_color": "#94A3B8",
  "font_family": "Segoe UI, Arial, sans-serif",
  "caption_font": "Montserrat",
  "caption_active_hex": "#EC4899"
}
````

## File: tools/__init__.py
````python
"""Workspace-level tooling for vf-studio."""
````

## File: vf-core/src/vf_core/approved_media.py
````python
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

## File: vf-core/src/vf_core/mcp_common.py
````python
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
````

## File: vf-core/src/vf_core/themes.py
````python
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
````

## File: vf-core/src/vf_core/video_cache.py
````python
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
index = read_video_cache_index(cache_dir)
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
stem = video.stem or "video"
job = JobState(
job_path = layout.state_dir / f"{stem}_job_state.json"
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

## File: docs/APIS_E_CHAVES.md
````markdown
# APIs e chaves — VF Studio

Guia prático para configurar as chaves gratuitas dos provedores de
mídia. O jeito mais rápido é rodar o assistente:

```bat
configurar_apis.bat
```

Ele mostra as 6 APIs com status mascarado (`[OK abcd...wxyz]` ou
`[VAZIA]`), abre a página de cada API se você quiser, salva a chave
em **`~/.vf-studio/.env`** (persistente entre atualizações e novas
pastas de versão do `vf-studio`; espelha no `.env` local do workspace
se ele já existir) e pode testar a autenticação na hora — **nunca**
imprime o valor completo de nenhuma chave. Pela linha de comando:

```bash
uv run --project <raiz>/vf-core python tools/configure_apis.py --status
uv run --project <raiz>/vf-core python tools/configure_apis.py --set PIXABAY_API_KEY=sua-chave
uv run --project <raiz>/vf-core python tools/configure_apis.py --test pixabay
uv run --project <raiz>/vf-core python tools/configure_apis.py --unset PIXABAY_API_KEY
```

Sem nenhuma chave configurada, tudo continua funcionando com os
provedores keyless (Openverse, Wikimedia, Archive, NASA) e pastas
locais curadas.

## Onde as chaves ficam (`~/.vf-studio/.env`)

- `configurar_apis.bat` (sem `--env-file`) **grava em
  `~/.vf-studio/.env`** e lê workspace + esse arquivo; as chaves
  sobrevivem a novas pastas/versões do bundle.
- Precedência de leitura: variável já definida no ambiente >
  `.env` local do workspace/projeto > `~/.vf-studio/.env` (o local
  vence; chaves ausentes são preenchidas do persistente).
- Com `--env-file <caminho>` explícito, o assistente usa
  **estritamente** esse arquivo (isolado, para testes/scripts),
  sem ler nem gravar o persistente.
- Nunca commite valores reais; o `.env` real está no `.gitignore`.

## Tabela das 6 APIs

| API | Variável | Uso | Licença | Limite grátis | Onde obter |
| --- | --- | --- | --- | --- | --- |
| Pixabay | `PIXABAY_API_KEY` | Fotos + vídeos | Pixabay Content License (sem atribuição) | 100 req/min | https://pixabay.com/api/docs/ |
| Coverr | `COVERR_API_KEY` | Vídeos + música | Coverr (atribuição recomendada) | 50 req/h | https://coverr.co/developers |
| Unsplash | `UNSPLASH_ACCESS_KEY` | Fotos | Unsplash (atribuir ao fotógrafo) | 50 req/h Demo (1.000/h Prod) | https://unsplash.com/developers |
| Pexels | `PEXELS_API_KEY` | Fotos + vídeos | Pexels License (sem atribuição) | 200 req/h | https://www.pexels.com/api/ |
| Freesound | `FREESOUND_API_KEY` | SFX + música | CC0/CC-BY conforme a faixa | Tier gratuito com chave | https://freesound.org/apiv2/apply/ |
| Jamendo | `JAMENDO_CLIENT_ID` | Música instrumental | Jamendo (atribuição quando CC-BY) | Tier gratuito com client_id | https://devportal.jamendo.com/ |

## Passo a passo por API

### Pixabay (`PIXABAY_API_KEY`)

1. Crie a conta em https://pixabay.com
2. Abra https://pixabay.com/api/docs/ e copie sua chave de API
3. Cole no assistente ou no `.env` como `PIXABAY_API_KEY=...`

### Coverr (`COVERR_API_KEY`)

1. Crie a conta em https://coverr.co
2. Abra https://coverr.co/developers e gere sua chave
3. Cole no assistente ou no `.env` como `COVERR_API_KEY=...`

No `vf-broll`, vídeos do Coverr com `is_ai=True` são descartados por
padrão (`allow_ai_generated=False`); na música do `vf-audio`, faixas
vocais são filtradas com `allow_vocals=False` (padrão).

### Unsplash (`UNSPLASH_ACCESS_KEY`)

1. Crie um app em https://unsplash.com/developers
2. Copie a **Access Key** na seção *Keys* do app
3. Cole no assistente ou no `.env` como `UNSPLASH_ACCESS_KEY=...`

O cadastro usa apenas o tier Demo (50 req/h); o download dispara o
tracking oficial `download_location` do Unsplash.

### Pexels (`PEXELS_API_KEY`)

1. A emissão de novas chaves pode estar pausada — se você já possui
   uma chave, ela continua valendo
2. Copie a chave gerada no painel em https://www.pexels.com/api/
3. Cole no assistente ou no `.env` como `PEXELS_API_KEY=...`

### Freesound (`FREESOUND_API_KEY`)

1. Crie a conta em https://freesound.org
2. Solicite a chave da API v2 em https://freesound.org/apiv2/apply/
3. Cole no assistente ou no `.env` como `FREESOUND_API_KEY=...`

Confira a licença de cada som na página de origem: CC0 não exige
crédito; CC-BY exige atribuição (o `CREDITS.md` do
`vf-core validate-project` monta a tabela para você).

### Jamendo (`JAMENDO_CLIENT_ID`)

1. Crie a conta em https://devportal.jamendo.com
2. Registre um aplicativo e copie o **Client Id**
3. Cole no assistente ou no `.env` como `JAMENDO_CLIENT_ID=...`

## Licenças e crédito no YouTube monetizado

- **CC0 / Public Domain / PDM**: uso livre, sem atribuição obrigatória.
- **CC-BY (e BY-SA)**: atribuição obrigatória — por isso as buscas só
  as aceitam com `allow_attribution=True`, e o `CREDITS.md` gerado na
  validação final lista criador, licença/versão e fonte de cada asset.
  Cole essa tabela na descrição do vídeo.
- **NC/ND**: rejeitadas automaticamente pelos provedores.
- **Unsplash**: atribuir ao fotógrafo (`user.name` + link da foto) é a
  prática recomendada pela licença; o bot do `vf-broll` já preenche
  criador e fonte no catálogo.
- **Coverr**: vídeos/músicas podem pedir atribuição conforme a página
  do item; o catálogo guarda criador e URL de origem para o crédito.
- Em caso de dúvida sobre um item específico, siga a licença da
  **página de origem** do asset (guardada em `source_url`).

## Exemplo pronto de `.env`

Copie `.env.example` para `.env` na raiz do workspace (ou rode o
`configurar_apis.bat`, que grava no persistente
`~/.vf-studio/.env`) e preencha só o que tiver:

```ini
# Pixabay — fotos e vídeos (100 req/min grátis)
PIXABAY_API_KEY=

# Coverr — vídeos e música (50 req/h grátis)
COVERR_API_KEY=

# Unsplash — fotos (50 req/h Demo)
UNSPLASH_ACCESS_KEY=

# Pexels — fotos e vídeos (se já possuir chave)
PEXELS_API_KEY=

# Freesound — SFX e música CC0/CC-BY
FREESOUND_API_KEY=

# Jamendo — música instrumental (client_id)
JAMENDO_CLIENT_ID=
```

O `.env` real está no `.gitignore` — nunca commite valores reais.
````

## File: tools/fetch_assets.py
````python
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
````

## File: vf-broll/src/vf_broll/motion.py
````python
"""Deterministic Ken Burns keyframes for the MLT qtblend filter."""
⋮----
"""Return qtblend ``rect`` keyframes covering the whole canvas."""
⋮----
scaled_width = int(round(canvas_width * zoom_factor))
scaled_height = int(round(canvas_height * zoom_factor))
dx = scaled_width - canvas_width
dy = scaled_height - canvas_height
end_offset = max(1, duration_frames - 1)
center_x = -dx // 2
center_y = -dy // 2
⋮----
tilt_scale = max(float(zoom_factor), 1.12)
tilt_w = int(round(canvas_width * tilt_scale))
tilt_h = int(round(canvas_height * tilt_scale))
tilt_dx = tilt_w - canvas_width
tilt_dy = tilt_h - canvas_height
tilt_x = -tilt_dx // 2
⋮----
start_scale = 1.04
end_scale = min(float(zoom_factor) + 0.04, 1.18)
start_w = int(round(canvas_width * start_scale))
start_h = int(round(canvas_height * start_scale))
end_w = int(round(canvas_width * end_scale))
end_h = int(round(canvas_height * end_scale))
⋮----
safe_fps = max(1, int(fps))
frame_enter = min(
⋮----
start = keyframe(
⋮----
entered = keyframe(
frames = [start, entered]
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

## File: vf-core/src/vf_core/timeline_occupancy.py
````python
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
````

## File: vf-cut/src/vf_cut/__init__.py
````python
"""vf-cut: standalone AI rough-cut engine."""
⋮----
__version__ = "5.0.0"
````

## File: vf-cut/AGENTS.md
````markdown
# vf-cut v5.0.0 — Kdenlive-first, cache compartilhado e gate blindado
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
````

## File: channels/aula_limpa.json
````json
{
  "name": "aula_limpa",
  "description": "Aula Limpa — aulas diretas só com voz, sem distração visual",
  "theme": "bernardes_ai",
  "caption_preset": "editorial_gold",
  "caption_size": "media",
  "caption_position": "bottom",
  "caption_mode": "smart",
  "voice_polish": "broadcast",
  "ducking_mode": "tight_adaptive",
  "music_min_duration_sec": 60.0,
  "broll_min_duration_sec": 2.5,
  "broll_max_duration_sec": 5.5,
  "speaker_x_hint": null,
  "local_music_dir": "",
  "local_sfx_dir": "",
  "local_broll_dir": "",
  "default_glossary": [
    "IA",
    "OpenAI",
    "Anthropic",
    "Claude",
    "ChatGPT",
    "Gemini",
    "DeepSeek",
    "n8n",
    "MCP",
    "GitHub",
    "API",
    "LLM"
  ],
  "smart_captions_per_min": 1.5,
  "smart_captions_window_sec": 60.0,
  "captions_allow_over_broll": false,
  "camera_fx_enabled": true,
  "camera_fx_mode": "semantic",
  "camera_fx_styles": [],
  "broll_coverage_mode": "off",
  "broll_slots_per_45s": 2,
  "motion_graphics_enabled": true,
  "music_enabled": false,
  "sfx_enabled": false,
  "hide_v1": false
}
````

## File: channels/bernardes_ai.json
````json
{
  "name": "bernardes_ai",
  "description": "Bernardes AI — tecnologia e manutenção com acabamento de canal",
  "theme": "bernardes_ai",
  "caption_preset": "editorial_gold",
  "caption_mode": "smart",
  "voice_polish": "broadcast",
  "ducking_mode": "tight_adaptive",
  "music_min_duration_sec": 60.0,
  "broll_min_duration_sec": 2.5,
  "broll_max_duration_sec": 5.5,
  "speaker_x_hint": null,
  "local_music_dir": "",
  "local_sfx_dir": "",
  "local_broll_dir": "",
  "default_glossary": [
    "IA",
    "OpenAI",
    "Anthropic",
    "Claude",
    "ChatGPT",
    "Gemini",
    "DeepSeek",
    "n8n",
    "MCP",
    "GitHub",
    "API",
    "LLM"
  ],
  "caption_size": "pequena",
  "caption_position": "bottom"
}
````

## File: channels/canal_principal.json
````json
{
  "name": "canal_principal",
  "description": "Canal principal — vídeos longos de YouTube",
  "theme": "canal_principal",
  "caption_preset": "opus_punch",
  "caption_mode": "smart",
  "voice_polish": "clean",
  "ducking_mode": "tight_adaptive",
  "music_min_duration_sec": 60.0,
  "broll_min_duration_sec": 2.5,
  "broll_max_duration_sec": 5.5,
  "speaker_x_hint": null,
  "local_music_dir": "",
  "local_sfx_dir": "",
  "local_broll_dir": "",
  "default_glossary": [
    "Bernardes AI",
    "IA",
    "OpenAI",
    "Anthropic",
    "Claude",
    "ChatGPT",
    "Gemini",
    "DeepSeek",
    "n8n",
    "MCP",
    "GitHub",
    "API",
    "LLM"
  ],
  "caption_size": "pequena",
  "caption_position": "bottom"
}
````

## File: channels/dark_channel.json
````json
{
  "name": "dark_channel",
  "description": "Dark Channel — narração sem apresentador, B-roll em tela cheia",
  "theme": "bernardes_ai",
  "caption_preset": "editorial_gold",
  "caption_size": "grande",
  "caption_position": "lower_third",
  "caption_mode": "smart",
  "voice_polish": "broadcast",
  "ducking_mode": "tight_adaptive",
  "music_min_duration_sec": 60.0,
  "broll_min_duration_sec": 4.0,
  "broll_max_duration_sec": 8.0,
  "speaker_x_hint": null,
  "local_music_dir": "",
  "local_sfx_dir": "",
  "local_broll_dir": "",
  "default_glossary": [
    "IA",
    "OpenAI",
    "Anthropic",
    "Claude",
    "ChatGPT",
    "Gemini",
    "DeepSeek",
    "n8n",
    "MCP",
    "GitHub",
    "API",
    "LLM"
  ],
  "smart_captions_per_min": 4.0,
  "smart_captions_window_sec": 45.0,
  "captions_allow_over_broll": true,
  "camera_fx_enabled": false,
  "camera_fx_mode": "semantic",
  "camera_fx_styles": [],
  "broll_coverage_mode": "full_cover",
  "broll_slots_per_45s": 2,
  "motion_graphics_enabled": false,
  "music_enabled": true,
  "sfx_enabled": true,
  "hide_v1": true
}
````

## File: channels/news_rapido.json
````json
{
  "name": "news_rapido",
  "description": "News Rápido — notícias curtas em ritmo acelerado",
  "theme": "canal_principal",
  "caption_preset": "opus_punch",
  "caption_size": "grande",
  "caption_position": "bottom",
  "caption_mode": "smart",
  "voice_polish": "clean",
  "ducking_mode": "tight_adaptive",
  "music_min_duration_sec": 60.0,
  "broll_min_duration_sec": 2.5,
  "broll_max_duration_sec": 5.5,
  "speaker_x_hint": null,
  "local_music_dir": "",
  "local_sfx_dir": "",
  "local_broll_dir": "",
  "default_glossary": [
    "IA",
    "OpenAI",
    "Anthropic",
    "Claude",
    "ChatGPT",
    "Gemini",
    "DeepSeek",
    "n8n",
    "MCP",
    "GitHub",
    "API",
    "LLM"
  ],
  "smart_captions_per_min": 3.5,
  "smart_captions_window_sec": 60.0,
  "captions_allow_over_broll": true,
  "camera_fx_enabled": true,
  "camera_fx_mode": "hybrid",
  "camera_fx_styles": [
    "zoom_in",
    "zoom_out",
    "drop_in",
    "drop_out",
    "drop_in_slow_zoom_out",
    "slow_zoom_in_drop_out"
  ],
  "broll_coverage_mode": "sparse",
  "broll_slots_per_45s": 2,
  "motion_graphics_enabled": true,
  "music_enabled": true,
  "sfx_enabled": true,
  "hide_v1": false
}
````

## File: channels/paula_full.json
````json
{
  "name": "paula_full",
  "description": "Paula Full — vídeos completos com B-roll denso, música e legendas frequentes",
  "theme": "canal_principal",
  "caption_preset": "opus_punch",
  "caption_size": "media",
  "caption_position": "bottom",
  "caption_mode": "smart",
  "voice_polish": "clean",
  "ducking_mode": "tight_adaptive",
  "music_min_duration_sec": 60.0,
  "broll_min_duration_sec": 4.0,
  "broll_max_duration_sec": 8.0,
  "speaker_x_hint": null,
  "local_music_dir": "",
  "local_sfx_dir": "",
  "local_broll_dir": "",
  "default_glossary": [
    "IA",
    "OpenAI",
    "Anthropic",
    "Claude",
    "ChatGPT",
    "Gemini",
    "DeepSeek",
    "n8n",
    "MCP",
    "GitHub",
    "API",
    "LLM"
  ],
  "smart_captions_per_min": 4.0,
  "smart_captions_window_sec": 60.0,
  "captions_allow_over_broll": true,
  "camera_fx_enabled": true,
  "camera_fx_mode": "hybrid",
  "camera_fx_styles": [
    "zoom_in",
    "zoom_out",
    "drop_in",
    "drop_out",
    "drop_in_slow_zoom_out",
    "slow_zoom_in_drop_out"
  ],
  "broll_coverage_mode": "dense",
  "broll_slots_per_45s": 3,
  "motion_graphics_enabled": false,
  "music_enabled": true,
  "sfx_enabled": true,
  "hide_v1": false
}
````

## File: channels/paula_simples.json
````json
{
  "name": "paula_simples",
  "description": "Paula Simples — vídeos limpos só com voz e legendas contidas",
  "theme": "canal_principal",
  "caption_preset": "opus_punch",
  "caption_size": "media",
  "caption_position": "bottom",
  "caption_mode": "smart",
  "voice_polish": "clean",
  "ducking_mode": "tight_adaptive",
  "music_min_duration_sec": 60.0,
  "broll_min_duration_sec": 2.5,
  "broll_max_duration_sec": 5.5,
  "speaker_x_hint": null,
  "local_music_dir": "",
  "local_sfx_dir": "",
  "local_broll_dir": "",
  "default_glossary": [
    "IA",
    "OpenAI",
    "Anthropic",
    "Claude",
    "ChatGPT",
    "Gemini",
    "DeepSeek",
    "n8n",
    "MCP",
    "GitHub",
    "API",
    "LLM"
  ],
  "smart_captions_per_min": 2.5,
  "smart_captions_window_sec": 60.0,
  "captions_allow_over_broll": false,
  "camera_fx_enabled": true,
  "camera_fx_mode": "hybrid",
  "camera_fx_styles": [
    "zoom_in",
    "zoom_out",
    "drop_in",
    "drop_out",
    "drop_in_slow_zoom_out",
    "slow_zoom_in_drop_out"
  ],
  "broll_coverage_mode": "off",
  "broll_slots_per_45s": 2,
  "motion_graphics_enabled": false,
  "music_enabled": false,
  "sfx_enabled": false,
  "hide_v1": false
}
````

## File: channels/tech_demo.json
````json
{
  "name": "tech_demo",
  "description": "Tech Demo — demonstrações técnicas com gráficos de tela",
  "theme": "bernardes_ai",
  "caption_preset": "editorial_gold",
  "caption_size": "media",
  "caption_position": "bottom",
  "caption_mode": "smart",
  "voice_polish": "broadcast",
  "ducking_mode": "tight_adaptive",
  "music_min_duration_sec": 60.0,
  "broll_min_duration_sec": 2.5,
  "broll_max_duration_sec": 5.5,
  "speaker_x_hint": null,
  "local_music_dir": "",
  "local_sfx_dir": "",
  "local_broll_dir": "",
  "default_glossary": [
    "IA",
    "OpenAI",
    "Anthropic",
    "Claude",
    "ChatGPT",
    "Gemini",
    "DeepSeek",
    "n8n",
    "MCP",
    "GitHub",
    "API",
    "LLM"
  ],
  "smart_captions_per_min": 2.5,
  "smart_captions_window_sec": 60.0,
  "captions_allow_over_broll": false,
  "camera_fx_enabled": true,
  "camera_fx_mode": "semantic",
  "camera_fx_styles": [],
  "broll_coverage_mode": "sparse",
  "broll_slots_per_45s": 2,
  "motion_graphics_enabled": true,
  "music_enabled": true,
  "sfx_enabled": true,
  "hide_v1": false
}
````

## File: docs/MIDIA_APROVADA.md
````markdown
# Mídia aprovada local (`~/.vf-studio/approved/`)

Bibliotecas locais curadas pelo editor: mídia já revisada que os
`vf-broll` e `vf-audio` preferem (ou usam exclusivamente) em vez de
baixar da internet a cada projeto.

## Estrutura e resolução

```text
~/.vf-studio/approved/
├── sfx/      # efeitos curtos (.wav/.mp3/.ogg/.flac/.m4a/.opus)
├── music/    # trilhas (.wav/.mp3/.ogg/.flac/.m4a/.opus)
└── broll/    # vídeos (.mp4/.mkv/.webm/.mov) e imagens (.png/.jpg/.jpeg/.webp)
```

A pasta de cada kind é resolvida nesta precedência
(`vf_core.approved_media.resolve_approved_dir`):

1. `approved_dir` explícito (parâmetro das buscas/MCPs);
2. `$VF_STUDIO_APPROVED_DIR/<kind>` (variável de ambiente);
3. `<pasta do projeto>/approved/<kind>` (se existir);
4. `~/.vf-studio/approved/<kind>` (default persistente por usuário).

No `vf-broll`, o perfil do canal pode apontar uma pasta própria via
`ChannelProfile.local_broll_dir` (alta precedência sobre o default).

A listagem é determinística (ordenada) e ignora arquivos ocultos,
restos `.tmp` e arquivos de 0 byte.

## `source_mode` e regras default

Toda busca aceita `source_mode`:

- `"auto"` (default): usa os aprovados e só vai à rede quando
  necessário — com regras diferentes por pacote (abaixo);
- `"approved_only"`: somente a pasta local, zero HTTP (pasta vazia
  devolve `[]` + warning `approved_*_dir_empty`);
- `"online_only"`: ignora a pasta local por completo.

### `vf-audio` (SFX e música) — estrito

Pasta de aprovados **não-vazia ⇒ somente aprovados** (zero HTTP,
inclusive sem leitura do cache de busca online), ranqueados por
match de nome/subpasta com a query, `provider="approved"`,
`license="local_curated"`. Vazia ⇒ busca online normal. SFX online
de 3,5–12 s entram como candidatos adiados (`needs_peak_trim`): só
são baixados se faltarem candidatos curtos e são cortados na janela
do pico ao aplicar.

### `vf-broll` — aprovados primeiro, completa online

Todos os aprovados da pasta entram como candidatos (completando o
lote); no modo `auto`, o que faltar para atingir o `limit` é
completado online. Cada candidato carrega `provider`/`query` que
sobrevivem até os guias Kdenlive (`B-roll [provider] "query"`).

## Operação

- Coloque arquivos já revisados nas pastas acima (subpastas são
  bem-vindas e contam no match por nome).
- Nada é baixado implicitamente para essas pastas: downloads novos
  continuam indo para os pools compartilhados de cada pacote.
- Estruture as pastas e baixe o modelo do matte (opt-in, nunca
  automático) com `baixar_assets.bat` na raiz do bundle ou
  `uv run --project vf-core python tools/fetch_assets.py`:
  `--init-approved` cria as três pastas com `LEIA-ME.txt`,
  `--status` mostra contagens + cache do `u2net_human_seg.onnx` e
  `--fetch-matte` baixa o modelo explicitamente. Sem argumentos,
  o `baixar_assets.bat` cria as pastas e já abre a pasta de
  aprovados no Explorer (`--no-open` suprime a abertura).
````

## File: recipes/aula_limpa.md
````markdown
# Aula Limpa — `/aula-limpa`

Aula direta sobre a filmagem: cortes suaves, voz broadcast,
legendas esparsas e capítulos prontos para publicar.

Reuso global (antes de decupar): rode `vf-core cache-status <video>`
(ou `cut_reuse_or_status`) — havendo decupagem verificada no
`_vf_cache/` do vídeo, clone direto via `vf-core clone-base-job`
(**zero re-execução de Whisper**; um Whisper só por vídeo entre
todos os projetos); só rode o `vf-cut` completo sem cache ou
para ajuste pedido na decupagem.

## Ativação

Digite `/aula-limpa` ou peça *"monta a aula limpa a partir do
vídeo na pasta raiz"*.

## Fluxo

1. **Decupagem (`vf-cut`)**: `channel_profile="aula_limpa"`,
   `aggressiveness="relaxed"`, `align_scope="all_kept"`;
   `vf-core script` para o roteiro limpo.
2. **Áudio (`vf-audio`)**: somente voz `broadcast` normalizada a
   `-16 LUFS` — o perfil desliga música e SFX
   (`music_enabled=False`, `sfx_enabled=False`); não busque cama
   nem efeitos.
3. **Motion (`vf-motion`)**: `camera_fx` semântico na V1 (`motion_apply(..., background=True)` + polling `motion_status`; só
   ênfases reais) + `lower_third`/`bullet_checklist` nos tópicos,
   ancorados por frase.
4. **Legendas (`vf-captions`)**: `smart` a 1–2/min, zero piscar,
   `caption_size="media"`, `caption_position="bottom"`.
5. **Validação (`vf-core`)**: `validate-project --summary`,
   `qa-sheet`, `youtube-pack` (capítulos no `YOUTUBE_UPLOAD.md`)
   e `dashboard`.

## Entrega

Mostre o `.kdenlive` final e o `YOUTUBE_UPLOAD.md` com capítulos;
render só sob pedido explícito.

## Organização final

Rode `vf-core organize-output <pasta-do-projeto>`: a raiz mantém
apenas `.kdenlive` (e `.mp4` opt-in) finais — todo o restante
vive em `_dados/`. Inspecione visualmente o `qa_contact_sheet.png` (confirme
enquadramento, B-roll, gráficos e legibilidade das legendas) antes do relatório.
````

## File: recipes/dark_channel.md
````markdown
# DarkChannel — `/dark-channel`

Formato faceless: a filmagem principal nunca aparece (`hide_v1`) e
B-roll cobre 100% da timeline. Aceita `.mp4` **ou áudio puro**
(`.wav`, `.mp3`, `.m4a`, `.flac`, `.ogg`) na pasta raiz — áudio puro
vira canvas preto no `vf-cut`, sem gerar MP4.

Reuso global (antes de decupar): rode `vf-core cache-status <video>`
(ou `cut_reuse_or_status`) — havendo decupagem verificada no
`_vf_cache/` do vídeo, clone direto via `vf-core clone-base-job`
(**zero re-execução de Whisper**; um Whisper só por vídeo entre
todos os projetos); só rode o `vf-cut` completo sem cache ou
para ajuste pedido na decupagem.

## Ativação

Digite `/dark-channel` ou peça *"monta o vídeo DarkChannel a
partir do arquivo na pasta raiz"*.

## Fluxo

1. **Decupagem (`vf-cut`)**: `channel_profile="dark_channel"`
   (`hide_v1=True` gravado no `JobState`), `align_scope="all_kept"`;
   `cut_locate_phrase` para trims e `vf-core script` para leitura.
2. **B-roll (`vf-broll`)**: modo `full_cover` — blocos contínuos de
   4–8 s de `0.0` até o fim (gap 0, `transition="cut"` entre
   blocos, sem flash preto), misto vídeo+imagem trocando a cada
   bloco, `source_mode="auto"`, queries visuais de 2–4 palavras;
   confira o `broll_candidates.html` e exija
   `dark_channel_black_gaps == 0` e
   `dark_channel_coverage_pct >= 99.0` na validação.
3. **Áudio (`vf-audio`)**: voz `broadcast` normalizada, música
   ducked contínua e SFX sutis nas trocas de B-roll.
4. **Legendas (`vf-captions`)**: `smart` a 3 por 45 s
   (`smart_captions_per_min=4.0`, janela 45 s), `editorial_gold`,
   `allow_over_broll=True` e zero piscar; `caption_size="grande"`,
   `caption_position="lower_third"`.
5. **Validação (`vf-core`)**: `validate-project --summary`,
   `qa-sheet` e `dashboard` (a V1 fica vazia de propósito: fundo
   preto sob o B-roll, com a A1 decupada intacta).

## Entrega

Mostre o `.kdenlive` final único e confirme que nenhuma filmagem
principal aparece; pergunte pelo render opt-in só no fim.

## Organização final

Rode `vf-core organize-output <pasta-do-projeto>`: a raiz mantém
apenas `.kdenlive` (e `.mp4` opt-in) finais — todo o restante
vive em `_dados/`. Inspecione visualmente o `qa_contact_sheet.png` (confirme
zero frames pretos e B-roll 100% preenchido) antes do relatório.
````

## File: recipes/news_rapido.md
````markdown
# News Rápido — `/news-rapido`

Vídeo de notícias ágil: cortes secos, câmera híbrida constante,
identidade de notícia e legendas frequentes.

Reuso global (antes de decupar): rode `vf-core cache-status <video>`
(ou `cut_reuse_or_status`) — havendo decupagem verificada no
`_vf_cache/` do vídeo, clone direto via `vf-core clone-base-job`
(**zero re-execução de Whisper**; um Whisper só por vídeo entre
todos os projetos); só rode o `vf-cut` completo sem cache ou
para ajuste pedido na decupagem.

## Ativação

Digite `/news-rapido` ou peça *"monta o vídeo de notícias rápido
a partir do vídeo na pasta raiz"*.

## Fluxo

1. **Decupagem (`vf-cut`)**: `channel_profile="news_rapido"`,
   `align_scope="all_kept"`; `vf-core script` para o roteiro e
   `cut_locate_phrase` para cortes exatos. Depois do export,
   `vf-core scene-map <job_state>` uma vez.
2. **B-roll (`vf-broll`)**: modo `sparse`, 1–2 slots a cada 45 s
   nas viradas de tema, `source_mode="auto"`, queries visuais de
   2–4 palavras (confira o `broll_candidates.html`).
3. **Motion (`vf-motion`)**: os 6 `camera_fx` em modo `hybrid` (`motion_apply(..., background=True)` + polling `motion_status`)
   (`zoom_in`, `zoom_out`, `drop_in`, `drop_out`,
   `drop_in_slow_zoom_out`, `slow_zoom_in_drop_out`) + cards de
   identidade (`lower_third`, `quote_card`, `kpi_counter`).
4. **Áudio (`vf-audio`)**: voz normalizada, cama curta ducked e
   SFX de transição nas viradas.
5. **Legendas (`vf-captions`)**: `smart` a 3–4/min,
   `allow_over_broll=True`, zero piscar; `caption_size="grande"`,
   `caption_position="bottom"`.
6. **Validação (`vf-core`)**: `validate-project --summary`,
   `qa-sheet` e `dashboard`.

## Entrega

Mostre o `.kdenlive` final único e o relatório de validação;
render opt-in só se pedirem.

## Organização final

Rode `vf-core organize-output <pasta-do-projeto>`: a raiz mantém
apenas `.kdenlive` (e `.mp4` opt-in) finais — todo o restante
vive em `_dados/`. Inspecione visualmente o `qa_contact_sheet.png` (confirme
enquadramento, B-roll, gráficos e legibilidade das legendas) antes do relatório.
````

## File: recipes/paula_full.md
````markdown
# Paula Full — `/paula-full`

Vídeo longo completo com presença, B-roll denso, câmera híbrida,
música/SFX sutis e legendas frequentes, em um único `.kdenlive`,
sem MP4 automático.

Reuso global (antes de decupar): rode `vf-core cache-status <video>`
(ou `cut_reuse_or_status`) — havendo decupagem verificada no
`_vf_cache/` do vídeo, clone direto via `vf-core clone-base-job`
(**zero re-execução de Whisper**; um Whisper só por vídeo entre
todos os projetos); só rode o `vf-cut` completo sem cache ou
para ajuste pedido na decupagem.

## Ativação

Digite `/paula-full` ou peça *"monta o vídeo completo no formato
Paula Full a partir do vídeo na pasta raiz"*.

## Fluxo

1. **Decupagem (`vf-cut`)**: `channel_profile="paula_full"` uma
   única vez; `align_scope="all_kept"` no plano final,
   `cut_locate_phrase` para trims e `vf-core script` para o
   roteiro limpo. Após o export, rode
   `vf-core scene-map <job_state>` uma vez.
2. **B-roll (`vf-broll`)**: modo `dense` do perfil — 2–3 slots de
   4–8 s a cada 45 s, misto vídeo+imagem, `source_mode="auto"`,
   queries visuais de 2–4 palavras em inglês sem termos genéricos
   (confira o `broll_candidates.html`); posicione por frase com
   `anchor_phrase` quando ajudar.
3. **Motion (`vf-motion`)**: somente os 6 `camera_fx` na `V1` em
   `mode="hybrid"` (gatilhos semânticos + cadência nos trechos
   livres); zero cards HTML.
4. **Áudio (`vf-audio`)**: voz `clean` normalizada, cama ducked
   (`tight_adaptive`) e SFX sutis nas mudanças de tela.
5. **Legendas (`vf-captions`)**: `smart` a 4/min, com
   `allow_over_broll=True` do perfil e zero piscar;
   `caption_size="media"`, `caption_position="bottom"`.
6. **Validação (`vf-core`)**: `validate-project --summary`,
   `qa-sheet`, `extract-thumbnails` (antes do dashboard) e
   `dashboard`.

## Entrega

Mostre o `.kdenlive` final, `final_validation_report.json`,
`CREDITS.md` e as thumbnails; pergunte pelo render opt-in só no fim.

## Organização final

Rode `vf-core organize-output <pasta-do-projeto>`: a raiz mantém
apenas `.kdenlive` (e `.mp4` opt-in) finais — todo o restante
vive em `_dados/`. Inspecione visualmente o `qa_contact_sheet.png` (confirme
enquadramento, B-roll, gráficos e legibilidade das legendas) antes do relatório.
````

## File: recipes/paula_simples.md
````markdown
# Paula Simples — `/paula-simples`

Vídeo longo limpo, só voz e presença: decupagem enxuta, câmera com
movimento híbrido e legendas smart contidas, em um único
`.kdenlive`, sem MP4 automático.

Reuso global (antes de decupar): rode `vf-core cache-status <video>`
(ou `cut_reuse_or_status`) — havendo decupagem verificada no
`_vf_cache/` do vídeo, clone direto via `vf-core clone-base-job`
(**zero re-execução de Whisper**; um Whisper só por vídeo entre
todos os projetos); só rode o `vf-cut` completo sem cache ou
para ajuste pedido na decupagem.

## Ativação

Digite `/paula-simples` ou peça *"monta o vídeo no formato Paula
Simples a partir do vídeo na pasta raiz"*.

## Fluxo

1. **Decupagem (`vf-cut`)**: `channel_profile="paula_simples"` no
   `cut_analyze`/`cut_export`, `aggressiveness="tight"` e
   `align_scope="all_kept"` no `cut_plan` final; use
   `cut_locate_phrase` para trims cirúrgicos e
   `vf-core script <job_state>` para ler o roteiro limpo sem
   despejar o transcript inteiro no contexto.
2. **Áudio (`vf-audio`)**: só voz tratada — `audio_apply` com
   `normalize_dialogue=True` (`-16 LUFS`, polimento `clean`);
   o perfil desliga música e SFX (`music_enabled=False`,
   `sfx_enabled=False`), então não busque cama nem efeitos.
3. **Motion (`vf-motion`)**: somente `camera_fx` na `V1` em modo
   `hybrid` com os 6 estilos do perfil (`zoom_in`, `zoom_out`,
   `drop_in`, `drop_out`, `drop_in_slow_zoom_out`,
   `slow_zoom_in_drop_out`) via `motion_suggest_camera_fx` +
   `motion_apply`; zero cards HTML (`motion_graphics_enabled=False`).
4. **Legendas (`vf-captions`)**: `caption_mode="smart"` com a
   densidade do perfil (2,5/min), `preset="opus_punch"`, zero
   piscar (transições contínuas sem fade) e sem legenda sobre
   B-roll (`captions_allow_over_broll=False`); `caption_size="media"`
   e `caption_position="bottom"` (default do perfil).
5. **Validação (`vf-core`)**: `validate-project --summary`
   (confira `ok`, `attributions_complete` e `editorial_checks`),
   `qa-sheet`, `dashboard` e `clean-cache`.

## Entrega

Mostre o `.kdenlive` final único, os caminhos de
`final_validation_report.json`/`CREDITS.md` e só então pergunte se
quer o render opt-in via `motion_render`.

## Organização final

Rode `vf-core organize-output <pasta-do-projeto>`: a raiz mantém
apenas `.kdenlive` (e `.mp4` opt-in) finais — todo o restante
vive em `_dados/`. Inspecione visualmente o `qa_contact_sheet.png` (confirme
enquadramento, B-roll, gráficos e legibilidade das legendas) antes do relatório.
````

## File: recipes/short_dark.md
````markdown
# Short Dark — `/short-dark`

Short faceless: nenhuma filmagem principal em tela — B-roll
vertical cobre 100% do Short sobre a narração decupada.

Reuso global (antes de decupar): rode `vf-core cache-status <video>`
(ou `cut_reuse_or_status`) — havendo decupagem verificada no
`_vf_cache/` do vídeo, clone direto via `vf-core clone-base-job`
(**zero re-execução de Whisper**; um Whisper só por vídeo entre
todos os projetos); só rode o `vf-cut` completo sem cache ou
para ajuste pedido na decupagem.

## Ativação

Digite `/short-dark` ou peça *"corta um short dark faceless do
vídeo ou do job DarkChannel"*.

## Fluxo

1. **Ganchos**: `shorts_suggest_hooks(max_hooks=5)` sobre o job
   (aceita job DarkChannel com `hide_v1=True`).
2. **B-roll (`vf-broll`)**: selecione mídias de 3–5 s para
   cobrir 100% do Short (queries visuais de 2–4 palavras;
   confira o `broll_candidates.html`).
3. **Short (`vf-shorts`)**:
   `shorts_create(layout="faceless_broll",
   bottom_media_paths=[...])` — V1 sem clips, V2 1080×1920 em
   `cover` trocando a cada 3–5 s, A1 preservada.
4. **Áudio (`vf-audio`)**: música ducked contínua + SFX nas
   trocas de B-roll.
5. **Legendas (`vf-captions`)**: `mode="full"` em `lower_third`,
   zero piscar, reuso CTC propagado pelo Short;
   `caption_size="grande"`, `caption_position="lower_third"`, com
   vários B-rolls distintos (sem loop excessivo).

## Entrega

Mostre o `short_XX.kdenlive` (V1 vazia de propósito), a contact
sheet e o `SHORTS_UPLOAD.md`.

## Organização final

Rode `vf-core organize-output <pasta-do-projeto>`: a raiz mantém
apenas `.kdenlive` (e `.mp4` opt-in) finais — todo o restante
vive em `_dados/`. Inspecione visualmente o `_dados/relatorios/qa_contact_sheet.png` (confirme B-roll 100% preenchido e zero frames pretos).
````

## File: recipes/short_demo.md
````markdown
# Short Demo — `/short-demo`

Short técnico com apresentador em cima e tela embaixo, cards de
código/prompt e legendas na faixa segura.

Reuso global (antes de decupar): rode `vf-core cache-status <video>`
(ou `cut_reuse_or_status`) — havendo decupagem verificada no
`_vf_cache/` do vídeo, clone direto via `vf-core clone-base-job`
(**zero re-execução de Whisper**; um Whisper só por vídeo entre
todos os projetos); só rode o `vf-cut` completo sem cache ou
para ajuste pedido na decupagem.

## Ativação

Digite `/short-demo` ou peça *"corta um short de demo técnica do
vídeo na pasta raiz"*.

## Fluxo

1. **Ganchos**: `shorts_suggest_hooks(max_hooks=5)`; escolha um
   trecho que mostre tela/código.
2. **Short (`vf-shorts`)**:
   `shorts_create(layout="screen_speaker_split")` com
   `generate_qa_sheet=True` (a V2 espelha cada segmento decupado).
3. **Motion (`vf-motion`)**: 1–2 cards técnicos (`prompt_card` ou
   `terminal_command`) ancorados por frase via
   `motion_locate_phrase`.
4. **Áudio (`vf-audio`)**: voz `broadcast` + música baixa ducked.
5. **Legendas (`vf-captions`)**: `mode="full"` em `lower_third` (faixa segura), zero piscar, reuso CTC do Short;
   `caption_size="media"`, `caption_position="lower_third"`.

## Entrega

Mostre o `short_XX.kdenlive`, a contact sheet e o
`SHORTS_UPLOAD.md`; render só sob pedido.

## Organização final

Rode `vf-core organize-output <pasta-do-projeto>`: a raiz mantém
apenas `.kdenlive` (e `.mp4` opt-in) finais — todo o restante
vive em `_dados/`. Inspecione visualmente o `_dados/relatorios/qa_contact_sheet.png` (confirme apresentador centralizado sem duplo-crop).
````

## File: recipes/short_split_broll.md
````markdown
# Short Split B-roll — `/short-split-broll`

Short dividido: apresentador em cima e B-roll rotativo embaixo,
trocando a cada 4–6 segundos durante todo o Short.

Reuso global (antes de decupar): rode `vf-core cache-status <video>`
(ou `cut_reuse_or_status`) — havendo decupagem verificada no
`_vf_cache/` do vídeo, clone direto via `vf-core clone-base-job`
(**zero re-execução de Whisper**; um Whisper só por vídeo entre
todos os projetos); só rode o `vf-cut` completo sem cache ou
para ajuste pedido na decupagem.

## Ativação

Digite `/short-split-broll` ou peça *"corta um short split com
B-rolls do vídeo na pasta raiz"*.

## Fluxo

1. **Ganchos**: `shorts_suggest_hooks(max_hooks=5)`.
2. **B-roll (`vf-broll`)**: selecione 4–8 mídias verticais (ou
   cortáveis em `cover`) coerentes com o tema e confira o
   `broll_candidates.html`; queries visuais de 2–4 palavras.
3. **Short (`vf-shorts`)**:
   `shorts_create(layout="split_screen",
   bottom_media_paths=[...])` — a metade inferior roda as mídias
   em sequência a cada 4–6 s cobrindo o Short inteiro.
4. **Áudio (`vf-audio`)**: música ducked + SFX sutis nas trocas
   de B-roll.
5. **Legendas (`vf-captions`)**: `mode="full"` respeitando a
   divisória (split), zero piscar; `caption_size="grande"`,
   `caption_position="lower_third"`, com vários B-rolls distintos
   em `bottom_media_paths` (sem loop excessivo).

## Entrega

Mostre o `short_XX.kdenlive`, a contact sheet e o
`SHORTS_UPLOAD.md`; pergunte pelo render opt-in no fim.

## Organização final

Rode `vf-core organize-output <pasta-do-projeto>`: a raiz mantém
apenas `.kdenlive` (e `.mp4` opt-in) finais — todo o restante
vive em `_dados/`. Inspecione visualmente o `_dados/relatorios/qa_contact_sheet.png` (confirme apresentador centralizado sem duplo-crop).
````

## File: recipes/tech_demo.md
````markdown
# Tech Demo — `/tech-demo`

Vídeo técnico com gráficos de código/terminal e câmera semântica:
denso em informação visual, sem tapar gravações de tela.

Reuso global (antes de decupar): rode `vf-core cache-status <video>`
(ou `cut_reuse_or_status`) — havendo decupagem verificada no
`_vf_cache/` do vídeo, clone direto via `vf-core clone-base-job`
(**zero re-execução de Whisper**; um Whisper só por vídeo entre
todos os projetos); só rode o `vf-cut` completo sem cache ou
para ajuste pedido na decupagem.

## Ativação

Digite `/tech-demo` ou peça *"monta a demo técnica a partir do
vídeo na pasta raiz"*.

## Fluxo

1. **Decupagem (`vf-cut`)**: `channel_profile="tech_demo"`,
   `align_scope="all_kept"`; `vf-core script` para o roteiro e
   `cut_locate_phrase` para cortes exatos. Depois do export,
   `vf-core scene-map <job_state>` uma vez.
2. **B-roll (`vf-broll`)**: modo `sparse` com
   `avoid_screen_recording=True` (nunca cobre a tela do demo),
   `source_mode="auto"` e queries visuais específicas.
3. **Motion (`vf-motion`)**: 4–6 gráficos técnicos
   (`code_block`, `terminal_command`, `architecture_flow`,
   `prompt_card`) ancorados por frase (`anchor_text` via
   `motion_locate_phrase`) + `camera_fx` semântico na V1; `motion_apply(..., background=True)` + polling `motion_status`.
4. **Áudio (`vf-audio`)**: voz `broadcast`, cama ducked e SFX
   sutis nos gráficos.
5. **Legendas (`vf-captions`)**: `smart` a 2–3/min, zero piscar,
   `caption_size="media"`, `caption_position="bottom"`.
6. **Validação (`vf-core`)**: `validate-project --summary`,
   `qa-sheet`, `extract-thumbnails` e `dashboard`.

## Entrega

Mostre o `.kdenlive` final, as thumbnails e o relatório de
validação; render só se o usuário pedir.

## Organização final

Rode `vf-core organize-output <pasta-do-projeto>`: a raiz mantém
apenas `.kdenlive` (e `.mp4` opt-in) finais — todo o restante
vive em `_dados/`. Inspecione visualmente o `qa_contact_sheet.png` (confirme
enquadramento, B-roll, gráficos e legibilidade das legendas) antes do relatório.
````

## File: vf-audio/src/vf_audio/setup_local.py
````python
"""Register vf-audio in a local OpenCode workspace, never globally."""
⋮----
__all__ = [
⋮----
_SERVER_NAME = "vf-audio"
_GUIDE_FILENAME = "VF_AUDIO_GUIDE.md"
⋮----
def _global_config_dirs() -> list[Path]
⋮----
def _project_root() -> Path | None
⋮----
def _mcp_command() -> list[str]
⋮----
def _guide_source() -> Path
⋮----
"""Register the vf-audio MCP server in ``target_dir/opencode.json``."""
⋮----
def main(argv: list[str] | None = None) -> int
````

## File: vf-broll/src/vf_broll/setup_local.py
````python
"""Register vf-broll in a local OpenCode workspace, never globally."""
⋮----
__all__ = [
⋮----
_SERVER_NAME = "vf-broll"
_GUIDE_FILENAME = "VF_BROLL_GUIDE.md"
⋮----
def _global_config_dirs() -> list[Path]
⋮----
def _project_root() -> Path | None
⋮----
def _mcp_command() -> list[str]
⋮----
def _guide_source() -> Path
⋮----
"""Register the vf-broll MCP server in ``target_dir/opencode.json``."""
⋮----
def main(argv: list[str] | None = None) -> int
````

## File: vf-captions/src/vf_captions/setup_local.py
````python
"""Register vf-captions in a local OpenCode workspace, never globally."""
⋮----
__all__ = [
⋮----
_SERVER_NAME = "vf-captions"
_GUIDE_FILENAME = "VF_CAPTIONS_GUIDE.md"
⋮----
def _global_config_dirs() -> list[Path]
⋮----
def _project_root() -> Path | None
⋮----
def _mcp_command() -> list[str]
⋮----
def _guide_source() -> Path
⋮----
"""Register the vf-captions MCP server in ``target_dir/opencode.json``."""
⋮----
def main(argv: list[str] | None = None) -> int
````

## File: vf-core/src/vf_core/scene_map.py
````python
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
````

## File: vf-cut/src/vf_cut/setup_local.py
````python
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
````

## File: vf-motion/src/vf_motion/setup_local.py
````python
"""Register vf-motion in a local OpenCode workspace, never globally."""
⋮----
__all__ = [
⋮----
_SERVER_NAME = "vf-motion"
_GUIDE_FILENAME = "VF_MOTION_GUIDE.md"
⋮----
def _global_config_dirs() -> list[Path]
⋮----
def _project_root() -> Path | None
⋮----
def _mcp_command() -> list[str]
⋮----
def _guide_source() -> Path
⋮----
"""Register the vf-motion MCP server in ``target_dir/opencode.json``."""
⋮----
def main(argv: list[str] | None = None) -> int
````

## File: vf-shorts/src/vf_shorts/setup_local.py
````python
"""Register vf-shorts in a local OpenCode workspace, never globally."""
⋮----
__all__ = [
⋮----
_SERVER_NAME = "vf-shorts"
_GUIDE_FILENAME = "VF_SHORTS_GUIDE.md"
⋮----
def _global_config_dirs() -> list[Path]
⋮----
def _project_root() -> Path | None
⋮----
def _mcp_command() -> list[str]
⋮----
def _guide_source() -> Path
⋮----
"""Register the vf-shorts MCP server in ``target_dir/opencode.json``."""
⋮----
def main(argv: list[str] | None = None) -> int
````

## File: recipes/short_viral.md
````markdown
# Short Viral — `/short-viral`

Short 9:16 de apresentador em tela cheia, com câmera ativa,
B-rolls rápidos e legendas cheias sem piscar.

Reuso global (antes de decupar): rode `vf-core cache-status <video>`
(ou `cut_reuse_or_status`) — havendo decupagem verificada no
`_vf_cache/` do vídeo, clone direto via `vf-core clone-base-job`
(**zero re-execução de Whisper**; um Whisper só por vídeo entre
todos os projetos); só rode o `vf-cut` completo sem cache ou
para ajuste pedido na decupagem.

## Ativação

Digite `/short-viral` ou peça *"corta um short viral do vídeo na
pasta raiz"*.

## Fluxo

1. **Ganchos**: `shorts_suggest_hooks(max_hooks=5)` e escolha o
   melhor gancho completo (sem terminar em conector suspenso).
2. **Short (`vf-shorts`)**: `shorts_create(layout="full_face")`
   com `generate_qa_sheet=True`; o tracking reutiliza o
   `scene_map.json` quando o job o trouxer.
3. **Motion (`vf-motion`)**: `camera_fx` a cada 6–8 s nos
   trechos de ênfase do Short (confirme as frases com
   `motion_locate_phrase`).
4. **B-roll (`vf-broll`)**: 2–3 inserções rápidas de 2–3 s
   posicionadas por `anchor_phrase`, sem tapar o rosto.
5. **Áudio (`vf-audio`)**: música ducked + SFX sutis nas trocas.
6. **Legendas (`vf-captions`)**: `mode="full"`, preset
   `opus_punch`, zero piscar, reaproveitando o CTC embutido;
   `caption_size="grande"`, `caption_position="lower_third"`.

## Entrega

Mostre o `short_XX.kdenlive`, o `qa_contact_sheet.png` e o
`SHORTS_UPLOAD.md`; render opt-in via `shorts_render` só se pedirem.

## Organização final

Rode `vf-core organize-output <pasta-do-projeto>`: a raiz mantém
apenas `.kdenlive` (e `.mp4` opt-in) finais — todo o restante
vive em `_dados/`. Inspecione visualmente o `_dados/relatorios/qa_contact_sheet.png` (apresentador
centralizado nos Shorts) antes do relatório.
````

## File: tools/configure_apis.py
````python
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
````

## File: vf-cut/src/vf_cut/nle.py
````python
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
````

## File: recipes/decupar.md
````markdown
# Decupar — `/decupar`

Receita enxuta de decupagem (somente `vf-cut`), em modo `2b` Kdenlive-first
e sem MP4 automático.

Reuso global (antes de decupar): rode `vf-core cache-status <video>`
(ou `cut_reuse_or_status`) — havendo decupagem verificada no
`_vf_cache/` do vídeo, clone direto via `vf-core clone-base-job`
(**zero re-execução de Whisper**; um Whisper só por vídeo entre
todos os projetos); só rode o `vf-cut` completo sem cache ou
para ajuste pedido na decupagem.

Depois do export, gere o roteiro com `vf-core script <job_state>`.

## Ativação

Digite `/decupar` ou peça *"decupa o vídeo na pasta raiz"*.

## Fluxo

1. Localize o vídeo na pasta raiz (se houver mais de um, pergunte qual —
   única pergunta desta receita) e crie `decupar_out/`.
2. `cut_health` → `cut_analyze` (auto-glossário `sample_only=True` se o
   usuário não passou glossário — já devolve `post_glossary_candidates`;
   **no máximo 2 passadas de ASR**) → `cut_transcript` (ler 100%) →
   `cut_plan(..., auto_apply_safe_actions=True)` (resolver gates +
   `verify_audio=True` até
   `verify_passed == true`; com `align_scope="all_kept"` no plano
   final; `update_mode="replace"` para lista
   completa, `"merge"` apenas com `add_*` / `verify_audio=True`) →
   `cut_export(targets=["kdenlive"], output_dir="decupar_out")`.
   Passe `channel_profile` 1 vez no analyze/export (herdado via
   `JobState`) e use `cut_locate_phrase` para trims cirúrgicos.
3. Confira `*_job_state.json`, `*_base_timeline.json`,
   `*_edited_transcript.json` e `0` `.mp4` gerados. Opcionalmente,
   rode `vf-core scene-map <job_state>` 1 vez para alimentar as
   etapas seguintes com o mapa de cena.

## Entrega

Mostre o `job_state_path`, os caminhos dos arquivos da Etapa 2 e pergunte
somente no final se o usuário quer render opt-in via `cut_export`/render
do MCP. As etapas seguintes (`/youtube`, `/shorts`, `/teste-completo`)
continuam a partir deste job.

## Organização final

Rode `vf-core organize-output <pasta-do-projeto>`: a raiz mantém
apenas `.kdenlive` (e `.mp4` opt-in) finais — todo o restante
vive em `_dados/`. Inspecione visualmente o `_dados/relatorios/qa_contact_sheet.png`
antes do relatório. Para o cache compartilhado, `vf-cut reuse-or-status <video>`
e `vf-core cache-status <video>` mostram o reuso sem rodar Whisper de novo;
rode `vf-core cache-prune <dir-do-cache>` para expirar entradas
antigas/excedentes do `_vf_cache/`.
````

## File: vf-core/src/vf_core/progress.py
````python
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
````

## File: vf-cut/src/vf_cut/cli.py
````python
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
````

## File: vf-cut/src/vf_cut/planner.py
````python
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
````

## File: docs/CHANNELS.md
````markdown
# Perfis de canal (`ChannelProfile`)

Um `ChannelProfile` reúne os defaults editoriais de um canal:
tema visual, preset/modo de legendas, polimento de voz, ducking,
durações mínimas de música/B-roll, hint de posição do apresentador,
pastas locais de mídia e glossário padrão.

## Uso

```python
from vf_core import load_channel_profile

profile = load_channel_profile("bernardes_ai")
# profile.theme -> "bernardes_ai"
# profile.caption_preset -> "editorial_gold"
# profile.voice_polish -> "broadcast"
```

```bash
uv run vf-core profiles   # lista os perfis embutidos
```

## Precedência de carregamento

`load_channel_profile(name, profile_path=None, search_from=None)`:

1. `profile_path` explícito;
2. `<search_from>/channel_profile.json` (perfil do projeto);
3. `<raiz>/channels/<name>.json` (desta pasta);
4. preset embutido (`default`, `bernardes_ai`, `canal_principal`,
   `paula_simples`, `paula_full`, `dark_channel`, `tech_demo`,
   `news_rapido`, `aula_limpa`).

Nome desconhecido levanta `ValueError("unknown_channel_profile")`.
`broll_min_duration_sec > broll_max_duration_sec` levanta
`ValueError("invalid_broll_duration_bounds")`.

## Campos

| Campo | Default | Significado |
| --- | --- | --- |
| `theme` | `"default"` | `BrandTheme` do canal |
| `caption_preset` | `"yt_bold_karaoke"` | preset base de legendas |
| `caption_mode` | `"smart"` | modo de legendas |
| `caption_size` | `"pequena"` | tamanho da legenda (`pequena`/`media`/`grande`) |
| `caption_position` | `"bottom"` | posição vertical (`bottom`/`lower_third`/`center`) |
| `voice_polish` | `"clean"` | `"off"`, `"clean"` ou `"broadcast"` |
| `ducking_mode` | `"tight_adaptive"` | `"standard"` ou `"tight_adaptive"` |
| `music_min_duration_sec` | `60.0` | duração mínima preferida da cama |
| `broll_min/max_duration_sec` | `2.5` / `5.5` | pacing do B-roll |
| `speaker_x_hint` | `None` | posição inicial do apresentador (Shorts) |
| `local_music_dir` / `local_sfx_dir` | `""` | pastas locais curadas |
| `local_broll_dir` | `""` | pasta local de B-roll aprovado do canal |
| `smart_captions_per_min` / `_window_sec` | `None` / `60.0` | densidade smart de legendas |
| `captions_allow_over_broll` | `False` | legendas podem ficar sobre o B-roll |
| `camera_fx_enabled` / `_mode` / `_styles` | `True` / `"semantic"` / `[]` | câmera V1 do canal |
| `broll_coverage_mode` / `broll_slots_per_45s` | `"sparse"` / `2` | cobertura e ritmo do B-roll |
| `motion_graphics_enabled` | `True` | cards HTML de motion |
| `music_enabled` / `sfx_enabled` | `True` | cama musical e SFX |
| `hide_v1` | `False` | oculta a filmagem principal (DarkChannel) |
| `default_glossary` | `[]` | glossário padrão do `vf-cut` |

## Perfis prontos

- `channels/bernardes_ai.json` — tema `bernardes_ai`, preset
  `editorial_gold`, voz `broadcast`.
- `channels/canal_principal.json` — tema `canal_principal`,
  preset `opus_punch`, voz `clean`, glossário inicial.
- `channels/paula_simples.json` — voz limpa, sem música/SFX,
  câmera híbrida e legendas contidas.
- `channels/paula_full.json` — B-roll denso, câmera híbrida,
  música/SFX e legendas frequentes sobre B-roll.
- `channels/dark_channel.json` — `hide_v1`, B-roll `full_cover`,
  sem câmera/gráficos, legendas a cada 45 s.
- `channels/tech_demo.json` — gráficos técnicos e câmera semântica.
- `channels/news_rapido.json` — ritmo rápido, câmera híbrida e
  cards de identidade.
- `channels/aula_limpa.json` — só voz `broadcast`, sem música/SFX.

Os JSONs são espelhos dos presets embutidos em
`vf_core.profiles` (paridade verificada por teste) e podem ser
copiados para `channel_profile.json` na pasta do projeto.

## Herança via `JobState` (barramento)

Passe `channel_profile` uma única vez (`cut_analyze`/`cut_export`);
ele é gravado em `JobState.channel_profile` e herdado pelos MCPs
seguintes sem repetição: `vf-broll` (durações de slot e
`local_broll_dir`), `vf-audio` (`voice_polish`/`ducking_mode`),
`vf-motion` (tema), `vf-captions` (preset/tema e
`caption_size`/`caption_position` quando não informados) e
`vf-shorts` (`speaker_x_hint`). Valor
explícito na chamada sempre vence o perfil; job antigo sem o
campo mantém os defaults. Após revisão de B-roll,
`broll_apply_review(..., refresh_downstream=True)` recalcula
áudio/legendas via `vf_core.refresh_downstream_stages`
(`vf-core refresh-downstream <job_state>`), sem imports entre
pacotes irmãos.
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
````

## File: vf-core/src/vf_core/env.py
````python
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
````

## File: vf-core/src/vf_core/profiles.py
````python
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
````

## File: vf-shorts/src/vf_shorts/hook_selector.py
````python
"""Deterministic viral-hook window suggestion for Shorts."""
⋮----
_NUMBER_RE = re.compile(r"\d")
⋮----
_UPPER_RE = re.compile(r"\b[A-Z]{2,}\b")
_EDITORIAL_TERMS = {
_SCREEN_TERMS = {
_CTA_PATTERNS = (
_CTA_PENALTY = 2.5
⋮----
_DANGLING_END_TOKENS = frozenset(
⋮----
_PREPOSITIONAL_STARTERS = frozenset(
_CONTINUATION_STARTERS = frozenset(
⋮----
def _fold_token(token: str) -> str
⋮----
def _is_prepositional_fragment(text: str) -> bool
⋮----
tokens = [tok for tok in map(_fold_token, text.split()) if tok]
⋮----
def _starts_with_continuation(text: str) -> bool
⋮----
tokens = text.split()
⋮----
def _ends_with_dangling_token(text: str) -> bool
⋮----
def _sentence_text(sentence: EditedSentence) -> str
⋮----
score = 1.0
signals: list[str] = []
⋮----
tokens = {
⋮----
screen = bool(tokens.intersection(_SCREEN_TERMS))
⋮----
folded_text = fold_text(text).casefold()
⋮----
"""Suggest non-overlapping viral hook windows of whole sentences."""
⋮----
duration = float(transcript.edited_duration_sec)
effective_min = float(min_duration_sec)
⋮----
effective_min = min(
sentences = sorted(
⋮----
kept = list(sentences)
⋮----
text = " ".join(_sentence_text(item) for item in kept)
⋮----
candidates: list[ShortHookCandidate] = []
seen: set[tuple[float, float]] = set()
⋮----
group: list[EditedSentence] = []
⋮----
candidate_duration = (
⋮----
start_sec = float(group[0].edited_start_sec)
end_sec = float(group[-1].edited_end_sec)
⋮----
text = " ".join(_sentence_text(item) for item in group)
⋮----
key = (start_sec, end_sec)
⋮----
ranked = sorted(
⋮----
# Separation is only enforced on long videos; short ones cannot
# spare the timeline. Fall back to plain non-overlap only when
# spaced candidates cannot fill ``max_hooks``.
effective_separation = (
selected: list[ShortHookCandidate] = []
⋮----
selected_ids = {id(item) for item in selected}
````

## File: mcp_registry.json
````json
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
````

## File: vf-audio/src/vf_audio/dialogue.py
````python
"""Dialogue loudness measurement for mode 2b without rendering video."""
⋮----
def _skipped_result() -> dict[str, Any]
⋮----
list_path = work_dir / "concat.txt"
lines = [
⋮----
"""Extract up to 16 A1 clips (with internal silences) in one spawn."""
inputs: list[str] = [ffmpeg, "-y", "-i", str(source)]
segments: list[tuple[int, float | None, float]] = []
cursor_frame = batch[0].timeline_in_frame
gap_input = 1
⋮----
gap_frames = clip.timeline_in_frame - cursor_frame
⋮----
gap_sec = gap_frames * fps_den / fps_num
silence_path = work_dir / f"batchgap{gap_position}.wav"
⋮----
start_sec = clip.source_in_frame * fps_den / fps_num
end_sec = start_sec + clip.duration_frames * fps_den / fps_num
⋮----
cursor_frame = clip.timeline_in_frame + clip.duration_frames
graph_parts: list[str] = []
⋮----
command = [
⋮----
"""Extract up to 16 (start, duration) slices in one ffmpeg spawn."""
⋮----
"""Measure A1 dialogue loudness and return a safe clamped gain."""
audio_track = next(
⋮----
source = Path(base_timeline.source_video).expanduser()
⋮----
source = (Path.cwd() / source).resolve()
⋮----
probe = probe_media(source)
⋮----
profile = base_timeline.profile
segments: list[tuple[float, float]] = []
remaining = float(max_sample_sec)
⋮----
take_frames = min(
take_sec = take_frames * profile.fps_den / profile.fps_num
start_sec = (
⋮----
ffmpeg = find_ffmpeg()
⋮----
work_dir = Path(raw_dir)
parts: list[Path] = []
⋮----
group = segments[group_start : group_start + 16]
part = work_dir / f"group{group_start // 16}.wav"
⋮----
combined = _concat_segments(
⋮----
raw_gain = target_lufs - measured_lufs
peak_headroom = true_peak_cap_dbtp - true_peak_dbtp
applied_gain_db = round(
⋮----
def _write_silence(dest: Path, *, duration_sec: float) -> None
⋮----
total_samples = max(0, int(round(duration_sec * 48000)))
chunk_seconds = 1.0
chunk = b"\x00\x00" * int(48000 * chunk_seconds * 2)
⋮----
remaining = total_samples
⋮----
take = min(remaining, 48000)
frames_to_write = chunk if take == 48000 else b"\x00\x00" * take * 2
⋮----
"""Stitch the full A1 audio in frame sync and normalize it.

    Every A1 clip is extracted (audio only, stereo 48 kHz) at its exact
    source position, gaps become exact silence, the parts are
    concatenated and normalized with the two-pass loudnorm to
    ``target_lufs`` / ``true_peak_dbtp`` written atomically to dest.
    """
⋮----
source_probe = probe_media(source)
⋮----
clips = sorted(
expected_frames = max(
expected_duration = (
dest = Path(dest_wav_path).expanduser()
⋮----
dest = dest.with_suffix(".wav")
⋮----
_cache_path: Path | None = None
⋮----
_fingerprint = compute_video_fingerprint(source)
_timeline_key = hashlib.sha256(
_cache_path = audio_cache_path(
except Exception:  # noqa: BLE001 - cache is best-effort
_cache_path = None
⋮----
_cached_probe = probe_media(_cache_path)
⋮----
_cached_probe = None
⋮----
_sidecar = _cache_path.with_suffix(".json")
_measured: float | None = None
_measured_tp: float | None = None
⋮----
_meta = json.loads(
_measured = _meta.get("measured_lufs")
_measured_tp = _meta.get("true_peak_dbtp")
⋮----
_measured = None
⋮----
_final_probe = probe_media(dest)
⋮----
total_timeout = (
deadline = time.monotonic() + total_timeout
progress = TaskProgress(
⋮----
def _remaining() -> float
⋮----
remaining = deadline - time.monotonic()
⋮----
temporary = dest.with_name(
⋮----
cursor_frame = 0
batch_start = 0
⋮----
batch = clips[batch_start : batch_start + 16]
gap_frames = batch[0].timeline_in_frame - cursor_frame
⋮----
silence = work_dir / f"silence{batch_start}.wav"
⋮----
clip = batch[0]
part = work_dir / f"part{batch_start}.wav"
⋮----
part = _extract_batch(
⋮----
cursor_frame = (
⋮----
stitched = _concat_segments(
⋮----
polish_graphs = {
polish_graph = ""
⋮----
polish_graph = polish_graphs[voice_polish]
# Fused polish+loudnorm via the shared core implementation:
# the polish graph runs inside both loudnorm passes as
# pre_filter (no intermediate polished.wav round-trip and
# no manual loudnorm stderr JSON parsing here).
⋮----
probe = probe_media(temporary)
⋮----
final_probe = probe_media(dest)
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
outline_ass_color: str = Field(
back_ass_color: str = Field(
active_scale_pct: int = Field(default=108, ge=100, le=120)
animate_pop: bool = True
description: str = ""
font_fallbacks: tuple[str, ...] = ()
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
portrait = orientation == "9:16"
⋮----
max_lines = 1
outline = min(float(outline), 6.0)
active_scale = 100
⋮----
active_scale = min(int(active_scale), 106)
⋮----
ELEGANT_PRESETS: dict[
⋮----
CAPTION_SIZE_SCALES: dict[CaptionSize, float] = {
⋮----
"""Scale a preset for a caption size and vertical position.

    ``pequena``/``bottom`` returns the preset untouched (name
    included, 100% compatible); other combinations scale font,
    outline and line budgets proportionally and suffix the ASS
    style name deterministically as ``{name}_{size}_{position}``.
    """
⋮----
portrait = preset.orientation == "9:16"
update: dict[str, object] = {
⋮----
"""Recolor the active word and prefer the theme caption font."""
fallbacks = [theme.caption_font] + [
⋮----
orientation: Literal["16:9", "9:16"] = (
⋮----
preset_name = (
elegant = ELEGANT_PRESETS.get(preset_name)
⋮----
presets: list[CaptionStylePreset] = []
⋮----
_FONT_ALIASES = {
⋮----
def _font_roots() -> list[Path]
⋮----
home = Path.home()
⋮----
@lru_cache(maxsize=1)
def _installed_font_keys() -> frozenset[str]
⋮----
keys: set[str] = set()
⋮----
def _font_available(name: str, installed: Collection[str]) -> bool
⋮----
key = name.casefold().replace(" ", "").replace("-", "")
aliases = _FONT_ALIASES.get(key, (key,))
⋮----
installed = _installed_font_keys()
⋮----
def preset_fonts_status() -> dict[str, bool]
⋮----
names = {
````

## File: vf-motion/src/vf_motion/subject_matte.py
````python
"""Presenter foreground alpha extraction for text-behind effects."""
⋮----
_MODEL_FILENAME = "u2net_human_seg.onnx"
⋮----
def _model_cache_path() -> Path
⋮----
env_home = os.environ.get("U2NET_HOME")
⋮----
SegmentFrameFn = Callable[[np.ndarray], Any]
⋮----
def _rembg_available() -> bool
⋮----
extra_paths = [
⋮----
def matte_model_cached() -> bool
⋮----
"""True when the u2net_human_seg weights are already on disk."""
⋮----
def _create_session() -> Any
⋮----
executor = ThreadPoolExecutor(max_workers=1)
⋮----
session = executor.submit(_create_session).result(
⋮----
def segment(frame_rgb: np.ndarray) -> np.ndarray
⋮----
result = rembg.remove(
⋮----
def _result_to_alpha(result: Any) -> np.ndarray
⋮----
array = np.asarray(image.convert("RGBA"))
⋮----
array = np.asarray(result.convert("RGBA"))
⋮----
array = np.asarray(result)
⋮----
seg_height = max(
⋮----
original_shape = (rgb.shape[0], rgb.shape[1])
⋮----
alpha = np.asarray(
⋮----
alpha_image = Image.fromarray(alpha).filter(
alpha = np.asarray(alpha_image)
⋮----
def _write_worker_status(status_path: Path, payload: dict[str, Any]) -> None
⋮----
"""Estimate the face vertical band ``(top, bottom)`` fractions.

    Samples a few frames in ``[start_sec, end_sec]``; uses Haar
    faces when OpenCV is installed, otherwise a skin-tone row
    heuristic over ffmpeg-extracted frames. Returns ``(0.0, 0.0)``
    when no face/skin band is found (caller falls back safely).
    """
source = Path(video_path).expanduser()
⋮----
sample_times = [
⋮----
cv2 = None  # type: ignore[assignment]
⋮----
cascade = cv2.CascadeClassifier(
capture = cv2.VideoCapture(str(source))
top_frac = 1.0
bottom_frac = 0.0
found = False
⋮----
height = frame.shape[0]
gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
faces = cascade.detectMultiScale(
⋮----
top_frac = min(top_frac, float(y) / height)
bottom_frac = max(
found = True
⋮----
except Exception:  # noqa: BLE001 - detection is best-effort
⋮----
# Fallback: skin-tone row density over extracted frames.
⋮----
except Exception:  # noqa: BLE001
⋮----
frames_dir = Path(raw)
⋮----
frame_path = frames_dir / f"f{idx}.png"
⋮----
except Exception:  # noqa: BLE001 - best-effort sampling
⋮----
ycbcr = np.asarray(
⋮----
cb = ycbcr[:, :, 1]
cr = ycbcr[:, :, 2]
skin = (
row_frac = skin.mean(axis=1)
rows = [
⋮----
top_frac = min(top_frac, rows[0] / height)
⋮----
def _matte_worker_main(argv: list[str]) -> int
⋮----
"""Subprocess worker: segment frames with rembg, one alpha PNG each."""
parser = argparse.ArgumentParser(prog="vf_motion.subject_matte")
⋮----
args = parser.parse_args(argv)
frames_dir = Path(args.frames_dir)
alphas_dir = Path(args.alphas_dir)
status_path = Path(args.status_file)
⋮----
frame_files = sorted(frames_dir.glob("frame*.png"))
⋮----
session = rembg.new_session("u2net_human_seg")
⋮----
rgb = np.asarray(image.convert("RGB"))
seg_rgb = _downscale_rgb(rgb, int(args.max_width))
⋮----
alpha = _normalize_alpha(
⋮----
"""Report matte availability/cache without ever downloading weights."""
rembg_ok = importlib.util.find_spec("rembg") is not None
onnx_ok = importlib.util.find_spec("onnxruntime") is not None
model_path = _model_cache_path()
model_cached = model_path.is_file()
deps_ok = bool(rembg_ok and onnx_ok)
payload: dict[str, Any] = {
⋮----
def _smoke() -> np.ndarray
⋮----
segment = _default_segment_fn()
frame = np.zeros((64, 64, 3), dtype=np.uint8)
⋮----
alpha = executor.submit(_smoke).result(timeout=float(timeout_sec))
⋮----
except Exception as exc:  # noqa: BLE001 - reported, not raised
⋮----
def _normalize_alpha(raw: Any, shape: tuple[int, int]) -> np.ndarray
⋮----
array = np.asarray(raw)
⋮----
array = array[:, :, 3]
⋮----
array = array[:, :, 0]
⋮----
image = Image.fromarray(array.astype(np.uint8))
image = image.resize(
array = np.asarray(image)
⋮----
scaled = np.clip(array.astype(np.float64), 0.0, 1.0)
array = (scaled * 255).astype(np.uint8)
⋮----
work_root = rgba_dir.parent / "matte_worker"
frames_dir = work_root / "frames"
alphas_dir = work_root / "alphas"
⋮----
status_path = work_root / "status.json"
command = [
⋮----
popen_kwargs: dict[str, Any] = {
⋮----
process = subprocess.Popen(command, **popen_kwargs)
started = time.monotonic()
⋮----
now = time.monotonic()
⋮----
stage = ""
current = 0
⋮----
status = json.loads(
⋮----
stage = str(status.get("stage") or "")
current = int(status.get("current") or 0)
⋮----
stderr_text = ""
⋮----
stderr_text = (stderr_bytes or b"").decode(
⋮----
alpha_path = alphas_dir / f"frame{index:06d}.png"
⋮----
alpha = np.asarray(alpha_image.convert("L"))
rgba = _compose_rgba(rgb, alpha, feather_px)
⋮----
seg_rgb = _downscale_rgb(rgb, matte_max_width)
⋮----
probe = probe_media(temporary)
⋮----
"""Render only [start, start+duration] of the presenter with alpha."""
⋮----
source = Path(source_video).expanduser()
⋮----
effective_fps = min(int(fps), 30)
expected_frames = max(1, int(round(duration_sec * effective_fps)))
budget = (
deadline = time.monotonic() + budget
⋮----
segment = segment_frame_fn
dest = Path(output_webm).expanduser()
⋮----
dest = dest.with_suffix(".webm")
⋮----
progress = TaskProgress(
⋮----
def _remaining() -> float
⋮----
remaining = deadline - time.monotonic()
⋮----
temporary = dest.with_name(
⋮----
ffmpeg = find_ffmpeg()
⋮----
work_dir = Path(raw_dir)
frames_dir = work_dir / "frames"
rgba_dir = work_dir / "rgba"
⋮----
frame_files = _extract_frames(
⋮----
def _segment_bounds(segment: Any) -> tuple[float, float] | None
⋮----
getter = segment.get
⋮----
getter = lambda key: getattr(segment, key, None)  # noqa: E731
⋮----
start = float(getter("source_start_sec"))
end = float(getter("source_end_sec"))
⋮----
"""Matte the presenter by stitching real BaseTimeline source segments.

    ``source_segments`` comes from
    ``vf_core.envelope.map_edited_window_to_source``; frames are
    extracted per segment in order, so the alpha track stays frame
    synchronized with the edited (mode ``2b``) timeline across cuts.
    """
⋮----
bounds = [
total_duration = sum(end - start for start, end in bounds)
⋮----
expected_frames = max(
⋮----
frame_files: list[Path] = []
````

## File: vf-shorts/src/vf_shorts/models.py
````python
"""Pydantic contracts for vf-shorts."""
⋮----
ShortLayout = Literal[
⋮----
class ShortHookCandidate(BaseModel)
⋮----
model_config = ConfigDict(extra="forbid")
⋮----
start_sec: float = Field(ge=0.0)
end_sec: float = Field(gt=0.0)
duration_sec: float = Field(gt=0.0)
score: float = 0.0
text: str = ""
recommended_layout: ShortLayout = "full_face"
signals: list[str] = Field(default_factory=list)
⋮----
@model_validator(mode="after")
    def _check_bounds(self) -> ShortHookCandidate
⋮----
class FaceTrackPoint(BaseModel)
⋮----
time_sec: float = Field(ge=0.0)
cx: float = Field(ge=0.0, le=1.0)
cy: float = Field(ge=0.0, le=1.0)
bw: float = Field(default=0.0, ge=0.0, le=1.0)
bh: float = Field(default=0.0, ge=0.0, le=1.0)
in_corner: bool = False
detected: bool = True
⋮----
class ShortCreateResult(BaseModel)
⋮----
short_name: str = ""
output_dir: str = ""
kdenlive_path: str = ""
job_state_path: str = ""
base_timeline_path: str = ""
edited_transcript_path: str = ""
layout: ShortLayout = "full_face"
start_sec: float = Field(default=0.0, ge=0.0)
end_sec: float = Field(default=0.0, ge=0.0)
duration_sec: float = Field(default=0.0, ge=0.0)
width: int = Field(default=1080, gt=0)
height: int = Field(default=1920, gt=0)
face_points: int = Field(default=0, ge=0)
subtitle_ass_path: str = ""
tracking_method: str = ""
speaker_cx_median: float = Field(default=0.5, ge=0.0, le=1.0)
qa_sheet_path: str = ""
upload_md_path: str = ""
segment_tracking: list[dict[str, Any]] = Field(
recommended_caption_size: str = "grande"
recommended_caption_position: str = "lower_third"
bottom_media_repeat_factor: float = Field(default=0.0, ge=0.0)
warnings: list[str] = Field(default_factory=list)
````

## File: vf-audio/src/vf_audio/cues.py
````python
"""Deterministic music-bed and SFX cue suggestion from timeline signals."""
⋮----
_NUMBER_RE = re.compile(r"\d")
_EDITORIAL_TERMS = {
⋮----
BASIC_SFX_CATEGORIES: tuple[SfxCategory, ...] = (
⋮----
SFX_TAXONOMY: dict[SfxCategory, dict[str, Any]] = {
⋮----
"""SFX anchors on real screen changes from the motion manifest."""
⋮----
anchors: list[tuple[float, float, SfxCategory, str, list[str]]] = []
last_end: float | None = None
⋮----
meta = asset.meta or {}
start = float(asset.start_sec)
template = str(meta.get("template") or "")
⋮----
category: SfxCategory = "whoosh" if basic_only else "shutter"
reason = "motion_perspective"
⋮----
category = "hit"
reason = "motion_kpi"
⋮----
category = "pop"
reason = "motion_graphic"
⋮----
category = "click"
⋮----
end_sec = float(asset.end_sec)
last_end = end_sec if last_end is None else max(last_end, end_sec)
fx_items = (motion_manifest.meta or {}).get("v1_camera_fx")
⋮----
effect = str(item.get("effect") or "")
⋮----
def _sentence_text(sentence: EditedSentence) -> str
⋮----
payload = json.loads(
⋮----
moments = payload.get("selected_moments")
⋮----
start = float(moment.get("start_sec", -1.0))
⋮----
chunks = payload.get("chunks")
⋮----
first = chunks[0]
⋮----
start = float(first.get("start_sec", -1.0))
⋮----
start = -1.0
⋮----
"""Approved V3 (z 15..25) windows that suppress B-roll."""
⋮----
windows: list[tuple[float, float]] = []
⋮----
"""Start of the largest free segment >= 2.0 s, or None."""
segments: list[tuple[float, float]] = [(start, end)]
⋮----
remaining: list[tuple[float, float]] = []
⋮----
segments = remaining
⋮----
kept = [seg for seg in segments if seg[1] - seg[0] >= 2.0]
⋮----
"""Suggest one music bed plus spaced SFX cues from timeline signals.

    With ``basic_only=True`` (default) SFX use only whoosh/click/pop/
    hit. When B-roll/motion manifests contain approved events, cues
    land exclusively on real visual-change anchors (never invented
    midpoints) and events before 0.5 s are ignored unless a V2/V3
    overlay actually starts there.
    """
⋮----
duration = float(transcript.edited_duration_sec)
⋮----
music = AudioCueSuggestion(
effective_max_sfx = max_sfx
last_broll_end: float | None = None
⋮----
proportional = max(4, min(16, int(duration // 45)))
effective_max_sfx = (
⋮----
ends = [
last_broll_end = max(ends) if ends else None
⋮----
sentences = sorted(
⋮----
text = _sentence_text(sentence)
start = float(sentence.edited_start_sec)
⋮----
tokens = {
⋮----
v3_windows = occupancy.intervals(tracks=("V3",))
⋮----
allowed_windows = [
⋮----
v3_windows = subtract_windows(v3_windows, allowed_windows)
⋮----
v3_windows = _v3_suppression_windows(motion_manifest)
⋮----
anchor_start = _free_segment_start(
⋮----
video_track = next(
⋮----
fps_num = base_timeline.profile.fps_num
fps_den = base_timeline.profile.fps_den
⋮----
moment = clip.timeline_in_frame * fps_den / fps_num
⋮----
# Uniform distribution: one cue per equal bucket across the whole
# timeline, so late buckets are never starved by dense early anchors.
# With visual manifests present, buckets without a real anchor
# stay empty: SFX only where the screen actually changes.
visual_starts: set[float] = set()
has_visual_events = False
⋮----
has_visual_events = True
⋮----
_visual_reasons = {
valid_anchors = [
accepted: list[tuple[float, float, SfxCategory, str, list[str]]] = []
fallback_categories: tuple[SfxCategory, ...] = (
⋮----
bucket_start = duration * bucket / effective_max_sfx
bucket_end = duration * (bucket + 1) / effective_max_sfx
in_bucket = [
def _bucket_rank(item: tuple) -> int
⋮----
reason = str(item[3])
⋮----
chosen: tuple[float, float, SfxCategory, str, list[str]] | None = None
⋮----
chosen = anchor
⋮----
midpoint = (bucket_start + bucket_end) / 2.0
⋮----
midpoint = max(
⋮----
chosen = (
⋮----
sfx_cues = [
````

## File: vf-captions/src/vf_captions/smart_selector.py
````python
"""Deterministic first-seconds and smart caption range selection."""
⋮----
_EDITORIAL_TERMS = {
_TECH_TERMS = {
_NUMBER_RE = re.compile(r"\d")
_UPPER_RE = re.compile(r"\b[A-Z]{2,}\b")
⋮----
_DANGLING_END_TOKENS = frozenset(
⋮----
_DANGLING_EXTENSION_SEC = 3.5
⋮----
_CONTINUATION_TOKENS = frozenset(
_DEFAULT_EXCLUDE_TERMS = ("porra", "caralho")
⋮----
def _fold_token(token: str) -> str
⋮----
def _ends_with_dangling_token(text: str) -> bool
⋮----
tokens = text.split()
⋮----
def _ends_with_blocked_token(text: str) -> bool
⋮----
last = tokens[-1].rstrip()
⋮----
def _ends_complete_sentence(text: str) -> bool
⋮----
"""True when ``text`` ends a complete sentence.

    Requires terminal punctuation (``.``/``!``/``?``/``…``, optionally
    followed by a closing quote/bracket) and rejects dangling final
    tokens, so truncated fragments like ``"vai a público"`` (no
    punctuation) are never considered complete.
    """
stripped = text.strip()
⋮----
stripped = stripped.rstrip("\"'\u201d\u2019)]\u00bb")
⋮----
"""Extend (\u22643.5 s) or retreat one sentence past a blocked ending."""
⋮----
original_end = group[-1].edited_end_sec
extended = list(group)
⋮----
retreated = list(group[:-1])
⋮----
def _sentence_text(sentence: EditedSentence) -> str
⋮----
"""True when sentence ``index`` continues the previous fragment."""
⋮----
previous_text = _sentence_text(sentences[index - 1]).rstrip()
⋮----
text = _sentence_text(sentences[index]).lstrip()
⋮----
# A bare lowercase start is unreliable in ASR segmentation (many
# legitimate sentences start lowercase); a leading continuation
# connector after an unterminated sentence is the reliable signal.
first_token = _fold_token(text.split()[0])
⋮----
score = 0.0
signals: list[str] = []
⋮----
tokens = {
⋮----
selected = [
⋮----
last_end = max(sentence.edited_end_sec for sentence in selected)
duration = transcript.edited_duration_sec
⋮----
end = min(last_end, duration)
⋮----
end = min(first_seconds, duration)
⋮----
sentences = transcript.sentences
candidates: list[SmartCaptionMoment] = []
seen: set[tuple[float, float]] = set()
⋮----
group: list[EditedSentence] = []
⋮----
candidate_duration = (
⋮----
# Retreat one sentence so the moment starts complete.
# If that sentence is itself a continuation start, skip
# this start index entirely (advance to the next
# complete phrase); overflow likewise skips.
⋮----
group = [sentences[start_index - 1], *group]
⋮----
duration = (
⋮----
fixed_group = _fix_dangling_group(
⋮----
fixed_duration = (
⋮----
start = fixed_group[0].edited_start_sec
end = fixed_group[-1].edited_end_sec
key = (start, end)
⋮----
text = " ".join(_sentence_text(item) for item in fixed_group)
folded_text = _fold_token(text)
⋮----
is_hook = start < hook_window_sec
⋮----
def _distance(first: SmartCaptionMoment, second: SmartCaptionMoment) -> float
⋮----
rotation = [str(name) for name in style_rotation if str(name).strip()]
⋮----
known_presets = (
⋮----
effective_max_moments = max(
⋮----
effective_max_moments = max_moments
⋮----
# Density budget from the channel profile: moments per
# minute over the whole timeline (window only documents
# the reference cadence, e.g. 3 per 45 s at 4.0/min).
budget = max(
effective_max_moments = min(effective_max_moments, budget)
resolved_exclude_terms: tuple[str, ...] = (
candidates = _candidate_windows(
⋮----
rigid_free = [
preferred = [
candidates = preferred if preferred else rigid_free
complete_pool = [
selected: list[SmartCaptionMoment] = []
⋮----
hook_candidates = [
complete_hook_pool = [
# Completeness veto for hooks: an incomplete hook is rejected
# only when a complete-sentence candidate overlaps the same
# coverage window; distant incomplete hooks stay eligible
# (and punctuation-free transcripts keep working).
hooks = sorted(
hook_cap = min(2, effective_max_moments)
⋮----
already_covers = any(
⋮----
body_complete_pool = [
body = sorted(
⋮----
body_index = 0
⋮----
# A complete-sentence candidate exists in this coverage
# window: never fall back to the truncated fragment.
⋮----
projected = (
⋮----
selected_preset = (
````

## File: vf-core/src/vf_core/qa_sheet.py
````python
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
ts = start + min(1.8, max(0.3, span * 0.45))
ts = min(ts, end)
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
````

## File: vf-motion/src/vf_motion/camera_fx.py
````python
"""Camera effects on the main ``V1`` track, synced to spoken content."""
⋮----
PUNCH_IN_INTENSITY = 1.14
ZOOM_IN_END_SCALE = 1.12
DRIFT_PAN_SCALE = 1.06
⋮----
_PIVOT_PHRASES = (
_CLOSING_MARKERS = (
_METRIC_UNIT_RE = re.compile(
_MIN_SEMANTIC_SCORE = 2.5
⋮----
rect_w = max(2, int(round(width * scale)))
rect_h = max(2, int(round(height * scale)))
⋮----
def _dedupe_sorted(keyframes: list[dict[str, Any]]) -> list[dict[str, Any]]
⋮----
by_offset: dict[int, dict[str, Any]] = {}
⋮----
"""Build scale keyframes (offsets relative to the fx window start)."""
duration = max(1, int(duration_frames))
last = duration - 1
⋮----
def sample(scale_at: Any, count: int = 9) -> list[dict[str, Any]]
⋮----
points: list[dict[str, Any]] = []
steps = max(2, min(count, duration))
⋮----
offset = (
frac = offset / last if last > 0 else 1.0
⋮----
points = [
steps = max(2, min(9, last))
⋮----
offset = 1 + int(round(step * (last - 1) / (steps - 1))) if steps > 1 else last
frac = (offset - 1) / max(1, last - 1)
⋮----
points = []
⋮----
offset = int(round(step * (last - 1) / (steps - 1))) if steps > 1 else last - 1
frac = offset / max(1, last - 1)
⋮----
ramp = max(1, min(duration // 3, int(round(duration * 0.12)) or 1))
⋮----
rect_w = max(2, int(round(width * DRIFT_PAN_SCALE)))
slack = max(0, rect_w - width)
⋮----
steps = max(2, min(9, duration))
⋮----
ramp = max(
⋮----
steps = max(2, min(7, duration))
⋮----
_fold = fold_text
⋮----
def _sentence_text(sentence: EditedSentence) -> str
⋮----
windows: list[tuple[float, float]] = []
⋮----
"""Snap fx edges to nearest V1 cut within 0.25 s.

    Each edge snap is rejected individually when it would make
    the interval intersect ``blocked_windows``, exceed
    ``duration_sec``, or shrink below 1.0 s; the original edge
    is kept in that case.
    """
profile = getattr(base_timeline, "profile", None)
fps_num = int(getattr(profile, "fps_num", 0) or 0)
fps_den = int(getattr(profile, "fps_den", 0) or 1)
⋮----
fps = fps_num / fps_den
boundaries: set[float] = {0.0}
⋮----
start = clip.timeline_in_frame / fps
⋮----
def snap(value: float) -> float
⋮----
nearest = min(boundaries, key=lambda b: abs(b - value))
⋮----
def _snap_ok(start: float, end: float) -> bool
⋮----
snapped: list[CameraFxSuggestion] = []
⋮----
orig_start = float(suggestion.start_sec)
orig_end = float(suggestion.end_sec)
cand_start = snap(orig_start)
new_start = (
cand_end = snap(orig_end)
new_end = (
⋮----
def _word_count(folded: str) -> int
⋮----
"""Suggest V1 camera effects on semantic emphasis (default).

    Triggers (score >= 2.5): hook opening (< 15 s, snap_zoom_in
    3.5), explicit contrast pivot (jump_punch_in 3.2), metric with
    a real unit (jump_punch_in 3.0), direct question with >= 4 words
    (punch_in 2.8) and final closing/CTA (zoom_out 3.0). Generic
    speech and isolated numbers never trigger. Hybrid/cadence modes
    add periodic fills (~18 s) in free stretches. Windows covered by
    approved B-roll (V2) or motion graphics (V3) are avoided.
    """
duration = float(transcript.edited_duration_sec)
⋮----
quota = max(3, min(10, int(duration // 75)))
⋮----
quota = int(max_effects)
⋮----
sentences = sorted(
⋮----
blocked_windows = _manifest_windows(broll_manifest) + _manifest_windows(
⋮----
blocked_windows = blocked_windows + occupancy.intervals(
except Exception:  # noqa: BLE001 - occupancy is best-effort
⋮----
fill_effects: tuple[CameraFxKind, ...] = (
⋮----
def usable(start: float, end: float) -> bool
⋮----
end = min(end, duration)
⋮----
candidates: list[
⋮----
last_index = len(sentences) - 1
⋮----
text = _sentence_text(sentence)
folded = _fold(text)
start = float(sentence.edited_start_sec)
end = float(sentence.edited_end_sec)
pivot = next(
⋮----
is_closing = index == last_index or any(
⋮----
# Chronological greedy pass: earlier (then higher-score) candidates
# win; min_gap and V2/V3 coverage prune the rest.
⋮----
suggestions: list[CameraFxSuggestion] = []
last_start: float | None = None
⋮----
last_start = float(start)
⋮----
selected = suggestions[:quota]
⋮----
selected = _cadence_fill(
⋮----
selected = _snap_to_v1_boundaries(
⋮----
"""Fill free stretches every ~18 s without repeating effects."""
⋮----
occupied = sorted(
free: list[tuple[float, float]] = []
cursor = 0.0
⋮----
cursor = max(cursor, win_end)
⋮----
result = list(selected)
last_effect = result[-1].effect if result else None
⋮----
at = free_start + 18.0
⋮----
effect = next(
⋮----
last_effect = effect
⋮----
# Enforce zero consecutive repeats after sorting (semantic picks
# may sit between fills): reassign fill effects when colliding.
⋮----
replacement = next(
````

## File: vf-motion/src/vf_motion/templates.py
````python
"""Deterministic offline HTML/CSS/JS templates with a virtual clock."""
⋮----
_COLOR_RE = re.compile(r"^#[0-9A-Fa-f]{6}$")
⋮----
_BASE_CSS = """
⋮----
_COMMON_JS = """
⋮----
def _esc(value: Any) -> str
⋮----
def _safe_color(value: Any) -> str
⋮----
text = str(value or "")
⋮----
_RGBA_RE = re.compile(
_FONT_RE = re.compile(r"^[A-Za-z0-9 ,\-']+$")
⋮----
def _accent_for(params: dict[str, Any], theme: BrandTheme | None) -> str
⋮----
raw = params.get("accent_color")
⋮----
def _theme_css(theme: BrandTheme) -> str
⋮----
bg = theme.bg_rgba if _RGBA_RE.match(theme.bg_rgba) else "rgba(15, 23, 42, 0.90)"
border = (
font = (
⋮----
def _number(value: Any, default: float = 0.0) -> float
⋮----
parsed = float(value)
⋮----
_PORTRAIT_CSS = """
⋮----
portrait = height > width
stage_class = "stage portrait" if portrait else "stage"
extra_css = _PORTRAIT_CSS if portrait else ""
⋮----
def _kpi_counter(params: dict[str, Any], theme: BrandTheme | None = None) -> tuple[str, str]
⋮----
value_from = _number(params.get("value_from"), 0.0)
value_to = _number(params.get("value_to"), 0.0)
accent = _accent_for(params, theme)
decimals = 0 if float(value_to).is_integer() else 2
body = (
script = (
⋮----
def _bar_chart(params: dict[str, Any], theme: BrandTheme | None = None) -> tuple[str, str]
⋮----
bars = params.get("bars")
⋮----
cleaned: list[dict[str, Any]] = []
maximum = 0.0
⋮----
value = _number(bar.get("value"), 0.0)
maximum = max(maximum, abs(value))
⋮----
rows = ""
⋮----
pct = (abs(bar["value"]) / maximum * 100.0) if maximum > 0 else 0.0
⋮----
def _news_card(params: dict[str, Any], theme: BrandTheme | None = None) -> tuple[str, str]
⋮----
source_text = str(params.get("source", "") or "")
⋮----
def _kinetic_title(params: dict[str, Any], theme: BrandTheme | None = None) -> tuple[str, str]
⋮----
position = str(params.get("position") or "")
⋮----
position = ""
⋮----
def _callout_box(params: dict[str, Any], theme: BrandTheme | None = None) -> tuple[str, str]
⋮----
position = str(params.get("position") or "top_right")
⋮----
position = "top_right"
badge_text = str(params.get("badge", "") or "")
⋮----
points = params.get("points")
⋮----
secondary = theme.secondary_color if theme else "#22D3EE"
cleaned: list[tuple[str, float]] = []
⋮----
values = [value for _label, value in cleaned]
⋮----
span = (high - low) or 1.0
⋮----
coords: list[tuple[float, float]] = []
⋮----
x = pad + index * (width_vb - 2 * pad) / (len(cleaned) - 1)
y = height_vb - pad - ((value - low) / span) * (height_vb - 2 * pad)
⋮----
polyline_points = " ".join(f"{x:.1f},{y:.1f}" for x, y in coords)
elements = ""
⋮----
slices = params.get("slices")
⋮----
total = 0.0
⋮----
value = max(0.0, _number(item.get("value")))
⋮----
palette = [accent, secondary, "#FACC15", "#EC4899", "#A3E635"]
⋮----
circumference = 2 * _math.pi * 130
arcs = ""
legend = ""
start_frac = 0.0
⋮----
frac = item["value"] / total if total else 0.0
raw_color = item["color"]
color = (
dash = max(0.0, frac * circumference - 6)
offset = circumference * 0.25 - start_frac * circumference
⋮----
winner = str(params.get("winner") or "right")
⋮----
winner = "none"
rows_data = params.get("rows")
⋮----
left_cls = ' class="win"' if winner == "left" else ""
right_cls = ' class="win"' if winner == "right" else ""
⋮----
steps = params.get("steps")
⋮----
blocks = ""
⋮----
alt = " alt" if index % 2 else ""
⋮----
quote_raw = str(params.get("quote", "") or "")
⋮----
cut = quote_raw[:220]
boundary = cut.rfind(" ")
quote_text = (cut[:boundary] if boundary > 0 else cut) + "\u2026"
⋮----
quote_text = quote_raw
⋮----
quote_px = 44
⋮----
quote_px = 38
⋮----
quote_px = 34
parts = ['<div class="quote-wrap" id="quoteCard">']
kicker = str(params.get("kicker") or params.get("source") or "")
⋮----
author = str(params.get("author") or "")
⋮----
role = str(params.get("role") or "")
⋮----
body = "".join(parts)
⋮----
items = params.get("items")
⋮----
position = str(params.get("position") or "right")
⋮----
position = "right"
⋮----
def _code_lines(params: dict[str, Any]) -> list[str]
⋮----
lines = params.get("lines")
⋮----
code = str(params.get("code") or "")
⋮----
lines = _code_lines(params)
⋮----
highlight = {
⋮----
highlight = set()
⋮----
cls = "code-line hl" if (index + 1) in highlight else "code-line"
⋮----
title = str(params.get("title") or "")
language = str(params.get("language") or "")
head = ""
⋮----
head = (
⋮----
def _output_lines(params: dict[str, Any]) -> list[str]
⋮----
output = params.get("output")
⋮----
command = str(params.get("command") or "")
⋮----
lines = _output_lines(params)
⋮----
cls = "term-out first" if index == 0 else "term-out"
⋮----
nodes = params.get("nodes")
⋮----
total = len(nodes) * box_w + (len(nodes) - 1) * gap
start_x = max(20.0, (width_vb - total) / 2.0)
y = 60.0
parts = [
⋮----
x = start_x + index * (box_w + gap)
⋮----
sub = str(node.get("sub") or node.get("subtitle") or "")
⋮----
arrow_x1 = x + box_w
arrow_x2 = arrow_x1 + gap
mid_y = y + box_h / 2.0
⋮----
prompt = str(params.get("prompt") or params.get("text") or "")
⋮----
label = str(params.get("label") or "PROMPT")
badge = str(params.get("model") or params.get("badge") or "")
⋮----
_MIN_READABLE_FLOOR_SEC: dict[str, float] = {
_SKIP_WORD_KEYS = {"accent_color", "color"}
⋮----
def _count_param_words(value: Any) -> int
⋮----
"""Minimum on-screen time so the graphic text can be read."""
floor = _MIN_READABLE_FLOOR_SEC.get(str(template), 4.5)
words = _count_param_words(params or {})
by_words = min(12.0, round(words / 2.5 + 1.8, 1))
⋮----
TEMPLATE_SCREEN_ZONES: dict[str, str] = {
⋮----
def resolve_screen_zone(template: str, params: dict[str, Any] | None = None) -> str
⋮----
"""Effective screen zone for a template + params."""
values = params or {}
position = str(values.get("position") or "").casefold()
⋮----
"""Render one deterministic offline HTML template document."""
values: dict[str, Any] = dict(params or {})
brand_theme = load_brand_theme(
⋮----
render_template_html = render_template
⋮----
def list_templates() -> list[dict[str, Any]]
⋮----
"""List the 16 templates with required params and examples."""
````

## File: vf-shorts/src/vf_shorts/cli.py
````python
"""Command line interface for vf-shorts."""
⋮----
from .mcp_server import (  # noqa: E402
⋮----
def _print(payload: dict[str, Any]) -> int
⋮----
def main(argv: list[str] | None = None) -> int
⋮----
parser = argparse.ArgumentParser(prog="vf-shorts")
subparsers = parser.add_subparsers(dest="command", required=True)
⋮----
hooks_parser = subparsers.add_parser("suggest-hooks")
⋮----
create_parser = subparsers.add_parser("create")
⋮----
locate_parser = subparsers.add_parser("locate-phrase")
⋮----
render_parser = subparsers.add_parser("render")
⋮----
args = parser.parse_args(argv)
````

## File: vf-shorts/src/vf_shorts/face_tracker.py
````python
"""OpenCV multi-stage speaker tracking and smoothed cover-crop keyframes."""
⋮----
DEADZONE_FRAC = 0.09
EMA_ALPHA = 0.25
MAX_KEYFRAMES = 25
TRACKING_FACE = "haar_face"
TRACKING_CORNER = "corner_facecam"
TRACKING_UPPERBODY = "haar_upperbody"
TRACKING_MOTION = "motion_centroid"
TRACKING_MANUAL = "manual_hint"
TRACKING_SKIN = "skin_region"
TRACKING_CENTERED = "centered_fallback"
⋮----
_CASCADE_FILES = {
⋮----
@lru_cache(maxsize=8)
def _load_cascade_cached(filename: str, classifier: Any) -> Any
⋮----
cascade = classifier(
except Exception:  # noqa: BLE001 - missing XML caches as None
⋮----
except Exception:  # noqa: BLE001 - fakes without empty()
⋮----
def _load_cascade(filename: str) -> Any | None
⋮----
"""Cached Haar cascade (one instance per file/classifier)."""
⋮----
_load_cascade.cache_clear = _load_cascade_cached.cache_clear  # type: ignore[attr-defined]
⋮----
def _load_detector() -> tuple[Any, str] | None
⋮----
cascade = _load_cascade("haarcascade_frontalface_default.xml")
⋮----
ffmpeg = find_ffmpeg()
⋮----
def _load_detectors() -> tuple[dict[str, Any], str] | None
⋮----
detectors = {
⋮----
def _validate_hint(speaker_x_hint: float | None) -> float | None
⋮----
hint = float(speaker_x_hint)
⋮----
duration = max(0.0, source_end_sec - source_start_sec)
count = max(1, int(round(duration * sample_fps)))
⋮----
def _largest_rect(faces: Any) -> tuple[int, int, int, int] | None
⋮----
def _detect_largest(cascade: Any, gray: Any) -> tuple[int, int, int, int] | None
⋮----
faces = cascade.detectMultiScale(
⋮----
"""True when a small face (bw < 0.22) sits in a frame corner."""
⋮----
horizontal = cx < 0.36 or cx > 0.64
vertical = cy < 0.42 or cy > 0.58
⋮----
"""Detect a small facecam in a frame corner (PIP overlay).

    Inspects 36% x 42% corner quadrants (upscaled 1.5x) in the order
    top_right, bottom_right, top_left, bottom_left and returns the
    face center plus normalized ``(bw, bh)``, or ``None``.
    """
⋮----
quad_w = max(1, int(round(width * 0.36)))
quad_h = max(1, int(round(height * 0.42)))
corners = [
clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
⋮----
crop = gray[
⋮----
enhanced = clahe.apply(crop)
upscaled = cv2.resize(
⋮----
rect = _detect_largest(detectors.get(stage_name), upscaled)
⋮----
center_x = origin_x + (rect_x + rect_w / 2.0) / 1.5
center_y = origin_y + (rect_y + rect_h / 2.0) / 1.5
⋮----
"""Centroid of inter-frame motion in the upper 65% band."""
⋮----
region_h = max(1, int(height * 0.65))
diff = cv2.absdiff(gray[:region_h], previous_gray[:region_h])
⋮----
changed = cv2.countNonZero(mask)
minimum = max(50, int(region_h * width * 0.0005))
⋮----
moments = cv2.moments(mask)
total = float(moments.get("m00", 0.0) or 0.0)
⋮----
cx = float(moments["m10"]) / total / width
cy = float(moments["m01"]) / total / height
⋮----
def _detect_skin_region(image: Any) -> tuple[float, float] | None
⋮----
"""Largest skin-tone cluster centroid in the upper 70% band.

    YCrCb skin range (Cr 133-173, Cb 77-127); requires the largest
    blob to cover at least 1% of the searched region.
    """
⋮----
region_h = max(1, int(height * 0.7))
region = image[:region_h]
converted = cv2.cvtColor(region, cv2.COLOR_BGR2YCrCb)
mask = cv2.inRange(
kernel = cv2.getStructuringElement(
mask = cv2.morphologyEx(
⋮----
largest = max(contours, key=cv2.contourArea)
⋮----
moments = cv2.moments(largest)
⋮----
"""Extract a whole segment of raw BGR frames in one spawn."""
frames: list[tuple[int, Any]] = []
⋮----
probe = probe_media(source)
⋮----
expected_frames = 1
scaled_w = 960
scaled_h = max(2, int(round(orig_h * scaled_w / orig_w / 2)) * 2)
frame_bytes = scaled_w * scaled_h * 3
duration_sec = expected_frames / float(sample_fps)
command = [
⋮----
completed = subprocess.run(
⋮----
raw = completed.stdout or b""
count = min(expected_frames, len(raw) // frame_bytes)
⋮----
chunk = raw[index * frame_bytes : (index + 1) * frame_bytes]
image = np.frombuffer(
⋮----
"""Sample frames in RAM via one ``cv2.VideoCapture`` (no PNGs on disk).

    Seeks to ``source_start_sec`` and advances sequentially to each
    sampled frame (``>= 3`` frames wanted by the caller), resized to
    960 px wide like the historical extraction did. Returns ``[]``
    when the capture cannot open
    or read, so the caller falls back to the raw-pipe extractor.
    """
⋮----
duration_sec = max(0.0, float(source_end_sec) - float(source_start_sec))
expected = max(1, int(round(duration_sec * float(sample_fps))))
capture = cv2.VideoCapture(str(source))
⋮----
fps = float(capture.get(cv2.CAP_PROP_FPS) or 0.0)
⋮----
fps = float(sample_fps)
start_frame = max(
⋮----
positioned = int(capture.get(cv2.CAP_PROP_POS_FRAMES) or 0)
current = positioned if positioned >= 0 else start_frame
⋮----
target = start_frame + int(
⋮----
scaled_h = max(
frame = cv2.resize(
⋮----
except Exception:  # noqa: BLE001 - caller falls back to ffmpeg pipe
⋮----
def _segment_reason(method: str, stats: dict[str, Any]) -> str
⋮----
points: list[FaceTrackPoint] = []
counts = {
stats: dict[str, Any] = {
range_duration = max(
⋮----
# At least 3 sampled frames per segment (20/50/80% alike):
# short segments get a denser effective sampling rate.
sample_fps = max(
budget = (
deadline = time.monotonic() + budget
expected_frames = max(1, int(round(range_duration * sample_fps)))
⋮----
progress = TaskProgress(
⋮----
# Frames are decoded straight into RAM via VideoCapture; the
# temporary directory only hosts the progress heartbeat when
# no progress_dir was given (no frame PNGs are written).
frames = _read_frames_cv2(
⋮----
frames = _extract_frames_fallback(
previous_gray: Any = None
luma_total = 0.0
⋮----
previous_gray = None
⋮----
raw_gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
⋮----
gray = clahe.apply(raw_gray)
rect = _detect_largest(detectors.get("alt2"), gray)
stage = TRACKING_FACE
⋮----
rect = _detect_largest(detectors.get("default"), gray)
⋮----
rect = _detect_largest(
⋮----
rect = (
corner_center: tuple[float, float, float, float] | None = None
⋮----
corner_center = _detect_corner_facecam(gray, detectors)
⋮----
stage = TRACKING_CORNER
⋮----
rect = _detect_largest(detectors.get("upperbody"), gray)
stage = TRACKING_UPPERBODY
point: FaceTrackPoint | None = None
⋮----
point = FaceTrackPoint(
⋮----
point_cx = min(
point_cy = min(
point_bw = min(1.0, rect_w / width)
⋮----
# Tiny false positive: skip rect/point and let
# motion/skin fallbacks below take over.
point = None
⋮----
centroid = _motion_centroid(previous_gray, gray)
⋮----
skin_center = _detect_skin_region(image)
⋮----
previous_gray = gray
⋮----
def _method_from_counts(counts: dict[str, int]) -> str
⋮----
"""Track the speaker over ``[start, end)``; return points + method."""
hint = _validate_hint(speaker_x_hint)
⋮----
source = Path(video_path).expanduser()
⋮----
loaded = _load_detectors()
⋮----
"""Detect the largest speaker anchor per sampled frame (2 fps)."""
⋮----
getter = segment.get
⋮----
getter = lambda key: getattr(segment, key, None)  # noqa: E731
⋮----
start = float(getter("source_start_sec"))
end = float(getter("source_end_sec"))
raw_edited = getter("edited_start_sec")
edited = float(raw_edited) if raw_edited is not None else None
raw_duration = getter("duration_sec")
duration = (
⋮----
"""Per-segment tracking with a ``segment_tracking`` breakdown.

    Segment order of preference is haar_face -> corner_facecam ->
    haar_upperbody -> motion_centroid -> centered_fallback, applied
    independently per BaseTimeline segment so framing can change
    between full-screen and PIP sources within one Short.
    """
⋮----
segments = [
⋮----
hint_points: list[FaceTrackPoint] = []
segment_tracking: list[dict[str, Any]] = []
edited_cursor = 0.0
⋮----
edited_start = (
seg_points = _hint_points(
⋮----
edited_cursor = edited_start + seg_duration
⋮----
total_counts = {
segment_tracking = []
⋮----
edited_start = edited_cursor if seg_edited is None else seg_edited
⋮----
seg_method = _method_from_counts(seg_counts)
⋮----
# Fallback segments inherit the Short-wide robust face median
# instead of jumping to the 0.5 center.
face_points = [
⋮----
global_cx = float(
global_cy = float(
⋮----
seg_start_t = float(entry.get("start_sec") or 0.0)
seg_end_t = float(entry.get("end_sec") or 0.0)
replaced = False
⋮----
replaced = True
_ = replaced
⋮----
"""Track speakers over real source segments, in edited (Short) time.

    Each segment (as returned by
    ``vf_core.envelope.map_edited_window_to_source``) is sampled at its
    *source* interval and points are remapped to
    ``[edited_start, edited_start + duration]``, so mode ``2b`` cuts
    stay frame-synchronized with the sliced Short timeline.
    Returns ``(points, tracking_method)``.
    """
⋮----
"""Track faces over real source segments, in edited (Short) time."""
⋮----
"""Crop ``(w, h, x, y)`` keeping 100% of the face box inside.

    The crop has the target aspect and at least ``1.8x`` the face
    width (``2.4x`` with ``tight_head``) of head/shoulder margin;
    the window is shifted (never shrunk below the face) so the
    whole face bbox stays strictly inside, even at frame edges.
    Unknown sizes (bw/bh == 0) fall back to a 20% x 25% estimate.
    """
⋮----
aspect = target_width / target_height
center_x = min(1.0, max(0.0, float(cx)))
center_y = min(1.0, max(0.0, float(cy)))
⋮----
face_w = float(bw) * source_width
⋮----
face_w = 0.20 * source_width
⋮----
face_h = float(bh) * source_height
⋮----
face_h = face_w
⋮----
face_h = 0.25 * source_height
factor = 2.4 if tight_head else 1.8
needed_w = max(face_w * factor, face_h * factor * aspect)
crop_w = min(float(source_width), needed_w)
crop_h = crop_w / aspect
⋮----
crop_h = float(source_height)
crop_w = crop_h * aspect
crop_w_i = max(1, int(round(crop_w)))
crop_h_i = max(1, int(round(crop_h)))
⋮----
crop_w_i = int(source_width)
crop_h_i = max(1, int(round(crop_w_i / aspect)))
⋮----
crop_h_i = int(source_height)
crop_w_i = max(1, int(round(crop_h_i * aspect)))
face_left = center_x * source_width - face_w / 2.0
face_right = face_left + face_w
face_top = center_y * source_height - face_h / 2.0
face_bottom = face_top + face_h
⋮----
max_pos = max(0, int(limit) - int(size))
low = max(0.0, low_contain)
high = min(float(max_pos), high_contain)
⋮----
crop_x = _place(
crop_y = _place(
crop_x = min(crop_x, max(0, int(source_width) - crop_w_i))
crop_y = min(crop_y, max(0, int(source_height) - crop_h_i))
⋮----
scale = max(
rect_w = int(round(source_width * scale))
rect_h = int(round(source_height * scale))
desired_x = int(round(target_width / 2.0 - anchor_cx * rect_w))
desired_y = int(round(target_height / 2.0 - anchor_cy * rect_h))
x = max(target_width - rect_w, min(0, desired_x))
y = max(target_height - rect_h, min(0, desired_y))
⋮----
face_left = (anchor_cx - bw / 2.0) * rect_w
face_right = (anchor_cx + bw / 2.0) * rect_w
low = max(target_width - rect_w, -face_left)
high = min(0, target_width - face_right)
⋮----
x = min(high, max(low, desired_x))
⋮----
face_top = (anchor_cy - bh / 2.0) * rect_h
face_bottom = (anchor_cy + bh / 2.0) * rect_h
low = max(target_height - rect_h, -face_top)
high = min(0, target_height - face_bottom)
⋮----
y = min(high, max(low, desired_y))
⋮----
"""Smooth face centers (deadzone + EMA) into cover qtblend rects."""
⋮----
duration_frames = max(
cap = max(1, int(max_keyframes))
⋮----
def centered() -> dict[str, Any]
⋮----
rect = centered()
⋮----
anchor_cx = float(points[0].cx)
anchor_cy = float(points[0].cy)
smoothed: list[tuple[float, dict[str, Any]]] = []
⋮----
indices = {
smoothed = [
⋮----
keyframes: list[dict[str, Any]] = []
⋮----
frame_offset = min(
entry = {"frame_offset": frame_offset, **rect}
⋮----
first = dict(keyframes[0])
````

## File: vf-shorts/src/vf_shorts/mcp_server.py
````python
"""FastMCP server for 9:16 Shorts projects."""
⋮----
mcp = FastMCP("vf-shorts", version=__version__)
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
"""Guard delegating to ``vf_core.mcp_common.make_tool_guard``.

    Core formats ``{error_code, error}``; this thin wrapper enriches
    failures back to the shorts payload shape (``message`` +
    ``fix_hint`` from ``_FIX_HINTS``), preserving signatures.
    """
signature = inspect.signature(fn)
substring_codes = {
core_guarded = make_tool_guard(error_codes=substring_codes)(fn)
⋮----
@wraps(fn)
    def guarded(*args: Any, **kwargs: Any) -> dict[str, Any]
⋮----
result = core_guarded(*args, **kwargs)
⋮----
code = str(result.get("error_code") or "media_error")
⋮----
code = "media_error"
⋮----
return result  # type: ignore[return-value]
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
opencv_version: str | None = None
⋮----
opencv_version = str(cv2.__version__)
⋮----
opencv_version = None
⋮----
def run_self_check() -> dict[str, Any]
⋮----
"""Return the health payload used by installers and setup_local."""
⋮----
loaded = load_job_transcript(job_state_path)
⋮----
job_path = Path(job_state_path).expanduser()
job = read_json_model(job_path, JobState)
raw = transcript_path or job.edited_transcript_path
⋮----
path = Path(raw).expanduser()
⋮----
path = job_path.parent / path
⋮----
video = Path(video_path).expanduser().resolve()
⋮----
@tool_guard
def shorts_health_impl(work_dir: str = "") -> dict[str, Any]
⋮----
"""Report FFmpeg, melt, NVENC, OpenCV and package versions."""
⋮----
@mcp.tool
def shorts_health(work_dir: str = "") -> dict[str, Any]
⋮----
"""Suggest viral hook windows for Shorts from the transcript."""
transcript = _load_transcript(
hooks = suggest_short_hooks(
⋮----
"""Create a 9:16 Short Kdenlive project without generating MP4."""
result = create_short_project(
⋮----
"""Locate a word/phrase in the job transcript exactly."""
⋮----
matches = locate_phrase(
⋮----
"""Render a Short .kdenlive to MP4 explicitly via melt."""
result = render_short_kdenlive(
⋮----
def main(argv: list[str] | None = None) -> int
⋮----
parser = argparse.ArgumentParser(prog="vf-shorts-mcp")
⋮----
args = parser.parse_args(argv)
⋮----
payload = run_self_check()
````

## File: vf-audio/src/vf_audio/models.py
````python
"""Pydantic contracts for vf-audio."""
⋮----
AudioKind = Literal["music", "sfx"]
VoicePolishPreset = Literal["off", "clean", "broadcast"]
DuckingMode = Literal["standard", "tight_adaptive"]
SfxCategory = Literal[
AudioProvider = Literal[
DialogueNormMode = Literal["auto", "track_gain", "normalized_wav"]
⋮----
class AudioCandidate(BaseModel)
⋮----
model_config = ConfigDict(extra="forbid")
⋮----
candidate_id: str = Field(min_length=1)
kind: AudioKind
provider: AudioProvider
title: str = ""
creator: str = ""
license: str = "unknown"
license_version: str = ""
license_safe: bool
attribution_required: bool = False
source_url: str = ""
download_url: str = ""
local_path: str = ""
duration_sec: float = Field(default=0.0, ge=0.0)
sample_rate: int = Field(default=0, ge=0)
channels: int = Field(default=0, ge=0)
query: str = ""
⋮----
class MusicPlacement(BaseModel)
⋮----
asset_id: str = Field(
candidate_id: str = ""
⋮----
start_sec: float = Field(default=0.0, ge=0.0)
end_sec: float = Field(default=0.0, ge=0.0)
loop: bool = True
base_gain_db: float = Field(default=-18.0, ge=-48.0, le=0.0)
duck_gain_db: float = Field(default=-30.0, ge=-54.0, le=-6.0)
fade_in_sec: float = Field(default=1.0, ge=0.0, le=5.0)
fade_out_sec: float = Field(default=1.5, ge=0.0, le=8.0)
approved: bool = True
⋮----
provider: str = "local"
⋮----
license: str = "local_curated"
⋮----
@model_validator(mode="after")
    def _check_bounds(self) -> MusicPlacement
⋮----
class SfxPlacement(BaseModel)
⋮----
asset_id: str = Field(pattern=r"^[a-zA-Z0-9_-]{1,64}$")
⋮----
at_sec: float = Field(ge=0.0)
⋮----
@model_validator(mode="before")
@classmethod
    def _apply_aliases(cls, data: Any) -> Any
⋮----
merged = dict(data)
⋮----
@model_validator(mode="after")
    def _check_path(self) -> SfxPlacement
max_duration_sec: float = Field(default=2.5, gt=0.05, le=15.0)
category: SfxCategory = "whoosh"
align_peak: bool = True
gain_db: float = Field(default=-18.0, ge=-48.0, le=6.0)
fade_in_sec: float = Field(default=0.01, ge=0.0, le=0.5)
fade_out_sec: float = Field(default=0.08, ge=0.0, le=1.0)
⋮----
reason: str = ""
⋮----
class AudioCueSuggestion(BaseModel)
⋮----
start_sec: float = Field(ge=0.0)
end_sec: float = Field(gt=0.0)
⋮----
suggested_queries: list[str] = Field(
⋮----
score: float = 0.0
signals: list[str] = Field(default_factory=list)
⋮----
gain_db: float = -18.0
⋮----
@model_validator(mode="after")
    def _check_bounds(self) -> AudioCueSuggestion
⋮----
class AudioApplyResult(BaseModel)
⋮----
output_dir: str = ""
kdenlive_path: str = ""
manifest_path: str = ""
review_html_path: str = ""
job_state_path: str = ""
music_count: int = Field(default=0, ge=0)
sfx_count: int = Field(default=0, ge=0)
approved_count: int = Field(default=0, ge=0)
dialogue_gain_db: float | None = None
measured_lufs: float | None = None
true_peak_dbtp: float | None = None
effective_lufs: float | None = None
target_reached: bool = True
dialogue_mode_used: str = ""
dialogue_wav_path: str = ""
warnings: list[str] = Field(default_factory=list)
voice_polish: VoicePolishPreset = "clean"
ducking_mode: DuckingMode = "tight_adaptive"
````

## File: vf-captions/src/vf_captions/cli.py
````python
"""Command line interface for vf-captions."""
⋮----
from .mcp_server import (  # noqa: E402
⋮----
from .pipeline import replay_captions_project  # noqa: E402
⋮----
def _parse_range(raw: str) -> dict[str, Any]
⋮----
parts = raw.split(":")
⋮----
payload: dict[str, Any] = {
⋮----
def _print(payload: dict[str, Any]) -> int
⋮----
def _parse_text_corrections(raw: str) -> dict[str, str]
⋮----
text = raw
⋮----
text = Path(raw[1:]).read_text(encoding="utf-8-sig")
payload = json.loads(text)
⋮----
def main(argv: list[str] | None = None) -> int
⋮----
parser = argparse.ArgumentParser(prog="vf-captions")
subparsers = parser.add_subparsers(dest="command", required=True)
⋮----
presets_parser = subparsers.add_parser("presets")
⋮----
suggest_parser = subparsers.add_parser("suggest-smart")
⋮----
generate_parser = subparsers.add_parser("generate")
⋮----
replay_parser = subparsers.add_parser("replay")
⋮----
render_parser = subparsers.add_parser("render")
⋮----
args = parser.parse_args(argv)
⋮----
ranges = [
⋮----
glossary = [
⋮----
text_corrections = (
⋮----
replayed = replay_captions_project(Path(args.job_state))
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
⋮----
total_frames = int(
⋮----
"""Compile a project atomically and validate it before replacing output."""
output = Path(output_path)
⋮----
root = _build_project_tree(
temporary = output.with_name(f".{output.name}.{uuid4().hex}.tmp")
````

## File: vf-core/src/vf_core/validator.py
````python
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
seen_bases: set[str] = set()
⋮----
base_key = str(Path(base).expanduser())
⋮----
path = Path(base) / name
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
def _short_double_crop_detected(root: ET.Element | None) -> bool
⋮----
"""True when a portrait V1 clip stacks crop + oversized qtblend."""
⋮----
profile = root.find("profile")
⋮----
canvas_w = int(profile.get("width") or 0)
canvas_h = int(profile.get("height") or 0)
⋮----
# Restrict to the first video tractor (V1): bottom-cover clips
# on V2 legitimately combine crop + oversized qtblend.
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
has_crop = False
oversized = False
⋮----
service = _xml_filter_property(item, "mlt_service")
⋮----
has_crop = True
⋮----
rect = _xml_filter_property(item, "rect")
first = rect.split(";")[0]
values = first.split("=", 1)[-1].split()
⋮----
rect_w = float(values[2])
⋮----
oversized = True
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
⋮----
manifest_path = _resolve(
⋮----
payload = _load_json_object(manifest_path)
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
````

## File: vf-motion/src/vf_motion/renderer.py
````python
"""Frame-by-frame alpha WebM rendering via the local system browser."""
⋮----
class MotionRenderError(RuntimeError)
⋮----
"""Render failure with a stable machine-readable code."""
⋮----
def __init__(self, code: str, message: str = "") -> None
⋮----
"""Return fixed 2.5D corner presets (tilt_left / tilt_right)."""
⋮----
def _webm_has_alpha(path: Path) -> bool
⋮----
"""Compatibility wrapper over ``vf_core.probe_webm_has_alpha``."""
⋮----
_kill_process_tree = kill_process_tree
⋮----
class _PersistentBrowserAdapter
⋮----
"""Adapt a persistent context to the browser calls renderers use.

    ``BrowserContext.new_page`` rejects the ``viewport`` kwarg that
    ``Browser.new_page`` accepts, so the viewport is applied with
    ``set_viewport_size`` right after page creation instead.
    """
⋮----
def __init__(self, context: Any) -> None
⋮----
def new_page(self, *, viewport: Any = None) -> Any
⋮----
page = self._context.new_page()
⋮----
def close(self) -> None
⋮----
chromium = playwright.chromium  # type: ignore[attr-defined]
args = ["--no-sandbox", "--disable-gpu"]
⋮----
# Playwright rejects --user-data-dir on launch(); a dedicated
# temp profile must go through launch_persistent_context.
context = chromium.launch_persistent_context(
⋮----
def _has_running_loop() -> bool
⋮----
class MotionBrowserSession
⋮----
"""One Playwright browser reused across multiple graphic renders.

    When entered from a thread with a running asyncio event loop
    (e.g. a FastMCP coroutine), launch, renders and close all run
    on a single dedicated worker thread -- the Playwright Sync API
    is not safe to drive from an event-loop thread. Without a
    running loop everything runs on the calling thread directly.
    """
⋮----
def __init__(self, *, browser_path: Path | None = None) -> None
⋮----
def _enter_sync(self) -> MotionBrowserSession
⋮----
executable = self._browser_path or find_windows_browser()
⋮----
playwright = self._playwright_cm.__enter__()
⋮----
def _exit_sync(self) -> None
⋮----
def _close_browser_and_profile(self) -> None
⋮----
def _call_on_session_thread(self, func: Any, *args: Any, **kwargs: Any) -> Any
⋮----
def __enter__(self) -> MotionBrowserSession
⋮----
def __exit__(self, *_exc: Any) -> bool
⋮----
executor = self._executor
⋮----
"""Render via worker thread when called inside an event loop."""
⋮----
# A shared session browser must stay on its creating thread.
⋮----
"""Render HTML frames to an atomic VP9 yuva420p WebM with real alpha."""
browser_path: Path | None = None
⋮----
browser_path = find_windows_browser()
⋮----
effective_fps = min(int(fps), 30)
dest = Path(output_webm).expanduser()
⋮----
dest = dest.with_suffix(".webm")
⋮----
temporary = dest.with_name(
total_frames = max(1, int(round(duration_sec * effective_fps)))
budget = _render_budget(total_frames, timeout_sec)
deadline = time.monotonic() + budget
progress = TaskProgress(
⋮----
def _check_deadline() -> None
⋮----
ffmpeg = find_ffmpeg()
page: Any = None
process: subprocess.Popen[bytes] | None = None
profile_dir: Path | None = None
stderr_file: Any = None
stderr_path: Path | None = None
⋮----
owns_browser = browser is None
playwright_cm = (
⋮----
profile_dir = Path(
browser = _launch_browser(
⋮----
page = browser.new_page(
⋮----
stderr_file = tempfile.NamedTemporaryFile(
stderr_path = Path(stderr_file.name)
process = subprocess.Popen(
⋮----
progress_step = min(
last_progress_at = time.monotonic()
⋮----
now = time.monotonic()
⋮----
last_progress_at = now
⋮----
png = page.screenshot(
⋮----
remaining = deadline - time.monotonic()
⋮----
return_code = process.wait(timeout=remaining)
⋮----
stderr_tail = b""
⋮----
stderr_tail = stderr_path.read_bytes()[-500:]
⋮----
probe = probe_media(temporary)
⋮----
@dataclass
class HtmlBatchRenderJob
⋮----
"""One HTML graphic in a persistent-browser batch render."""
⋮----
html_content: str
output_webm: Path
asset_id: str = ""
width: int = 1920
height: int = 1080
fps: int = 30
duration_sec: float = 3.0
⋮----
def _emit_batch_progress(callback: Any, event: dict[str, Any]) -> None
⋮----
except Exception:  # noqa: BLE001 - progress is best-effort
⋮----
probes: dict[str, MediaProbe] = {}
errors: dict[str, BaseException] = {}
session: MotionBrowserSession | None = None
browser = shared_browser
⋮----
session = MotionBrowserSession()
⋮----
browser = session.browser
⋮----
key = job.asset_id or str(index)
⋮----
started = time.monotonic()
⋮----
probe = _render_html_alpha_webm_sync(
⋮----
except BaseException as exc:  # noqa: BLE001 - per-item isolation
⋮----
"""Render a batch reusing ONE Chromium for the whole lote.

    Returns ``(probes, errors)`` keyed by ``asset_id`` (or index).
    Honors ``per_item_timeout_sec`` and ``cancel_event`` per item;
    the shared browser must stay on its creating thread (pass a
    ``MotionBrowserSession`` to reuse an already-open browser).
    """
⋮----
"""Capture scrolling via worker thread inside event loops."""
⋮----
"""Capture a scrolling web page screenshot sequence to MP4."""
⋮----
dest = Path(output_mp4).expanduser()
⋮----
dest = dest.with_suffix(".mp4")
⋮----
total_frames = max(1, int(round(duration_sec * fps)))
⋮----
profile_dir = Path(tempfile.mkdtemp(prefix="vf-motion-profile-"))
⋮----
moment = frame / float(fps)
⋮----
png = page.screenshot(type="png")
⋮----
def _worker_main(argv: list[str]) -> int
⋮----
"""Render one graphic in an isolated subprocess (``--worker``)."""
⋮----
spec = json.loads(Path(argv[1]).read_text(encoding="utf-8"))
⋮----
"""Render via a killable subprocess worker with a hard deadline.

    The worker owns its browser and FFmpeg child processes; on
    timeout the whole tree is killed via ``kill_process_tree`` so
    no Chromium/FFmpeg orphan survives.
    """
⋮----
total_frames = max(1, int(round(float(duration_sec) * effective_fps)))
budget = (
⋮----
spec_path = Path(raw) / "job.json"
stderr_path = Path(raw) / "worker.stderr.log"
⋮----
return_code = process.wait(timeout=budget)
⋮----
tail = stderr_path.read_bytes()[-2000:].decode(
````

## File: vf-audio/src/vf_audio/cli.py
````python
"""Command line interface for vf-audio."""
⋮----
from .mcp_server import (  # noqa: E402
⋮----
from .pipeline import replay_audio_project  # noqa: E402
⋮----
def _print(payload: dict[str, Any]) -> int
⋮----
def _read_items(raw: str) -> list[dict[str, Any]]
⋮----
path = Path(raw).expanduser()
⋮----
payload = json.loads(path.read_text(encoding="utf-8-sig"))
⋮----
payload = json.loads(raw)
⋮----
def main(argv: list[str] | None = None) -> int
⋮----
parser = argparse.ArgumentParser(prog="vf-audio")
subparsers = parser.add_subparsers(dest="command", required=True)
⋮----
cues_parser = subparsers.add_parser("suggest-cues")
⋮----
search_parser = subparsers.add_parser("search")
⋮----
apply_parser = subparsers.add_parser("apply")
⋮----
replay_parser = subparsers.add_parser("replay")
⋮----
cleanup_parser = subparsers.add_parser("cleanup-unused")
⋮----
render_parser = subparsers.add_parser("render")
⋮----
args = parser.parse_args(argv)
⋮----
providers = [
⋮----
music = _read_items(args.music)
music_tracks = (
sfx = _read_items(args.sfx)
⋮----
replayed = replay_audio_project(Path(args.job_state))
````

## File: vf-audio/src/vf_audio/ducking.py
````python
"""Speech intervals, smooth ducking keyframes and music loop segments."""
⋮----
"""Merge sentence bounds separated by pauses below the threshold.

    With a non-empty ``audio_envelope``, speech spans come from the
    edited RMS bins (real pauses at/below noise floor + 6 dB);
    the transcript is only the fallback when the envelope is absent.
    """
⋮----
derived = _speech_intervals_from_envelope(
⋮----
sentences = sorted(
intervals: list[tuple[float, float]] = []
⋮----
start = float(sentence.edited_start_sec)
end = float(sentence.edited_end_sec)
⋮----
merged: list[tuple[float, float]] = []
⋮----
clipped_start = max(0.0, start)
clipped_end = min(clip_duration_sec, end)
⋮----
def analyze_sfx_envelope(wav_path: Path) -> tuple[float, float]
⋮----
"""Return (leading_silence_sec, peak_offset_after_trim_sec).

    RMS 10 ms bins over the mono signal; silence floor is the 10th
    percentile + 8 dB. Silent input (peak <= -70 dBFS) returns
    ``(0.0, 0.0)``. Peak offset is measured from the trim point
    ``max(0, leading - 0.015)``.
    """
⋮----
except Exception:  # noqa: BLE001 - envelope is best-effort
⋮----
audio = np.asarray(audio, dtype=np.float64).reshape(-1)
⋮----
bin_len = max(1, int(round(sample_rate * 0.010)))
usable = (audio.size // bin_len) * bin_len
⋮----
frames = audio[:usable].reshape(-1, bin_len)
rms = np.sqrt(np.mean(frames * frames, axis=1))
db = np.maximum(20.0 * np.log10(np.maximum(rms, 1e-9)), -120.0)
⋮----
floor_db = float(np.percentile(db, 10))
threshold_db = floor_db + 8.0
bin_sec = bin_len / float(sample_rate)
active = [i for i, value in enumerate(db) if value > threshold_db]
⋮----
leading = active[0] * bin_sec
peak_bin = int(np.argmax(db))
trim_start = max(0.0, leading - 0.015)
peak_offset = max(0.0, peak_bin * bin_sec - trim_start)
⋮----
"""Speech spans from edited RMS bins above the noise floor."""
hop_sec = max(1, int(envelope.hop_ms)) / 1000.0
# Real pauses: bins at/below noise floor + 6 dB for >= 0.55 s
# split speech (shorter blips are merged back below).
threshold = float(envelope.noise_floor_db) + 6.0
raw: list[tuple[float, float]] = []
start: float | None = None
prev_end = 0.0
⋮----
bin_start = index * hop_sec
bin_end = bin_start + hop_sec
⋮----
start = bin_start
prev_end = bin_end
⋮----
start = None
⋮----
seg_start = max(seg_start, clip_start_sec)
seg_end = min(seg_end, clip_end_sec)
⋮----
# Pauses shorter than 0.90 s stay ducked (no pumping):
# base gain only returns after a real >= 0.90 s pause.
⋮----
# No rise into base gain in the last 0.50 s (fadeout zone).
⋮----
"""Build strictly increasing MLT volume keyframes for one clip."""
⋮----
duration_frames = max(
effective_intervals = speech_intervals
⋮----
envelope_intervals = _speech_intervals_from_envelope(
⋮----
effective_intervals = envelope_intervals
relative = [
intervals = _merge_relative_intervals(
# Unified anti-pumping (envelope and sentence paths alike):
# pauses shorter than 0.90 s stay ducked, so the bed only
# returns to base gain after a real >= 0.90 s pause (leaving a
# >= 0.25 s plateau after the ramps).
merged_unified: list[tuple[float, float]] = []
⋮----
intervals = merged_unified
⋮----
# Never rise inside the final 0.50 s (fadeout zone).
⋮----
points: list[tuple[float, float]] = []
⋮----
envelope_lo = min(float(base_gain_db), float(duck_gain_db))
envelope_hi = max(float(base_gain_db), float(duck_gain_db))
⋮----
def add(moment: float, db: float) -> None
⋮----
clamped = max(0.0, min(clip_duration_sec, moment))
bounded_db = max(envelope_lo, min(envelope_hi, float(db)))
⋮----
initial_db = (
⋮----
up_end = end + ramp_up_sec
⋮----
up_end = min(
up_end = min(up_end, clip_duration_sec)
⋮----
elevated = min(float(base_gain_db), float(duck_gain_db) + 4.5)
boundaries = [
⋮----
rel = float(breath) - clip_timeline_start_sec
⋮----
# No breath envelope near a pause transition: the
# natural ramp already handles those edges smoothly.
⋮----
# Symmetric smooth envelope: ramp in 0.35 s, plateau
# 0.40 s at the elevated level, ramp out 0.35 s.
⋮----
keyframes: list[dict[str, object]] = []
⋮----
frame_offset = min(
entry: dict[str, object] = {
⋮----
"""Split a music bed into consecutive non-overlapping segments.

    With an fps given, the usable loop length is floored to whole
    frames (``floor(duration * fps) / fps``) so segment durations
    rounded to frames never exceed the prepared asset.
    """
⋮----
total = end_sec - start_sec
fade = max(0.0, loop_fade_sec)
effective_duration = track_duration_sec
⋮----
fps = fps_num / fps_den
usable_frames = math.floor(track_duration_sec * fps)
effective_duration = max(0.2, usable_frames / fps)
⋮----
segments: list[tuple[float, float, float, float]] = []
cursor = start_sec
index = 0
⋮----
segment_end = min(end_sec, cursor + effective_duration)
segment_duration = segment_end - cursor
effective_fade = min(fade, segment_duration)
fade_in = effective_fade if index > 0 else 0.0
fade_out = (
⋮----
cursor = segment_end
⋮----
"""Alternate >=2 tracks across a window with crossfade joints.

    Returns ``(track_index, seg_start, seg_end, fade_in, fade_out)``
    tuples: strictly sequential, non-overlapping; the joint between
    tracks gets ``crossfade_sec / 2`` fade-out + fade-in. Within a
    track span the audio loops at its (frame-floored) duration.
    """
durations = [max(0.21, float(d)) for d in track_durations_sec]
⋮----
total = total_end_sec - total_start_sec
span = total / len(durations)
half_fade = max(0.0, float(crossfade_sec)) / 2.0
segments: list[tuple[int, float, float, float, float]] = []
⋮----
span_start = total_start_sec + track_index * span
span_end = total_end_sec if track_index == len(durations) - 1 else span_start + span
effective = duration
⋮----
effective = max(0.2, math.floor(duration * fps) / fps)
cursor = span_start
⋮----
seg_end = min(span_end, cursor + effective)
fade_in = half_fade if (
fade_out = half_fade if (
⋮----
cursor = seg_end
````

## File: vf-captions/src/vf_captions/aligner.py
````python
"""Optional CTC word alignment for selected caption ranges."""
⋮----
MODEL_ID = "lgris/wav2vec2-large-xlsr-open-brazilian-portuguese-v2"
ALIGNER_PAD_SEC = 0.15
DELIMITER = "|"
CACHE_FILENAME = "aligned_captions_cache.json"
AlignMode = Literal["off", "auto", "ctc"]
⋮----
_PT_DIGITS = (
_PT_TENS = {
⋮----
def _dependencies_available() -> bool
⋮----
def aligner_status() -> dict[str, Any]
⋮----
"""Report optional CTC aligner availability without loading a model."""
torch_ok = importlib.util.find_spec("torch") is not None
transformers_ok = (
cuda = False
torch_version = ""
⋮----
cuda = bool(torch.cuda.is_available())
torch_version = str(getattr(torch, "__version__", ""))
⋮----
torch_ok = False
⋮----
ok = torch_ok and transformers_ok
result: dict[str, Any] = {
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
delimiter_raw = vocab.get(DELIMITER)
delimiter_id = (
⋮----
normalized = _normalize_word_for_ctc(word)
word_ids: list[int] = []
⋮----
token_id = _ctc_char_id(character, vocab, blank_id)
⋮----
"""Vectorized NumPy Viterbi; one frame span per CTC token."""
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
"""Map token spans to relative word spans, interpolating empties."""
⋮----
frame_spans: list[tuple[int, int] | None] = []
⋮----
indices = [
⋮----
known_starts = [
result: list[tuple[float, float]] = []
previous_end = 0
⋮----
previous_end = span[1]
⋮----
next_start = total_frames
⋮----
next_start = later
⋮----
end_frame = max(previous_end, next_start)
⋮----
previous_end = end_frame
⋮----
def _even_spans(word_count: int) -> list[tuple[float, float]]
⋮----
def _resolve_device(device: str) -> str
⋮----
def _move_inputs_to_device(inputs: Any, device: Any) -> Any
⋮----
move = getattr(inputs, "to", None)
⋮----
class _CtcWordAligner
⋮----
def __init__(self, model_id: str, *, device: str = "auto") -> None
⋮----
feature_extractor = Wav2Vec2FeatureExtractor.from_pretrained(
tokenizer = Wav2Vec2CTCTokenizer.from_pretrained(model_id)
⋮----
def _sync_device_used(self) -> None
⋮----
parameters = getattr(self.model, "parameters", None)
⋮----
first = next(iter(parameters()), None)
⋮----
actual = getattr(first, "device", None)
⋮----
def _infer_log_probs(self, audio: np.ndarray, sample_rate: int) -> Any
⋮----
torch = self.torch
inputs = self.processor(
inputs = _move_inputs_to_device(inputs, self.device)
⋮----
logits = self.model(**inputs).logits[0]
⋮----
duration = len(audio) / sample_rate if sample_rate > 0 else 0.0
⋮----
tokenizer = self.processor.tokenizer
vocab = tokenizer.get_vocab()
blank_raw = getattr(tokenizer, "pad_token_id", None)
blank_id = (
⋮----
log_probs = self._infer_log_probs(audio, sample_rate)
⋮----
token_spans = _viterbi_align_tokens(
shape_frames = int(np.asarray(log_probs).shape[0])
total_frames = (
⋮----
relative = _even_spans(len(words))
⋮----
relative = _aggregate_word_spans(
⋮----
ffmpeg = find_ffmpeg()
⋮----
offset = sentence.edited_start_sec - sentence.source_start_sec
words: list[EditedWord] = []
previous_end = 0.0
⋮----
span_start = min(max(0.0, span_start), window_duration)
span_end = min(max(span_start, span_end), window_duration)
source_start = window_start + span_start
source_end = window_start + span_end
⋮----
source_end = min(
source_start = min(source_start, source_end)
source_end = max(source_end, source_start)
edited_start = max(
edited_end = min(
⋮----
previous_end = edited_end
⋮----
text = " ".join(word.word for word in sentence.words)
payload = json.dumps(
⋮----
def _load_cache(path: Path) -> dict[str, Any]
⋮----
payload = json.loads(path.read_text(encoding="utf-8"))
⋮----
def _write_cache(path: Path, payload: dict[str, Any]) -> None
⋮----
temporary = path.with_name(
⋮----
def _default_cache_dir() -> Path
⋮----
CUT_MATCH_TOLERANCE_SEC = 1.0
CUT_SAMPLE_RATE = 48000
⋮----
def _cut_word_key(text: str) -> str
⋮----
folded = _fold_text(text.strip())
⋮----
"""Load vf-cut ``aligned_words.json`` entries as (key, start, end).

    Returns ``(pool, status)`` where status is a reuse_reason for the
    empty-pool cases (not found / invalid JSON); tolerant by contract:
    normal CTC alignment proceeds untouched on an empty pool.
    """
⋮----
candidate = Path(path).expanduser()
⋮----
payload = json.loads(candidate.read_text(encoding="utf-8-sig"))
⋮----
entries = payload.get("entries")
⋮----
entries = payload
pool: list[tuple[str, float, float]] = []
⋮----
value = value["entries"]
⋮----
text = item.get("text")
⋮----
start = item.get("start_sample")
end = item.get("end_sample")
⋮----
start_sec = float(start) / CUT_SAMPLE_RATE
end_sec = float(end) / CUT_SAMPLE_RATE
⋮----
# Short-relative format written by vf-shorts:
# edited_start_sec/edited_end_sec in seconds.
es = item.get("edited_start_sec")
ee = item.get("edited_end_sec")
⋮----
start_sec = float(es)
end_sec = float(ee)
⋮----
"""Spans (relative to ``window_start``) when every word matches."""
spans: list[tuple[float, float]] = []
chosen: list[int] = []
taken: set[int] = set()
⋮----
key = _cut_word_key(word.word)
best_index: int | None = None
best_cost = CUT_MATCH_TOLERANCE_SEC * 2 + 1.0
⋮----
start_diff = abs(start - word.source_start_sec)
end_diff = abs(end - word.source_end_sec)
⋮----
cost = start_diff + end_diff
⋮----
best_cost = cost
best_index = pool_index
⋮----
"""Sentence-level reuse by normalized token sequence.

    Covers cache entries whose source clock no longer matches the
    sentence (trim/excision/shorts): an exact contiguous run is
    preferred (closest in time wins); otherwise a fuzzy run
    (``SequenceMatcher >= 0.85`` within +/-15 s, or any position
    when the sentence has >= 4 words and its run is unique in the
    pool) is accepted. Spans are delta-shifted onto the sentence
    source clock so the caller maps them to edited time.
    """
keys = [_cut_word_key(word.word) for word in sentence.words]
count = len(keys)
⋮----
pool_keys = [entry[0] for entry in pool]
⋮----
def is_free(start: int) -> bool
⋮----
by_window = index_cache.get(count)
⋮----
by_window = {}
⋮----
window = tuple(pool_keys[start : start + count])
⋮----
exact_runs = [
⋮----
chosen: int | None = None
⋮----
chosen = min(
⋮----
occurrences = sum(
unique_long = count >= 4 and occurrences == 1
best_ratio = 0.0
best_distance = 0.0
⋮----
distance = abs(pool[start][1] - sentence.source_start_sec)
⋮----
ratio = SequenceMatcher(
⋮----
best_ratio = ratio
best_distance = distance
chosen = start
⋮----
shift = sentence.words[0].source_start_sec - pool[chosen][1]
spans = [
⋮----
"""Recede word ends that live in trailing silence (RMS 10 ms bins).

    Targets the sentence-final word and any word longer than 0.9 s:
    when the tail of the word span is continuous silence
    (``>= 120 ms`` at or below ``floor + 8 dB``), the end moves back
    to the last active bin plus ``release_sec`` (never more than
    0.15 s past the acoustic end). Silent/missing audio keeps the
    original timings untouched.
    """
result = list(words)
⋮----
audio = np.asarray(audio_16k, dtype=np.float64).reshape(-1)
⋮----
bin_len = max(1, int(round(sample_rate * 0.010)))
usable = (audio.size // bin_len) * bin_len
⋮----
frames = audio[:usable].reshape(-1, bin_len)
rms = np.sqrt(np.mean(frames * frames, axis=1))
db = np.maximum(20.0 * np.log10(np.maximum(rms, 1e-9)), -120.0)
floor_db = float(np.percentile(db, 10))
threshold_db = floor_db + 8.0
bin_sec = bin_len / float(sample_rate)
targets = {len(result) - 1}
⋮----
word = result[index]
start_rel = word.source_start_sec - window_start_sec
end_rel = word.source_end_sec - window_start_sec
⋮----
first_bin = max(0, int(math.floor(start_rel / bin_sec)))
end_bin = min(
⋮----
tail_bins = 0
cursor = end_bin - 1
⋮----
last_active = cursor
⋮----
active_end_rel = (last_active + 1) * bin_sec
new_end_rel = min(
new_source_end = window_start_sec + new_end_rel
new_source_end = max(
⋮----
delta = word.source_end_sec - new_source_end
new_edited_end = max(
⋮----
"""Pull chunk words out of trailing silence (edited clock).

    Covers the last word of every chunk (linger-capped) and any
    internal word longer than 0.75 s (receded to last active bin
    + 0.10 s). Returns ``(chunks, clamped_chunk_count)``. Uniform
    audio (silence or steady tone) leaves timings untouched.
    """
result = list(chunks)
⋮----
db = np.asarray(envelope_db, dtype=np.float64).reshape(-1)
⋮----
bin_sec = 0.010
⋮----
audio = np.asarray(
⋮----
db = np.maximum(
⋮----
linger = min(float(tail_linger_sec), 0.14)
clamped_chunks = 0
⋮----
chunk_clamped = False
⋮----
is_last = index == len(chunk.words) - 1
duration = word.end_sec - word.start_sec
⋮----
first_bin = max(
⋮----
last_active_end = (cursor + 1) * bin_sec
release = linger if is_last else 0.10
new_end = min(
⋮----
chunk_clamped = True
⋮----
"""Optionally align selected sentences against the source video with CTC.

    A custom ``model_loader`` must return an object exposing
    ``align_words(audio, sample_rate, words)`` returning spans in seconds
    relative to the extracted audio window. When
    ``cut_aligned_words_path`` points at a vf-cut
    ``aligned_words.json``, sentences whose words all match cached
    48 kHz timings (normalized text, ±0.5 s) are reused directly and
    skip the CTC forward pass; ``reused_cut_alignments`` counts them.
    """
⋮----
windows = list(ranges) or [(0.0, transcript.edited_duration_sec)]
sentences = [
⋮----
pool_reuse_reason = pool_status or (
reused_spans: dict[int, list[tuple[float, float]]] = {}
pool_index_cache: dict[int, dict[tuple[str, ...], list[int]]] = {}
used_pool: set[int] = set()
intersecting: list[int] = []
embedded_ctc: set[int] = set()
⋮----
window_start = max(
spans = _cut_reuse_spans(
⋮----
def _apply_reused() -> EditedTranscript
⋮----
original = transcript.sentences[reused_index]
reused_window_start = max(
aligned_reused = _aligned_sentence(
⋮----
total_reused = len(reused_spans) + len(embedded_ctc)
⋮----
# Cache only covers part of the requested sentences (trimmed
# clips): CTC/cache will complete the rest below.
pool_reuse_reason = "cut_cache_only_covers_trimmed_clips"
⋮----
clamped = _clamp_words_to_speech_end(
⋮----
wav_path = Path(handle.name)
⋮----
except Exception:  # noqa: BLE001 - clamp is best-effort
⋮----
source = Path(source_video).expanduser()
⋮----
aligner = (
⋮----
device_used = str(getattr(aligner, "device_used", "cpu"))
⋮----
resolved_cache_dir = (
cache_path = resolved_cache_dir / CACHE_FILENAME
cache = _load_cache(cache_path)
cache_dirty = False
⋮----
progress_dir = (
task_progress = TaskProgress(
align_deadline = time.monotonic() + (
processed = 0
aligned = 0
reused_applied = 0
⋮----
window_end = sentence.source_end_sec + ALIGNER_PAD_SEC
duration = window_end - window_start
⋮----
reused = reused_spans.get(index)
⋮----
key = _cache_key(MODEL_ID, sentence)
cached = cache.get(key)
spans: list[tuple[float, float]] | None = None
⋮----
raw_spans = cached.get("spans")
⋮----
spans = None
fresh_audio: tuple[Any, int] | None = None
⋮----
fresh_audio = (audio, sample_rate)
spans = aligner.align_words(
⋮----
cache_dirty = True
⋮----
updated = transcript.model_copy(update={"sentences": sentences})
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
"""Snap event edges to whole centiseconds, strictly monotonic.

    Guarantees ``start_cs >= prev_end_cs`` and
    ``end_cs >= start_cs + 1`` for every consecutive pair, so no
    zero-length or overlapping Dialogue survives float rounding.
    """
quantized: list[tuple[float, float, str, str]] = []
prev_end_cs = 0
⋮----
start_cs = max(int(round(start * 100)), prev_end_cs)
end_cs = max(int(round(end * 100)), start_cs + 1)
⋮----
prev_end_cs = end_cs
⋮----
"""Extend previous chunk tails across small gaps (zero blink)."""
⋮----
gap = events_cs[next_first][0] - events_cs[prev_last][1]
⋮----
"""Word events with exact centisecond contiguity inside chunks.

    ``end_cs[i] == start_cs[i+1]`` for every intra-chunk pair, and
    ``\fad`` is emitted only on the first event of an isolated
    block (silence > bridge gap before it) — never on continuous
    transitions, which pulse opacity and made captions blink.
    """
bridge_gap_cs = max(0, int(round(float(bridge_gap_sec) * 100)))
events_cs: list[list] = []
ranges: list[tuple[int, int]] = []
last_end_cs = 0
prev_chunk_end_cs = 0
⋮----
lines = _line_groups(chunk)
starts_cs: list[int] = []
⋮----
raw_start = (
cs = max(int(round(raw_start * 100)), last_end_cs)
⋮----
cs = max(cs, starts_cs[-1] + 1)
⋮----
gap_before = (
isolated = gap_before is None or gap_before > bridge_gap_cs
first_event = len(events_cs)
⋮----
start_cs = starts_cs[index]
⋮----
end_cs = starts_cs[index + 1]
⋮----
raw_end = min(
end_cs = max(
rendered_lines: list[str] = []
⋮----
parts: list[str] = []
⋮----
text = _rendered_word(word, chunk)
⋮----
color = chunk.preset.active_ass_color
scale = chunk.preset.active_scale_pct
⋮----
pop = min(scale + 2, 108)
⋮----
color = chunk.preset.primary_ass_color
⋮----
event_text = "\\N".join(rendered_lines)
⋮----
event_text = "{\\fad(50,30)}" + event_text
⋮----
event_text = "{\\an8}" + event_text
⋮----
last_end_cs = end_cs
⋮----
prev_chunk_end_cs = events_cs[-1][1]
⋮----
events = [
⋮----
lines: list[str] = []
⋮----
centis = max(
⋮----
event_text = "\\N".join(lines)
start_cs = max(
⋮----
raw_end = max(
end_cs = max(int(round(raw_end * 100)), start_cs + 1)
index = len(events_cs)
⋮----
prev_chunk_end_cs = end_cs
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
font_name = resolve_installed_font(preset)
⋮----
events = _karaoke_events(
⋮----
events = _active_word_events(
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
ass_text = render_ass(chunks, highlight_mode, animate=animate)
srt_text = render_srt(chunks)
⋮----
def validate_ass_file(path: Path) -> bool
⋮----
text = Path(path).read_text(encoding="utf-8-sig")
⋮----
required = (
````

## File: vf-captions/src/vf_captions/models.py
````python
"""Pydantic contracts for selective caption generation."""
⋮----
CaptionMode = Literal["full", "first_30s", "smart", "ranges"]
⋮----
class SmartCaptionMoment(BaseModel)
⋮----
model_config = ConfigDict(extra="forbid")
⋮----
start_sec: float = Field(ge=0.0)
end_sec: float = Field(gt=0.0)
score: float
is_hook: bool = False
preset: str = ""
text: str = ""
signals: list[str] = Field(default_factory=list)
caption_size: CaptionSize | None = None
caption_position: CaptionPosition | None = None
⋮----
@model_validator(mode="after")
    def _check_bounds(self) -> SmartCaptionMoment
⋮----
class CaptionRange(BaseModel)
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
avoid_bottom_overlap: bool = False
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
caption_size: CaptionSize = "pequena"
caption_position: CaptionPosition = "bottom"
sizes_used: list[str] = Field(default_factory=list)
caption_mode: CaptionMode = "full"
highlight_mode: Literal["active_word", "karaoke_fill"] = "active_word"
tail_linger_sec: float = Field(default=0.22, ge=0.0)
timing_offset_ms: int = 0
selected_moments: list[SmartCaptionMoment] = Field(
range_presets: list[dict[str, Any]] = Field(default_factory=list)
reused_cut_alignments: int = Field(default=0, ge=0)
reused_cut_alignments_unit: str = "sentences"
reused_cut_words_count: int = Field(default=0, ge=0)
selection_diff: list[dict[str, Any]] = Field(default_factory=list)
collision_shifts: int = Field(default=0, ge=0)
clamped_chunks_count: int = Field(default=0, ge=0)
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
alignment_applied: bool = False
aligned_sentences: int = Field(default=0, ge=0)
⋮----
reuse_reason: str = ""
effective_tail_linger_sec: float = Field(default=0.0, ge=0.0)
tail_linger_note: str = ""
warnings: list[str] = Field(default_factory=list)
⋮----
alignment_reason: str = ""
````

## File: vf-motion/src/vf_motion/cli.py
````python
"""Command line interface for vf-motion."""
⋮----
from .mcp_server import (  # noqa: E402
⋮----
def _print(payload: dict[str, Any]) -> int
⋮----
def _read_json(raw: str) -> Any
⋮----
path = Path(raw).expanduser()
⋮----
def main(argv: list[str] | None = None) -> int
⋮----
parser = argparse.ArgumentParser(prog="vf-motion")
subparsers = parser.add_subparsers(dest="command", required=True)
⋮----
health_parser = subparsers.add_parser("health")
⋮----
locate_parser = subparsers.add_parser("locate-phrase")
⋮----
camera_fx_parser = subparsers.add_parser("suggest-camera-fx")
⋮----
graphic_parser = subparsers.add_parser("render-graphic")
⋮----
scroll_parser = subparsers.add_parser("capture-web-scroll")
⋮----
apply_parser = subparsers.add_parser("apply")
⋮----
review_parser = subparsers.add_parser("apply-review")
⋮----
status_parser = subparsers.add_parser("status")
⋮----
cancel_parser = subparsers.add_parser("cancel")
⋮----
render_parser = subparsers.add_parser("render")
⋮----
args = parser.parse_args(argv)
⋮----
params = _read_json(args.params)
⋮----
items = _read_json(args.items)
````

## File: recipes/shorts.md
````markdown
# Shorts — `/shorts`

Três Shorts 9:16 distintos a partir do vídeo longo, sem MP4 automático.

Reuso global (antes de decupar): rode `vf-core cache-status <video>`
(ou `cut_reuse_or_status`) — havendo decupagem verificada no
`_vf_cache/` do vídeo, clone direto via `vf-core clone-base-job`
(**zero re-execução de Whisper**; um Whisper só por vídeo entre
todos os projetos); só rode o `vf-cut` completo sem cache ou
para ajuste pedido na decupagem.

## Ativação

Digite `/shorts` ou peça *"corta 3 shorts do vídeo na pasta raiz"*.

## Fluxo

1. Se ainda não houver job do vídeo longo, rode `/decupar` (receita
   `vf-cut`) para obter `job_state_path`, `BaseTimeline` e
   `EditedTranscript`. No plano final do vídeo longo, use
   `align_scope="all_kept"` para o `aligned_words.json` propagado
   aos Shorts cobrir todos os clipes mantidos. Com
   `scene_map.json` no job (de `vf-core scene-map`), o tracking
   reutiliza as medições de rosto/tela sem re-rodar OpenCV.
2. `shorts_health` → `shorts_suggest_hooks(max_hooks=5)` e escolha
   **3 ganchos distintos** (se o vídeo for curto demais para 3 janelas sem
   sobreposição, avise explicitamente e gere quantas couberem).
3. Crie os três projetos com `shorts_create` usando
   `generate_qa_sheet=True` (cada Short gera seu
   `qa_contact_sheet.png` vertical 9:16):
   - `short_01/short_01.kdenlive` com `layout="full_face"`;
   - `short_02/short_02.kdenlive` com `layout="split_screen"` usando um
     B-roll da etapa de vídeo longo em `bottom_media_path` (`.mp4` ou
     `.mkv`; `bottom_fit_mode="cover"`, metade inferior 100% preenchida);
   - `short_03/short_03.kdenlive` com `layout="screen_speaker_split"`
     (cabeça/ombros na metade superior com crop seguro `tight_head` —
     rosto inteiro, nunca cortado na borda — e a tela apresentada na
     inferior: mesma fonte recortada longe da facecam de canto ou
     `bottom_media_path`; `bottom_fit_mode="blur_bg"` compõe fundo
     desfocado quando a mídia inferior não for 16:9). Sem
   `bottom_media_path`, a V2 espelha **cada segmento decupado** da
   V1 (sincronia tela/apresentador mantida após cada corte) e o
   crop do apresentador é por segmento.
   Os três layouts (`full_face`, `split_screen`,
   `screen_speaker_split`) usam `compute_safe_face_crop`: 100% da
   caixa facial (`bw`/`bh`) dentro do crop, sem corte na borda.
   Confira `tracking_method`/`speaker_cx_median`/`warnings` de cada um
   (`face_tracking_fallback_centered` quando centrado; `speaker_x_hint`
   força `manual_hint`) e o diagnóstico `segment_tracking`
   (`reason`, `mean_luma`, `frames_decoded`, `suggested_speaker_x_hint`).
4. Para cada Short, rode `captions_generate(..., caption_mode="full",
   preset="opus_punch", align_words="auto"` e, opcionalmente,
   `theme="bernardes_ai"` ou `channel_profile="bernardes_ai"`) sobre o
   `job_state_path`
   daquele Short (reusa o alinhamento CTC propagado pelo
   `vf-shorts` — confira `reused_cut_alignments >= 1`), atualizando
   cada `short_0X.kdenlive` **no lugar** (in-place) com legendas 9:16.

## Entrega

Mostre os 3 caminhos `.kdenlive` (`short_01`, `short_02`, `short_03`),
seus `SHORTS_UPLOAD.md` (título/descrição/hashtags prontos)
e os `qa_contact_sheet.png` de cada um (**inspecione visualmente**
cada contact sheet antes do relatório),
layout e janela de cada um, e só então pergunte se quer render opt-in via
`shorts_render`. Nenhum `.mp4` é gerado automaticamente.

## Organização final

Rode `vf-core organize-output <pasta-do-projeto>`: a raiz mantém
apenas `.kdenlive` (e `.mp4` opt-in) finais — todo o restante
vive em `_dados/`. Inspecione visualmente o `_dados/relatorios/qa_contact_sheet.png` (apresentador
centralizado nos Shorts) antes do relatório. Para o cache compartilhado,
`vf-cut reuse-or-status <video>` e `vf-core cache-status <video>` mostram o
reuso sem rodar Whisper de novo; rode `vf-core cache-prune <dir-do-cache>`
para expirar entradas antigas/excedentes do `_vf_cache/`.
````

## File: vf-broll/src/vf_broll/models.py
````python
"""Pydantic contracts for vf-broll."""
⋮----
FitMode = Literal["auto", "cover", "blur_bg", "custom_bg"]
KenBurnsMotion = Literal[
BrollKind = Literal["video", "image"]
BrollProvider = Literal[
⋮----
class BrollCandidate(BaseModel)
⋮----
model_config = ConfigDict(extra="forbid")
⋮----
candidate_id: str = Field(min_length=1)
kind: BrollKind
provider: BrollProvider
title: str = ""
creator: str = ""
license: str = "unknown"
license_version: str = ""
relevance_score: float = Field(default=0.0, ge=0.0, le=1.0)
attribution_required: bool = False
download_location: str = ""
source_url: str = ""
download_url: str = ""
local_path: str = ""
width: int = Field(default=0, ge=0)
height: int = Field(default=0, ge=0)
duration_sec: float = Field(default=0.0, ge=0.0)
query: str = ""
⋮----
class BrollSlotSuggestion(BaseModel)
⋮----
start_sec: float = Field(ge=0.0)
end_sec: float = Field(gt=0.0)
spoken_context: str = ""
suggested_queries: list[str] = Field(
recommended_kind: BrollKind = "video"
suggested_motion: KenBurnsMotion = "zoom_in"
score: float = 0.0
signals: list[str] = Field(default_factory=list)
anchor_word: str = ""
anchor_word_sec: float = 0.0
covered_text: str = ""
transition: Literal["auto", "fade", "cut"] = "auto"
⋮----
@model_validator(mode="after")
    def _check_bounds(self) -> BrollSlotSuggestion
⋮----
class BrollPlacement(BaseModel)
⋮----
asset_id: str = Field(
candidate_id: str = ""
⋮----
kind: BrollKind = "video"
start_sec: float = Field(default=0.0, ge=0.0)
end_sec: float = Field(default=0.0, ge=0.0)
source_in_sec: float = Field(default=0.0, ge=0.0)
motion: KenBurnsMotion = "zoom_in"
zoom_factor: float = Field(default=1.06, ge=1.0, le=1.18)
fade_in_sec: float = Field(default=0.20, ge=0.0, le=1.0)
fade_out_sec: float = Field(default=0.20, ge=0.0, le=1.0)
⋮----
z_hint: int = Field(default=10, ge=1, le=35)
approved: bool = True
⋮----
provider: str = "local"
⋮----
fit_mode: FitMode = "auto"
background_image_path: str = ""
⋮----
anchor_word_sec: float | None = None
⋮----
anchor_phrase: str = ""
duration_sec: float | None = Field(default=None, gt=0.0)
alternatives: list[dict[str, Any]] = Field(default_factory=list)
⋮----
@model_validator(mode="after")
    def _check_bounds(self) -> BrollPlacement
⋮----
# Bounds are resolved at apply time via locate_phrase;
# explicit bounds, when given, must still be valid.
⋮----
class BrollApplyResult(BaseModel)
⋮----
output_dir: str = ""
kdenlive_path: str = ""
manifest_path: str = ""
review_html_path: str = ""
job_state_path: str = ""
placement_count: int = Field(default=0, ge=0)
approved_count: int = Field(default=0, ge=0)
warnings: list[str] = Field(default_factory=list)
duplicate_sources: list[str] = Field(default_factory=list)
````

## File: vf-captions/src/vf_captions/chunker.py
````python
"""Selective word-range chunking for karaoke captions."""
⋮----
MIN_WORD_SEC = 0.06
MIN_WORD_CS_SEC = 0.01
MAX_LAST_WORD_EXTENSION_SEC = 0.45
CHUNK_TAIL_EPS_SEC = 0.02
RANGE_TAIL_EPS_SEC = 0.35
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
"""Merge ASR-split hyphenated tokens, preserving the joined span."""
merged: list[tuple[str, float, float]] = []
index = 0
items = list(words)
⋮----
words = _merge_hyphen_tokens(_sentence_words(sentence))
⋮----
delta = timing_offset_ms / 1000.0
shifted = [
upper_cap = edited_duration_sec
⋮----
upper_cap = max(
⋮----
sentence_end = sentence.edited_end_sec + delta
⋮----
extended = min(
⋮----
last_end = extended
⋮----
extended = min(last_start + min_last_word_sec, upper_cap)
⋮----
stretched_cap = last_start + max(
⋮----
last_end = max(last_start + MIN_WORD_SEC, stretched_cap)
⋮----
repaired: list[tuple[str, float, float]] = []
previous_end = 0.0
⋮----
start = max(start, previous_end)
start = min(start, edited_duration_sec)
end = max(end, start + MIN_WORD_SEC)
⋮----
next_start = shifted[index + 1][1]
end = min(end, max(start + MIN_WORD_CS_SEC, next_start))
end = min(end, edited_duration_sec)
⋮----
end = min(edited_duration_sec, start + MIN_WORD_CS_SEC)
⋮----
previous_end = end
⋮----
def _correction_token(token: str) -> str
⋮----
"""Replace ASR phrases case-insensitively, preserving word spans.

    A multi-word source (``"team minis"``) merges into the replacement
    span ``[first.start, last.end]``; a multi-word replacement splits
    that span evenly across its tokens, keeping monotonic timings.
    """
⋮----
patterns: list[tuple[list[str], str]] = []
⋮----
source_tokens = [
⋮----
corrected: list[tuple[str, float, float]] = []
⋮----
matched = False
⋮----
width = len(source_tokens)
window = words[index : index + width]
⋮----
span_start = window[0][1]
span_end = window[-1][2]
⋮----
replacement_words = replacement.split()
share = (span_end - span_start) / len(replacement_words)
⋮----
matched = True
⋮----
selected: list[
⋮----
next_sentence_start = (
repaired = _repair_sentence_words(
repaired = _apply_text_corrections(repaired, text_corrections)
⋮----
midpoint = (start + end) / 2.0
chosen = _chosen_range(midpoint, ranges)
⋮----
style = resolve_preset(
effective_size: CaptionSize = (
effective_position: CaptionPosition = (
sized = apply_size_and_position(
overridden = _apply_overrides(
⋮----
overridden = apply_theme_to_preset(overridden, theme)
⋮----
normalised: list[
⋮----
next_start = selected[index + 1][1]
⋮----
end = start + MIN_WORD_CS_SEC
⋮----
"""Extend chunk tails; return ``(clamped, reason)`` when limited."""
⋮----
clamped = False
clamp_reason = ""
⋮----
next_limit = (
limit = min(next_limit, edited_duration_sec)
⋮----
active = _active_tail_range(chunk, ranges)
⋮----
limit = min(limit, active.end_sec + RANGE_TAIL_EPS_SEC)
desired = chunk.end_sec + tail_linger_sec
target = min(limit, desired)
⋮----
clamped = True
⋮----
clamp_reason = "range_end"
⋮----
clamp_reason = "edited_duration"
⋮----
clamp_reason = "next_chunk_gap"
⋮----
def _apply_last_word_ceiling(chunks: list[CaptionChunk]) -> None
⋮----
"""Cap word durations at the physical anti-stuck ceiling.

    Applies to every word followed by silence (>= 0.40 s gap) or
    ending a chunk: ``max(0.45, min(1.25, len*0.11 + 0.22))`` s.
    Also guarantees ``chunk.end_sec <= last_word.end_sec + 0.12``.
    """
⋮----
is_last = index == len(chunk.words) - 1
gap_after = (
⋮----
cap = max(
⋮----
last = chunk.words[-1]
⋮----
_PUNCT_ONLY = {",", ".", ";", ":", "!", "?"}
⋮----
def _capitalize_first_token(text: str) -> str
⋮----
"""Capitalize a lowercase first token, preserving brands.

    Tokens with digits (``n8n``) or a camelCase second character
    (``iPhone``) and all-caps acronyms are left untouched.
    """
⋮----
def _hygiene_chunk(chunk: CaptionChunk) -> CaptionChunk
⋮----
"""Collapse spaces, glue loose punctuation, capitalize start."""
texts: list[str] = []
⋮----
cleaned = " ".join(word.text.split())
cleaned = re.sub(r"\s+([,.;:!?])", r"\1", cleaned)
⋮----
kept_words = chunk.words[: len(texts)]
new_words = [
⋮----
"""Filter transcript words by ranges and group them into caption chunks."""
project_width = width or transcript.width
project_height = height or transcript.height
explicit_ranges = bool(ranges)
parsed_ranges = _normalise_ranges(ranges)
⋮----
parsed_ranges = [
selected = _selected_words(
requested_tail_linger_sec = float(tail_linger_sec)
effective_tail_linger_sec = min(
normalised = _normalise_words(selected)
⋮----
chunks: list[CaptionChunk] = []
current_words: list[CaptionWordTiming] = []
current_style: CaptionStylePreset | None = None
current_size: CaptionSize = "pequena"
current_position: CaptionPosition = "bottom"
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
current_size = size
current_position = position
separator = 1 if line_words > 0 else 0
line_too_long = (
⋮----
covers_all = (
⋮----
chunks = [_hygiene_chunk(chunk) for chunk in chunks]
capped_by_max = (
⋮----
reason = "max_0.25" if capped_by_max and not gap_clamped else gap_reason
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
def _read_transcript(path: Path) -> EditedTranscript
⋮----
loaded = load_job_transcript(job_state_path)
⋮----
job_path = Path(job_state_path).expanduser()
job = read_json_model(job_path, JobState)
raw = transcript_path or job.edited_transcript_path
⋮----
path = Path(raw).expanduser()
⋮----
path = job_path.parent / path
⋮----
video = Path(video_path).expanduser().resolve()
⋮----
@tool_guard
def captions_health_impl(work_dir: str = "") -> dict[str, Any]
⋮----
"""Report FFmpeg, melt, NVENC, fonts, ASR and package versions."""
⋮----
@mcp.tool
def captions_health(work_dir: str = "") -> dict[str, Any]
⋮----
"""List the five elegant caption presets by orientation."""
presets = list_presets(
⋮----
"""Generate a Kdenlive-first caption project without intermediate MP4."""
result = generate_captions_project(
⋮----
"""Suggest smart caption moments without writing project files."""
transcript = _suggest_transcript(
moments = select_smart_caption_ranges(
total = sum(
duration = transcript.edited_duration_sec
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

## File: vf-core/src/vf_core/workspace.py
````python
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
candidate = Path(raw).expanduser()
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
credits_path = output / "CREDITS.md"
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
qa_sheets = links_for(["qa_contact_sheet.png", "*/qa_contact_sheet.png"])
thumb_sheets = links_for(["thumbnails/thumbnails_sheet.png"])
qa_sheets = qa_sheets + [
reviews = links_for(["review*.html"])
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
manifests_dir = output / "manifests"
⋮----
referenced_paths: set[str] = set()
referenced_names: set[str] = set()
⋮----
def add_reference(raw: object) -> None
⋮----
resolved = Path(raw).expanduser()
⋮----
resolved = output / resolved
⋮----
assets = payload.get("assets")
⋮----
meta = payload.get("meta")
⋮----
preserved_names = {
candidates: list[Path] = []
⋮----
pool_dir = output / pool_name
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
````

## File: vf-motion/src/vf_motion/models.py
````python
"""Pydantic contracts for vf-motion."""
⋮----
MotionTemplateKind = Literal[
TemplateKind = MotionTemplateKind
ScreenZone = Literal[
MotionPlacementKind = Literal[
CameraFxKind = Literal[
⋮----
CameraFxMode = Literal["semantic", "hybrid", "cadence"]
⋮----
HYBRID_CAMERA_FX_STYLES: tuple[CameraFxKind, ...] = (
PerspectivePreset = Literal["tilt_left", "tilt_right", "custom"]
⋮----
def _require_param(params: dict[str, Any], key: str, template: str) -> Any
⋮----
value = params.get(key)
⋮----
value_to = _require_param(params, "value_to", template)
⋮----
bars = _require_param(params, "bars", template)
⋮----
value = bar.get("value")
⋮----
points = params.get("points")
⋮----
slices = params.get("slices")
⋮----
total = 0.0
⋮----
rows = _require_param(params, "rows", template)
⋮----
steps = params.get("steps")
⋮----
items = _require_param(params, "items", template)
⋮----
lines = params.get("lines")
code = params.get("code")
has_lines = (
has_code = isinstance(code, str) and bool(code.strip())
⋮----
nodes = params.get("nodes")
⋮----
class MotionGraphicSpec(BaseModel)
⋮----
model_config = ConfigDict(extra="forbid")
⋮----
template: MotionTemplateKind
params: dict[str, Any] = Field(default_factory=dict)
duration_sec: float = Field(default=3.5, gt=0.0, le=60.0)
width: int = Field(default=1920, gt=0)
height: int = Field(default=1080, gt=0)
fps: int = Field(default=30, gt=0)
⋮----
@model_validator(mode="after")
    def _check_params(self) -> MotionGraphicSpec
⋮----
class WebScrollSpec(BaseModel)
⋮----
url: str = Field(min_length=1)
width: int = Field(default=1280, gt=0)
height: int = Field(default=720, gt=0)
⋮----
duration_sec: float = Field(default=5.0, gt=0.0, le=120.0)
scroll_speed_px_s: float = Field(default=120.0, ge=0.0)
⋮----
@model_validator(mode="after")
    def _check_url(self) -> WebScrollSpec
⋮----
class TextBehindSpec(BaseModel)
⋮----
start_sec: float = Field(ge=0.0)
end_sec: float = Field(gt=0.0)
text: str = Field(min_length=1)
subtitle: str = ""
accent_color: str = "#FFD60A"
⋮----
@model_validator(mode="after")
    def _check_bounds(self) -> TextBehindSpec
⋮----
class Perspective25DSpec(BaseModel)
⋮----
preset: PerspectivePreset = "tilt_left"
corners: KdenliveCornersSpec | None = None
feather: float = Field(default=0.1, ge=0.0, le=1.0)
⋮----
@model_validator(mode="after")
    def _check_preset(self) -> Perspective25DSpec
⋮----
class CameraFxSuggestion(BaseModel)
⋮----
effect: CameraFxKind
reason: str = ""
score: float = 0.0
signals: list[str] = Field(default_factory=list)
spoken_text: str = ""
trigger_reason: str = ""
⋮----
@model_validator(mode="after")
    def _check_bounds(self) -> CameraFxSuggestion
⋮----
class MotionPlacement(BaseModel)
⋮----
asset_id: str = Field(
kind: MotionPlacementKind
start_sec: float = Field(default=0.0, ge=0.0)
end_sec: float = Field(default=0.0, ge=0.0)
local_path: str = ""
anchor_text: str = ""
enforce_reading_time: bool = True
allow_broll_overlap: bool = False
template: MotionTemplateKind | None = None
⋮----
duration_sec: float | None = Field(default=None, gt=0.0)
preset: str = ""
⋮----
text: str = ""
⋮----
source_start_sec: float = Field(default=0.0, ge=0.0)
url: str = ""
⋮----
effect: CameraFxKind | None = None
theme: str = "default"
theme_path: str = ""
fallback_on_matte_error: bool = False
allow_matte_download: bool = False
screen_zone: ScreenZone | None = None
polish: bool = True
approved: bool = True
title: str = ""
provider: str = "local"
creator: str = ""
license: str = "local_curated"
license_version: str = ""
source_url: str = ""
⋮----
@model_validator(mode="after")
    def _check_placement(self) -> MotionPlacement
⋮----
anchor_derived = (
⋮----
is_webm = self.local_path.casefold().endswith(".webm")
⋮----
class MotionApplyResult(BaseModel)
⋮----
output_dir: str = ""
kdenlive_path: str = ""
manifest_path: str = ""
review_html_path: str = ""
job_state_path: str = ""
placement_count: int = Field(default=0, ge=0)
approved_count: int = Field(default=0, ge=0)
result_json_path: str = ""
warnings: list[str] = Field(default_factory=list)
status: Literal["running", "completed", "partial", "failed"] = (
items_status: list[dict[str, Any]] = Field(default_factory=list)
caption_collisions_avoided: int = 0
````

## File: vf-shorts/src/vf_shorts/pipeline.py
````python
"""9:16 Shorts pipeline: slicing, face-tracked cover and split-screen."""
⋮----
_IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp"}
_VIDEO_EXTENSIONS = {".mp4", ".mkv", ".webm", ".mov", ".m4v"}
⋮----
def _resolve_path(base: Path, raw: str) -> Path
⋮----
path = Path(raw).expanduser()
⋮----
raw = (
⋮----
path = _resolve_path(job_path.parent, raw)
⋮----
def _load_base_timeline(job: JobState, job_path: Path) -> BaseTimeline
⋮----
source = _resolve_path(
⋮----
def _frame_at(seconds: float, profile: KdenliveProfile) -> int
⋮----
"""Slice every track to [start, end), reindexed from frame 0."""
⋮----
profile = base.profile
start_frame = _frame_at(start_sec, profile)
end_frame = _frame_at(end_sec, profile)
⋮----
sliced_tracks: list[KdenliveTrackSpec] = []
⋮----
clips: list[KdenliveClipItem] = []
⋮----
overlap_start = max(clip.timeline_in_frame, start_frame)
overlap_end = min(
⋮----
target_profile = profile.model_copy(
⋮----
"""Shift edited times by -start, preserving source times."""
⋮----
fps_num = transcript.fps_num
fps_den = transcript.fps_den
start_frame = int(round(start_sec * fps_num / fps_den))
end_frame = int(round(end_sec * fps_num / fps_den))
⋮----
start_exact = start_frame * fps_den / fps_num
duration = (end_frame - start_frame) * fps_den / fps_num
sentences = []
⋮----
words_out: list[EditedWord] = []
⋮----
edited_start = max(
edited_end = min(
⋮----
edited_end = edited_start
⋮----
sent_start = words_out[0].edited_start_sec
sent_end = words_out[-1].edited_end_sec
⋮----
text = sentence.text.strip()
⋮----
win_start = max(sentence.edited_start_sec, start_exact)
win_end = min(sentence.edited_end_sec, end_sec)
⋮----
tokens = text.split()
share = (win_end - win_start) / len(tokens)
words_out = [
⋮----
"""Full-frame cover rect inside an area, for use with ``avfilter.crop``.

    ``qtblend`` scales/positions the *uncropped* producer frame into
    this rect; the crop then cuts the source region, so together they
    fill the area exactly (cover) with no black bars.
    """
⋮----
scale = max(
rect_w = int(round(source_width * scale))
rect_h = int(round(source_height * scale))
desired_x = int(
desired_y = int(
x = max(
y = max(
⋮----
clip_end = clip.timeline_in_frame + clip.duration_frames
prevailing = global_keyframes[0]
⋮----
prevailing = keyframe
points: list[dict[str, Any]] = [
⋮----
offset = int(keyframe["frame_offset"])
⋮----
source_aspect = source_width / source_height
⋮----
crop_w = max(1, int(round(source_height * aspect)))
crop_h = source_height
⋮----
crop_w = source_width
crop_h = max(1, int(round(source_width / aspect)))
center_x = center_x_frac * source_width
center_y = center_y_frac * source_height
left = max(
top = max(
⋮----
"""(cx, cy, bw, bh, in_corner) medians; in_corner if any point is."""
⋮----
"""Safe face crop from median point (None when no size known)."""
⋮----
"""Cover-aspect screen region, shifted away from a corner facecam."""
base = _cover_crop_spec(
⋮----
cx = _median_point_values(points)[0]
crop_w = int(source_width) - int(base.left) - int(base.right)
margin = int(0.04 * source_width)
⋮----
desired_left = int((cx + bw / 2.0) * source_width) + margin
left = min(
⋮----
desired_right = int((cx - bw / 2.0) * source_width) - margin
⋮----
"""Single exact cover crop (full source height), centered at cx."""
crop_w = int(round(source_height * aspect_w / max(1, aspect_h)))
⋮----
crop_w = max(2, min(int(source_width), crop_w))
cx = min(1.0, max(0.0, float(cx_frac)))
left = int(round(cx * source_width - crop_w / 2.0))
left = max(0, min(int(source_width) - crop_w, left))
⋮----
"""Slice the parent job's AudioEnvelope to the Short window."""
⋮----
candidates: list[Path] = []
⋮----
source_path = next(
⋮----
envelope = read_json_model(source_path, AudioEnvelope)
except Exception:  # noqa: BLE001 - envelope is optional media
⋮----
hop_ms = int(envelope.hop_ms or 10)
start_bin = int(round(float(start_sec) * 1000.0 / hop_ms))
end_bin = int(round(float(end_sec) * 1000.0 / hop_ms))
sliced = envelope.model_copy(
dest = state_dir / "edited_audio_envelope.json"
⋮----
_ALIGNED_SAMPLE_RATE = 48000
⋮----
"""Copy vf-cut aligned_words entries overlapping the Short window.

    Discovery mirrors vf-captions: the original job's
    ``cut_aligned_words_path``, then ``aligned_words.json`` under the
    project/job dirs (and their ``work/`` subdirs). Entry timestamps
    are source-clock samples, preserved verbatim so the Short's
    captions stage can reuse CTC timings (source times are kept by
    the sliced transcript).
    """
⋮----
project_dir = _resolve_path(original_job_dir, original_job.project_dir)
⋮----
payload = json.loads(
⋮----
def _keep(item: object) -> bool
⋮----
start_sample = item.get("start_sample")
end_sample = item.get("end_sample")
⋮----
item_start = float(start_sample) / _ALIGNED_SAMPLE_RATE
item_end = float(end_sample) / _ALIGNED_SAMPLE_RATE
⋮----
def _with_relative_times(item: object) -> object
⋮----
def _filter_value(value: object) -> Any
⋮----
kept = [
⋮----
entries = payload.get("entries")
⋮----
filtered_entries = {
out_payload: dict[str, Any] = {
has_items = any(
⋮----
out_payload = filtered_entries
⋮----
out_payload = {
⋮----
dest = short_dir / "aligned_words.json"
⋮----
temporary = dest.with_name(
⋮----
fitted = ImageOps.fit(
⋮----
rgb = ImageOps.exif_transpose(image).convert("RGB")
target_size = (int(width), int(height))
background = ImageOps.fit(
background = background.filter(
background = ImageEnhance.Brightness(background).enhance(0.65)
foreground = ImageOps.contain(
canvas = background.copy()
⋮----
graph = (
args: list[str] = [find_ffmpeg(), "-y"]
⋮----
def _sanitize_name(raw: str) -> str
⋮----
cleaned = re.sub(r"[^A-Za-z0-9_-]+", "-", raw).strip("-_")
⋮----
"""Face points reusing scene-map measurements (no OpenCV pass)."""
points: list[FaceTrackPoint] = []
tracking: list[dict[str, Any]] = []
⋮----
overlap_start = max(float(segment.start_sec), float(start_sec))
overlap_end = min(float(segment.end_sec), float(end_sec))
⋮----
midpoint = (overlap_start + overlap_end) / 2.0
⋮----
"""Write publication-ready upload notes for one Short."""
sentences = [
title = (sentences[0][:80] if sentences else short_name).strip()
description = " ".join(sentences)[:300].strip()
words: dict[str, int] = {}
⋮----
token = word.word.strip(".,;:!?").casefold()
⋮----
hashtags = ["#shorts"]
⋮----
tag = "#" + token
⋮----
body = (
target = short_dir / "SHORTS_UPLOAD.md"
⋮----
"""Rotate bottom media items every ``window_sec`` (cover/blur)."""
fps = profile.fps_num / max(1, profile.fps_den)
window_frames = max(1, int(round(float(window_sec) * fps)))
assets: list[Any] = []
prepared: dict[int, Any] = {}
rect = _cover_area_rect(
⋮----
cursor = 0
window_index = 0
⋮----
take_window = min(window_frames, short_frames - cursor)
path = paths[window_index % len(paths)]
⋮----
entry = prepared[window_index]
asset_id = entry["asset_id"]
⋮----
usable = entry["usable_frames"]
source_in = entry["source_in_frame"]
remaining = take_window
position = cursor
⋮----
take = min(usable, remaining)
⋮----
final_assets = [item["asset"] for item in prepared.values()]
⋮----
"""Prepare one rotating bottom item (image or video)."""
⋮----
asset_id = f"{clean_name}_bottom{index}"
suffix = path.suffix.casefold()
⋮----
preparer = (
prepared = preparer(
asset = KdenliveAsset(
⋮----
probe = _probe_media(path)
except Exception as exc:  # noqa: BLE001 - reported as invalid media
⋮----
crop = _cover_crop_spec(
⋮----
prepared = _prepare_bottom_video_blurbg(
prepared_probe = _probe_media(prepared)
asset_path = prepared
frames = int(
fps_num = prepared_probe.fps_num or profile.fps_num
fps_den = prepared_probe.fps_den or profile.fps_den
⋮----
asset_path = path
⋮----
fps_num = probe.fps_num or profile.fps_num
fps_den = probe.fps_den or profile.fps_den
⋮----
"""Create a 9:16 Short envelope project without generating MP4."""
_create_started = time.perf_counter()
⋮----
output = Path(output_dir)
_raw_bottoms = list(bottom_media_paths or [])
⋮----
_raw_bottoms = [bottom_media_path]
bottom_paths: list[Path] = []
⋮----
_candidate = Path(str(_raw)).expanduser()
⋮----
_candidate = Path.cwd() / _candidate
⋮----
bottom_path: Path | None = bottom_paths[0] if bottom_paths else None
⋮----
subtitle_path: Path | None = None
⋮----
subtitle_path = Path(subtitle_ass_path).expanduser()
⋮----
subtitle_path = Path.cwd() / subtitle_path
⋮----
subtitle_path = subtitle_path.resolve()
⋮----
_candidate = Path(job_state_path).expanduser()
⋮----
_cloned: dict[str, Any] = {}
⋮----
_cloned = clone_cached_base_job(
except Exception:  # noqa: BLE001 - cache is best-effort
_cloned = {}
⋮----
job_state_path = Path(
⋮----
video_path = str(_candidate)
job_state_path = None
transcript: EditedTranscript
base: BaseTimeline
source_video: Path
original_job: JobState | None = None
original_job_dir: Path | None = None
⋮----
original_job_path = Path(job_state_path).expanduser()
original_job_dir = original_job_path.resolve().parent
original_job = read_json_model(original_job_path, JobState)
base = _load_base_timeline(original_job, original_job_path)
transcript = _load_transcript(
source_video = _resolve_path(
⋮----
video = Path(str(video_path)).expanduser().resolve()
base = base_timeline_from_video(video)
⋮----
source_video = video
⋮----
scene_map_obj: SceneMap | None = None
⋮----
_job_profile = resolve_job_profile(original_job)
⋮----
speaker_x_hint = float(_job_profile.speaker_x_hint)
scene_map_obj = load_scene_map(original_job)
edited_duration = float(base.edited_duration_sec)
⋮----
edited_duration = float(transcript.edited_duration_sec)
⋮----
end_sec = min(float(end_sec), edited_duration)
⋮----
original_profile = base.profile
source_asset = next(
source_width = int(
source_height = int(
⋮----
source_width = original_profile.width
⋮----
source_height = original_profile.height
⋮----
sliced_base = slice_base_timeline(
sliced_transcript = slice_edited_transcript(
short_duration = float(sliced_base.edited_duration_sec)
short_frames = max(
⋮----
clean_name_early = _sanitize_name(short_name)
⋮----
tracking_method = "centered_fallback"
segment_tracking: list[dict[str, Any]] = []
short_warnings: list[str] = []
bottom_media_repeat_factor = 0.0
⋮----
_unique_bottom_duration = 0.0
⋮----
bottom_media_repeat_factor = round(
⋮----
source_segments = map_edited_window_to_source(
⋮----
scene_points: list[FaceTrackPoint] = []
scene_tracking: list[dict[str, Any]] = []
⋮----
points = scene_points
tracking_method = "scene_map"
segment_tracking = scene_tracking
⋮----
speaker_cx_median = float(
⋮----
speaker_cx_median = float(speaker_x_hint)
⋮----
speaker_cx_median = 0.5
⋮----
video_tracks = [
⋮----
_tracks = []
⋮----
sliced_base = sliced_base.model_copy(
⋮----
# Single exact avfilter.crop per clip (no qtblend at all):
# camera_fx zoom rects added later by the envelope compose
# on the cropped frame without any jump.
_fps_ff = sliced_base.profile.fps_num / max(
new_tracks: list[KdenliveTrackSpec] = []
⋮----
clips = []
⋮----
_clip_start = clip.timeline_in_frame / _fps_ff
_clip_end = (
_seg_points = [
_cx = (
⋮----
is_speaker_split = layout == "screen_speaker_split"
⋮----
top_h = int(target_height) // 2
⋮----
top_h = int(round(int(target_height) * float(split_ratio)))
⋮----
top_h = max(2, min(int(target_height) - 2, top_h))
bottom_h = int(target_height) - top_h
⋮----
center_x = float(statistics.median(p.cx for p in points))
center_y = float(statistics.median(p.cy for p in points))
⋮----
center_x = 0.5
center_y = 0.5
⋮----
presenter_crop = _safe_face_crop_spec(
⋮----
# Cover rect (not a static rect): MLT's avfilter.crop does
# not propagate cropped geometry to a following qtblend, so
# the rect must frame the uncropped producer to cover the
# top area in every MLT build (Kdenlive included).
top_rect = _cover_area_rect(
bottom_rect = _static_rect(
new_tracks = []
_fps = (
⋮----
_clip_start = clip.timeline_in_frame / _fps
⋮----
_seg_crop = _safe_face_crop_spec(
⋮----
_seg_cx = float(
_seg_cy = float(
⋮----
_seg_rect = _cover_area_rect(
⋮----
_seg_crop = presenter_crop
_seg_rect = top_rect
⋮----
clean_name = _sanitize_name(short_name)
⋮----
bottom_preparer = (
prepared_bottom = bottom_preparer(
bottom_asset = KdenliveAsset(
bottom_source_in = 0
⋮----
probe = probe_media(bottom_path)
⋮----
available_frames = int(
bottom_source_in = _frame_at(
usable_frames = available_frames - bottom_source_in
⋮----
bottom_clips: list[KdenliveClipItem] = []
⋮----
prepared_bottom_video = _prepare_bottom_video_blurbg(
prepared_probe = probe_media(prepared_bottom_video)
⋮----
bottom_clips = [
⋮----
bottom_crop = _cover_crop_spec(
bottom_cover_rect = _cover_area_rect(
timeline_cursor = 0
⋮----
take = min(
⋮----
first_clip = video_tracks[0].clips[0] if (
bottom_source_in = (
⋮----
bottom_crop_fallback = _screen_area_crop_spec(
bottom_fallback_rect = _cover_area_rect(
⋮----
bottom_crop_fallback = _cover_crop_spec(
⋮----
# Mirror every decupated V1 segment exactly (same
# timeline/source frames) so screen and presenter
# stay in sync across cuts.
⋮----
short_dir = output / clean_name
⋮----
layout_dados = ensure_project_layout(short_dir)
base_path = layout_dados.state_dir / f"{clean_name}_base_timeline.json"
transcript_out = (
job_path_out = layout_dados.state_dir / f"{clean_name}_job_state.json"
kdenlive_path = short_dir / f"{clean_name}.kdenlive"
⋮----
manifests: dict[str, str] = {}
completed = ["shorts"]
⋮----
captions_manifest = StageManifest(
captions_path = layout_dados.manifests_dir / "captions.json"
⋮----
aligned_words_path = _propagate_aligned_words(
envelope_path = _slice_audio_envelope(
⋮----
_video_fingerprint = compute_video_fingerprint(source_video)
except Exception:  # noqa: BLE001 - fingerprint is best-effort
_video_fingerprint = ""
job = JobState(
⋮----
upload_md_path = _write_shorts_upload_md(
⋮----
qa_sheet_path_str = ""
⋮----
qa_payload = generate_qa_contact_sheet(
⋮----
qa_sheet_path_str = str(qa_payload.get("qa_sheet_path") or "")
⋮----
except Exception as exc:  # noqa: BLE001 - reported in warnings
⋮----
"""Render a Short .kdenlive to MP4 explicitly through melt."""
project = Path(kdenlive_path)
output = (
````

## File: recipes/youtube.md
````markdown
# YouTube — `/youtube`

Vídeo longo completo em um único `.kdenlive` cumulativo, sem MP4
automático: decupagem + B-roll denso + motion + áudio
nivelado/ducked + legendas smart, com validação final
(`validate-project --summary`) e QA visual (`qa-sheet`).

Reuso global (antes de decupar): rode `vf-core cache-status <video>`
(ou `cut_reuse_or_status`) — havendo decupagem verificada no
`_vf_cache/` do vídeo, clone direto via `vf-core clone-base-job`
(**zero re-execução de Whisper**; um Whisper só por vídeo entre
todos os projetos); só rode o `vf-cut` completo sem cache ou
para ajuste pedido na decupagem.

## Ativação

Digite `/youtube` ou peça *"monta o vídeo longo completo do vídeo na
pasta raiz"*.

## Fluxo

1. **Decupagem (`vf-cut`)**: siga a receita `/decupar` com
   `cut_health(probe_aligner=True)` (confira `post_glossary_candidates`
   — já devolvidos por `sample_only=True`; **no máximo 2 passadas de
   ASR**: se `== []`, não repita o ASR), `cut_transcript` paginado
   até `read_progress.complete == true`, plan com gates/`verify_audio=True`
   até `export_blocked == false` (cache de verify por assinatura
   na 2ª passada; `auto_apply_safe_actions=True` opcional) (semântica unificada:
   `update_mode="replace"` para lista completa, `update_mode="merge"`
   apenas com `add_*` / `verify_audio=True`;
   `confirm_verify_clip_ids`/`confirm_keep_clip_ids` também são
   aceitos em merge, unidos aos `add_*`) com `align_scope="all_kept"`
    no plano final (popula o `aligned_words.json` completo para
    `vf-captions`/`vf-shorts`); passe `channel_profile` 1 vez no
    analyze/export (herdado via `JobState`) e use `cut_locate_phrase`
    para trims cirúrgicos sem paginar o JSON gigante →
    `vf-core scene-map <job_state>` uma única vez após o export
    (alimenta broll/motion/shorts) →
   export `targets=["kdenlive"]` (grava `stages/<stem>_cut.kdenlive` +
   `<stem>_final.kdenlive`). Guarde o `job_state_path`.
2. **B-roll (`vf-broll`)**: `broll_health` →
   `broll_suggest_slots(max_slots=0, density_sec=45.0, pair_video_and_image=True, pre_roll_sec=0.15, variable_pacing=True)`
   (alinhado à `anchor_word`, nunca antes da sentença) +
   `broll_search_batch` em lote (`shared_cache_dir` persistente +
    `source_mode="auto"`: aprovados de `~/.vf-studio/approved/broll`
    primeiro, completa online só o necessário; guias preservam
    `query`/`provider`; confira o `broll_candidates.html` do lote
    e posicione por frase com `anchor_phrase` + `duration_sec`
    quando preferir não calcular tempos) →
   busque/aplique pelo menos 1 vídeo e 1 imagem para cada 45 segundos
   (variedade `zoom_in`/`zoom_out`/`pan_left`/`pan_right`/`tilt_up`/
   `diagonal_kb`/`slide_in_right`, cover-crop
   full-frame; mídia não-16:9 com `fit_mode="blur_bg"` dentro do item;
   atenção a avisos `broll_image_upscaled`) → `broll_apply` por
   `candidate_id` puro (só `candidate_id` + `start_sec` + `end_sec`;
   créditos do catálogo), com os fades dentro de cada item e
   `generate_review_html=True` (downloads em `broll_pool/`; o
   `review.html` destaca a `anchor_word` e traz seletor de alternativas;
   trocas pós-review via `broll_apply_review` em 1 passo;
   `broll_cleanup_unused` só no fim, após a validação).
3. **Motion (`vf-motion`)**: `motion_health` (confira `matte_ok`,
   sem download implícito de pesos do matte) →
   `motion_suggest_camera_fx` (só ênfases semânticas reais, desviando
   de B-roll e WebMs) → `motion_apply` direto, de preferência `background=True` +
   `motion_status` a cada 10–15 s (~1–2 min com browser persistente;
   ETA em `motion_apply_result.json`) (pelo menos 3 animações
   HTML distintas, ex.: `kpi_counter`, `line_chart`, `comparison_table`,
   opcionalmente com `theme="bernardes_ai"` (16 templates, incluindo
    os técnicos `code_block`, `terminal_command`,
    `architecture_flow` e `prompt_card`); placements com
   `anchor_text` exato da fala e `enforce_reading_time=True`, sem
   `motion_render_graphic` duplicado separadamente — `local_path` de
   `.webm` pré-renderizado com alfa é reusado sem re-renderizar) sem
   `project_name` (default `<stem>_final.kdenlive` + `stages/`) com
   itens `camera_fx` na V1, >= 1 gráfico em V3, 1 `perspective_25d` e,
   se `[matte]` estiver disponível, 1 `text_behind` com
   `fallback_on_matte_error=True`; todo `.webm` exige
   `has_alpha == true` (alfa VP9a verificado fail-closed) e é
   **proibido** `allow_broll_overlap=true` como contorno; confira também o
   `motion_apply_result.json` persistido na saída.
4. **Áudio (`vf-audio`)**: `audio_health` → `audio_suggest_cues`
   (lê manifestos `broll` + `motion`; SFX **básicos** — `whoosh`,
   `click`, `pop`, `hit` — só em mudanças reais na tela, zero cue em
   midpoint, `gain_db` de `-20` a `-14 dB`, `align_peak=True`) →
   `audio_search` com `source_mode="auto"`, `allow_vocals=False`,
    `allow_attribution=True`
    (música/SFX CC-BY com crédito; aprovados exclusivos se existirem
    em `~/.vf-studio/approved/{sfx,music}`, senão online com trim de
    pico para `whoosh` de 3,5–12 s) e `min_duration_sec=60` para música
   (SFX usa fonte ≤ 3,5 s; 1 música instrumental, ou playlist
   `music_tracks` com crossfade, + >= 3 SFX básicos distribuídos) →
   `audio_apply` por `candidate_id` (`MusicPlacement.asset_id`
   opcional) com schema SFX `at_sec`/`max_duration_sec`/`category`/`gain_db`,
   `voice_polish="clean"` e `ducking_mode="tight_adaptive"`,
   `dialogue_mode="auto"`, `normalize_dialogue=True` e
   `dialogue_target_lufs=-16.0` (downloads em `audio_pool/`; ganhos/loop
   da cama dentro do item de música; `audio_cleanup_unused` só no fim);
   confira `target_reached` (warning
   `dialogue_lufs_target_not_reached` se `-16 LUFS` não for atingido).
5. **Legendas (`vf-captions`)**: `captions_health` →
   `captions_suggest_smart` → `captions_generate` com
   `caption_mode="smart"` (lê o `dialogue_a1_norm.wav` da etapa de
   áudio + manifestos `broll`/`motion`: zero legenda sobre WebM ou
   B-roll, zero legenda travada), `smart_max_moments=0`,
   `smart_hook_preset="opus_punch"`,
   `style_rotation=["editorial_gold", "cyber_neon", "cinema_pill", "mono_terminal", "opus_punch"]`,
   `highlight_mode="active_word"`, `align_words="auto"`,
   opcionalmente `channel_profile="bernardes_ai"` e
   `text_corrections` se necessário e, opcionalmente,
   `theme="bernardes_ai"` (BrandTheme). Sem `project_name`, grava
   `stages/<stem>_captions.kdenlive` + `<stem>_final.kdenlive`.
6. **Validação (`vf-core`)**: via
   `uv run --project <raiz>/vf-core vf-core validate-project
   <saida>/<stem>_final.kdenlive --job-state <job_state_path>
   --summary` →
   confira `ok == true`, `attributions_complete == true`,
    `editorial_checks.motion_alpha_ok == true`,
    `editorial_checks.v3_v4_graphic_overlaps == []` e
    `editorial_checks.cross_stage_duplicate_sources == []`,
   `final_validation_report.json` e `CREDITS.md`; rode os cleanups
   (`broll_cleanup_unused`/`audio_cleanup_unused`) só agora, no fim;
   em seguida `uv run --project <raiz>/vf-core vf-core qa-sheet
   <saida>/<stem>_final.kdenlive --output-dir <saida>
   --job-state <job_state_path> --timeout 0` para a contact
   sheet de QA visual (**inspecione visualmente** o
   `qa_contact_sheet.png` antes da entrega); depois
   `uv run --project <raiz>/vf-core vf-core youtube-pack <saida>
   --job-state <job_state_path>` (`YOUTUBE_UPLOAD.md`) e
   `uv run --project <raiz>/vf-core vf-core extract-thumbnails
   <saida>/<stem>_final.kdenlive <saida> --job-state <job_state_path>`
   (thumbnails ranqueadas, linkadas no dashboard); depois
   `uv run --project <raiz>/vf-core
   vf-core dashboard <saida> --job-state <job_state_path>` (painel
   `dashboard.html`) e `uv run --project <raiz>/vf-core vf-core
   clean-cache <saida>` (limpa caches não referenciados).

## Entrega

Mostre o `.kdenlive` final único (`<stem>_final.kdenlive`) com V1 com
`camera_fx`/A1, V2/V3/V4, A2/A3 e `.ass`; os intermediários em
`stages/`; os `review.html`/`review_audio.html`/`review_motion.html`;
o `final_validation_report.json` e o `CREDITS.md`; a tabela de
licenças; e só então pergunte se quer render opt-in via `motion_render`.

## Organização final

Rode `vf-core organize-output <pasta-do-projeto>`: a raiz mantém
apenas `.kdenlive` (e `.mp4` opt-in) finais — todo o restante
vive em `_dados/`. Inspecione visualmente o `_dados/relatorios/qa_contact_sheet.png` (apresentador
centralizado nos Shorts) antes do relatório. Para o cache compartilhado,
`vf-cut reuse-or-status <video>` e `vf-core cache-status <video>` mostram o
reuso sem rodar Whisper de novo; rode `vf-core cache-prune <dir-do-cache>`
para expirar entradas antigas/excedentes do `_vf_cache/`.
````

## File: vf-audio/src/vf_audio/providers.py
````python
"""Free music/SFX provider cascade with keyless fallbacks and WAV prep."""
⋮----
USER_AGENT = (
HTTP_TIMEOUT_SEC = 20.0
MAX_SFX_DURATION_SEC = 45.0
SFX_MAX_SOURCE_DURATION_SEC = 3.5
SFX_TRIM_FALLBACK_MAX_SEC = 12.0
_SFX_REJECT_TERMS = (
SFX_TRIM_MAX_SEC = 2.5
MIN_MUSIC_DURATION_SEC = 10.0
RETRY_STATUS_CODES = frozenset({429, 500, 502, 503, 504})
RETRY_DELAYS = (0.4, 1.2)
_VOCAL_BLOCKLIST = frozenset(
_SFX_WEATHER_BLOCKLIST = ("wind", "snow", "rain", "storm", "sonification")
_WHOOSH_SYNONYMS = {
_SFX_SPEECH_BLOCKLIST = (
AUDIO_EXTENSIONS = {".mp3", ".ogg", ".wav", ".flac", ".m4a"}
OPENVERSE_AUDIO_API = "https://api.openverse.org/v1/audio/"
WIKIMEDIA_API = "https://commons.wikimedia.org/w/api.php"
⋮----
def providers_status() -> dict[str, Any]
⋮----
"""Report optional API keys and keyless/local provider availability."""
⋮----
text = " ".join(str(raw or "").upper().split())
⋮----
label = "Public Domain" if "PUBLIC DOMAIN" in text else "CC0"
⋮----
slug_match = re.search(r"/LICENSES/([A-Z0-9-]+)", text)
⋮----
slug = slug_match.group(1)
⋮----
def _duration_acceptable(kind: AudioKind, duration_sec: float) -> bool
⋮----
folded = " ".join(str(field or "") for field in fields).casefold()
⋮----
def _is_rejected_sfx(*fields: str) -> bool
⋮----
classified = _classify_license(
⋮----
delays = list(RETRY_DELAYS if retry_delays is None else retry_delays)
⋮----
request_kwargs: dict[str, Any] = {
⋮----
response = client.get(url, **request_kwargs)
⋮----
response = _request_with_retry(
⋮----
def _clean_source_url(value: object) -> str
⋮----
text = str(value or "").strip()
⋮----
def _license_version_from_text(raw: object) -> str
⋮----
match = re.search(r"(\d+\.\d+)", str(raw or ""))
⋮----
def _clean_creator(raw: object) -> str
⋮----
raw = ", ".join(str(item) for item in raw if str(item).strip())
text = re.sub(r"<[^>]+>", " ", str(raw or ""))
text = " ".join(html.unescape(text).split())
⋮----
def _is_vocal_title(title: str) -> bool
⋮----
folded = unicodedata.normalize("NFKD", title.casefold())
folded = "".join(
tokens = set(re.findall(r"[a-z0-9]+", folded))
⋮----
def _safe_stem(value: str) -> str
⋮----
stem = re.sub(r"[^a-zA-Z0-9_-]+", "-", value).strip("-_")
⋮----
key = os.environ.get("FREESOUND_API_KEY", "")
⋮----
payload = _get_json(
candidates: list[AudioCandidate] = []
⋮----
previews = item.get("previews") or {}
download_url = previews.get("preview-hq-mp3")
⋮----
candidate = _online_candidate(
⋮----
client_id = os.environ.get("JAMENDO_CLIENT_ID", "")
⋮----
allowed = item.get("audiodownload_allowed")
⋮----
download_url = str(item["audiodownload"])
⋮----
download_url = str(item.get("audio") or "")
⋮----
raw_license = (
⋮----
download_url = item.get("url")
⋮----
pages = (payload.get("query") or {}).get("pages") or {}
⋮----
infos = page.get("imageinfo") or []
⋮----
info = infos[0]
mime = str(info.get("mime") or "")
download_url = info.get("url")
⋮----
metadata = info.get("extmetadata") or {}
⋮----
def _parse_ia_duration(raw: object) -> float
⋮----
text = str(raw).strip()
⋮----
total = 0.0
⋮----
total = total * 60.0 + float(part)
⋮----
docs = ((payload.get("response") or {}).get("docs") or [])[:limit]
⋮----
identifier = str(doc.get("identifier") or "")
⋮----
metadata_payload = _get_json(
metadata = metadata_payload.get("metadata") or {}
files = metadata_payload.get("files") or []
audio_files = [
⋮----
def _size(entry: dict[str, Any]) -> int
⋮----
mp3_files = [
pool = mp3_files or audio_files
chosen = max(pool, key=_size)
filename = str(chosen.get("name") or "")
⋮----
download_url = (
⋮----
duration_sec = _parse_ia_duration(
⋮----
root = Path(local_audio_dir).expanduser()
⋮----
collected: list[AudioCandidate] = []
⋮----
parent_name = path.parent.name.casefold()
⋮----
probe = probe_media(path)
⋮----
tokens = [
matching = [
pool = matching if matching else collected
⋮----
ffmpeg = find_ffmpeg()
⋮----
"""First 10 ms frame ≥ noise floor (10th pct) + 12 dB, in seconds."""
⋮----
frame = max(1, int(round(sample_rate * 0.010)))
usable = (audio.size // frame) * frame
⋮----
frames = audio[:usable].astype(np.float64).reshape(-1, frame)
rms = np.sqrt(np.mean(frames * frames, axis=1))
db = np.maximum(20.0 * np.log10(np.maximum(rms, 1e-9)), -80.0)
floor_db = float(np.percentile(db, 10))
hits = np.flatnonzero(db >= floor_db + 12.0)
⋮----
"""Cut the first burst ([onset−0,05, onset+trim]) with 0,08 s fade-out."""
⋮----
onset = _first_burst_onset_sec(audio, sample_rate)
⋮----
start_sec = max(0.0, onset - 0.05)
end_sec = onset + float(trim_sfx_max_sec)
duration_sec = max(0.05, end_sec - start_sec)
fade_start = max(0.0, duration_sec - 0.08)
⋮----
"""Convert valid audio to atomic PCM16 48 kHz stereo WAV.

    Long SFX (15–45 s) with ``kind="sfx"`` are trimmed to the first
    RMS burst (≤ ``trim_sfx_max_sec``); pure-silence SFX are rejected.
    """
source = Path(source_path).expanduser()
⋮----
dest = Path(dest_wav_path).expanduser()
⋮----
dest = dest.with_suffix(".wav")
⋮----
source_duration = float(probe_media(source).duration_sec)
⋮----
source_duration = 60.0
timeout_sec = compute_task_timeout(
temporary = dest.with_name(
⋮----
intermediate = dest.with_name(
⋮----
probe = probe_media(temporary)
⋮----
trimmed = dest.with_name(
⋮----
def _audio_suffix(url: str) -> str
⋮----
suffix = Path(url.split("?", 1)[0]).suffix.lower()
⋮----
"""Shared downloads dir when a shared cache is active."""
⋮----
"""First non-empty cached download for ``safe_id``, if any."""
⋮----
dest = downloads_dir / f"{safe_id}.wav"
temporary = downloads_dir / f".{safe_id}.{uuid4().hex}.tmp"
⋮----
pool_dir = Path(output_dir) / "audio_pool"
⋮----
stem = _safe_stem(candidate.candidate_id)
dest = pool_dir / f"{stem}.wav"
cached = _cached_download(downloads_dir, stem)
⋮----
probe = probe_media(dest)
⋮----
raw_temp = pool_dir / (
download_timeout = compute_task_timeout(
⋮----
validated = candidate.model_copy(
⋮----
_VOCAL_TERMS = _VOCAL_BLOCKLIST
⋮----
_COVERR_MUSIC_UNAVAILABLE = False
⋮----
def _set_coverr_music_unavailable() -> None
⋮----
_COVERR_MUSIC_UNAVAILABLE = True
⋮----
key = os.environ.get("COVERR_API_KEY", "")
⋮----
items = payload
⋮----
items = (
⋮----
items = []
⋮----
title = str(item.get("title") or item.get("name") or query)
tags = item.get("tags") or []
tag_text = (
description = str(item.get("description") or "")
⋮----
download_url = ""
⋮----
value = item.get(field)
⋮----
download_url = value
⋮----
creator_raw = (
raw_license = item.get("license") or "CC0"
⋮----
default = [
⋮----
default = ["local", *default]
⋮----
ordered: list[str] = []
⋮----
catalog_path = Path(output_dir) / "audio_catalog.json"
catalog: dict[str, Any] = {}
⋮----
existing = json.loads(
⋮----
existing = None
⋮----
catalog = existing
⋮----
temporary = catalog_path.with_name(
⋮----
def _norm(value: str) -> str
⋮----
def cleanup_unused_audio_pool(output_dir: Path) -> dict[str, Any]
⋮----
"""Delete ``audio_pool/`` files not referenced by the audio manifest.

    Fails closed when ``manifests/audio.json`` is missing. The pool
    catalog JSON is never removed.
    """
output = Path(output_dir)
manifest_path = output / "manifests" / "audio.json"
⋮----
payload = json.loads(manifest_path.read_text(encoding="utf-8-sig"))
referenced_paths: set[str] = set()
referenced_names: set[str] = set()
⋮----
def _add_reference(raw: object) -> None
⋮----
resolved = Path(raw).expanduser()
⋮----
resolved = output / resolved
⋮----
assets = payload.get("assets") if isinstance(payload, dict) else None
⋮----
meta = payload.get("meta") if isinstance(payload, dict) else None
⋮----
pool_dir = output / "audio_pool"
removed: list[str] = []
⋮----
"""Ranked candidates from the approved-media folder."""
files = list_approved_media(
⋮----
def _score(path: Path) -> int
⋮----
haystack = f"{path.parent.name} {path.stem}".casefold()
⋮----
ranked = sorted(files, key=lambda p: (-_score(p), str(p)))
⋮----
suffix_hash = hashlib.sha1(
⋮----
"""Cascade free providers, download valid audio and return warnings."""
⋮----
query = query.strip()
⋮----
resolved_min_duration = (
sfx_max_duration = (
order = _provider_order(
⋮----
results: list[AudioCandidate] = []
warnings: list[str] = []
⋮----
_approved = _approved_audio_candidates(
⋮----
results = _approved[:limit]
⋮----
cache = (
sfx_long_filtered = {"value": False}
deferred_sfx: list[tuple[str, AudioCandidate, str]] = []
cache_key = "|".join(
⋮----
cached_items = cache.get("audio", cache_key)
⋮----
restored: list[AudioCandidate] = []
cache_valid = True
⋮----
restored_candidate = (
except Exception:  # noqa: BLE001 - stale cache refetches
cache_valid = False
⋮----
def collect(effective_query: str, client: httpx.Client) -> None
⋮----
provider_query = effective_query
⋮----
provider_query = f"{effective_query} instrumental"
⋮----
remaining = limit - len(results)
⋮----
candidates = _local_candidates(
⋮----
candidates = _freesound_candidates(
⋮----
candidates = []
⋮----
candidates = _coverr_music_candidates(
⋮----
status = (
⋮----
candidates = _jamendo_candidates(
⋮----
candidates = _openverse_candidates(
⋮----
candidates = _archive_candidates(
⋮----
candidates = _wikimedia_candidates(
⋮----
validated = _download_prepared(
⋮----
validated = validated.model_copy(
⋮----
known = {
fallback_tokens = list(known) or tokens[:1]
family_token = next(
⋮----
before = len(results)
⋮----
folded_query = query.casefold()
matched: list[str] = []
⋮----
terms = [category, *spec["queries"]]
⋮----
_trim_warned = False
⋮----
_trim_warned = True
⋮----
_validated = _download_prepared(
⋮----
_validated = _validated.model_copy(
⋮----
long_tracks = [
⋮----
results = long_tracks
⋮----
results = sorted(
````

## File: vf-motion/src/vf_motion/mcp_server.py
````python
"""FastMCP server for Web Animation motion graphics."""
⋮----
mcp = FastMCP("vf-motion", version=__version__)
⋮----
_TEMPLATE_KINDS: tuple[MotionTemplateKind, ...] = tuple(
⋮----
)  # type: ignore[assignment]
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
def _frei0r_corners_ok(melt: Path | None) -> bool
⋮----
completed = subprocess.run(
⋮----
def _health_payload(smoke_matte: bool = False) -> dict[str, Any]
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
browser = find_windows_browser()
matte_report = matte_health_check(smoke_test=smoke_matte)
⋮----
def run_self_check() -> dict[str, Any]
⋮----
"""Return the health payload used by installers and setup_local."""
⋮----
"""Report FFmpeg, melt, NVENC, browser, Playwright and matte."""
⋮----
@tool_guard
def motion_templates_impl() -> dict[str, Any]
⋮----
"""List the sixteen Web Animation templates and example parameters."""
templates = list_templates()
⋮----
@mcp.tool
def motion_templates() -> dict[str, Any]
⋮----
"""Locate a word/phrase in the job transcript exactly."""
transcript = load_job_transcript(job_state_path)
⋮----
matches = locate_phrase(
⋮----
"""Render one transparent WebM graphic asset."""
⋮----
spec = MotionGraphicSpec(
⋮----
template=template,  # type: ignore[arg-type]
⋮----
safe_name = (
output = Path(output_dir)
⋮----
dest = output / f"{safe_name}.webm"
html_content = render_template(
probe = render_html_alpha_webm(
⋮----
"""Capture a scrolling web page to MP4 via local Edge/Chrome."""
spec = WebScrollSpec(
⋮----
dest = output / f"{safe_name}.mp4"
probe = capture_web_scroll_mp4(
⋮----
def _resolve_from(base: Path, raw: str) -> Path
⋮----
path = Path(raw).expanduser()
⋮----
broll_manifest: StageManifest | None = None
motion_manifest: StageManifest | None = None
⋮----
job_path = Path(job_state_path).expanduser()
job = read_json_model(job_path, JobState)
raw = transcript_path or job.edited_transcript_path
⋮----
path = _resolve_from(job_path.parent, raw)
⋮----
transcript = read_json_model(path, EditedTranscript)
⋮----
broll_raw = job.manifests.get("broll")
⋮----
broll_path = _resolve_from(job_path.parent, broll_raw)
⋮----
broll_manifest = read_json_model(
⋮----
broll_manifest = None
motion_raw = job.manifests.get("motion")
⋮----
motion_path = _resolve_from(job_path.parent, motion_raw)
⋮----
motion_manifest = read_json_model(
⋮----
motion_manifest = None
⋮----
video = Path(video_path).expanduser().resolve()
⋮----
"""Suggest semantic V1 camera effects, avoiding B-roll and WebMs."""
⋮----
base_timeline = None
⋮----
_job = read_json_model(
base_timeline = _load_base(
except Exception:  # noqa: BLE001 - snap is best-effort here
⋮----
_profile = resolve_job_profile(job_state_path or None)
⋮----
effective_mode = mode or _profile.camera_fx_mode or "semantic"
effective_allowed = allowed_effects
⋮----
effective_allowed = list(_profile.camera_fx_styles)
_occupancy = None
⋮----
_occupancy = load_timeline_occupancy(
except Exception:  # noqa: BLE001 - occupancy is best-effort
⋮----
suggestions = suggest_camera_fx(
⋮----
allowed_effects=effective_allowed,  # type: ignore[arg-type]
⋮----
"""Suggest semantic V1 camera effects, avoiding B-roll and WebMs.

    ``max_effects=0`` usa a cota proporcional automática; gatilhos
    somente em ênfases semânticas reais (hook, pivô, métrica com
    unidade, pergunta direta, fechamento). ``mode`` aceita
    ``semantic`` (default do perfil), ``hybrid`` ou ``cadence``;
    ``allowed_effects`` restringe os efeitos emitidos.
    """
⋮----
"""Apply motion items to a cumulative Kdenlive project."""
result = apply_motion_project(
⋮----
"""Apply motion items to a cumulative Kdenlive project.

    Cada item tem ``kind`` (graphic, perspective_25d, text_behind,
    web_scroll, camera_fx), ``start_sec``/``end_sec`` e ``asset_id``
    opcional (auto g01/persp01/tb01). ``graphic`` aceita ``template``
    com ``params`` (ex.: kpi_counter com ``value_to`` float) ou
    ``local_path`` de WebM pré-renderizado com alfa; ``anchor_text``
    sincroniza o início à palavra falada e
    ``enforce_reading_time`` garante o tempo mínimo de leitura.
    ``perspective_25d`` usa ``preset`` tilt_left/tilt_right (ou
    ``corners`` custom) com ``local_path``.
    """
⋮----
@tool_guard
def motion_status_impl(output_dir: str) -> dict[str, Any]
⋮----
"""Report a motion apply job (running or persisted result)."""
⋮----
@mcp.tool
def motion_status(output_dir: str) -> dict[str, Any]
⋮----
@tool_guard
def motion_cancel_impl(output_dir: str) -> dict[str, Any]
⋮----
"""Cancel a running motion apply job in this output directory."""
⋮----
"""Reapply reviewed motion placements and refresh downstream."""
⋮----
@mcp.tool
def motion_cancel(output_dir: str) -> dict[str, Any]
⋮----
"""Render a motion .kdenlive to MP4 explicitly via melt."""
result = render_motion_kdenlive(
⋮----
def main(argv: list[str] | None = None) -> int
⋮----
parser = argparse.ArgumentParser(prog="vf-motion-mcp")
⋮----
args = parser.parse_args(argv)
⋮----
payload = run_self_check()
````

## File: vf-broll/src/vf_broll/cli.py
````python
"""Command line interface for vf-broll."""
⋮----
from .mcp_server import (  # noqa: E402
⋮----
def _print(payload: dict[str, Any]) -> int
⋮----
def _read_items(raw: str) -> list[dict[str, Any]]
⋮----
path = Path(raw).expanduser()
⋮----
payload = json.loads(path.read_text(encoding="utf-8-sig"))
⋮----
payload = json.loads(raw)
⋮----
def main(argv: list[str] | None = None) -> int
⋮----
parser = argparse.ArgumentParser(prog="vf-broll")
subparsers = parser.add_subparsers(dest="command", required=True)
⋮----
slots_parser = subparsers.add_parser("suggest-slots")
⋮----
search_parser = subparsers.add_parser("search")
⋮----
batch_parser = subparsers.add_parser("search-batch")
⋮----
apply_parser = subparsers.add_parser("apply")
⋮----
locate_parser = subparsers.add_parser("locate-phrase")
⋮----
review_parser = subparsers.add_parser("apply-review")
⋮----
cleanup_parser = subparsers.add_parser("cleanup-unused")
⋮----
render_parser = subparsers.add_parser("render")
⋮----
args = parser.parse_args(argv)
⋮----
providers = [
⋮----
queries = json.loads(
⋮----
items = _read_items(args.items)
````

## File: vf-broll/src/vf_broll/slot_selector.py
````python
"""Deterministic B-roll slot suggestion from an edited transcript."""
⋮----
_TOKEN_RE = re.compile(r"[A-Za-zÀ-ÿ0-9]+")
_UPPER_ENTITY_RE = re.compile(r"\b[A-Z]{2,}\b")
⋮----
_STOPWORDS = {
⋮----
_VISUAL_TERMS = {
⋮----
def _sentence_text(sentence: EditedSentence) -> str
⋮----
def _content_terms(text: str) -> list[str]
⋮----
terms: list[str] = []
⋮----
normalized = raw.casefold()
⋮----
text = _sentence_text(sentence)
terms = _content_terms(text)
signals: list[str] = []
score = 1.0
⋮----
visual = [term for term in terms if term in _VISUAL_TERMS]
⋮----
_fold = fold_text
⋮----
_STOPWORDS_FOLDED = {_fold(term) for term in _STOPWORDS} | {
_VISUAL_FOLDED = {_fold(term) for term in _VISUAL_TERMS}
⋮----
def _clean_token(word: str) -> str
⋮----
_TECH_ACRONYMS = {"ia", "ai", "api", "gpu", "llm", "sql", "svg", "cli"}
⋮----
def _is_valid_anchor_word(word: str) -> bool
⋮----
"""True for alphabetic anchors (len >= 3) or known tech acronyms.

    Rejects punctuation/digit artefacts such as ".5", ".168" or "3,"
    (cleaned to pure digits) and one-letter tokens.
    """
folded = _fold(_clean_token(word))
⋮----
letters = sum(1 for character in folded if character.isalpha())
⋮----
def _pick_anchor_word(sentence: EditedSentence) -> EditedWord | None
⋮----
"""Best visual/entity anchor word (never a stopword), or None."""
best: EditedWord | None = None
best_key: tuple[int, int, int, int] | None = None
⋮----
cleaned = _clean_token(word.word)
⋮----
folded = _fold(cleaned)
⋮----
visual = 1 if folded in _VISUAL_FOLDED else 0
entity = 1 if (
key = (visual, entity, len(folded), index)
⋮----
best_key = key
best = word
⋮----
words: list[str] = []
⋮----
covered = _covered_text(transcript, start, end)
anchor = _pick_anchor_word(sentence)
⋮----
terms = [
midpoint = (start + end) / 2.0
fallback_sec = midpoint
⋮----
fallback_sec = float(word.edited_start_sec)
⋮----
_PT_EN_TERMS: dict[str, str] = {
⋮----
_CONCEPT_QUERIES: tuple[tuple[str, str], ...] = (
⋮----
_BLOCKED_QUERIES = frozenset(
_FALLBACK_QUERY = "daily life scene"
⋮----
_GENERIC_BANNED_QUERIES = frozenset(
⋮----
_GENERIC_BANNED_FOLDED = frozenset(
⋮----
_SCENE_RULES: tuple[tuple[tuple[str, ...], str], ...] = (
⋮----
def _scene_for_folded(folded_text: str) -> str | None
⋮----
"""Concrete 2-4 word EN scene for folded text, by keyword."""
padded = f" {_fold(folded_text)} "
⋮----
"""Guarantee >= 2 concrete words and zero banned single terms."""
out: list[str] = []
⋮----
folded = _fold(query)
words = query.split()
⋮----
scene = _scene_for_folded(folded_text) or _scene_for_folded(
⋮----
scene = _scene_for_folded(folded) or _scene_for_folded(
expanded = scene or f"{query} closeup view"
⋮----
scene = _scene_for_folded(folded_text)
⋮----
"""Derive 1-3 short English visual-noun queries (never generics)."""
queries: list[str] = []
folded_text = _fold(f"{text} {covered_text}")
⋮----
nouns: list[str] = []
⋮----
def _add_noun(raw: str, *, allow_untranslated: bool = False) -> None
⋮----
folded = _fold(_clean_token(raw))
⋮----
english = _PT_EN_TERMS.get(folded)
noun = english or (
⋮----
covered_terms = _content_terms(covered_text)
⋮----
# No EN dictionary coverage for these terms: fall back to the
# original nominal terms so the slot still gets a real query.
⋮----
cleaned: list[str] = []
⋮----
_MOTIONS: tuple[KenBurnsMotion, ...] = (
⋮----
latest = half_end - slot_duration_sec
⋮----
"""Sentence-arc duration clamped to the pacing bounds."""
⋮----
raw = anchor.edited_end_sec + 1.4 - start
⋮----
allow_start = max(half_start, min(skip_initial_sec, half_end))
best: tuple[float, EditedSentence, list[str], list[str]] | None = None
fallback: tuple[float, EditedSentence, list[str], list[str]] | None = None
⋮----
candidate_key = (score, -sentence.edited_start_sec)
entry = (score, sentence, terms, signals)
is_avoided = (
target = fallback if is_avoided else best
current = target
⋮----
fallback = entry
⋮----
best = entry
⋮----
best = fallback
⋮----
sentence_floor = float(sentence.edited_start_sec)
wanted = (
lower_bound = max(allow_start, sentence_floor)
start = _clamp_start(
effective = _effective_slot_duration(
end = max(start + effective, start)
⋮----
end = max(end, anchor.edited_end_sec + 1.0)
end = min(end, half_end)
⋮----
center = (half_start + half_end) / 2.0
overlapping = [
sentence = overlapping[0] if overlapping else None
anchor = _pick_anchor_word(sentence) if sentence else None
sentence_floor = (
⋮----
end = start + effective
⋮----
text = _sentence_text(sentence) if sentence else ""
⋮----
videos = [s for s in slots if s.recommended_kind == "video"]
images = [s for s in slots if s.recommended_kind == "image"]
result: list[BrollSlotSuggestion] = []
video_index = 0
image_index = 0
⋮----
prefer_video = len(result) % 2 == 0
⋮----
full_windows = int(math.floor(duration / density_sec))
tail_sec = duration - full_windows * density_sec
window_count = max(
⋮----
window_count = 1
paired: list[BrollSlotSuggestion] = []
⋮----
window_start = window * density_sec
window_end = min((window + 1) * density_sec, duration)
⋮----
midpoint = (window_start + window_end) / 2.0
halves: list[tuple[BrollKind, float, float, KenBurnsMotion]] = [
_avoid_start: float | None = None
⋮----
slot = _best_slot_in_half(
⋮----
slot = _anchor_slot(
⋮----
_anchor_sentence = _sentence_at(
⋮----
_avoid_start = float(
⋮----
previous = paired[-1]
distance = _interval_distance(
⋮----
shifted_start = previous.end_sec + min_gap_sec
shifted_end = shifted_start + (
⋮----
slot = slot.model_copy(
⋮----
duration = transcript.edited_duration_sec
candidates: list[BrollSlotSuggestion] = []
⋮----
start = max(sentence_floor, min(wanted, duration))
⋮----
end = min(end, duration)
⋮----
kind = (
⋮----
cap = max_slots if max_slots > 0 else len(candidates)
selected: list[BrollSlotSuggestion] = []
⋮----
ordered = sorted(selected, key=lambda item: item.start_sec)
⋮----
windows = _screen_windows(scene_map)
⋮----
kept = [
⋮----
"""Drop slots overlapping ``v1_camera_fx`` occupancy windows."""
⋮----
windows = occupancy.intervals(tracks=["v1_camera_fx"])
except Exception:  # noqa: BLE001 - occupancy is best-effort
⋮----
"""Suggest deterministic B-roll windows from edited sentences.

    With ``pair_video_and_image=True`` (default) every ``density_sec``
    window yields one ``video`` slot in its first half and one ``image``
    slot in its second half, guaranteeing at least that density.
    ``max_slots=0`` means unlimited (density-based); a positive value
    truncates keeping video/image balance.
    """
⋮----
pre_roll_sec = max(0.0, min(0.35, float(pre_roll_sec)))
⋮----
duration = float(transcript.edited_duration_sec)
⋮----
dense_slots = _dense_slots(
dense_slots = _drop_screen_slots(
dense_slots = _drop_occupancy_slots(dense_slots, occupancy)
⋮----
slots = _paired_slots(
slots = _drop_screen_slots(
slots = _drop_occupancy_slots(slots, occupancy)
⋮----
legacy = _legacy_slots(
legacy = _drop_screen_slots(
⋮----
"""2-3 slots of min..max seconds per density window."""
⋮----
parts_n = max(1, min(4, int(slots_per_45s)))
mid_duration = (min_slot_duration_sec + max_slot_duration_sec) / 2.0
slots: list[BrollSlotSuggestion] = []
window_start = 0.0
window_index = 0
⋮----
window_end = min(duration, window_start + density_sec)
window_len = window_end - window_start
effective_parts = max(
part_len = window_len / effective_parts
⋮----
part_start = window_start + part * part_len
part_end = window_start + (part + 1) * part_len
kind: BrollKind = (
motion = _MOTIONS[
⋮----
new_start = max(
new_end = min(
⋮----
window_start = window_end
⋮----
"""Contiguous 100% coverage in min..max blocks (zero gaps)."""
⋮----
target = min(
boundaries = [0.0]
cursor = 0.0
sentence_starts = sorted(
⋮----
remaining = duration - cursor
⋮----
end = duration
⋮----
end = cursor + target
snapped = [
⋮----
end = min(
⋮----
end = max(end, cursor + min_slot_duration_sec)
end = min(end, cursor + max_slot_duration_sec)
⋮----
cursor = float(end)
⋮----
block_start = boundaries[index]
block_end = boundaries[index + 1]
⋮----
kind: BrollKind = "video" if index % 2 == 0 else "image"
motion = _MOTIONS[index % len(_MOTIONS)]
midpoint = (block_start + block_end) / 2.0
sentence = _sentence_at(transcript, midpoint)
⋮----
text = _covered_text(transcript, block_start, block_end)
⋮----
slot = _make_slot(
````

## File: recipes/teste_completo.md
````markdown
# Teste completo de todos os MCPs — `/teste-completo`

Receita canônica ativável no OpenCode: digite `/teste-completo` ou peça
*"faça um teste completo usando o vídeo na pasta raiz"*.

Objetivo: exercitar **todos os 6 MCPs instalados** (`vf-cut`,
`vf-captions`, `vf-broll`, `vf-audio`, `vf-motion`, `vf-shorts`) sobre um
único vídeo, gerando **1 `.kdenlive` longo final unificado**
(`<stem>_final.kdenlive`, com decupagem + >= 1 vídeo e 1 imagem de
B-roll a cada 45 s + áudio nivelado/ducked/SFX + motion + legendas smart
alinhadas; etapas intermediárias em `stages/`) **e 3 projetos
`.kdenlive` de 3 Shorts diferentes** (`short_01`, `short_02`,
`short_03`), sem nenhum `.mp4` automático.
Ao adicionar um MCP futuro ao `mcp_registry.json`, some a etapa dele aqui.

> **Pré-requisito `matte_ok`**: confira `matte_ok` no `motion_health`
> (`u2net_human_seg.onnx` **não** baixa implicitamente; se `false`,
> todo `text_behind` entra em modo letreiro fallback
> `matte_model_not_cached_sign_only_fallback`, sem baixar nada).

Reuso global (antes de decupar): rode `vf-core cache-status <video>`
(ou `cut_reuse_or_status`) — havendo decupagem verificada no
`_vf_cache/` do vídeo, clone direto via `vf-core clone-base-job`
(**zero re-execução de Whisper**; um Whisper só por vídeo entre
todos os projetos); só rode o `vf-cut` completo sem cache ou
para ajuste pedido na decupagem.

## Passo 0 — Descoberta do vídeo raiz

1. Liste arquivos de vídeo (`*.mp4`, `*.mkv`, `*.mov`) diretamente na pasta
   raiz do projeto. Ignore subpastas (`work/`, `teste_completo_out/`,
   `exports/`).
2. Se houver `0` vídeos: pare e avise o usuário.
3. Se houver `> 1`: liste-os e peça ao usuário escolher exatamente 1 antes de
   começar (única pergunta permitida nesta receita).
4. Se houver exatamente `1`: siga de forma autônoma até o final, sem novas
   perguntas.
5. Crie a subpasta `teste_completo_out/` e use-a como saída de todas as
   etapas. Guarde `<stem>` = nome do vídeo sem extensão.

## Etapa 1 — `vf-cut` (decupagem modo `2b`, sem MP4)


`cut_health(probe_aligner=True)` → `cut_analyze` (com auto-glossário
`sample_only=True` se o usuário não passou glossário; confira
`post_glossary_candidates` — já devolvidos pela amostra — e, havendo
termos novos, repita com `glossary=[...]`; **no máximo 2 passadas de ASR** no total: se `post_glossary_candidates == []`, **não repita o
ASR** e pare após a 1ª passada com glossário) → `cut_transcript`
paginado: repita com `offset=next_offset` até
`read_progress.complete == true` → `cut_plan` (resolver gates +
`verify_audio=True` até `verify_passed == true` e
`export_blocked == false` (1ª passada ~45–60 s; repetições
instantâneas via cache por `plan_signature` — `force_verify=True`
invalida; `auto_apply_safe_actions=True` aplica ações seguras
com rollback); com `align_scope="all_kept"` no
plano final, alinhando todos os clipes mantidos e populando o
`aligned_words.json` completo para `vf-captions` e `vf-shorts`; semântica unificada:
`update_mode="replace"` para a lista completa e
`update_mode="merge"` apenas com `add_*` (`add_trim_clips=[...]`,
`add_discard_clip_ids=[...]`) / `verify_audio=True` — merge sem
`add_*` falha fechado) → `cut_export(targets=["kdenlive"],
output_dir="teste_completo_out")` (grava o cumulativo em
`stages/<stem>_cut.kdenlive` e `<stem>_final.kdenlive`).
Passe `channel_profile` uma única vez no `cut_analyze`/`cut_export`
(gravado no `JobState` e herdado por todos os MCPs seguintes) e use
`cut_locate_phrase` para achar `clip_id`/`word_index` exatos em trims
cirúrgicos, sem paginar o JSON gigante.

Confira a criação de `*_job_state.json`, `*_base_timeline.json` e
`*_edited_transcript.json`, e `0` arquivos `.mp4` gerados nesta etapa.
Guarde o `job_state_path` retornado: ele alimenta todas as etapas seguintes.
Logo após o export, rode o mapa de cena uma única vez:

```bash
uv run --project <raiz>/vf-core vf-core scene-map <job_state_path>
```

Ele grava `scene_map.json` no barramento (rostos/tela por segmento),
alimentando `vf-broll`, `vf-motion` e `vf-shorts` sem re-varrer o vídeo.

## Etapa 2 — `vf-broll` (B-roll denso + Ken Burns + `review.html`)


`broll_health` → `broll_suggest_slots(max_slots=0, density_sec=45.0, pair_video_and_image=True, pre_roll_sec=0.15)`
(alinhado à `anchor_word`: o B-roll entra 0,15 s **antes** da
palavra-chave — nunca antes do início da sentença — e sai depois
dela, com `covered_text` na janela; `variable_pacing=True` dá
durações de 2.5–5.5 s pelo arco da frase)
→ `broll_search_batch` em lote (1 cliente/catálogo, até 2 por slot;
`shared_cache_dir` compartilhado — default persistente entre
vídeos) e `source_mode="auto"` (todos os aprovados de
`~/.vf-studio/approved/broll` primeiro, completando online só o
necessário; ver `docs/MIDIA_APROVADA.md`) e `broll_search` buscando
em cascata pelo menos o suficiente para aplicar
**pelo menos 1 vídeo e 1 imagem para cada 45 segundos** do vídeo editado
(variedade de `zoom_in`,
`zoom_out`, `pan_left`, `pan_right`, `tilt_up`, `tilt_down`,
`diagonal_kb`, `slide_in_right`, `slide_in_bottom` com cover-crop
full-frame; mídia que
não preenche 16:9 usa `fit_mode="blur_bg"` no item — ou
`default_fit_mode` no apply — em vez de distorcer) → `broll_apply` com o
`job_state_path` atualizado e `generate_review_html=True`, enviando cada
item por `candidate_id` puro (só `candidate_id` + `start_sec` +
`end_sec` são obrigatórios — ou posicione por frase com
`anchor_phrase` + `duration_sec`, resolvido via `locate_phrase`:
escolha as palavras no texto limpo e confirme os tempos com
`broll_locate_phrase`, sem matemática manual; título, licença e créditos são herdados
do `broll_catalog.json` da busca; os guias Kdenlive preservam
`query`/`provider` de cada item) e com
`fade_in_sec`/`fade_out_sec` **dentro de cada item**, nunca como
argumentos do apply. Limites duros da busca: vídeo `<= 40 MB` e
`<= 180 s` (pré-corte `.mkv` na aplicação); downloads novos ficam
em `broll_pool/` (nada de mídia solta na raiz da saída).

**Não** rode `broll_cleanup_unused` ainda: a limpeza dos downloads
não referenciados só acontece no fim (Etapa 7, após os Shorts), para
não apagar originais que o `review.html` pode querer trocar.

Confira o `broll_candidates.html` do lote (top-3 por query com
preview, resolução e licença) para curadoria visual rápida, e o
`review.html` (com a `anchor_word` destacada, as
palavras cobertas e o seletor de mídia alternativa por card; clipes
`slide_in_*` sem fade duplo), a
contagem vídeo+imagem por janela de 45 s
(meta `1+1 / 45 s`), avisos `broll_image_upscaled` quando houver, e
`0` `.mp4` gerados. Se o usuário rearranjar a revisão interativa
(Drag & Drop), reaplique com `broll_apply_review` (1 passo:
recompila, valida, atualiza `CREDITS.md` e o dashboard) ou passando
`overrides_path` = `review_overrides.json` exportado no apply.

## Etapa 3 — `vf-motion` (compilação final unificada do vídeo longo)


`motion_health` (confira `matte_ok` — sempre igual a
`matte_health.ok`, **sem download implícito** de pesos; baixe o modelo
só com `allow_matte_download=True` explícito se quiser `text_behind`
real; com `matte_ok=false` e `text_behind` no projeto, rode
`baixar_assets.bat --fetch-matte` antes) →
`motion_suggest_camera_fx(mode="hybrid")` (só ênfases semânticas reais — hook,
pivô, métrica com unidade, pergunta, fechamento — desviando de
B-roll/WebMs e com snap às bordas reais da `V1`) →
`motion_apply` direto, de preferência `background=True` +
polling `motion_status(output_dir)` a cada 10–15 s (~1–2 min
com browser persistente; progresso/ETA incremental em
`motion_apply_result.json`) (**pelo menos 5 animações HTML distintas**
distribuídas ao longo do vídeo inteiro — `lower_third`,
`kpi_counter`, `line_chart` ou `bar_chart`, `comparison_table`,
`timeline_steps` ou `bullet_checklist` ou `quote_card` —
opcionalmente com `theme="bernardes_ai"`; **sem**
`motion_render_graphic` duplicado separadamente: cada placement
traz `anchor_text` exato da fala sincronizada,
`enforce_reading_time=True`, `asset_id` opcional e pode reusar
`local_path` de `.webm` pré-renderizado com alfa sem
re-renderizar) sem
`project_name` (default) e `generate_review_html=True`, incluindo
`camera_fx` na V1 (efeitos `zoom_in`, `zoom_out`, `punch_in`,
`punch_out`, `drift_pan`, `jump_punch_in`, `snap_zoom_in`,
`snap_zoom_out`, `micro_drift` combinados a partir das sugestões),
`>= 1` gráfico Web Animation em `V3`, `1` efeito `perspective_25d`
polido (PNG emoldurado + `qtblend` suave, `polish=True`) e
(se `[matte]` disponível) `1` efeito `text_behind` sincronizado pelos
segmentos-fonte da decupagem, com `fallback_on_matte_error=True` para
o letreiro nunca travar o fluxo.

Isto atualiza **1 único arquivo `.kdenlive` final**
(`teste_completo_out/<stem>_final.kdenlive`, estágios em
`stages/<stem>_motion.kdenlive`) contendo tudo junto no mesmo projeto,
com o retorno persistido em `motion_apply_result.json` (`status`/
`items_status` incrementais, warnings, contagens e caminhos — mesmo
se a sessão cair no meio — e `has_alpha == true` obrigatório em
todo `.webm` (alfa real VP9a verificado fail-closed:
`motion_webm_missing_alpha` reprova; **proibido**
`allow_broll_overlap=true` como contorno — sobreposição se corrige
cortando, movendo ou descartando, nunca autorizando manualmente):
decupagem (`V1`/`A1`), B-rolls vídeo+imagem (`V2`), motion (`V3`/`V4`),
áudio nivelado/ducked/SFX (`A1`/`A2`/`A3`) e legendas smart alinhadas
(`.ass`). Confira o `review_motion.html` e `0` `.mp4` gerados.

## Etapa 4 — `vf-audio` (A1 `-16 LUFS` + A2 ducking + A3 SFX)


`audio_health` → `audio_suggest_cues(max_sfx=4)` (lê os manifestos
`broll` + `motion` do job; SFX **básicos** — `whoosh`, `click`,
`pop`, `hit` — só em mudanças reais na tela, com `gain_db` sutil
de `-20` a `-14 dB`; com manifestos visuais, zero cue em midpoint) → `audio_search` com `source_mode="auto"` buscando `1` trilha
`kind="music"` com `allow_vocals=False` e `allow_attribution=True`
(aprovados exclusivos se `~/.vf-studio/approved/{sfx,music}` tiver
arquivos — zero HTTP; senão online, com trim de pico para `whoosh`
de 3,5–12 s)
(música/SFX CC-BY entram com crédito; `shared_cache_dir` opcional) e `min_duration_sec=60`
(sem voz; playlist `music_tracks` com 2 trilhas + `crossfade_sec`
se disponíveis) e `>= 3` efeitos
`kind="sfx"` sem voz falada (bloqueio anti-pronúncia da cascata
free/keyless/local, zero síntese procedural) → `audio_apply` com o
`job_state_path` atualizado, `dialogue_mode="auto"`,
`normalize_dialogue=True`, `dialogue_target_lufs=-16.0`,
`voice_polish="clean"`, `ducking_mode="tight_adaptive"` e
`generate_review_html=True`, referenciando música e SFX por
`candidate_id` do `audio_catalog.json` (downloads em `audio_pool/`;
itens SFX com schema `at_sec`/`max_duration_sec`/`category`/`gain_db`
e `align_peak=True` (pico alinhado ao corte);
a limpeza `audio_cleanup_unused` só roda no fim, na Etapa 7).
Os ganhos e o loop da cama vão
**dentro do item de música** (`loop`, `base_gain_db` e `duck_gain_db`
de cada item), nunca como argumentos do apply.

Confira o `review_audio.html`, o `dialogue_mode_used` (track_gain ou
normalized_wav com `dialogue_a1_norm.wav`), `true_peak_dbtp`/
`effective_lufs`/`target_reached` (atenção ao warning
`dialogue_lufs_target_not_reached`) e `0` `.mp4` gerados.

## Etapa 5 — `vf-captions` (smart captions + anticolisão V2/V3)


`captions_health` → `captions_presets` → `captions_suggest_smart` →
`captions_generate` usando `job_state_path` da Etapa 1
(o modo `smart` lê o `dialogue_a1_norm.wav` da Etapa 4 e os
manifestos `broll` (Etapa 2) + `motion` (Etapa 3) do job como
janelas bloqueadas/suaves: zero legenda sobre WebM/B-roll e
zero legenda travada; `captions_ass` sai com
`provider/license="generated"`),
(opcionalmente `channel_profile="bernardes_ai"` ou
`"canal_principal"` no início para herdar tema/preset do canal),
`caption_mode="smart"`, `smart_max_moments=0` (auto-escala 12–22% em
vídeos longos), `smart_hook_preset="opus_punch"`,
`style_rotation=["editorial_gold", "cyber_neon", "cinema_pill", "mono_terminal", "opus_punch"]`
(os 5 estilos alternam ciclicamente nos momentos do corpo; o gancho
mantém o preset do hook), `preset="editorial_gold"` (base),
`highlight_mode="active_word"`,
`size_rotation=["pequena", "media", "grande"]` (1º terço
`pequena`, 2º `media`, 3º `grande`), `tail_linger_sec=0.22`,
`min_last_word_sec=0.22`, `align_words="auto"`
(reusa `aligned_words.json` do `vf-cut` quando presente) e
`text_corrections` se necessário (ex.: `{"team minis": "Gemini"}`) e,
opcionalmente, `theme="bernardes_ai"` (ou `"canal_principal"`) para
herdar cor ativa e fonte do `BrandTheme` em todos os estilos.

Confira `selected_moments` (gancho `is_hook` nos primeiros 30 s, nenhum
terminando em conector suspenso), `range_presets`, o status do
alinhamento (`alignment_applied`/`alignment_reason`/
`reused_cut_alignments`/`reuse_reason`; confira
`reused_cut_alignments > 0` quando o `vf-cut` já alinhou) e ausência
de `.mp4`. As legendas passam pelo clamp acústico anti-travamento
sobre o áudio editado (nenhuma palavra fica presa após o fim da fala). Sem
`project_name`, grava `stages/<stem>_captions.kdenlive` +
`<stem>_final.kdenlive`.

## Etapa 6 — `vf-shorts` (3 projetos de Shorts diferentes)


`shorts_health` → `shorts_suggest_hooks(max_hooks=5)` → escolha **3
ganchos distintos** (sem terminar em conector suspenso) e chame
`shorts_create` 3 vezes com `generate_qa_sheet=True` (cada Short ganha
seu `qa_contact_sheet.png` vertical 9:16 para conferência visual):

- `short_01/short_01.kdenlive` com `layout="full_face"`
  (legendas `caption_size="pequena"`);
- `short_02/short_02.kdenlive` com `layout="split_screen"` usando
  vários B-rolls distintos da Etapa 2 em `bottom_media_paths`
  (evitando `short_bottom_media_excessive_loop`; legendas
  `caption_size="media"`) (`.mp4` ou `.mkv` pré-cortado
  são aceitos; `bottom_fit_mode="cover"`, metade inferior 100%
  preenchida com `avfilter.crop`);
- `short_03/short_03.kdenlive` com `layout="screen_speaker_split"`
  (cabeça/ombros do apresentador na metade superior via crop seguro
  `tight_head` — rosto inteiro, nunca cortado na borda — e a tela
  apresentada na metade inferior: mesma fonte recortada longe da
  facecam de canto, ou `bottom_media_path` se informado;
  `bottom_fit_mode="blur_bg"` compõe fundo desfocado quando a mídia
  inferior não for 16:9). Legendas com `caption_size="grande"`.

Confira `tracking_method`/`warnings` de cada Short
(`face_tracking_fallback_centered` quando o rastreio cai no centro;
`speaker_x_hint` força `manual_hint`) e o diagnóstico
`segment_tracking` de cada segmento (`reason`, `mean_luma`,
`frames_decoded`, `suggested_speaker_x_hint`).

Para cada Short, rode `captions_generate(..., caption_mode="full",
preset="opus_punch", align_words="auto", caption_position="lower_third")`
sobre o `job_state_path` daquele Short (`short_01` com
`caption_size="pequena"`, `short_02` com `caption_size="media"` e
`short_03` com `caption_size="grande"`), atualizando cada
`short_0X.kdenlive` **no lugar**
(in-place, sem criar `<stem>_final.kdenlive` novo) com legendas 9:16.

Se o vídeo for curto demais (< 90 s) para 3 janelas sem sobreposição,
gere quantas couberem e avise explicitamente quais faltaram.

## Etapa 7 — Validação final (`vf-core validate-project` + QA visual)


Se houve `broll_apply_review(..., refresh_downstream=True)` (ou
`vf-core refresh-downstream <job_state>`), áudio e legendas já
foram recalculados em cascata — confira `stale_stages` vazio no
`JobState`. Só agora, após os Shorts, rode `broll_cleanup_unused` e
`audio_cleanup_unused` (se ainda não rodaram) e a limpeza de cache
(`clean-cache`) abaixo.

Via CLI do `vf-core`, sem depender do binário no `PATH`:

```bash
uv run --project <raiz>/vf-core vf-core validate-project teste_completo_out/<stem>_final.kdenlive --job-state <job_state_path> --summary
uv run --project <raiz>/vf-core vf-core qa-sheet teste_completo_out/<stem>_final.kdenlive --output-dir teste_completo_out --job-state <job_state_path> --timeout 0
uv run --project <raiz>/vf-core vf-core youtube-pack teste_completo_out --job-state <job_state_path>
uv run --project <raiz>/vf-core vf-core extract-thumbnails teste_completo_out/<stem>_final.kdenlive teste_completo_out --job-state <job_state_path>
uv run --project <raiz>/vf-core vf-core dashboard teste_completo_out --job-state <job_state_path>
uv run --project <raiz>/vf-core vf-core clean-cache teste_completo_out
```

Confira `ok == true` e `attributions_complete == true` no relatório
(o `--summary` imprime só o resumo: contagens, atribuições e áudio),
mais `editorial_checks.motion_alpha_ok == true`,
`editorial_checks.v3_v4_graphic_overlaps == []` e
`editorial_checks.cross_stage_duplicate_sources == []`
de validação, a geração de
`final_validation_report.json` e **`CREDITS.md`** (tabela de
atribuições pronta para a descrição), além das imagens da contact
sheet de QA visual.

## Etapa 8 — Relatório final (zero `.mp4` automático)


Entregue um resumo estruturado contendo:

- caminho do `.kdenlive` longo unificado (`<stem>_final.kdenlive`),
  contendo V1 com `camera_fx`/A1 (cortes), V2/V3/V4 (B-roll + motion),
  `.ass` smart alinhado, A1/A2/A3 de áudio, e os intermediários em
  `stages/`;
- caminhos dos 3 projetos de Shorts (`short_01`, `short_02`, `short_03`);
- caminhos de `review.html`, `review_audio.html` e `review_motion.html`;
- caminhos de `final_validation_report.json` e `CREDITS.md`;
- caminho de `motion_apply_result.json` e os `qa_contact_sheet.png`
  dos Shorts (`short_01`/`short_02`/`short_03`) — **inspecione
  visualmente** os `qa_contact_sheet.png` (longo e Shorts, que
  amostram legendas) conferindo a legibilidade dos 3 tamanhos
  (`pequena`/`media`/`grande`) antes de fechar este relatório;
- tabela de licenças/atribuições de todos os assets usados;
- estatísticas: vídeos/imagens de B-roll aplicados vs. meta `1+1 / 45 s`,
  status do alinhamento CTC (`alignment_applied`/`alignment_reason`/
  `reused_cut_alignments`), modo de normalização da A1
  (`dialogue_mode_used`/`target_reached`), efeitos `camera_fx` na V1 e
  `tracking_method` de cada Short;
- pergunta única final oferecendo renderização opt-in via
  `motion_render` (`melt.exe`) apenas se o usuário pedir.

## Resiliência controlada

Se, em ambiente sem internet, `broll_search` ou `audio_search` retornar `0`
resultados online e não houver pasta local, reporte explicitamente qual
etapa ficou sem mídia externa, registre os `warnings` retornados e continue
as demais etapas sem inventar mídia procedural. Se o browser local ou o
extra `[matte]` estiverem ausentes, reporte as etapas de `vf-motion`
afetadas e siga com o restante.

## Organização final

Rode `vf-core organize-output <pasta-do-projeto>`: a raiz mantém
apenas `.kdenlive` (e `.mp4` opt-in) finais — todo o restante
vive em `_dados/`. Inspecione visualmente o `_dados/relatorios/qa_contact_sheet.png` (apresentador
centralizado nos Shorts) antes do relatório. Para o cache compartilhado,
`vf-cut reuse-or-status <video>` e `vf-core cache-status <video>` mostram o
reuso sem rodar Whisper de novo; rode `vf-core cache-prune <dir-do-cache>`
para expirar entradas antigas/excedentes do `_vf_cache/`.
````

## File: vf-audio/src/vf_audio/mcp_server.py
````python
"""FastMCP server for free music/SFX and Kdenlive audio projects."""
⋮----
mcp = FastMCP("vf-audio", version=__version__)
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
def _approved_media_health() -> dict[str, Any]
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
provider_status = providers_status()
keyed = [
keyless = [
capability_summary = {
⋮----
def run_self_check() -> dict[str, Any]
⋮----
"""Return the health payload used by installers and setup_local."""
⋮----
def _resolve_from(base: Path, raw: str) -> Path
⋮----
path = Path(raw).expanduser()
⋮----
job_path = Path(job_state_path).expanduser()
job = read_json_model(job_path, JobState)
raw = transcript_path or job.edited_transcript_path
⋮----
path = _resolve_from(job_path.parent, raw)
⋮----
transcript = read_json_model(path, EditedTranscript)
⋮----
video = Path(video_path).expanduser().resolve()
⋮----
source = _resolve_from(
⋮----
raw = job.manifests.get(stage)
⋮----
candidates = [
captions_raw = job.manifests.get("captions")
⋮----
manifest_path = _resolve_from(job_path.parent, captions_raw)
⋮----
@tool_guard
def audio_health_impl(work_dir: str = "") -> dict[str, Any]
⋮----
"""Report FFmpeg, melt, NVENC, providers and package versions."""
⋮----
@mcp.tool
def audio_health(work_dir: str = "") -> dict[str, Any]
⋮----
"""Suggest one music bed plus spaced SFX cues from the timeline."""
⋮----
_profile = resolve_job_profile(
occupancy = (
cues = suggest_audio_cues(
⋮----
cues = [cue for cue in cues if cue.kind != "music"]
⋮----
cues = [cue for cue in cues if cue.kind != "sfx"]
⋮----
"""Search free providers in cascade and download valid audio."""
effective_min = min_duration_sec
effective_local = local_audio_dir
⋮----
_profile = resolve_job_profile(job_state_path)
⋮----
effective_min = _profile.music_min_duration_sec
⋮----
effective_local = (
⋮----
"""Apply dialogue gain, ducked music and SFX without generating MP4."""
result = apply_audio_project(
⋮----
voice_polish=voice_polish,  # type: ignore[arg-type]
ducking_mode=ducking_mode,  # type: ignore[arg-type]
⋮----
"""Apply dialogue gain, ducked music and SFX without generating MP4.

    ``music``/``music_tracks`` são ``MusicPlacement`` (``asset_id``
    opcional: derivado de ``candidate_id``, do stem de ``local_path``
    ou ``music_XX``) e ``sfx`` são ``SfxPlacement``
    (``at_sec``/``max_duration_sec``/``category``); ``candidate_id``
    puro resolve ``local_path`` e créditos via ``audio_catalog.json``.
    """
⋮----
@tool_guard
def audio_cleanup_unused_impl(output_dir: str) -> dict[str, Any]
⋮----
"""Remove unreferenced downloads from ``audio_pool/``."""
⋮----
@mcp.tool
def audio_cleanup_unused(output_dir: str) -> dict[str, Any]
⋮----
"""Render an audio .kdenlive to MP4 explicitly via melt."""
result = render_audio_kdenlive(
⋮----
def main(argv: list[str] | None = None) -> int
⋮----
parser = argparse.ArgumentParser(prog="vf-audio-mcp")
⋮----
args = parser.parse_args(argv)
⋮----
payload = run_self_check()
````

## File: vf-broll/src/vf_broll/providers.py
````python
"""Free B-roll provider cascade with keyless fallbacks and safe downloads."""
⋮----
USER_AGENT = (
MAX_VIDEO_BYTES = 40 * 1024 * 1024
MAX_VIDEO_DURATION_SEC = 180.0
_UNSAFE_CONTENT_TERMS = (
ARCHIVE_MAX_VIDEO_BYTES = MAX_VIDEO_BYTES
HTTP_TIMEOUT_SEC = 20.0
MIN_LONG_SIDE = 640
MIN_VIDEO_LONG_SIDE = 960
_SPACE_QUERY_TERMS = (
SearchKind = Literal["any", "video", "image"]
Orientation = Literal["landscape", "portrait", "any"]
⋮----
VIDEO_EXTENSIONS = {".mp4", ".webm", ".mov", ".m4v"}
IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp"}
_OPENVERSE_LICENSES = ("cc0", "pdm", "by", "by-sa")
_WIKIMEDIA_API = "https://commons.wikimedia.org/w/api.php"
RETRY_STATUS_CODES = frozenset({429, 500, 502, 503, 504})
RETRY_DELAYS = (0.4, 1.2)
_RATE_LIMIT_THRESHOLD = 3
_MAX_BATCH_WARNINGS = 25
⋮----
class _RateLimitBreaker
⋮----
"""Per-batch circuit breaker: opens after 3 HTTP 429 per provider."""
⋮----
def __init__(self) -> None
⋮----
def is_open(self, provider: str) -> bool
⋮----
def record_rate_limit(self, provider: str) -> bool
⋮----
"""Count one 429 failure; True only on the transition to open."""
⋮----
def _is_rate_limit_error(exc: BaseException) -> bool
⋮----
response = getattr(exc, "response", None)
⋮----
def _cap_batch_warnings(warnings: Sequence[str]) -> list[str]
⋮----
"""Deduplicate (order-preserving) and cap batch warnings at 25."""
unique = list(dict.fromkeys(warnings))
⋮----
def providers_status() -> dict[str, Any]
⋮----
"""Report optional API keys and the always-available keyless providers."""
⋮----
delays = list(RETRY_DELAYS if retry_delays is None else retry_delays)
⋮----
request_kwargs: dict[str, Any] = {
⋮----
response = client.get(url, **request_kwargs)
⋮----
response = _request_with_retry(
⋮----
def _safe_stem(value: str) -> str
⋮----
stem = re.sub(r"[^a-zA-Z0-9_-]+", "-", value).strip("-_")
⋮----
def _clean_source_url(value: object) -> str
⋮----
"""Drop truncated/malformed source URLs instead of propagating them."""
text = str(value or "").strip()
⋮----
def _fold_tokens(text: str) -> list[str]
⋮----
folded = unicodedata.normalize("NFKD", text.casefold())
folded = "".join(
⋮----
def _relevance_score(query: str, title: str) -> float
⋮----
query_tokens = set(_fold_tokens(query))
⋮----
title_tokens = set(_fold_tokens(title))
matched = len(query_tokens & title_tokens)
⋮----
def _resolution_bonus(width: int) -> float
⋮----
"""Deterministic image-resolution ranking bonus (tie-break)."""
⋮----
def _license_version_from_text(raw: object) -> str
⋮----
match = re.search(r"(\d+\.\d+)", str(raw or ""))
⋮----
def _split_license_version(label: str) -> tuple[str, str]
⋮----
match = re.match(r"^(.*?)\s+(\d+\.\d+(?:\.\d+)?)$", label.strip())
⋮----
def _clean_creator(raw: object) -> str
⋮----
raw = ", ".join(str(item) for item in raw if str(item).strip())
text = re.sub(r"<[^>]+>", " ", str(raw or ""))
text = " ".join(html.unescape(text).split())
⋮----
key = os.environ.get("PEXELS_API_KEY", "")
⋮----
headers = {"Authorization": key}
params: dict[str, Any] = {"query": query, "per_page": max(1, limit)}
⋮----
payload = _get_json(
candidates: list[BrollCandidate] = []
⋮----
files = [
⋮----
chosen = max(
user = item.get("user") or {}
⋮----
candidates = []
⋮----
source = item.get("src") or {}
url = (
⋮----
key = os.environ.get("PIXABAY_API_KEY", "")
⋮----
per_page = max(1, min(limit, 200))
⋮----
videos = item.get("videos") or {}
chosen: dict[str, Any] | None = None
⋮----
entry = videos.get(name) or {}
⋮----
chosen = entry
⋮----
params: dict[str, Any] = {
⋮----
license_name = str(item.get("license") or "").lower()
url = item.get("url")
⋮----
filetype = "video" if kind == "video" else "bitmap"
params = {
info_key = "imageinfo"
mime_prefix = "video/" if kind == "video" else "image/"
payload = _get_json(client, _WIKIMEDIA_API, params=params)
pages = (payload.get("query") or {}).get("pages") or {}
⋮----
infos = page.get(info_key) or []
⋮----
info = infos[0]
mime = str(info.get("mime") or "")
url = info.get("url")
⋮----
metadata = info.get("extmetadata") or {}
⋮----
def _parse_ia_duration(raw: object) -> float
⋮----
text = str(raw).strip()
⋮----
total = 0.0
⋮----
total = total * 60.0 + float(part)
⋮----
def _archive_license_label(raw: object) -> str | None
⋮----
text = " ".join(str(raw or "").upper().split())
⋮----
docs = ((payload.get("response") or {}).get("docs") or [])[:limit]
⋮----
identifier = str(doc.get("identifier") or "")
⋮----
metadata_payload = _get_json(
metadata = metadata_payload.get("metadata") or {}
license_label = _archive_license_label(
⋮----
files = metadata_payload.get("files") or []
⋮----
def _mp4_size(entry: dict[str, Any]) -> int
⋮----
mp4_files = [
⋮----
chosen = max(mp4_files, key=_mp4_size)
filename = str(chosen.get("name") or "")
⋮----
items = ((payload.get("collection") or {}).get("items") or [])[:limit]
⋮----
data_list = item.get("data") or []
⋮----
data = data_list[0]
⋮----
nasa_id = str(data.get("nasa_id") or "")
collection_url = str(item.get("href") or "")
download_url = ""
⋮----
download_url = collection_url
⋮----
listing = _get_json(client, collection_url)
urls = (
mp4_urls = [
preferred = [
chosen_pool = preferred or mp4_urls
⋮----
download_url = chosen_pool[0]
⋮----
root = Path(local_media_dir).expanduser()
⋮----
extensions = VIDEO_EXTENSIONS if kind == "video" else IMAGE_EXTENSIONS
⋮----
probe = probe_media(path)
⋮----
duration = probe.duration_sec
⋮----
duration = 0.0
⋮----
def _video_suffix(url: str) -> str
⋮----
suffix = Path(url.split("?", 1)[0]).suffix.lower()
⋮----
def _candidate_filename(candidate: BrollCandidate) -> str
⋮----
stem = _safe_stem(candidate.candidate_id)
⋮----
head = client.head(url, timeout=60.0)
⋮----
head = None
⋮----
length_header = head.headers.get("content-length")
⋮----
declared = int(length_header)
⋮----
declared = 0
⋮----
total = 0
⋮----
"""Shared downloads dir when a shared cache is active."""
⋮----
candidate = downloads_dir / filename
⋮----
dest = downloads_dir / filename
temporary = downloads_dir / f".{filename}.{uuid4().hex}.tmp"
⋮----
local = Path(candidate.local_path or candidate.download_url)
⋮----
duration = candidate.duration_sec
⋮----
destination = destination_dir / _candidate_filename(candidate)
temporary = destination.with_name(
⋮----
cached = _cached_download_file(
⋮----
converted = destination.with_name(
⋮----
validated = candidate.model_copy(
⋮----
"""Download and validate one candidate into ``destination_dir``."""
dest_dir = Path(destination_dir)
⋮----
def _is_space_query(query: str) -> bool
⋮----
folded = unicodedata.normalize("NFKD", (query or "").casefold())
⋮----
key = os.environ.get("UNSPLASH_ACCESS_KEY", "")
⋮----
urls = item.get("urls") or {}
download_url = (
⋮----
links = item.get("links") or {}
⋮----
key = os.environ.get("COVERR_API_KEY", "")
⋮----
items = payload
⋮----
items = (
⋮----
items = []
⋮----
filtered_ai = 0
⋮----
is_ai = item.get("is_ai") is True or (
⋮----
value = item.get(field)
⋮----
download_url = value
⋮----
creator_raw = (
⋮----
default = ["pexels", "pixabay"]
⋮----
# Explicit allowlist always wins; without one, NASA only
# serves space-themed queries.
⋮----
default = [name for name in default if name != "nasa"]
⋮----
allowed = set(default)
⋮----
def _is_unsafe_content(candidate: BrollCandidate) -> bool
⋮----
"""True when title/creator/URLs match unsafe-content terms."""
folded = unicodedata.normalize(
⋮----
"""Atomically claim ``candidate_id``; True when newly claimed."""
⋮----
"""Ranked approved-folder candidates (provider="approved")."""
media_filter = kind if kind in {"video", "image"} else "all"
files = list_approved_media(
⋮----
media_filter=media_filter,  # type: ignore[arg-type]
⋮----
suffix = path.suffix.lower()
is_video = suffix in VIDEO_EXTENSIONS
⋮----
duration = float(probe.duration_sec)
cand_kind: Literal["video", "image"] = "video"
⋮----
cand_kind = "image"
⋮----
suffix_hash = hashlib.sha1(
scoring_text = f"{path.parent.name} {path.stem}"
⋮----
catalog_path = Path(output_dir) / "broll_catalog.json"
catalog: dict[str, Any] = {}
⋮----
existing = json.loads(
⋮----
existing = None
⋮----
catalog = existing
⋮----
_existing = catalog.get(candidate.candidate_id)
_queries: list[str] = []
⋮----
_prev = _existing.get("queries")
⋮----
_queries = [str(q) for q in _prev]
⋮----
_queries = [str(_existing["query"])]
⋮----
temporary = catalog_path.with_name(
⋮----
_AI_GENERATED_MARKERS = (
⋮----
def is_ai_generated_candidate(candidate: BrollCandidate) -> bool
⋮----
"""True for unambiguously AI-generated media (never approved).

    Approved local media is always trusted; detection requires
    explicit phrases/markers, never the bare token ``ai``.
    """
⋮----
haystack = " ".join(
haystack = haystack.replace("_", " ").replace("-", " ")
⋮----
_GENERIC_SCENE_FALLBACKS: dict[str, str] = {
⋮----
"""Expand single generic terms into concrete visual scenes.

    Returns ``(query, expanded)``; only 1-token queries in the
    banned set are rewritten (context keywords win, then the
    per-term fallback scene).
    """
tokens = _fold_tokens(query)
⋮----
scene = _scene_for_folded(f"{query} {context_text}")
⋮----
scene = _GENERIC_SCENE_FALLBACKS.get(tokens[0])
⋮----
"""Cascade free providers, download valid media and return warnings."""
⋮----
query = query.strip()
⋮----
kinds: list[Literal["video", "image"]] = (
output = Path(output_dir)
results: list[BrollCandidate] = []
warnings: list[str] = []
⋮----
cache = (
cache_namespace = "broll"
cache_key = "|".join(
⋮----
cached_items = cache.get(cache_namespace, cache_key)
⋮----
restored: list[BrollCandidate] = []
cache_valid = True
⋮----
restored_candidate = BrollCandidate.model_validate(
except Exception:  # noqa: BLE001 - stale cache refetches
cache_valid = False
⋮----
order = _provider_order(
⋮----
remaining = limit - len(results)
fetch_limit = min(50, max(remaining * 6, 12))
⋮----
candidates = _local_candidates(
⋮----
candidates = _pexels_candidates(
⋮----
candidates = _pixabay_candidates(
⋮----
candidates = _openverse_candidates(
⋮----
candidates = _archive_video_candidates(
⋮----
candidates = _unsplash_candidates(
⋮----
candidates = _nasa_video_candidates(
⋮----
candidates = _wikimedia_candidates(
⋮----
kept_videos: list[BrollCandidate] = []
⋮----
candidates = kept_videos
⋮----
candidates = [
relevant = [
⋮----
candidates = sorted(
_specific_tokens = [
⋮----
folded_title = _fold(candidate.title or "")
⋮----
kept = [
⋮----
candidates = kept
⋮----
_claim_key = (
⋮----
validated = _validated_candidate(
⋮----
client_ctx = (
⋮----
tokens = [
⋮----
before = len(results)
⋮----
"""Write an offline top-3-per-query candidate curation page."""
⋮----
sections: list[str] = []
⋮----
items = list(entry.get("items") or [])[:3]
⋮----
query = _html.escape(str(entry.get("query") or ""))
cards: list[str] = []
⋮----
local = str(getattr(item, "local_path", "") or "")
local_path = Path(local).expanduser() if local else None
preview = ""
⋮----
uri = local_path.resolve().as_uri()
⋮----
uri = ""
⋮----
preview = (
⋮----
width = int(getattr(item, "width", 0) or 0)
height = int(getattr(item, "height", 0) or 0)
resolution = (
duration = float(getattr(item, "duration_sec", 0.0) or 0.0)
duration_label = (
candidate_id = str(
title_html = _html.escape(
provider_html = _html.escape(
license_html = _html.escape(
⋮----
document = (
target = output / "broll_candidates.html"
⋮----
temporary = target.with_name(f".{target.name}.{uuid4().hex}.tmp")
⋮----
"""Run N searches sharing one HTTP client and one catalog write.

    Identical queries (normalized query/kind/orientation/limit) are
    deduplicated to a single execution within the batch; unique
    queries run with at most 2 concurrent workers. The catalog is
    persisted exactly once at the end. Output order and count match
    the input list exactly, duplicates included.
    """
⋮----
parsed: list[dict[str, Any]] = []
⋮----
def dedup_key(item: dict[str, Any]) -> tuple[str, str, str, int]
⋮----
normalized_query = " ".join(item["query"].casefold().split())
⋮----
unique: dict[tuple[str, str, str, int], dict[str, Any]] = {}
⋮----
def run_one(item: dict[str, Any]) -> tuple[list[BrollCandidate], list[str]]
⋮----
results_by_key: dict[tuple[str, str, str, int], tuple[list[BrollCandidate], list[str]]] = {}
breaker = _RateLimitBreaker()
used_ids: set[str] = set()
used_lock = threading.Lock()
⋮----
futures = {
⋮----
all_candidates = [
⋮----
results_by_query: list[dict[str, Any]] = []
all_warnings: list[str] = []
⋮----
capped = _cap_batch_warnings(all_warnings)
⋮----
log_path = output / "cache" / "broll_warnings.json"
⋮----
temporary = log_path.with_name(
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
job_path = Path(args.job_state)
job = read_json_model(job_path, JobState)
base = _load_base_timeline(job, job_path)
⋮----
output = Path(args.output)
⋮----
raw = Path(job.scene_map_path).expanduser()
⋮----
output = job_path.parent / "scene_map.json"
scene_map = build_scene_map(base, output)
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
````

## File: vf-core/src/vf_core/contracts.py
````python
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
````

## File: vf-motion/src/vf_motion/__init__.py
````python
"""Web Animation alpha graphics and Kdenlive motion projects."""
⋮----
__version__ = "1.13.0"
````

## File: vf-motion/AGENTS.md
````markdown
# vf-motion v1.13.0 — Web Animation Kdenlive-first

Você opera o `vf-motion` via MCP. Trabalhe sobre `job_state.json` +
`edited_transcript.json` (modo `2b`) e **não gere MP4** no fluxo normal.

## Pergunta única no início

Confirme: pasta do projeto (`job_state.json`) ou vídeo avulso, quais
gráficos/efeitos entram (template, 2.5D, texto atrás), janelas e mídia
local para perspectiva.

## Fluxo obrigatório

1. `motion_health` (`smoke_matte=True` opcional, sem baixar pesos):
   confira FFmpeg/ffprobe, `melt_ok`, NVENC, browser local, Playwright,
   extra `[matte]`, cache do modelo e `frei0r.c0rners`.
2. `motion_templates`: escolha entre os 16 templates (`kpi_counter`,
   `bar_chart`, `lower_third`, `news_card`, `kinetic_title`, `callout_box`,
   `line_chart`, `donut_chart`, `comparison_table`, `timeline_steps`,
   `quote_card`, `bullet_checklist`, `code_block`, `terminal_command`,
   `architecture_flow`, `prompt_card`), com `theme`/`theme_path` de
   `BrandTheme` (`bernardes_ai`, `canal_principal`, `default`); perfil herdado do `JobState.channel_profile` e `motion_locate_phrase`.
3. `motion_render_graphic` (opcional): gere só o asset WebM VP9 com alfa
   real a partir de template + params (deadline proporcional, sem travar).
   `motion_capture_web_scroll`: capture uma página rolando para MP4.
   `motion_suggest_camera_fx`: sugira efeitos de câmera na V1 só em
   ênfases semânticas reais (hook, pivô, métrica com unidade, pergunta,
   fechamento), desviando de B-roll, WebMs, gráficos V3/V4 e tela (ocupação total).
4. `motion_apply` (`background=True` + polling `motion_status`/`motion_cancel` para lotes longos; progresso por item no `motion_apply_result.json`): aplique os itens ao envelope cumulativo:
   - `kind="graphic"`: Web Animation transparente (`z_hint=20`, sobre V1;
     `screen_zone` + anticolisão com legendas via `--vf-bottom-safe`; renders idênticos reusam cache por hash SHA-256 (`assets/motion/.<id>.hash`, `meta["cached"]`) sem re-renderizar;
     `asset_id` é opcional (auto `g01`/`persp01`/`tb01`), `anchor_text`
     sincroniza o início à palavra falada, `enforce_reading_time=True`
     garante o tempo mínimo de leitura e `local_path` de `.webm` com alfa
     é reusado sem re-renderizar; `allow_broll_overlap` vai para a meta;
   - `kind="perspective_25d"`: mídia com `corners` 2.5D (`z_hint=15`),
     polida por padrão (`polish=True`: PNG emoldurado + `qtblend` suave);
   - `kind="web_scroll"`: captura rolando (`url`, `z_hint=20`);
   - `kind="text_behind"`: letreiro (`z_hint=20`) + apresentador recortado
     com alfa (`z_hint=30`) — janela de no máximo 8 s, exige `[matte]`;
     `fallback_on_matte_error=True` mantém só o letreiro com warning;
   - `kind="camera_fx"`: movimento de câmera na V1 (`effect` = `zoom_in`,
     `zoom_out`, `punch_in`, `punch_out`, `drift_pan`, `jump_punch_in`,
     `snap_zoom_in`, `snap_zoom_out`, `micro_drift`, `drop_in`, `drop_out`, `drop_in_slow_zoom_out`, `slow_zoom_in_drop_out`) via
     `meta["v1_camera_fx"]`, sem asset próprio.
5. Confira `kdenlive_path`, `manifest_path`, `review_motion.html`,
   `job_state_path` e as contagens no retorno.
6. Só gere MP4 se o usuário pedir: `motion_render` (`preview`/`final`).

## Regras

- **Nunca** chame `motion_render` no fluxo normal; `2b` não cria `.mp4`.
- `motion_apply` preserva `cut`/`captions`/`broll`/`audio` no
  `job_state.json` e valida itens dentro do `BaseTimeline`.
- Templates são 100% offline (zero CDN) e renderizam frame a frame pelo
  relógio `__vfSetTime` no Edge/Chrome local — sem baixar Chromium extra.
- Preserve `opencode.json` local; nunca altere o config global.
- Em erro, use `error_code`/`fix_hint`; não apague artefatos.
- Ao terminar, mostre paths gerados, itens aplicados e se o render foi
  opt-in.
````

## File: vf-shorts/src/vf_shorts/__init__.py
````python
"""9:16 Shorts projects with face tracking and split-screen."""
⋮----
__version__ = "1.13.0"
````

## File: vf-shorts/AGENTS.md
````markdown
# vf-shorts v1.13.0 — Shorts 9:16 Kdenlive-first

Você opera o `vf-shorts` via MCP. Trabalhe sobre `job_state.json` +
`edited_transcript.json` (modo `2b`) e **não gere MP4** no fluxo normal.

## Pergunta única no início

Confirme: pasta do projeto (`job_state.json`) ou vídeo avulso, janela do
Short (`start_sec`/`end_sec`) ou gancho sugerido, layout (`full_face`,
`split_screen` ou `screen_speaker_split`) e mídia inferior/`bottom_media_path` quando aplicável.

## Fluxo obrigatório

1. `shorts_health`: confira FFmpeg/ffprobe, `melt_ok`, NVENC e OpenCV.
2. `shorts_suggest_hooks`/`shorts_locate_phrase`: peça 3–5 ganchos virais (25–55 s, frases
   completas, não sobrepostos; CTA no meio penaliza −2,5 e vídeos
   ≥180 s exigem 15 s entre hooks) com `recommended_layout` e score
   (`screen_speaker_split` quando o trecho menciona tela/código).
3. `shorts_create`: crie o projeto 9:16 do Short na própria pasta-envelope (internos em `_dados/`, só `short_XX.kdenlive` na raiz; crop único `avfilter.crop` sem duplo `qtblend`):
   - fatia `BaseTimeline` + `EditedTranscript` (tempos de fonte preservados);
   - `layout="full_face"`: apresentador em tela cheia com face tracking
     multi-estágio (CLAHE `alt2`/`default`/`profile`/`upperbody` →
     `motion_centroid` → centrado) por segmentos-fonte, deadzone + EMA,
     ≤25 keyframes `qtblend`; retornos trazem `tracking_method`,
     `speaker_cx_median` e `warnings` (`face_tracking_fallback_centered`
     quando centrado); `speaker_x_hint` força `manual_hint`;
   - `layout="split_screen"` (loop de bottom em vídeo >3x avisa; `max_loop_repeats` trava): apresentador recortado na metade superior e
     `bottom_media_path` (imagem cover-cropped ou vídeo em loop com
     `avfilter.crop` cobrindo 100% da metade inferior, sem tela preta;
     `bottom_fit_mode="blur_bg"` compõe fundo desfocado em proxy);
   - `layout="screen_speaker_split"`: cabeça/ombros do apresentador na
     metade superior (crop seguro `tight_head`, rosto inteiro) e a tela
     apresentada na inferior (mesma fonte recortada longe da facecam de
     canto, ou `bottom_media_path`); todos os layouts usam
     `compute_safe_face_crop` (100% da caixa facial dentro do crop);
   - `aligned_words.json` do `vf-cut` é fatiado para a pasta do Short e
     apontado em `JobState.cut_aligned_words_path` (reuso CTC nas legendas);
   - `scene_map.json` do job é reutilizado no tracking (sem re-rodar
     OpenCV) e cada Short ganha `SHORTS_UPLOAD.md` pronto para publicar;
   - `subtitle_ass_path` opcional embute o `.ass` 9:16 no envelope.
   - `faceless_broll` (Dark): sem V1, B-rolls cobrindo 100% a cada 3–5 s;
     `split_screen` aceita `bottom_media_paths` rotativos a cada 4–6 s.
4. Confira `kdenlive_path`, `job_state_path`, layout, janela e
   `face_points` no retorno.
5. Só gere MP4 se o usuário pedir: `shorts_render` (`preview`/`final`).

## Regras

- **Nunca** chame `shorts_render` no fluxo normal; `2b` não cria `.mp4`.
- Cada Short vive em `output_dir/<short_name>/` com base/transcript/job
  próprios fatiados — não altere o job original do vídeo longo.
- Rosto ausente mantém o último centro âncora (sem saltos); sem detecção,
  o cover fica centrado.
- Preserve `opencode.json` local; nunca altere o config global.
- Em erro, use `error_code`/`fix_hint`; não apague artefatos.
- Ao terminar, mostre o `.kdenlive` do Short, layout, janela fatiada e se
  o render foi opt-in.
````

## File: vf-audio/src/vf_audio/pipeline.py
````python
"""Kdenlive-first audio pipeline: dialogue gain, ducking and SFX."""
⋮----
def _clean_source_url(value: str) -> str
⋮----
def _resolve_path(base: Path, raw: str) -> Path
⋮----
path = Path(raw).expanduser()
⋮----
def _frames(seconds: float, profile: KdenliveProfile) -> int
⋮----
def _asset_frames(duration_sec: float, profile: KdenliveProfile) -> int
⋮----
def _unique_id(raw: str, used: set[str]) -> str
⋮----
candidate = raw
index = 2
⋮----
candidate = f"{raw}_{index}"
⋮----
def _segment_id(asset_id: str, index: int, total: int) -> str
⋮----
def _prepare_job_copy(job_path: Path, output_dir: Path) -> Path
⋮----
job = read_json_model(job_path, JobState)
update: dict[str, str] = {}
⋮----
value = getattr(job, field)
⋮----
copied = job.model_copy(update=update)
target = output_dir / job_path.name
⋮----
raw = (
⋮----
path = _resolve_path(job_path.parent, raw)
⋮----
def _load_base_timeline(job: JobState, job_path: Path) -> BaseTimeline
⋮----
source = _resolve_path(
⋮----
base = base_timeline_from_video(video_path)
base_path = output_dir / "base_timeline.json"
⋮----
job = JobState(
job_path = output_dir / "job_state.json"
⋮----
def _project_stem(job: JobState, project_name: str) -> str
⋮----
name = project_name
⋮----
name = name[: -len(".kdenlive")]
⋮----
def _resolve_local(placement_path: str, output: Path) -> Path
⋮----
local = Path(placement_path).expanduser()
⋮----
local = output / local
⋮----
# The bed is normalized to the dialogue target; placement gains
# live exclusively in the volume keyframes (absolute dB), so the
# XML envelope reads base_gain_db/duck_gain_db directly.
⋮----
merged: dict[str, dict[str, Any]] = {}
⋮----
catalog_path = Path(base) / "audio_catalog.json"
⋮----
payload = json.loads(
⋮----
entry = catalog.get(candidate_id)
⋮----
target = str(_resolve_local(local_path, output).resolve())
⋮----
raw = str(entry.get("local_path") or "")
⋮----
candidate = Path(raw)
⋮----
candidate = output / candidate
⋮----
update: dict[str, Any] = {}
⋮----
value = entry.get(field)
⋮----
entry_license = str(entry.get("license") or "")
⋮----
entry = _catalog_entry_for(
⋮----
"""Auto-fill empty music asset_id (candidate, stem, or music_XX)."""
⋮----
raw = placement.candidate_id or (
sanitized = re.sub(r"[^A-Za-z0-9_-]", "-", raw).strip("-_")[:64]
derived = sanitized or f"music_{index + 1:02d}"
⋮----
"""Apply dialogue gain, ducked music and SFX to a Kdenlive envelope."""
_apply_started = time.perf_counter()
⋮----
parsed_music = [
⋮----
parsed_sfx = [
_pre_profile = (
_voice_only = (
⋮----
output = Path(output_dir)
⋮----
transcript: EditedTranscript
original_job_dir: Path | None = None
⋮----
original_job_dir = Path(job_state_path).expanduser().parent
job_path = _prepare_job_copy(Path(job_state_path), output)
⋮----
transcript = _load_transcript(
⋮----
video = Path(str(video_path)).expanduser().resolve()
⋮----
channel_profile = resolve_job_profile(job)
⋮----
voice_polish = channel_profile.voice_polish
⋮----
ducking_mode = channel_profile.ducking_mode
_voice_only_profile = (
audio_envelope = load_audio_envelope(job)
catalog_bases = [output, job_path.parent]
⋮----
catalog = _load_audio_catalogs(catalog_bases)
⋮----
resolved_music = [
resolved_sfx = [
base = _load_base_timeline(job, job_path)
profile = base.profile
edited_duration = float(transcript.edited_duration_sec)
⋮----
edited_duration = float(base.edited_duration_sec)
⋮----
measured_lufs: float | None = None
true_peak_dbtp: float | None = None
⋮----
dialogue_gain_db = float(dialogue_gain_db_override)
⋮----
info = measure_dialogue_gain_db(
dialogue_gain_db = float(info.get("dialogue_gain_db") or 0.0)
raw_measured = info.get("measured_lufs")
measured_lufs = (
raw_peak = info.get("true_peak_dbtp")
true_peak_dbtp = (
⋮----
dialogue_gain_db = 0.0
⋮----
use_normalized_wav = False
⋮----
use_normalized_wav = True
⋮----
projected = measured_lufs + dialogue_gain_db
⋮----
dialogue_mode_used = "normalized_wav"
⋮----
dialogue_mode_used = "track_gain"
⋮----
dialogue_mode_used = "off"
⋮----
speech_intervals = build_speech_intervals(
breath_points_sec: list[float] = []
⋮----
breath_points_sec = [0.0, max(0.0, edited_duration - 0.8)]
grid = 90.0
⋮----
_layout2_audio = int(getattr(job, "layout_version", 1) or 1) >= 2
_layout_audio = (
assets_dir = (
⋮----
dialogue_wav_path_str = ""
⋮----
dialogue_dest = assets_dir / "dialogue_a1_norm.wav"
built = build_normalized_dialogue_wav(
dialogue_wav_path_str = str(dialogue_dest.resolve())
raw_measured = built.get("measured_lufs")
⋮----
measured_lufs = float(raw_measured)
raw_peak = built.get("true_peak_dbtp")
⋮----
true_peak_dbtp = float(raw_peak)
⋮----
effective_lufs = measured_lufs
⋮----
effective_lufs = round(measured_lufs + dialogue_gain_db, 2)
⋮----
effective_lufs = None
⋮----
target_reached = True
⋮----
target_reached = (
warnings: list[str] = []
⋮----
entries: list[AssetEntry] = []
review_items: list[ReviewItem] = []
used_ids: set[str] = set()
⋮----
playlist_spans: dict[int, list[tuple[int, float, float, float, float]]] = {}
⋮----
_durations = [
_total_start = min(
_total_end = max(
_total_end = min(_total_end, edited_duration)
⋮----
uid = _unique_id(placement.asset_id, used_ids)
⋮----
start_sec = float(placement.start_sec)
end_sec = (
end_sec = min(end_sec, edited_duration)
⋮----
raw_segments = playlist_spans[music_index]
segments = [
⋮----
segments = build_looped_music_segments(
⋮----
is_first = index == 0
is_last = index == len(segments) - 1
fade_in_sec = placement.fade_in_sec if is_first else seg_fade_in
fade_out_sec = (
keyframes = build_ducking_keyframes(
⋮----
sfx_uids = [
sfx_jobs: dict[tuple[str, float], tuple[Path, Path]] = {}
sfx_keys: list[tuple[str, float]] = []
⋮----
key = (
⋮----
sfx_cancel = threading.Event()
⋮----
max_duration = float(_key[1])
⋮----
trim_start = 0.0
⋮----
trim_start = max(0.0, leading_silence - 0.015)
source_duration = float(_probe.duration_sec)
⋮----
# Long SFX fallback: extract the peak-centered window
# (peak - 0.35s .. +max_duration) with short fades.
peak_sec = trim_start + float(peak_offset)
win_start = max(0.0, peak_sec - 0.35)
win_end = min(
fade_out_start = max(win_start, win_end - 0.06)
trimmed = dest_path.with_name(
⋮----
sfx_prepared: dict[tuple[str, float], tuple[Path, Any, float, float]] = {}
⋮----
sfx_errors: dict[tuple[str, float], BaseException] = {}
⋮----
futures = {
⋮----
job_key = futures[fut]
⋮----
except BaseException as exc:  # noqa: BLE001
⋮----
first_key = next(
⋮----
timeline_at = float(placement.at_sec)
⋮----
timeline_at = max(
room = edited_duration - timeline_at
duration_sec = max(
end_sec = timeline_at + duration_sec
⋮----
source_stem = Path(job.source_video).stem
stage_path: Path | None = None
⋮----
stem = _project_stem(job, project_name)
kdenlive_path = output / f"{stem}.kdenlive"
⋮----
kdenlive_path = canonical_final_kdenlive_path(
stage_path = stage_kdenlive_path(output, source_stem, "audio")
manifest = StageManifest(
manifest_path = (
⋮----
review_path: Path | None = None
⋮----
review_path = build_review_html(
approved_count = sum(
⋮----
except Exception as exc:  # noqa: BLE001 - reported in warnings
⋮----
raw = (job.manifests or {}).get(stage)
⋮----
manifest_path = _resolve_path(job_path.parent, raw)
⋮----
"""Re-run audio apply from the stored ``replay_spec``.

    SFX placements are remapped onto fresh ``suggest_audio_cues``
    anchors computed from the *current* broll/motion manifests
    (same downloaded files, same category preferred, ``max_sfx``
    respected); music and voice parameters are replayed as-is.
    Raises ``ValueError("audio_replay_spec_missing")`` fail-closed
    when the audio manifest carries no spec.
    """
job_path = Path(job_state_path).expanduser().resolve()
⋮----
manifest = _load_stage_manifest(job, job_path, "audio")
spec = (manifest.meta or {}).get("replay_spec") if manifest else None
⋮----
spec = dict(spec)
output_dir = Path(str(spec.pop("output_dir", job_path.parent)))
music_spec = spec.pop("music", [])
sfx_spec = spec.pop("sfx", [])
max_sfx = int(spec.pop("max_sfx", len(sfx_spec)) or 0)
spec_sfx = [
replay_sfx: list[SfxPlacement] = spec_sfx
⋮----
transcript = _load_transcript(job, job_path, None)
cues = suggest_audio_cues(
fresh = [cue for cue in cues if cue.kind == "sfx"]
⋮----
unused = list(spec_sfx)
remapped: list[SfxPlacement] = []
⋮----
pick = next(
⋮----
replay_sfx = remapped
⋮----
"""Render an audio .kdenlive to MP4 explicitly through melt."""
project = Path(kdenlive_path)
output = (
````

## File: vf-audio/AGENTS.md
````markdown
# vf-audio v1.16.0 — Áudio free Kdenlive-first

Você opera o `vf-audio` via MCP. O padrão é **modo `2b`**: trabalhe sobre
`job_state.json` + `edited_transcript.json` e **não gere MP4**.

## Pergunta única no início

Confirme: pasta do projeto (`job_state.json`) ou vídeo avulso, se quer cama
musical e/ou SFX, pasta local curada (se houver) e se aceita crédito
(`allow_attribution`) em faixas CC-BY.

## Fluxo obrigatório

1. `audio_health`: confira FFmpeg/ffprobe, `melt_ok`, NVENC e provedores.
2. `audio_suggest_cues`: 1 cama musical + SFX básicos sutis (`whoosh`,
   `click`, `pop`, `hit`) só em mudanças reais na tela (B-roll →
   `whoosh`, gráfico/card/tabela → `click`, callout/bullet/quote →
   `pop`, KPI → `hit`); com manifestos visuais, zero cue em midpoint.
3. `audio_search`: busque música/SFX free em cascata e baixe só o validado.
   - `FREESOUND_API_KEY`/`JAMENDO_CLIENT_ID`/`COVERR_API_KEY` são opcionais;
   - sem chaves, usa `openverse`/`wikimedia` (keyless) e `local_audio_dir`;
   - zero síntese procedural; se nada for válido, retorne `warnings`.
   - licença: sem atribuição só `CC0`/`PDM`/`Public Domain`/`local_curated`;
     `CC-BY` exige `allow_attribution=True`; `NC`/`ND` são rejeitadas;
   - música: `allow_vocals=False` (default) rejeita faixas com voz/letra.
   - SFX/música aprovados: `source_mode="auto"` usa **só** os arquivos de `~/.vf-studio/approved/{sfx,music}` se existirem (zero HTTP); vazia ⇒ online com resgate por trim de pico (≤12 s; compilações seguem bloqueadas); `min_duration_sec=None` resolve 60 s/0 s; `shared_cache_dir` compartilha cache de buscas e downloads;
   - resultados persistem `audio_catalog.json` (`candidate_id` reutilizável no apply).
4. `audio_apply` (respeita `music_enabled`/`sfx_enabled` do perfil: `False` = só voz tratada): envie `music`/`sfx` aprovados por `local_path` ou `candidate_id`
   do catálogo (ou só `normalize_dialogue`); `MusicPlacement.asset_id` é
   opcional (deriva de `candidate_id`/stem/`music_XX`).
   - A1: ganho de diálogo para `-16 LUFS` (com teto de true peak);
     confira `true_peak_dbtp`/`effective_lufs`/`target_reached`;
     `voice_polish` (`clean`/`broadcast`) limpa a voz antes do loudnorm;
   - A2: música em loop preparada em WAV 48 kHz, normalizada e com
     ducking (`base_gain_db`/`duck_gain_db`, rampas suaves sob a fala);
     `music_tracks` alterna trilhas com crossfade e
     `ducking_mode="tight_adaptive"` faz a cama respirar nos cortes
     (sem pumping unificado (envelope ou sentenças): só sobe à base após pausa ≥ 0,90 s e nunca nos últimos 0,50 s; breaths com
     envelope suave de 1,1 s);
   - A3: SFX com schema `at_sec`/`max_duration_sec`/`category`/`gain_db`
     sutil (`-20` a `-14 dB`; aliases `start_sec`/`duration_sec` aceitos);
     `align_peak` apara o silêncio inicial e alinha o pico ao corte.
5. Confira `kdenlive_path`, `manifest_path`, `review_html_path`,
   `job_state_path`, `music_count`, `sfx_count` e `dialogue_gain_db` (`vf-audio replay <job_state>` recalcula SFX pelo `replay_spec`).
6. `audio_cleanup_unused` (opcional): remove downloads não usados do
   `audio_pool/` após o apply (exige `manifests/audio.json`).
7. Só gere MP4 se o usuário pedir: `audio_render` (`preview`/`final`).

## Regras

- **Nunca** chame `audio_render` no fluxo normal; `2b` não cria `.mp4`.
- `audio_apply` valida `100%` dos `local_path` antes de gravar e preserva
  `cut`/`captions`/`broll`/outros manifestos no `job_state.json`.
- `review_audio.html` lista contexto, licença e provedor; `approved=False`
  aparece na revisão mas não entra no `.kdenlive`.
- preserve créditos de faixas com atribuição no relatório final.
- Preserve `opencode.json` local; nunca altere o config global nem grave
  chaves de API em texto ou logs.
- Em erro, use `error_code`/`fix_hint`; não apague artefatos.
- Ao terminar, mostre paths gerados, contagens, ganho aplicado e licenças.
````

## File: vf-broll/src/vf_broll/mcp_server.py
````python
"""FastMCP server for free B-roll search and Kdenlive projects."""
⋮----
mcp = FastMCP("vf-broll", version=__version__)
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
def _approved_media_health() -> dict[str, Any]
⋮----
directory = resolve_approved_dir("broll")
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
provider_status = providers_status()
video_keyed = [
image_keyed = [
video_degraded = not video_keyed
capability_summary = {
⋮----
def run_self_check() -> dict[str, Any]
⋮----
"""Return the health payload used by installers and setup_local."""
⋮----
job_path = Path(job_state_path).expanduser()
job = read_json_model(job_path, JobState)
raw = transcript_path or job.edited_transcript_path
⋮----
path = Path(raw).expanduser()
⋮----
path = job_path.parent / path
⋮----
video = Path(video_path).expanduser().resolve()
⋮----
@tool_guard
def broll_health_impl(work_dir: str = "") -> dict[str, Any]
⋮----
"""Report FFmpeg, melt, NVENC, providers and package versions."""
⋮----
@mcp.tool
def broll_health(work_dir: str = "") -> dict[str, Any]
⋮----
"""Suggest B-roll slots from the edited transcript."""
transcript = _load_transcript(
profile = resolve_job_profile(job_state_path or None)
effective_min = (
effective_max = (
scene_map = None
occupancy = None
job: JobState | None = None
⋮----
job = read_json_model(
except Exception:  # noqa: BLE001 - transcript load already raised
job = None
⋮----
scene_map = load_scene_map(job)
⋮----
occupancy = load_timeline_occupancy(
except Exception:  # noqa: BLE001 - occupancy is best-effort
⋮----
_slot_warnings: list[str] = []
slots = suggest_broll_slots(
warnings: list[str] = list(_slot_warnings)
⋮----
"""Locate a word/phrase in the job transcript exactly."""
transcript = load_job_transcript(job_state_path)
⋮----
matches = locate_phrase(
⋮----
"""Search free providers in cascade and download valid media."""
effective_approved = approved_dir
⋮----
effective_approved = resolve_job_profile(
⋮----
"""Search several queries in batch sharing one HTTP client.

    ``queries`` aceita strings ou dicts
    ``{"query": str, "kind": "any"|"video"|"image",
    "limit": int, "orientation": str}``; circuit-breaker 429 por
    provedor e warnings do lote deduplicados (máx. 25).
    """
⋮----
_warnings_log = Path(output_dir) / "cache" / "broll_warnings.json"
⋮----
"""Search several queries in batch sharing one HTTP client."""
⋮----
"""Apply approved B-roll placements to a cumulative Kdenlive project."""
result = apply_broll_project(
⋮----
"""Reapply review overrides, recompile, validate and dashboard."""
⋮----
"""Render a B-roll .kdenlive to MP4 explicitly via melt."""
result = render_broll_kdenlive(
⋮----
@tool_guard
def broll_cleanup_unused_impl(output_dir: str) -> dict[str, Any]
⋮----
"""Remove unreferenced downloads from ``broll_pool/``."""
⋮----
@mcp.tool
def broll_cleanup_unused(output_dir: str) -> dict[str, Any]
⋮----
def main(argv: list[str] | None = None) -> int
⋮----
parser = argparse.ArgumentParser(prog="vf-broll-mcp")
⋮----
args = parser.parse_args(argv)
⋮----
payload = run_self_check()
````

## File: vf-broll/AGENTS.md
````markdown
# vf-broll v1.15.0 — B-roll free Kdenlive-first

Você opera o `vf-broll` via MCP. O padrão é **modo `2b`**: trabalhe sobre
`job_state.json` + `edited_transcript.json` e **não gere MP4**.

## Pergunta única no início

Confirme: pasta do projeto (`job_state.json`) ou vídeo avulso, tema/cena,
quantidade de inserções e se aceita o fallback keyless sem chaves de API.

## Fluxo obrigatório

1. `broll_health`: confira FFmpeg/ffprobe, `melt_ok`, NVENC e provedores.
2. `broll_suggest_slots`/`broll_locate_phrase`: slots do transcript com `spoken_context` (slots pulam gravações de tela do `scene_map`; perfil do canal herdado do `JobState.channel_profile`),
   `suggested_queries`, `anchor_word` (pré-roll `pre_roll_sec=0.15`),
   `covered_text` e pacing variável (`variable_pacing`, 2.5–5.5 s).
3. `broll_search`: busque mídia free em cascata e baixe só o que for validado.
   - `PEXELS_API_KEY`/`PIXABAY_API_KEY`/`UNSPLASH_ACCESS_KEY`/
     `COVERR_API_KEY` são opcionais (Unsplash fotos, Coverr vídeo;
     cache de busca de 24 h em `cache/search_cache.json`);
   - sem chaves, usa `openverse`/`wikimedia` (keyless) e `local_media_dir`;
   - busca com retry/backoff (429/5xx), queries em inglês e relevância
     por título; downloads vão para `broll_pool/` (nada solto na raiz);
     imagem menor que o canvas gera `broll_image_upscaled`;
   - nunca invente mídia procedural; se nada for válido, retorne `warnings`.
   - `broll_search_batch`: lote de queries com 1 cliente/catálogo (`limit=2` por slot), circuit-breaker 429 por provedor (3× abre) e warnings deduplicados (máx. 25, log completo em `cache/broll_warnings.json`); `shared_cache_dir` compartilha cache de busca **e** downloads (`<shared>/downloads/`, sem re-baixar a mesma mídia; ranking de imagens prefere ≥1920px) e `broll_health.capability_summary` avisa vídeo keyless degradado.
   - Mídia aprovada: `source_mode="auto"` (default) usa todos os aprovados de `~/.vf-studio/approved/broll` primeiro e só completa online o que faltar (zero HTTP se bastarem); `"approved_only"`/`"online_only"` forçam o lado; candidatos online com termos de violência/NSFW (`_UNSAFE_CONTENT_TERMS`) ou vídeo > 180 s nos metadados nunca são baixados; guias Kdenlive mostram `B-roll [provedor] "busca"`; queries genéricas de 1 palavra viram cenas visuais (`broll_generic_query_expanded`), candidatos online abaixo da relevância mínima caem (`broll_low_relevance_filtered`) e os modos `dense`/`full_cover` vêm de `broll_coverage_mode` do perfil (`full_cover`: blocos contíguos gap 0 até o fim do vídeo com `transition="cut"`; `sparse`/`dense` fora das janelas `v1_camera_fx`).
4. `broll_apply`: envie os `items` aprovados por `local_path` ou
   `candidate_id` puro (ou `anchor_phrase`+`duration_sec` resolvidos via `locate_phrase`; créditos do catálogo `broll_catalog.json`), janelas aprovadas sem sobreposição em V2 (apara/empurra/descarta), com `start_sec`,
   `end_sec`, `kind`, `motion` (10 movimentos: `zoom_in`, `zoom_out`,
   `pan_left`, `pan_right`, `tilt_up`, `tilt_down`, `diagonal_kb`,
   `slide_in_right`, `slide_in_bottom` ou `static`), `transition` (`auto`/`fade`/`cut`) e fades **dentro de cada item**. Mídia que
   não preenche o frame usa `fit_mode` (`cover`, `blur_bg` com fundo
   desfocado ou `custom_bg` com `background_image_path`); imagens usam
   Ken Burns no `qtblend` e vídeos são pré-cortados em `.mkv` (limites
   40 MB/180 s na busca; `slide_in_*` sem fade duplo). Após revisar,
   reaplique com `broll_apply_review` (1 passo; recalcula áudio/legendas via `refresh_downstream=True`) ou `overrides_path`.
5. Confira `kdenlive_path`, `manifest_path`, `review_html_path`,
   `job_state_path`, `placement_count` e `approved_count`.
6. Só gere MP4 se o usuário pedir: `broll_render` (`preview`/`final`).

## Regras

- **Nunca** chame `broll_render` no fluxo normal; `2b` não cria `.mp4`.
- `broll_apply` valida `100%` dos `local_path` antes de gravar e preserva
  `cut`/`captions`/outros manifestos no `job_state.json`.
- `review.html` lista contexto/licença/provedor, destaca a `anchor_word` e
  as palavras cobertas e troca a mídia por alternativas no card;
  `approved=False` aparece na revisão mas não entra no `.kdenlive`.
- Imagem: quadrado/padrão deve cobrir o canvas; use `zoom_factor` 1.06–1.18.
- Vídeo B-roll: `source_in_sec` é clampado; vídeo inteiro < 0,2 s falha com
  `broll_video_too_short`.
- `broll_cleanup_unused` remove downloads do `broll_pool/` não
  referenciados pelo manifesto (exige `broll_apply` prévio).
- Preserve `opencode.json` local; nunca altere o config global nem grave
  chaves de API em texto.
- Em erro, use `error_code`/`fix_hint`; não apague artefatos.
- Ao terminar, mostre paths gerados, slots, licenças, provedores e se o
  render foi opt-in.
````

## File: vf-captions/AGENTS.md
````markdown
# vf-captions v1.15.0 — Legendas karaoke Kdenlive-first

Você opera o `vf-captions` via MCP. O padrão é **modo `2b`**: trabalhe sobre
`job_state.json` + `edited_transcript.json` e **não gere MP4**.

## Pergunta única no início

Confirme: pasta do projeto (`job_state.json`) ou vídeo avulso; modo de legenda
(`full`, `first_30s`, `smart` ou `ranges`); orientação 16:9/9:16; preset ou
`auto`; `active_word` (padrão) ou `karaoke_fill`.

## Fluxo obrigatório

1. `captions_health`: confira FFmpeg/ffprobe, `melt_ok`, fontes e ASR.
2. `captions_presets`: 5 estilos elegantes (`editorial_gold`, `opus_punch`,
   `cyber_neon`, `cinema_pill`, `mono_terminal`). `auto` = `editorial_gold`
   16:9 e `opus_punch` 9:16; legados `yt_*`/`short_*` via
   `include_legacy=True`.
3. `captions_suggest_smart` (somente leitura): peça momentos-chave antes de
   gerar; retorna `moments`, `suggested_ranges`, `hook_count` e cobertura.
4. `captions_generate`:
   - modo `2b`: `job_state_path`; avulso: `video_path` (+ `transcript_path`);
   - `caption_mode="full"|"first_30s"|"smart"|"ranges"` (vazio infere);
   - `smart_*` ajusta gancho/corpo (`smart_max_moments=0` auto-escala);
     `ranges` seletivos com `range_presets` por trecho;
   - `style_rotation` alterna os 5 estilos nos momentos do corpo
     (gancho preserva o preset); animação pop/quique via preset;
   - `theme`/`theme_path` (BrandTheme) recolorem a palavra ativa e
     priorizam a fonte do tema; `channel_profile` (`bernardes_ai`/
     `canal_principal`) preenche tema/preset quando vazios; vazio = padrão;
   - anticolisão reversa: gráficos `screen_zone="bottom"` no manifesto
     de motion sobem as legendas sobrepostas para `\an8` (`collision_shifts`);
   - zero piscar: eventos contíguos em centissegundos (bridge ≤0,40 s
     sem `\fad` nas emendas; densidade `smart_captions_per_min` do perfil);
   - `text_corrections` corrige erros ASR; `aligned_words.json` do
     `vf-cut` é reusado antes do CTC (`reused_cut_alignments`,
     `reuse_reason`); Shorts (`short_XX`) atualizam in-place.
   - `tail_linger_sec`/`min_last_word_sec`/`timing_offset_ms` controlam sync;
   - `selection_diff` explica remoções `collision_v2`/`collision_v3` do
     `smart`; reuso CTC é em sentenças (`reused_cut_words_count` em palavras);
   - `caption_size` (`pequena`/`media`/`grande`), `caption_position`
     (`bottom`/`lower_third`/`center`) e `size_rotation` por momento;
     `vf-captions replay <job_state>` recalcula via `replay_spec`.
   - `align_words="off"|"auto"|"ctc"` (CTC exige `vf-captions[align]`);
   - `preset`, `max_words_per_line`, `max_lines` e `uppercase` opcionais.
5. Confira `kdenlive_path`, `ass_path`, `srt_path`, `caption_mode`,
   `selected_moments`, `alignment_applied`, `chunk_count` e `dialogue_count`.
6. Só gere MP4 se o usuário pedir: `captions_render` (`preview`/`final`).

## Regras

- **Nunca** chame `captions_render` no fluxo normal; `2b` não cria `.mp4`.
- `full` cobre toda a fala; `first_30s` corta após 30 s (+ grace de frase);
  `smart` prioriza ganchos dos primeiros 30 s e respeita gap/cobertura.
- Preserve `opencode.json` local; nunca altere o config global.
- `captions_generate` atualiza `job_state.json` adicionando `captions` sem
  remover `cut`/`broll`/outros manifestos.
- Em erro, use `error_code`/`fix_hint`; não apague artefatos.
- Ao terminar, mostre paths, preset, modo, ranges, chunks e diálogos.
````

## File: vf-cut/src/vf_cut/mcp_server.py
````python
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
hit = any(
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
candidate = Path(str(raw)) if raw else None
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
def ensure_kdenlive_project() -> Path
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
shared_cache = _publish_shared_base(work, plan, bridge)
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
````

## File: vf-motion/src/vf_motion/pipeline.py
````python
"""Kdenlive-first motion pipeline: graphics, 2.5D and text-behind."""
⋮----
_IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp"}
_VIDEO_EXTENSIONS = {".mp4", ".webm", ".mov", ".m4v"}
⋮----
def _clean_source_url(value: str) -> str
⋮----
def _resolve_path(base: Path, raw: str) -> Path
⋮----
path = Path(raw).expanduser()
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
def _prepare_job_copy(job_path: Path, output_dir: Path) -> Path
⋮----
job = read_json_model(job_path, JobState)
update: dict[str, str] = {}
⋮----
value = getattr(job, field)
⋮----
copied = job.model_copy(update=update)
target = output_dir / job_path.name
⋮----
raw = (
⋮----
path = _resolve_path(job_path.parent, raw)
⋮----
def _load_base_timeline(job: JobState, job_path: Path) -> BaseTimeline
⋮----
source = _resolve_path(
⋮----
base = base_timeline_from_video(video_path)
base_path = output_dir / "base_timeline.json"
⋮----
job = JobState(
job_path = output_dir / "job_state.json"
⋮----
def _project_stem(job: JobState, project_name: str) -> str
⋮----
name = project_name
⋮----
name = name[: -len(".kdenlive")]
⋮----
def _resolve_local(raw: str, output: Path) -> Path
⋮----
local = Path(raw).expanduser()
⋮----
local = output / local
⋮----
def _image_size(path: Path) -> tuple[int, int]
⋮----
spec = MotionGraphicSpec(
⋮----
template=template,  # type: ignore[arg-type]
⋮----
html_content = render_template(
⋮----
def _effective_screen_zone(placement: MotionPlacement) -> str
⋮----
"""Active caption windows from captions_plan.json (best-effort)."""
candidates = [
⋮----
payload = json.loads(
⋮----
windows: list[tuple[float, float]] = []
⋮----
items = payload.get(key)
⋮----
start = float(item.get("start_sec") or 0.0)
end = float(item.get("end_sec") or 0.0)
⋮----
"""Soft 0.25 s fade-in/out opacity ramp for polished clips."""
fps = profile.fps_num / max(1, profile.fps_den)
total = max(1, int(duration_frames))
fade = min(
⋮----
def kf(offset: int, opacity: float) -> dict[str, Any]
⋮----
by_offset: dict[int, dict[str, Any]] = {}
⋮----
"""Rounded-corner framed card with soft shadow on transparency."""
⋮----
rgba = image.convert("RGBA")
⋮----
radius = max(8, int(min(width, height) * 0.04))
mask = Image.new("L", (width, height), 0)
draw = ImageDraw.Draw(mask)
⋮----
rounded = Image.new("RGBA", (width, height), (0, 0, 0, 0))
⋮----
accent = (
border_w = max(3, int(min(width, height) * 0.008))
border_draw = ImageDraw.Draw(rounded)
⋮----
pad = max(12, int(min(width, height) * 0.03))
shadow_alpha = mask.point(lambda value: int(value * 0.45))
shadow = Image.new("RGBA", (width, height), (0, 0, 0, 0))
⋮----
shadow = shadow.filter(ImageFilter.GaussianBlur(8))
canvas = Image.new(
⋮----
"""Short SHA-256 digest of everything determining the render."""
theme = load_brand_theme(
payload = {
raw = json.dumps(
⋮----
dest = assets_dir / f"{uid}.webm"
hash_path = assets_dir / f".{uid}.hash"
⋮----
"""Independent HTML renders (graphic + text_behind signs)."""
jobs: list[dict[str, Any]] = []
⋮----
window = float(placement.end_sec - placement.start_sec)
⋮----
frames = probe.total_frames or max(
⋮----
src_ar = source_width / source_height
canvas_ar = profile.width / profile.height
⋮----
target_size = (int(profile.width), int(profile.height))
⋮----
temporary = dest.with_name(f"{dest.stem}.tmp.{uuid4().hex}.png")
⋮----
rgb = ImageOps.exif_transpose(image).convert("RGB")
background = ImageOps.fit(
background = background.filter(ImageFilter.GaussianBlur(24))
background = ImageEnhance.Brightness(background).enhance(0.65)
foreground = ImageOps.contain(
canvas = background.copy()
offset = (
⋮----
temporary = dest.with_name(f"{dest.stem}.tmp.{uuid4().hex}{dest.suffix}")
width = int(profile.width)
height = int(profile.height)
graph = (
args: list[str] = [find_ffmpeg(), "-y"]
⋮----
"""Index ``broll_catalog.json`` entries by resolved local path."""
by_path: dict[str, dict[str, Any]] = {}
loaded_any = False
seen: set[str] = set()
⋮----
base_path = Path(base)
⋮----
catalog_path = base_path / "broll_catalog.json"
⋮----
loaded_any = True
⋮----
local = str(entry.get("local_path") or "")
⋮----
local_path = Path(local).expanduser()
⋮----
local_path = base_path / local_path
⋮----
_ASSET_ID_PREFIXES: dict[str, str] = {
_V3_KINDS = {"graphic", "perspective_25d", "web_scroll", "text_behind"}
⋮----
_OVERLAY_KINDS = {"graphic", "perspective_25d", "text_behind"}
⋮----
"""Guarantee zero overlap (+0.30 s gap) between motion overlays.

    Approved graphic/perspective/text_behind placements are
    processed in applied-start order: on collision the previous
    end is trimmed when its readable minimum still fits,
    otherwise the current start shifts past it (dropped when
    nothing fits before the video end).
    """
warnings: list[str] = []
dropped: list[int] = []
approved_overlays = sorted(
kept: list[tuple[int, MotionPlacement]] = []
⋮----
trimmed_end = float(placement.start_sec) - 0.30
⋮----
min_required = compute_min_readable_duration(
⋮----
min_required = 1.0
⋮----
update: dict[str, Any] = {
⋮----
shifted_start = float(prev.end_sec) + 0.30
⋮----
new_end = min(float(placement.end_sec), float(edited_duration))
⋮----
paired: list[tuple[int, MotionPlacement]] = []
kept_by_index = dict(kept)
⋮----
"""Derive ids, align ``anchor_text`` and enforce reading time."""
⋮----
counters: dict[str, int] = {}
staged: list[MotionPlacement] = []
⋮----
update: dict[str, Any] = {}
⋮----
prefix = _ASSET_ID_PREFIXES.get(placement.kind, "m")
⋮----
matches = locate_phrase(
⋮----
aligned = float(matches[0].start_sec)
duration = float(
⋮----
duration = float(placement.duration_sec or 0.0)
⋮----
duration = compute_min_readable_duration(
⋮----
duration = 3.5
new_end = min(edited_duration, aligned + duration)
⋮----
start_for_side = float(
segment = _scene_segment_at(scene_map, start_for_side)
⋮----
side = "right"
⋮----
side = "left"
⋮----
side = ""
⋮----
params = dict(placement.params or {})
⋮----
v3_starts = sorted(
normalized: list[MotionPlacement] = []
⋮----
minimum = compute_min_readable_duration(
current = float(placement.end_sec - placement.start_sec)
⋮----
limit = float(edited_duration)
following = [
⋮----
limit = min(limit, following[0] - 0.15)
new_end = min(
⋮----
new_duration = new_end - float(placement.start_sec)
ext: dict[str, Any] = {
⋮----
placement = placement.model_copy(update=ext)
⋮----
def _motion_result_path(output: Path) -> Path
⋮----
"""Result JSON path honoring the clean ``_dados/`` layout."""
state_candidate = (
legacy_candidate = Path(output) / "motion_apply_result.json"
⋮----
"""Apply motion graphics to a cumulative Kdenlive envelope."""
⋮----
parsed = [
⋮----
output = Path(output_dir)
resolved: list[tuple[MotionPlacement, Path | None]] = []
⋮----
local: Path | None = None
⋮----
local = _resolve_local(placement.local_path, output)
⋮----
_job_id = start_motion_apply_job(
⋮----
transcript: EditedTranscript
⋮----
job_path = _prepare_job_copy(Path(job_state_path), output)
⋮----
transcript = _load_transcript(
source_video = _resolve_path(job_path.parent, job.source_video)
⋮----
video = Path(str(video_path)).expanduser().resolve()
⋮----
source_video = video
_ = transcript
base = _load_base_timeline(job, job_path)
profile = base.profile
edited_duration = float(base.edited_duration_sec)
⋮----
edited_duration = float(transcript.edited_duration_sec)
_profile = resolve_job_profile(job)
_scene_map = load_scene_map(job)
⋮----
before = len(parsed)
parsed = [item for item in parsed if item.kind != "graphic"]
⋮----
_planned_starts = [float(p.start_sec) for p in parsed]
⋮----
_dropped_placements = [
parsed = [placement for _idx, placement in _paired_overlays]
_planned_by_position = [
resolved = []
⋮----
local = None
⋮----
_layout2_motion = int(getattr(job, "layout_version", 1) or 1) >= 2
_layout_motion = (
assets_dir = (
⋮----
entries: list[AssetEntry] = []
review_items: list[ReviewItem] = []
used_ids: set[str] = set()
warnings: list[str] = [
camera_fx_items: list[dict[str, Any]] = []
⋮----
progress = TaskProgress(output, "motion_apply", len(parsed))
⋮----
uids = [
result_path = _motion_result_path(output)
items_status: list[dict[str, Any]] = []
⋮----
snapshot_lock = threading.Lock()
current_uid = ""
current_kind = ""
_apply_job_id = uuid4().hex
_apply_started = time.monotonic()
_batch_progress: dict[str, Any] = {"done": 0, "active": False}
⋮----
def _write_result_snapshot(status: str) -> None
⋮----
def _write_result_snapshot_locked(status: str) -> None
⋮----
completed = len(items_status) + (
total = len(parsed)
elapsed = max(0.0, time.monotonic() - _apply_started)
eta: float | None = None
⋮----
eta = elapsed / completed * (total - completed)
⋮----
eta = 0.0
⋮----
browser_session: MotionBrowserSession | None = None
shared_browser = None
⋮----
cancel_event = threading.Event()
rendered_probes: dict[int, Any] = {}
render_errors: dict[int, BaseException] = {}
⋮----
caption_windows = _caption_windows(job, job_path, output)
bottom_safe_by_index: dict[int, int] = {}
caption_collisions_avoided = 0
⋮----
webm_digests: dict[int, str] = {}
cached_indices: set[int] = set()
⋮----
_window = float(_placement.end_sec - _placement.start_sec)
_render_duration = (
_digest = _webm_cache_digest(
⋮----
html_jobs = _html_render_jobs(
⋮----
browser_session = MotionBrowserSession()
⋮----
shared_browser = browser_session.browser
batch_jobs: list[HtmlBatchRenderJob] = []
⋮----
_spec = MotionGraphicSpec(
_html = render_template(
⋮----
def _on_batch_event(event: dict[str, Any]) -> None
⋮----
current_uid = uids[int(event["asset_id"])]
⋮----
current_uid = str(event.get("asset_id") or "")
⋮----
current_kind = placement.kind
uid = uids[item_index]
current_uid = uid
item_has_alpha = False
duration = float(placement.end_sec - placement.start_sec)
⋮----
pre_rendered = local is not None
pre_rendered_alpha = False
⋮----
pre_rendered_alpha = True
⋮----
probe = probe_media(dest)
⋮----
render_duration = (
⋮----
probe = rendered_probes[item_index]
⋮----
probe = _render_graphic(
_digest = webm_digests.get(item_index)
⋮----
item_has_alpha = bool(
⋮----
corners = (
catalog_entry = catalog_by_path.get(str(local.resolve()))
eff_creator = placement.creator
eff_license = placement.license
eff_license_version = placement.license_version
eff_provider = placement.provider
eff_source_url = placement.source_url
⋮----
eff_creator = eff_creator or str(
⋮----
eff_license = str(
eff_license_version = eff_license_version or str(
⋮----
eff_provider = str(
eff_source_url = eff_source_url or str(
suffix = local.suffix.lower()
asset_path = local
blur_bg = False
⋮----
asset_path = _prepare_blur_bg_image(
⋮----
blur_bg = True
kind: Literal["image", "video"] = "image"
⋮----
_accent = load_brand_theme(
asset_path = _polish_perspective_image(
⋮----
meta: dict[str, Any] = {
review_kind: Literal["video", "image"] = "image"
item_has_alpha = bool(placement.polish)
⋮----
kind = "video"
review_kind = "video"
⋮----
probe = probe_media(local)
⋮----
source_in_frame = _frame_at(
⋮----
asset_path = _prepare_blur_bg_video(
probe = probe_media(asset_path)
source_in_frame = 0
⋮----
meta = {
⋮----
scroll_dest = assets_dir / f"{uid}.mp4"
scroll_probe = capture_web_scroll_mp4(
⋮----
effect = placement.effect or "zoom_in"
⋮----
duration_frames = max(
⋮----
else:  # text_behind
sign_dest = assets_dir / f"{uid}_sign.webm"
⋮----
sign_probe = rendered_probes[item_index]
⋮----
sign_probe = _render_graphic(
presenter_dest = assets_dir / f"{uid}_presenter.webm"
source_segments = map_edited_window_to_source(
⋮----
presenter_probe = None
fallback_band = ""
matte_error: Exception | None = None
matte_code = ""
effective_allow_download = bool(
⋮----
matte_error = FileNotFoundError(
matte_code = "matte_model_not_cached"
⋮----
presenter_probe = (
⋮----
matte_error = exc
⋮----
matte_code = "matte_timeout"
⋮----
matte_code = "matte_dependency_missing"
⋮----
_seg0 = source_segments[0]
_scene_seg = _scene_segment_at(
⋮----
_band_top = float(
_band_bottom = float(
⋮----
_band_center = (_band_top + _band_bottom) / 2.0
_sign_position = (
fallback_band = _sign_position
⋮----
_sign_position = "bottom"
fallback_band = "bottom_default"
⋮----
item_has_alpha = probe_webm_has_alpha(sign_dest)
⋮----
except BaseException as exc:  # noqa: BLE001 - persisted, re-raised
⋮----
source_stem = Path(job.source_video).stem
stage_path: Path | None = None
⋮----
stem = _project_stem(job, project_name)
kdenlive_path = output / f"{stem}.kdenlive"
⋮----
kdenlive_path = canonical_final_kdenlive_path(
stage_path = stage_kdenlive_path(output, source_stem, "motion")
manifest = StageManifest(
manifest_path = (
⋮----
except Exception as exc:  # noqa: BLE001 - reported in warnings
⋮----
review_path: Path | None = None
⋮----
review_path = build_review_html(
⋮----
result = MotionApplyResult(
⋮----
_ACTIVE_MOTION_JOBS: dict[str, dict[str, Any]] = {}
_ACTIVE_MOTION_LOCK = threading.Lock()
⋮----
def _motion_job_key(output_dir: Path) -> str
⋮----
"""Validate placements synchronously, then run apply on a thread.

    Returns the new ``job_id``. Raises ``ValueError`` with
    ``motion_job_already_running: <job_id>`` when a job is already
    active for the same output directory.
    """
⋮----
key = _motion_job_key(Path(output_dir))
job_id = uuid4().hex
⋮----
existing = _ACTIVE_MOTION_JOBS.get(key)
⋮----
def _run() -> None
⋮----
except BaseException:  # noqa: BLE001 - persisted to result file
⋮----
thread = threading.Thread(
⋮----
def _read_motion_result(output: Path) -> dict[str, Any] | None
⋮----
def get_motion_job_status(output_dir: Path) -> dict[str, Any]
⋮----
"""Live registry status, falling back to the result file."""
output = Path(output_dir).expanduser().resolve()
key = _motion_job_key(output)
⋮----
entry = _ACTIVE_MOTION_JOBS.get(key)
payload = _read_motion_result(output)
⋮----
status: dict[str, Any] = dict(payload or {})
⋮----
def cancel_motion_job(output_dir: Path) -> dict[str, Any]
⋮----
"""Signal cancellation and wait briefly for clean shutdown."""
⋮----
payload = _read_motion_result(output) or {
⋮----
"""Reapply motion placements from a review overrides file.

    The overrides file is a JSON list of full ``MotionPlacement``
    dicts (or ``{"items": [...]}``). After reaplication, audio and
    captions stages present in the job are marked stale and,
    when ``refresh_downstream`` is true, replayed through
    ``vf_core.refresh_downstream_stages`` (no sibling imports).
    """
⋮----
items = payload.get("items") if isinstance(payload, dict) else payload
⋮----
result = apply_motion_project(
downstream_refresh: dict[str, Any] | None = None
result_job_path = Path(result.job_state_path)
⋮----
updated_job = read_json_model(result_job_path, JobState)
except Exception:  # noqa: BLE001 - stale marking is best-effort
updated_job = None
⋮----
newly_stale = [
merged_stale = list(
⋮----
downstream_refresh = refresh_downstream_stages(result_job_path)
⋮----
"""Render a motion .kdenlive to MP4 explicitly through melt."""
project = Path(kdenlive_path)
output = (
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
"""Per-stage intermediate path: ``<output_dir>/stages/<stem>_<stage>.kdenlive``."""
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
transform_keyframes = _transform_keyframes(meta)
⋮----
# Anti-double-crop: a clip already reframed by
# avfilter.crop never also gets an oversized qtblend
# (camera_fx zooms at canvas size stay allowed).
transform_keyframes = [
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
"""Close ``<= 0.25 s`` gaps between consecutive V2 B-rolls.

    With ``hide_v1`` there is no presenter underneath, so any
    gap renders as a black flash; extending the previous clip
    (bounded by its available source) and shifting the next
    clip earlier keeps V2 frame-contiguous (zero ``<blank>``).
    """
⋮----
fps = profile.fps_num / max(1, profile.fps_den)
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
video_entries = _strip_glued_v2_fades(video_entries)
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
v1_index = next(
⋮----
spec = KdenliveProjectSpec(
````

## File: vf-audio/src/vf_audio/__init__.py
````python
"""Free music/SFX search, dialogue gain and ducking for VF Studio."""
⋮----
__version__ = "1.16.0"
````

## File: vf-broll/src/vf_broll/__init__.py
````python
"""Free B-roll search and Ken Burns Kdenlive projects."""
⋮----
__version__ = "1.15.0"
````

## File: vf-broll/src/vf_broll/pipeline.py
````python
"""Kdenlive-first B-roll pipeline with opt-in melt rendering."""
⋮----
def _clean_source_url(value: str) -> str
⋮----
def _resolve_path(base: Path, raw: str) -> Path
⋮----
path = Path(raw).expanduser()
⋮----
source = _resolve_path(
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
name = project_name
⋮----
name = name[: -len(".kdenlive")]
⋮----
def _unique_id(raw: str, used: set[str]) -> str
⋮----
candidate = raw
index = 2
⋮----
candidate = f"{raw}_{index}"
⋮----
def _even_dimension(value: float) -> int
⋮----
rounded = int(round(value))
⋮----
target_size = (
temporary = dest.with_name(
⋮----
fitted = ImageOps.fit(
⋮----
def _image_size(path: Path) -> tuple[int, int]
⋮----
def _save_png_atomic(image: Image.Image, dest: Path) -> Path
⋮----
rgb = ImageOps.exif_transpose(image).convert("RGB")
background = ImageOps.fit(rgb, target_size, method=Image.LANCZOS)
background = background.filter(ImageFilter.GaussianBlur(24))
background = ImageEnhance.Brightness(background).enhance(0.65)
foreground = ImageOps.contain(rgb, target_size, method=Image.LANCZOS)
canvas = background.convert("RGBA")
offset = (
⋮----
rgba = ImageOps.exif_transpose(image).convert("RGBA")
foreground = ImageOps.contain(
canvas = Image.new("RGBA", target_size, (0, 0, 0, 0))
⋮----
"""Cut one placement window, normalized to the exact canvas frame.

    The prepared ``.mkv`` already carries the cover crop (scale +
    center crop to canvas size), so envelope clips must never add a
    second ``avfilter.crop`` on top of it. The output duration is
    the exact slot duration (looped when the source window is short).
    """
⋮----
width = int(profile.width)
height = int(profile.height)
fps_value = max(
graph = (
available_sec = float(probe.duration_sec) - float(source_in_sec)
args: list[str] = [find_ffmpeg(), "-y"]
⋮----
fps_value = max(1, int(round(profile.fps_num / max(1, profile.fps_den))))
⋮----
args: list[str] = [
⋮----
"""``probe_media`` memoized by resolved path for one apply call."""
⋮----
key = str(Path(path).resolve())
⋮----
hit = cache.get(key)
⋮----
probed = probe_media(path)
⋮----
duration_frames = max(
fade_in_frames = (
fade_out_frames = _frame_at(
meta: dict[str, object] = {
⋮----
bg_entry: AssetEntry | None = None
⋮----
prepared = _prepare_blur_bg_image(
⋮----
bg_prepared = _prepare_cover_image(
bg_entry = _background_asset_entry(
prepared = _prepare_contain_rgba(
⋮----
prepared = _prepare_cover_image(
⋮----
asset_path = prepared
kind: Literal["image", "video"] = "image"
⋮----
probe = _probe_cached(local, probe_cache, probe_lock)
⋮----
clip_seconds = placement.end_sec - placement.start_sec
source_in_sec = min(
⋮----
prepared = _prepare_custom_fg_video(
⋮----
prepared = _prepare_blur_bg_video(
⋮----
prepared = _prepare_video_clip(
prepared_probe = _probe_cached(
⋮----
kind = "video"
entry = AssetEntry(
⋮----
"""Prepare one placement in isolation (safe for worker threads).

    Returns ``(entry, bg_entry, upscaled_warning)``; the caller
    consolidates results by original index so assets, review items
    and warnings keep the exact sequential order.
    """
⋮----
warning: str | None = None
⋮----
warning = (
fit_mode = _resolve_fit_mode(
bg_path = (
⋮----
resolved = _resolve_path(job_path.parent, job.edited_transcript_path)
⋮----
merged: dict[str, dict[str, Any]] = {}
⋮----
catalog_path = base / "broll_catalog.json"
⋮----
payload = json.loads(
⋮----
"""Merge catalog credits onto a placement (catalog wins).

    With a ``candidate_id`` present, non-empty catalog fields
    (creator/license/version/source_url/provider) replace stale or
    placeholder placement values so prepared assets never carry
    ``unknown`` credits for catalogued media. Unknown ids fail
    closed unless an explicit ``local_path`` is also given.
    """
⋮----
entry = catalog.get(placement.candidate_id)
⋮----
def _pick(field: str, current: str) -> str
⋮----
value = entry.get(field)
⋮----
"""Other catalog candidates from the same query/kind (max 4)."""
⋮----
own = catalog.get(placement.candidate_id) or {}
own_query = str(own.get("query") or "")
⋮----
alternatives: list[dict[str, Any]] = []
⋮----
items = payload.get("items") if isinstance(payload, dict) else payload
⋮----
by_asset = {placement.asset_id: placement for placement in placements}
⋮----
def slot_key(pair: tuple[int, object]) -> tuple[int, int]
⋮----
raw_slot = item.get("slot_index") if isinstance(item, dict) else None
slot = (
⋮----
result: list[BrollPlacement] = []
⋮----
base_placement = by_asset.get(str(item.get("asset_id") or ""))
⋮----
update: dict[str, Any] = {}
⋮----
update["start_sec"] = float(item["start_sec"])  # type: ignore[arg-type]
⋮----
update["end_sec"] = float(item["end_sec"])  # type: ignore[arg-type]
⋮----
mode = placement.fit_mode
⋮----
mode = default_fit_mode
⋮----
probed = _probe_cached(local, probe_cache, probe_lock)
⋮----
src_ar = src_w / src_h
canvas_ar = profile.width / profile.height
⋮----
raw = placement.background_image_path or default_background
⋮----
resolved = Path(raw).expanduser()
⋮----
resolved = output / resolved
⋮----
def cleanup_unused_broll_pool(output_dir: Path) -> dict[str, Any]
⋮----
"""Delete ``broll_pool/`` downloads not referenced by the manifest.

    Fails closed when ``manifests/broll.json`` is missing. The pool
    catalog JSON is never removed.
    """
output = Path(output_dir)
manifest_path = output / "manifests" / "broll.json"
⋮----
referenced_paths: set[str] = set()
referenced_names: set[str] = set()
assets = payload.get("assets") if isinstance(payload, dict) else None
⋮----
raw = str(asset.get("path") or "")
⋮----
pool_dir = output / "broll_pool"
removed: list[str] = []
⋮----
"""Guarantee strict non-overlap of approved placements in V2.

    Approved placements are processed in start order: when the next
    starts before ``prev.end + 0.10``, the previous end is trimmed if
    it keeps >= 1.8 s; otherwise the next start is pushed to
    ``prev.end + 0.10`` if it keeps >= 1.5 s, else it is dropped with
    a ``broll_overlap_dropped`` warning. Unapproved placements keep
    their windows (review-only). Output is chronological.
    """
warnings: list[str] = []
approved = sorted(
kept_approved: list[BrollPlacement] = []
⋮----
previous = kept_approved[-1]
⋮----
trimmed_end = float(placement.start_sec) - 0.10
⋮----
pushed_start = float(previous.end_sec) + 0.10
⋮----
# Unapproved placements keep their windows; output chronological.
normalized = [
⋮----
"""Resolve ``anchor_phrase`` placements via ``locate_phrase``."""
resolved: list[BrollPlacement] = []
⋮----
matches = locate_phrase(
explicit_ok = placement.end_sec > placement.start_sec > 0
⋮----
match = matches[0]
sentence = next(
floor = (
start = max(floor, float(match.start_sec) - 0.15)
duration = float(placement.duration_sec or 3.2)
update: dict[str, Any] = {
⋮----
"""Close micro-gaps (< 0.5 s) for continuous full coverage."""
⋮----
ordered = sorted(placements, key=lambda item: item.start_sec)
closed: list[BrollPlacement] = []
⋮----
start = float(placement.start_sec)
end = float(placement.end_sec)
⋮----
start = 0.0
⋮----
next_start = float(ordered[index + 1].start_sec)
⋮----
end = next_start
⋮----
end = float(duration_sec)
⋮----
"""Compile B-roll placements into a cumulative Kdenlive project."""
_apply_started = time.perf_counter()
⋮----
parsed = [
⋮----
candidate_local = Path(placement.local_path).expanduser()
⋮----
candidate_local = output / candidate_local
⋮----
transcript: EditedTranscript | None
⋮----
job_path = _prepare_job_copy(Path(job_state_path), output)
⋮----
transcript = _load_transcript_for_broll(
⋮----
video = Path(str(video_path)).expanduser().resolve()
⋮----
channel_profile = resolve_job_profile(job)
⋮----
parsed = _resolve_anchor_phrases(parsed, transcript)
⋮----
parsed = _close_full_cover_gaps(
⋮----
parsed = _apply_review_overrides(parsed, Path(overrides_path))
⋮----
scene_map = load_scene_map(job)
⋮----
base = _load_base_timeline(job, job_path)
profile = base.profile
catalog = _load_broll_catalogs(output, job_path)
resolved: list[tuple[BrollPlacement, Path]] = []
⋮----
placement = _resolve_candidate(placement, catalog)
⋮----
raw_id = placement.candidate_id or (
sanitized = re.sub(
placement = placement.model_copy(
⋮----
_probe = BrollCandidate(
⋮----
provider=placement.provider,  # type: ignore[arg-type]
⋮----
local = Path(placement.local_path).expanduser()
⋮----
local = output / local
⋮----
fallback = (
⋮----
local = fallback
⋮----
_layout2 = int(getattr(job, "layout_version", 1) or 1) >= 2
_layout = ensure_project_layout(output) if _layout2 else None
prepared_dir = (
⋮----
assets: list[AssetEntry] = []
review_items: list[ReviewItem] = []
warnings: list[str] = list(_overlap_warnings)
_seen_sources: set[str] = set()
duplicate_sources: list[str] = []
⋮----
_dup = _key.split(":", 1)[1]
⋮----
used_ids: set[str] = set()
tasks: list[tuple[BrollPlacement, Path, str]] = [
progress = TaskProgress(output, "broll_apply", len(tasks))
⋮----
cancel_event = threading.Event()
prepared: dict[
⋮----
probe_cache: dict[str, Any] = {}
probe_lock = threading.Lock()
⋮----
errors: dict[int, BaseException] = {}
⋮----
futures = {
⋮----
task_index = futures[future]
⋮----
except BaseException as exc:  # noqa: BLE001 - re-raised below
⋮----
anchor_word = placement.anchor_word
anchor_word_sec = placement.anchor_word_sec
⋮----
picked = _pick_anchor_word(sentence)
⋮----
anchor_word = picked.word
anchor_word_sec = picked.edited_start_sec
⋮----
covered_text = placement.covered_text
⋮----
covered_text = " ".join(
alternatives = placement.alternatives or _catalog_alternatives(
⋮----
source_stem = Path(job.source_video).stem
stage_path: Path | None = None
⋮----
stem = _project_stem(job, project_name)
kdenlive_path = output / f"{stem}.kdenlive"
⋮----
kdenlive_path = canonical_final_kdenlive_path(
stage_path = stage_kdenlive_path(output, source_stem, "broll")
manifest = StageManifest(
manifest_path = (
⋮----
except Exception as exc:  # noqa: BLE001 - reported in warnings
⋮----
review_path: Path | None = None
⋮----
review_path = build_review_html(
⋮----
"""Rebuild placements from persisted broll manifest assets."""
fps = profile.fps_num / max(1, profile.fps_den)
by_local: dict[str, str] = {}
by_source: dict[str, str] = {}
⋮----
local = str(entry.get("local_path") or "")
⋮----
source_url = str(entry.get("source_url") or "")
⋮----
asset_ids = {asset.asset_id for asset in manifest.assets}
placements: list[BrollPlacement] = []
⋮----
meta = asset.meta or {}
motion = str(meta.get("motion") or "zoom_in")
⋮----
motion = "zoom_in"
transition = str(meta.get("transition") or "auto")
⋮----
transition = "auto"
candidate_id = (
⋮----
motion=motion,  # type: ignore[arg-type]
⋮----
transition=transition,  # type: ignore[arg-type]
⋮----
"""Reapply review overrides in one step (compile+validate+dash).

    Reads the persisted ``manifests/broll.json`` items, applies the
    ``review_overrides.json`` diff (candidate/local swap, approved,
    motion, window), re-runs the apply, validates the final project
    (refreshing ``CREDITS.md``) and regenerates the dashboard.
    """
_ = theme
_ = compile_kdenlive
job_path = Path(job_state_path).expanduser().resolve()
⋮----
raw_manifest = (job.manifests or {}).get("broll")
⋮----
manifest_path = _resolve_path(job_path.parent, raw_manifest)
⋮----
manifest = read_json_model(manifest_path, StageManifest)
⋮----
placements = _placements_from_manifest(
overridden = _apply_review_overrides(
result = apply_broll_project(
downstream_refresh: dict[str, Any] | None = None
result_job_path = Path(result.job_state_path)
⋮----
updated_job = read_json_model(result_job_path, JobState)
except Exception:  # noqa: BLE001 - stale marking is best-effort
updated_job = None
⋮----
newly_stale = [
merged_stale = list(
⋮----
downstream_refresh = refresh_downstream_stages(
validation = validate_final_project(
dashboard = build_project_dashboard_html(
⋮----
"""Render a B-roll .kdenlive to MP4 explicitly through melt."""
project = Path(kdenlive_path)
output = (
````

## File: vf-captions/src/vf_captions/__init__.py
````python
"""vf-captions: selective Kdenlive karaoke captions."""
⋮----
__version__ = "1.15.0"
⋮----
__all__ = ["__version__", "apply_size_and_position"]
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
"""Locate vf-cut's ``aligned_words.json`` near the job state."""
candidates: list[Path] = []
⋮----
seen: set[Path] = set()
⋮----
resolved = candidate.resolve()
⋮----
"""Explain suggested moments dropped or substituted by collisions.

    ``suggested`` is the unconstrained smart selection; anything not
    present in the final ``selected`` list is reported with a
    ``collision_v3`` (motion V3/V4), ``collision_v2`` (B-roll V2) or
    ``substituted`` reason, plus the overlapping replacement when one
    exists.
    """
selected_keys = {
diff: list[dict[str, Any]] = []
⋮----
key = (round(moment.start_sec, 3), round(moment.end_sec, 3))
⋮----
reason = "collision_v3"
⋮----
reason = "collision_v2"
⋮----
reason = "substituted"
entry: dict[str, Any] = {
replacement = next(
⋮----
"""Words whose timing was reused from the vf-cut alignments.

    ``reused_cut_alignments`` counts sentences; when every
    intersecting sentence was reused, all of its words count. In
    mixed alignments only embedded-CTC words are attributable.
    """
reused = int(alignment.get("reused_cut_alignments", 0) or 0)
⋮----
intersecting = [
⋮----
names: list[str] = []
⋮----
name = chunk.preset.name
⋮----
candidates = [
audio_manifest = (job.manifests or {}).get("audio")
⋮----
payload = json.loads(
⋮----
payload = {}
assets = payload.get("assets") if isinstance(payload, dict) else None
⋮----
raw = str(asset.get("path") or "")
⋮----
"""Edited-timeline mono 16 kHz audio, best-effort (or ``None``).

    Prefers ``dialogue_a1_norm.wav``; otherwise rebuilds the edited
    track by concatenating the BaseTimeline audio clip slices from
    the source video. Any failure leaves caption timing untouched.
    """
⋮----
source = _resolve_path(
⋮----
fps = base.profile.fps_num / max(1, base.profile.fps_den)
clips = [
⋮----
total_frames = max(
⋮----
cap_frames = int(needed_until_sec * fps) + 1
total_frames = min(total_frames, cap_frames)
⋮----
buffer = np.zeros(
⋮----
src_start = clip.source_in_frame / fps
src_end = src_start + clip.duration_frames / fps
⋮----
wav_path = Path(handle.name)
⋮----
offset = int(clip.timeline_in_frame / fps * 16000)
segment = np.asarray(segment, dtype=np.float64).reshape(-1)
end = min(buffer.size, offset + segment.size)
⋮----
except Exception:  # noqa: BLE001 - acoustic clamp is best-effort
⋮----
"""Windows of motion assets sitting in the bottom screen zone."""
raw = (job.manifests or {}).get("motion")
⋮----
manifest_path = _resolve_path(job_path.parent, raw)
⋮----
manifest = read_json_model(manifest_path, StageManifest)
⋮----
"""Occupied windows from the shared bus, manifest fallback."""
⋮----
occupancy = load_timeline_occupancy(job_path)
except Exception:  # noqa: BLE001 - best-effort bus read
occupancy = None
⋮----
return occupancy.intervals(tracks=tracks)  # type: ignore[arg-type]
⋮----
"""Approved asset windows of one stage manifest (best-effort)."""
raw = (job.manifests or {}).get(stage)
⋮----
_gen_started = time.perf_counter()
⋮----
output = Path(output_dir)
⋮----
job_path = _prepare_job_copy(
⋮----
video = Path(str(video_path)).expanduser().resolve()
⋮----
explicit_ranges = [
effective_mode: CaptionMode = (
selected_moments: list[SmartCaptionMoment] = []
selection_diff: list[dict[str, Any]] = []
computed_ranges = explicit_ranges
_job_profile = None
_effective_profile_name = channel_profile or str(
⋮----
_job_profile = load_channel_profile(
effective_allow_over_broll = (
effective_caption_size: CaptionSize = (
_portrait = transcript.height > transcript.width
effective_caption_position: CaptionPosition = (
rotation_sizes = [item for item in size_rotation if item]
⋮----
computed_ranges = []
⋮----
computed_ranges = select_first_seconds_range(
⋮----
blocked_windows = _occupancy_windows(
soft_windows = (
smart_kwargs: dict[str, Any] = {
selected_moments = select_smart_caption_ranges(
suggested_moments = select_smart_caption_ranges(
selection_diff = _selection_diff(
⋮----
# Contiguous chronological bands: moment i of N takes
# rotation band i * len(rotation) // N (1st third
# pequena, 2nd media, 3rd grande for the 3-size list).
selected_moments = [
computed_ranges = [
⋮----
effective_channel_profile = channel_profile or str(
⋮----
_profile = load_channel_profile(
⋮----
theme = _profile.theme
⋮----
preset = _profile.caption_preset
source_video = _resolve_path(job_path.parent, job.source_video)
range_windows = [
⋮----
find_dirs: list[Path] = []
⋮----
cut_aligned_words_path = _find_cut_aligned_words(
⋮----
reused_cut_alignments = int(
reused_cut_words_count = _reused_cut_words_count(
⋮----
alignment_applied = bool(alignment.get("applied"))
effective_tail_linger_sec = min(float(tail_linger_sec), 0.25)
chunk_warnings: list[str] = []
tail_linger_notes: list[str] = []
max_sentence_tail_expand_sec = (
brand_theme = (
chunks = build_caption_chunks(
sizes_used: list[str] = []
⋮----
chunk_size = chunk.caption_size or effective_caption_size
⋮----
clamped_chunks_count = 0
has_dialogue_wav = any(
edited_audio = None
⋮----
edited_audio = _load_edited_audio_16k(
⋮----
envelope = load_audio_envelope(job)
⋮----
collision_shifts = 0
⋮----
# Centered captions already sit outside the bottom
# band; forcing \an8 would move them to the top.
⋮----
chunk_warnings = [
range_presets = _range_presets(computed_ranges, selected_moments)
source_stem = Path(job.source_video).stem
stage_path: Path | None = None
job_stem = (
short_stem = (
⋮----
stem = _project_stem(job, project_name)
kdenlive_path = output / f"{stem}.kdenlive"
⋮----
stem = f"{short_stem}_captions"
kdenlive_path = job_path.parent / f"{short_stem}.kdenlive"
⋮----
stem = f"{source_stem}_captions"
kdenlive_path = canonical_final_kdenlive_path(
stage_path = stage_kdenlive_path(output, source_stem, "captions")
_use_dados = int(getattr(job, "layout_version", 1) or 1) >= 2 or (
_layout = ensure_project_layout(output) if _use_dados else None
ass_path = (
srt_path = (
⋮----
total_dialogues = dialogue_count(chunks, highlight_mode)
first_start = chunks[0].start_sec
last_end = chunks[-1].end_sec
caption_plan = CaptionPlan(
plan_path = (
⋮----
replay_spec: dict[str, Any] = {
manifest = StageManifest(
manifest_path = (
⋮----
except Exception as exc:  # noqa: BLE001 - reported in warnings
⋮----
"""Re-run caption generation from the stored ``replay_spec``.

    The spec lives in ``manifests/captions.json -> meta`` and keeps
    only serializable generation parameters, so downstream refresh
    (e.g. after a B-roll review) recomputes occupancy/anticollision
    against the current manifests without sibling imports.
    """
job_path = Path(job_state_path).expanduser().resolve()
⋮----
raw = (job.manifests or {}).get("captions")
spec: Any = None
⋮----
manifest = read_json_model(
⋮----
manifest = None
⋮----
spec = (manifest.meta or {}).get("replay_spec")
⋮----
spec = dict(spec)
output_dir = Path(str(spec.pop("output_dir", job_path.parent)))
⋮----
project = Path(kdenlive_path)
output = (
````

## File: vf-core/src/vf_core/__init__.py
````python
"""vf-core: shared media, transcript and review primitives."""
⋮----
__version__ = "1.15.0"
⋮----
__all__ = [
````
