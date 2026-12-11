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
recipes/
  decupar.md
  shorts.md
  teste_completo.md
  youtube.md
tools/
  __init__.py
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
  tests/
    test_audio_phase1_providers.py
    test_audio_phase2_ducking_and_cues.py
    test_audio_phase3_kdenlive_e2e.py
    test_audio_phase4_mcp_cli_setup.py
  AGENTS.md
  instalar_vf_audio.bat
  preparar_pasta_vf_audio.bat
  pyproject.toml
  README.md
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
  tests/
    test_broll_phase1_providers_and_motion.py
    test_broll_phase2_kdenlive_e2e.py
    test_broll_phase3_mcp_cli_setup.py
  AGENTS.md
  instalar_vf_broll.bat
  preparar_pasta_vf_broll.bat
  pyproject.toml
  README.md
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
  tests/
    test_captions_phase1_ass.py
    test_captions_phase2_kdenlive_e2e.py
    test_captions_phase3_mcp_cli_setup.py
    test_captions_styles_and_smart.py
    test_captions_sync_fix.py
    test_captions_v11_e2e_melt.py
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
      env.py
      envelope.py
      ffmpeg.py
      fonts.py
      kdenlive.py
      melt.py
      nvenc.py
      review.py
      setup_local.py
      transcript.py
      validator.py
  tests/
    test_core_phase1_media.py
    test_core_phase2_kdenlive_and_melt.py
    test_core_phase3_transcript_review_cli.py
    test_core_phase4_envelope.py
    test_core_phase5_validator_and_mapping.py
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
    test_v45_cli_parity_health_and_gates.py
  AGENTS.md
  instalar_vf_cut.bat
  preparar_pasta_vf_cut.bat
  pyproject.toml
  README.md
vf-motion/
  src/
    vf_motion/
      __init__.py
      cli.py
      mcp_server.py
      models.py
      pipeline.py
      renderer.py
      setup_local.py
      subject_matte.py
      templates.py
  tests/
    test_motion_phase1_templates_and_render.py
    test_motion_phase2_kdenlive_and_mcp.py
  AGENTS.md
  instalar_vf_motion.bat
  preparar_pasta_vf_motion.bat
  pyproject.toml
  README.md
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
  tests/
    test_shorts_phase1_hooks_and_tracker.py
    test_shorts_phase2_kdenlive_e2e.py
    test_shorts_phase3_mcp_cli_setup.py
  AGENTS.md
  instalar_vf_shorts.bat
  preparar_pasta_vf_shorts.bat
  pyproject.toml
  README.md
.env.example
.gitignore
instalar_vf_studio.bat
mcp_registry.json
MIGRATION.md
PLAN-2b-vf-captions.md
PLAN-vf-audio-v1.5.md
PLAN-vf-captions-v1.1-vf-broll.md
PLAN-vf-studio-v2.1.md
PLAN-vf-studio-v2.md
preparar_pasta_vf_studio.bat
README.md
````

# Files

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
attributions: list[dict[str, str]] = []
incomplete: list[str] = []
⋮----
entry = {
⋮----
external = entry["provider"] not in {"", "local"}
⋮----
def _md_cell(value: str) -> str
⋮----
lines = [
⋮----
filename = Path(entry["path"]).name or entry["path"]
source = entry["source_url"]
source_cell = (
⋮----
def _write_text_atomic(path: Path, content: str) -> Path
⋮----
temporary = path.with_name(f".{path.name}.tmp")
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
kdenlive_report: dict[str, Any] | None = None
kdenlive_ok = True
⋮----
kdenlive_report = validate_kdenlive_file(kdenlive)
⋮----
kdenlive_ok = False
⋮----
root: ET.Element | None = None
⋮----
root = ET.parse(kdenlive).getroot()
⋮----
root = None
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
⋮----
manifest_path = _resolve(raw_path, [job_path.parent])
⋮----
payload = _load_json_object(manifest_path)
⋮----
files_ok = not missing
⋮----
source_video = str(job.get("source_video") or "")
source_resolved = (
mp4_files: list[str] = []
⋮----
mp4_ok = not require_zero_mp4 or not mp4_files
⋮----
audio_check = "missing"
⋮----
ok = bool(
⋮----
report_path: Path | None = None
credits_path: Path | None = None
⋮----
report_path = out_dir / "final_validation_report.json"
credits_path = out_dir / "CREDITS.md"
⋮----
result: dict[str, Any] = {
````

## File: vf-core/tests/test_core_phase5_validator_and_mapping.py
````python
ROOT = Path(__file__).resolve().parents[1]
⋮----
def _profile() -> KdenliveProfile
⋮----
def _multi_cut_base(tmp_path: Path) -> BaseTimeline
⋮----
source = tmp_path / "source.mp4"
⋮----
asset = KdenliveAsset(
clips = [
⋮----
class _FakeStream
⋮----
def __init__(self) -> None
⋮----
def reconfigure(self, **kwargs: str) -> None
⋮----
stdout = _FakeStream()
stderr = _FakeStream()
⋮----
expected = {"encoding": "utf-8", "errors": "replace"}
⋮----
filters = [
⋮----
pattern = filters[0][3]
⋮----
match = pattern.match if hasattr(pattern, "match") else None
⋮----
def test_attribution_fields_and_source_url_validation() -> None
⋮----
entry = AssetEntry(
⋮----
payload = entry.model_dump()
⋮----
defaults = AssetEntry(
⋮----
review = ReviewItem(
⋮----
def test_map_edited_window_to_source_multi_cut(tmp_path: Path) -> None
⋮----
base = _multi_cut_base(tmp_path)
⋮----
segments = map_edited_window_to_source(base, 1.0, 3.0)
⋮----
tail = map_edited_window_to_source(base, 3.0, 10.0)
⋮----
head = map_edited_window_to_source(base, 0.0, 0.5)
⋮----
def test_stage_and_final_path_helpers(tmp_path: Path) -> None
⋮----
def _ass_file(tmp_path: Path) -> Path
⋮----
path = tmp_path / "captions.ass"
⋮----
source = Path(base.source_video)
base_path = tmp_path / "base_timeline.json"
⋮----
broll_file = tmp_path / "broll.mp4"
⋮----
music_file = tmp_path / "music.wav"
⋮----
ass = _ass_file(tmp_path)
⋮----
manifests_dir = tmp_path / "manifests"
⋮----
broll = StageManifest(
broll_path = manifests_dir / "broll.json"
⋮----
captions = StageManifest(
captions_path = manifests_dir / "captions.json"
⋮----
manifests: dict[str, str] = {
⋮----
audio = StageManifest(
audio_path = manifests_dir / "audio.json"
⋮----
job = JobState(
job_path = tmp_path / "job_state.json"
⋮----
out_dir = tmp_path / "out"
⋮----
kdenlive = canonical_final_kdenlive_path(out_dir, "video")
⋮----
result = validate_final_project(kdenlive, job_path)
⋮----
credits = out_dir / "CREDITS.md"
⋮----
credits_text = credits.read_text(encoding="utf-8")
⋮----
report = out_dir / "final_validation_report.json"
⋮----
report_payload = json.loads(report.read_text(encoding="utf-8"))
⋮----
stray = out_dir / "rendered.mp4"
⋮----
tree = ET.parse(kdenlive)
root = tree.getroot()
injected = False
⋮----
service_prop = element.find("property[@name='mlt_service']")
service = (
disable_prop = element.find("property[@name='disable']")
disabled = (
⋮----
prop = ET.SubElement(element, "property")
⋮----
injected = True
⋮----
def test_cli_validate_project_exit_codes(tmp_path: Path) -> None
⋮----
ok_run = subprocess.run(
⋮----
payload = json.loads(ok_run.stdout)
⋮----
fail_run = subprocess.run(
⋮----
fail_payload = json.loads(fail_run.stdout)
⋮----
def test_public_phase5_api() -> None
````

## File: vf-cut/tests/test_v45_cli_parity_health_and_gates.py
````python
ROOT = Path(__file__).resolve().parents[1]
⋮----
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
def test_upsert_clip_trims_merges_fields_additively() -> None
⋮----
base = [
additions = [
⋮----
merged = _upsert_clip_trims(base, additions)
⋮----
trim = merged[0]
⋮----
def test_upsert_clip_trims_dedupes_and_overrides_per_field() -> None
⋮----
excision = _excision(1, 2, expected_start="beta")
⋮----
def test_upsert_clip_trims_rejects_overlapping_excisions() -> None
⋮----
def test_validate_suggested_action_syncs_expected_words() -> None
⋮----
clip = _word_clip(7, "alpha beta gama delta", 0.0, 2.0)
clips_by_id = {7: clip}
⋮----
validated = planner_gates._validate_suggested_action(
⋮----
validated_excise = planner_gates._validate_suggested_action(
⋮----
excision = validated_excise["excise_ranges"][0]  # type: ignore[index]
⋮----
invalid = planner_gates._validate_suggested_action(
⋮----
keep_drop = planner_gates._validate_suggested_action(
⋮----
def test_clip_gate_suggested_trims_match_clip_words() -> None
⋮----
left = _word_clip(
right = _word_clip(
⋮----
trim_residuals = [
⋮----
action = residual.suggested_action or {}
index = int(action["trim_end_before_word_index"])  # type: ignore[arg-type]
⋮----
class _SampleModel
⋮----
def __init__(self) -> None
⋮----
def transcribe(self, audio, **_kwargs)
⋮----
def test_sample_clips_for_glossary_uses_five_anchors() -> None
⋮----
clips = [
audio = np.zeros(20 * 16000, dtype=np.float32)
⋮----
start = (clip.start_sample * 16000) // models.SAMPLE_RATE
end = (clip.end_sample * 16000) // models.SAMPLE_RATE
⋮----
model = _SampleModel()
⋮----
result = asr.sample_clips_for_glossary(
⋮----
# 90% anchor (clip 18/19, amplitude 0.19/0.20) was sampled.
⋮----
def test_post_transcript_glossary_candidates() -> None
⋮----
candidates = asr.extract_post_transcript_glossary_candidates(
⋮----
capped = asr.extract_post_transcript_glossary_candidates(
⋮----
def test_verify_filters_isolated_terminal_echo() -> None
⋮----
heard = [
items = verify._heard_repetitions(heard, [], [])
⋮----
heard_repeat = [
items_repeat = verify._heard_repetitions(heard_repeat, [], [])
⋮----
def _synthetic_plan(tmp_path: Path) -> models.CutPlan
⋮----
info = _fake_media(tmp_path)
⋮----
plan = _synthetic_plan(tmp_path)
plan = plan.model_copy(
⋮----
plan.verify_summary.heard_repetitions[0],  # type: ignore[union-attr]
plan.verify_summary.heard_repetitions[2],  # type: ignore[union-attr]
⋮----
plan.verify_summary.heard_repetitions[1]  # type: ignore[union-attr]
⋮----
payload = mcp_server._plan_impl(
⋮----
assert "repetition_gate_failed" in payload["blocking_reasons"]  # type: ignore[operator]
assert "unchecked_long_silent_gaps" in payload["advisory_warnings"]  # type: ignore[operator]
assert "broken_continuity_warnings" in payload["advisory_warnings"]  # type: ignore[operator]
⋮----
assert set(payload["report_paths"]) == {  # type: ignore[arg-type]
⋮----
payload = mcp_server._health_impl()
⋮----
assert "aligner_probe_failed" in payload["blocking_failures"]  # type: ignore[operator]
⋮----
payload = mcp_server._health_impl(probe_aligner=False)
⋮----
captured = capsys.readouterr()
⋮----
def _cli_run(*args: str) -> subprocess.CompletedProcess[str]
⋮----
def test_cli_transcript_subcommand(tmp_path: Path) -> None
⋮----
work = tmp_path / "work"
⋮----
result = _cli_run(
⋮----
payload = json.loads(result.stdout)
⋮----
def test_cli_plan_trim_clips_at_file_pt_br(tmp_path: Path) -> None
⋮----
trim_file = tmp_path / "trims.json"
⋮----
source = make_mp4("cleanup_case.mp4", seconds=1.0)
info = media.probe_media(source)
⋮----
work = tmp_path / "work_cleanup"
⋮----
wav = work / "analysis_16k.wav"
⋮----
output = tmp_path / "out_cleanup"
payload = mcp_server._export_impl(
⋮----
stage = output / "stages" / "cleanup_case_cut.kdenlive"
final = output / "cleanup_case_final.kdenlive"
legacy = output / "cleanup_case_kdenlive.kdenlive"
⋮----
# cleanup with the wav already gone is a safe no-op.
payload_again = mcp_server._export_impl(
````

## File: PLAN-vf-studio-v2.1.md
````markdown
## TL;DR

- **Objetivo:** Corrigir os 4 bugs reais descobertos no código `v2.0.0` (`vf-shorts` face tracking fora de sincronia em modo `2b` + `split_screen` sem loop na metade inferior, `vf-motion` `text_behind` fora de sincronia em modo `2b` + `web_scroll` inacessível + templates não responsivos para 9:16) e fechar todas as pendências restantes da auditoria (`vf-core` `validator.py`/`CREDITS.md`/`configure_clean_cli`/`creator`+`license_version`/`stages/`+`*_final.kdenlive`, descoberta `vf-cut*`, `vf-cut` health fail-closed + paridade CLI + fixes de planner/gates/verify/glossário, `vf-captions` reuso `aligned_words.json` + guarda anti-frase-truncada + `range_presets` + `text_corrections`, `vf-broll` retry/over-fetch/relevância/queries EN/upscale warning, `vf-audio` retry/anti-vocal/SFX trim `15–45 s`/loudness warnings + batching `dialogue_a1_norm.wav`).
- **Plano:** 6 fases em ordem sequencial (`Fase 1` -> `Fase 6`).
- **Critério global de pronto:** `ruff check src tests` e `pytest -q` com exit code `0` e `0 failed` nos 7 pacotes (`vf-core`, `vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`, `vf-shorts`, `vf-motion`), todos os `health` retornando `"ok": true` e `vf-core validate-project` validando o envelope final.

## Protocolo de Execução (OpenCode | DeepSeek V4.1 Flash 1017)

- Execute 1 fase por sessão limpa, respeitando estritamente a ordem numérica (`Fase 1` -> `Fase 6`).
- Leia SOMENTE os arquivos listados em `LER` e `EDITAR` da fase atual antes de editar.
- **Proibido:** tocar arquivos fora da lista; truncar código (`...`, `TODO`, `pass`, placeholders); silenciar exceções; desativar, pular ou enfraquecer testes/linters; adicionar dependências não listadas; implementar síntese procedural de áudio/SFX/música ou mídia fake em `src/`; mockar `ffmpeg`/`ffprobe`/`melt` nos testes de mídia (rede HTTP em testes unitários usa `httpx.MockTransport`); gerar `.mp4` automaticamente fora das tools `*_render`; escrever a flag NVENC proibida com underscore sob `src/`; tocar no `opencode.json` global (`~/.config/opencode/` ou `%APPDATA%\opencode`); quebrar `test_v41_package_version` ou `test_v42_installers_show_version_441` no `vf-cut`.
- **Qualidade obrigatória no escopo tocado:** funções curtas e coesas, *early returns*, DRY, tipagem estrita, remoção de código morto e imports não usados.
- **Circuit Breaker:** Execute a validação exata ao final da fase. Em falha, faça no máximo 2 tentativas de correção focada. Persistindo o erro, PARE imediatamente e retorne: arquivo, linha, causa provável e output bruto do erro.

## Fase 1: `vf-core` v1.1 + Setup Resiliente (`vf-cut*`) — Atribuição, `map_edited_window_to_source`, `stages/` + `*_final.kdenlive` e `validator.py` [P0]

### TL;DR

Adiciona `configure_clean_cli()`, `creator`/`license_version`/`source_url` validado, `map_edited_window_to_source()` (usado por `vf-shorts` e `vf-motion` no modo `2b`), helpers de saída limpa (`stages/` + `<stem>_final.kdenlive`), o validador final reutilizável `validator.py` (`vf-core validate-project` + `CREDITS.md`) e descoberta resiliente de pastas versionadas (`vf-cut-4.4.1`) em `tools/vf_studio_setup.py`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
|---|---|---|
| LER | `vf-core/src/vf_core/{contracts,env,envelope,review,cli,__init__}.py` | Inspecionar contratos, envelope, review e CLI atuais |
| LER | `tools/vf_studio_setup.py` | Inspecionar resolução de `package["path"]` e `mcp["project"]` |
| LER | `vf-core/tests/test_studio_setup.py` e `test_core_phase4_envelope.py` | Conferir asserções atuais |
| CRIAR | `vf-core/src/vf_core/validator.py` | `validate_final_project()` verificando trilhas, `0` filtros de usuário com `internal_added="237"`, arquivos físicos existentes, contagem `.mp4 == 0`, status A1 LUFS e atribuições + escrita de `final_validation_report.json` e `CREDITS.md` |
| EDITAR | `vf-core/pyproject.toml` e `vf-core/src/vf_core/__init__.py` | Atualizar versão para `"1.1.0"` e reexportar `configure_clean_cli`, `map_edited_window_to_source`, `canonical_final_kdenlive_path`, `stage_kdenlive_path`, `validate_final_project` |
| EDITAR | `vf-core/src/vf_core/env.py` | Adicionar `configure_clean_cli()` (suprime `DeprecationWarning` de terceiros no stderr + reconfigura stdout/stderr para UTF-8 `errors="replace"`) |
| EDITAR | `vf-core/src/vf_core/contracts.py` | Adicionar `creator: str = ""` e `license_version: str = ""` em `AssetEntry` e `ReviewItem`; validar `source_url` (quando não-vazio: inicia com `http://` ou `https://`, sem espaços e sem truncamento `"..."`) |
| EDITAR | `vf-core/src/vf_core/envelope.py` | Adicionar `map_edited_window_to_source(base: BaseTimeline, start_sec: float, end_sec: float) -> list[dict[str, float]]`, `canonical_final_kdenlive_path(output_dir: Path, stem: str) -> Path` (`<stem>_final.kdenlive`) e `stage_kdenlive_path(output_dir: Path, stem: str, stage: str) -> Path` (`stages/<stem>_<stage>.kdenlive`) |
| EDITAR | `vf-core/src/vf_core/review.py` | Exibir `creator`, `license`, `license_version` e link clicável `source_url` em cada card |
| EDITAR | `vf-core/src/vf_core/cli.py` | Chamar `configure_clean_cli()`, adicionar subcomando `validate-project <kdenlive> --job-state <path> [--output-dir DIR] [--allow-mp4]` e normalizar exit code (`0` se `ok is True`, `1` se `False`) |
| EDITAR | `tools/vf_studio_setup.py` | Implementar `_resolve_package_dir(root, declared_path)` aceitando pasta exata (`vf-cut`) OU pasta versionada (`vf-cut-*`, maior versão) com erro fail-closed `SetupError("package_dir_missing")` e validação pós-gravação garantindo todos os MCPs e guias `MCP_GUIDES/<mcp>-AGENTS.md` presentes |
| CRIAR | `vf-core/tests/test_core_phase5_validator_and_mapping.py` | Testar `configure_clean_cli`, `creator`/`license_version`/`source_url` truncado rejeitado, `map_edited_window_to_source` em `BaseTimeline` multi-corte, `validate_final_project` (PASS, FAIL em MP4 indevido, FAIL em `internal_added` indevido, geração de `CREDITS.md`) e CLI `vf-core validate-project` |
| EDITAR | `vf-core/tests/test_studio_setup.py` | Adicionar teste de bundle com pasta renomeada `vf-cut-4.4.1` provando registro de `vf-cut` no `opencode.json` e cópia de `MCP_GUIDES/vf-cut-AGENTS.md` |
| NÃO TOCAR | `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-audio/*`, `vf-shorts/*`, `vf-motion/*` | Pacotes irmãos tratados nas fases seguintes |

**Contratos e Invariantes:**

- **`map_edited_window_to_source(base: BaseTimeline, start_sec: float, end_sec: float) -> list[dict[str, float]]`:**
  - Percorre os clipes da primeira trilha de vídeo (`V1`) de `base` que intersectam `[start_frame, end_frame)` (respeitando `base.profile.fps_num`/`fps_den`), retornando lista ordenada de `{"edited_start_sec", "edited_end_sec", "source_start_sec", "source_end_sec", "duration_sec"}`.
  - Garante que `sum(duration_sec)` corresponde à cobertura real da janela na `V1` sem confundir tempo editado com tempo bruto.
- **`validate_final_project(kdenlive_path, job_state_path, *, output_dir=None, require_zero_mp4=True, write_reports=True) -> dict[str, Any]`:**
  - Checa: (1) `validate_kdenlive_file(kdenlive_path)["ok"]`; (2) `0` filtros de usuário (`qtblend`, `volume`, `fadein`, `fadeout`, `crop`, `frei0r.c0rners`, `brightness`) com `internal_added="237"`; (3) todos os arquivos referenciados no XML e nos manifestos existem em disco; (4) `mp4_count == 0` em `output_dir` (excluindo `source_video`) quando `require_zero_mp4=True`; (5) resumo de `audio` (`measured_lufs`, `true_peak_dbtp`, `effective_lufs`, `target_reached`); (6) atribuições completas (`creator`, `license`, `license_version`, `source_url`) coletadas offline dos manifestos.
  - Quando `write_reports=True`: escreve atomicamente `final_validation_report.json` e `CREDITS.md` (tabela Markdown pronta para descrição do YouTube) em `output_dir`.
- **`_resolve_package_dir(root, declared)`:** tenta `root / declared`; se ausente, procura `root.glob(f"{declared}-*")` contendo `pyproject.toml` ordenado pela tupla numérica da versão decrescente; se nenhum existir, lança `SetupError(f"package_dir_missing: {declared}")`.

**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Criar `vf-core/src/vf_core/validator.py` e editar `pyproject.toml`, `__init__.py`, `env.py`, `contracts.py`, `envelope.py`, `review.py` e `cli.py`.
3. Editar `tools/vf_studio_setup.py`.
4. Criar `vf-core/tests/test_core_phase5_validator_and_mapping.py` e atualizar `vf-core/tests/test_studio_setup.py`.

**Edge Cases e Erros Previstos:**

- `AssetEntry(source_url="https://flickr.com/photos/123...")` (truncada com `"..."`) ou com espaço -> `ValidationError`.
- `vf-cut-4.4.1` e `vf-cut-4.5.0` presentes lado a lado -> `_resolve_package_dir` escolhe `vf-cut-4.5.0`.
- `validate_final_project` sem `manifests/audio.json` -> valida demais etapas sem falhar e marca `audio_check="not_applicable"`.

**Validação (PASS/FAIL):**

- **Comando:** `cd vf-core && uv run ruff check src tests && uv run pytest -q && uv run vf-core health`
- **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-core health` com `"ok": true`.

## Fase 2: `vf-cut` — Health Fail-Closed, Paridade Total CLI, Trims Aditivos, Pré-Validação de Sugestões e Glossário 5 Âncoras [P0]

### TL;DR

Fecha todas as lacunas reais do `vf-cut` apontadas na auditoria mantendo compatibilidade com os testes legados v1–v4.4 (preservando `__version__ = "4.4.1"`): `cut_health` fail-closed se `aligner.ok` ou `aligner.probe.ok` falhar, CLI com `transcript`, `plan --trim-clips/@arquivo.json`, `configure_clean_cli()` e exit code por `ok`, `_upsert_clip_trims` aditivo, pré-validação de `suggested_action`, separação explícita `export_blocked`/`blocking_reasons` vs `advisory_warnings`, sondagem garantida de `long_silent_gaps` fora de `dry_run`, redução de falsos positivos no `verify`, glossário em 5 âncoras + `post_glossary_candidates` e `cleanup_analysis_wav`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
|---|---|---|
| LER | `vf-cut/src/vf_cut/{cli,mcp_server,planner,planner_trims,planner_gates,asr,verify}.py` | Inspecionar pontos exatos de edição |
| LER | `vf-cut/tests/test_v43_refactor_and_polish.py` e `test_v44_bridge_and_kdenlive26.py` | Conferir limite `planner.py <= 650` linhas e contratos de ponte |
| EDITAR | `vf-cut/src/vf_cut/planner_trims.py` | Alterar `_upsert_clip_trims` para fazer **merge por campo** no mesmo `clip_id` (preserva `trim_start`, `trim_end` e une `excise_ranges` não sobrepostos sem sobrescrever) |
| EDITAR | `vf-cut/src/vf_cut/planner_gates.py` | Adicionar `_validate_suggested_action(action, clips_by_id)` garantindo que todo `trim_start_at_word_index`, `trim_end_before_word_index` e `excise_ranges` sugerido bate com `clip.words[idx].text` (zero `trim_word_mismatch` vindo de sugestão) |
| EDITAR | `vf-cut/src/vf_cut/planner.py` | Garantir em `build_cut_plan(..., dry_run=False)` que `_probe_long_silent_gaps` sonde todos os gaps `"unchecked"` quando `source_path` existir (mantendo `planner.py <= 650` linhas) |
| EDITAR | `vf-cut/src/vf_cut/asr.py` | Ampliar `sample_clips_for_glossary` para 5 âncoras `[10%, 30%, 50%, 70%, 90%]` (teto `100 s`, mantendo compatibilidade com vídeos curtos) e adicionar `extract_post_transcript_glossary_candidates(clips, existing_glossary) -> list[str]` |
| EDITAR | `vf-cut/src/vf_cut/verify.py` | Filtrar falso positivo de eco isolado de 1 token após pontuação terminal forte sem repetição de conteúdo e estruturar separação `pending` vs `confirmed` |
| EDITAR | `vf-cut/src/vf_cut/mcp_server.py` | (1) `_health_impl`: quando `not aligner["ok"]` ou (`probe_aligner=True` e `not aligner["probe"]["ok"]`), definir `ok=False`, `error_code` e `blocking_failures`; (2) `_plan_impl`: retornar `export_blocked`, `blocking_reasons`, `advisory_warnings`, `pending_heard_repetitions`, `confirmed_heard_repetitions`, `unchecked_gaps_count`, `report_paths`; (3) `_analyze_impl`: retornar `post_glossary_candidates`; (4) `_export_impl`: aceitar `cleanup_analysis_wav: bool = False` (remove `work/analysis_16k.wav` somente quando explicitamente `True`) e emitir `stages/<stem>_cut.kdenlive` + `<stem>_final.kdenlive` quando `targets` contiver `"kdenlive"` (mantendo compatibilidade com `output_names`) |
| EDITAR | `vf-cut/src/vf_cut/cli.py` | Chamar `configure_clean_cli()`, adicionar subcomando `transcript`, expandir `health` (`--probe-aligner`), expandir `plan` (`--trim-clips`, `--add-trim-clips`, `--remove-trim-clip-id`, `--discard-ranges`, `--confirm-keep-clip-id`, `--confirm-drop-clip-id`, `--require-full-read` / `--no-require-full-read`, aceitando JSON string ou `@caminho.json` UTF-8) e `export` (`--cleanup-analysis-wav`); retornar exit code `0` iff `payload.get("ok") is True`, senão `1` |
| CRIAR | `vf-cut/tests/test_v45_cli_parity_health_and_gates.py` | Testar: health fail-closed quando `aligner.probe.ok=False`; CLI `transcript`, `plan --trim-clips @arquivo.json` PT-BR, exit code `0`/`1` alinhado a `ok`, zero `DeprecationWarning` no stderr; `_upsert_clip_trims` unindo `excise_ranges` + `trim_end`; pré-validação de `suggested_action`; `export_blocked`/`blocking_reasons` vs `advisory_warnings`; 5 âncoras de glossário + `post_glossary_candidates`; `cleanup_analysis_wav=True` |
| NÃO TOCAR | `vf-cut/src/vf_cut/{__init__,recut}.py`, `vf-cut/pyproject.toml`, `vf-cut/*.bat`, `vf-cut/AGENTS.md` | Preserva contratos v4.1/v4.2 de versão e instaladores |

**Contratos e Invariantes:**

- **`_upsert_clip_trims`:** mescla `trim_start_at_word_index`, `trim_end_before_word_index`, une `excise_ranges` deduplicados (falhando fail-closed com `PlannerError("overlapping_excisions")` se dois `excise_ranges` sobrepuserem) e combina `force = existing.force or incoming.force`.
- **`_validate_suggested_action`:** verifica todo índice sugerido contra `clip.words` antes de anexar em `ResidualRepetition.suggested_action`; se `expected_*_word` divergir, sincroniza com `clip.words[idx].text` ou remove o trim inválido.
- **Health fail-closed (`_health_impl`):** qualquer falha bloqueante (`ffmpeg`, `ffprobe`, `vad_ok`, `aligner.ok`, ou `probe_aligner and not aligner.probe.ok`) força `ok = False` e lista os motivos em `blocking_failures`.
- **CLI (`vf-cut/src/vf_cut/cli.py`):** qualquer argumento JSON aceita `@caminho.json` em `utf-8-sig`, eliminando problemas de acentuação/escaping no PowerShell; exit code sempre alinhado a `bool(payload.get("ok"))`.

**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Editar `vf-cut/src/vf_cut/{planner_trims,planner_gates,planner,asr,verify,mcp_server,cli}.py`.
3. Criar `vf-cut/tests/test_v45_cli_parity_health_and_gates.py`.
4. Rodar `ruff` + toda a suíte `pytest` do `vf-cut` (verificando `test_v41`, `test_v42`, `test_v43`, `test_v44` e `test_v45` 100% verdes).

**Edge Cases e Erros Previstos:**

- `test_v34_asr_hallucinations_and_sample.py` testando `sample_clips_for_glossary` -> garantir que o limite de áudio total (`<= 90 s` ou parâmetro `max_slice_sec`) respeita as asserções existentes desse teste ao distribuir até 5 âncoras.
- `@arquivo_inexistente.json` na CLI -> retorna `{"ok": false, "error_code": "file_not_found", ...}` com exit code `1`.
- `cleanup_analysis_wav=True` quando `analysis_16k.wav` já foi apagado -> noop seguro sem erro.

**Validação (PASS/FAIL):**

- **Comando:** `cd vf-cut && uv run ruff check src tests && uv run pytest -q && uv run vf-cut health`
- **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` em toda a suíte `vf-cut` e `vf-cut health` com `"ok": true`.

## Fase 3: `vf-captions` v1.2 — Reuso `aligned_words.json`, Smart Sem Frase Truncada, `range_presets` e `text_corrections` [P0]

### TL;DR

Evolui `vf-captions` para `v1.2.0`: reutiliza diretamente `work/aligned_words.json` do `vf-cut` antes de rodar inferência CTC, impede momentos smart de terminar em conectores/preposições suspensos (como `"Google One Pessoal ou"`), auto-escala a cobertura smart para vídeos longos (`max_moments=0` -> `12–22%`), expõe `range_presets` por trecho, adiciona `text_corrections` contra erros ASR, aplica `configure_clean_cli()` e grava em `stages/` + `<stem>_final.kdenlive` por padrão.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
|---|---|---|
| LER | `vf-captions/src/vf_captions/{models,aligner,smart_selector,chunker,pipeline,mcp_server,cli}.py` | Inspecionar implementação atual |
| LER | `vf-captions/tests/test_captions_sync_fix.py` e `test_captions_styles_and_smart.py` | Conferir testes existentes |
| EDITAR | `vf-captions/pyproject.toml` e `vf-captions/src/vf_captions/__init__.py` | Atualizar versão para `"1.2.0"` |
| EDITAR | `vf-captions/src/vf_captions/models.py` | Adicionar `range_presets: list[dict[str, Any]] = Field(default_factory=list)` e `reused_cut_alignments: int = 0` em `CaptionPlan` e `CaptionGenerateResult` |
| EDITAR | `vf-captions/src/vf_captions/aligner.py` | Em `align_transcript_ranges(..., cut_aligned_words_path: Path | None = None)`: tentar reaproveitar entradas válidas de `aligned_words.json` do `vf-cut` (timestamps 48 kHz -> segundos) antes de rodar inferência CTC, reportando `reused_cut_alignments` |
| EDITAR | `vf-captions/src/vf_captions/smart_selector.py` | (1) Bloquear término de `SmartCaptionMoment` em token de `_DANGLING_END_TOKENS` (`ou`, `e`, `mas`, `que`, `de`, `do`, `da`, `para`, `com`, `no`, `na`, `a`, `o`, `um`, `uma`, etc.) estendendo até `+2.5 s` para fechar a frase ou recuando 1 sentença; (2) quando `max_moments <= 0`, auto-escalar `max(6, min(28, int(duration // 35)))` mirando `12–22%` de cobertura |
| EDITAR | `vf-captions/src/vf_captions/chunker.py` | Aceitar `text_corrections: Mapping[str, str] | None = None` substituindo termos/frases ASR de forma case-insensitive (preservando `[start_sec, end_sec]`) antes do agrupamento em chunks |
| EDITAR | `vf-captions/src/vf_captions/pipeline.py`, `mcp_server.py`, `cli.py` | Usar `configure_clean_cli()`, detectar `aligned_words.json` ao lado do `job_state` ou em `../work/aligned_words.json`, expor `text_corrections` e `range_presets`, alterar default `smart_max_moments=0` em `captions_suggest_smart`/`captions_generate`, e quando `project_name == ""` gravar `stages/<stem>_captions.kdenlive` + `<stem>_final.kdenlive` (mantendo `use_relative_inside_root=True` e `output / f"{project_name}.kdenlive"` quando `project_name` explícito) |
| EDITAR | `vf-captions/tests/test_captions_sync_fix.py` e `test_captions_styles_and_smart.py` | Testar: reuso de `aligned_words.json` sem invocar o modelo CTC; bloqueio de final `"Google One Pessoal ou"`; cobertura smart `>= 10%` num vídeo de `900 s` com `max_moments=0`; `range_presets` por trecho; `text_corrections={"team minis": "Gemini"}` corrigindo palavras consecutivas |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-broll/*`, `vf-audio/*`, `vf-shorts/*`, `vf-motion/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

- **Isolamento AST mantido:** `0` imports de `vf_cut` em `vf-captions/src/vf_captions/`.
- **Reuso de `aligned_words.json`:** lê o JSON salvo pelo `vf-cut` (`entries: {sha: [Word...]}`), casa palavras por texto normalizado + proximidade de `source_start_sec`/`source_end_sec` (`<= 0.5 s`), converte `start_sample / 48000.0` e `end_sample / 48000.0`, aplica `offset = edited_start - source_start` e pula o forward CTC para essas sentenças.
- **Guarda anti-frase-truncada:** nenhum `SmartCaptionMoment` termina em token de `_DANGLING_END_TOKENS`; se não houver continuação dentro de `+2.5 s`, recua para a sentença anterior válida ou descarta a janela se ficar abaixo de `min_moment_sec`.
- **Retrocompatibilidade:** se `project_name` for passado explicitamente, grava `output / f"{project_name}.kdenlive"`; se `project_name == ""`, grava `<stem>_final.kdenlive` + `stages/<stem>_captions.kdenlive`.

**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Editar `vf-captions/pyproject.toml` e `vf-captions/src/vf_captions/{__init__,models,aligner,smart_selector,chunker,pipeline,mcp_server,cli}.py`.
3. Atualizar `test_captions_sync_fix.py` e `test_captions_styles_and_smart.py`.

**Edge Cases e Erros Previstos:**

- `aligned_words.json` ausente ou com formato inesperado -> ignora sem erro e executa CTC normal.
- `text_corrections` contendo substituição multi-palavra (`"team minis" -> "Gemini"`) -> mescla o span `[w0.start_sec, w1.end_sec]` num único token `"Gemini"` sem quebrar monotonicidade.
- `captions_generate` com `smart_max_moments=8` explícito -> respeita exatamente `8` (retrocompatível).

**Validação (PASS/FAIL):**

- **Comando:** `cd vf-captions && uv run ruff check src tests && uv run pytest -q && uv run vf-captions health`
- **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-captions health` retornando `"ok": true`.

## Fase 4: `vf-broll` v1.2 + `vf-audio` v1.2 — Retry `504`, Relevância/EN/Upscale, Anti-Vocal, Trim SFX `15–45 s` e Atribuição Completa [P0]

### TL;DR

Corrige todas as falhas de provedores e qualidade em `vf-broll` e `vf-audio`: retry/backoff em `429`/`502`/`503`/`504`, over-fetch `4x` + filtro de relevância + queries PT→EN + alerta de upscale em `vf-broll`; filtro anti-vocal (`allow_vocals=False`), recorte RMS do 1º burst (`<= 2.5 s`) em SFX de `15–45 s`, `true_peak_dbtp`/`effective_lufs`/`target_reached` + aviso quando `-16 LUFS` falha e batching de `dialogue_a1_norm.wav` em `vf-audio`; `creator`/`license_version`/`source_url`, `configure_clean_cli()` e `stages/` + `*_final.kdenlive` em ambos.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
|---|---|---|
| LER | `vf-broll/src/vf_broll/{models,providers,slot_selector,pipeline,mcp_server,cli}.py` | Inspecionar implementação atual do `vf-broll` |
| LER | `vf-audio/src/vf_audio/{models,dialogue,providers,pipeline,mcp_server,cli}.py` | Inspecionar implementação atual do `vf-audio` |
| LER | `vf-broll/tests/test_broll_phase{1_providers_and_motion,2_kdenlive_e2e}.py` e `vf-audio/tests/test_audio_phase{1_providers,2_ducking_and_cues,3_kdenlive_e2e}.py` | Conferir testes existentes |
| EDITAR | `vf-broll/pyproject.toml`, `src/vf_broll/__init__.py` e `vf-audio/pyproject.toml`, `src/vf_audio/__init__.py` | Atualizar ambos para `"1.2.0"` |
| EDITAR | `vf-broll/src/vf_broll/models.py` | Adicionar `creator: str = ""`, `license_version: str = ""`, `relevance_score: float = 0.0` em `BrollCandidate` e `creator`/`license_version` em `BrollPlacement` |
| EDITAR | `vf-broll/src/vf_broll/providers.py` | Implementar `_request_with_retry()` (3 tentativas em `429`/`500`/`502`/`503`/`504`/timeout), over-fetch `max(limit * 4, 12)` para não retornar `count=1` ao descartar orientação errada, extração completa de `creator`/`license_version`/`source_url` (rejeitando URLs truncadas com `"..."`), e ranqueamento/filtro de relevância `query` vs `title`/`tags` (descartando resultados off-topic quando houver match relevante ou marcando `low_relevance_match`) |
| EDITAR | `vf-broll/src/vf_broll/slot_selector.py` | Adicionar mapa determinístico PT→EN de conceitos visuais gerando queries limpas em inglês (`"data center server room"`, `"artificial intelligence technology"`, `"office laptop team"`, etc.) no lugar de português fragmentado |
| EDITAR | `vf-broll/src/vf_broll/pipeline.py`, `mcp_server.py`, `cli.py` | Propagar `creator`/`license_version`/`source_url` em `AssetEntry`/`ReviewItem`; emitir aviso `"broll_image_upscaled: ..."` em `result.warnings` quando `source_width < canvas_width`; usar `configure_clean_cli()` e gravar em `stages/` + `<stem>_final.kdenlive` quando `project_name == ""` |
| EDITAR | `vf-audio/src/vf_audio/models.py` | Adicionar `creator: str = ""`, `license_version: str = ""` em `AudioCandidate`/`MusicPlacement`/`SfxPlacement`, e `true_peak_dbtp: float | None = None`, `effective_lufs: float | None = None`, `target_reached: bool = True` em `AudioApplyResult` |
| EDITAR | `vf-audio/src/vf_audio/providers.py` | Implementar `_request_with_retry()`, filtro anti-vocal para `kind="music"` (`allow_vocals: bool = False`, bloqueando `"vocal"`, `"lyrics"`, `"singing"`, `"choir"`, `"rap"`, `"voice"`, `"spoken"` e acrescentando `"instrumental"` à query), aceitar SFX online até `45 s` recortando automaticamente o 1º burst ativo (`<= 2.5 s`) via `read_wav_mono_float32` + fade-out `0.08 s` em `prepare_audio_wav(..., trim_sfx_max_sec=2.5)`, e extrair `creator`/`license_version`/`source_url` completos |
| EDITAR | `vf-audio/src/vf_audio/dialogue.py` | Otimizar `build_normalized_dialogue_wav()` agrupando até `16` clipes por invocação FFmpeg (`filter_complex_script` via `vf_core.ffmpeg.build_filter_complex_args`) em vez de 1 spawn por clipe |
| EDITAR | `vf-audio/src/vf_audio/pipeline.py`, `mcp_server.py`, `cli.py` | Persistir `true_peak_dbtp`, `effective_lufs`, `target_reached` em `manifests/audio.json` e `AudioApplyResult`; emitir aviso explícito `"dialogue_lufs_target_not_reached"` quando `target_reached is False`; expor `allow_vocals: bool = False` em `audio_search`; propagar `creator`/`license_version` em `AssetEntry`/`ReviewItem`; usar `configure_clean_cli()` e gravar em `stages/` + `<stem>_final.kdenlive` quando `project_name == ""` |
| EDITAR | `vf-broll/tests/test_broll_phase{1_providers_and_motion,2_kdenlive_e2e}.py` e `vf-audio/tests/test_audio_phase{1_providers,2_ducking_and_cues,3_kdenlive_e2e}.py` | Testar: retry `504 -> 200`, over-fetch `4x` com descarte de orientação, relevância descartando `"Google Goggles"` para `"data center server room"`, queries EN, `broll_image_upscaled` warning, `creator`/`license_version`, rejeição de `"Electro Vocal Mix"`, recorte RMS de SFX `22 s -> <= 2.5 s`, `true_peak_dbtp` + `dialogue_lufs_target_not_reached` warning em `track_gain` limitado por pico, e `build_normalized_dialogue_wav` em lote com `20` clipes |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-shorts/*`, `vf-motion/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

- **`_request_with_retry` (ambos):** retenta até 3 vezes em `{429, 500, 502, 503, 504}` e `httpx.TimeoutException`, com `retry_delays=(0.4, 1.2)` (configurável para `(0.0, 0.0)` em testes).
- **Anti-vocal (`vf-audio/providers.py`):** com `allow_vocals=False`, faixas contendo termos da blocklist (`vocal`, `lyrics`, `singing`, `singer`, `choir`, `rap`, `spoken`, `voice`, `acapella`) são descartadas; com `allow_vocals=True`, permitidas.
- **Trim RMS de SFX longo (`vf-audio/providers.py`):** quando `kind == "sfx"` e `15.0 < duration <= 45.0`, mede RMS 10 ms via `read_wav_mono_float32`, acha 1º ponto `>= noise_floor + 12 dB`, recorta `[max(0, onset - 0.05), onset + trim_sfx_max_sec]` com fade-out `0.08 s`; se áudio for silêncio puro, descarta o candidato.
- **Loudness auditável (`vf-audio/pipeline.py`):** `target_reached = abs(effective_lufs - dialogue_target_lufs) <= 1.5` (ou `True` se `normalize_dialogue=False`); sempre que `target_reached is False`, adiciona `"dialogue_lufs_target_not_reached"` em `result.warnings`.

**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Editar `vf-broll` (`pyproject.toml`, `src/vf_broll/*`) e seus testes.
3. Editar `vf-audio` (`pyproject.toml`, `src/vf_audio/*`) e seus testes.

**Edge Cases e Erros Previstos:**

- `build_normalized_dialogue_wav` com 1 único clipe -> usa fluxo simples sem `concat` desnecessário; com `> 16` clipes -> divide em macro-blocos de 16 clipes e concatena os blocos.
- Openverse retornando `creator=None` -> grava `"Unknown"` sem falhar validação.
- SFX de `50 s` (`> 45 s`) -> rejeitado imediatamente sem baixar.

**Validação (PASS/FAIL):**

- **Comando:** `(cd vf-broll && uv run ruff check src tests && uv run pytest -q && uv run vf-broll health) && (cd vf-audio && uv run ruff check src tests && uv run pytest -q && uv run vf-audio health)`
- **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` em `vf-broll` e `vf-audio` e ambos os `health` com `"ok": true`.

## Fase 5: Hotfix Modo `2b` em `vf-shorts` v1.1 e `vf-motion` v1.1 (Sincronia Real em Clipes Cortados, Loop Split-Screen, `web_scroll` e Templates 9:16) [P0]

### TL;DR

Corrige os 4 bugs reais descobertos na leitura da `v2.0.0`: (1) `vf-shorts` passa a mapear `track_speaker_centers` pelos intervalos reais de `source_video` via `map_edited_window_to_source(base_timeline)` em modo `2b`, faz loop/tiling do `bottom_media_path` curto no `split_screen` para nunca deixar tela preta, protege `hook_selector` contra conectores suspensos e adapta janelas em vídeos curtos para entregar 3 Shorts; (2) `vf-motion` extrai o apresentador de `text_behind` costurando os clipes reais de `BaseTimeline` no intervalo `[start_sec, end_sec]` (sincronia exata em modo `2b`), expõe `web_scroll` no MCP/pipeline e torna os 6 templates responsivos para `16:9` e `9:16`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
|---|---|---|
| LER | `vf-core/src/vf_core/envelope.py` | Usar `map_edited_window_to_source` |
| LER | `vf-shorts/src/vf_shorts/{face_tracker,hook_selector,pipeline,cli}.py` | Inspecionar rastreamento, split-screen, ganchos e CLI |
| LER | `vf-motion/src/vf_motion/{models,templates,renderer,subject_matte,pipeline,mcp_server,cli}.py` | Inspecionar `text_behind`, `web_scroll`, templates e MCP |
| LER | `vf-shorts/tests/test_shorts_phase{1_hooks_and_tracker,2_kdenlive_e2e}.py` e `vf-motion/tests/test_motion_phase{1_templates_and_render,2_kdenlive_and_mcp}.py` | Conferir testes existentes |
| EDITAR | `vf-shorts/pyproject.toml` e `vf-shorts/src/vf_shorts/__init__.py` | Atualizar versão para `"1.1.0"` |
| EDITAR | `vf-shorts/src/vf_shorts/face_tracker.py` | Adicionar `track_speaker_centers_from_segments(video_path, source_segments, *, sample_fps=2.0)` amostrando cada segmento real `source_start_sec..source_end_sec` e remapeando `time_sec` para o tempo local do Short `[0, short_duration]` (mantendo `track_speaker_centers(video, start, end)` como wrapper retrocompatível) |
| EDITAR | `vf-shorts/src/vf_shorts/hook_selector.py` | Bloquear término de gancho em conector/preposição suspenso e, quando o vídeo for `< 90 s` e `max_hooks >= 3`, adaptar `min_duration_sec` (até `12.0 s`) para retornar até 3 ganchos distintos quando possível |
| EDITAR | `vf-shorts/src/vf_shorts/pipeline.py` e `cli.py` | (1) Usar `map_edited_window_to_source(base, start_sec, end_sec)` -> `track_speaker_centers_from_segments()`; (2) em `layout="split_screen"` com vídeo `bottom_media_path` mais curto que `short_duration`, repetir o clipe em segmentos contíguos até cobrir `100%` de `short_frames` (zero tela preta na metade inferior); (3) chamar `configure_clean_cli()` e normalizar exit code no CLI |
| EDITAR | `vf-motion/pyproject.toml` e `vf-motion/src/vf_motion/__init__.py` | Atualizar versão para `"1.1.0"` |
| EDITAR | `vf-motion/src/vf_motion/models.py` | Adicionar `"web_scroll"` em `MotionPlacementKind`, campos `url: str = ""` e `scroll_speed_px_s: float = Field(default=120.0, ge=0.0)` em `MotionPlacement` e `creator`/`license_version` |
| EDITAR | `vf-motion/src/vf_motion/templates.py` | Tornar `_BASE_CSS` e os 6 templates responsivos usando `width`/`height` (layout adaptado quando `height > width` em `9:16` sem corte horizontal) |
| EDITAR | `vf-motion/src/vf_motion/subject_matte.py` | Adicionar `render_foreground_alpha_webm_from_segments(source_video, source_segments, output_webm, ...)` extraindo e costurando os frames exatos dos clipes reais de `BaseTimeline` antes de aplicar segmentação alfa (mantendo `render_foreground_alpha_webm` retrocompatível) |
| EDITAR | `vf-motion/src/vf_motion/pipeline.py`, `mcp_server.py`, `cli.py` | (1) Em `text_behind`, usar `map_edited_window_to_source(base, placement.start_sec, placement.end_sec)` -> `render_foreground_alpha_webm_from_segments()`; (2) suportar `kind="web_scroll"` em `apply_motion_project` e expor tool `motion_capture_web_scroll` (6ª tool MCP); (3) usar `configure_clean_cli()`, `creator`/`license_version`, e gravar `stages/<stem>_motion.kdenlive` + `<stem>_final.kdenlive` quando `project_name == ""` |
| EDITAR | `vf-shorts/tests/test_shorts_phase{1_hooks_and_tracker,2_kdenlive_e2e}.py` e `vf-motion/tests/test_motion_phase{1_templates_and_render,2_kdenlive_and_mcp}.py` | Testar: (1) `vf-shorts` modo `2b` multi-corte verificando que `track_speaker_centers_from_segments` amostra os `source_start_sec` reais (não os tempos editados) e `split_screen` com vídeo inferior de `1.5 s` sobre Short de `4.0 s` gerando múltiplos clipes cobrindo até o último frame no `melt.exe` (pixel inferior verde em `t=3.5 s`); (2) `vf-motion` `text_behind` em `BaseTimeline` com corte interno (metade vermelha `[0..2 s]` descartada, metade azul `[4..7 s]` mantida -> apresentador recortado em `t=1.0 s` editado tem cor azul, provando sincronia real no `melt.exe`), templates em `1080x1920`, `motion_capture_web_scroll` (6 tools MCP) |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-audio/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

- **`vf-shorts` loop de `bottom_media_path`:** se `bottom_media` for vídeo com `bottom_available_frames < short_frames`, emite `ceil(short_frames / bottom_available_frames)` `KdenliveClipItem`s contíguos na `V2` apontando para o mesmo `bottom_asset` (1 único item no Project Bin), fechando exatamente em `timeline_in_frame + duration_frames == short_frames`.
- **`vf-motion` sincronia `text_behind` em modo `2b`:** `render_foreground_alpha_webm_from_segments` extrai os frames de cada segmento retornado por `map_edited_window_to_source(base, start_sec, end_sec)` em ordem sequencial, garantindo que o recorte em `V4` casa frame a frame com o `V1` mesmo atravessando cortes da decupagem.
- **6 Tools MCP do `vf-motion`:** `motion_health`, `motion_templates`, `motion_render_graphic`, `motion_capture_web_scroll`, `motion_apply`, `motion_render`.

**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Editar `vf-shorts` (`pyproject.toml`, `src/vf_shorts/*`) e seus testes.
3. Editar `vf-motion` (`pyproject.toml`, `src/vf_motion/*`) e seus testes (lembrando de atualizar a asserção de contagem de tools MCP para `6` em `test_motion_phase2_kdenlive_and_mcp.py` e documentar `motion_capture_web_scroll` em `vf-motion/AGENTS.md` `<= 60` linhas).

**Edge Cases e Erros Previstos:**

- `bottom_media_path` vídeo de `0.15 s` -> rejeitado fail-closed (`broll_video_too_short` / `short_bottom_media_too_short`).
- `text_behind` sobre `BaseTimeline` cuja janela `[start_sec, end_sec]` não intersecta nenhum clipe de `V1` -> `ValueError("motion_out_of_bounds")`.
- `motion_capture_web_scroll` com URL inválida (`ftp://` ou vazia) -> `ValidationError`.

**Validação (PASS/FAIL):**

- **Comando:** `(cd vf-shorts && uv run ruff check src tests && uv run pytest -q && uv run vf-shorts health) && (cd vf-motion && uv run ruff check src tests && uv run pytest -q && uv run vf-motion health)`
- **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` em `vf-shorts` e `vf-motion` e ambos os `health` com `"ok": true`.

## Fase 6: Consolidação `vf-studio` v2.1.0 — Receitas (`*_final.kdenlive` + `validate-project` + `CREDITS.md`), Docs Sincronizados e Validação Global [P1]

### TL;DR

Atualiza `recipes/teste_completo.md` e `recipes/youtube.md` para o novo contrato (`<stem>_final.kdenlive`, `stages/`, `allow_vocals=False`, `vf-core validate-project`, `CREDITS.md`, 3 Shorts distintos e `0` `.mp4`), sincroniza versões/docs em `AGENTS.md`/`README.md`/wrappers `.bat` de `vf-broll`/`vf-audio`/`vf-captions`/`vf-shorts`/`vf-motion` e executa a suíte completa de todos os 7 pacotes.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
|---|---|---|
| LER | `recipes/{teste_completo,youtube,shorts,decupar}.md` | Conferir instruções atuais |
| LER | `instalar_vf_studio.bat`, `preparar_pasta_vf_studio.bat`, `README.md` | Conferir cabeçalhos de versão e instruções |
| LER | `vf-core/tests/test_studio_setup.py` | Conferir contrato da receita `/teste-completo` |
| LER | `vf-cut/tests/test_v42_windows_ctc_and_editorial_fixes.py` | Conferir guardas contratuais sobre `instalar_vf_studio.bat` |
| EDITAR | `recipes/teste_completo.md` e `recipes/youtube.md` | Atualizar para: (1) `<stem>_final.kdenlive` único na raiz da saída (etapas intermediárias em `stages/`); (2) `vf-cut` checando `export_blocked == false` e `post_glossary_candidates`; (3) `vf-captions` com `smart_max_moments=0` e `text_corrections` se necessário; (4) `vf-broll` com `>= 1 vídeo + 1 imagem / 45 s`; (5) `vf-audio` com `allow_vocals=False`, `dialogue_mode="auto"`, `>= 3` SFX; (6) `vf-motion` gravando `<stem>_final.kdenlive`; (7) `vf-shorts` gerando `short_01`, `short_02`, `short_03` com legendas 9:16; (8) etapa obrigatória `vf-core validate-project <stem>_final.kdenlive --job-state <job_state>` gerando `final_validation_report.json` e `CREDITS.md` |
| EDITAR | `instalar_vf_studio.bat`, `preparar_pasta_vf_studio.bat`, `README.md` | Atualizar versão para `vf-studio v2.1.0` preservando todas as linhas exigidas por `test_v42_windows_ctc_and_editorial_fixes.py` |
| EDITAR | `vf-broll/{AGENTS.md,README.md,instalar_vf_broll.bat,preparar_pasta_vf_broll.bat}`, `vf-audio/{AGENTS.md,README.md,instalar_vf_audio.bat,preparar_pasta_vf_audio.bat}`, `vf-captions/{AGENTS.md,README.md}`, `vf-shorts/{AGENTS.md,README.md}`, `vf-motion/{AGENTS.md,README.md}` | Sincronizar versões (`1.2.0` / `1.1.0`), novos parâmetros (`allow_vocals`, `dialogue_mode`, `text_corrections`, `motion_capture_web_scroll`) mantendo todo `AGENTS.md <= 60` linhas |
| EDITAR | `vf-core/tests/test_studio_setup.py` | Atualizar asserções de contrato de `recipes/teste_completo.md` exigindo `_final.kdenlive`, `validate-project`, `CREDITS.md`, `allow_vocals`, `45`, `short_01`, `short_02`, `short_03` e todos os 6 MCPs |
| NÃO TOCAR | `vf-cut/src/*`, `vf-cut/AGENTS.md`, `vf-cut/*.bat` | Protegidos pelos testes contratuais do `vf-cut` |

**Contratos e Invariantes:**

- Todo `AGENTS.md` de pacote permanece `<= 60` linhas e cita apenas tools efetivamente registradas no respectivo servidor FastMCP.
- `recipes/teste_completo.md` exige explicitamente: `cut_health(probe_aligner=True)`, `export_blocked == false`, `smart_max_moments=0`, `density_sec=45.0` (`1 vídeo + 1 imagem / 45 s`), `allow_vocals=False`, `dialogue_mode="auto"`, `<stem>_final.kdenlive`, `short_01`/`short_02`/`short_03`, `vf-core validate-project` e `CREDITS.md`, com `0` `.mp4` automático.

**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Editar `recipes/teste_completo.md`, `recipes/youtube.md`, `instalar_vf_studio.bat`, `preparar_pasta_vf_studio.bat` e `README.md`.
3. Sincronizar docs/wrappers dos pacotes irmãos (mantendo `AGENTS.md <= 60` linhas).
4. Atualizar `vf-core/tests/test_studio_setup.py`.
5. Executar a validação global nos 7 pacotes.

**Edge Cases e Erros Previstos:**

- `test_wrappers_agents_and_readme_contract` nos pacotes `vf-captions`/`vf-broll`/`vf-audio`/`vf-shorts`/`vf-motion` -> verificar que todo texto obrigatório exigido por esses testes continua presente ao atualizar versões nos `README.md`/`AGENTS.md`/`.bat`.
- `instalar_vf_studio.bat` -> manter `chcp 65001`, `PYTHONUTF8=1`, `PYTHONIOENCODING=utf-8` e `taskkill` de todos os 6 `*-mcp.exe`.

**Validação (PASS/FAIL):**

- **Comando:**
  ```bash
  (cd vf-core && uv run ruff check src tests && uv run pytest -q && uv run vf-core health) && (cd vf-cut && uv run ruff check src tests && uv run pytest -q && uv run vf-cut health) && (cd vf-captions && uv run ruff check src tests && uv run pytest -q && uv run vf-captions health) && (cd vf-broll && uv run ruff check src tests && uv run pytest -q && uv run vf-broll health) && (cd vf-audio && uv run ruff check src tests && uv run pytest -q && uv run vf-audio health) && (cd vf-shorts && uv run ruff check src tests && uv run pytest -q && uv run vf-shorts health) && (cd vf-motion && uv run ruff check src tests && uv run pytest -q && uv run vf-motion health)
````

## File: recipes/decupar.md
````markdown
# Decupar — `/decupar`

Receita enxuta de decupagem (somente `vf-cut`), em modo `2b` Kdenlive-first
e sem MP4 automático.

## Ativação

Digite `/decupar` ou peça *"decupa o vídeo na pasta raiz"*.

## Fluxo

1. Localize o vídeo na pasta raiz (se houver mais de um, pergunte qual —
   única pergunta desta receita) e crie `decupar_out/`.
2. `cut_health` → `cut_analyze` (auto-glossário `sample_only=True` se o
   usuário não passou glossário) → `cut_transcript` (ler 100%) →
   `cut_plan` (resolver gates + `verify_audio=True` até
   `verify_passed == true`) →
   `cut_export(targets=["kdenlive"], output_dir="decupar_out")`.
3. Confira `*_job_state.json`, `*_base_timeline.json`,
   `*_edited_transcript.json` e `0` `.mp4` gerados.

## Entrega

Mostre o `job_state_path`, os caminhos dos arquivos da Etapa 2 e pergunte
somente no final se o usuário quer render opt-in via `cut_export`/render
do MCP. As etapas seguintes (`/youtube`, `/shorts`, `/teste-completo`)
continuam a partir deste job.
````

## File: recipes/shorts.md
````markdown
# Shorts — `/shorts`

Três Shorts 9:16 distintos a partir do vídeo longo, sem MP4 automático.

## Ativação

Digite `/shorts` ou peça *"corta 3 shorts do vídeo na pasta raiz"*.

## Fluxo

1. Se ainda não houver job do vídeo longo, rode `/decupar` (receita
   `vf-cut`) para obter `job_state_path`, `BaseTimeline` e
   `EditedTranscript`.
2. `shorts_health` → `shorts_suggest_hooks(max_hooks=5)` e escolha
   **3 ganchos distintos** (se o vídeo for curto demais para 3 janelas sem
   sobreposição, avise explicitamente e gere quantas couberem).
3. Crie os três projetos com `shorts_create`:
   - `short_01/short_01.kdenlive` com `layout="full_face"`;
   - `short_02/short_02.kdenlive` com `layout="split_screen"` usando um
     B-roll da etapa de vídeo longo em `bottom_media_path`;
   - `short_03/short_03.kdenlive` com `layout="split_screen"` ou
     `"full_face"`.
4. Para cada Short, rode `captions_generate(..., caption_mode="full",
   preset="opus_punch", align_words="auto")` sobre o `job_state_path`
   daquele Short, atualizando o `.kdenlive` com legendas 9:16.

## Entrega

Mostre os 3 caminhos `.kdenlive` (`short_01`, `short_02`, `short_03`),
layout e janela de cada um, e só então pergunte se quer render opt-in via
`shorts_render`. Nenhum `.mp4` é gerado automaticamente.
````

## File: recipes/youtube.md
````markdown
# YouTube — `/youtube`

Vídeo longo completo em um único `.kdenlive` cumulativo, sem MP4
automático: decupagem + legendas smart + B-roll denso + áudio
nivelado/ducked + motion, com validação final (`validate-project`).

## Ativação

Digite `/youtube` ou peça *"monta o vídeo longo completo do vídeo na
pasta raiz"*.

## Fluxo

1. **Decupagem (`vf-cut`)**: siga a receita `/decupar` com
   `cut_health(probe_aligner=True)` (confira `post_glossary_candidates`
   no analyze), plan com gates/`verify_audio=True` até
   `export_blocked == false` → export `targets=["kdenlive"]` (grava
   `stages/<stem>_cut.kdenlive` + `<stem>_final.kdenlive`). Guarde o
   `job_state_path`.
2. **Legendas (`vf-captions`)**: `captions_health` →
   `captions_suggest_smart` → `captions_generate` com
   `caption_mode="smart"`, `smart_max_moments=0`,
   `smart_hook_preset="opus_punch"`, `preset="editorial_gold"`,
   `highlight_mode="active_word"`, `align_words="auto"` e
   `text_corrections` se necessário. Sem `project_name`, grava
   `stages/<stem>_captions.kdenlive` + `<stem>_final.kdenlive`.
3. **B-roll (`vf-broll`)**: `broll_health` →
   `broll_suggest_slots(max_slots=0, density_sec=45.0, pair_video_and_image=True)`
   → busque/aplique pelo menos 1 vídeo e 1 imagem para cada 45 segundos
   (variedade `zoom_in`/`zoom_out`/`pan_left`/`pan_right`, cover-crop
   full-frame; atenção a avisos `broll_image_upscaled`) →
   `broll_apply(..., generate_review_html=True)`.
4. **Áudio (`vf-audio`)**: `audio_health` → `audio_suggest_cues` →
   `audio_search` com `allow_vocals=False` (1 música instrumental +
   >= 3 SFX) →
   `audio_apply(..., dialogue_mode="auto", normalize_dialogue=True,
   dialogue_target_lufs=-16.0, base_gain_db=-18.0, duck_gain_db=-30.0,
   generate_review_html=True)`; confira `target_reached` (warning
   `dialogue_lufs_target_not_reached` se `-16 LUFS` não for atingido).
5. **Motion (`vf-motion`)**: `motion_health` → `motion_render_graphic`
   (pelo menos 1 `kpi_counter`/`bar_chart` + 1 `lower_third`) →
   `motion_apply(..., generate_review_html=True)` sem `project_name`
   (default `<stem>_final.kdenlive` + `stages/`) com >= 1 gráfico em V3,
   1 `perspective_25d` e, se `[matte]` estiver disponível, 1
   `text_behind`.
6. **Validação (`vf-core`)**: `vf-core validate-project
   <saida>/<stem>_final.kdenlive --job-state <job_state_path>` →
   confira `ok == true`, `final_validation_report.json` e `CREDITS.md`.

## Entrega

Mostre o `.kdenlive` final único (`<stem>_final.kdenlive`) com V1/A1,
V2/V3/V4, A2/A3 e `.ass`; os intermediários em `stages/`; os
`review.html`/`review_audio.html`/`review_motion.html`; o
`final_validation_report.json` e o `CREDITS.md`; a tabela de licenças; e
só então pergunte se quer render opt-in via `motion_render`.
````

## File: tools/__init__.py
````python
"""Workspace-level tooling for vf-studio."""
````

## File: vf-audio/src/vf_audio/cues.py
````python
"""Deterministic music-bed and SFX cue suggestion from timeline signals."""
⋮----
_NUMBER_RE = re.compile(r"\d")
_EDITORIAL_TERMS = {
⋮----
def _sentence_text(sentence: EditedSentence) -> str
⋮----
payload = json.loads(
⋮----
anchors: list[tuple[float, float, str, str, list[str]]] = []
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
"""Suggest one music bed plus spaced SFX cues from timeline signals."""
⋮----
duration = float(transcript.edited_duration_sec)
⋮----
music = AudioCueSuggestion(
⋮----
sentences = sorted(
⋮----
text = _sentence_text(sentence)
start = float(sentence.edited_start_sec)
⋮----
tokens = {
⋮----
video_track = next(
⋮----
fps_num = base_timeline.profile.fps_num
fps_den = base_timeline.profile.fps_den
⋮----
moment = clip.timeline_in_frame * fps_den / fps_num
⋮----
accepted: list[tuple[float, float, str, str, list[str]]] = []
⋮----
start = anchor[0]
⋮----
sfx_cues = [
````

## File: vf-audio/src/vf_audio/setup_local.py
````python
"""Register vf-audio in a local OpenCode workspace, never globally."""
⋮----
class SetupError(RuntimeError)
⋮----
"""Raised when local audio registration cannot proceed safely."""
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
"""Register the vf-audio MCP server in ``target_dir/opencode.json``."""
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
existing = mcp_config.get("vf-audio")
entry: dict[str, Any] = (
environment = entry.get("environment")
⋮----
environment = dict(environment)
⋮----
environment = {}
⋮----
guide_source = _guide_source()
agents_path = target / "AGENTS.md"
guide_path = target / "VF_AUDIO_GUIDE.md"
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
parser = argparse.ArgumentParser(prog="vf-audio-setup-local")
⋮----
args = parser.parse_args(argv)
⋮----
summary = run(
````

## File: vf-audio/AGENTS.md
````markdown
# vf-audio v1.2.0 — Áudio free Kdenlive-first

Você opera o `vf-audio` via MCP. O padrão é **modo `2b`**: trabalhe sobre
`job_state.json` + `edited_transcript.json` e **não gere MP4**.

## Pergunta única no início

Confirme: pasta do projeto (`job_state.json`) ou vídeo avulso, se quer cama
musical e/ou SFX, pasta local curada (se houver) e se aceita crédito
(`allow_attribution`) em faixas CC-BY.

## Fluxo obrigatório

1. `audio_health`: confira FFmpeg/ffprobe, `melt_ok`, NVENC e provedores.
2. `audio_suggest_cues`: peça 1 cama musical + SFX espaçados a partir de
   ganchos, B-roll e cortes.
3. `audio_search`: busque música/SFX free em cascata e baixe só o validado.
   - `FREESOUND_API_KEY`/`JAMENDO_CLIENT_ID` são opcionais;
   - sem chaves, usa `openverse`/`wikimedia` (keyless) e `local_audio_dir`;
   - zero síntese procedural; se nada for válido, retorne `warnings`.
   - licença: sem atribuição só `CC0`/`PDM`/`Public Domain`/`local_curated`;
     `CC-BY` exige `allow_attribution=True`; `NC`/`ND` são rejeitadas;
   - música: `allow_vocals=False` (default) rejeita faixas com voz/letra.
4. `audio_apply`: envie `music`/`sfx` aprovados (ou só `normalize_dialogue`).
   - A1: ganho de diálogo para `-16 LUFS` (com teto de true peak);
     confira `true_peak_dbtp`/`effective_lufs`/`target_reached`;
   - A2: música em loop preparada em WAV 48 kHz, normalizada e com
     ducking (`base_gain_db`/`duck_gain_db`, rampas suaves sob a fala);
   - A3: SFX sincronizados com `gain_db`/fades próprios.
5. Confira `kdenlive_path`, `manifest_path`, `review_html_path`,
   `job_state_path`, `music_count`, `sfx_count` e `dialogue_gain_db`.
6. Só gere MP4 se o usuário pedir: `audio_render` (`preview`/`final`).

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

## File: vf-audio/instalar_vf_audio.bat
````batch
@echo off
setlocal
chcp 65001 >nul
for %%I in ("%~dp0..") do set "ROOT=%%~fI"
echo vf-audio v1.2.0 - wrapper do instalador unificado vf-studio
if not exist "%ROOT%\instalar_vf_studio.bat" (
    echo ERRO: pacote isolado detectado. Use o bundle vf-studio unificado.
    pause
    exit /b 1
)
call "%ROOT%\instalar_vf_studio.bat" %*
exit /b %errorlevel%
````

## File: vf-audio/preparar_pasta_vf_audio.bat
````batch
@echo off
setlocal
chcp 65001 >nul
for %%I in ("%~dp0..") do set "ROOT=%%~fI"
echo vf-audio v1.2.0 - wrapper do preparador unificado vf-studio
if not exist "%ROOT%\preparar_pasta_vf_studio.bat" (
    echo ERRO: pacote isolado detectado. Use o bundle vf-studio unificado.
    pause
    exit /b 1
)
call "%ROOT%\preparar_pasta_vf_studio.bat" %*
exit /b %errorlevel%
````

## File: vf-audio/README.md
````markdown
# vf-audio v1.2.0

Música e SFX free, ganho de diálogo `-16 LUFS`, ducking e compilação
Kdenlive-first (`2b`, sem MP4 intermediário) para o VF Studio.

## Instalação

O fluxo oficial é o instalador unificado da raiz
(`instalar_vf_studio.bat`), que instala `vf-core`, `vf-cut`, `vf-captions`,
`vf-broll` e `vf-audio`, valida os pacotes e registra todos os MCPs.

1. No Windows, execute `instalar_vf_studio.bat` na raiz do bundle.
2. Para preparar outra pasta de edição:
   ```bat
   preparar_pasta_vf_studio.bat "C:\Edicao\MeuProjeto"
   ```

## Chaves opcionais

- `FREESOUND_API_KEY` habilita o Freesound (usa `preview-hq-mp3`).
- `JAMENDO_CLIENT_ID` habilita o Jamendo para música.
- Sem chaves, a cascata usa `openverse` e `wikimedia` (keyless) e depois a
  pasta local curada (`local_audio_dir`, com licença `local_curated`).
- Nenhuma chave é gravada em `opencode.json` nem impressa em erros/logs.
- Use `providers_status()` ou `audio_health` para ver o que está disponível.

## Licenças

- Padrão (`allow_attribution=False`): só `CC0`, `PDM`, `Public Domain` e
  `local_curated`.
- Com `allow_attribution=True`: também `CC-BY`/`CC-BY-SA`, com crédito/URL no
  candidato (`attribution_required=True`) — preserve o crédito no relatório.
- Licenças `NC`/`ND` ou desconhecidas são rejeitadas nas buscas online.

## CLI

```bash
vf-audio health
vf-audio suggest-cues --job-state ./work/job_state.json --max-sfx 4
vf-audio search --query "corporate ambient" --output-dir ./audio \
  --kind music --limit 3
vf-audio search --query "whoosh" --output-dir ./audio \
  --kind sfx --local-audio-dir ./media
vf-audio apply --output-dir ./audio \
  --job-state ./work/job_state.json \
  --music ./music.json --sfx ./sfx.json
vf-audio render ./audio/projeto_audio.kdenlive ./audio/preview.mp4 --mode preview
```

`apply` **não** gera MP4. `render` é sempre opt-in e usa `melt`.

## MCP (5 tools)

- `audio_health` — FFmpeg, melt, NVENC, provedores e versões.
- `audio_suggest_cues` — cama musical + SFX a partir do timeline.
- `audio_search` — cascata free/keyless/local + download validado.
- `audio_apply` — ganho A1, ducking A2, SFX A3, manifesto e `.kdenlive`.
- `audio_render` — render opt-in via `melt`.

## Áudio

- Diálogo (A1): medição 2b para `-16 LUFS` com teto de true peak, sem render.
- Música (A2): loop + ducking determinístico sob intervalos de fala;
  preparada em WAV PCM 48 kHz estéreo normalizada para `-16 LUFS`.
- SFX (A3): sincronizados por `at_sec`, com ganho/fades próprios.
- `review_audio.html` lista contexto, licença e provedor de cada item.

## Desenvolvimento

```bash
uv sync --group dev
uv run ruff check src tests
uv run pytest -q
```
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
````

## File: vf-broll/src/vf_broll/setup_local.py
````python
"""Register vf-broll in a local OpenCode workspace, never globally."""
⋮----
class SetupError(RuntimeError)
⋮----
"""Raised when local B-roll registration cannot proceed safely."""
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
"""Register the vf-broll MCP server in ``target_dir/opencode.json``."""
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
existing = mcp_config.get("vf-broll")
entry: dict[str, Any] = (
environment = entry.get("environment")
⋮----
environment = dict(environment)
⋮----
environment = {}
⋮----
guide_source = _guide_source()
agents_path = target / "AGENTS.md"
guide_path = target / "VF_BROLL_GUIDE.md"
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
parser = argparse.ArgumentParser(prog="vf-broll-setup-local")
⋮----
args = parser.parse_args(argv)
⋮----
summary = run(
````

## File: vf-broll/AGENTS.md
````markdown
# vf-broll v1.2.0 — B-roll free Kdenlive-first

Você opera o `vf-broll` via MCP. O padrão é **modo `2b`**: trabalhe sobre
`job_state.json` + `edited_transcript.json` e **não gere MP4**.

## Pergunta única no início

Confirme: pasta do projeto (`job_state.json`) ou vídeo avulso, tema/cena,
quantidade de inserções e se aceita o fallback keyless sem chaves de API.

## Fluxo obrigatório

1. `broll_health`: confira FFmpeg/ffprobe, `melt_ok`, NVENC e provedores.
2. `broll_suggest_slots`: sugira janelas a partir do transcript; cada slot traz
   `spoken_context`, `suggested_queries` e `recommended_kind`.
3. `broll_search`: busque mídia free em cascata e baixe só o que for validado.
   - `PEXELS_API_KEY`/`PIXABAY_API_KEY` são opcionais;
   - sem chaves, usa `openverse`/`wikimedia` (keyless) e `local_media_dir`;
   - busca com retry/backoff (429/5xx), queries em inglês e relevância
     por título; imagem menor que o canvas gera `broll_image_upscaled`;
   - nunca invente mídia procedural; se nada for válido, retorne `warnings`.
4. `broll_apply`: envie os `items` aprovados com `local_path`, `start_sec`,
   `end_sec`, `kind` e `motion` (`zoom_in`, `zoom_out`, `pan_left`, `pan_right`
   ou `static`). Imagens usam Ken Burns no `qtblend`; vídeos aceitam
   `source_in_sec`.
5. Confira `kdenlive_path`, `manifest_path`, `review_html_path`,
   `job_state_path`, `placement_count` e `approved_count`.
6. Só gere MP4 se o usuário pedir: `broll_render` (`preview`/`final`).

## Regras

- **Nunca** chame `broll_render` no fluxo normal; `2b` não cria `.mp4`.
- `broll_apply` valida `100%` dos `local_path` antes de gravar e preserva
  `cut`/`captions`/outros manifestos no `job_state.json`.
- `review.html` lista contexto falado, licença e provedor; `approved=False`
  aparece na revisão mas não entra no `.kdenlive`.
- Imagem: quadrado/padrão deve cobrir o canvas; use `zoom_factor` 1.06–1.18.
- Vídeo B-roll: `source_in_sec` é clampado; vídeo inteiro < 0,2 s falha com
  `broll_video_too_short`.
- Preserve `opencode.json` local; nunca altere o config global nem grave
  chaves de API em texto.
- Em erro, use `error_code`/`fix_hint`; não apague artefatos.
- Ao terminar, mostre paths gerados, slots, licenças, provedores e se o
  render foi opt-in.
````

## File: vf-broll/instalar_vf_broll.bat
````batch
@echo off
setlocal
chcp 65001 >nul
for %%I in ("%~dp0..") do set "ROOT=%%~fI"
echo vf-broll v1.2.0 - wrapper do instalador unificado vf-studio
if not exist "%ROOT%\instalar_vf_studio.bat" (
    echo ERRO: pacote isolado detectado. Use o bundle vf-studio unificado.
    pause
    exit /b 1
)
call "%ROOT%\instalar_vf_studio.bat" %*
exit /b %errorlevel%
````

## File: vf-broll/preparar_pasta_vf_broll.bat
````batch
@echo off
setlocal
chcp 65001 >nul
for %%I in ("%~dp0..") do set "ROOT=%%~fI"
echo vf-broll v1.2.0 - wrapper do preparador unificado vf-studio
if not exist "%ROOT%\preparar_pasta_vf_studio.bat" (
    echo ERRO: pacote isolado detectado. Use o bundle vf-studio unificado.
    pause
    exit /b 1
)
call "%ROOT%\preparar_pasta_vf_studio.bat" %*
exit /b %errorlevel%
````

## File: vf-broll/README.md
````markdown
# vf-broll v1.2.0

Busca de B-roll free, revisão e compilação Kdenlive-first (`2b`, sem MP4
intermediário), com Ken Burns via `qtblend`.

## Instalação

O fluxo oficial é o instalador unificado da raiz
(`instalar_vf_studio.bat`), que instala `vf-core`, `vf-cut`, `vf-captions` e
`vf-broll`, valida os quatro e registra todos os MCPs.

1. No Windows, execute `instalar_vf_studio.bat` na raiz do bundle.
2. Para preparar outra pasta de edição:
   ```bat
   preparar_pasta_vf_studio.bat "C:\Edicao\MeuProjeto"
   ```

## Chaves opcionais

- `PEXELS_API_KEY` e `PIXABAY_API_KEY` habilitam os provedores com chave.
- Sem chaves, a cascata usa `openverse` e `wikimedia` (keyless) e depois
  `local_media_dir`. Nenhuma chave é gravada em `opencode.json` nem logada.
- Use `providers_status()` ou `broll_health` para ver o que está disponível.

## CLI

```bash
vf-broll health
vf-broll suggest-slots --job-state ./work/job_state.json
vf-broll search --query "cidade à noite" --output-dir ./broll \
  --kind image --orientation landscape --limit 5
vf-broll apply --output-dir ./broll \
  --job-state ./work/job_state.json --items ./items.json
vf-broll render ./broll/projeto_broll.kdenlive ./broll/preview.mp4 --mode preview
```

`apply` **não** gera MP4. `render` é sempre opt-in e usa `melt`.

## MCP (5 tools)

- `broll_health` — FFmpeg, melt, NVENC, provedores e versões.
- `broll_suggest_slots` — janelas de B-roll a partir do transcript.
- `broll_search` — cascata free + download validado + warnings.
- `broll_apply` — manifesto, `review.html` e `.kdenlive` cumulativo em V2/V3.
- `broll_render` — render opt-in via `melt`.

## Movimentos

- `zoom_in`, `zoom_out`, `pan_left`, `pan_right` e `static`.
- Imagens: keyframes `qtblend` (`frame_offset`, `x`, `y`, `width`, `height`,
  `opacity`, `rotation`) com `zoom_factor` entre `1.00` e `1.18`.
- Vídeos: `source_in_sec` clampado e fades configuráveis.

## Desenvolvimento

```bash
uv sync --group dev
uv run ruff check src tests
uv run pytest -q
```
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
_DANGLING_EXTENSION_SEC = 2.5
⋮----
def _fold_token(token: str) -> str
⋮----
folded = unicodedata.normalize("NFKD", token.casefold())
folded = "".join(
⋮----
def _ends_with_dangling_token(text: str) -> bool
⋮----
tokens = text.split()
⋮----
"""Extend (≤2.5 s) or retreat one sentence past a dangling ending."""
⋮----
original_end = group[-1].edited_end_sec
extended = list(group)
⋮----
retreated = list(group[:-1])
⋮----
def _sentence_text(sentence: EditedSentence) -> str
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
is_hook = start < hook_window_sec
⋮----
def _distance(first: SmartCaptionMoment, second: SmartCaptionMoment) -> float
⋮----
effective_max_moments = max(
⋮----
effective_max_moments = max_moments
candidates = _candidate_windows(
selected: list[SmartCaptionMoment] = []
⋮----
hooks = sorted(
⋮----
body = sorted(
⋮----
projected = (
````

## File: vf-captions/tests/test_captions_styles_and_smart.py
````python
_STYLE_CONTRACT: dict[str, dict[str, object]] = {
⋮----
_LONG_TEXTS = [
⋮----
sentences: list[EditedSentence] = []
⋮----
start = start_sec + index * gap_sec
end = start + sentence_sec
tokens = text.split()
share = sentence_sec / len(tokens)
words = [
⋮----
def _word_count(transcript: EditedTranscript) -> int
⋮----
def _style_line(ass_text: str, name: str) -> list[str]
⋮----
line = next(
⋮----
def test_five_elegant_styles_adapt_to_orientation() -> None
⋮----
transcript = _transcript_from_texts(
outline_colors = set()
active_scales = set()
⋮----
variants = contract["variants"]
⋮----
preset = resolve_preset(name, width, height)
⋮----
chunks = build_caption_chunks(
ass_text = render_ass(chunks)
⋮----
fields = _style_line(ass_text, name)
⋮----
scale = int(str(contract["active_scale"]))
⋮----
def test_legacy_presets_remain_available() -> None
⋮----
legacy = list_presets("all", include_legacy=True)
⋮----
editorial = resolve_preset("editorial_gold", 1920, 1080)
cinema = resolve_preset("cinema_pill", 1920, 1080)
mono = resolve_preset("mono_terminal", 1920, 1080)
⋮----
def test_first_seconds_range_contract() -> None
⋮----
transcript = _transcript_from_texts(_LONG_TEXTS)
ranges = select_first_seconds_range(
⋮----
late_only = _transcript_from_texts(
⋮----
short = _transcript_from_texts(
short_ranges = select_first_seconds_range(short)
⋮----
def test_smart_selector_hooks_gap_and_coverage() -> None
⋮----
moments = select_smart_caption_ranges(
⋮----
hooks = [moment for moment in moments if moment.is_hook]
⋮----
covered = sum(
⋮----
body = [moment for moment in moments if not moment.is_hook]
⋮----
auto_moments = select_smart_caption_ranges(
# max_moments=0 auto-scales: max(6, min(28, 180 // 35)) == 6.
⋮----
work = tmp_path / name
⋮----
video = work / "source.mp4"
⋮----
frames = max(
profile = KdenliveProfile(
asset = KdenliveAsset(
clip = KdenliveClipItem(
base = BaseTimeline(
base_path = work / "base_timeline.json"
⋮----
transcript_path = work / "edited_transcript.json"
⋮----
job = JobState(
job_path = work / "job_state.json"
⋮----
def test_pipeline_full_first_smart_and_ranges(tmp_path: Path) -> None
⋮----
job_path = _pipeline_case(tmp_path, transcript, name="job")
⋮----
full = generate_captions_project(
⋮----
full_plan = read_json_model(
⋮----
first = generate_captions_project(
⋮----
first_plan = read_json_model(
⋮----
ranges = generate_captions_project(
⋮----
ranges_plan = read_json_model(
⋮----
smart = generate_captions_project(
⋮----
smart_plan = read_json_model(
⋮----
smart_ass = Path(smart.ass_path).read_text(encoding="utf-8")
⋮----
late = _transcript_from_texts(
job_path = _pipeline_case(tmp_path, late, name="late")
⋮----
def test_pipeline_short_video_first_and_smart(tmp_path: Path) -> None
⋮----
job_path = _pipeline_case(tmp_path, transcript, name="short")
⋮----
def test_smart_moments_never_end_with_dangling_token() -> None
⋮----
moments = select_smart_caption_ranges(transcript, max_moments=4)
⋮----
def test_smart_candidate_extension_and_retreat_close_phrases() -> None
⋮----
extending = _transcript_from_texts(
candidates = _candidate_windows(
⋮----
retreating = _transcript_from_texts(
retreat_candidates = _candidate_windows(
⋮----
def test_smart_auto_scales_coverage_on_long_video() -> None
⋮----
moments = select_smart_caption_ranges(transcript, max_moments=0)
⋮----
explicit = select_smart_caption_ranges(transcript, max_moments=8)
⋮----
job_path = _pipeline_case(tmp_path, transcript, name="ranges-job")
⋮----
correction_transcript = _transcript_from_texts(
correction_job = _pipeline_case(
corrected = generate_captions_project(
corrected_plan = read_json_model(
gemini_words = [
⋮----
ass_text = Path(corrected.ass_path).read_text(encoding="utf-8")
⋮----
job_path = _pipeline_case(tmp_path, transcript, name="paths-job")
⋮----
result = generate_captions_project(
⋮----
final_path = Path(result.kdenlive_path)
⋮----
stage_path = (
⋮----
explicit = generate_captions_project(
⋮----
def test_smart_moment_rejects_invalid_bounds() -> None
````

## File: vf-captions/tests/test_captions_v11_e2e_melt.py
````python
WIDTH = 640
HEIGHT = 360
FPS = 30
⋮----
def _make_video(path: Path, *, seconds: float) -> Path
⋮----
ffmpeg = find_ffmpeg()
⋮----
share = duration / len(words)
edited_words = [
⋮----
frames = int(round(transcript.edited_duration_sec * FPS))
profile = KdenliveProfile(
asset = KdenliveAsset(
clips = [
base = BaseTimeline(
base_path = tmp_path / "base_timeline.json"
⋮----
transcript_path = tmp_path / "edited_transcript.json"
⋮----
job = JobState(
job_path = tmp_path / "job_state.json"
⋮----
raw = tmp_path / f"frame-{seconds:.2f}.rgb"
⋮----
data = np.frombuffer(raw.read_bytes(), dtype=np.uint8)
⋮----
diff = np.abs(
⋮----
def _dialogue_rows(ass_text: str) -> list[list[str]]
⋮----
def _ass_seconds(value: str) -> float
⋮----
def _render(project: Path, output: Path) -> Path
⋮----
video = _make_video(tmp_path / "last_word.mp4", seconds=3.0)
sentence = _sentence(
sentence = sentence.model_copy(
⋮----
transcript = _transcript(
job_path = _job(tmp_path, video, transcript)
output = tmp_path / "out"
result = generate_captions_project(
ass_text = Path(result.ass_path).read_text(encoding="utf-8")
rows = _dialogue_rows(ass_text)
⋮----
last_end = _ass_seconds(rows[-1][2])
⋮----
baseline = compile_envelope_kdenlive(
baseline_mp4 = _render(baseline, tmp_path / "baseline.mp4")
captions_mp4 = _render(
baseline_end = _extract_rgb(
captions_end = _extract_rgb(
⋮----
video = _make_video(tmp_path / "modes.mp4", seconds=40.0)
starts = (0.0, 8.0, 16.0, 24.0, 32.0)
sentences = [
transcript = _transcript(video, sentences, duration=40.0)
⋮----
first = generate_captions_project(
⋮----
smart = generate_captions_project(
⋮----
smart_ass = Path(smart.ass_path).read_text(encoding="utf-8")
⋮----
first_mp4 = _render(
smart_mp4 = _render(
⋮----
def changed(rendered: Path, seconds: float) -> float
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
def load_workspace_env(search_from: Path | None = None) -> list[str]
⋮----
"""Load the first ``.env`` found, filling only absent/empty values.

    Returns the names of the keys that were actually set (never values).
    """
⋮----
env_path = directory / ".env"
⋮----
loaded: list[str] = []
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

## File: vf-core/pyproject.toml
````toml
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project]
name = "vf-core"
version = "1.1.0"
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
acronym = len(trimmed) == 1 and trimmed[0].group().isupper()
qualifies = (
⋮----
surface = " ".join(match.group() for match in trimmed)
key = " ".join(_normalize_tokens(surface))
⋮----
run: list[re.Match[str]] = []
⋮----
surface_token = match.group()
capitalized = surface_token[:1].isupper() and any(
⋮----
run = []
⋮----
surfaces: dict[str, str] = {}
⋮----
normalized = _normalize_tokens(match.group())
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
payload = _plan_impl(
⋮----
targets: list[ExportTarget] | None = (
payload = _export_impl(
⋮----
error_code = (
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
upper = len(clip.words) if allow_end else len(clip.words) - 1
⋮----
"""Sync/drop suggested trim fields so they match ``clip.words``.

    Every suggested word index is checked against the target clip and
    its ``expected_*_word`` is rewritten from the real word text, so a
    suggestion can never surface as ``trim_word_mismatch`` downstream.
    Invalid trim fields (or the whole trim when nothing valid remains)
    are removed; non-trim keys such as ``drop_clip_ids`` are kept.
    """
⋮----
validated: dict[str, object] = dict(action)
has_trim = any(
⋮----
raw_clip_id = validated.get("clip_id")
clip = (
⋮----
clips_by_id.get(raw_clip_id)  # type: ignore[arg-type]
⋮----
start_index = _valid_word_index(
⋮----
end_index = _valid_word_index(
⋮----
raw_ranges = validated.get("excise_ranges")
⋮----
ranges: list[dict[str, object]] = []
⋮----
range_start = _valid_word_index(
range_end = _valid_word_index(
⋮----
cleaned = dict(raw_range)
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
⋮----
validated_action = _validate_suggested_action(
⋮----
residual = residual.model_copy(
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

## File: vf-motion/src/vf_motion/__init__.py
````python
"""Web Animation alpha graphics and Kdenlive motion projects."""
⋮----
__version__ = "1.1.0"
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
graphic_parser = subparsers.add_parser("render-graphic")
⋮----
scroll_parser = subparsers.add_parser("capture-web-scroll")
⋮----
apply_parser = subparsers.add_parser("apply")
⋮----
render_parser = subparsers.add_parser("render")
⋮----
args = parser.parse_args(argv)
⋮----
params = _read_json(args.params)
⋮----
items = _read_json(args.items)
````

## File: vf-motion/src/vf_motion/mcp_server.py
````python
"""FastMCP server for Web Animation motion graphics."""
⋮----
mcp = FastMCP("vf-motion", version=__version__)
⋮----
_TEMPLATE_KINDS: tuple[MotionTemplateKind, ...] = (
⋮----
_TEMPLATE_EXAMPLES: dict[str, dict[str, Any]] = {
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
browser = find_windows_browser()
⋮----
def run_self_check() -> dict[str, Any]
⋮----
"""Return the health payload used by installers and setup_local."""
⋮----
@tool_guard
def motion_health_impl(work_dir: str = "") -> dict[str, Any]
⋮----
"""Report FFmpeg, melt, NVENC, browser, Playwright and matte."""
⋮----
@mcp.tool
def motion_health(work_dir: str = "") -> dict[str, Any]
⋮----
@tool_guard
def motion_templates_impl() -> dict[str, Any]
⋮----
"""List the six Web Animation templates and example parameters."""
⋮----
@mcp.tool
def motion_templates() -> dict[str, Any]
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
"""Apply motion items to a cumulative Kdenlive project."""
result = apply_motion_project(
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

## File: vf-motion/src/vf_motion/models.py
````python
"""Pydantic contracts for vf-motion."""
⋮----
MotionTemplateKind = Literal[
MotionPlacementKind = Literal[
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
class MotionPlacement(BaseModel)
⋮----
asset_id: str = Field(pattern=r"^[a-zA-Z0-9_-]{1,64}$")
kind: MotionPlacementKind
⋮----
local_path: str = ""
template: MotionTemplateKind | None = None
⋮----
duration_sec: float = Field(default=0.0, ge=0.0)
preset: str = ""
⋮----
text: str = ""
⋮----
source_start_sec: float = Field(default=0.0, ge=0.0)
url: str = ""
⋮----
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
class MotionApplyResult(BaseModel)
⋮----
output_dir: str = ""
kdenlive_path: str = ""
manifest_path: str = ""
review_html_path: str = ""
job_state_path: str = ""
placement_count: int = Field(default=0, ge=0)
approved_count: int = Field(default=0, ge=0)
warnings: list[str] = Field(default_factory=list)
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
frames = probe.total_frames or max(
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
⋮----
assets_dir = output / "assets" / "motion"
⋮----
entries: list[AssetEntry] = []
review_items: list[ReviewItem] = []
used_ids: set[str] = set()
⋮----
uid = _unique_id(placement.asset_id, used_ids)
duration = float(placement.end_sec - placement.start_sec)
⋮----
render_duration = (
dest = assets_dir / f"{uid}.webm"
probe = _render_graphic(
⋮----
corners = (
suffix = local.suffix.lower()
⋮----
kind: Literal["image", "video"] = "image"
meta: dict[str, Any] = {
review_kind: Literal["video", "image"] = "image"
⋮----
kind = "video"
review_kind = "video"
⋮----
probe = probe_media(local)
⋮----
meta = {
⋮----
scroll_dest = assets_dir / f"{uid}.mp4"
scroll_probe = capture_web_scroll_mp4(
⋮----
else:  # text_behind
sign_dest = assets_dir / f"{uid}_sign.webm"
sign_probe = _render_graphic(
presenter_dest = assets_dir / f"{uid}_presenter.webm"
source_segments = map_edited_window_to_source(
⋮----
presenter_probe = (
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
manifest_path = output / "manifests" / "motion.json"
⋮----
review_path: Path | None = None
⋮----
review_path = build_review_html(
⋮----
"""Render a motion .kdenlive to MP4 explicitly through melt."""
project = Path(kdenlive_path)
output = (
````

## File: vf-motion/src/vf_motion/renderer.py
````python
"""Frame-by-frame alpha WebM rendering via the local system browser."""
⋮----
"""Return fixed 2.5D corner presets (tilt_left / tilt_right)."""
⋮----
def _webm_has_alpha(path: Path) -> bool
⋮----
"""Decode one frame with libvpx (native VP9 decoder drops alpha)."""
⋮----
probe = probe_media(path)
⋮----
ffmpeg = find_ffmpeg()
completed = subprocess.run(
⋮----
expected = probe.width * probe.height * 4
raw = completed.stdout[:expected]
⋮----
alpha = raw[3::4]
⋮----
def _launch_browser(playwright: object, executable: Path) -> object
⋮----
chromium = playwright.chromium  # type: ignore[attr-defined]
⋮----
"""Render via worker thread when called inside an event loop."""
⋮----
"""Render HTML frames to an atomic VP9 yuva420p WebM with real alpha."""
browser_path = find_windows_browser()
⋮----
dest = Path(output_webm).expanduser()
⋮----
dest = dest.with_suffix(".webm")
⋮----
temporary = dest.with_name(
total_frames = max(1, int(round(duration_sec * fps)))
⋮----
process: subprocess.Popen[bytes] | None = None
⋮----
browser = _launch_browser(playwright, browser_path)
⋮----
page = browser.new_page(
⋮----
process = subprocess.Popen(
⋮----
png = page.screenshot(
⋮----
stderr = process.stderr.read() if process.stderr else b""
return_code = process.wait(timeout=300)
⋮----
probe = probe_media(temporary)
⋮----
"""Capture scrolling via worker thread inside event loops."""
⋮----
"""Capture a scrolling web page screenshot sequence to MP4."""
⋮----
dest = Path(output_mp4).expanduser()
⋮----
dest = dest.with_suffix(".mp4")
⋮----
moment = frame / float(fps)
⋮----
png = page.screenshot(type="png")
````

## File: vf-motion/src/vf_motion/setup_local.py
````python
"""Register vf-motion in a local OpenCode workspace, never globally."""
⋮----
class SetupError(RuntimeError)
⋮----
"""Raised when local motion registration cannot proceed safely."""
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
"""Register the vf-motion MCP server in ``target_dir/opencode.json``."""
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
existing = mcp_config.get("vf-motion")
entry: dict[str, Any] = (
environment = entry.get("environment")
⋮----
environment = dict(environment)
⋮----
environment = {}
⋮----
guide_source = _guide_source()
agents_path = target / "AGENTS.md"
guide_path = target / "VF_MOTION_GUIDE.md"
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
parser = argparse.ArgumentParser(prog="vf-motion-setup-local")
⋮----
args = parser.parse_args(argv)
⋮----
summary = run(
````

## File: vf-motion/src/vf_motion/subject_matte.py
````python
"""Presenter foreground alpha extraction for text-behind effects."""
⋮----
SegmentFrameFn = Callable[[np.ndarray], Any]
⋮----
def _default_segment_fn() -> SegmentFrameFn
⋮----
session = rembg.new_session("u2net_human_seg")
⋮----
def segment(frame_rgb: np.ndarray) -> np.ndarray
⋮----
result = rembg.remove(
⋮----
array = np.asarray(image.convert("RGBA"))
⋮----
array = np.asarray(result.convert("RGBA"))
⋮----
array = np.asarray(result)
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
image = image.resize((shape[1], shape[0]))
array = np.asarray(image)
⋮----
scaled = np.clip(array.astype(np.float64), 0.0, 1.0)
array = (scaled * 255).astype(np.uint8)
⋮----
rgb = np.asarray(image.convert("RGB"))
alpha = _normalize_alpha(
⋮----
alpha_image = Image.fromarray(alpha).filter(
alpha = np.asarray(alpha_image)
rgba = np.dstack([rgb, alpha]).astype(np.uint8)
⋮----
probe = probe_media(temporary)
⋮----
"""Render only [start, start+duration] of the presenter with alpha."""
⋮----
source = Path(source_video).expanduser()
⋮----
segment = (
dest = Path(output_webm).expanduser()
⋮----
dest = dest.with_suffix(".webm")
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
frame_files: list[Path] = []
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
def _number(value: Any, default: float = 0.0) -> float
⋮----
_PORTRAIT_CSS = """
⋮----
portrait = height > width
stage_class = "stage portrait" if portrait else "stage"
extra_css = _PORTRAIT_CSS if portrait else ""
⋮----
def _kpi_counter(params: dict[str, Any]) -> tuple[str, str]
⋮----
value_from = _number(params.get("value_from"), 0.0)
value_to = _number(params.get("value_to"), 0.0)
accent = _safe_color(params.get("accent_color"))
decimals = 0 if float(value_to).is_integer() else 2
body = (
script = (
⋮----
def _bar_chart(params: dict[str, Any]) -> tuple[str, str]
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
def _lower_third(params: dict[str, Any], duration: float) -> tuple[str, str]
⋮----
def _news_card(params: dict[str, Any]) -> tuple[str, str]
⋮----
def _kinetic_title(params: dict[str, Any]) -> tuple[str, str]
⋮----
def _callout_box(params: dict[str, Any]) -> tuple[str, str]
⋮----
position = str(params.get("position") or "top_right")
⋮----
position = "top_right"
⋮----
"""Render one deterministic offline HTML template document."""
values: dict[str, Any] = dict(params or {})
````

## File: vf-motion/tests/test_motion_phase1_templates_and_render.py
````python
ROOT = Path(__file__).resolve().parents[1]
_ALLOWED_THIRD_PARTY = {
⋮----
_ALL_KINDS: list[MotionTemplateKind] = [
⋮----
_VALID_PARAMS: dict[str, dict] = {
⋮----
def test_motion_isolated_from_sibling_packages() -> None
⋮----
source_dir = Path(vf_motion.__file__).parent
⋮----
tree = ast.parse(path.read_text(encoding="utf-8"))
⋮----
modules: list[str] = []
⋮----
modules = [alias.name for alias in node.names]
⋮----
modules = [node.module]
⋮----
top = module.split(".", 1)[0]
⋮----
def test_all_templates_offline_with_virtual_clock() -> None
⋮----
html = render_template(
⋮----
def test_templates_are_responsive_portrait_9x16() -> None
⋮----
portrait = render_template(
⋮----
landscape = render_template(
⋮----
html_content = render_template(
output = tmp_path / "kpi_portrait.webm"
probe = render_html_alpha_webm(
⋮----
frame = _extract_png_rgba(output, 0.5, tmp_path)
⋮----
def test_template_escapes_xss_text() -> None
⋮----
def test_graphic_spec_validation() -> None
⋮----
spec = MotionGraphicSpec(
⋮----
"nope",  # type: ignore[arg-type]
⋮----
def test_perspective_presets() -> None
⋮----
left = perspective_preset_corners("tilt_left")
right = perspective_preset_corners("tilt_right")
⋮----
custom = Perspective25DSpec(preset="custom", corners=left)
⋮----
ffmpeg = find_ffmpeg()
raw = tmp_path / f"alpha-{seconds:.2f}.png"
⋮----
def test_render_html_alpha_webm_real_browser(tmp_path: Path) -> None
⋮----
output = tmp_path / "kpi.webm"
⋮----
# ffprobe reports yuv420p + alpha_mode=1 for VP9a; alpha is
# verified by decoding with libvpx in _extract_png_rgba below
⋮----
early = _extract_png_rgba(output, 0.2, tmp_path)
late = _extract_png_rgba(output, 1.2, tmp_path)
⋮----
diff = np.abs(
⋮----
def _make_blue_video(path: Path) -> Path
⋮----
def test_foreground_matte_with_segment_fn(tmp_path: Path) -> None
⋮----
video = _make_blue_video(tmp_path / "presenter.mp4")
⋮----
def segment(frame: np.ndarray) -> np.ndarray
⋮----
mask = np.zeros(frame.shape[:2], dtype=np.uint8)
⋮----
output = tmp_path / "foreground.webm"
probe = render_foreground_alpha_webm(
⋮----
frame = _extract_png_rgba(output, 0.2, tmp_path)
⋮----
video = _make_blue_video(tmp_path / "presenter2.mp4")
````

## File: vf-motion/tests/test_motion_phase2_kdenlive_and_mcp.py
````python
ROOT = Path(__file__).resolve().parents[1]
WIDTH = 1280
HEIGHT = 720
FPS = 30
⋮----
ffmpeg = find_ffmpeg()
⋮----
def _write_ass(path: Path) -> Path
⋮----
def _job(tmp_path: Path, video: Path) -> Path
⋮----
work = tmp_path / "job"
⋮----
clip = KdenliveClipItem(
base = BaseTimeline(
base_path = work / "base_timeline.json"
⋮----
words = [
transcript = EditedTranscript(
transcript_path = work / "edited_transcript.json"
⋮----
ass = _write_ass(work / "captions.ass")
captions = StageManifest(
captions_path = work / "manifests" / "captions.json"
⋮----
broll_file = _make_video(
broll = StageManifest(
broll_path = work / "manifests" / "broll.json"
⋮----
audio_file = work / "music_dummy.wav"
⋮----
audio_manifest = StageManifest(
audio_path = work / "manifests" / "audio.json"
⋮----
job = JobState(
job_path = work / "job_state.json"
⋮----
def _fake_segment(frame: np.ndarray) -> np.ndarray
⋮----
mask = np.zeros((height, width), dtype=np.uint8)
⋮----
raw = tmp_path / f"frame-{seconds:.2f}.rgb"
⋮----
data = np.frombuffer(raw.read_bytes(), dtype=np.uint8)
⋮----
video = _make_video(tmp_path / "base.mp4")
green_image = tmp_path / "green.png"
⋮----
job_path = _job(tmp_path, video)
output = tmp_path / "motion out"
result = apply_motion_project(
⋮----
review = Path(result.review_html_path).read_text(encoding="utf-8")
⋮----
job = read_json_model(Path(result.job_state_path), JobState)
⋮----
preserved = read_json_model(
⋮----
manifest = read_json_model(
⋮----
by_z = {}
⋮----
root = ET.parse(result.kdenlive_path).getroot()
services = {
⋮----
report = validate_kdenlive_file(Path(result.kdenlive_path))
⋮----
rendered = render_motion_kdenlive(
graphic_frame = _extract_rgb(
card_region = graphic_frame[600:690, 60:320].astype(float)
⋮----
outside_card = graphic_frame[10, 640].astype(int)
⋮----
perspective_frame = _extract_rgb(
center = perspective_frame[360, 640].astype(int)
⋮----
behind_frame = _extract_rgb(
presenter_center = behind_frame[360, 640].astype(int)
⋮----
yellow = (
⋮----
def test_mcp_tools_templates_render_and_errors(tmp_path: Path) -> None
⋮----
async def _run() -> tuple[dict, dict, dict, dict]
⋮----
tools = await client.list_tools()
⋮----
templates = await client.call_tool("motion_templates", {})
unknown = await client.call_tool(
health = await client.call_tool("motion_health", {})
⋮----
async def _render() -> dict
⋮----
rendered = await client.call_tool(
⋮----
rendered = asyncio.run(_render())
⋮----
def test_mcp_apply_structured_errors(tmp_path: Path) -> None
⋮----
video = _make_video(tmp_path / "base.mp4", seconds=6.0)
⋮----
async def _run() -> tuple[dict, dict]
⋮----
empty = await client.call_tool(
out_of_bounds = await client.call_tool(
⋮----
# duration 4s window itself is within matte limit; timeline bounds
# (end 9 > edited 6) must be reported as out of bounds by pipeline
⋮----
def test_cli_health_templates_subprocess() -> None
⋮----
health = subprocess.run(
⋮----
health_payload = json.loads(health.stdout)
⋮----
templates = subprocess.run(
⋮----
templates_payload = json.loads(templates.stdout)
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
entry = persisted["mcp"]["vf-motion"]
⋮----
global_dir = home / ".config" / "opencode"
⋮----
def test_wrappers_agents_and_readme_contract() -> None
⋮----
install_wrapper = (ROOT / "instalar_vf_motion.bat").read_text(
prepare_wrapper = (
agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
readme = (ROOT / "README.md").read_text(encoding="utf-8")
⋮----
def _make_red_blue_video(path: Path) -> Path
⋮----
def _job_2b(tmp_path: Path, video: Path) -> Path
⋮----
work = tmp_path / "job2b"
⋮----
# Edited: [0,2) shows source red [0,2); [2,6) shows source blue
# [4,8). Edited-as-source sampling of [2,4] would be red.
clips = [
⋮----
video = _make_red_blue_video(tmp_path / "base2b.mp4")
job_path = _job_2b(tmp_path, video)
⋮----
sign_asset = manifest.assets[0]
⋮----
frame = _extract_rgb(Path(rendered.output_path), 3.0, tmp_path)
center = frame[HEIGHT // 2, WIDTH // 2].astype(int)
# Presenter matte at edited t=1.0 local must come from the blue
# source segment [4,6], not the red edited-as-source [2,4].
⋮----
def test_web_scroll_invalid_url_fails_closed(tmp_path: Path) -> None
⋮----
payload = mcp_server.motion_capture_web_scroll_impl(
⋮----
def _write_tall_page(path: Path) -> Path
⋮----
def _serve_page(tmp_path: Path) -> tuple[object, str]
⋮----
server = http.server.ThreadingHTTPServer(
thread = threading.Thread(target=server.serve_forever, daemon=True)
⋮----
url = f"http://127.0.0.1:{server.server_address[1]}/page.html"
⋮----
def test_web_scroll_capture_real_browser(tmp_path: Path) -> None
⋮----
server.shutdown()  # type: ignore[attr-defined]
⋮----
@pytest.mark.integration
def test_pipeline_web_scroll_kind(tmp_path: Path) -> None
⋮----
asset = manifest.assets[0]
````

## File: vf-motion/AGENTS.md
````markdown
# vf-motion v1.1.0 — Web Animation Kdenlive-first

Você opera o `vf-motion` via MCP. Trabalhe sobre `job_state.json` +
`edited_transcript.json` (modo `2b`) e **não gere MP4** no fluxo normal.

## Pergunta única no início

Confirme: pasta do projeto (`job_state.json`) ou vídeo avulso, quais
gráficos/efeitos entram (template, 2.5D, texto atrás), janelas e mídia
local para perspectiva.

## Fluxo obrigatório

1. `motion_health`: confira FFmpeg/ffprobe, `melt_ok`, NVENC, browser
   local, Playwright, extra `[matte]` e `frei0r.c0rners`.
2. `motion_templates`: escolha entre `kpi_counter`, `bar_chart`,
   `lower_third`, `news_card`, `kinetic_title`, `callout_box`.
3. `motion_render_graphic` (opcional): gere só o asset WebM VP9 com alfa
   real a partir de template + params, para conferir antes de aplicar.
   `motion_capture_web_scroll`: capture uma página rolando para MP4.
4. `motion_apply`: aplique os itens ao envelope cumulativo:
   - `kind="graphic"`: Web Animation transparente (`z_hint=20`, sobre V1);
   - `kind="perspective_25d"`: mídia com `corners` 2.5D (`z_hint=15`);
   - `kind="web_scroll"`: captura rolando (`url`, `z_hint=20`);
   - `kind="text_behind"`: letreiro (`z_hint=20`) + apresentador recortado
     com alfa (`z_hint=30`) — janela de no máximo 8 s, exige `[matte]`.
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

## File: vf-motion/instalar_vf_motion.bat
````batch
@echo off
setlocal
chcp 65001 >nul
for %%I in ("%~dp0..") do set "ROOT=%%~fI"
echo vf-motion v1.1.0 - wrapper do instalador unificado vf-studio
if not exist "%ROOT%\instalar_vf_studio.bat" (
    echo ERRO: pacote isolado detectado. Use o bundle vf-studio unificado.
    pause
    exit /b 1
)
call "%ROOT%\instalar_vf_studio.bat" %*
exit /b %errorlevel%
````

## File: vf-motion/preparar_pasta_vf_motion.bat
````batch
@echo off
setlocal
chcp 65001 >nul
for %%I in ("%~dp0..") do set "ROOT=%%~fI"
echo vf-motion v1.1.0 - wrapper do preparador unificado vf-studio
if not exist "%ROOT%\preparar_pasta_vf_studio.bat" (
    echo ERRO: pacote isolado detectado. Use o bundle vf-studio unificado.
    pause
    exit /b 1
)
call "%ROOT%\preparar_pasta_vf_studio.bat" %*
exit /b %errorlevel%
````

## File: vf-motion/pyproject.toml
````toml
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project]
name = "vf-motion"
version = "1.1.0"
description = "Web Animation alpha graphics and Kdenlive motion for VF Studio"
requires-python = ">=3.11"
dependencies = [
    "fastmcp>=2.12,<3",
    "numpy>=1.26",
    "pillow>=10",
    "playwright>=1.48",
    "pydantic>=2.8",
    "vf-core",
]

[project.optional-dependencies]
matte = [
    "onnxruntime>=1.19",
    "rembg>=2.0",
]

[dependency-groups]
dev = [
    "pytest>=8.3",
    "ruff>=0.8",
]

[project.scripts]
vf-motion = "vf_motion.cli:main"
vf-motion-mcp = "vf_motion.mcp_server:main"

[tool.uv.sources]
vf-core = { path = "../vf-core", editable = true }

[tool.hatch.build.targets.wheel]
packages = ["src/vf_motion"]

[tool.hatch.build.targets.wheel.force-include]
"AGENTS.md" = "vf_motion/AGENTS.md"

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
known-first-party = ["vf_motion"]
````

## File: vf-motion/README.md
````markdown
# vf-motion v1.1.0

Gráficos Web Animation com alfa real, perspectiva 2.5D e Texto Atrás do
Apresentador, compilados cumulativamente no `.kdenlive` em modo
Kdenlive-first (`2b`, sem MP4 intermediário).

## Instalação

O fluxo oficial é o instalador unificado da raiz
(`instalar_vf_studio.bat`), que instala `vf-core`, `vf-cut`, `vf-captions`,
`vf-broll`, `vf-audio`, `vf-shorts` e `vf-motion`, valida os pacotes e
registra os MCPs.

1. No Windows, execute `instalar_vf_studio.bat` na raiz do bundle.
2. Para preparar outra pasta de edição:
   ```bat
   preparar_pasta_vf_studio.bat "C:\Edicao\MeuProjeto"
   ```

O render de templates usa o Edge/Chrome já instalado via Playwright (sem
baixar Chromium). O recorte de apresentador é opcional:
`uv sync --extra matte` instala `rembg`/`onnxruntime`.

## CLI

```bash
vf-motion health
vf-motion templates
vf-motion render-graphic --output-dir ./motion --template kpi_counter \
  --params '{"value_to": 42, "label": "receita"}' --name kpi_01
vf-motion apply --output-dir ./motion \
  --job-state ./work/job_state.json --items ./items.json
vf-motion render ./motion/projeto_motion.kdenlive ./motion/preview.mp4 --mode preview
```

`apply` **não** gera MP4. `render` é sempre opt-in e usa `melt`.

## MCP (5 tools)

- `motion_health` — FFmpeg, melt, NVENC, browser, Playwright e matte.
- `motion_templates` — os 6 templates com parâmetros e exemplos.
- `motion_render_graphic` — gera um WebM VP9 transparente isolado.
- `motion_apply` — gráficos V3, 2.5D e texto atrás (V3+V4) no envelope.
- `motion_render` — render opt-in via `melt`.

## Efeitos

- Gráficos (`kpi_counter`, `bar_chart`, `lower_third`, `news_card`,
  `kinetic_title`, `callout_box`): WebM VP9 `yuva420p` com alfa real,
  renderizado frame a frame pelo relógio determinístico `__vfSetTime`.
- 2.5D: presets `tilt_left`/`tilt_right` via `frei0r.c0rners`.
- Texto Atrás do Apresentador: letreiro atrás do apresentador recortado
  (janela ≤ 8 s) com máscara suavizada.

## Desenvolvimento

```bash
uv sync --group dev
uv run ruff check src tests
uv run pytest -q
```
````

## File: vf-shorts/src/vf_shorts/__init__.py
````python
"""9:16 Shorts projects with face tracking and split-screen."""
⋮----
__version__ = "1.1.0"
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
render_parser = subparsers.add_parser("render")
⋮----
args = parser.parse_args(argv)
````

## File: vf-shorts/src/vf_shorts/face_tracker.py
````python
"""OpenCV Haar speaker tracking and smoothed cover-crop keyframes."""
⋮----
DEADZONE_FRAC = 0.09
EMA_ALPHA = 0.25
MAX_KEYFRAMES = 25
⋮----
def _load_detector() -> tuple[Any, str] | None
⋮----
cascade_path = os.path.join(
cascade = cv2.CascadeClassifier(cascade_path)
⋮----
ffmpeg = find_ffmpeg()
⋮----
points: list[FaceTrackPoint] = []
⋮----
frames_dir = Path(raw)
⋮----
frame_files = sorted(frames_dir.glob("frame*.png"))
⋮----
image = cv2.imread(str(frame_path))
⋮----
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
faces = cascade.detectMultiScale(
⋮----
"""Detect the largest frontal face per sampled frame (2 fps)."""
⋮----
source = Path(video_path).expanduser()
⋮----
detector = _load_detector()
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
"""Track faces over real source segments, in edited (Short) time.

    Each segment (as returned by
    ``vf_core.envelope.map_edited_window_to_source``) is sampled at its
    *source* interval and points are remapped to
    ``[edited_start, edited_start + duration]``, so mode ``2b`` cuts
    stay frame-synchronized with the sliced Short timeline.
    """
⋮----
edited_cursor = 0.0
⋮----
values = _segment_values(segment)
⋮----
edited_start = edited_cursor if seg_edited is None else seg_edited
⋮----
edited_cursor = edited_start + seg_duration
⋮----
scale = max(
rect_w = int(round(source_width * scale))
rect_h = int(round(source_height * scale))
desired_x = int(round(target_width / 2.0 - anchor_cx * rect_w))
desired_y = int(round(target_height / 2.0 - anchor_cy * rect_h))
x = max(target_width - rect_w, min(0, desired_x))
y = max(target_height - rect_h, min(0, desired_y))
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

## File: vf-shorts/src/vf_shorts/hook_selector.py
````python
"""Deterministic viral-hook window suggestion for Shorts."""
⋮----
_NUMBER_RE = re.compile(r"\d")
_UPPER_RE = re.compile(r"\b[A-Z]{2,}\b")
_EDITORIAL_TERMS = {
_SCREEN_TERMS = {
⋮----
_DANGLING_END_TOKENS = frozenset(
⋮----
def _ends_with_dangling_token(text: str) -> bool
⋮----
tokens = text.split()
⋮----
folded = unicodedata.normalize("NFKD", tokens[-1].casefold())
folded = "".join(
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
selected: list[ShortHookCandidate] = []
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

## File: vf-shorts/src/vf_shorts/models.py
````python
"""Pydantic contracts for vf-shorts."""
⋮----
ShortLayout = Literal["full_face", "split_screen"]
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
````

## File: vf-shorts/src/vf_shorts/pipeline.py
````python
"""9:16 Shorts pipeline: slicing, face-tracked cover and split-screen."""
⋮----
_IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp"}
_VIDEO_EXTENSIONS = {".mp4", ".webm", ".mov", ".m4v"}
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
temporary = dest.with_name(
⋮----
fitted = ImageOps.fit(
⋮----
def _sanitize_name(raw: str) -> str
⋮----
cleaned = re.sub(r"[^A-Za-z0-9_-]+", "-", raw).strip("-_")
⋮----
"""Create a 9:16 Short envelope project without generating MP4."""
⋮----
output = Path(output_dir)
bottom_path: Path | None = None
⋮----
bottom_path = Path(bottom_media_path).expanduser()
⋮----
bottom_path = Path.cwd() / bottom_path
⋮----
bottom_path = bottom_path.resolve()
subtitle_path: Path | None = None
⋮----
subtitle_path = Path(subtitle_ass_path).expanduser()
⋮----
subtitle_path = Path.cwd() / subtitle_path
⋮----
subtitle_path = subtitle_path.resolve()
⋮----
transcript: EditedTranscript
base: BaseTimeline
source_video: Path
original_job: JobState | None = None
⋮----
original_job_path = Path(job_state_path).expanduser()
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
points: list[FaceTrackPoint] = []
⋮----
source_segments = map_edited_window_to_source(
points = track_speaker_centers_from_segments(
⋮----
video_tracks = [
⋮----
global_keyframes = build_smoothed_crop_keyframes(
new_tracks: list[KdenliveTrackSpec] = []
⋮----
clips = [
⋮----
sliced_base = sliced_base.model_copy(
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
presenter_crop = _cover_crop_spec(
top_rect = _static_rect(0, 0, int(target_width), top_h)
bottom_rect = _static_rect(
new_tracks = []
⋮----
clean_name = _sanitize_name(short_name)
⋮----
prepared_bottom = _prepare_bottom_image(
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
timeline_cursor = 0
⋮----
take = min(
⋮----
bottom_clips = [
⋮----
first_clip = video_tracks[0].clips[0] if (
bottom_source_in = (
bottom_clip = KdenliveClipItem(
⋮----
short_dir = output / clean_name
⋮----
base_path = short_dir / f"{clean_name}_base_timeline.json"
transcript_out = short_dir / f"{clean_name}_edited_transcript.json"
job_path_out = short_dir / f"{clean_name}_job_state.json"
kdenlive_path = short_dir / f"{clean_name}.kdenlive"
⋮----
manifests: dict[str, str] = {}
completed = ["shorts"]
⋮----
captions_manifest = StageManifest(
captions_path = short_dir / "manifests" / "captions.json"
⋮----
job = JobState(
⋮----
"""Render a Short .kdenlive to MP4 explicitly through melt."""
project = Path(kdenlive_path)
output = (
````

## File: vf-shorts/src/vf_shorts/setup_local.py
````python
"""Register vf-shorts in a local OpenCode workspace, never globally."""
⋮----
class SetupError(RuntimeError)
⋮----
"""Raised when local shorts registration cannot proceed safely."""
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
"""Register the vf-shorts MCP server in ``target_dir/opencode.json``."""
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
existing = mcp_config.get("vf-shorts")
entry: dict[str, Any] = (
environment = entry.get("environment")
⋮----
environment = dict(environment)
⋮----
environment = {}
⋮----
guide_source = _guide_source()
agents_path = target / "AGENTS.md"
guide_path = target / "VF_SHORTS_GUIDE.md"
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
parser = argparse.ArgumentParser(prog="vf-shorts-setup-local")
⋮----
args = parser.parse_args(argv)
⋮----
summary = run(
````

## File: vf-shorts/tests/test_shorts_phase1_hooks_and_tracker.py
````python
ROOT = Path(__file__).resolve().parents[1]
_ALLOWED_THIRD_PARTY = {
⋮----
tokens = text.split()
share = (end - start) / len(tokens)
words = [
⋮----
def test_shorts_isolated_from_sibling_packages() -> None
⋮----
source_dir = Path(vf_shorts.__file__).parent
⋮----
tree = ast.parse(path.read_text(encoding="utf-8"))
⋮----
modules: list[str] = []
⋮----
modules = [alias.name for alias in node.names]
⋮----
modules = [node.module]
⋮----
top = module.split(".", 1)[0]
⋮----
def test_suggest_short_hooks_long_video() -> None
⋮----
texts = [
sentences = [
transcript = _transcript(sentences, duration=180.0)
hooks = suggest_short_hooks(transcript, max_hooks=5)
⋮----
def test_suggest_short_hooks_short_videos() -> None
⋮----
short = _transcript(
hooks = suggest_short_hooks(short)
⋮----
# Adapted min duration (12 s) for short videos: shortest valid
# whole-sentence window wins over the whole 20 s video.
⋮----
tiny = _transcript(
⋮----
def test_smoothed_keyframes_deadzone_ema_and_cap() -> None
⋮----
jitter = [
keyframes = build_smoothed_crop_keyframes(
xs = {int(item["x"]) for item in keyframes}  # type: ignore[arg-type]
⋮----
moving = [
moving_keyframes = build_smoothed_crop_keyframes(
moving_xs = [int(item["x"]) for item in moving_keyframes]  # type: ignore[arg-type]
⋮----
int(item["x"]) >= 1080 - int(item["width"])  # type: ignore[arg-type]
⋮----
many = [
capped = build_smoothed_crop_keyframes(
offsets = [int(item["frame_offset"]) for item in capped]  # type: ignore[arg-type]
⋮----
empty = build_smoothed_crop_keyframes(
⋮----
assert int(empty[0]["width"]) > 1080  # type: ignore[arg-type]
⋮----
def _make_testsrc(path: Path) -> Path
⋮----
ffmpeg = find_ffmpeg()
⋮----
def test_track_speaker_centers_runs_on_real_video(tmp_path: Path) -> None
⋮----
video = _make_testsrc(tmp_path / "tracker.mp4")
points = track_speaker_centers(video, 0.0, 3.0)
⋮----
def _base_multi_clip() -> BaseTimeline
⋮----
profile = KdenliveProfile(
asset = KdenliveAsset(
clips = [
⋮----
def test_slice_base_timeline_and_transcript() -> None
⋮----
sliced = slice_base_timeline(_base_multi_clip(), 1.0, 3.0)
⋮----
transcript = _transcript(
sliced_transcript = slice_edited_transcript(transcript, 1.0, 3.0)
⋮----
first = sliced_transcript.sentences[0]
⋮----
second = sliced_transcript.sentences[1]
⋮----
def _make_black_then_white(path: Path) -> Path
⋮----
class _BrightnessCascade
⋮----
def empty(self) -> bool
⋮----
def detectMultiScale(self, gray, **_kwargs)
⋮----
video = _make_black_then_white(tmp_path / "bw.mp4")
⋮----
points = track_speaker_centers_from_segments(
⋮----
# White source segment (4-6s) remapped to edited [0,2]; the black
# segment contributes nothing. Sampling edited-as-source [0,4]
# would find no faces at all.
⋮----
def test_hooks_never_end_with_dangling_token() -> None
⋮----
transcript = _transcript(sentences, duration=42.0)
⋮----
def test_hooks_adapt_min_duration_on_short_video() -> None
⋮----
transcript = _transcript(sentences, duration=60.0)
⋮----
hooks = suggest_short_hooks(transcript, max_hooks=3)
````

## File: vf-shorts/tests/test_shorts_phase2_kdenlive_e2e.py
````python
WIDTH = 1280
HEIGHT = 720
FPS = 30
⋮----
ffmpeg = find_ffmpeg()
⋮----
def _transcript(video: Path) -> EditedTranscript
⋮----
words = [
⋮----
def _job(tmp_path: Path, video: Path) -> Path
⋮----
work = tmp_path / "job"
⋮----
clip = KdenliveClipItem(
base = BaseTimeline(
base_path = work / "base_timeline.json"
⋮----
transcript_path = work / "edited_transcript.json"
⋮----
job = JobState(
job_path = work / "job_state.json"
⋮----
def _write_ass(path: Path) -> Path
⋮----
raw = tmp_path / f"frame-{width}x{height}-{seconds:.2f}.rgb"
⋮----
data = np.frombuffer(raw.read_bytes(), dtype=np.uint8)
⋮----
def _xml_property(element: ET.Element, name: str) -> str
⋮----
prop = element.find(f"property[@name='{name}']")
⋮----
@pytest.mark.integration
def test_full_face_short_project_and_melt(tmp_path: Path) -> None
⋮----
video = _make_video(tmp_path / "base.mp4", color="blue")
job_path = _job(tmp_path, video)
result = create_short_project(
short_dir = tmp_path / "shorts out" / "short_01"
⋮----
report = validate_kdenlive_file(Path(result.kdenlive_path))
⋮----
root = ET.parse(result.kdenlive_path).getroot()
profile = root.find("profile")
⋮----
services = {
⋮----
rendered = render_short_kdenlive(
frame = _extract_frame(
center = frame[640, 360].astype(int)
⋮----
@pytest.mark.integration
def test_split_screen_short_project_and_melt(tmp_path: Path) -> None
⋮----
green = _make_video(tmp_path / "green.mp4", color="green")
ass = _write_ass(tmp_path / "short.ass")
⋮----
short_dir = tmp_path / "shorts out" / "short_02"
⋮----
rects = [
⋮----
top_pixel = frame[100, 360].astype(int)
bottom_pixel = frame[1100, 360].astype(int)
⋮----
def test_create_short_validation_errors(tmp_path: Path) -> None
⋮----
green = _make_video(
⋮----
sliced = _read_model(Path(result.base_timeline_path), BaseTimeline)
bottom_assets = [
⋮----
bottom_track = next(
⋮----
cursor = 0
⋮----
tiny = _make_video(
⋮----
class _BrightnessCascade
⋮----
def empty(self) -> bool
⋮----
def detectMultiScale(self, gray, **_kwargs)
⋮----
video = tmp_path / "bw.mp4"
⋮----
# Edited timeline shows white source [4,8] first, then black [0,4]:
# sampling edited-as-source would invert both windows below.
clips = [
work = tmp_path / "job2b"
⋮----
white_first = create_short_project(
⋮----
black_second = create_short_project(
````

## File: vf-shorts/tests/test_shorts_phase3_mcp_cli_setup.py
````python
ROOT = Path(__file__).resolve().parents[1]
⋮----
tokens = text.split()
share = (end - start) / len(tokens)
words = [
⋮----
def _shorts_job(tmp_path: Path) -> tuple[Path, Path]
⋮----
source = tmp_path / "source.mp4"
⋮----
texts = [
sentences = [
transcript = EditedTranscript(
transcript_path = tmp_path / "edited_transcript.json"
⋮----
clip = KdenliveClipItem(
base = BaseTimeline(
base_path = tmp_path / "base_timeline.json"
⋮----
job = JobState(
job_path = tmp_path / "job_state.json"
⋮----
def test_mcp_tools_registered_and_full_flow(tmp_path: Path) -> None
⋮----
output = tmp_path / "out"
⋮----
async def _run() -> tuple[dict, dict, dict]
⋮----
tools = await client.list_tools()
⋮----
health = await client.call_tool("shorts_health", {})
hooks = await client.call_tool(
created = await client.call_tool(
⋮----
report = validate_kdenlive_file(Path(created["kdenlive_path"]))
⋮----
def test_mcp_structured_errors(tmp_path: Path) -> None
⋮----
no_input = await client.call_tool(
no_hooks_input = await client.call_tool(
bad_bounds = await client.call_tool(
⋮----
def test_cli_health_and_suggest_subprocess(tmp_path: Path) -> None
⋮----
health = subprocess.run(
⋮----
health_payload = json.loads(health.stdout)
⋮----
suggest = subprocess.run(
⋮----
suggest_payload = json.loads(suggest.stdout)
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
entry = persisted["mcp"]["vf-shorts"]
⋮----
global_dir = home / ".config" / "opencode"
⋮----
def test_wrappers_agents_and_readme_contract() -> None
⋮----
install_wrapper = (ROOT / "instalar_vf_shorts.bat").read_text(
prepare_wrapper = (
agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
readme = (ROOT / "README.md").read_text(encoding="utf-8")
````

## File: vf-shorts/AGENTS.md
````markdown
# vf-shorts v1.1.0 — Shorts 9:16 Kdenlive-first

Você opera o `vf-shorts` via MCP. Trabalhe sobre `job_state.json` +
`edited_transcript.json` (modo `2b`) e **não gere MP4** no fluxo normal.

## Pergunta única no início

Confirme: pasta do projeto (`job_state.json`) ou vídeo avulso, janela do
Short (`start_sec`/`end_sec`) ou gancho sugerido, layout (`full_face` ou
`split_screen`) e mídia inferior/`bottom_media_path` quando aplicável.

## Fluxo obrigatório

1. `shorts_health`: confira FFmpeg/ffprobe, `melt_ok`, NVENC e OpenCV.
2. `shorts_suggest_hooks`: peça 3–5 ganchos virais (25–55 s, frases
   completas, não sobrepostos) com `recommended_layout` e score.
3. `shorts_create`: crie o projeto 9:16 do Short na própria pasta-envelope:
   - fatia `BaseTimeline` + `EditedTranscript` (tempos de fonte preservados);
   - `layout="full_face"`: apresentador em tela cheia com face tracking
     por segmentos-fonte do `BaseTimeline` (deadzone + EMA, ≤25
     keyframes `qtblend`);
   - `layout="split_screen"`: apresentador recortado na metade superior e
     `bottom_media_path` (imagem cover-cropped ou vídeo em loop até
     preencher a metade inferior, sem tela preta);
   - `subtitle_ass_path` opcional embute o `.ass` 9:16 no envelope.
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

## File: vf-shorts/instalar_vf_shorts.bat
````batch
@echo off
setlocal
chcp 65001 >nul
for %%I in ("%~dp0..") do set "ROOT=%%~fI"
echo vf-shorts v1.1.0 - wrapper do instalador unificado vf-studio
if not exist "%ROOT%\instalar_vf_studio.bat" (
    echo ERRO: pacote isolado detectado. Use o bundle vf-studio unificado.
    pause
    exit /b 1
)
call "%ROOT%\instalar_vf_studio.bat" %*
exit /b %errorlevel%
````

## File: vf-shorts/preparar_pasta_vf_shorts.bat
````batch
@echo off
setlocal
chcp 65001 >nul
for %%I in ("%~dp0..") do set "ROOT=%%~fI"
echo vf-shorts v1.1.0 - wrapper do preparador unificado vf-studio
if not exist "%ROOT%\preparar_pasta_vf_studio.bat" (
    echo ERRO: pacote isolado detectado. Use o bundle vf-studio unificado.
    pause
    exit /b 1
)
call "%ROOT%\preparar_pasta_vf_studio.bat" %*
exit /b %errorlevel%
````

## File: vf-shorts/pyproject.toml
````toml
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project]
name = "vf-shorts"
version = "1.1.0"
description = "9:16 Shorts projects with face tracking and split-screen for VF Studio"
requires-python = ">=3.11"
dependencies = [
    "fastmcp>=2.12,<3",
    "numpy>=1.26",
    "opencv-python-headless>=4.10,<5",
    "pillow>=10",
    "pydantic>=2.8",
    "vf-core",
]

[dependency-groups]
dev = [
    "pytest>=8.3",
    "ruff>=0.8",
]

[project.scripts]
vf-shorts = "vf_shorts.cli:main"
vf-shorts-mcp = "vf_shorts.mcp_server:main"

[tool.uv.sources]
vf-core = { path = "../vf-core", editable = true }

[tool.hatch.build.targets.wheel]
packages = ["src/vf_shorts"]

[tool.hatch.build.targets.wheel.force-include]
"AGENTS.md" = "vf_shorts/AGENTS.md"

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
known-first-party = ["vf_shorts"]
````

## File: vf-shorts/README.md
````markdown
# vf-shorts v1.1.0

Projetos `.kdenlive` verticais 9:16 (Shorts) a partir do envelope do vídeo
longo, em modo Kdenlive-first (`2b`, sem MP4 intermediário).

## Instalação

O fluxo oficial é o instalador unificado da raiz
(`instalar_vf_studio.bat`), que instala `vf-core`, `vf-cut`, `vf-captions`,
`vf-broll`, `vf-audio` e `vf-shorts`, valida os pacotes e registra os MCPs.

1. No Windows, execute `instalar_vf_studio.bat` na raiz do bundle.
2. Para preparar outra pasta de edição:
   ```bat
   preparar_pasta_vf_studio.bat "C:\Edicao\MeuProjeto"
   ```

## CLI

```bash
vf-shorts health
vf-shorts suggest-hooks --job-state ./work/job_state.json --max-hooks 5
vf-shorts create --output-dir ./shorts \
  --job-state ./work/job_state.json \
  --start 12 --end 52 --layout full_face --short-name short_01
vf-shorts create --output-dir ./shorts \
  --job-state ./work/job_state.json \
  --start 70 --end 110 --layout split_screen \
  --bottom-media ./broll/clipe.mp4 --subtitle ./shorts/short_02.ass \
  --short-name short_02
vf-shorts render ./shorts/short_01/short_01.kdenlive ./short_01.mp4 --mode preview
```

`create` **não** gera MP4. `render` é sempre opt-in e usa `melt`.

## MCP (4 tools)

- `shorts_health` — FFmpeg, melt, NVENC, OpenCV e versões.
- `shorts_suggest_hooks` — ganchos virais com layout recomendado.
- `shorts_create` — fatia timeline/transcript e compila o Short 9:16.
- `shorts_render` — render opt-in via `melt`.

## Modos

- `full_face`: apresentador em tela cheia 9:16 seguindo o rosto rastreado
  (Haar OpenCV, deadzone + EMA, ≤25 keyframes `qtblend`).
- `split_screen`: apresentador recortado na metade superior; metade
  inferior com `bottom_media_path` (imagem cover-cropped ou vídeo) ou
  segunda instância do vídeo original.
- Cada Short grava `<nome>_base_timeline.json`,
  `<nome>_edited_transcript.json`, `<nome>_job_state.json` e
  `<nome>.kdenlive` em `output_dir/<nome>/`.

## Desenvolvimento

```bash
uv sync --group dev
uv run ruff check src tests
uv run pytest -q
```
````

## File: .env.example
````
# Opcional: chaves de API gratuitas dos provedores keyless/parceiros.
# Copie para .env na raiz do workspace (ou da pasta do projeto) e preencha.
# Nunca commite valores reais; o loader ignora comentários e aspas externas.
PEXELS_API_KEY=
PIXABAY_API_KEY=
FREESOUND_API_KEY=
JAMENDO_CLIENT_ID=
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

## File: PLAN-vf-audio-v1.5.md
````markdown
## TL;DR

* **Objetivo:** Evoluir `vf-core` com ganho de trilha/clipe e roteamento `A1`/`A2`/`A3` no `envelope.py`, construir o pacote irmão **`vf-audio` v1.0.0** (busca free Freesound/Jamendo -> fallback keyless Openverse/Wikimedia -> pasta local curada, zero síntese procedural, medição `-16 LUFS` da fala em modo `2b`, ducking determinístico na música A2, SFX sincronizados na A3, `review.html` e `.kdenlive` cumulativo sem MP4 automático) e integrar tudo no instalador unificado `vf-studio` v1.5.0 junto com a **receita ativável de teste completo (`/teste-completo`)** cobrindo todos os MCPs instalados sobre o vídeo da pasta raiz.
* **Plano:** 6 fases em ordem sequencial (`Fase 1` -> `Fase 6`).
* **Critério global de pronto:** `ruff check src tests` e `pytest -q` com exit code `0` e `0 failed` nos 5 pacotes/alvos (`vf-core`, `vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`), `vf-audio health` retornando `"ok": true`, teste real de ganho/ducking validado via `melt.exe` + `measure_loudness()` e receita `/teste-completo` instalada e validada pelo `test_studio_setup.py`.

## Protocolo de Execução (OpenCode | DeepSeek V4.1 Flash 1017)

* Execute 1 fase por sessão limpa, respeitando estritamente a ordem numérica (`Fase 1` -> `Fase 6`).
* Leia SOMENTE os arquivos listados em `LER` e `EDITAR` da fase atual antes de editar.
* **Proibido:** tocar arquivos fora da lista; truncar código (`...`, `TODO`, `pass`, placeholders); silenciar exceções; desativar, pular ou enfraquecer testes/linters; adicionar dependências não listadas; implementar qualquer síntese procedural de áudio/SFX/música; inventar endpoints inexistentes (ex.: Pixabay Audio); mockar `ffmpeg`/`ffprobe`/`melt` nos testes de mídia (rede HTTP em testes unitários usa `httpx.MockTransport`); gerar `.mp4` automaticamente em `audio_apply`; escrever flag NVENC proibida com underscore sob `src/`; tocar no `opencode.json` global (`~/.config/opencode/` ou `%APPDATA%\opencode`); criar abstrações fora do especificado.
* **Qualidade obrigatória no escopo tocado:** funções curtas e coesas, *early returns*, DRY, tipagem estrita, remoção de código morto e imports não usados.
* **Circuit Breaker:** Execute a validação exata ao final da fase. Em falha, faça no máximo 2 tentativas de correção focada. Persistindo o erro, PARE imediatamente e retorne: arquivo, linha, causa provável e output bruto do erro.

## Fase 1: `vf-core` — Ganho de Trilha/Clipe (`kdenlive.py`), `StageManifest.meta` e Roteamento `A1`/`A2`/`A3` (`envelope.py`) [P0]

### TL;DR

Adiciona `gain_db` em `KdenliveTrackSpec`/`KdenliveClipItem`, adiciona `meta` opcional em `StageManifest` e evolui `envelope.py` para aplicar ganho na trilha de diálogo `A1` e separar `music` (`A2`) de `sfx` (`A3`), provando a atenuação real em dB via `melt.exe` + `measure_loudness()`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-core/src/vf_core/contracts.py` | Conferir definição atual de `StageManifest` e `AssetEntry` |
| LER | `vf-core/src/vf_core/kdenlive.py` | Conferir sintaxe exata atual de filtros `volume`, `KdenliveTrackSpec` e `KdenliveClipItem` |
| LER | `vf-core/src/vf_core/envelope.py` | Conferir alocação atual de trilhas de áudio e `asset_duration_frames` |
| LER | `vf-core/src/vf_core/audio.py` | Usar `measure_loudness` no teste real de ganho via `melt.exe` |
| LER | `vf-core/tests/test_core_phase2_kdenlive_and_melt.py` | Conferir fixtures reais de `melt.exe` |
| LER | `vf-core/tests/test_core_phase4_envelope.py` | Conferir testes existentes de `envelope.py` |
| EDITAR | `vf-core/src/vf_core/contracts.py` | Adicionar `meta: dict[str, Any] = Field(default_factory=dict)` em `StageManifest` |
| EDITAR | `vf-core/src/vf_core/kdenlive.py` | Adicionar `gain_db: float = Field(default=0.0, ge=-60.0, le=24.0)` em `KdenliveTrackSpec` e `KdenliveClipItem`, emitindo filtro `volume` MLT ativo na trilha e no clipe |
| EDITAR | `vf-core/src/vf_core/envelope.py` | Aplicar `manifest.meta.get("dialogue_gain_db")` na trilha `A1`, separar `kind=="music"` (`A2`) de `kind=="sfx"` (`A3`) e propagar `gain_db` + `asset_duration_frames` + `fade_in_frames`/`fade_out_frames`/`volume_keyframes` |
| EDITAR | `vf-core/tests/test_core_phase2_kdenlive_and_melt.py` | Adicionar teste real com `melt.exe` + `measure_loudness()` provando que `track.gain_db=-12.0` reduz o áudio renderizado em `12 ± 2 dB` |
| EDITAR | `vf-core/tests/test_core_phase4_envelope.py` | Adicionar testes de `dialogue_gain_db` aplicado na `A1` e separação determinística `A1` (diálogo), `A2` (música) e `A3` (SFX) preservando `V1`/`V2` e `.ass` |
| NÃO TOCAR | `vf-cut/*`, `vf-captions/*`, `vf-broll/*` | Pacotes irmãos congelados nesta fase |

**Contratos e Invariantes:**

* **`StageManifest` (`vf-core/src/vf_core/contracts.py`):** adiciona `meta: dict[str, Any] = Field(default_factory=dict)` mantendo `ConfigDict(extra="forbid")` e 100% de retrocompatibilidade com manifestos existentes.
* **`vf-core/src/vf_core/kdenlive.py`:**
* `KdenliveTrackSpec`: `gain_db: float = Field(default=0.0, ge=-60.0, le=24.0)`.
* `KdenliveClipItem`: `gain_db: float = Field(default=0.0, ge=-60.0, le=24.0)`.
* No clipe de áudio: se `clip.volume_keyframes` estiver preenchido, somar `clip.gain_db` ao `db` de cada keyframe no único filtro `volume` (clamped em `[-60.0, 24.0]`); se `clip.volume_keyframes` estiver vazio e `abs(clip.gain_db) >= 0.05`, emitir filtro `volume` (`mlt_service="volume"`, `kdenlive_id="volume"`, `window="75"`, `max_gain="24dB"`, `channel_mask="-1"`, `level=f"{clip.gain_db:.2f}"`).
* Na trilha de áudio (`tractorN`): quando `abs(track.gain_db) >= 0.05`, manter os 3 filtros `internal_added="237"` intactos e anexar filtro `volume` ativo (`mlt_service="volume"`, `kdenlive_id="volume"`, `window="75"`, `max_gain="24dB"`, `channel_mask="-1"`, `level=f"{track.gain_db:.2f}"`, `disable="0"`).
* Validar via `melt.exe` real na Fase 1 que o `level` em dB (formato exato aceito pelo MLT 7.43.0) atenua de fato o áudio no MP4 renderizado.


* **`vf-core/src/vf_core/envelope.py`:**
* Quando `manifest.stage == "audio"`:
* Se `manifest.meta.get("dialogue_gain_db")` for numérico (`abs(val) >= 0.05`), aplica `gain_db` na primeira trilha de áudio (`A1`) herdada do `BaseTimeline` (clampado em `[-12.0, 18.0]`).
* Separa os `AssetEntry` aprovados em dois grupos independentes: `music_entries` (`kind == "music"`) alocados em trilhas `A2+` e `sfx_entries` (`kind in {"sfx", "audio"}`) alocados em trilhas `A3+` (garantindo que música e SFX nunca disputem a mesma trilha).
* Propaga `gain_db = float(entry.meta.get("gain_db", 0.0))` e `asset_duration_frames = max(source_in + duration, _meta_int(entry.meta, "asset_duration_frames", 0))` para cada `KdenliveAsset` e `KdenliveClipItem` de áudio.





**Passos (ordem estrita):**

1. Ler os 6 arquivos listados em `LER`.
2. Editar `vf-core/src/vf_core/contracts.py`, `kdenlive.py` e `envelope.py`.
3. Adicionar o teste real de ganho (`0 dB` vs `-12 dB`) em `vf-core/tests/test_core_phase2_kdenlive_and_melt.py` usando `render_kdenlive_mp4()` + `measure_loudness()` (pular o subteste `melt` apenas se `find_melt() is None`).
4. Adicionar os testes de `dialogue_gain_db` e roteamento `A1`/`A2`/`A3` em `vf-core/tests/test_core_phase4_envelope.py`.

**Edge Cases e Erros Previstos:**

* `gain_db` fora de `[-60.0, 24.0]` -> `ValidationError`.
* `track.gain_db == 0.0` -> nenhum filtro `volume` extra emitido (XML idêntico ao atual).
* `BaseTimeline` sem trilha de áudio quando `dialogue_gain_db` está presente -> ignorar `dialogue_gain_db` sem `IndexError`.
* `manifests/audio.json` contendo apenas `dialogue_gain_db` e `assets=[]` -> compila `.kdenlive` válido aplicando o ganho em `A1`.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-core && uv run ruff check src tests && uv run pytest -q`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff` e `0 failed` (incluindo prova real de atenuação `-12 dB` via `melt.exe` no Windows).

## Fase 2: Criar `vf-audio` v1.0 — Pacote, Contratos, Provedores Free/Keyless/Local e Preparo WAV 48 kHz [P0]

### TL;DR

Cria o pacote irmão `vf-audio/` conectado ao `../vf-core` editável, seus contratos Pydantic, buscadores de música/SFX free em cascata sem síntese procedural (`local` / `Freesound` / `Jamendo` / fallback 100% keyless `Openverse` + `Wikimedia`) com filtros rígidos de licença, e conversor seguro para WAV PCM 48 kHz estéreo.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-core/src/vf_core/contracts.py` | Alinhar `AssetEntry`, `StageManifest`, `JobState`, `ReviewItem` |
| LER | `vf-core/src/vf_core/audio.py` | Usar `measure_loudness`, `normalize_loudness_2pass` |
| LER | `vf-broll/pyproject.toml` | Espelhar configuração `hatchling`, `ruff`, `pytest` e dependências HTTP do workspace |
| CRIAR | `vf-audio/pyproject.toml` | Pacote `vf-audio` (`fastmcp>=2.12,<3`, `httpx>=0.27`, `numpy>=1.26`, `pydantic>=2.8`, `vf-core` editável `../vf-core`; dev `pytest`, `ruff`) |
| CRIAR | `vf-audio/src/vf_audio/__init__.py` | Exportar `__version__ = "1.0.0"` |
| CRIAR | `vf-audio/src/vf_audio/models.py` | Schemas `ConfigDict(extra="forbid")`: `AudioCandidate`, `MusicPlacement`, `SfxPlacement`, `AudioCueSuggestion`, `AudioApplyResult` |
| CRIAR | `vf-audio/src/vf_audio/providers.py` | Busca unificada em cascata (`local`, `freesound`, `jamendo`, `openverse`, `wikimedia`), filtro de licença segura, download atômico e preparo WAV 48 kHz estéreo via FFmpeg real |
| CRIAR | `vf-audio/tests/test_audio_phase1_providers.py` | Testes de isolamento AST (`0` imports de `vf_cut`/`vf_captions`/`vf_broll`, zero síntese procedural), cascata com `httpx.MockTransport` (keyless Openverse/Wikimedia, Freesound `preview-hq-mp3`, Jamendo, pasta local), filtro de licença e conversão real WAV 48 kHz |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-broll/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **Isolamento AST:** `vf-audio/src/vf_audio/` importa apenas stdlib, `httpx`, `numpy`, `pydantic`, `fastmcp` e `vf_core` (`0` imports de `vf_cut`, `vf_captions`, `vf_broll` e zero síntese procedural).
* **Scripts em `vf-audio/pyproject.toml`:** `vf-audio = "vf_audio.cli:main"` e `vf-audio-mcp = "vf_audio.mcp_server:main"` (criados na Fase 5).
* **`models.py`:**
* `AudioKind = Literal["music", "sfx"]`
* `AudioProvider = Literal["local", "freesound", "jamendo", "openverse", "wikimedia"]`
* `AudioCandidate`: `candidate_id`, `kind: AudioKind`, `provider: AudioProvider`, `title`, `license`, `license_safe: bool`, `attribution_required: bool = False`, `source_url: str = ""`, `download_url: str = ""`, `local_path: str = ""`, `duration_sec: float = 0.0`, `sample_rate: int = 0`, `channels: int = 0`, `query: str = ""`.
* `MusicPlacement`: `asset_id: str = Field(pattern=r"^[a-zA-Z0-9_-]{1,64}$")`, `local_path: str = Field(min_length=1)`, `start_sec: float = Field(default=0.0, ge=0.0)`, `end_sec: float = Field(default=0.0, ge=0.0)` (`0.0` = cobre até o fim do vídeo), `loop: bool = True`, `base_gain_db: float = Field(default=-18.0, ge=-48.0, le=0.0)`, `duck_gain_db: float = Field(default=-30.0, ge=-54.0, le=-6.0)`, `fade_in_sec: float = Field(default=1.0, ge=0.0, le=5.0)`, `fade_out_sec: float = Field(default=1.5, ge=0.0, le=8.0)`, `approved: bool = True`, `title: str = ""`, `provider: str = "local"`, `license: str = "local_curated"`, `source_url: str = ""` — exige `duck_gain_db <= base_gain_db`.
* `SfxPlacement`: `asset_id: str = Field(pattern=r"^[a-zA-Z0-9_-]{1,64}$")`, `local_path: str = Field(min_length=1)`, `at_sec: float = Field(ge=0.0)`, `max_duration_sec: float = Field(default=2.5, gt=0.05, le=15.0)`, `gain_db: float = Field(default=-10.0, ge=-48.0, le=6.0)`, `fade_in_sec: float = Field(default=0.01, ge=0.0, le=0.5)`, `fade_out_sec: float = Field(default=0.08, ge=0.0, le=1.0)`, `approved: bool = True`, `reason: str = ""`, `title: str = ""`, `provider: str = "local"`, `license: str = "local_curated"`, `source_url: str = ""`.


* **`providers.py` — Cascata determinística e segurança de direitos autorais:**
* `providers_status() -> dict[str, Any]`: reporta se `FREESOUND_API_KEY` e `JAMENDO_CLIENT_ID` estão configuradas e informa que `openverse`, `wikimedia` e `local` operam sem chave.
* Ordem padrão:
* `kind == "sfx"`: `local` (se `local_audio_dir` informado e `prefer_local=True`) -> `freesound` (se `FREESOUND_API_KEY`; baixa `previews["preview-hq-mp3"]`, nunca `/download/` que exige OAuth2) -> `openverse` (keyless `[https://api.openverse.org/v1/audio/](https://api.openverse.org/v1/audio/)`) -> `wikimedia` (keyless `[https://commons.wikimedia.org/w/api.php](https://commons.wikimedia.org/w/api.php)`) -> `local` (se `prefer_local=False`).
* `kind == "music"`: `local` (se `local_audio_dir` informado e `prefer_local=True`) -> `jamendo` (se `JAMENDO_CLIENT_ID`; `[https://api.jamendo.com/v3.0/tracks/](https://api.jamendo.com/v3.0/tracks/)`) -> `freesound` (se `FREESOUND_API_KEY`) -> `openverse` (keyless) -> `wikimedia` (keyless) -> `local`.


* **Trava de licença (`allow_attribution: bool = False`):**
* Por padrão aceita apenas `CC0` / `PDM` / `Public Domain` / `local_curated` (`attribution_required=False`).
* Quando `allow_attribution=True`, libera também `CC-BY` / `CC-BY-SA` marcando `attribution_required=True` e gravando o crédito/URL no candidato. Licenças `NC`/`ND` ou desconhecidas são rejeitadas em buscas online.


* **Filtro de duração:** para `sfx`, descarta resultados com `duration_sec > 15.0`; para `music`, descarta resultados com `duration_sec < 10.0`.
* **`prepare_audio_wav(source_path: Path, dest_wav_path: Path, *, target_lufs: float | None = None) -> tuple[Path, MediaProbe]`:** converte qualquer áudio válido (`.mp3`, `.ogg`, `.wav`, `.flac`, `.m4a`) para PCM 16-bit 48 kHz estéreo `.wav` atômico via `vf_core.ffmpeg.run_ffmpeg_safe` (e `normalize_loudness_2pass` quando `target_lufs` informado), validando com `probe_media()` (`has_audio is True`, `duration_sec > 0`).
* Se todos os provedores falharem ou não encontrarem resultados, retorna `candidates=[]` + `warnings` explícitos (nunca gera som sintético).



**Passos (ordem estrita):**

1. Ler os 3 arquivos listados em `LER`.
2. Criar `vf-audio/pyproject.toml`, `vf-audio/src/vf_audio/__init__.py` e `vf-audio/src/vf_audio/models.py`.
3. Criar `vf-audio/src/vf_audio/providers.py`.
4. Criar `vf-audio/tests/test_audio_phase1_providers.py` validando:
* Isolamento AST (`0` imports de `vf_cut`/`vf_captions`/`vf_broll` e busca no código-fonte garantindo ausência de síntese procedural);
* Cascata com `httpx.MockTransport`: sem chaves cai para `openverse`/`wikimedia`; com `FREESOUND_API_KEY` usa `preview-hq-mp3` e ignora licença `NC`; com `local_audio_dir` encontra WAV/MP3 locais reais com `license="local_curated"`;
* `prepare_audio_wav()` convertendo áudio real gerado por FFmpeg (no teste) para WAV 48 kHz estéreo + validação de arquivo corrompido rejeitado fail-closed.



**Edge Cases e Erros Previstos:**

* `MusicPlacement(base_gain_db=-24.0, duck_gain_db=-18.0)` -> `ValidationError` (`duck_gain_db` deve ser `<= base_gain_db`).
* Freesound retornando HTTP 429/500 -> registra warning e continua para `openverse`/`wikimedia`.
* Download retornando bytes inválidos/HTML -> `probe_media` falha, `.tmp` é removido e candidato é descartado.
* Arquivo local em subpasta `local_audio_dir/music/` ou `local_audio_dir/sfx/` -> respeitar o filtro de `kind` e palavras-chave do nome.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-audio && uv sync --group dev && uv run ruff check src tests && uv run pytest tests/test_audio_phase1_providers.py -q`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff` e `0 failed`.

## Fase 3: `vf-audio` — Medição de Diálogo `2b` (`-16 LUFS`), Curva de Ducking e Sugestão de Cues SFX [P0]

### TL;DR

Implementa `dialogue.py` (medição rápida de LUFS da fala em modo `2b` direto dos trechos de `BaseTimeline`, sem renderizar MP4), `ducking.py` (gerador de keyframes `volume` suaves sob intervalos de fala + segmentação em loop para trilhas longas) e `cues.py` (sugestão automática de música + pontos de SFX a partir de `BaseTimeline`, `EditedTranscript` e `manifests/broll.json`/`captions.json`).

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-core/src/vf_core/audio.py` | Usar `measure_loudness` |
| LER | `vf-core/src/vf_core/envelope.py` | Inspecionar `BaseTimeline` e `KdenliveClipItem` |
| LER | `vf-core/src/vf_core/kdenlive.py` | Inspecionar `KdenliveVolumeKeyframe` |
| LER | `vf-audio/src/vf_audio/models.py` | Usar `AudioCueSuggestion`, `MusicPlacement`, `SfxPlacement` |
| CRIAR | `vf-audio/src/vf_audio/dialogue.py` | `measure_dialogue_gain_db()` medindo até `90 s` de áudio-only dos clipes mantidos em `BaseTimeline` (ou vídeo único) e calculando `dialogue_gain_db` seguro para `-16.0 LUFS` / `TP <= -1.5 dBTP` |
| CRIAR | `vf-audio/src/vf_audio/ducking.py` | `build_speech_intervals()`, `build_ducking_keyframes()` (rampas suaves sem cliques/excesso de keyframes) e `build_looped_music_segments()` |
| CRIAR | `vf-audio/src/vf_audio/cues.py` | `suggest_audio_cues()` propondo 1 cama musical + SFX espaçados nos ganchos (`captions`), entradas de B-roll (`broll`) e cortes longos (`BaseTimeline`) |
| CRIAR | `vf-audio/tests/test_audio_phase2_ducking_and_cues.py` | Testes reais com FFmpeg para `measure_dialogue_gain_db` (vídeo baixo `-28 LUFS` e vídeo alto `-10 LUFS` respeitando teto de true peak), curvas de ducking, loops de música e sugestões de cues |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-broll/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **`dialogue.py::measure_dialogue_gain_db(base_timeline: BaseTimeline, *, target_lufs: float = -16.0, true_peak_cap_dbtp: float = -1.5, max_sample_sec: float = 90.0) -> dict[str, Any]`:**
* Extrai **apenas áudio** (zero decodificação de vídeo: `-vn`) de até `max_sample_sec` distribuídos pelos clipes da trilha `A1` de `base_timeline` para um WAV temporário em `tempfile.TemporaryDirectory`, mede via `vf_core.audio.measure_loudness()` (`measured_lufs`, `true_peak_dbtp`), calcula:
* `raw_gain = target_lufs - measured_lufs`
* `peak_headroom = true_peak_cap_dbtp - true_peak_dbtp`
* `applied_gain_db = round(max(-12.0, min(18.0, raw_gain, peak_headroom)), 2)`


* Se a trilha `A1` estiver vazia ou `source_video` não tiver áudio, retorna `{"measured_lufs": None, "true_peak_dbtp": None, "dialogue_gain_db": 0.0, "skipped": True}`.


* **`ducking.py`:**
* `build_speech_intervals(transcript: EditedTranscript, *, merge_pause_sec: float = 1.20) -> list[tuple[float, float]]`: mescla sentenças separadas por pausas menores que `merge_pause_sec` para evitar que a música fique "subindo e descendo" entre frases coladas (elimina efeito de bombeamento irritante).
* `build_ducking_keyframes(clip_timeline_start_sec: float, clip_duration_sec: float, speech_intervals: Sequence[tuple[float, float]], *, fps_num: int, fps_den: int, base_gain_db: float = -18.0, duck_gain_db: float = -30.0, ramp_down_sec: float = 0.25, ramp_up_sec: float = 0.70) -> list[dict[str, Any]]`:
* Gera pares `{"frame_offset": int, "db": float}` estritamente crescentes em `frame_offset` dentro de `[0, duration_frames - 1]`.
* Sempre começa com `frame_offset=0` no nível correto (`duck_gain_db` se já houver fala no início, senão `base_gain_db`), desce em `ramp_down_sec` antes do início da fala, mantém `duck_gain_db` durante toda a fala e sobe em `ramp_up_sec` quando entra numa pausa `>= merge_pause_sec`.


* `build_looped_music_segments(start_sec: float, end_sec: float, track_duration_sec: float, *, loop: bool = True, loop_fade_sec: float = 0.40) -> list[tuple[float, float, float, float]]`: divide uma cama musical mais curta que `(end_sec - start_sec)` em segmentos consecutivos `(tl_start, tl_end, fade_in, fade_out)` sem exceder `track_duration_sec` e sem sobreposição.


* **`cues.py::suggest_audio_cues(transcript: EditedTranscript, *, base_timeline: BaseTimeline | None = None, broll_manifest: StageManifest | None = None, captions_plan_path: Path | None = None, max_sfx: int = 10, min_sfx_gap_sec: float = 6.0) -> list[AudioCueSuggestion]`:**
* Sempre sugere `1` cue `kind="music"` cobrindo `[0.0, edited_duration_sec]` com queries neutras/modernas (`"corporate ambient tech"`, `"subtle lo-fi background"`).
* Sugere até `max_sfx` cues `kind="sfx"` respeitando `min_sfx_gap_sec` (prioridade: gancho inicial / transição de `broll_manifest` -> `"whoosh soft"`, momento-chave com número/métrica -> `"pop click subtle"`, virada editorial -> `"riser short"`).



**Passos (ordem estrita):**

1. Ler os 4 arquivos listados em `LER`.
2. Criar `vf-audio/src/vf_audio/dialogue.py`, `ducking.py` e `cues.py`.
3. Criar `vf-audio/tests/test_audio_phase2_ducking_and_cues.py` validando:
* Vídeo real gerado por FFmpeg com senoide baixa (`-28 LUFS`) -> `measure_dialogue_gain_db()` retorna `dialogue_gain_db` positivo aproximando `-16 LUFS` e `true_peak + gain <= -1.5`;
* Vídeo real com senoide alta (`-10 LUFS`) -> `dialogue_gain_db` negativo;
* `build_speech_intervals` mesclando pausas `< 1.2 s` e mantendo pausa de `2.5 s`;
* `build_ducking_keyframes` produzindo offsets estritamente crescentes, valor inicial `duck_gain_db` quando fala começa em `0.0 s`, e queda suave para fala em `3.0–6.0 s`;
* `build_looped_music_segments` cobrindo `120 s` com música de `45 s` em 3 blocos sem exceder `45 s`;
* `suggest_audio_cues` gerando 1 música + SFX sincronizados a entradas de `broll_manifest` respeitando `min_sfx_gap_sec`.



**Edge Cases e Erros Previstos:**

* Vídeo sem fala (`sentences=[]`) -> `build_ducking_keyframes` mantém `base_gain_db` constante sem crash.
* Fala começando em `0.05 s` (`< ramp_down_sec`) -> clamp de `frame_offset` em `0`, sem offsets negativos nem duplicados.
* `track_duration_sec <= 0.2` em `build_looped_music_segments` -> `ValueError("audio_track_too_short")`.
* Áudio 100% digital-zero (`-inf LUFS`) -> `measure_dialogue_gain_db` retorna `dialogue_gain_db=0.0` sem `NaN`/`inf`.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-audio && uv run ruff check src tests && uv run pytest tests/test_audio_phase1_providers.py tests/test_audio_phase2_ducking_and_cues.py -q`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff` e `0 failed`.

## Fase 4: Pipeline Kdenlive-First do `vf-audio` (`A1` Ganho + `A2` Ducking + `A3` SFX + `review.html` + E2E Real `melt.exe`) [P0]

### TL;DR

Implementa `vf-audio/src/vf_audio/pipeline.py` (`apply_audio_project` Kdenlive-first sem gerar `.mp4` e `render_audio_kdenlive` opt-in) e comprova com `melt.exe` real em teste E2E que um envelope contendo `cut` + `captions` + `broll` + `audio` compila sem erro, preserva todas as camadas anteriores e executa ducking audível/mensurável na trilha A2.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-core/src/vf_core/envelope.py` | Usar `upsert_stage_manifest`, `compile_envelope_kdenlive`, `base_timeline_from_video` |
| LER | `vf-core/src/vf_core/review.py` | Usar `build_review_html` e `ReviewItem` |
| LER | `vf-core/src/vf_core/transcript.py` | Usar `resolve_transcript` no modo `.mp4` avulso |
| LER | `vf-core/src/vf_core/melt.py` | Usar `render_kdenlive_mp4` no render opt-in e no E2E |
| LER | `vf-audio/src/vf_audio/{models,providers,dialogue,ducking,cues}.py` | Integrar preparo WAV, ganho A1, ducking A2 e SFX A3 |
| CRIAR | `vf-audio/src/vf_audio/pipeline.py` | `apply_audio_project()` (zero MP4 automático) e `render_audio_kdenlive()` (opt-in via `melt.exe`) |
| CRIAR | `vf-audio/tests/test_audio_phase3_kdenlive_e2e.py` | Teste E2E real com FFmpeg + `melt.exe`: envelope completo (`cut` + `captions` + `broll` + `audio`), comprovando 0 `.mp4` automático, `review.html` válido, 3 trilhas de áudio (`A1`, `A2`, `A3`), preservação de V2/legendas e queda real de energia RMS na música durante a fala no `melt.exe` |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-broll/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* `apply_audio_project(*, output_dir: Path, job_state_path: Path | None = None, video_path: Path | None = None, transcript_path: Path | None = None, music: Sequence[MusicPlacement | dict[str, Any]] = (), sfx: Sequence[SfxPlacement | dict[str, Any]] = (), normalize_dialogue: bool = True, dialogue_target_lufs: float = -16.0, dialogue_gain_db_override: float | None = None, generate_review_html: bool = True, project_name: str = "") -> AudioApplyResult`:
* Exige `job_state_path` OU `video_path` (`ValueError("missing_audio_input")`).
* Exige pelo menos 1 ação útil: `music`, `sfx` ou `normalize_dialogue=True` (se tudo vazio/desligado -> `ValueError("empty_audio_plan")`).
* Valida existência física de `100%` dos `local_path` antes de gravar (`FileNotFoundError("audio_asset_missing")`).
* Prepara os arquivos de música e SFX em `output_dir / "assets" / "audio" / <asset_id>.wav` (48 kHz estéreo PCM via `prepare_audio_wav`, normalizando a música base para `-16.0 LUFS` antes dos ganhos `base_gain_db`/`duck_gain_db` para que `-18 dB` / `-30 dB` tenham comportamento previsível independente do volume original da música baixada!).
* Mede `dialogue_gain_db` via `measure_dialogue_gain_db()` quando `normalize_dialogue=True` e `dialogue_gain_db_override is None` (ou usa o override explícito).
* Para cada `MusicPlacement`: gera segmentos em loop (`build_looped_music_segments`) + `volume_keyframes` (`build_ducking_keyframes`) contra `build_speech_intervals(transcript)`, emitindo `AssetEntry(stage="audio", kind="music", ...)` com `asset_duration_frames`, `fade_in_frames`, `fade_out_frames` e `volume_keyframes` em `meta`.
* Para cada `SfxPlacement`: clamp de duração em `[0.05, min(max_duration_sec, probe.duration_sec, edited_duration_sec - at_sec)]`, emitindo `AssetEntry(stage="audio", kind="sfx", ...)` com `gain_db`, `fade_in_frames`, `fade_out_frames`, `asset_duration_frames` em `meta`.
* Grava `manifests/audio.json` (`StageManifest(stage="audio", meta={"dialogue_gain_db": ..., "measured_lufs": ..., "target_lufs": ...}, ...)`), atualiza `job_state.json` via `upsert_stage_manifest()` (preservando `cut`, `captions`, `broll` e quaisquer outros manifestos) e compila `<stem>.kdenlive` via `compile_envelope_kdenlive()`.
* Quando `generate_review_html=True` e houver itens de música/SFX: gera `output_dir / "review_audio.html"` via `vf_core.review.build_review_html()`.
* **Nunca** gera `.mp4` em `apply_audio_project()`.



**Passos (ordem estrita):**

1. Ler os módulos listados de `vf-core` e `vf-audio`.
2. Criar `vf-audio/src/vf_audio/pipeline.py`.
3. Criar `vf-audio/tests/test_audio_phase3_kdenlive_e2e.py` com **FFmpeg + `melt.exe` reais**:
* Criar vídeo base `6.0 s` (`1280x720@30`) com fala simulada (senoide baixa `-28 LUFS` apenas em `2.0–4.0 s`, silêncio em `0.0–2.0 s` e `4.0–6.0 s`), envelope já contendo `cut` + `captions` + `broll`;
* Criar 1 WAV de música (`3.0 s`, senoide `220 Hz` para forçar loop sobre `6.0 s`) e 1 WAV de SFX (`0.5 s`, senoide `880 Hz` em `at_sec=1.5`);
* Rodar `apply_audio_project(..., music=[...], sfx=[...], normalize_dialogue=True)`:
* Afirmar `0` `.mp4` gerados em `output_dir`;
* Afirmar `review_audio.html` criado;
* Afirmar `job_state.json` contém `["cut", "captions", "broll", "audio"]` com todos os 3 manifestos intactos;
* Afirmar `validate_kdenlive_file(kdenlive_path)` retorna `ok=True`, `audio_tracks >= 3`, `video_tracks >= 2` e `subtitle_file` preservado;


* Rodar teste de ducking isolado via `render_audio_kdenlive()` (`melt.exe` real, pular apenas se `find_melt() is None`) com A1 silenciado (`0 dB` silêncio) + música constante na A2 duckada sob fala fictícia em `2.0–4.0 s`, extraindo o WAV renderizado e provando via NumPy RMS que a música em `2.5–3.5 s` é pelo menos `6 dB` mais baixa do que em `0.3–1.3 s`.



**Edge Cases e Erros Previstos:**

* `SfxPlacement(at_sec >= edited_duration_sec)` -> `ValueError("sfx_out_of_bounds")`.
* `MusicPlacement(approved=False)` -> salvo no `manifests/audio.json` e exibido em `review_audio.html`, mas omitido do `.kdenlive` pelo `envelope.py`.
* Música mais longa que o vídeo (`track_duration_sec > edited_duration_sec`) -> 1 único clipe cortado exatamente em `edited_duration_sec` sem loop desnecessário.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-audio && uv run ruff check src tests && uv run pytest -q`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff` e `0 failed` (com prova real de ducking no `melt.exe` passando no Windows).

## Fase 5: MCP (5 Tools), CLI, `setup_local.py`, Wrappers `.bat` e `AGENTS.md` do `vf-audio` [P1]

### TL;DR

Expõe as 5 tools MCP e o CLI do `vf-audio`, implementa `setup_local.py`, wrappers `.bat`, `AGENTS.md` (`<= 60` linhas) e `README.md`, validados por testes unitários e de subprocesso.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-audio/src/vf_audio/{models,providers,cues,pipeline}.py` | Conectar tools MCP e CLI |
| LER | `vf-broll/src/vf_broll/{mcp_server,cli,setup_local}.py` | Espelhar padrão exato de `@tool_guard`, CLI e `setup_local.py` |
| LER | `vf-broll/instalar_vf_broll.bat` | Espelhar wrapper Windows |
| LER | `vf-broll/preparar_pasta_vf_broll.bat` | Espelhar wrapper Windows |
| CRIAR | `vf-audio/src/vf_audio/mcp_server.py` | Servidor FastMCP stdio (`vf-audio`) com 5 tools + `@tool_guard` estruturado |
| CRIAR | `vf-audio/src/vf_audio/cli.py` | CLI `vf-audio` (`health`, `suggest-cues`, `search`, `apply`, `render`) |
| CRIAR | `vf-audio/src/vf_audio/setup_local.py` | Registro local seguro de `"vf-audio"` em `<TARGET_DIR>/opencode.json` (preservando outros MCPs, bloqueando global) |
| CRIAR | `vf-audio/instalar_vf_audio.bat` | Wrapper para `instalar_vf_studio.bat` |
| CRIAR | `vf-audio/preparar_pasta_vf_audio.bat` | Wrapper para `preparar_pasta_vf_studio.bat` |
| CRIAR | `vf-audio/AGENTS.md` | Playbook enxuto (`<= 60` linhas) cobrindo busca free/keyless/local (zero síntese), ganho A1 `-16 LUFS`, ducking A2, SFX A3, `review_audio.html` e modo `2b` sem MP4 |
| CRIAR | `vf-audio/README.md` | Documentação curta de chaves opcionais (`FREESOUND_API_KEY`, `JAMENDO_CLIENT_ID`), pasta local curada, CLI e 5 tools MCP |
| CRIAR | `vf-audio/tests/test_audio_phase4_mcp_cli_setup.py` | Testes das 5 tools MCP, CLI `vf-audio health`, `setup_local.py` isolado (`HOME` + `USERPROFILE`), wrappers `.bat` e `AGENTS.md <= 60` linhas |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-broll/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **5 Tools MCP em `vf-audio/src/vf_audio/mcp_server.py`:**
1. `audio_health(work_dir: str = "") -> dict[str, Any]`
2. `audio_suggest_cues(job_state_path: str = "", video_path: str = "", transcript_path: str = "", max_sfx: int = 10, min_sfx_gap_sec: float = 6.0) -> dict[str, Any]`
3. `audio_search(query: str, output_dir: str, kind: Literal["music", "sfx"] = "music", limit: int = 5, local_audio_dir: str = "", prefer_local: bool = True, allow_attribution: bool = False, providers: list[str] | None = None) -> dict[str, Any]`
4. `audio_apply(output_dir: str, job_state_path: str = "", video_path: str = "", transcript_path: str = "", music: list[dict[str, Any]] | None = None, sfx: list[dict[str, Any]] | None = None, normalize_dialogue: bool = True, dialogue_target_lufs: float = -16.0, dialogue_gain_db_override: float | None = None, generate_review_html: bool = True, project_name: str = "") -> dict[str, Any]`
5. `audio_render(kdenlive_path: str, output_mp4_path: str = "", mode: Literal["preview", "final"] = "final", use_nvenc: bool = True, auto_suffix_if_locked: bool = True) -> dict[str, Any]`


* **`@tool_guard`:** mapeia `missing_audio_input`, `empty_audio_plan`, `audio_asset_missing`, `sfx_out_of_bounds`, `audio_track_too_short`, `transcript_not_found`, `melt_not_found`, `output_file_locked`, `validation_error`, `media_error`.
* **Segurança de segredos:** `FREESOUND_API_KEY` e `JAMENDO_CLIENT_ID` nunca são gravadas em `opencode.json` nem impressas em logs/erros.

**Passos (ordem estrita):**

1. Ler os 6 arquivos listados em `LER`.
2. Criar `vf-audio/src/vf_audio/{mcp_server,cli,setup_local}.py`, `instalar_vf_audio.bat`, `preparar_pasta_vf_audio.bat`, `AGENTS.md` (`<= 60` linhas) e `README.md`.
3. Criar `vf-audio/tests/test_audio_phase4_mcp_cli_setup.py` validando as 5 tools MCP, `uv run vf-audio health`, `setup_local.py` (preservando BOM + outros MCPs + bloqueando global), wrappers `.bat` e `AGENTS.md <= 60` linhas.

**Edge Cases e Erros Previstos:**

* `audio_apply` sem `job_state_path` nem `video_path` -> `{"ok": False, "error_code": "missing_audio_input", ...}`.
* `audio_apply` com `music=[]`, `sfx=[]`, `normalize_dialogue=False` -> `{"ok": False, "error_code": "empty_audio_plan", ...}`.
* `stderr` em console Windows `cp1252` com acentos PT-BR -> `errors="replace"`.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-audio && uv run ruff check src tests && uv run pytest -q && uv run vf-audio health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-audio health` retornando `"ok": true`.

## Fase 6: Integração `vf-studio` v1.5.0 + Receita Ativável de Teste Completo de Todos os MCPs (`/teste-completo`) [P1]

### TL;DR

Registra `vf-audio` no `mcp_registry.json` e nos instaladores unificados `v1.5.0`, cria a receita modular `recipes/teste_completo.md` exercitando **todos os MCPs e recursos** (`vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`) em 1 comando sobre o vídeo da pasta raiz, e faz `tools/vf_studio_setup.py` instalar automaticamente essa receita em toda pasta preparada (em `MCP_GUIDES/teste-completo.md`, `.opencode/commands/teste-completo.md` e no `AGENTS.md` raiz da pasta).

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `mcp_registry.json` | Conferir lista atual de `packages` e `mcps` |
| LER | `tools/vf_studio_setup.py` | Inspecionar `register_mcps`, `create_quick_test`, geração de `AGENTS.md` e `MCP_GUIDES/` |
| LER | `instalar_vf_studio.bat` | Atualizar `taskkill` e versão `v1.5.0` |
| LER | `preparar_pasta_vf_studio.bat` | Atualizar versão `v1.5.0` |
| LER | `vf-core/tests/test_studio_setup.py` | Conferir asserções do setup unificado |
| LER | `vf-cut/tests/test_v42_windows_ctc_and_editorial_fixes.py` | Conferir guardas contratuais sobre `instalar_vf_studio.bat` |
| LER | `README.md` | Atualizar documentação do workspace com `vf-broll`, `vf-audio` e receita `/teste-completo` |
| CRIAR | `recipes/teste_completo.md` | Receita canônica ativável pelo OpenCode (`teste completo` / `/teste-completo`) encadeando todos os MCPs instalados sobre o vídeo da pasta raiz em modo `2b` sem MP4 automático |
| EDITAR | `mcp_registry.json` | Adicionar `vf-audio` em `packages` e `mcps` e adicionar campo `"recipes": [{"name": "teste-completo", "source": "recipes/teste_completo.md", "description": "Executa teste completo de todos os MCPs instalados sobre o video na pasta raiz"}]` |
| EDITAR | `tools/vf_studio_setup.py` | Em `register_mcps()`: copiar cada receita declarada em `mcp_registry.json` para `<target>/MCP_GUIDES/<name>.md` **e** `<target>/.opencode/commands/<name>.md` (com frontmatter YAML `description`), incluir trigger curto de `/teste-completo` no `<target>/AGENTS.md` gerado e atualizar `TesteRapido/LEIA-ME.txt` explicando como disparar o teste completo |
| EDITAR | `instalar_vf_studio.bat` | Adicionar `taskkill /F /IM vf-audio-mcp.exe >nul 2>nul` e atualizar versão para `vf-studio v1.5.0` mantendo todas as linhas exigidas por `test_v42_windows_ctc_and_editorial_fixes.py` |
| EDITAR | `preparar_pasta_vf_studio.bat` | Atualizar versão para `vf-studio v1.5.0` |
| EDITAR | `README.md` | Documentar todos os pacotes (`vf-core`, `vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`) e como rodar `/teste-completo` |
| EDITAR | `vf-core/tests/test_studio_setup.py` | Validar `vf-audio` no registry, instalação da receita em `MCP_GUIDES/teste-completo.md` + `.opencode/commands/teste-completo.md`, referência no `AGENTS.md` gerado e contrato de que **todos** os MCPs listados em `mcp_registry.json` aparecem na receita `recipes/teste_completo.md` |
| NÃO TOCAR | `vf-cut/src/*`, `vf-captions/src/*`, `vf-broll/src/*`, `vf-audio/src/*` | Código-fonte dos motores congelado nesta fase |

**Contratos e Invariantes:**

* **`recipes/teste_completo.md` (receita canônica de teste ponta a ponta — extensível para futuros MCPs):**
* **Ativação:** o usuário digita `/teste-completo` ou pede *"faça um teste completo usando o vídeo na pasta raiz"*.
* **Passo 0 — Descoberta do vídeo raiz:** localizar arquivo de vídeo (`*.mp4`, `*.mkv`, `*.mov`) diretamente na pasta raiz do projeto (ignorando subpastas `work/`, `teste_completo_out/`, `exports/`). Se houver `0` vídeos -> parar e avisar; se houver `> 1` -> listar e pedir ao usuário escolher 1 antes de começar; se houver exatamente `1` -> seguir de forma autônoma até o final sem novas perguntas. Criar subpasta `teste_completo_out/`.
* **Etapa 1 — `vf-cut` (Decupagem modo `2b` sem MP4):** `cut_health` -> `cut_analyze` (com auto-glossário `sample_only=True` se o usuário não passou glossário) -> `cut_transcript` (ler 100%) -> `cut_plan` (resolver gates + `verify_audio=True` até `verify_passed == true`) -> `cut_export(targets=["kdenlive"], output_dir="teste_completo_out")`. Confirmar criação de `*_job_state.json`, `*_base_timeline.json`, `*_edited_transcript.json` e `0` `.mp4`.
* **Etapa 2 — `vf-captions` (Smart Captions + 2 Estilos Elegantes + Sincronia v1.1):** `captions_health` -> `captions_presets` -> `captions_suggest_smart` -> `captions_generate` usando `job_state_path` da Etapa 1, `caption_mode="smart"`, `smart_hook_preset="opus_punch"`, `preset="editorial_gold"`, `highlight_mode="active_word"`, `tail_linger_sec=0.22`, `min_last_word_sec=0.22`, `align_words="auto"`.
* **Etapa 3 — `vf-broll` (Imagens Animadas Ken Burns + Vídeo B-roll em V2 + `review.html`):** `broll_health` -> `broll_suggest_slots(max_slots=4)` -> `broll_search` buscando pelo menos `2` imagens (para aplicar `motion="zoom_in"` e `motion="pan_left"`) e `1` vídeo B-roll (usando cascata automática free API -> keyless Openverse/Wikimedia -> pasta local se fornecida) -> `broll_apply` com `job_state_path` atualizado, `fade_in_sec=0.20`, `fade_out_sec=0.20` e `generate_review_html=True`.
* **Etapa 4 — `vf-audio` (A1 `-16 LUFS` + A2 Música Loop/Ducking + A3 SFX + `review_audio.html`):** `audio_health` -> `audio_suggest_cues(max_sfx=4)` -> `audio_search` buscando `1` trilha `kind="music"` e `2–3` efeitos `kind="sfx"` (cascata free/keyless/local, zero síntese procedural) -> `audio_apply` com `job_state_path` atualizado, `normalize_dialogue=True`, `dialogue_target_lufs=-16.0`, `loop=True`, `base_gain_db=-18.0`, `duck_gain_db=-30.0`, `generate_review_html=True`.
* **Etapa 5 — Relatório de Validação (Zero MP4 automático):** entregar resumo estruturado contendo: caminho do `.kdenlive` final cumulativo para abrir no Kdenlive 26.08.2 (contendo V1/A1 cortes, V2/V3 B-roll + imagens Ken Burns, `.ass` smart karaoke, A1 ganho `-16 LUFS`, A2 música com ducking, A3 SFX), caminhos de `review.html` e `review_audio.html`, tabela de licenças/créditos de todos os assets usados, e pergunta única final oferecendo renderização opt-in via `audio_render` (`melt.exe`) apenas se o usuário pedir.
* **Resiliência controlada na receita:** se em algum ambiente sem internet `broll_search` ou `audio_search` retornar `0` resultados online e não houver pasta local, reportar explicitamente qual etapa ficou sem mídia externa e continuar as demais etapas sem inventar mídia procedural.


* **`tools/vf_studio_setup.py`:**
* `register_mcps()` grava `<target>/MCP_GUIDES/<recipe_name>.md` (cópia limpa da receita) **e** `<target>/.opencode/commands/<recipe_name>.md` (com frontmatter YAML `---\ndescription: ...\n---\n\n` + corpo da receita).
* Quando `<target>/AGENTS.md` for criado pelo setup unificado, inclui instrução explícita: *"Para rodar o teste completo de todos os MCPs instalados sobre o vídeo da pasta raiz, execute `/teste-completo` ou siga `MCP_GUIDES/teste-completo.md`."*
* Retorna `"recipes": [...]` no dicionário de resumo de `register_mcps()` mantendo 100% das chaves existentes.



**Passos (ordem estrita):**

1. Ler os 7 arquivos listados em `LER`.
2. Criar `recipes/teste_completo.md`.
3. Editar `mcp_registry.json`, `tools/vf_studio_setup.py`, `instalar_vf_studio.bat`, `preparar_pasta_vf_studio.bat` e `README.md`.
4. Atualizar `vf-core/tests/test_studio_setup.py` verificando:
* Registry contém todos os 5 pacotes (`vf-core`, `vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`) e 4 MCPs (`vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`) + `recipes`;
* `register_mcps()` e `create_quick_test()` geram `MCP_GUIDES/teste-completo.md`, `.opencode/commands/teste-completo.md` (com frontmatter YAML `description:`) e `AGENTS.md` referenciando `/teste-completo`;
* Teste de contrato garantindo que **cada** MCP registrado em `mcp_registry.json` é explicitamente exercitado em `recipes/teste_completo.md` (impede que futuros MCPs fiquem fora da receita de teste completo).


5. Executar a validação global nos 5 pacotes do workspace.

**Edge Cases e Erros Previstos:**

* Pasta alvo já possui `.opencode/commands/` com outros comandos do usuário -> preservar comandos existentes, atualizando apenas `teste-completo.md`.
* Pasta alvo já possui `AGENTS.md` customizado -> nunca sobrescrever `AGENTS.md` existente; gravar a receita normalmente em `MCP_GUIDES/teste-completo.md` e `.opencode/commands/teste-completo.md`.
* `instalar_vf_studio.bat` -> preservar `chcp 65001`, `PYTHONUTF8=1`, `PYTHONIOENCODING=utf-8` e `taskkill` de `vf-cut-mcp.exe`, `vf-captions-mcp.exe`, `vf-broll-mcp.exe` e `vf-audio-mcp.exe`.

**Validação (PASS/FAIL):**

* **Comando:**
```bash
(cd vf-core && uv run ruff check src tests && uv run pytest -q) && (cd vf-cut && uv run ruff check src tests && uv run pytest -q) && (cd vf-captions && uv run ruff check src tests && uv run pytest -q && uv run vf-captions health) && (cd vf-broll && uv run ruff check src tests && uv run pytest -q && uv run vf-broll health) && (cd vf-audio && uv sync --group dev && uv run ruff check src tests && uv run pytest -q && uv run vf-audio health)

```


* **PASS:** Exit code `0`, `All checks passed!` no `ruff` e `0 failed` nos 5 pacotes (`vf-core`, `vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`), com `vf-captions health`, `vf-broll health` e `vf-audio health` retornando `"ok": true`.
````

## File: PLAN-vf-captions-v1.1-vf-broll.md
````markdown
## TL;DR

* **Objetivo:** Corrigir os bugs reais de sincronia/flicker da última palavra no `vf-captions` e de metadados no `vf-core` (`kdenlive:id` em `<entry>` e `asset_duration_frames` no `envelope.py`), evoluir `vf-captions` para `v1.1.0` (modos `full`, `first_30s`, `smart` priorizando os primeiros 30 s, 5 estilos elegantes auto-adaptáveis 16:9/9:16 e alinhador CTC opcional), e implementar o próximo módulo do `vf-studio`: **`vf-broll` v1.0.0** (busca free Pexels/Pixabay -> fallback keyless Wikimedia/Openverse -> pasta local, zero síntese procedural, imagens animadas via `qimage`+`qtblend` Ken Burns, `review.html` e compilação cumulativa na trilha V2 do `.kdenlive` sem MP4 intermediário).
* **Plano:** 6 fases em ordem sequencial (`Fase 1` -> `Fase 6`).
* **Critério global de pronto:** `ruff check src tests` e `pytest -q` com exit code `0` e `0 failed` nos 4 pacotes (`vf-core`, `vf-cut`, `vf-captions`, `vf-broll`) + `vf-captions health` e `vf-broll health` com `"ok": true` e provas reais via `melt.exe`.

## Protocolo de Execução (OpenCode | DeepSeek V4.1 Flash 1017)

* Execute 1 fase por sessão limpa, respeitando estritamente a ordem numérica (`Fase 1` -> `Fase 6`).
* Leia SOMENTE os arquivos listados em `LER` e `EDITAR` da fase atual antes de editar.
* **Proibido:** tocar arquivos fora da lista; truncar código (`...`, `TODO`, `pass`, placeholders); silenciar exceções; desativar, pular ou enfraquecer testes/linters; adicionar dependências não listadas; implementar síntese procedural de áudio/vídeo/imagem; mockar `ffmpeg`/`ffprobe`/`melt` nos testes de mídia (rede HTTP em testes unitários usa `httpx.MockTransport`); gerar `.mp4` automaticamente em `captions_generate` ou `broll_apply`; escrever o nome proibido de flag NVENC com underscore sob `src/`; tocar no `opencode.json` global (`~/.config/opencode/` ou `%APPDATA%\opencode`); criar abstrações fora do especificado.
* **Qualidade obrigatória no escopo tocado:** funções curtas e coesas, *early returns*, DRY, tipagem estrita, remoção de código morto e imports não usados.
* **Circuit Breaker:** Execute a validação exata ao final da fase. Em falha, faça no máximo 2 tentativas de correção focada. Persistindo o erro, PARE imediatamente e retorne: arquivo, linha, causa provável e output bruto do erro.

## Fase 1: Correção de Sincronia da Última Palavra (`vf-captions`) + Ajustes `vf-core` (`kdenlive:id` e `envelope.py`) [P0]

### TL;DR

Corrige a causa-raiz da última palavra sumir antes de ser falada e do flicker entre palavras em `vf-captions` (extensão acústica por `sentence.edited_end_sec`, piso `min_last_word_sec`, `tail_linger_sec`, slots contíguos no `active_word` e alinhador CTC opcional), e corrige `kdenlive.py` (`kdenlive:id` nos `<entry>`) e `envelope.py` (`asset_duration_frames` para clipes V2 com `source_in_frame > 0`) no `vf-core`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-core/src/vf_core/kdenlive.py` | Inspecionar escrita de `<entry>` nas playlists |
| LER | `vf-core/src/vf_core/envelope.py` | Inspecionar construção de `KdenliveAsset` em `_allocate_tracks` |
| LER | `vf-captions/pyproject.toml` | Conferir versão e `[project.optional-dependencies]` |
| LER | `vf-captions/src/vf_captions/models.py` | Inspecionar `CaptionRange`, `CaptionChunk`, `CaptionPlan`, `CaptionGenerateResult` |
| LER | `vf-captions/src/vf_captions/chunker.py` | Auditar `_selected_words`, `_normalise_words` e `build_caption_chunks` |
| LER | `vf-captions/src/vf_captions/ass_writer.py` | Auditar `_active_word_events` e `_karaoke_events` |
| LER | `vf-captions/src/vf_captions/pipeline.py` | Auditar preparação do `EditedTranscript` antes do chunking |
| EDITAR | `vf-core/src/vf_core/kdenlive.py` | Emitir `<property name="kdenlive:id">{kdenlive_id}</property>` dentro de cada `<entry>` nas playlists |
| EDITAR | `vf-core/src/vf_core/envelope.py` | Ler `meta.get("asset_duration_frames")`, `width`, `height`, `fps_num`, `fps_den` ao montar `KdenliveAsset` de B-roll/motion/áudio, garantindo `asset.duration_frames >= source_in_frame + clip_duration_frames` |
| EDITAR | `vf-core/tests/test_core_phase2_kdenlive_and_melt.py` | Asserção travando `<property name="kdenlive:id">` dentro de cada `<entry>` |
| EDITAR | `vf-core/tests/test_core_phase4_envelope.py` | Teste cobrindo `AssetEntry` de vídeo com `source_in_frame > 0` e `asset_duration_frames` garantindo `<chain out>` suficiente |
| EDITAR | `vf-captions/pyproject.toml` | Atualizar versão para `"1.1.0"` e adicionar extra opcional `align = ["torch>=2.5", "transformers>=4.48"]` (sem `pyctcdecode`/`kenlm`) |
| EDITAR | `vf-captions/src/vf_captions/__init__.py` | Atualizar `__version__ = "1.1.0"` |
| EDITAR | `vf-captions/src/vf_captions/models.py` | Adicionar `alignment_applied: bool = False` e `aligned_sentences: int = 0` em `CaptionGenerateResult` e `tail_linger_sec`/`timing_offset_ms` em `CaptionPlan` |
| EDITAR | `vf-captions/src/vf_captions/chunker.py` | Implementar `_repair_sentence_words()` (extensão até `sentence.edited_end_sec` + `min_last_word_sec=0.22` + `timing_offset_ms`) e `_apply_chunk_tail_linger()` (`tail_linger_sec=0.22` sem colisão) |
| EDITAR | `vf-captions/src/vf_captions/ass_writer.py` | Tornar slots em `_active_word_events` estritamente contíguos sobre `[chunk.start_sec, chunk.end_sec]` (zero flicker intra-chunk; última palavra permanece visível até `chunk.end_sec`) |
| CRIAR | `vf-captions/src/vf_captions/aligner.py` | Alinhador CTC opcional lazy (`align_transcript_ranges`) operando apenas nas faixas selecionadas do `source_video` (WAV 16 kHz temporário, sem MP4) |
| EDITAR | `vf-captions/src/vf_captions/pipeline.py` | Integrar `align_transcript_ranges()` (`align_words: Literal["off", "auto", "ctc"] = "off"`) e repassar `tail_linger_sec`, `min_last_word_sec`, `timing_offset_ms` |
| CRIAR | `vf-captions/tests/test_captions_sync_fix.py` | Testes reproduzindo última palavra prematura do Whisper, zero flicker intra-chunk, `tail_linger_sec` sem colisão, `timing_offset_ms` e `aligner.py` (`off`/`auto`/`ctc`/modelo fake) |
| NÃO TOCAR | `vf-cut/*` | Pacote `vf-cut` congelado nesta fase |

**Contratos e Invariantes:**

* **`vf-core/src/vf_core/kdenlive.py`:** todo `<entry producer="..." in="..." out="...">` contém `<property name="kdenlive:id">{kdenlive_id}</property>` correspondente ao `kdenlive:id` do bin asset.
* **`vf-core/src/vf_core/envelope.py`:** em `_allocate_tracks`, `asset_frames = max(source_in + duration, _meta_int(meta, "asset_duration_frames", 0))`, propagando também `width`, `height`, `fps_num`, `fps_den` quando presentes em `entry.meta`.
* **`vf-captions/src/vf_captions/chunker.py`:**
* `_repair_sentence_words(sentence, next_sentence_start, edited_duration_sec, *, min_last_word_sec=0.22, timing_offset_ms=0)`:
1. Aplica `delta = timing_offset_ms / 1000.0`, clampando em `[0.0, edited_duration_sec]`.
2. Define `upper_cap = min(edited_duration_sec, next_sentence_start - 0.02)` (ou `edited_duration_sec` na última sentença).
3. Na última palavra `w_last` da sentença: se `sentence.edited_end_sec + delta > w_last_end`, estende `w_last_end = min(sentence.edited_end_sec + delta, w_last_end + 0.45, upper_cap)`.
4. Se `w_last_end - w_last_start < min_last_word_sec`, estende `w_last_end = min(w_last_start + min_last_word_sec, upper_cap)`.
5. Garante monotonicidade estrita (`start >= prev_end`, `end >= start + 0.06` clampado à próxima palavra e a `edited_duration_sec`).


* `_apply_chunk_tail_linger(chunks, *, edited_duration_sec, ranges, tail_linger_sec=0.22)`:
* Para cada chunk `i`: calcula `next_limit = chunks[i+1].start_sec - 0.02` (ou `edited_duration_sec` no último).
* Se `ranges` foi informado explicitamente (não cobre o vídeo todo), também limita `range_cap = active_range.end_sec + 0.35`.
* Estende `chunk.end_sec` e `chunk.words[-1].end_sec` para `min(next_limit, range_cap, edited_duration_sec, chunk.end_sec + tail_linger_sec)` sem jamais retroceder o fim original nem sobrepor `chunks[i+1].start_sec`.


* **`vf-captions/src/vf_captions/ass_writer.py::_active_word_events`:**
* Para cada `chunk` com palavras `w_0 .. w_{n-1}`:
* `slot_start(0) = chunk.start_sec`; para `k > 0`, `slot_start(k) = max(prev_slot_end, w_k.start_sec)`.
* Para `k < n - 1`, `slot_end(k) = max(slot_start(k) + 0.01, w_{k+1}.start_sec)` (fecha lacunas curtas intra-chunk evitando flicker).
* Para `k == n - 1`, `slot_end(n - 1) = max(slot_start(n - 1) + 0.01, chunk.end_sec)`.


* **`vf-captions/src/vf_captions/aligner.py`:**
* `align_transcript_ranges(transcript: EditedTranscript, source_video: Path, ranges: Sequence[tuple[float, float]], *, mode: Literal["off", "auto", "ctc"] = "off", device: str = "auto", model_loader: Callable[..., Any] | None = None) -> tuple[EditedTranscript, dict[str, Any]]`.
* `mode == "off"` retorna imediatamente sem importar `torch`/`transformers`.
* Sem `torch`/`transformers` (e `model_loader is None`): `mode == "auto"` retorna `(transcript, {"applied": False, "aligned_sentences": 0, "reason": "optional_dependency_missing"})`; `mode == "ctc"` levanta `RuntimeError("aligner_unavailable")`.
* Com modelo disponível: extrai apenas as janelas `source_start_sec..source_end_sec` das sentenças que intersectam `ranges` para WAV 16 kHz mono temporário via `vf_core.ffmpeg.run_ffmpeg_safe`, alinha com Viterbi CTC (`Wav2Vec2FeatureExtractor` + `Wav2Vec2CTCTokenizer` + `AutoModelForCTC`, modelo PT `lgris/wav2vec2-large-xlsr-open-brazilian-portuguese-v2`), atualiza `edited_start_sec`/`edited_end_sec` preservando `offset = old_edited_start - old_source_start`, e remove o WAV temporário em `finally`.

**Passos (ordem estrita):**

1. Ler os 7 arquivos listados em `LER`.
2. Editar `vf-core/src/vf_core/kdenlive.py`, `envelope.py` e atualizar `test_core_phase2_kdenlive_and_melt.py` e `test_core_phase4_envelope.py`.
3. Editar `vf-captions/pyproject.toml`, `src/vf_captions/__init__.py`, `models.py`, `chunker.py` e `ass_writer.py`.
4. Criar `vf-captions/src/vf_captions/aligner.py` e integrá-lo em `vf-captions/src/vf_captions/pipeline.py`.
5. Criar `vf-captions/tests/test_captions_sync_fix.py` validando:
* Sentença `0.00–2.40 s` cuja última palavra termina em `1.75 s` -> último `Dialogue:` termina em `>= 2.20 s` e `<= 2.62 s`;
* Duas palavras no mesmo chunk separadas por `0.12 s` -> `Dialogue` 0 termina exatamente no `Start` do `Dialogue` 1 (zero flicker);
* Dois chunks com gap de `0.05 s` -> `tail_linger_sec` nunca causa sobreposição (`end_0 <= start_1`);
* `timing_offset_ms=-200` com palavra em `0.05 s` -> clampado em `0.00 s`;
* `align_transcript_ranges` em `off`, `auto` sem `torch`, `ctc` levantando `aligner_unavailable`, e `model_loader` fake corrigindo deslocamento de `180 ms` na última palavra preservando `edited_start - source_start`.

**Edge Cases e Erros Previstos:**

* `tail_linger_sec=0.0` -> mantém comportamento sem extensão adicional além da recuperação acústica.
* Palavra final no fim absoluto do vídeo (`edited_duration_sec`) -> clampada em `edited_duration_sec`.
* `source_video` ausente quando `align_words="ctc"` -> `FileNotFoundError("video_not_found")`; quando `align_words="auto"` -> retorna `applied=False` sem falhar.
* Isolamento AST de `vf-captions`: `0` imports de `vf_cut`.

**Validação (PASS/FAIL):**

* **Comando:** `(cd vf-core && uv run ruff check src tests && uv run pytest -q) && (cd vf-captions && uv sync --group dev && uv run ruff check src tests && uv run pytest -q)`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff` e `0 failed` em `vf-core` e `vf-captions`.

## Fase 2: 5 Estilos Elegantes Auto-Adaptáveis (16:9 e 9:16) + Smart Captions (`full`, `first_30s`, `smart`, `ranges`) [P0]

### TL;DR

Adiciona 5 estilos elegantes auto-adaptáveis para 16:9 e 9:16 em `presets.py` (com aliases retrocompatíveis para os 6 presets antigos) e implementa `smart_selector.py` + `caption_mode` (`full`, `first_30s`, `smart`, `ranges`) priorizando os momentos-chave dos primeiros 30 segundos.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-captions/src/vf_captions/presets.py` | Inspecionar `CaptionStylePreset`, `PRESETS`, `_FONT_ALIASES`, `preset_fonts_status`, `resolve_preset` |
| LER | `vf-captions/src/vf_captions/ass_writer.py` | Inspecionar `_style_line` e tags `\fscx`/`\fscy` |
| LER | `vf-captions/src/vf_captions/models.py` | Estender com `CaptionMode` e `SmartCaptionMoment` |
| LER | `vf-captions/src/vf_captions/pipeline.py` | Integrar `caption_mode`, `first_seconds`, `smart_*` |
| LER | `vf-captions/tests/test_captions_phase1_ass.py` | Conferir asserções atuais de `PRESETS` e `resolve_preset("auto", ...)` |
| LER | `vf-captions/tests/test_captions_phase2_kdenlive_e2e.py` | Conferir asserção de `preset="auto"` em vídeo 9:16 |
| EDITAR | `vf-captions/src/vf_captions/presets.py` | Adicionar `outline_ass_color`, `active_scale_pct`, `description`, `font_fallbacks`, os 5 estilos elegantes auto-adaptáveis (16:9 e 9:16), resolução de fonte instalada e manutenção dos 6 nomes legados |
| EDITAR | `vf-captions/src/vf_captions/ass_writer.py` | Usar `preset.outline_ass_color` no `Style:` e `preset.active_scale_pct` no `active_word` |
| CRIAR | `vf-captions/src/vf_captions/smart_selector.py` | `select_first_seconds_range()` e `select_smart_caption_ranges()` com pontuação determinística priorizando os primeiros 30 s |
| EDITAR | `vf-captions/src/vf_captions/models.py` | Adicionar `CaptionMode = Literal["full", "first_30s", "smart", "ranges"]`, `SmartCaptionMoment` e campos `caption_mode` / `selected_moments` em `CaptionPlan` e `CaptionGenerateResult` |
| EDITAR | `vf-captions/src/vf_captions/pipeline.py` | Suportar `caption_mode`, `first_seconds`, `smart_max_moments`, `smart_max_coverage`, `smart_hook_window_sec`, `smart_hook_preset` mantendo retrocompatibilidade quando `ranges` explícito for passado |
| EDITAR | `vf-captions/tests/test_captions_phase1_ass.py` | Atualizar asserções de `resolve_preset("auto", ...)` para os novos padrões (`editorial_gold` 16:9 / `opus_punch` 9:16) mantendo validação dos legados |
| EDITAR | `vf-captions/tests/test_captions_phase2_kdenlive_e2e.py` | Atualizar asserção de `preset_used` em 9:16 `auto` (`opus_punch`) |
| CRIAR | `vf-captions/tests/test_captions_styles_and_smart.py` | Testes dos 5 estilos em 16:9 e 9:16, aliases legados, fallback de fonte e dos 4 modos (`full`, `first_30s`, `smart`, `ranges`) |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*` | Pacotes congelados |

**Contratos e Invariantes:**

* **5 Estilos Elegantes Auto-Adaptáveis em `presets.py**` (cada nome resolve automaticamente a variante `16:9` `1920x1080` ou `9:16` `1080x1920` `margin_v=420` conforme `width`/`height`):
1. `editorial_gold`: `Segoe UI` (fallback `Arial`), `bold=True`, `uppercase=False`, primária `&H00F8FAFC`, ativa `&H004FBFEE`, `outline_ass_color=&H00141414`, `border_style=1`, `outline=2.4`, `shadow=1.5`, `active_scale_pct=104` (`16:9`: `font_size=58`, `5` palavras × `2` linhas, `36` chars, `margin_v=78`; `9:16`: `font_size=74`, `3` × `2`, `20` chars, `margin_v=420`).
2. `opus_punch`: `Impact` (fallback `Arial`), `bold=False`, `uppercase=True`, primária `&H00FFFFFF`, ativa `&H0000E5FF`, `outline_ass_color=&H00000000`, `border_style=1`, `outline=4.2`, `shadow=2.2`, `active_scale_pct=110` (`16:9`: `font_size=70`, `4` × `1`, `24` chars, `margin_v=82`; `9:16`: `font_size=88`, `3` × `2`, `18` chars, `margin_v=420`).
3. `cyber_neon`: `Bahnschrift` (fallback `Segoe UI`, `Arial`), `bold=True`, `uppercase=True`, primária `&H00F0ECE2`, ativa `&H00F8BD38`, `outline_ass_color=&H002A170F`, `border_style=1`, `outline=3.2`, `shadow=1.6`, `active_scale_pct=106` (`16:9`: `font_size=62`, `4` × `2`, `28` chars, `margin_v=78`; `9:16`: `font_size=78`, `3` × `2`, `18` chars, `margin_v=420`).
4. `cinema_pill`: `Calibri` (fallback `Segoe UI`, `Arial`), `bold=True`, `uppercase=False`, primária `&H00FFFFFF`, ativa `&H0099E86E`, `outline_ass_color=&H6614100C`, `back_ass_color=&H6614100C`, `border_style=3`, `outline=8.0`, `shadow=0.0`, `active_scale_pct=102` (`16:9`: `font_size=54`, `6` × `2`, `40` chars, `margin_v=74`; `9:16`: `font_size=68`, `4` × `2`, `22` chars, `margin_v=420`).
5. `mono_terminal`: `Consolas` (fallback `Courier New`, `Arial`), `bold=True`, `uppercase=False`, primária `&H00F1E8E2`, ativa `&H003C78FB`, `outline_ass_color=&H5518120B`, `back_ass_color=&H5518120B`, `border_style=3`, `outline=7.0`, `shadow=0.0`, `active_scale_pct=103` (`16:9`: `font_size=50`, `5` × `2`, `34` chars, `margin_v=74`; `9:16`: `font_size=62`, `3` × `2`, `19` chars, `margin_v=420`).


* **Auto + Legados + Fontes:**
* `resolve_preset("auto", width, height)` -> `opus_punch` se `height > width`, senão `editorial_gold`.
* Os 6 nomes legados (`yt_clean`, `yt_bold_karaoke`, `yt_minimal_box`, `short_opus_yellow`, `short_opus_green`, `short_clean_white`) permanecem em `PRESETS` e aceitos em `resolve_preset()`.
* `resolve_installed_font(preset)` escolhe a primeira fonte disponível no SO em `(preset.font_name, *preset.font_fallbacks)` (atualizar `_FONT_ALIASES` e `preset_fonts_status()` para incluir `Bahnschrift`, `Calibri`, `Consolas`, `Arial`, `Segoe UI`, `Impact`).
* `list_presets(orientation="all")` retorna os 5 estilos elegantes (nas orientações solicitadas) com `description`, mantendo os legados acessíveis via `include_legacy: bool = False`.


* **`smart_selector.py`:**
* `select_first_seconds_range(transcript, *, first_seconds=30.0, sentence_grace_sec=2.0, preset="") -> list[CaptionRange]`: exige `first_seconds > 0` (`ValueError("invalid_first_seconds")`); inclui todas as sentenças com `edited_start_sec < first_seconds` e estende até `min(last_sentence.edited_end_sec, edited_duration_sec)` se terminar dentro de `first_seconds + sentence_grace_sec`.
* `select_smart_caption_ranges(transcript, *, hook_window_sec=30.0, max_moments=8, max_coverage_ratio=0.28, min_gap_sec=18.0, min_moment_sec=2.2, max_moment_sec=8.5, always_include_hook=True, hook_preset="", body_preset="") -> list[SmartCaptionMoment]`:
* Agrupa sentenças adjacentes em janelas candidatas de `min_moment_sec..max_moment_sec` sem quebrar frase no meio.
* Pontuação transparente por janela: `hook_first_30s` (`+3.0`, `is_hook=True`), `metric_or_number` (`+2.0`), `question_or_emphasis` (`+1.5`), `editorial_turn` (`+1.5` para termos PT-BR/EN de virada/contraste/atenção), `tech_or_entity` (`+1.0`).
* Etapa 1 (Gancho `0..hook_window_sec`): garante `1–2` momentos de maior pontuação dentro dos primeiros `hook_window_sec` (quando houver fala), aplicando `hook_preset` se informado.
* Etapa 2 (Corpo `> hook_window_sec`): seleciona por `score` decrescente respeitando `min_gap_sec`, `len <= max_moments` e cobertura `<= max_coverage_ratio` (para vídeos `> 60 s`).
* Retorna ordenado por `start_sec` crescente, zero sobreposição.




* **Precedência de `caption_mode` em `pipeline.py`:**
* `caption_mode: CaptionMode | None = None`: se `None`, usa `"ranges"` quando `ranges` não for vazio, senão `"full"` (100% retrocompatível).
* `caption_mode == "ranges"` com `ranges` vazio -> `ValueError("missing_caption_ranges")`.
* `caption_mode == "first_30s"` -> usa `select_first_seconds_range`.
* `caption_mode == "smart"` -> usa `select_smart_caption_ranges`, salva `selected_moments` em `CaptionPlan` (`captions_plan.json`) e retorna em `CaptionGenerateResult`.

**Passos (ordem estrita):**

1. Ler os 6 arquivos listados em `LER`.
2. Editar `vf-captions/src/vf_captions/presets.py` e `ass_writer.py`.
3. Criar `vf-captions/src/vf_captions/smart_selector.py` e atualizar `models.py` e `pipeline.py`.
4. Atualizar `test_captions_phase1_ass.py` e `test_captions_phase2_kdenlive_e2e.py` para o novo `"auto"`.
5. Criar `vf-captions/tests/test_captions_styles_and_smart.py` validando:
* Todos os 5 estilos em `1920x1080` e `1080x1920` (`margin_v >= 400` em 9:16, cores ASS válidas, `[V4+ Styles]` com `outline_ass_color` e `active_scale_pct` distintos);
* Aliases legados `yt_*`/`short_*` continuam funcionando;
* Vídeo simulado de `180 s`: `full` cobre todas as falas, `first_30s` corta após `30 s` (+ grace de frase), `smart` garante gancho `is_hook=True` nos primeiros 30 s, respeita `min_gap_sec` e `max_coverage_ratio`, e aplica `smart_hook_preset="opus_punch"` + `preset="editorial_gold"` no mesmo `.ass`;
* Vídeo curto (`20 s`) em `first_30s` e `smart` funciona sem erro.

**Edge Cases e Erros Previstos:**

* Vídeo sem fala nos primeiros 30 s em `caption_mode="first_30s"` -> `ValueError("empty_ass_events")`.
* Vídeo sem fala nos primeiros 30 s em `caption_mode="smart"` -> seleciona normalmente os momentos-chave do restante sem quebrar.
* `first_seconds <= 0` -> `ValueError("invalid_first_seconds")`.
* `caption_mode="ranges"` sem `ranges` -> `ValueError("missing_caption_ranges")`.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-captions && uv run ruff check src tests && uv run pytest -q`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff` e `0 failed`.

## Fase 3: `vf-captions` v1.1 — MCP (`captions_suggest_smart`), CLI, `AGENTS.md` e Prova E2E Real `melt.exe` [P1]

### TL;DR

Expõe `captions_suggest_smart` (5ª tool MCP) e os novos parâmetros (`caption_mode`, `first_seconds`, `smart_*`, `tail_linger_sec`, `timing_offset_ms`, `align_words`) no MCP e CLI do `vf-captions`, atualiza `AGENTS.md`/`README.md` e comprova no `melt.exe` real a sincronia da última palavra e os modos `first_30s`/`smart`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-captions/src/vf_captions/mcp_server.py` | Inspecionar tools, `@tool_guard` e `_FIX_HINTS` |
| LER | `vf-captions/src/vf_captions/cli.py` | Inspecionar argumentos CLI existentes |
| LER | `vf-captions/AGENTS.md` | Conferir instruções atuais e limite de linhas |
| LER | `vf-captions/README.md` | Conferir documentação atual |
| LER | `vf-captions/tests/test_captions_phase3_mcp_cli_setup.py` | Conferir asserções de contagem de tools e `AGENTS.md` |
| EDITAR | `vf-captions/src/vf_captions/mcp_server.py` | Adicionar `captions_suggest_smart`, atualizar `captions_presets` e `captions_generate` com os novos parâmetros e novos códigos em `_FIX_HINTS` |
| EDITAR | `vf-captions/src/vf_captions/cli.py` | Adicionar subcomando `suggest-smart` e flags `--mode`, `--first-seconds`, `--smart-max-moments`, `--smart-hook-preset`, `--tail-linger`, `--min-last-word`, `--offset-ms`, `--align-words` em `generate` |
| EDITAR | `vf-captions/AGENTS.md` | Atualizar guia (`<= 60` linhas) cobrindo os 5 estilos elegantes, modos `full`/`first_30s`/`smart`/`ranges`, `captions_suggest_smart`, `tail_linger_sec`/`align_words` |
| EDITAR | `vf-captions/README.md` | Documentar `vf-captions` v1.1, os 5 estilos, modos e 5 tools MCP |
| EDITAR | `vf-captions/tests/test_captions_phase3_mcp_cli_setup.py` | Atualizar para 5 tools MCP, validar `captions_suggest_smart`, CLI e `AGENTS.md <= 60` linhas |
| CRIAR | `vf-captions/tests/test_captions_v11_e2e_melt.py` | Teste E2E real com FFmpeg + `melt.exe` comprovando: (a) última palavra continua visível além do fim prematuro do Whisper; (b) `first_30s` e `smart` (gancho `opus_punch` + corpo `editorial_gold`) alteram pixels apenas nos momentos selecionados |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*` | Pacotes congelados |

**Contratos e Invariantes:**

* **5ª Tool MCP `captions_suggest_smart`:**
* `captions_suggest_smart(job_state_path: str = "", video_path: str = "", transcript_path: str = "", hook_window_sec: float = 30.0, max_moments: int = 8, max_coverage_ratio: float = 0.28, min_gap_sec: float = 18.0, hook_preset: str = "opus_punch", body_preset: str = "editorial_gold") -> dict[str, Any]`
* Somente leitura (não grava `.kdenlive`/`.ass`), retorna `ok`, `moments`, `suggested_ranges`, `hook_count`, `total_captioned_sec`, `coverage_ratio`.


* **`captions_generate`:** adiciona `caption_mode: str = ""`, `first_seconds: float = 30.0`, `smart_max_moments: int = 8`, `smart_max_coverage: float = 0.28`, `smart_hook_window_sec: float = 30.0`, `smart_hook_preset: str = ""`, `tail_linger_sec: float = 0.22`, `min_last_word_sec: float = 0.22`, `timing_offset_ms: int = 0`, `align_words: Literal["off", "auto", "ctc"] = "off"`; retorna também `caption_mode`, `selected_moments`, `alignment_applied`, `aligned_sentences`. Nunca gera `.mp4`.
* **`_FIX_HINTS`:** inclui `missing_caption_ranges`, `invalid_first_seconds`, `aligner_unavailable`.

**Passos (ordem estrita):**

1. Ler os 5 arquivos listados em `LER`.
2. Editar `vf-captions/src/vf_captions/mcp_server.py` e `cli.py`.
3. Editar `vf-captions/AGENTS.md` (`<= 60` linhas, citando apenas as 5 tools registradas) e `README.md`.
4. Atualizar `test_captions_phase3_mcp_cli_setup.py` e criar `test_captions_v11_e2e_melt.py` com FFmpeg + `melt.exe` reais (pular apenas o subteste `melt` se `find_melt() is None`).

**Edge Cases e Erros Previstos:**

* `captions_suggest_smart` sem `job_state_path` nem `video_path` -> `{"ok": False, "error_code": "missing_caption_input", ...}`.
* `captions_generate` com `caption_mode=""` e `ranges=[...]` -> inferência automática `"ranges"` preservando 100% de retrocompatibilidade.
* `captions_generate` com `align_words="ctc"` sem `torch` -> `{"ok": False, "error_code": "aligner_unavailable", ...}`.

**Validação (PASS/FAIL):**

* **Comando:** `(cd vf-core && uv run ruff check src tests && uv run pytest -q) && (cd vf-captions && uv run ruff check src tests && uv run pytest -q && uv run vf-captions health)`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` em `vf-core` e `vf-captions` e `vf-captions health` com `"ok": true`.

## Fase 4: Criar `vf-broll` v1.0 — Contratos, Provedores Free com Fallback Keyless e Keyframes Ken Burns [P0]

### TL;DR

Cria o novo pacote irmão `vf-broll/` (conectado ao `../vf-core` editável) com seus contratos Pydantic, buscadores de vídeos e imagens free em cascata (`Pexels` -> `Pixabay` -> fallback 100% keyless `Openverse`/`Wikimedia Commons` -> pasta local, zero síntese procedural), download com validação de integridade/resolução e gerador determinístico de keyframes `qtblend` (`zoom_in`, `zoom_out`, `pan_left`, `pan_right`).

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-core/src/vf_core/contracts.py` | Alinhar `AssetEntry`, `StageManifest`, `JobState`, `ReviewItem` |
| LER | `vf-core/src/vf_core/kdenlive.py` | Conferir campos de `KdenliveTransformKeyframe` (`frame_offset`, `x`, `y`, `width`, `height`, `opacity`, `rotation`) |
| LER | `vf-captions/pyproject.toml` | Espelhar configuração `hatchling`, `ruff` e `pytest` do workspace |
| CRIAR | `vf-broll/pyproject.toml` | Pacote `vf-broll` (`fastmcp>=2.12,<3`, `httpx>=0.27`, `numpy>=1.26`, `pillow>=10`, `pydantic>=2.8`, `vf-core` editável `../vf-core`; dev `pytest`, `ruff`) |
| CRIAR | `vf-broll/src/vf_broll/__init__.py` | Exportar `__version__ = "1.0.0"` |
| CRIAR | `vf-broll/src/vf_broll/models.py` | Schemas `ConfigDict(extra="forbid")`: `BrollCandidate`, `BrollSlotSuggestion`, `BrollPlacement`, `BrollApplyResult`, `KenBurnsMotion` |
| CRIAR | `vf-broll/src/vf_broll/motion.py` | `build_ken_burns_keyframes()` gerando keyframes `qtblend` suaves (`zoom_in`, `zoom_out`, `pan_left`, `pan_right`, `static`, zoom `1.00->1.06`) e cálculo de enquadramento cover para 16:9 e 9:16 |
| CRIAR | `vf-broll/src/vf_broll/providers.py` | Busca unificada em cascata (`pexels`, `pixabay`, `openverse`, `wikimedia`, `local`), download seguro atômico com validação de imagem (`Pillow`) / vídeo (`probe_media`) e filtro mínimo de resolução |
| CRIAR | `vf-broll/tests/test_broll_phase1_providers_and_motion.py` | Testes de isolamento AST (`0` imports de `vf_cut`/`vf_captions`), cascata de provedores com `httpx.MockTransport` (incluindo fallback keyless sem chaves API e pasta local), rejeição de assets corrompidos/pequenos e geometria exata de `zoom_in`/`zoom_out`/`pan_left`/`pan_right` |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **Isolamento AST:** `vf-broll/src/vf_broll/` importa apenas stdlib, `httpx`, `numpy`, `PIL`, `pydantic`, `fastmcp` e `vf_core` (`0` imports de `vf_cut` ou `vf_captions`).
* **Scripts em `vf-broll/pyproject.toml`:** `vf-broll = "vf_broll.cli:main"` e `vf-broll-mcp = "vf_broll.mcp_server:main"` (criados na Fase 6).
* **`models.py`:**
* `KenBurnsMotion = Literal["zoom_in", "zoom_out", "pan_left", "pan_right", "static"]`
* `BrollCandidate`: `candidate_id`, `kind: Literal["video", "image"]`, `provider: Literal["pexels", "pixabay", "openverse", "wikimedia", "local"]`, `title`, `license`, `source_url`, `download_url`, `local_path: str = ""`, `width: int = 0`, `height: int = 0`, `duration_sec: float = 0.0`, `query: str = ""`.
* `BrollPlacement`: `asset_id: str = Field(pattern=r"^[a-zA-Z0-9_-]{1,64}$")`, `local_path: str = Field(min_length=1)`, `kind: Literal["video", "image"]`, `start_sec: float = Field(ge=0.0)`, `end_sec: float = Field(gt=0.0)`, `source_in_sec: float = Field(default=0.0, ge=0.0)`, `motion: KenBurnsMotion = "zoom_in"`, `zoom_factor: float = Field(default=1.06, ge=1.0, le=1.18)`, `fade_in_sec: float = Field(default=0.20, ge=0.0, le=1.0)`, `fade_out_sec: float = Field(default=0.20, ge=0.0, le=1.0)`, `z_hint: int = Field(default=10, ge=1, le=35)`, `approved: bool = True`, `spoken_context: str = ""`, `title: str = ""`, `provider: str = "local"`, `license: str = "unknown"`, `source_url: str = ""` — `model_validator` exige `end_sec > start_sec`.


* **`motion.py::build_ken_burns_keyframes(motion, *, canvas_width, canvas_height, duration_frames, zoom_factor=1.06) -> list[dict[str, Any]]`:**
* Calcula `sw = int(round(canvas_width * zoom_factor))`, `sh = int(round(canvas_height * zoom_factor))`, `dx = sw - canvas_width`, `dy = sh - canvas_height`, `end_offset = max(1, duration_frames - 1)`.
* `zoom_in`: `0 -> (0, 0, canvas_width, canvas_height)` até `end_offset -> (-dx // 2, -dy // 2, sw, sh)`.
* `zoom_out`: `0 -> (-dx // 2, -dy // 2, sw, sh)` até `end_offset -> (0, 0, canvas_width, canvas_height)`.
* `pan_left`: `0 -> (0, -dy // 2, sw, sh)` até `end_offset -> (-dx, -dy // 2, sw, sh)`.
* `pan_right`: `0 -> (-dx, -dy // 2, sw, sh)` até `end_offset -> (0, -dy // 2, sw, sh)`.
* `static`: `[0 -> (0, 0, canvas_width, canvas_height)]`.


* **`providers.py` — Cascata determinística sem síntese procedural:**
* Ordem padrão para `"video"`: `pexels` (se `PEXELS_API_KEY`) -> `pixabay` (se `PIXABAY_API_KEY`) -> `wikimedia` (keyless, vídeos MP4/WebM) -> `local` (se `local_media_dir`).
* Ordem padrão para `"image"`: `pexels` (se `PEXELS_API_KEY`) -> `pixabay` (se `PIXABAY_API_KEY`) -> `openverse` (keyless API pública `api.openverse.org/v1/images/`, filtrando licenças `cc0`/`pdm`/`by`/`by-sa`) -> `wikimedia` (keyless `commons.wikimedia.org/w/api.php`) -> `local` (se `local_media_dir`).
* `providers_status() -> dict[str, Any]`: reporta quais chaves estão configuradas e que `openverse` e `wikimedia` estão sempre disponíveis sem chave.
* Todo download usa `httpx.Client` com `User-Agent` explícito (`vf-broll/1.0`), timeout `20 s`, escrita atômica `.tmp.<uuid>` e validação real: imagens abertas via `PIL.Image` com `max(w, h) >= min_long_side` (`640`), vídeos validados via `vf_core.ffmpeg.probe_media()` com `has_video is True` e `duration_sec > 0`. Se um provedor falhar (HTTP 429/5xx/timeout), registra o erro em `provider_warnings` e segue para o próximo provedor da cascata; se nenhum provedor retornar resultados válidos, retorna `candidates=[]` + `warnings` explícitos (nunca inventa mídia procedural).

**Passos (ordem estrita):**

1. Ler os 3 arquivos listados em `LER`.
2. Criar `vf-broll/pyproject.toml`, `vf-broll/src/vf_broll/__init__.py` e `models.py`.
3. Criar `vf-broll/src/vf_broll/motion.py` e `providers.py`.
4. Criar `vf-broll/tests/test_broll_phase1_providers_and_motion.py` validando:
* Isolamento AST (`0` imports de `vf_cut`/`vf_captions`);
* Cascata com `httpx.MockTransport`: sem chaves API (`PEXELS_API_KEY`/`PIXABAY_API_KEY` vazias) cai automaticamente para `openverse` e `wikimedia`; com `PEXELS_API_KEY` simulando HTTP 429 cai para `pixabay`/`openverse`; busca em `local_media_dir` encontra MP4/PNG locais reais;
* Download rejeita arquivo corrompido ou imagem menor que `640 px`;
* Geometria de `zoom_in`, `zoom_out`, `pan_left`, `pan_right` e `static` em `1920x1080` e `1080x1920` (coordenadas dentro dos bounds e `opacity=1.0`).

**Edge Cases e Erros Previstos:**

* Nenhuma chave de API definida + sem internet + `local_media_dir` com arquivos locais -> retorna os assets da pasta local sem erro.
* Imagem baixada em formato `.webp` ou `CMYK` -> convertida/validada para `.png`/RGB via Pillow se necessário para compatibilidade segura com `qimage` do MLT.
* `BrollPlacement(end_sec <= start_sec)` -> `ValidationError`.
* URL retornando HTML em vez de imagem/vídeo -> falha na validação Pillow/`probe_media`, remove `.tmp` e descarta candidato.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-broll && uv sync --group dev && uv run ruff check src tests && uv run pytest tests/test_broll_phase1_providers_and_motion.py -q`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff` e `0 failed`.

## Fase 5: Pipeline Kdenlive-First do `vf-broll` (Sugestão de Slots, `review.html`, Envelope V2 e E2E Real `melt.exe`) [P0]

### TL;DR

Implementa `slot_selector.py` e `pipeline.py` no `vf-broll` (sugestão determinística de pontos de B-roll a partir de `edited_transcript.json`, geração de `review.html` via `vf_core.review`, gravação de `manifests/broll.json`, compilação cumulativa em V2 do `.kdenlive` preservando `cut` e `captions`, zero `.mp4` automático) e comprova com `melt.exe` real que a imagem animada (`zoom_in`/`pan_left`) aparece e se move sobre V1 sem apagar as legendas.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-core/src/vf_core/envelope.py` | Usar `upsert_stage_manifest`, `compile_envelope_kdenlive`, `base_timeline_from_video` |
| LER | `vf-core/src/vf_core/review.py` | Usar `build_review_html` e `ReviewItem` |
| LER | `vf-core/src/vf_core/transcript.py` | Usar `resolve_transcript` no modo `.mp4` avulso |
| LER | `vf-broll/src/vf_broll/{models,motion,providers}.py` | Integrar modelos, Ken Burns e provedores |
| CRIAR | `vf-broll/src/vf_broll/slot_selector.py` | `suggest_broll_slots()` extraindo janelas espaçadas do `EditedTranscript` com palavras-chave limpas para busca |
| CRIAR | `vf-broll/src/vf_broll/pipeline.py` | `apply_broll_project()` (Kdenlive-first, sem MP4, gera `review.html` + `manifests/broll.json` + `.kdenlive` cumulativo) e `render_broll_kdenlive()` (opt-in via `melt.exe`) |
| CRIAR | `vf-broll/tests/test_broll_phase2_kdenlive_e2e.py` | Testes reais com FFmpeg + Pillow + `melt.exe`: envelope com `cut` + `captions` + `broll` (1 imagem animada `pan_left` + 1 vídeo B-roll em V2), comprovando 0 `.mp4` automático, `review.html` gerado, legendas preservadas e movimento real dos pixels da imagem entre `t_inicio` e `t_fim` no `melt.exe` |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **`slot_selector.py::suggest_broll_slots(transcript: EditedTranscript, *, max_slots: int = 12, min_gap_sec: float = 10.0, slot_duration_sec: float = 4.0, skip_initial_sec: float = 2.0) -> list[BrollSlotSuggestion]`:**
* Percorre sentenças após `skip_initial_sec`, extrai substantivos/termos de conteúdo (filtrando stopwords PT-BR/EN), pontua sentenças ricas em termos visuais/concretos/entidades/números e retorna até `max_slots` janelas espaçadas por `>= min_gap_sec`, cada uma com `start_sec`, `end_sec`, `spoken_context`, `suggested_queries` (2–3 queries curtas prontas para busca) e `recommended_kind` (`"video"` ou `"image"`).


* **`pipeline.py::apply_broll_project(*, output_dir: Path, placements: Sequence[BrollPlacement | dict[str, Any]], job_state_path: Path | None = None, video_path: Path | None = None, transcript_path: Path | None = None, generate_review_html: bool = True, project_name: str = "") -> BrollApplyResult`:**
* Exige `job_state_path` OU `video_path` (`ValueError("missing_broll_input")`) e `len(placements) > 0` (`ValueError("empty_broll_placements")`).
* Valida existência física de `100%` dos `local_path` antes de gravar qualquer arquivo (`FileNotFoundError("broll_asset_missing")`).
* Para cada `placement`:
* Se `kind == "image"`: abre com Pillow para checar dimensões, gera `transform_keyframes = build_ken_burns_keyframes(...)` no tamanho do `profile` do projeto, e grava em `AssetEntry.meta` (`transform_keyframes`, `video_fade_in_frames`, `video_fade_out_frames`, `width`, `height`, `motion`).
* Se `kind == "video"`: roda `probe_media()` para obter `asset_duration_frames`, `width`, `height`, `fps_num`, `fps_den`, calcula `source_in_frame` a partir de `source_in_sec` (clampando para não exceder a duração do vídeo B-roll), e grava em `AssetEntry.meta` (incluindo `transform_keyframes` se `motion != "static"`).


* Grava `manifests/broll.json` (`StageManifest(stage="broll", ...)`), atualiza `job_state.json` via `upsert_stage_manifest()` (preservando `cut`, `captions` e quaisquer outros manifestos!) e compila `<stem>.kdenlive` cumulativo via `compile_envelope_kdenlive()`.
* Quando `generate_review_html=True`: gera `output_dir / "review.html"` via `vf_core.review.build_review_html()` listando todos os itens com `spoken_context`, licença e provedor.
* **Nunca** gera `.mp4` em `apply_broll_project()`.


* **`render_broll_kdenlive()`:** wrapper opt-in explícito para `vf_core.melt.render_kdenlive_mp4()`.

**Passos (ordem estrita):**

1. Ler os módulos listados de `vf-core` e `vf-broll`.
2. Criar `vf-broll/src/vf_broll/slot_selector.py` e `pipeline.py`.
3. Criar `vf-broll/tests/test_broll_phase2_kdenlive_e2e.py` com **FFmpeg + Pillow + `melt.exe` reais**:
* Montar envelope com `BaseTimeline` (vídeo base azul `6.0 s`, 2 cortes) + manifesto `captions` pré-existente (`.ass` ativo em `4.2–5.4 s`);
* Criar 1 imagem PNG com quadrado vermelho à direita (`1920x1080`) + 1 vídeo B-roll verde (`2.0 s`, `1280x720@30`);
* Rodar `apply_broll_project` com a imagem em `0.5–2.5 s` (`motion="pan_left"`, `zoom_factor=1.10`) e o vídeo B-roll em `3.0–4.0 s`:
* Afirmar `0` `.mp4` gerados em `output_dir`;
* Afirmar `review.html` gerado e válido;
* Afirmar `job_state.json` contém `["cut", "captions", "broll"]` e ambos os manifestos `captions` + `broll`;
* Afirmar `validate_kdenlive_file(kdenlive_path)["ok"] is True`, `video_tracks >= 2` e `subtitle_file` preservado;


* Renderizar no teste via `render_broll_kdenlive()` (`melt.exe` real, pular apenas se `find_melt() is None`) e provar via frames RGB + NumPy:
* Em `t=1.0 s` vs `t=2.0 s`, o padrão da imagem animada (`pan_left`) deslocou-se visivelmente (`frame_diff > 0.005`);
* Em `t=3.5 s`, o vídeo B-roll verde aparece sobre V1;
* Em `t=4.8 s`, a legenda `.ass` continua visível intacta.

**Edge Cases e Erros Previstos:**

* `placement` de vídeo com `source_in_sec` + duração maior que o arquivo B-roll -> clamp automático de `source_in_sec` ou erro explícito `ValueError("broll_video_too_short")` quando o vídeo inteiro for menor que `0.2 s`.
* `placement` com `approved=False` -> gravado no `manifests/broll.json` e listado no `review.html`, mas ignorado na compilação `.kdenlive` pelo `envelope.py`.
* Dois `placements` sobrepostos no tempo -> `envelope.py` aloca automaticamente em trilhas `V2` e `V3` sem falhar com `kdenlive_track_overlap`.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-broll && uv run ruff check src tests && uv run pytest -q`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff` e `0 failed` (com teste real do `melt.exe` passando no Windows).

## Fase 6: MCP, CLI, `AGENTS.md` do `vf-broll` e Integração no Instalador Unificado `vf-studio` [P1]

### TL;DR

Expõe as 5 tools MCP e o CLI do `vf-broll`, cria os wrappers `.bat` + `AGENTS.md`/`README.md`, registra `vf-broll` em `mcp_registry.json` e `instalar_vf_studio.bat` e valida a suíte completa de todos os 4 pacotes do workspace `vf-studio`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-broll/src/vf_broll/{models,providers,slot_selector,pipeline}.py` | Conectar tools MCP e CLI |
| LER | `vf-captions/src/vf_captions/{mcp_server,setup_local}.py` | Espelhar padrão exato de `@tool_guard` e `setup_local.py` |
| LER | `mcp_registry.json` | Registrar pacote e MCP `vf-broll` |
| LER | `instalar_vf_studio.bat` | Adicionar `taskkill` de `vf-broll-mcp.exe` e atualizar mensagem/versão `v1.4.0` |
| LER | `preparar_pasta_vf_studio.bat` | Atualizar cabeçalho de versão `v1.4.0` |
| LER | `vf-core/tests/test_studio_setup.py` | Conferir asserções de pacotes/MCPs no registry unificado |
| LER | `vf-cut/tests/test_v42_windows_ctc_and_editorial_fixes.py` | Conferir asserções sobre `instalar_vf_studio.bat` |
| CRIAR | `vf-broll/src/vf_broll/mcp_server.py` | Servidor FastMCP stdio (`vf-broll`) com 5 tools + `@tool_guard` |
| CRIAR | `vf-broll/src/vf_broll/cli.py` | CLI `vf-broll` (`health`, `suggest-slots`, `search`, `apply`, `render`) |
| CRIAR | `vf-broll/src/vf_broll/setup_local.py` | Registro local seguro de `"vf-broll"` em `<TARGET_DIR>/opencode.json` (preservando outros MCPs, bloqueando global) |
| CRIAR | `vf-broll/instalar_vf_broll.bat` | Wrapper para `instalar_vf_studio.bat` |
| CRIAR | `vf-broll/preparar_pasta_vf_broll.bat` | Wrapper para `preparar_pasta_vf_studio.bat` |
| CRIAR | `vf-broll/AGENTS.md` | Playbook enxuto (`<= 60` linhas) cobrindo busca free/fallback keyless, `review.html`, Ken Burns e modo `2b` sem MP4 |
| CRIAR | `vf-broll/README.md` | Documentação curta de chaves opcionais (`PEXELS_API_KEY`/`PIXABAY_API_KEY`), fallback keyless, CLI e 5 tools MCP |
| EDITAR | `mcp_registry.json` | Adicionar `vf-broll` em `packages` e `mcps` |
| EDITAR | `instalar_vf_studio.bat` | Adicionar `taskkill /F /IM vf-broll-mcp.exe >nul 2>nul` e atualizar título para `vf-studio v1.4.0` |
| EDITAR | `preparar_pasta_vf_studio.bat` | Atualizar título para `vf-studio v1.4.0` |
| EDITAR | `vf-core/tests/test_studio_setup.py` | Atualizar conjunto esperado de pacotes (`vf-core`, `vf-cut`, `vf-captions`, `vf-broll`) e MCPs (`vf-cut`, `vf-captions`, `vf-broll`) |
| CRIAR | `vf-broll/tests/test_broll_phase3_mcp_cli_setup.py` | Testes das 5 tools MCP, CLI subprocesso, `setup_local.py` isolado (`HOME` + `USERPROFILE`), wrappers `.bat` e `AGENTS.md <= 60` linhas |
| NÃO TOCAR | `vf-cut/src/*`, `vf-captions/src/*` | Código de produção dos pacotes irmãos congelado |

**Contratos e Invariantes:**

* **5 Tools MCP em `vf-broll/src/vf_broll/mcp_server.py`:**
1. `broll_health(work_dir: str = "") -> dict[str, Any]`
2. `broll_suggest_slots(job_state_path: str = "", video_path: str = "", transcript_path: str = "", max_slots: int = 12, min_gap_sec: float = 10.0, slot_duration_sec: float = 4.0) -> dict[str, Any]`
3. `broll_search(query: str, output_dir: str, kind: Literal["any", "video", "image"] = "any", orientation: Literal["landscape", "portrait", "any"] = "landscape", limit: int = 5, local_media_dir: str = "", providers: list[str] | None = None) -> dict[str, Any]`
4. `broll_apply(output_dir: str, items: list[dict[str, Any]], job_state_path: str = "", video_path: str = "", transcript_path: str = "", generate_review_html: bool = True, project_name: str = "") -> dict[str, Any]`
5. `broll_render(kdenlive_path: str, output_mp4_path: str = "", mode: Literal["preview", "final"] = "final", use_nvenc: bool = True, auto_suffix_if_locked: bool = True) -> dict[str, Any]`


* **`mcp_registry.json`:** adiciona `{"name": "vf-broll", "path": "vf-broll", "extras": [], "health_entry": "vf-broll"}` em `packages` e `{"name": "vf-broll", "project": "vf-broll", "extras": [], "entry": "vf-broll-mcp", "guide": "vf-broll/AGENTS.md"}` em `mcps`.
* **Variáveis de ambiente opcionais:** `PEXELS_API_KEY` e `PIXABAY_API_KEY` nunca são gravadas hardcoded em `opencode.json` nem logadas em erros.

**Passos (ordem estrita):**

1. Ler os 7 arquivos listados em `LER`.
2. Criar `vf-broll/src/vf_broll/{mcp_server,cli,setup_local}.py`, `instalar_vf_broll.bat`, `preparar_pasta_vf_broll.bat`, `AGENTS.md` (`<= 60` linhas) e `README.md`.
3. Editar `mcp_registry.json`, `instalar_vf_studio.bat`, `preparar_pasta_vf_studio.bat` e `vf-core/tests/test_studio_setup.py`.
4. Criar `vf-broll/tests/test_broll_phase3_mcp_cli_setup.py` validando as 5 tools MCP, CLI `uv run vf-broll health`, `setup_local.py`, wrappers `.bat` e `AGENTS.md <= 60` linhas.
5. Executar a validação global nos 4 pacotes do workspace.

**Edge Cases e Erros Previstos:**

* `broll_apply` sem `job_state_path` nem `video_path` -> `{"ok": False, "error_code": "missing_broll_input", ...}`.
* `broll_apply` com `local_path` inexistente -> `{"ok": False, "error_code": "broll_asset_missing", ...}`.
* `instalar_vf_studio.bat` alterado -> manter `chcp 65001`, `PYTHONUTF8=1`, `PYTHONIOENCODING=utf-8` e `taskkill` de `vf-cut-mcp.exe` para não quebrar `vf-cut/tests/test_v42_windows_ctc_and_editorial_fixes.py`.

**Validação (PASS/FAIL):**

* **Comando:**
```bash
(cd vf-core && uv run ruff check src tests && uv run pytest -q) && (cd vf-cut && uv run ruff check src tests && uv run pytest -q) && (cd vf-captions && uv run ruff check src tests && uv run pytest -q && uv run vf-captions health) && (cd vf-broll && uv sync --group dev && uv run ruff check src tests && uv run pytest -q && uv run vf-broll health)

```


* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` nos 4 pacotes (`vf-core`, `vf-cut`, `vf-captions`, `vf-broll`), `vf-captions health` e `vf-broll health` com `"ok": true`.
````

## File: PLAN-vf-studio-v2.md
````markdown
## TL;DR

* **Objetivo:** Corrigir na raiz todos os problemas observados na `v1.5.0` (ausência de `vf-cut` no `opencode.json`, filtros ocultos por `internal_added="237"` no Kdenlive GUI, áudio alto/sem ducking/A1 travado por true peak, Wikimedia HTTP 403, falta de vídeos B-roll/SFX keyless, imagens sem cover-crop e CTC inativo no `vf-captions`), implementar **`vf-shorts` v1.0.0** (OpusClip 9:16 com face tracking + split-screen), implementar **`vf-motion` v1.0.0** (Web Animation com alfa real via Edge/Chrome + captura web + 2.5D `frei0r.c0rners` + Texto Atrás do Apresentador) e finalizar o **`vf-studio` v2.0.0** com perfis de MCP e receita `/teste-completo` gerando **1 `.kdenlive` longo unificado** (com decupagem + `>= 1` vídeo e `1` imagem B-roll a cada `45 s` + áudio nivelado/ducked/SFX + motion + legendas smart alinhadas) **e 3 projetos `.kdenlive` de 3 Shorts distintos**, sem nenhum `.mp4` automático.
* **Plano:** 9 fases em ordem sequencial (`Fase 1` -> `Fase 9`).
* **Critério global de pronto:** `ruff check src tests` e `pytest -q` com exit code `0` e `0 failed` nos 7 pacotes (`vf-core`, `vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`, `vf-shorts`, `vf-motion`) + todos os `health` com `"ok": true` + provas reais via `melt.exe` + `test_studio_setup.py` validando os 6 MCPs e a receita `/teste-completo`.

## Protocolo de Execução (OpenCode | DeepSeek V4.1 Flash 1017)

* Execute 1 fase por sessão limpa, respeitando estritamente a ordem numérica (`Fase 1` -> `Fase 9`).
* Leia SOMENTE os arquivos listados em `LER` e `EDITAR` da fase atual antes de editar.
* **Proibido:** tocar arquivos fora da lista; truncar código (`...`, `TODO`, `pass`, placeholders); silenciar exceções; desativar, pular ou enfraquecer testes/linters; adicionar dependências não listadas; implementar síntese procedural de áudio/SFX/música ou vídeo/imagem fake em código de produção; mockar `ffmpeg`/`ffprobe`/`melt` nos testes de mídia (rede HTTP em testes unitários usa `httpx.MockTransport`); gerar `.mp4` automaticamente fora das tools `*_render`; escrever a flag NVENC proibida com underscore sob `src/`; tocar no `opencode.json` global (`~/.config/opencode/` ou `%APPDATA%\opencode`); criar abstrações fora do especificado.
* **Qualidade obrigatória no escopo tocado:** funções curtas e coesas, *early returns*, DRY, tipagem estrita, remoção de código morto e imports não usados.
* **Circuit Breaker:** Execute a validação exata ao final da fase. Em falha, faça no máximo 2 tentativas de correção focada. Persistindo o erro, PARE imediatamente e retorne: arquivo, linha, causa provável e output bruto do erro.

## Fase 1: Hotfix `vf-core` — XML Nativo Kdenlive 26.08.2, `crop`, `2.5D`, `dialogue_wav`, `.env` e Fix Registro `vf-cut` [P0]

### TL;DR

Remove `internal_added="237"` de todos os filtros editáveis em `vf-core/kdenlive.py`, adiciona suporte nativo a `crop`, `frei0r.c0rners` (2.5D) e substituição de áudio normalizado na `A1` via `envelope.py` (sem tocar nos cortes de vídeo da `V1`), cria o loader `.env` e blinda `tools/vf_studio_setup.py` para que `vf-cut` nunca fique ausente do `opencode.json`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-core/src/vf_core/kdenlive.py` | Inspecionar emissão de filtros `qtblend`, `volume`, `fadein`, `fadeout` e `KdenliveClipItem` |
| LER | `vf-core/src/vf_core/envelope.py` | Inspecionar alocação de bin assets, `A1` e trilhas `V2+`/`A2+` |
| LER | `vf-core/src/vf_core/__init__.py` | Conferir reexportações públicas |
| LER | `tools/vf_studio_setup.py` | Auditar `register_mcps` e `create_quick_test` para garantir inclusão obrigatória de `vf-cut` e todos os MCPs |
| LER | `vf-core/tests/test_core_phase2_kdenlive_and_melt.py` | Conferir testes de filtros e `melt.exe` |
| LER | `vf-core/tests/test_core_phase4_envelope.py` | Conferir testes de `envelope.py` |
| LER | `vf-core/tests/test_studio_setup.py` | Conferir testes de `register_mcps` e `create_quick_test` |
| CRIAR | `vf-core/src/vf_core/env.py` | `load_workspace_env(search_from: Path |
| EDITAR | `vf-core/src/vf_core/kdenlive.py` | Remover `internal_added="237"` de filtros de usuário (`qtblend`, `volume`, `fadein`, `fadeout`, `fade_from_black`, `fade_to_black`, `crop`, `frei0r.c0rners`); alinhar `qtblend`/`volume`/`fadein`/`fadeout` ao XML nativo 26.08.2; adicionar `KdenliveCropSpec` e `KdenliveCornersSpec` em `KdenliveClipItem` |
| EDITAR | `vf-core/src/vf_core/envelope.py` | Deduplicar bin assets por `(kind, resolved_path)`; suportar `manifest.meta["dialogue_wav_path"]` substituindo apenas a trilha `A1` mantendo `V1` intacta; propagar `meta["crop"]`, `meta["corners"]` e `z_hint` ordenado (`V2`, `V3`, `V4`) |
| EDITAR | `vf-core/src/vf_core/__init__.py` | Reexportar `load_workspace_env`, `KdenliveCropSpec`, `KdenliveCornersSpec` |
| EDITAR | `tools/vf_studio_setup.py` | Garantir em `register_mcps()` que todos os MCPs selecionados (incluindo `"vf-cut"` no padrão) sejam gravados e validados no JSON final (fail-closed `SetupError("missing_registered_mcp")`) |
| EDITAR | `vf-core/tests/test_core_phase2_kdenlive_and_melt.py` | Travar ausência de `internal_added` em filtros de clipe/ganho ativo; testar `load_workspace_env`; adicionar provas reais no `melt.exe` para `crop` (split-screen sem vazamento) e `frei0r.c0rners` (2.5D) |
| EDITAR | `vf-core/tests/test_core_phase4_envelope.py` | Testar deduplicação de bin asset em loop, `dialogue_wav_path` na `A1` mantendo `V1` multi-corte, e propagação de `crop`/`corners`/`z_hint` |
| EDITAR | `vf-core/tests/test_studio_setup.py` | Asserção explícita garantindo `"vf-cut"` presente em `opencode.json` em `register_mcps()` e `create_quick_test()` |
| NÃO TOCAR | `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-audio/*` | Pacotes irmãos tratados nas fases seguintes |

**Contratos e Invariantes:**

* **`vf-core/src/vf_core/env.py`:** `load_workspace_env(search_from: Path | None = None) -> list[str]` procura `.env` em `Path.cwd()` e subindo até 4 níveis de `search_from` (ou `Path(__file__).resolve()`), faz parse `KEY=VALUE` removendo aspas externas e ignorando comentários `#`, preenche `os.environ[key]` apenas se ausente/vazia e retorna somente os nomes das chaves carregadas (nunca valores).
* **XML nativo Kdenlive 26.08.2 (`vf-core/src/vf_core/kdenlive.py`):**
* `internal_added="237"` é permitido **apenas** nos 3 filtros mixer desabilitados (`disable="1"`), nos filtros master (`disable="1"`), nas `<transition>` de sequência e em `avfilter.subtitles`.
* Todos os filtros editáveis de clipe e de ganho ativo de trilha **NUNCA** emitem `internal_added`.
* `qtblend`: sem `in`/`out` na tag `<filter>`, com propriedades `rotate_center="0"`, `mlt_service="qtblend"`, `kdenlive_id="qtblend"`, `compositing="0"`, `distort="0"`, `rect` com opacidade `%.6f`, `rotate_anchor`, `rotation` e `kdenlive:collapsed="0"`.
* `volume` (clipe e trilha ativa): `window="75"`, `max_gain="20dB"`, `channel_mask="-1"`, `mlt_service="volume"`, `kdenlive_id="volume"`, `level`, `kdenlive:collapsed="0"`.
* `fadein`/`fadeout` de áudio: `window="75"`, `max_gain="20dB"`, `channel_mask="-1"`, `mlt_service="volume"`, `kdenlive_id="fadein"`/`"fadeout"`, `gain="0"`, `end="1"` (ou `gain="1"`, `end="0"` no fadeout) com `in`/`out` no tempo da fonte.
* `KdenliveCropSpec(BaseModel)` (`extra="forbid"`): `left: int = Field(default=0, ge=0)`, `right: int = Field(default=0, ge=0)`, `top: int = Field(default=0, ge=0)`, `bottom: int = Field(default=0, ge=0)` — emitido como `<filter><property name="mlt_service">crop</property><property name="kdenlive_id">crop</property><property name="left">...</property><property name="right">...</property><property name="top">...</property><property name="bottom">...</property><property name="center">0</property><property name="use_profile">0</property><property name="kdenlive:collapsed">0</property></filter>` **antes** de `qtblend`.
* `KdenliveCornersSpec(BaseModel)` (`extra="forbid"`): `tl_x: float`, `tl_y: float`, `tr_x: float`, `tr_y: float`, `br_x: float`, `br_y: float`, `bl_x: float`, `bl_y: float` (todos `[0.0, 1.0]`), `feather: float = Field(default=0.0, ge=0.0, le=1.0)` — emitido como filtro `mlt_service="frei0r.c0rners"`, `kdenlive_id="frei0r.c0rners"` com propriedades `"0"`..`"7"` (coordenadas), `"8"="0.333333"`, `"9"="0.333333"`, `"10"="0"`, `"11"=f"{feather:.6f}"`, `kdenlive:collapsed="0"` **antes** de `qtblend`.


* **`vf-core/src/vf_core/envelope.py`:**
* Deduplicação de bin: chave `(asset.kind, Path(asset.path).expanduser().resolve().as_posix())` reutiliza o mesmo `asset_id` do bin em múltiplos `KdenliveClipItem` (ex.: 4 loops da mesma música viram 1 item no Project Bin).
* Quando `manifest.stage == "audio"` e `manifest.meta.get("dialogue_wav_path")` apontar para um WAV existente: adiciona o WAV como asset de áudio no bin e substitui os clipes de `A1` por 1 clipe contínuo `[0, total_video_frames)` apontando para esse WAV (`av_group_key=""`), preservando **100% dos cortes de vídeo em `V1**` e `0` `.mp4` gerado.
* Ordenação determinística de trilhas de vídeo em `envelope.py`: entradas de `broll` e `motion` ordenadas por `(entry.z_hint, entry.start_sec)`, garantindo `V1` (base) < `V2` (B-roll `z_hint=10`) < `V3` (motion/letreiro `z_hint=20`) < `V4` (apresentador recortado `z_hint=30`).



**Passos (ordem estrita):**

1. Ler os 7 arquivos listados em `LER`.
2. Criar `vf-core/src/vf_core/env.py` e editar `vf-core/src/vf_core/{kdenlive,envelope,__init__}.py`.
3. Editar `tools/vf_studio_setup.py` garantindo registro e validação fail-closed de todos os MCPs esperados (incluindo `"vf-cut"`).
4. Atualizar `test_core_phase2_kdenlive_and_melt.py` (incluindo testes reais no `melt.exe` para `crop` em split-screen 720x1280 e `frei0r.c0rners` 2.5D), `test_core_phase4_envelope.py` e `test_studio_setup.py`.

**Edge Cases e Erros Previstos:**

* `dialogue_wav_path` listado em `manifests/audio.json` mas arquivo ausente em disco -> fail-closed `FileNotFoundError("dialogue_wav_missing")`.
* `KdenliveCropSpec(left=0, right=0, top=0, bottom=0)` -> não emitir filtro `crop` vazio.
* `frei0r.c0rners` indisponível em ambiente Linux sem pacote `frei0r` -> `validate_kdenlive_file()` valida o XML normalmente; subteste `melt.exe` de 2.5D verifica disponibilidade de `frei0r.c0rners` em `melt -query filters` antes de rodar assert de pixels.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-core && uv run ruff check src tests && uv run pytest -q`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff` e `0 failed` (com provas reais no `melt.exe` passando no Windows).

## Fase 2: Hotfix `vf-audio` v1.1 — Diálogo `-16 LUFS` Sem Clipping (`normalized_wav`), Ducking Real (`0.40 s`) e SFX Keyless Sem 403 [P0]

### TL;DR

Corrige os 3 bugs reais do `vf-audio`: quando o true peak impede atingir `-16 LUFS` na `A1` só com ganho linear (ex.: `-26.97 LUFS` travado em `+4.43 dB`), gera automaticamente `assets/audio/dialogue_a1_norm.wav` via `normalize_loudness_2pass` (mantendo `V1` intacta e `0` `.mp4`); pré-atenua o WAV da música no disco com ducking em pausas `>= 0.40 s`; e corrige Wikimedia 403 (User-Agent oficial) + adiciona **Internet Archive** keyless para garantir SFX e música mesmo sem chaves de API.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-audio/src/vf_audio/{models,dialogue,ducking,providers,pipeline,mcp_server}.py` | Inspecionar implementação atual completa do `vf-audio` |
| LER | `vf-audio/tests/test_audio_phase{1_providers,2_ducking_and_cues,3_kdenlive_e2e,4_mcp_cli_setup}.py` | Conferir testes atuais |
| EDITAR | `vf-audio/src/vf_audio/__init__.py` e `vf-audio/pyproject.toml` | Atualizar versão para `"1.1.0"` |
| EDITAR | `vf-audio/src/vf_audio/models.py` | Adicionar `"archive"` em `AudioProvider`, `DialogueNormMode = Literal["auto", "track_gain", "normalized_wav"]`, e campos `dialogue_mode_used: str = ""` e `dialogue_wav_path: str = ""` em `AudioApplyResult` |
| EDITAR | `vf-audio/src/vf_audio/dialogue.py` | Implementar `build_normalized_dialogue_wav(base_timeline, dest_wav_path, *, target_lufs=-16.0, true_peak_dbtp=-1.5)` costurando apenas o áudio (`-vn`) de todos os clipes da `A1` em sincronia exata de frames + `normalize_loudness_2pass()` |
| EDITAR | `vf-audio/src/vf_audio/ducking.py` | Alterar defaults para `merge_pause_sec=0.40`, `ramp_down_sec=0.18`, `ramp_up_sec=0.45` |
| EDITAR | `vf-audio/src/vf_audio/providers.py` | Chamar `load_workspace_env()`, usar User-Agent Wikimedia-compliant (`VFStudio/2.0 ([https://github.com/ticosanjr/vf-studio](https://github.com/ticosanjr/vf-studio); contact@bernardes.ai) httpx`) + header `Api-User-Agent`, corrigir Wikimedia com `filetype:audio`, adicionar provedor keyless `archive` (Internet Archive `mediatype:audio`, licenças `publicdomain`/`zero`/`by`), e fallback automático de token curto (`whoosh`, `click`, `bell`, `chime`) para SFX |
| EDITAR | `vf-audio/src/vf_audio/pipeline.py` | Em `apply_audio_project()`: (1) se `dialogue_mode == "normalized_wav"` ou (`dialogue_mode == "auto"` e `target_lufs - (measured_lufs + linear_gain) > 1.5`), gerar `assets/audio/dialogue_a1_norm.wav` (`-16.0 LUFS / -1.5 dBTP`) e gravar `meta["dialogue_wav_path"]` em `manifests/audio.json` (zerando `dialogue_gain_db` na trilha); (2) pré-atenuar música WAV para `-16 + base_gain_db` (`-34 LUFS` default) e aplicar keyframes relativos `0 dB` / `duck_gain_db - base_gain_db` (`-12 dB`) |
| EDITAR | `vf-audio/src/vf_audio/mcp_server.py` e `cli.py` | Expor `dialogue_mode: Literal["auto", "track_gain", "normalized_wav"] = "auto"` em `audio_apply` e `--dialogue-mode` no CLI |
| EDITAR | `vf-audio/tests/test_audio_phase{1_providers,2_ducking_and_cues,3_kdenlive_e2e,4_mcp_cli_setup}.py` | Validar User-Agent Wikimedia, provedor keyless `archive`, fallback de token curto SFX, `dialogue_mode="auto"` ativando `dialogue_a1_norm.wav` num vídeo `-27 LUFS` com pico alto, WAV de música pré-atenuado (`<= -28 LUFS`), ducking real em pausa de `0.6 s` no `melt.exe` e 1 único bin asset para música em loop |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-broll/*` | Pacotes irmãos congelados nesta fase |

**Contratos e Invariantes:**

* **`USER_AGENT` em `providers.py`:** `"VFStudio/2.0 ([https://github.com/ticosanjr/vf-studio](https://github.com/ticosanjr/vf-studio); contact@bernardes.ai) httpx"` enviado em `User-Agent` e `Api-User-Agent`.
* **`build_normalized_dialogue_wav(base_timeline, dest_wav_path, *, target_lufs=-16.0, true_peak_dbtp=-1.5) -> dict[str, Any]`:**
* Itera os clipes da `A1` de `base_timeline` em ordem de `timeline_in_frame`, insere silêncio exato para eventuais gaps, extrai cada trecho de áudio (`-vn`, `48000 Hz`, estéreo, `pcm_s16le`) em blocos (`<= 16` clipes por invocação FFmpeg para não estourar limite de linha de comando Windows), concatena e normaliza via `vf_core.audio.normalize_loudness_2pass()` gravando atomicamente em `dest_wav_path`.
* Valida via `probe_media(dest_wav_path)` que `abs(wav_duration - expected_duration) <= 0.25 s`.


* **Música pré-atenuada + ducking real:** `assets/audio/<uid>.wav` recebe normalização `-16 LUFS` + ganho linear `base_gain_db` (default `-18 dB` -> `-34 LUFS`). Keyframes de ducking no XML operam em valores relativos (`0.0 dB` nas pausas `>= 0.40 s`, `duck_gain_db - base_gain_db` = `-12.0 dB` durante a fala).

**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Atualizar `vf-audio/pyproject.toml`, `src/vf_audio/{__init__,models,dialogue,ducking,providers,pipeline,mcp_server,cli}.py`.
3. Atualizar os 4 arquivos de teste de `vf-audio` cobrindo todas as correções com provas reais de FFmpeg e `melt.exe`.

**Edge Cases e Erros Previstos:**

* Vídeo com pico de `-2.0 dBTP` e fala a `-27 LUFS` (`raw_gain=+11`, `peak_headroom=+0.5`) em `dialogue_mode="auto"` -> aciona `dialogue_a1_norm.wav`, atingindo `-16.0 ± 1.0 LUFS` e `TP <= -1.5 dBTP` sem clipping e com `0` `.mp4`.
* Vídeo com `dialogue_mode="track_gain"` -> preserva estritamente os clipes originais em `A1` aplicando apenas `gain_db` na trilha.
* Query SFX multi-palavra retornando `0` em Openverse/Wikimedia/Archive -> tenta fallback com 1º token (`"whoosh"`, `"click"`, `"pop"`, `"bell"`) antes de retornar lista vazia.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-audio && uv run ruff check src tests && uv run pytest -q && uv run vf-audio health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-audio health` retornando `"ok": true`.

## Fase 3: Hotfix `vf-broll` v1.1 — Cover-Crop Full-Frame, Densidade `1 Vídeo + 1 Imagem / 45 s` e Vídeos Keyless Sem 403 [P0]

### TL;DR

Corrige todos os problemas reais do `vf-broll`: User-Agent Wikimedia-compliant + `prop=imageinfo` + `filetype:video`, adiciona provedores keyless de vídeo (**Internet Archive** e **NASA Images/Video**) + `.env`, aplica *cover-crop* full-frame (`ImageOps.fit` `1.20x` Lanczos) em toda imagem para preencher 100% da tela com Ken Burns visível, e gera slots pareados garantindo **pelo menos 1 vídeo e 1 imagem para cada 45 segundos** do vídeo editado.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-broll/src/vf_broll/{models,providers,slot_selector,pipeline,mcp_server,cli}.py` | Inspecionar implementação atual completa do `vf-broll` |
| LER | `vf-broll/tests/test_broll_phase{1_providers_and_motion,2_kdenlive_e2e,3_mcp_cli_setup}.py` | Conferir testes atuais |
| EDITAR | `vf-broll/pyproject.toml` e `vf-broll/src/vf_broll/__init__.py` | Atualizar versão para `"1.1.0"` |
| EDITAR | `vf-broll/src/vf_broll/models.py` | Adicionar `"archive"` e `"nasa"` em `BrollProvider` e `suggested_motion: KenBurnsMotion = "zoom_in"` em `BrollSlotSuggestion` |
| EDITAR | `vf-broll/src/vf_broll/providers.py` | Chamar `load_workspace_env()`, corrigir Wikimedia (`User-Agent` + `Api-User-Agent` conformes, `prop=imageinfo`, `filetype:video`), adicionar `_archive_video_candidates()` (Internet Archive MP4 CC0/PD `<= 60 MB`) e `_nasa_video_candidates()` (`[https://images-api.nasa.gov/search?media_type=video](https://images-api.nasa.gov/search?media_type=video)`, domínio público), e fallback de query curta |
| EDITAR | `vf-broll/src/vf_broll/slot_selector.py` | Implementar `density_sec: float = 45.0` e `pair_video_and_image: bool = True`: para cada janela de `45 s`, gera **1 slot `"video"` e 1 slot `"image"**` (mínimo 1 de cada em vídeos `< 45 s`), alternando `suggested_motion` (`zoom_in`, `pan_left`, `zoom_out`, `pan_right`) |
| EDITAR | `vf-broll/src/vf_broll/pipeline.py` | Preparar toda imagem via `_prepare_cover_image()` (`ImageOps.exif_transpose` + `ImageOps.fit` para `1.20x` do canvas em `assets/broll/<asset_id>.png`) para eliminar bordas laterais/imagens pequenas no meio da tela |
| EDITAR | `vf-broll/src/vf_broll/mcp_server.py` e `cli.py` | Atualizar defaults de `broll_suggest_slots` (`max_slots=0`, `density_sec=45.0`, `pair_video_and_image=True`) |
| EDITAR | `vf-broll/tests/test_broll_phase{1_providers_and_motion,2_kdenlive_e2e,3_mcp_cli_setup}.py` | Validar User-Agent Wikimedia, `archive` + `nasa` via `MockTransport`, regra `>= 1 vídeo + 1 imagem / 45 s` (ex.: `900 s` -> `>= 20` vídeos + `>= 20` imagens), cover-crop 100% full-frame de imagem vertical `736x1472` no `melt.exe` (zero barras pretas nas bordas) e ausência de `internal_added` nos filtros `qtblend` |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-audio/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **Densidade em `slot_selector.py::suggest_broll_slots(transcript, *, max_slots=0, min_gap_sec=10.0, slot_duration_sec=4.0, skip_initial_sec=2.0, density_sec=45.0, pair_video_and_image=True)`:**
* Calcula `window_count = max(1, int(math.floor(duration / density_sec)))` quando `duration >= density_sec`, senão `1`.
* Para cada janela `w` em `0..window_count-1`: seleciona 1 slot `"video"` na 1ª metade da janela e 1 slot `"image"` na 2ª metade da janela (respeitando `min_gap_sec`, buscando a sentença mais rica de cada metade ou ancorando no centro da metade se a fala estiver contínua), garantindo `video_slots >= window_count` e `image_slots >= window_count` quando `max_slots == 0`.
* Se `max_slots > 0`, trunca mantendo equilíbrio vídeo/imagem ao longo de todo o vídeo.


* **Cover-crop em `pipeline.py::_prepare_cover_image`:** garante dimensões pares `int(round(canvas_w * 1.20))` × `int(round(canvas_h * 1.20))` (ex.: `2304x1296` em 16:9, `1296x2304` em 9:16), sempre RGB sem transparência quebrada, gravado atomicamente em `output_dir / "assets" / "broll" / f"{asset_id}.png"`.
* **Cascata de vídeo keyless:** `pexels` -> `pixabay` -> `archive` -> `nasa` -> `wikimedia` -> `local`.

**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Editar `vf-broll/pyproject.toml` e `vf-broll/src/vf_broll/{__init__,models,providers,slot_selector,pipeline,mcp_server,cli}.py`.
3. Atualizar os 3 arquivos de teste de `vf-broll` incluindo prova real no `melt.exe` de imagem vertical `736x1472` cobrindo 100% do canvas `1280x720` sem barras pretas e se movendo em `qtblend`.

**Edge Cases e Erros Previstos:**

* Vídeo curto (`20 s`) -> `window_count = 1`, retorna `1` slot `"video"` + `1` slot `"image"` dentro de `[2.0, 20.0]` sem sobreposição.
* Imagem com orientação EXIF rotacionada -> corrigida por `ImageOps.exif_transpose` antes do `fit`.
* Vídeo B-roll baixado de Internet Archive/NASA com áudio -> `envelope.py` monta em trilha `V2` com `hide="audio"` e `set.test_audio="1"`, garantindo que nunca vaze áudio do B-roll por cima do apresentador.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-broll && uv run ruff check src tests && uv run pytest -q && uv run vf-broll health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-broll health` retornando `"ok": true`.

## Fase 4: Hotfix `vf-captions` v1.1.1 — Alinhador CTC Vetorizado GPU Real + Ativação no Registry [P0]

### TL;DR

Substitui o Viterbi lento em loop Python de `vf-captions/aligner.py` por Viterbi vetorizado NumPy com pad `0.15 s`, normalização PT-BR de números/acentos, delimitador `|` e cache em disco, configura `pytorch-cu128` em `vf-captions/pyproject.toml` e ativa `extras: ["asr", "align"]` no `mcp_registry.json` para que o alinhamento fonético rode de fato na RTX 3060.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-cut/src/vf_cut/aligner.py` | Referência do Viterbi vetorizado NumPy e normalização PT-BR (somente leitura; proibido importar `vf_cut`) |
| LER | `vf-captions/pyproject.toml` | Conferir `sources` e `optional-dependencies` |
| LER | `vf-captions/src/vf_captions/{aligner,chunker,models,pipeline,mcp_server}.py` | Inspecionar integração atual do alinhador |
| LER | `mcp_registry.json` | Conferir extras de `vf-captions` |
| LER | `vf-core/tests/test_studio_setup.py` | Conferir asserções de extras no registry |
| EDITAR | `vf-captions/pyproject.toml` | Atualizar versão para `"1.1.1"`, adicionar `[[tool.uv.index]] pytorch-cu128` (`explicit = true`) e `torch = { index = "pytorch-cu128" }` em `[tool.uv.sources]` |
| EDITAR | `vf-captions/src/vf_captions/__init__.py` | Atualizar `__version__ = "1.1.1"` |
| EDITAR | `vf-captions/src/vf_captions/aligner.py` | Implementar Viterbi vetorizado NumPy, `ALIGNER_PAD_SEC = 0.15`, normalização PT-BR de dígitos e acentos, delimitador ` |
| EDITAR | `vf-captions/src/vf_captions/{models,chunker,pipeline,mcp_server}.py` | Expor `alignment_reason` em `CaptionGenerateResult`, `aligner` em `captions_health`, e quando `alignment_applied=True` usar `max_sentence_tail_expand_sec=0.12` + `effective_tail_linger=min(tail_linger_sec, 0.14)` |
| EDITAR | `mcp_registry.json` e `vf-core/tests/test_studio_setup.py` | Atualizar `extras` de `vf-captions` para `["asr", "align"]` em `packages` e `mcps` |
| EDITAR | `vf-captions/tests/test_captions_sync_fix.py` | Adicionar testes do Viterbi vetorizado (números `"2026"`, `"30%"`, acentos `"ação público"`, delimitador ` |
| NÃO TOCAR | `vf-cut/*`, `vf-broll/*`, `vf-audio/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **Isolamento AST:** `0` imports de `vf_cut` em `vf-captions/src/vf_captions/`.
* **Sem `AutoProcessor`/`pyctcdecode`/`kenlm`:** monta `Wav2Vec2Processor(feature_extractor=Wav2Vec2FeatureExtractor.from_pretrained(...), tokenizer=Wav2Vec2CTCTokenizer.from_pretrained(...))` e move inputs para o device real do modelo.
* **Cache em disco:** chave SHA-256 de `(model_id, round(source_start, 3), round(source_end, 3), text)` gravada atomicamente em `cache_dir / "aligned_captions_cache.json"`.

**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Editar `vf-captions/pyproject.toml` e `vf-captions/src/vf_captions/{__init__,aligner,models,chunker,pipeline,mcp_server}.py`.
3. Editar `mcp_registry.json` e `vf-core/tests/test_studio_setup.py`.
4. Atualizar `vf-captions/tests/test_captions_sync_fix.py`.

**Edge Cases e Erros Previstos:**

* Palavra só pontuação (`"..."`, `"—"`) -> interpolada entre vizinhas sem falhar o Viterbi.
* CUDA OOM -> fallback único para CPU com `device_used="cpu"`.
* Cache JSON corrompido -> ignorado sem falhar, sobrescrito atomicamente ao final.

**Validação (PASS/FAIL):**

* **Comando:** `(cd vf-core && uv run ruff check src tests && uv run pytest -q) && (cd vf-captions && uv sync --group dev --extra asr --extra align && uv run ruff check src tests && uv run pytest -q && uv run vf-captions health)`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-captions health` retornando `"ok": true` e `"aligner": {"ok": true, ...}`.

## Fase 5: Criar `vf-shorts` v1.0 — Core (`hook_selector`, `face_tracker` OpenCV) e Pipeline 9:16 (`FULL_FACE` + `SPLIT_SCREEN`) [P0]

### TL;DR

Cria o pacote irmão **`vf-shorts` v1.0.0** (sem PyTorch duplicado; usa `opencv-python-headless` offline), selecionando 3–5 ganchos virais (`25–55 s`), rastreando o rosto do apresentador com deadzone + EMA (`<= 25` keyframes `qtblend`), fatiando `BaseTimeline` + `EditedTranscript` para pasta-envelope 9:16 própria do Short e montando projetos `full_face` e `split_screen` comprovados via `melt.exe`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-core/src/vf_core/{kdenlive,envelope,transcript,melt}.py` | Usar `KdenliveCropSpec`, `BaseTimeline`, `compile_envelope_kdenlive`, `resolve_transcript`, `render_kdenlive_mp4` |
| LER | `vf-broll/pyproject.toml` | Espelhar configuração `hatchling`, `ruff`, `pytest` |
| CRIAR | `vf-shorts/pyproject.toml` | Pacote `vf-shorts` (`fastmcp>=2.12,<3`, `numpy>=1.26`, `opencv-python-headless>=4.10`, `pillow>=10`, `pydantic>=2.8`, `vf-core` editável `../vf-core`; dev `pytest`, `ruff`) |
| CRIAR | `vf-shorts/src/vf_shorts/__init__.py` | Exportar `__version__ = "1.0.0"` |
| CRIAR | `vf-shorts/src/vf_shorts/models.py` | Schemas `ConfigDict(extra="forbid")`: `ShortLayout`, `ShortHookCandidate`, `FaceTrackPoint`, `ShortCreateResult` |
| CRIAR | `vf-shorts/src/vf_shorts/hook_selector.py` | `suggest_short_hooks()` selecionando `>= 3` ganchos não sobrepostos (`25–55 s`, frases completas, score transparente e `recommended_layout`) |
| CRIAR | `vf-shorts/src/vf_shorts/face_tracker.py` | `track_speaker_centers()` (OpenCV Haar embutido em `cv2.data.haarcascades`, amostragem `2 fps` via FFmpeg) e `build_smoothed_crop_keyframes()` (deadzone `9%`, EMA `0.25`, cap `<= 25` keyframes) |
| CRIAR | `vf-shorts/src/vf_shorts/pipeline.py` | `slice_base_timeline()`, `slice_edited_transcript()`, `create_short_project()` (zero `.mp4` automático) e `render_short_kdenlive()` (opt-in via `melt.exe`) |
| CRIAR | `vf-shorts/tests/test_shorts_phase1_hooks_and_tracker.py` | Testes de isolamento AST, `suggest_short_hooks`, suavização/deadzone/cap `<= 25` keyframes e execução real do tracker |
| CRIAR | `vf-shorts/tests/test_shorts_phase2_kdenlive_e2e.py` | Testes E2E reais com FFmpeg + `melt.exe` provando `full_face` 9:16 e `split_screen` (metade superior azul + metade inferior verde + `.ass` 9:16, sem vazamento entre metades e `0` `.mp4` automático) |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-audio/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **Isolamento AST:** `vf-shorts/src/vf_shorts/` importa apenas stdlib, `cv2`, `numpy`, `PIL`, `pydantic`, `fastmcp` e `vf_core`.
* **`slice_base_timeline(base, start_sec, end_sec, *, target_width=1080, target_height=1920)`:** recorta todos os clipes de `V1`/`A1` que intersectam `[start_frame, end_frame)` reindexando `timeline_in_frame` a partir de `0` (mantendo `source_in_frame` real no vídeo bruto — modo `2b` sem MP4 intermediário).
* **`slice_edited_transcript(transcript, start_sec, end_sec, *, target_width=1080, target_height=1920)`:** desloca `edited_start_sec`/`edited_end_sec` por `-start_sec` preservando `source_start_sec`/`source_end_sec` (compatível com alinhador CTC do `vf-captions` direto no Short).
* **`create_short_project(...)`:**
* `layout == "full_face"`: `V1` com `qtblend` cover (`1080x1920`) seguindo `5..25` keyframes suavizados do `face_tracker`.
* `layout == "split_screen"`: `top_h = int(round(target_height * split_ratio))` (par), `bottom_h = target_height - top_h`. `V1` (apresentador) aplica `KdenliveCropSpec` + `qtblend` restrito ao retângulo superior `(0, 0, target_width, top_h)`; `V2` (metade inferior) recebe `bottom_media_path` (imagem cover-cropped `target_width x bottom_h` ou vídeo B-roll/tela) ou segunda instância do vídeo original recortada para `(0, top_h, target_width, bottom_h)` quando `bottom_media_path is None`.
* Grava em `output_dir / short_name/`: `<short_name>_base_timeline.json`, `<short_name>_edited_transcript.json`, `<short_name>_job_state.json` e `<short_name>.kdenlive`. Zero `.mp4` gerado.



**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Criar `vf-shorts/pyproject.toml` e `vf-shorts/src/vf_shorts/{__init__,models,hook_selector,face_tracker,pipeline}.py`.
3. Criar `test_shorts_phase1_hooks_and_tracker.py` e `test_shorts_phase2_kdenlive_e2e.py` (com render real no `melt.exe` validando pixels da metade superior e inferior do split-screen e dimensões `720x1280`).

**Edge Cases e Erros Previstos:**

* Vídeo `< 25 s` em `suggest_short_hooks` -> aceita janela única se `>= 8.0 s`, senão `[]`.
* `bottom_media_path` inexistente -> `FileNotFoundError("short_bottom_media_missing")`.
* `end_sec <= start_sec` ou `start_sec >= edited_duration_sec` -> `ValueError("invalid_short_bounds")`.
* Rosto ausente por vários segundos -> mantém último `anchor_cx` estável sem salto.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-shorts && uv sync --group dev && uv run ruff check src tests && uv run pytest -q`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff` e `0 failed` (com prova real de split-screen no `melt.exe` passando no Windows).

## Fase 6: `vf-shorts` — MCP (4 Tools), CLI, `setup_local.py`, Wrappers e `AGENTS.md` [P1]

### TL;DR

Expõe as 4 tools MCP (`shorts_health`, `shorts_suggest_hooks`, `shorts_create`, `shorts_render`) e o CLI do `vf-shorts`, cria `setup_local.py`, wrappers `.bat`, `AGENTS.md` (`<= 60` linhas) e `README.md`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-shorts/src/vf_shorts/{models,hook_selector,pipeline}.py` | Conectar tools MCP e CLI |
| LER | `vf-audio/src/vf_audio/{mcp_server,cli,setup_local}.py` | Espelhar padrão de `@tool_guard`, CLI e registro local |
| LER | `vf-audio/instalar_vf_audio.bat` e `preparar_pasta_vf_audio.bat` | Espelhar wrappers Windows |
| CRIAR | `vf-shorts/src/vf_shorts/mcp_server.py` | FastMCP stdio (`vf-shorts`) com 4 tools + `@tool_guard` |
| CRIAR | `vf-shorts/src/vf_shorts/cli.py` | CLI `vf-shorts` (`health`, `suggest-hooks`, `create`, `render`) |
| CRIAR | `vf-shorts/src/vf_shorts/setup_local.py` | Registro local seguro de `"vf-shorts"` em `<TARGET_DIR>/opencode.json` |
| CRIAR | `vf-shorts/instalar_vf_shorts.bat` e `preparar_pasta_vf_shorts.bat` | Wrappers do instalador unificado |
| CRIAR | `vf-shorts/AGENTS.md` e `vf-shorts/README.md` | Playbook (`<= 60` linhas) e documentação |
| CRIAR | `vf-shorts/tests/test_shorts_phase3_mcp_cli_setup.py` | Testes das 4 tools MCP, CLI `vf-shorts health`, `setup_local.py` isolado (`HOME` + `USERPROFILE`), wrappers `.bat` e `AGENTS.md <= 60` linhas |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-audio/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **4 Tools MCP:**
1. `shorts_health(work_dir: str = "") -> dict[str, Any]`
2. `shorts_suggest_hooks(job_state_path: str = "", video_path: str = "", transcript_path: str = "", max_hooks: int = 5, min_duration_sec: float = 25.0, max_duration_sec: float = 55.0) -> dict[str, Any]`
3. `shorts_create(output_dir: str, start_sec: float, end_sec: float, job_state_path: str = "", video_path: str = "", transcript_path: str = "", layout: Literal["full_face", "split_screen"] = "full_face", bottom_media_path: str = "", bottom_media_start_sec: float = 0.0, subtitle_ass_path: str = "", track_face: bool = True, split_ratio: float = 0.50, short_name: str = "short_01") -> dict[str, Any]`
4. `shorts_render(kdenlive_path: str, output_mp4_path: str = "", mode: Literal["preview", "final"] = "final", use_nvenc: bool = True, auto_suffix_if_locked: bool = True) -> dict[str, Any]`



**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Criar `vf-shorts/src/vf_shorts/{mcp_server,cli,setup_local}.py`, wrappers `.bat`, `AGENTS.md` (`<= 60` linhas) e `README.md`.
3. Criar `vf-shorts/tests/test_shorts_phase3_mcp_cli_setup.py`.

**Edge Cases e Erros Previstos:**

* `shorts_create` sem `job_state_path` nem `video_path` -> `{"ok": False, "error_code": "missing_short_input", ...}`.
* `setup_local.py` em config global -> `SetupError("global_config_forbidden")`.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-shorts && uv run ruff check src tests && uv run pytest -q && uv run vf-shorts health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff` e `0 failed` e `vf-shorts health` retornando `"ok": true`.

## Fase 7: Criar `vf-motion` v1.0 — Templates Web Animation (Alfa Real `VP9 yuva420p`), Captura Web, 2.5D e Texto Atrás do Apresentador [P0]

### TL;DR

Cria o pacote irmão **`vf-motion` v1.0.0** com 6 templates HTML/CSS/JS parametrizados renderizados frame-a-frame via Edge/Chrome local (`playwright` sem baixar Chromium extra) em `WebM VP9 yuva420p` com **canal alfa real**, captura de URL web com scroll suave, helper 2.5D (`KdenliveCornersSpec`) e segmentador local de pessoa para o efeito **Texto Atrás do Apresentador** (recortando apenas a janela de 3–5 s do letreiro).

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-core/src/vf_core/{browser,ffmpeg,kdenlive}.py` | Usar `find_windows_browser`, `run_ffmpeg_safe`, `probe_media`, `KdenliveCornersSpec` |
| LER | `vf-broll/pyproject.toml` | Espelhar configuração `hatchling`, `ruff`, `pytest` |
| CRIAR | `vf-motion/pyproject.toml` | Pacote `vf-motion` (`fastmcp>=2.12,<3`, `numpy>=1.26`, `pillow>=10`, `playwright>=1.48`, `pydantic>=2.8`, `vf-core` editável `../vf-core`; extra `matte = ["onnxruntime>=1.19", "rembg>=2.0"]`; dev `pytest`, `ruff`) |
| CRIAR | `vf-motion/src/vf_motion/__init__.py` | Exportar `__version__ = "1.0.0"` |
| CRIAR | `vf-motion/src/vf_motion/models.py` | Schemas `ConfigDict(extra="forbid")`: `MotionTemplateKind`, `MotionGraphicSpec`, `WebScrollSpec`, `TextBehindSpec`, `Perspective25DSpec`, `MotionPlacement`, `MotionApplyResult` |
| CRIAR | `vf-motion/src/vf_motion/templates.py` | 6 templates HTML/CSS/JS determinísticos com relógio controlado `window.__vfSetTime(t_sec)` (100% offline, zero CDN): `kpi_counter`, `bar_chart`, `lower_third`, `news_card`, `kinetic_title`, `callout_box` |
| CRIAR | `vf-motion/src/vf_motion/renderer.py` | `render_html_alpha_webm()` (lança `find_windows_browser()` via Playwright, avança `window.__vfSetTime(frame/fps)` frame a frame, captura PNG transparente `omit_background=True` e encoda `libvpx-vp9 -pix_fmt yuva420p` via pipe FFmpeg) + `capture_web_scroll_mp4()` + `perspective_preset_corners()` (2.5D `tilt_left`/`tilt_right`) |
| CRIAR | `vf-motion/src/vf_motion/subject_matte.py` | `render_foreground_alpha_webm()` recortando **apenas** `[start_sec, end_sec]` (`<= 8.0 s`) do vídeo original via `rembg` (`u2net_human_seg`) + feather `1.5 px` na máscara alfa -> `WebM VP9 yuva420p` (import lazy do extra `[matte]`, fail-closed `matte_dependency_missing` se ausente, plugável via `segment_frame_fn` em testes) |
| CRIAR | `vf-motion/tests/test_motion_phase1_templates_and_render.py` | Testes de isolamento AST, validação dos 6 templates (zero URL externa/CDN), prova real de render alfa (`yuva420p` com pixels transparentes + opacos mudando entre `t=0.2 s` e `t=1.2 s` usando Edge/Chrome local), presets 2.5D e `render_foreground_alpha_webm` com `segment_frame_fn` sobre MP4 real |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-audio/*`, `vf-shorts/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **Isolamento AST:** `vf-motion/src/vf_motion/` importa apenas stdlib, `numpy`, `PIL`, `playwright`, `pydantic`, `fastmcp`, `vf_core` e (lazy) `rembg`/`onnxruntime`.
* **Relógio determinístico em `templates.py`:** cada template recebe `params: dict[str, Any]` (`html.escape` em todo texto), declara fundo `background: transparent` e expõe `window.__vfSetTime = function(t) { ... }` (zero dependência de `requestAnimationFrame` em tempo real -> FPS exato, zero frames dropados).
1. `kpi_counter`: `value_from`, `value_to`, `prefix`, `suffix`, `label`, `accent_color` (anima contagem ease-out + card flutuante).
2. `bar_chart`: `title`, `bars: list[{label, value, color?}]` (anima barras crescendo suavemente).
3. `lower_third`: `name`, `role`, `accent_color` (barra lateral animada + entrada/saída suave).
4. `news_card`: `source`, `headline`, `highlight` (card editorial moderno com entrada em slide).
5. `kinetic_title`: `title`, `subtitle`, `accent_color` (título grande para usar sozinho ou atrás do apresentador em `text_behind`).
6. `callout_box`: `badge`, `text`, `position` (`top_right`/`top_left`/`bottom_center`).


* **`render_html_alpha_webm(html_content, output_webm, *, width=1920, height=1080, fps=30, duration_sec=3.0) -> MediaProbe`:**
* Localiza `executable_path = find_windows_browser()` (fail-closed `CoreMediaError(code="browser_not_found")` se `None`).
* Inicia Playwright Chromium apontando para `executable_path` (sem baixar navegador próprio), `viewport={"width": width, "height": height}`, carrega HTML, avança `0..total_frames-1` chamando `page.evaluate("t => window.__vfSetTime(t)", frame / fps)`, captura PNG RGBA `omit_background=True` e envia via stdin pipe para FFmpeg (`-f image2pipe -vcodec png -r {fps} -i - -c:v libvpx-vp9 -pix_fmt yuva420p -auto-alt-ref 0 -b:v 0 -crf 30`) em arquivo `.tmp.<uuid>.webm` + `os.replace()`.
* Valida via `probe_media()` que `has_video is True` e `pix_fmt == "yuva420p"`.


* **`subject_matte.py::render_foreground_alpha_webm(source_video, source_start_sec, duration_sec, output_webm, *, fps=30, max_duration_sec=8.0, feather_px=1.5, segment_frame_fn=None)`:**
* Rejeita `duration_sec > max_duration_sec` com `ValueError("matte_window_too_long")` (impede travamento rodando segmentação em vídeo longo inteiro).
* Extrai frames da janela exata via FFmpeg, gera máscara alfa (via `segment_frame_fn` ou `rembg.new_session("u2net_human_seg")` com feather gaussiano), aplica na imagem RGBA e encoda `WebM VP9 yuva420p` atômico.



**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Criar `vf-motion/pyproject.toml` e `vf-motion/src/vf_motion/{__init__,models,templates,renderer,subject_matte}.py`.
3. Criar `vf-motion/tests/test_motion_phase1_templates_and_render.py` comprovando: zero CDN nos 6 templates, escape XSS, render real de `kpi_counter` com canal alfa real (`yuva420p`, pixels com `alpha == 0` no fundo e `alpha > 200` no card, mudando entre `t=0.2 s` e `t=1.2 s`, pulando apenas o subteste de browser se `find_windows_browser() is None`), presets 2.5D e `render_foreground_alpha_webm` com `segment_frame_fn` em MP4 real.

**Edge Cases e Erros Previstos:**

* `duration_sec > 8.0` em `render_foreground_alpha_webm` -> `ValueError("matte_window_too_long")`.
* Extra `[matte]` ausente e `segment_frame_fn is None` -> `RuntimeError("matte_dependency_missing")`.
* Browser não encontrado -> `CoreMediaError(code="browser_not_found")`.
* `bar_chart` com `bars=[]` -> `ValidationError`.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-motion && uv sync --group dev && uv run ruff check src tests && uv run pytest tests/test_motion_phase1_templates_and_render.py -q`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff` e `0 failed`.

## Fase 8: `vf-motion` — Pipeline Kdenlive-First (`V3`/`V4`, `review_motion.html`), E2E Real `melt.exe`, MCP (5 Tools) e CLI [P1]

### TL;DR

Implementa `vf-motion/src/vf_motion/pipeline.py` (aplicação cumulativa de gráficos Web Animation em `V3`, 2.5D via `corners` e *Texto Atrás do Apresentador* em 3 camadas `V1` fundo + `V3` letreiro + `V4` apresentador recortado, gerando `review_motion.html` e `.kdenlive` sem MP4 automático), comprova composição com transparência real no `melt.exe` e expõe 5 tools MCP + CLI + wrappers + `AGENTS.md`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-core/src/vf_core/{envelope,review,melt}.py` | Usar `upsert_stage_manifest`, `compile_envelope_kdenlive`, `build_review_html`, `render_kdenlive_mp4` |
| LER | `vf-motion/src/vf_motion/{models,templates,renderer,subject_matte}.py` | Conectar pipeline, MCP e CLI |
| LER | `vf-shorts/src/vf_shorts/{mcp_server,cli,setup_local}.py` | Espelhar padrão de `@tool_guard`, CLI e `setup_local.py` |
| CRIAR | `vf-motion/src/vf_motion/pipeline.py` | `apply_motion_project()` (zero `.mp4` automático; gera `manifests/motion.json`, `review_motion.html` e `.kdenlive` cumulativo preservando `cut`/`captions`/`broll`/`audio`) e `render_motion_kdenlive()` (opt-in via `melt.exe`) |
| CRIAR | `vf-motion/src/vf_motion/mcp_server.py` | FastMCP stdio (`vf-motion`) com 5 tools + `@tool_guard` |
| CRIAR | `vf-motion/src/vf_motion/cli.py` | CLI `vf-motion` (`health`, `templates`, `render-graphic`, `apply`, `render`) |
| CRIAR | `vf-motion/src/vf_motion/setup_local.py` | Registro local seguro de `"vf-motion"` em `<TARGET_DIR>/opencode.json` |
| CRIAR | `vf-motion/instalar_vf_motion.bat`, `preparar_pasta_vf_motion.bat`, `AGENTS.md`, `README.md` | Wrappers do instalador unificado, playbook (`<= 60` linhas) e docs |
| CRIAR | `vf-motion/tests/test_motion_phase2_kdenlive_and_mcp.py` | Teste E2E real com FFmpeg + `melt.exe` comprovando gráfico transparente sobre `V1` (fundo azul de `V1` continua visível ao redor do card), efeito 2.5D, 3 camadas do *Texto Atrás*, `review_motion.html`, 5 tools MCP, CLI `vf-motion health`, `setup_local.py` e `AGENTS.md <= 60` linhas |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-audio/*`, `vf-shorts/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **5 Tools MCP em `vf-motion/src/vf_motion/mcp_server.py`:**
1. `motion_health(work_dir: str = "") -> dict[str, Any]` (verifica FFmpeg, `melt_ok`, NVENC, `browser_path`, `playwright_ok`, `matte_ok`, `frei0r_corners_ok`).
2. `motion_templates() -> dict[str, Any]` (lista os 6 templates, parâmetros obrigatórios e exemplos).
3. `motion_render_graphic(output_dir: str, template: str, params: dict[str, Any], duration_sec: float = 3.5, width: int = 1920, height: int = 1080, fps: int = 30, name: str = "graphic_01") -> dict[str, Any]` (gera apenas o asset `WebM VP9 yuva420p` transparente).
4. `motion_apply(output_dir: str, items: list[dict[str, Any]], job_state_path: str = "", video_path: str = "", transcript_path: str = "", generate_review_html: bool = True, project_name: str = "") -> dict[str, Any]` (suporta itens `kind="graphic"` em `z_hint=20`, `kind="perspective_25d"` aplicando `corners` sobre mídia em `z_hint=15`, e `kind="text_behind"` emitindo letreiro em `z_hint=20` + apresentador recortado em `z_hint=30`; zero `.mp4` gerado).
5. `motion_render(kdenlive_path: str, output_mp4_path: str = "", mode: Literal["preview", "final"] = "final", use_nvenc: bool = True, auto_suffix_if_locked: bool = True) -> dict[str, Any]`.



**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Criar `vf-motion/src/vf_motion/{pipeline,mcp_server,cli,setup_local}.py`, wrappers `.bat`, `AGENTS.md` (`<= 60` linhas) e `README.md`.
3. Criar `vf-motion/tests/test_motion_phase2_kdenlive_and_mcp.py` com render real no `melt.exe` comprovando transparência real sobre `V1`, preservação de `cut`/`captions`/`broll`/`audio` no `job_state.json`, `review_motion.html`, 5 tools MCP e CLI `vf-motion health`.

**Edge Cases e Erros Previstos:**

* `motion_apply` com `items=[]` -> `{"ok": False, "error_code": "empty_motion_items", ...}`.
* `motion_apply` com item `text_behind` apontando fora do `BaseTimeline` -> `{"ok": False, "error_code": "motion_out_of_bounds", ...}`.
* `motion_render_graphic` com template desconhecido -> `{"ok": False, "error_code": "unknown_motion_template", ...}`.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-motion && uv run ruff check src tests && uv run pytest -q && uv run vf-motion health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-motion health` retornando `"ok": true`.

## Fase 9: `vf-studio` v2.0.0 — Perfis de MCP, Receitas Oficiais e `/teste-completo` Unificado (1 Longo Completo + 3 Shorts) [P1]

### TL;DR

Finaliza a unificação do workspace **`vf-studio` v2.0.0**: registra todos os 7 pacotes e 6 MCPs em `mcp_registry.json`, adiciona perfis de MCP (`--profile all|youtube|shorts|minimal`) em `tools/vf_studio_setup.py` e `preparar_pasta_vf_studio.bat` (sempre preservando `vf-cut`), cria `.env.example` + receitas `/decupar`, `/youtube`, `/shorts`, e atualiza `/teste-completo` para gerar **1 `.kdenlive` longo final unificado** (com decupagem + `>= 1` vídeo e `1` imagem B-roll por `45 s` + áudio nivelado/ducked/SFX + motion + legendas smart alinhadas) **+ 3 `.kdenlive` de 3 Shorts diferentes**, validando a suíte completa de todo o repositório.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `mcp_registry.json` | Conferir estrutura atual de `packages`, `mcps` e `recipes` |
| LER | `tools/vf_studio_setup.py` | Adicionar suporte a `profiles` (`all`, `youtube`, `shorts`, `minimal`) e instalação de múltiplas receitas |
| LER | `recipes/teste_completo.md` | Atualizar para os 6 MCPs, regra `>= 1 vídeo + 1 imagem / 45 s`, `.kdenlive` final único com tudo e 3 Shorts distintos |
| LER | `instalar_vf_studio.bat` e `preparar_pasta_vf_studio.bat` | Atualizar `taskkill` de todos os 6 MCPs, `--profile` opcional e versão `v2.0.0` |
| LER | `vf-core/tests/test_studio_setup.py` | Atualizar testes do registry, perfis, receitas e contrato de `/teste-completo` |
| LER | `README.md` | Documentar `vf-studio` v2.0.0 completo (7 pacotes, 6 MCPs, perfis, `.env.example` e 4 receitas) |
| CRIAR | `.env.example` | Modelo limpo com chaves gratuitas opcionais (`PEXELS_API_KEY`, `PIXABAY_API_KEY`, `FREESOUND_API_KEY`, `JAMENDO_CLIENT_ID`) |
| CRIAR | `recipes/decupar.md`, `recipes/youtube.md`, `recipes/shorts.md` | Receitas oficiais enxutas para produção diária |
| EDITAR | `recipes/teste_completo.md` | Atualizar receita canônica cobrindo todos os 6 MCPs (`vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`, `vf-motion`, `vf-shorts`), regra `>= 1 vídeo + 1 imagem / 45 s`, **1 `.kdenlive` final unificado** (`<stem>_completo.kdenlive`) com tudo junto e **3 `.kdenlive` de 3 Shorts diferentes** (`short_01`, `short_02`, `short_03`), zero `.mp4` automático |
| EDITAR | `mcp_registry.json` | Registrar os 7 pacotes (`vf-core`, `vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`, `vf-shorts`, `vf-motion`), 6 MCPs, `profiles` (`all`, `youtube`, `shorts`, `minimal`) e 4 `recipes` (`teste-completo`, `decupar`, `youtube`, `shorts`) |
| EDITAR | `tools/vf_studio_setup.py` | Suportar `--profile` em `prepare` e `register_mcps()`, validar inclusão de todos os MCPs do perfil selecionado (sempre contendo `vf-cut`), instalar as 4 receitas em `MCP_GUIDES/` e `.opencode/commands/` e atualizar `TesteRapido/LEIA-ME.txt` |
| EDITAR | `instalar_vf_studio.bat`, `preparar_pasta_vf_studio.bat`, `README.md` | Atualizar para `vf-studio v2.0.0`, `taskkill` dos 6 `*-mcp.exe`, encaminhar `--profile` opcional em `preparar_pasta_vf_studio.bat` |
| EDITAR | `vf-core/tests/test_studio_setup.py` | Validar os 7 pacotes, 6 MCPs, os 4 perfis (`vf-cut` presente em todos), as 4 receitas instaladas em `MCP_GUIDES/` + `.opencode/commands/`, e travar contrato de que `recipes/teste_completo.md` exercita todos os 6 MCPs, exige `45` segundos (`1` vídeo + `1` imagem), `1` `.kdenlive` final unificado (`_completo.kdenlive`) e `3` projetos de Shorts (`short_01`, `short_02`, `short_03`) |
| NÃO TOCAR | `vf-cut/src/*`, `vf-captions/src/*`, `vf-broll/src/*`, `vf-audio/src/*`, `vf-shorts/src/*`, `vf-motion/src/*` | Motores congelados nesta fase |

**Contratos e Invariantes:**

* **`mcp_registry.json` v2.0.0:**
* `packages` (7): `vf-core[asr]`, `vf-cut[align]`, `vf-captions[asr,align]`, `vf-broll[]`, `vf-audio[]`, `vf-shorts[]`, `vf-motion[matte]`.
* `mcps` (6): `vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`, `vf-shorts`, `vf-motion`.
* `profiles`:
* `all`: `["vf-cut", "vf-captions", "vf-broll", "vf-audio", "vf-shorts", "vf-motion"]` (padrão).
* `youtube`: `["vf-cut", "vf-captions", "vf-broll", "vf-audio", "vf-motion"]`.
* `shorts`: `["vf-cut", "vf-captions", "vf-broll", "vf-audio", "vf-shorts"]`.
* `minimal`: `["vf-cut", "vf-captions"]`.


* `recipes`: `teste-completo`, `decupar`, `youtube`, `shorts`.


* **Contrato obrigatório de `recipes/teste_completo.md`:**
1. **Passo 0:** descobre 1 vídeo na pasta raiz (`*.mp4`, `*.mkv`, `*.mov`), cria `teste_completo_out/`.
2. **Etapa 1 (`vf-cut`):** `cut_health` -> `cut_analyze` -> `cut_transcript` -> `cut_plan` (gates + `verify_audio=True`) -> `cut_export(targets=["kdenlive"], output_dir="teste_completo_out")`.
3. **Etapa 2 (`vf-captions`):** `captions_health` -> `captions_suggest_smart` -> `captions_generate(..., caption_mode="smart", smart_hook_preset="opus_punch", preset="editorial_gold", highlight_mode="active_word", align_words="auto")`.
4. **Etapa 3 (`vf-broll`):** `broll_health` -> `broll_suggest_slots(max_slots=0, density_sec=45.0, pair_video_and_image=True)` -> busca e aplica **pelo menos 1 vídeo e 1 imagem para cada 45 segundos** do vídeo editado (com variedade de `zoom_in`, `zoom_out`, `pan_left`, `pan_right` e cover-crop full-frame) -> `broll_apply(..., generate_review_html=True)`.
5. **Etapa 4 (`vf-audio`):** `audio_health` -> `audio_suggest_cues` -> `audio_search` (`1` música + `>= 3` SFX) -> `audio_apply(..., dialogue_mode="auto", normalize_dialogue=True, dialogue_target_lufs=-16.0, base_gain_db=-18.0, duck_gain_db=-30.0, generate_review_html=True)`.
6. **Etapa 5 (`vf-motion` — Compilação Final Unificada do Vídeo Longo):** `motion_health` -> `motion_render_graphic` (pelo menos 1 gráfico `kpi_counter` ou `bar_chart` + 1 `lower_third`) -> `motion_apply(..., project_name="<stem>_completo", generate_review_html=True)` incluindo `>= 1` gráfico Web Animation em `V3`, `1` efeito `perspective_25d` e (se `[matte]` disponível) `1` efeito `text_behind` — gerando **1 único arquivo `.kdenlive` final (`teste_completo_out/<stem>_completo.kdenlive`)** contendo **tudo junto no mesmo projeto**: decupagem (`V1`/`A1`), B-rolls vídeo+imagem (`V2`), motion (`V3`/`V4`), áudio nivelado/ducked/SFX (`A1`/`A2`/`A3`) e legendas smart alinhadas (`.ass`).
7. **Etapa 6 (`vf-shorts` — 3 Projetos `.kdenlive` de 3 Shorts Diferentes):** `shorts_health` -> `shorts_suggest_hooks(max_hooks=5)` -> escolher **3 ganchos distintos** e chamar `shorts_create` 3 vezes gerando `short_01/short_01.kdenlive` (`layout="full_face"`), `short_02/short_02.kdenlive` (`layout="split_screen"` com B-roll da Etapa 3 em `bottom_media_path`) e `short_03/short_03.kdenlive` (`layout="split_screen"` ou `"full_face"`), rodando `captions_generate(..., caption_mode="full", preset="opus_punch", align_words="auto")` sobre o `job_state_path` de cada um dos 3 Shorts (atualizando cada `short_0X.kdenlive` com legendas 9:16).
8. **Etapa 7 (Relatório Final — 0 `.mp4`):** lista o caminho do `.kdenlive` longo unificado (`<stem>_completo.kdenlive`), os 3 projetos `.kdenlive` de Shorts (`short_01`, `short_02`, `short_03`), `review.html`/`review_audio.html`/`review_motion.html`, tabela de licenças/atribuições e estatísticas (quantidade de vídeos/imagens B-roll vs meta `1+1 / 45 s`, status do alinhamento CTC e modo de normalização A1).



**Passos (ordem estrita):**

1. Ler os 6 arquivos listados em `LER`.
2. Criar `.env.example`, `recipes/decupar.md`, `recipes/youtube.md`, `recipes/shorts.md` e atualizar `recipes/teste_completo.md`.
3. Editar `mcp_registry.json`, `tools/vf_studio_setup.py`, `instalar_vf_studio.bat`, `preparar_pasta_vf_studio.bat` e `README.md`.
4. Atualizar `vf-core/tests/test_studio_setup.py`.
5. Executar a validação global nos 7 pacotes do workspace.

**Edge Cases e Erros Previstos:**

* `preparar_pasta_vf_studio.bat "C:\Pasta"` sem `--profile` -> usa `profile="all"` (registrando todos os 6 MCPs, incluindo `vf-cut`).
* `preparar_pasta_vf_studio.bat "C:\Pasta" --profile invalido` -> falha fail-closed com `SetupError("unknown_profile")`.
* Vídeo de teste curto (`< 90 s`) na Etapa 6 -> `shorts_suggest_hooks` gera 3 janelas menores (ou quantas couberem sem sobreposição, avisando explicitamente se o vídeo for curto demais para 3 Shorts distintos).
* `instalar_vf_studio.bat` -> preservar `chcp 65001`, `PYTHONUTF8=1`, `PYTHONIOENCODING=utf-8` e `taskkill` de todos os 6 `*-mcp.exe` sem quebrar os testes v4.2 do `vf-cut`.

**Validação (PASS/FAIL):**

* **Comando:**
```bash
(cd vf-core && uv run ruff check src tests && uv run pytest -q) && (cd vf-cut && uv run ruff check src tests && uv run pytest -q) && (cd vf-captions && uv run ruff check src tests && uv run pytest -q && uv run vf-captions health) && (cd vf-broll && uv run ruff check src tests && uv run pytest -q && uv run vf-broll health) && (cd vf-audio && uv run ruff check src tests && uv run pytest -q && uv run vf-audio health) && (cd vf-shorts && uv run ruff check src tests && uv run pytest -q && uv run vf-shorts health) && (cd vf-motion && uv run ruff check src tests && uv run pytest -q && uv run vf-motion health)

```


* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` nos 7 pacotes (`vf-core`, `vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`, `vf-shorts`, `vf-motion`) e todos os `health` retornando `"ok": true`.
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
`post_glossary_candidates` e, havendo termos novos, repita com
`glossary=[...]`) → `cut_transcript` (ler 100%) → `cut_plan`
(resolver gates + `verify_audio=True` até `verify_passed == true` e
`export_blocked == false`) → `cut_export(targets=["kdenlive"],
output_dir="teste_completo_out")` (grava o cumulativo em
`stages/<stem>_cut.kdenlive` e `<stem>_final.kdenlive`).

Confira a criação de `*_job_state.json`, `*_base_timeline.json` e
`*_edited_transcript.json`, e `0` arquivos `.mp4` gerados nesta etapa.
Guarde o `job_state_path` retornado: ele alimenta todas as etapas seguintes.

## Etapa 2 — `vf-captions` (smart captions v1.2)

`captions_health` → `captions_presets` → `captions_suggest_smart` →
`captions_generate` usando `job_state_path` da Etapa 1,
`caption_mode="smart"`, `smart_max_moments=0` (auto-escala 12–22% em
vídeos longos), `smart_hook_preset="opus_punch"`,
`preset="editorial_gold"`, `highlight_mode="active_word"`,
`tail_linger_sec=0.22`, `min_last_word_sec=0.22`, `align_words="auto"`
(reusa `aligned_words.json` do `vf-cut` quando presente) e
`text_corrections` se necessário (ex.: `{"team minis": "Gemini"}`).

Confira `selected_moments` (gancho `is_hook` nos primeiros 30 s, nenhum
terminando em conector suspenso), `range_presets`, o status do
alinhamento (`alignment_applied`/`alignment_reason`/
`reused_cut_alignments`) e ausência de `.mp4`. Sem `project_name`, grava
`stages/<stem>_captions.kdenlive` + `<stem>_final.kdenlive`.

## Etapa 3 — `vf-broll` (B-roll denso + Ken Burns + `review.html`)

`broll_health` → `broll_suggest_slots(max_slots=0, density_sec=45.0, pair_video_and_image=True)`
→ `broll_search` buscando em cascata pelo menos o suficiente para aplicar
**pelo menos 1 vídeo e 1 imagem para cada 45 segundos** do vídeo editado
(queries em inglês, relevância por título e variedade de `zoom_in`,
`zoom_out`, `pan_left`, `pan_right` com cover-crop full-frame) →
`broll_apply` com o `job_state_path` atualizado,
`fade_in_sec=0.20`, `fade_out_sec=0.20` e `generate_review_html=True`.

Confira o `review.html`, a contagem vídeo+imagem por janela de 45 s
(meta `1+1 / 45 s`), avisos `broll_image_upscaled` quando houver, e
`0` `.mp4` gerados.

## Etapa 4 — `vf-audio` (A1 `-16 LUFS` + A2 ducking + A3 SFX)

`audio_health` → `audio_suggest_cues(max_sfx=4)` → `audio_search`
buscando `1` trilha `kind="music"` com `allow_vocals=False` (sem voz) e
`>= 3` efeitos `kind="sfx"` (cascata free/keyless/local, zero síntese
procedural) → `audio_apply` com o `job_state_path` atualizado,
`dialogue_mode="auto"`, `normalize_dialogue=True`,
`dialogue_target_lufs=-16.0`, `loop=True`, `base_gain_db=-18.0`,
`duck_gain_db=-30.0` e `generate_review_html=True`.

Confira o `review_audio.html`, o `dialogue_mode_used` (track_gain ou
normalized_wav com `dialogue_a1_norm.wav`), `true_peak_dbtp`/
`effective_lufs`/`target_reached` (atenção ao warning
`dialogue_lufs_target_not_reached`) e `0` `.mp4` gerados.

## Etapa 5 — `vf-motion` (compilação final unificada do vídeo longo)

`motion_health` → `motion_render_graphic` (pelo menos 1 gráfico
`kpi_counter` ou `bar_chart` + 1 `lower_third`) → `motion_apply` sem
`project_name` (default) e `generate_review_html=True`, incluindo
`>= 1` gráfico Web Animation em `V3`, `1` efeito `perspective_25d` e (se
`[matte]` disponível) `1` efeito `text_behind` sincronizado pelos
segmentos-fonte da decupagem.

Isto atualiza **1 único arquivo `.kdenlive` final**
(`teste_completo_out/<stem>_final.kdenlive`, estágios em
`stages/<stem>_motion.kdenlive`) contendo tudo junto no mesmo projeto:
decupagem (`V1`/`A1`), B-rolls vídeo+imagem (`V2`), motion (`V3`/`V4`),
áudio nivelado/ducked/SFX (`A1`/`A2`/`A3`) e legendas smart alinhadas
(`.ass`). Confira o `review_motion.html` e `0` `.mp4` gerados.

## Etapa 6 — `vf-shorts` (3 projetos de Shorts diferentes)

`shorts_health` → `shorts_suggest_hooks(max_hooks=5)` → escolha **3
ganchos distintos** (sem terminar em conector suspenso) e chame
`shorts_create` 3 vezes gerando:

- `short_01/short_01.kdenlive` com `layout="full_face"`;
- `short_02/short_02.kdenlive` com `layout="split_screen"` usando um
  B-roll da Etapa 3 em `bottom_media_path`;
- `short_03/short_03.kdenlive` com `layout="split_screen"` ou
  `layout="full_face"`.

Para cada Short, rode `captions_generate(..., caption_mode="full",
preset="opus_punch", align_words="auto")` sobre o `job_state_path` daquele
Short, atualizando cada `short_0X.kdenlive` com legendas 9:16.

Se o vídeo for curto demais (< 90 s) para 3 janelas sem sobreposição,
gere quantas couberem e avise explicitamente quais faltaram.

## Etapa 7 — Validação final (`vf-core validate-project`)

`vf-core validate-project teste_completo_out/<stem>_final.kdenlive
--job-state <job_state_path_updated>` (obrigatória) → confira
`ok == true` no relatório e a geração de
`final_validation_report.json` e **`CREDITS.md`** (tabela de
atribuições pronta para a descrição) na saída.

## Etapa 8 — Relatório final (zero `.mp4` automático)

Entregue um resumo estruturado contendo:

- caminho do `.kdenlive` longo unificado (`<stem>_final.kdenlive`),
  contendo V1/A1 (cortes), V2/V3/V4 (B-roll + motion), `.ass` smart
  alinhado, A1/A2/A3 de áudio, e os intermediários em `stages/`;
- caminhos dos 3 projetos de Shorts (`short_01`, `short_02`, `short_03`);
- caminhos de `review.html`, `review_audio.html` e `review_motion.html`;
- caminhos de `final_validation_report.json` e `CREDITS.md`;
- tabela de licenças/atribuições de todos os assets usados;
- estatísticas: vídeos/imagens de B-roll aplicados vs. meta `1+1 / 45 s`,
  status do alinhamento CTC (`alignment_applied`/`alignment_reason`/
  `reused_cut_alignments`), modo de normalização da A1
  (`dialogue_mode_used`/`target_reached`);
- pergunta única final oferecendo renderização opt-in via
  `motion_render` (`melt.exe`) apenas se o usuário pedir.

## Resiliência controlada

Se, em ambiente sem internet, `broll_search` ou `audio_search` retornar `0`
resultados online e não houver pasta local, reporte explicitamente qual
etapa ficou sem mídia externa, registre os `warnings` retornados e continue
as demais etapas sem inventar mídia procedural. Se o browser local ou o
extra `[matte]` estiverem ausentes, reporte as etapas de `vf-motion`
afetadas e siga com o restante.
````

## File: vf-audio/src/vf_audio/__init__.py
````python
"""Free music/SFX search, dialogue gain and ducking for VF Studio."""
⋮----
__version__ = "1.2.0"
````

## File: vf-audio/src/vf_audio/cli.py
````python
"""Command line interface for vf-audio."""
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
parser = argparse.ArgumentParser(prog="vf-audio")
subparsers = parser.add_subparsers(dest="command", required=True)
⋮----
cues_parser = subparsers.add_parser("suggest-cues")
⋮----
search_parser = subparsers.add_parser("search")
⋮----
apply_parser = subparsers.add_parser("apply")
⋮----
render_parser = subparsers.add_parser("render")
⋮----
args = parser.parse_args(argv)
⋮----
providers = [
⋮----
music = _read_items(args.music)
sfx = _read_items(args.sfx)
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
part = work_dir / f"part{index}.wav"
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
probe = probe_media(temporary)
⋮----
final_probe = probe_media(dest)
````

## File: vf-audio/src/vf_audio/ducking.py
````python
"""Speech intervals, smooth ducking keyframes and music loop segments."""
⋮----
"""Merge sentence bounds separated by pauses below the threshold."""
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
"""Build strictly increasing MLT volume keyframes for one clip."""
⋮----
duration_frames = max(
relative = [
intervals = _merge_relative_intervals(
points: list[tuple[float, float]] = []
⋮----
def add(moment: float, db: float) -> None
⋮----
clamped = max(0.0, min(clip_duration_sec, moment))
⋮----
initial_db = (
⋮----
up_end = end + ramp_up_sec
⋮----
up_end = min(
up_end = min(up_end, clip_duration_sec)
⋮----
keyframes: list[dict[str, object]] = []
⋮----
frame_offset = min(
entry: dict[str, object] = {
⋮----
"""Split a music bed into consecutive non-overlapping segments."""
⋮----
total = end_sec - start_sec
fade = max(0.0, loop_fade_sec)
⋮----
segments: list[tuple[float, float, float, float]] = []
cursor = start_sec
index = 0
⋮----
segment_end = min(end_sec, cursor + track_duration_sec)
segment_duration = segment_end - cursor
effective_fade = min(fade, segment_duration)
fade_in = effective_fade if index > 0 else 0.0
fade_out = (
⋮----
cursor = segment_end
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
cues = suggest_audio_cues(
⋮----
"""Search free providers in cascade and download valid audio."""
⋮----
"""Apply dialogue gain, ducked music and SFX without generating MP4."""
result = apply_audio_project(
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

## File: vf-audio/src/vf_audio/models.py
````python
"""Pydantic contracts for vf-audio."""
⋮----
AudioKind = Literal["music", "sfx"]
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
asset_id: str = Field(pattern=r"^[a-zA-Z0-9_-]{1,64}$")
local_path: str = Field(min_length=1)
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
at_sec: float = Field(ge=0.0)
max_duration_sec: float = Field(default=2.5, gt=0.05, le=15.0)
gain_db: float = Field(default=-10.0, ge=-48.0, le=6.0)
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
"""Apply dialogue gain, ducked music and SFX to a Kdenlive envelope."""
⋮----
parsed_music = [
parsed_sfx = [
⋮----
output = Path(output_dir)
resolved_music = [
resolved_sfx = [
⋮----
transcript: EditedTranscript
⋮----
job_path = _prepare_job_copy(Path(job_state_path), output)
⋮----
transcript = _load_transcript(
⋮----
video = Path(str(video_path)).expanduser().resolve()
⋮----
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
speech_intervals = build_speech_intervals(transcript)
assets_dir = output / "assets" / "audio"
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
uid = _unique_id(placement.asset_id, used_ids)
⋮----
start_sec = float(placement.start_sec)
end_sec = (
end_sec = min(end_sec, edited_duration)
segments = build_looped_music_segments(
⋮----
is_first = index == 0
is_last = index == len(segments) - 1
fade_in_sec = placement.fade_in_sec if is_first else seg_fade_in
fade_out_sec = (
keyframes = build_ducking_keyframes(
⋮----
room = edited_duration - placement.at_sec
duration_sec = max(
end_sec = placement.at_sec + duration_sec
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
manifest_path = output / "manifests" / "audio.json"
⋮----
review_path: Path | None = None
⋮----
review_path = build_review_html(
approved_count = sum(
⋮----
"""Render an audio .kdenlive to MP4 explicitly through melt."""
project = Path(kdenlive_path)
output = (
````

## File: vf-audio/src/vf_audio/providers.py
````python
"""Free music/SFX provider cascade with keyless fallbacks and WAV prep."""
⋮----
USER_AGENT = (
HTTP_TIMEOUT_SEC = 20.0
MAX_SFX_DURATION_SEC = 45.0
SFX_TRIM_MAX_SEC = 2.5
MIN_MUSIC_DURATION_SEC = 10.0
RETRY_STATUS_CODES = frozenset({429, 500, 502, 503, 504})
RETRY_DELAYS = (0.4, 1.2)
_VOCAL_BLOCKLIST = frozenset(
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
classified = _classify_license(
⋮----
delays = list(RETRY_DELAYS if retry_delays is None else retry_delays)
⋮----
response = client.get(url, params=params)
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
def _convert_to_wav(source: Path, dest: Path) -> None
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
stem = _safe_stem(candidate.candidate_id)
dest = output_dir / f"{stem}.wav"
raw_temp = output_dir / (
⋮----
response = _request_with_retry(client, candidate.download_url)
⋮----
default = [
⋮----
default = ["local", *default]
⋮----
ordered: list[str] = []
⋮----
"""Cascade free providers, download valid audio and return warnings."""
⋮----
query = query.strip()
⋮----
order = _provider_order(
output = Path(output_dir)
results: list[AudioCandidate] = []
warnings: list[str] = []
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
⋮----
before = len(results)
````

## File: vf-audio/tests/test_audio_phase1_providers.py
````python
ROOT = Path(__file__).resolve().parents[1]
_ALLOWED_THIRD_PARTY = {"fastmcp", "httpx", "numpy", "pydantic", "vf_core"}
⋮----
ffmpeg = find_ffmpeg()
⋮----
def _clear_keys(monkeypatch: pytest.MonkeyPatch) -> None
⋮----
def test_audio_isolated_and_no_procedural_synthesis() -> None
⋮----
source_dir = Path(vf_audio.__file__).parent
combined = ""
⋮----
text = path.read_text(encoding="utf-8")
⋮----
tree = ast.parse(text)
⋮----
modules: list[str] = []
⋮----
modules = [alias.name for alias in node.names]
⋮----
modules = [node.module]
⋮----
top = module.split(".", 1)[0]
⋮----
folded = combined.casefold()
⋮----
pyproject = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
⋮----
def test_audio_models_validation() -> None
⋮----
music = MusicPlacement(
⋮----
sfx = SfxPlacement(
⋮----
cue = AudioCueSuggestion(
⋮----
def test_providers_status_keyless(monkeypatch: pytest.MonkeyPatch) -> None
⋮----
status = providers_status()
⋮----
configured = providers_status()
⋮----
short_bytes = _tone_bytes(tmp_path, "short.mp3", seconds=2.0)
⋮----
def openverse_ok(request: httpx.Request) -> httpx.Response
⋮----
url = str(request.url)
⋮----
probe = probe_media(candidates[0].local_path)
⋮----
def failing_then_wikimedia(request: httpx.Request) -> httpx.Response
⋮----
short_bytes = _tone_bytes(tmp_path, "fs.mp3", seconds=2.0)
⋮----
def handler(request: httpx.Request) -> httpx.Response
⋮----
short_bytes = _tone_bytes(tmp_path, "fb.mp3", seconds=2.0)
⋮----
long_bytes = _tone_bytes(tmp_path, "long.mp3", seconds=11.0, freq=220)
⋮----
media = tmp_path / "media"
music = _make_tone(
⋮----
sfx = _make_tone(
⋮----
output = tmp_path / "out"
⋮----
leftovers = [
⋮----
source = _make_tone(
dest = tmp_path / "prepared.wav"
⋮----
normalized_dest = tmp_path / "normalized.wav"
⋮----
corrupt = tmp_path / "corrupt.mp3"
⋮----
bad_dest = tmp_path / "bad.wav"
⋮----
short_bytes = _tone_bytes(tmp_path, "ua.mp3", seconds=2.0)
seen_headers: list[dict[str, str]] = []
⋮----
user_agent = headers.get("user-agent", "")
⋮----
short_bytes = _tone_bytes(tmp_path, "ia.mp3", seconds=2.0)
⋮----
query = request.url.params.get("q", "")
⋮----
music_bytes = _tone_bytes(tmp_path, "music.mp3", seconds=12.0)
calls = {"openverse": 0}
⋮----
music_bytes = _tone_bytes(tmp_path, "bed.mp3", seconds=12.0)
⋮----
def write_wav(path: Path, bursts: list[tuple[int, int]]) -> Path
⋮----
sample_rate = 48000
total = 22 * sample_rate
samples = bytearray(total * 2)
⋮----
value = int(16000 * (1 if index % 2 == 0 else -1))
⋮----
burst_source = write_wav(tmp_path / "burst.wav", [(10, 12)])
dest = tmp_path / "trimmed.wav"
⋮----
silence_source = write_wav(tmp_path / "silence.wav", [])
````

## File: vf-audio/tests/test_audio_phase2_ducking_and_cues.py
````python
ffmpeg = find_ffmpeg()
⋮----
audio_filter = "anullsrc=channel_layout=mono:sample_rate=48000"
audio_input = [
extra_audio_args: list[str] = []
⋮----
extra_audio_args = ["-af", f"volume={volume_db}dB"]
⋮----
tokens = text.split() or ["palavra"]
share = (end - start) / len(tokens)
words = [
⋮----
video = _make_video(tmp_path / "quiet.mp4", volume_db=-7)
result = measure_dialogue_gain_db(base_timeline_from_video(video))
⋮----
projected = result["measured_lufs"] + result["dialogue_gain_db"]
⋮----
def test_dialogue_gain_loud_video_attenuates(tmp_path: Path) -> None
⋮----
video = _make_video(tmp_path / "loud.mp4", volume_db=12)
⋮----
silence = _make_video(
result = measure_dialogue_gain_db(base_timeline_from_video(silence))
⋮----
def test_speech_intervals_merge_short_pauses() -> None
⋮----
transcript = _transcript(
# default merge_pause_sec=0.40: gap of 0.3 merges, gap of 2.5 stays
⋮----
# a 0.6 s pause is NOT merged at the default threshold, so ducking
# can recover to base level between the sentences
spaced = _transcript(
⋮----
keyframes = build_ducking_keyframes(
keyframe_dbs = [float(item["db"]) for item in keyframes]  # type: ignore[arg-type]
⋮----
empty = _transcript([])
⋮----
def _offsets(keyframes: list[dict[str, object]]) -> list[int]
⋮----
def test_ducking_keyframes_ramp_and_strict_offsets() -> None
⋮----
offsets = _offsets(keyframes)
⋮----
by_offset = {
⋮----
int(item["frame_offset"]): float(item["db"])  # type: ignore[arg-type]
⋮----
# default ramps: down 0.18 s (2.82s) and up 0.45 s (6.45s)
⋮----
def test_ducking_keyframes_speech_at_start_and_clamp() -> None
⋮----
at_start = build_ducking_keyframes(
⋮----
early = build_ducking_keyframes(
offsets = _offsets(early)
⋮----
silent = build_ducking_keyframes(
⋮----
def test_looped_music_segments_cover_without_overlap() -> None
⋮----
segments = build_looped_music_segments(0.0, 120.0, 45.0)
⋮----
single = build_looped_music_segments(5.0, 25.0, 45.0)
⋮----
no_loop = build_looped_music_segments(
⋮----
def test_suggest_audio_cues_music_broll_and_gaps(tmp_path: Path) -> None
⋮----
broll_manifest = StageManifest(
plan_path = tmp_path / "captions_plan.json"
⋮----
cues = suggest_audio_cues(
music = [cue for cue in cues if cue.kind == "music"]
sfx = [cue for cue in cues if cue.kind == "sfx"]
⋮----
only_music = suggest_audio_cues(transcript, max_sfx=0)
⋮----
video = _make_video(
base = base_timeline_from_video(video)
clips = [
batched = base.model_copy(
⋮----
built = build_normalized_dialogue_wav(
⋮----
def test_build_normalized_dialogue_wav(tmp_path: Path) -> None
⋮----
video = _make_video(tmp_path / "quiet_norm.mp4", volume_db=-7)
dest = tmp_path / "dialogue_a1_norm.wav"
````

## File: vf-audio/tests/test_audio_phase3_kdenlive_e2e.py
````python
WIDTH = 1280
HEIGHT = 720
FPS = 30
⋮----
ffmpeg = find_ffmpeg()
⋮----
audio_input = [
audio_filter = [
⋮----
audio_filter = []
⋮----
def _transcript(video: Path) -> EditedTranscript
⋮----
words = [
⋮----
def _write_ass(path: Path) -> Path
⋮----
work = tmp_path / "job"
⋮----
frames = 180
clip = KdenliveClipItem(
base = BaseTimeline(
base_path = work / "base_timeline.json"
⋮----
transcript_path = work / "edited_transcript.json"
⋮----
manifests: dict[str, str] = {}
completed = ["cut"]
⋮----
ass_path = _write_ass(work / "captions.ass")
captions = StageManifest(
captions_path = work / "manifests" / "captions.json"
⋮----
broll_file = work / "broll_dummy.mp4"
⋮----
broll = StageManifest(
broll_path = work / "manifests" / "broll.json"
⋮----
manifests = {
⋮----
job = JobState(
job_path = work / "job_state.json"
⋮----
def _xml_property(element: ET.Element, name: str) -> str
⋮----
prop = element.find(f"property[@name='{name}']")
⋮----
def _extract_audio(path: Path) -> np.ndarray
⋮----
completed = subprocess.run(
⋮----
start = int(start_sec * 48000)
end = int(end_sec * 48000)
window = samples[start:end]
rms = float(np.sqrt(np.mean(np.square(window))))
⋮----
video = _make_video(tmp_path / "base.mp4", speech=True)
music_wav = _make_tone_wav(
sfx_wav = _make_tone_wav(
⋮----
output = tmp_path / "audio out"
result = apply_audio_project(
⋮----
review = Path(result.review_html_path).read_text(encoding="utf-8")
⋮----
job = read_json_model(Path(result.job_state_path), JobState)
⋮----
manifest = read_json_model(
⋮----
music_entries = [
sfx_entries = [
⋮----
prepared = list((output / "assets" / "audio").glob("*.wav"))
⋮----
report = validate_kdenlive_file(Path(result.kdenlive_path))
⋮----
root = ET.parse(result.kdenlive_path).getroot()
gain_levels = {
⋮----
# music loop segments share a single Project Bin asset
producers = {
main_bin = root.find("playlist[@id='main_bin']")
⋮----
music_filename = Path(music_entries[0].path).name
bin_hits = 0
⋮----
producer = producers.get(entry.get("producer") or "")
⋮----
original = read_json_model(job_path, JobState)
⋮----
@pytest.mark.integration
def test_ducking_rms_real_melt(tmp_path: Path) -> None
⋮----
video = _make_video(tmp_path / "silent.mp4", speech=False)
⋮----
output = tmp_path / "duck out"
⋮----
rendered = render_audio_kdenlive(
samples = _extract_audio(Path(rendered.output_path))
outside_db = _rms_db_between(samples, 0.3, 1.3)
inside_db = _rms_db_between(samples, 2.5, 3.5)
⋮----
def test_apply_audio_validation_errors(tmp_path: Path) -> None
⋮----
tone = _make_tone_wav(tmp_path / "tone.wav", seconds=3.0, freq=220)
⋮----
missing_output = tmp_path / "missing-asset"
⋮----
video = _make_video(tmp_path / "base.mp4", speech=False)
long_tone = _make_tone_wav(
⋮----
rejected = apply_audio_project(
⋮----
report = validate_kdenlive_file(Path(rejected.kdenlive_path))
⋮----
review = Path(rejected.review_html_path).read_text(encoding="utf-8")
⋮----
def _make_crest_video(path: Path) -> Path
⋮----
# Quiet continuous tone (about -29 LUFS) plus short full-scale
# impulses every 0.5 s: integrated loudness stays low while the
# true peak sits near -2 dBTP, so linear gain cannot reach -16 LUFS.
⋮----
sample_rate = 48000
total_samples = sample_rate * 6
moments = np.arange(total_samples) / sample_rate
samples = 0.05 * np.sin(2 * np.pi * 440 * moments)
impulse = 0.79 * np.exp(-np.arange(3) * 1.5)
⋮----
samples = np.clip(samples, -1.0, 1.0)
wav_path = path.with_suffix(".wav")
⋮----
video = _make_crest_video(tmp_path / "crest.mp4")
⋮----
output = tmp_path / "auto norm out"
⋮----
wav_path = Path(result.dialogue_wav_path)
⋮----
video = _make_crest_video(tmp_path / "crest_track.mp4")
⋮----
output = tmp_path / "track gain out"
⋮----
manifest = json.loads(
````

## File: vf-audio/tests/test_audio_phase4_mcp_cli_setup.py
````python
ROOT = Path(__file__).resolve().parents[1]
⋮----
ffmpeg = find_ffmpeg()
⋮----
tokens = text.split()
share = (end - start) / len(tokens)
words = [
⋮----
def _audio_job(tmp_path: Path) -> tuple[Path, Path]
⋮----
source = tmp_path / "source.mp4"
⋮----
transcript = EditedTranscript(
transcript_path = tmp_path / "edited_transcript.json"
⋮----
clip = KdenliveClipItem(
base = BaseTimeline(
base_path = tmp_path / "base_timeline.json"
⋮----
job = JobState(
job_path = tmp_path / "job_state.json"
⋮----
def test_mcp_tools_registered_and_full_flow(tmp_path: Path) -> None
⋮----
media = tmp_path / "media"
sfx_file = _tone_wav(media / "sfx" / "whoosh.wav", seconds=1.0, freq=880)
music_file = _tone_wav(
output = tmp_path / "out"
⋮----
async def _run() -> tuple[dict, dict, dict, dict]
⋮----
tools = await client.list_tools()
⋮----
health = await client.call_tool("audio_health", {})
suggestions = await client.call_tool(
search = await client.call_tool(
candidate = search.data["candidates"][0]
applied = await client.call_tool(
⋮----
report = validate_kdenlive_file(Path(applied["kdenlive_path"]))
⋮----
manifest = read_json_model(
⋮----
def test_mcp_structured_errors(tmp_path: Path) -> None
⋮----
tone = _tone_wav(tmp_path / "tone.wav", seconds=1.0, freq=440)
⋮----
async def _run() -> tuple[dict, dict, dict]
⋮----
no_input = await client.call_tool(
empty = await client.call_tool(
empty_query = await client.call_tool(
⋮----
def test_cli_health_and_suggest_subprocess(tmp_path: Path) -> None
⋮----
health = subprocess.run(
⋮----
health_payload = json.loads(health.stdout)
⋮----
suggest = subprocess.run(
⋮----
suggest_payload = json.loads(suggest.stdout)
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
entry = persisted["mcp"]["vf-audio"]
⋮----
global_dir = home / ".config" / "opencode"
⋮----
def test_wrappers_agents_and_readme_contract() -> None
⋮----
install_wrapper = (ROOT / "instalar_vf_audio.bat").read_text(
prepare_wrapper = (
agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
readme = (ROOT / "README.md").read_text(encoding="utf-8")
````

## File: vf-audio/pyproject.toml
````toml
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project]
name = "vf-audio"
version = "1.2.0"
description = "Free music/SFX search, dialogue gain and ducking for VF Studio"
requires-python = ">=3.11"
dependencies = [
    "fastmcp>=2.12,<3",
    "httpx>=0.27",
    "numpy>=1.26",
    "pydantic>=2.8",
    "vf-core",
]

[dependency-groups]
dev = [
    "pytest>=8.3",
    "ruff>=0.8",
]

[project.scripts]
vf-audio = "vf_audio.cli:main"
vf-audio-mcp = "vf_audio.mcp_server:main"

[tool.uv.sources]
vf-core = { path = "../vf-core", editable = true }

[tool.hatch.build.targets.wheel]
packages = ["src/vf_audio"]

[tool.hatch.build.targets.wheel.force-include]
"AGENTS.md" = "vf_audio/AGENTS.md"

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
known-first-party = ["vf_audio"]
````

## File: vf-broll/src/vf_broll/__init__.py
````python
"""Free B-roll search and Ken Burns Kdenlive projects."""
⋮----
__version__ = "1.2.0"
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
apply_parser = subparsers.add_parser("apply")
⋮----
render_parser = subparsers.add_parser("render")
⋮----
args = parser.parse_args(argv)
⋮----
providers = [
⋮----
items = _read_items(args.items)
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
slots = suggest_broll_slots(
⋮----
"""Search free providers in cascade and download valid media."""
⋮----
"""Apply approved B-roll placements to a cumulative Kdenlive project."""
result = apply_broll_project(
⋮----
"""Render a B-roll .kdenlive to MP4 explicitly via melt."""
result = render_broll_kdenlive(
⋮----
def main(argv: list[str] | None = None) -> int
⋮----
parser = argparse.ArgumentParser(prog="vf-broll-mcp")
⋮----
args = parser.parse_args(argv)
⋮----
payload = run_self_check()
````

## File: vf-broll/src/vf_broll/models.py
````python
"""Pydantic contracts for vf-broll."""
⋮----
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
⋮----
@model_validator(mode="after")
    def _check_bounds(self) -> BrollSlotSuggestion
⋮----
class BrollPlacement(BaseModel)
⋮----
asset_id: str = Field(pattern=r"^[a-zA-Z0-9_-]{1,64}$")
local_path: str = Field(min_length=1)
⋮----
source_in_sec: float = Field(default=0.0, ge=0.0)
motion: KenBurnsMotion = "zoom_in"
zoom_factor: float = Field(default=1.06, ge=1.0, le=1.18)
fade_in_sec: float = Field(default=0.20, ge=0.0, le=1.0)
fade_out_sec: float = Field(default=0.20, ge=0.0, le=1.0)
z_hint: int = Field(default=10, ge=1, le=35)
approved: bool = True
⋮----
provider: str = "local"
⋮----
@model_validator(mode="after")
    def _check_bounds(self) -> BrollPlacement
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
duration_frames = max(
fade_in_frames = _frame_at(
fade_out_frames = _frame_at(
meta: dict[str, object] = {
⋮----
probe = probe_media(local)
⋮----
clip_seconds = placement.end_sec - placement.start_sec
source_in_sec = min(
⋮----
"""Compile B-roll placements into a cumulative Kdenlive project."""
⋮----
parsed = [
⋮----
output = Path(output_dir)
resolved: list[tuple[BrollPlacement, Path]] = []
⋮----
local = Path(placement.local_path).expanduser()
⋮----
local = output / local
⋮----
job_path = _prepare_job_copy(Path(job_state_path), output)
⋮----
video = Path(str(video_path)).expanduser().resolve()
⋮----
base = _load_base_timeline(job, job_path)
profile = base.profile
assets: list[AssetEntry] = []
review_items: list[ReviewItem] = []
warnings: list[str] = []
used_ids: set[str] = set()
⋮----
asset_id = _unique_id(placement.asset_id, used_ids)
asset_local = local
⋮----
asset_local = _prepare_cover_image(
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
manifest_path = output / "manifests" / "broll.json"
⋮----
review_path: Path | None = None
⋮----
review_path = build_review_html(
⋮----
"""Render a B-roll .kdenlive to MP4 explicitly through melt."""
project = Path(kdenlive_path)
output = (
````

## File: vf-broll/src/vf_broll/providers.py
````python
"""Free B-roll provider cascade with keyless fallbacks and safe downloads."""
⋮----
USER_AGENT = (
ARCHIVE_MAX_VIDEO_BYTES = 60 * 1024 * 1024
HTTP_TIMEOUT_SEC = 20.0
MIN_LONG_SIDE = 640
SearchKind = Literal["any", "video", "image"]
Orientation = Literal["landscape", "portrait", "any"]
⋮----
VIDEO_EXTENSIONS = {".mp4", ".webm", ".mov", ".m4v"}
IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp"}
_OPENVERSE_LICENSES = ("cc0", "pdm", "by", "by-sa")
_WIKIMEDIA_API = "https://commons.wikimedia.org/w/api.php"
RETRY_STATUS_CODES = frozenset({429, 500, 502, 503, 504})
RETRY_DELAYS = (0.4, 1.2)
⋮----
def providers_status() -> dict[str, Any]
⋮----
"""Report optional API keys and the always-available keyless providers."""
⋮----
delays = list(RETRY_DELAYS if retry_delays is None else retry_delays)
⋮----
response = client.get(url, params=params, headers=headers)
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
url = item.get("largeImageURL")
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
local = Path(candidate.local_path or candidate.download_url)
⋮----
duration = candidate.duration_sec
⋮----
destination = destination_dir / _candidate_filename(candidate)
temporary = destination.with_name(
⋮----
response = _request_with_retry(client, candidate.download_url)
⋮----
converted = destination.with_name(
⋮----
"""Download and validate one candidate into ``destination_dir``."""
⋮----
default = ["pexels", "pixabay"]
⋮----
allowed = set(default)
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
remaining = limit - len(results)
fetch_limit = min(50, max(remaining * 4, 12))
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
candidates = _nasa_video_candidates(
⋮----
candidates = _wikimedia_candidates(
⋮----
candidates = [
relevant = [
⋮----
candidates = sorted(
⋮----
validated = _validated_candidate(
⋮----
tokens = [
⋮----
before = len(results)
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
def _fold(text: str) -> str
⋮----
normalized = unicodedata.normalize("NFKD", text.casefold())
⋮----
_PT_EN_TERMS: dict[str, str] = {
⋮----
_CONCEPT_QUERIES: tuple[tuple[str, str], ...] = (
⋮----
def _queries(terms: list[str], text: str) -> list[str]
⋮----
queries: list[str] = []
folded_text = _fold(text)
⋮----
translated: list[str] = []
⋮----
english_term = _PT_EN_TERMS.get(_fold(term))
⋮----
query = " ".join(translated[:size] + ["footage"])
⋮----
query = " ".join(translated[:2])
⋮----
_MOTIONS: tuple[KenBurnsMotion, ...] = (
⋮----
latest = half_end - slot_duration_sec
⋮----
allow_start = max(half_start, min(skip_initial_sec, half_end))
best: tuple[float, EditedSentence, list[str], list[str]] | None = None
⋮----
candidate_key = (score, -sentence.edited_start_sec)
⋮----
best = (score, sentence, terms, signals)
⋮----
start = _clamp_start(
end = min(start + slot_duration_sec, half_end)
⋮----
center = (half_start + half_end) / 2.0
⋮----
overlapping = [
text = _sentence_text(overlapping[0]) if overlapping else ""
⋮----
videos = [s for s in slots if s.recommended_kind == "video"]
images = [s for s in slots if s.recommended_kind == "image"]
result: list[BrollSlotSuggestion] = []
video_index = 0
image_index = 0
⋮----
prefer_video = len(result) % 2 == 0
⋮----
window_count = max(1, int(math.floor(duration / density_sec)))
⋮----
window_count = 1
paired: list[BrollSlotSuggestion] = []
⋮----
window_start = window * density_sec
window_end = min((window + 1) * density_sec, duration)
⋮----
midpoint = (window_start + window_end) / 2.0
halves: list[tuple[BrollKind, float, float, KenBurnsMotion]] = [
⋮----
slot = _best_slot_in_half(
⋮----
slot = _anchor_slot(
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
start = min(sentence.edited_start_sec, duration)
end = min(start + slot_duration_sec, duration)
⋮----
kind = (
⋮----
cap = max_slots if max_slots > 0 else len(candidates)
selected: list[BrollSlotSuggestion] = []
⋮----
ordered = sorted(selected, key=lambda item: item.start_sec)
⋮----
"""Suggest deterministic B-roll windows from edited sentences.

    With ``pair_video_and_image=True`` (default) every ``density_sec``
    window yields one ``video`` slot in its first half and one ``image``
    slot in its second half, guaranteeing at least that density.
    ``max_slots=0`` means unlimited (density-based); a positive value
    truncates keeping video/image balance.
    """
⋮----
duration = float(transcript.edited_duration_sec)
⋮----
slots = _paired_slots(
````

## File: vf-broll/tests/test_broll_phase1_providers_and_motion.py
````python
ROOT = Path(__file__).resolve().parents[1]
_ALLOWED_THIRD_PARTY = {
⋮----
def _png_bytes(width: int, height: int) -> bytes
⋮----
buffer = BytesIO()
⋮----
def _write_png(path: Path, width: int, height: int) -> Path
⋮----
def _write_mp4(path: Path, *, seconds: float = 2.0) -> Path
⋮----
ffmpeg = find_ffmpeg()
⋮----
def test_broll_isolated_from_sibling_packages() -> None
⋮----
source_dir = Path(vf_broll.__file__).parent
⋮----
tree = ast.parse(path.read_text(encoding="utf-8"))
⋮----
modules: list[str] = []
⋮----
modules = [alias.name for alias in node.names]
⋮----
modules = [node.module]
⋮----
top = module.split(".", 1)[0]
⋮----
pyproject = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
⋮----
def test_contracts_and_placement_validation() -> None
⋮----
placement = BrollPlacement(
⋮----
slot = BrollSlotSuggestion(
⋮----
scaled_width = int(round(canvas_width * zoom_factor))
scaled_height = int(round(canvas_height * zoom_factor))
dx = scaled_width - canvas_width
dy = scaled_height - canvas_height
end = max(1, duration_frames - 1)
center_x = -dx // 2
center_y = -dy // 2
⋮----
keyframes = build_ken_burns_keyframes(
⋮----
motion,  # type: ignore[arg-type]
⋮----
expected = _expected_keyframes(
⋮----
parsed = KdenliveTransformKeyframe.model_validate(keyframe)
⋮----
def test_ken_burns_rejects_invalid_inputs() -> None
⋮----
"spin",  # type: ignore[arg-type]
⋮----
status = providers_status()
⋮----
image_bytes = _png_bytes(800, 600)
⋮----
def handler(request: httpx.Request) -> httpx.Response
⋮----
url = str(request.url)
⋮----
def test_local_media_dir_finds_real_files(tmp_path: Path) -> None
⋮----
media = tmp_path / "media"
⋮----
video = _write_mp4(media / "clipe.mp4")
⋮----
transport = httpx.MockTransport(
candidate = BrollCandidate(
downloaded = download_candidate(
path = Path(downloaded.local_path)
⋮----
corrupt = httpx.MockTransport(
⋮----
small = httpx.MockTransport(
⋮----
def test_archive_video_keyless_provider(tmp_path: Path) -> None
⋮----
video_bytes = _write_mp4(tmp_path / "src.mp4").read_bytes()
⋮----
def test_nasa_video_keyless_provider(tmp_path: Path) -> None
⋮----
seen: list[tuple[dict[str, str], dict[str, str]]] = []
⋮----
user_agent = headers.get("user-agent", "")
⋮----
def test_video_short_query_fallback(tmp_path: Path) -> None
⋮----
calls = {"openverse": 0}
⋮----
seen_page_sizes: list[int] = []
⋮----
results = []
````

## File: vf-broll/tests/test_broll_phase2_kdenlive_e2e.py
````python
WIDTH = 1280
HEIGHT = 720
FPS = 30
⋮----
ffmpeg = find_ffmpeg()
⋮----
def _make_red_square_png(path: Path) -> Path
⋮----
image = Image.new("RGB", (1920, 1080), (0, 0, 0))
draw = ImageDraw.Draw(image)
⋮----
def _make_small_png(path: Path, color: tuple[int, int, int]) -> Path
⋮----
total_frames = int(round(duration_sec * FPS))
cut_frames = total_frames // cuts
clips = [
asset = KdenliveAsset(
⋮----
def _write_ass(path: Path) -> Path
⋮----
work = tmp_path / "job"
⋮----
base_path = work / "base_timeline.json"
⋮----
manifests: dict[str, str] = {}
completed = ["cut"]
⋮----
ass_path = _write_ass(work / "captions.ass")
captions_manifest = StageManifest(
captions_path = work / "manifests" / "captions.json"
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
def test_suggest_broll_slots_contract() -> None
⋮----
words = text.split()
share = 4.0 / len(words)
edited_words = [
⋮----
transcript = EditedTranscript(
slots = suggest_broll_slots(
⋮----
unlimited = suggest_broll_slots(transcript, max_slots=0)
⋮----
stopwords_only = EditedTranscript(
filler = suggest_broll_slots(
⋮----
def test_apply_broll_validation_errors(tmp_path: Path) -> None
⋮----
video = _make_video(
job_path = _job_fixture(
image = _make_small_png(tmp_path / "ok.png", (200, 40, 40))
placement = {
⋮----
missing = dict(placement, local_path=str(tmp_path / "missing.png"))
⋮----
short_video = _make_video(
⋮----
def test_approved_false_and_overlap_tracks(tmp_path: Path) -> None
⋮----
rejected = _make_small_png(tmp_path / "rejected.png", (255, 0, 0))
first = _make_small_png(tmp_path / "first.png", (0, 255, 0))
second = _make_small_png(tmp_path / "second.png", (0, 0, 255))
result = apply_broll_project(
⋮----
report = validate_kdenlive_file(Path(result.kdenlive_path))
⋮----
review = Path(result.review_html_path).read_text(encoding="utf-8")
⋮----
manifest = read_json_model(
⋮----
image = _make_red_square_png(tmp_path / "red_square.png")
green = _make_video(
⋮----
output = tmp_path / "broll out"
⋮----
review_path = Path(result.review_html_path)
⋮----
review = review_path.read_text(encoding="utf-8")
⋮----
job = read_json_model(Path(result.job_state_path), JobState)
⋮----
original = read_json_model(job_path, JobState)
⋮----
captions_manifest = read_json_model(
expected_ass = Path(
⋮----
baseline = compile_envelope_kdenlive(
⋮----
rendered = render_broll_kdenlive(
⋮----
first_move = _extract_rgb(
second_move = _extract_rgb(
⋮----
baseline_green = _extract_rgb(
broll_green = _extract_rgb(
⋮----
no_caption = _extract_rgb(
with_caption = _extract_rgb(
⋮----
def test_standalone_video_builds_job(tmp_path: Path) -> None
⋮----
transcript_path = tmp_path / "standalone_transcript.json"
⋮----
image = _make_small_png(tmp_path / "image.png", (20, 160, 60))
⋮----
def test_density_guarantees_video_and_image_per_45s() -> None
⋮----
text = "cidade noite carros 3"
tokens = text.split()
words = [
⋮----
sentences: list[EditedSentence] = []
⋮----
slots = suggest_broll_slots(transcript)
videos = [s for s in slots if s.recommended_kind == "video"]
images = [s for s in slots if s.recommended_kind == "image"]
⋮----
@pytest.mark.integration
def test_cover_image_full_frame_melt(tmp_path: Path) -> None
⋮----
vertical = Image.new("RGB", (736, 1472), (230, 20, 20))
draw = ImageDraw.Draw(vertical)
⋮----
image_path = tmp_path / "vertical.png"
⋮----
prepared = Path(manifest.assets[0].path)
⋮----
root = ET.parse(result.kdenlive_path).getroot()
⋮----
props = {
⋮----
frame = _extract_rgb(
top_left = frame[10, 10].astype(int)
right_center = frame[360, 1270].astype(int)
⋮----
def test_suggest_slots_queries_in_english() -> None
⋮----
slots = suggest_broll_slots(transcript, max_slots=0)
all_queries = [
⋮----
image = _make_small_png(tmp_path / "small.png", (10, 200, 30))
⋮----
output = tmp_path / "broll out2"
⋮----
asset = manifest.assets[0]
⋮----
stage_path = output / "stages" / "base_broll.kdenlive"
````

## File: vf-broll/pyproject.toml
````toml
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project]
name = "vf-broll"
version = "1.2.0"
description = "Free B-roll search and Ken Burns Kdenlive projects for VF Studio"
requires-python = ">=3.11"
dependencies = [
    "fastmcp>=2.12,<3",
    "httpx>=0.27",
    "numpy>=1.26",
    "pillow>=10",
    "pydantic>=2.8",
    "vf-core",
]

[dependency-groups]
dev = [
    "pytest>=8.3",
    "ruff>=0.8",
]

[project.scripts]
vf-broll = "vf_broll.cli:main"
vf-broll-mcp = "vf_broll.mcp_server:main"

[tool.uv.sources]
vf-core = { path = "../vf-core", editable = true }

[tool.hatch.build.targets.wheel]
packages = ["src/vf_broll"]

[tool.hatch.build.targets.wheel.force-include]
"AGENTS.md" = "vf_broll/AGENTS.md"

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
known-first-party = ["vf_broll"]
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
total_frames = int(np.asarray(log_probs).shape[0])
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
CUT_MATCH_TOLERANCE_SEC = 0.5
CUT_SAMPLE_RATE = 48000
⋮----
def _cut_word_key(text: str) -> str
⋮----
folded = _fold_text(text.strip())
⋮----
"""Load vf-cut ``aligned_words.json`` entries as (key, start, end).

    Tolerant by contract: a missing file or unexpected shape yields an
    empty pool and normal CTC alignment proceeds untouched.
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
start = item.get("start_sample")
end = item.get("end_sample")
⋮----
start_sec = float(start) / CUT_SAMPLE_RATE
end_sec = float(end) / CUT_SAMPLE_RATE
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
source = Path(source_video).expanduser()
⋮----
windows = list(ranges) or [(0.0, transcript.edited_duration_sec)]
sentences = [
pool = _load_cut_aligned_words(cut_aligned_words_path)
reused_spans: dict[int, list[tuple[float, float]]] = {}
used_pool: set[int] = set()
intersecting: list[int] = []
⋮----
window_start = max(
spans = _cut_reuse_spans(sentence, pool, used_pool, window_start)
⋮----
def _apply_reused() -> EditedTranscript
⋮----
original = transcript.sentences[reused_index]
reused_window_start = max(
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
spans = [
⋮----
spans = None
⋮----
wav_path = Path(handle.name)
⋮----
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
events: list[tuple[float, float, str, str]] = []
⋮----
lines = _line_groups(chunk)
previous_end = chunk.start_sec
⋮----
start = (
⋮----
end = max(
⋮----
end = max(start + 0.01, chunk.end_sec)
⋮----
end = start + 0.01
rendered_lines: list[str] = []
⋮----
parts: list[str] = []
⋮----
text = _rendered_word(word, chunk)
⋮----
color = chunk.preset.active_ass_color
scale = chunk.preset.active_scale_pct
⋮----
color = chunk.preset.primary_ass_color
⋮----
previous_end = end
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
font_name = resolve_installed_font(preset)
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

## File: vf-captions/src/vf_captions/cli.py
````python
"""Command line interface for vf-captions."""
⋮----
from .mcp_server import (  # noqa: E402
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
render_parser = subparsers.add_parser("render")
⋮----
args = parser.parse_args(argv)
⋮----
ranges = [
⋮----
glossary = [
⋮----
text_corrections = (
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
ELEGANT_PRESETS: dict[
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
def _installed_font_keys() -> set[str]
⋮----
keys: set[str] = set()
⋮----
def _font_available(name: str, installed: set[str]) -> bool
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

## File: vf-captions/tests/test_captions_sync_fix.py
````python
edited_words = [
sentence = EditedSentence(
⋮----
def _dialogue_rows(ass_text: str) -> list[list[str]]
⋮----
def _ass_seconds(value: str) -> float
⋮----
def test_last_word_extends_to_sentence_end() -> None
⋮----
transcript = _transcript(
chunks = build_caption_chunks(
rows = _dialogue_rows(render_ass(chunks))
last_end = _ass_seconds(rows[-1][2])
⋮----
def test_active_word_slots_have_zero_flicker() -> None
⋮----
def test_tail_linger_never_overlaps_next_chunk() -> None
⋮----
def test_timing_offset_clamps_to_zero() -> None
⋮----
source = tmp_path / "source.mp4"
⋮----
missing_source = tmp_path / "missing.mp4"
⋮----
def _make_mp4(path: Path) -> Path
⋮----
ffmpeg = find_ffmpeg()
⋮----
source = _make_mp4(tmp_path / "source.mp4")
⋮----
calls: dict[str, object] = {}
⋮----
class FakeAligner
⋮----
# spans are relative to the padded extraction window
⋮----
def loader(model_id: str, *, device: str) -> FakeAligner
⋮----
sentence = aligned.sentences[0]
⋮----
offset = (
⋮----
def test_normalize_word_for_ctc_pt_numbers_and_accents() -> None
⋮----
def test_ctc_tokens_use_delimiter_between_words() -> None
⋮----
vocab = {"a": 1, "b": 2, "|": 9, "[pad]": 0}
⋮----
def test_viterbi_vectorized_spans() -> None
⋮----
log_probs = np.full((12, 4), -20.0)
⋮----
spans = _viterbi_align_tokens(log_probs, [1, 2], 0)
⋮----
def test_aggregate_spans_interpolates_punctuation_word() -> None
⋮----
spans = _aggregate_word_spans(
⋮----
source = _make_mp4(tmp_path / "cache_source.mp4")
⋮----
class CountingAligner
⋮----
def __init__(self) -> None
⋮----
def make_transcript(text: str) -> EditedTranscript
⋮----
aligner = CountingAligner()
⋮----
def loader(model_id: str, *, device: str) -> CountingAligner
⋮----
cache_dir = tmp_path / "cache"
transcript = make_transcript("cache exame")
⋮----
corrupt_dir = tmp_path / "corrupt-cache"
⋮----
cached = json.loads(
⋮----
def _cut_words_file(path: Path, words: list[dict[str, object]]) -> Path
⋮----
cut_file = _cut_words_file(
calls: list[str] = []
⋮----
def exploding_loader(model_id: str, *, device: str)
⋮----
fake = FakeAligner()
⋮----
malformed = tmp_path / "aligned_words.json"
⋮----
partial_file = _cut_words_file(
````

## File: vf-captions/AGENTS.md
````markdown
# vf-captions v1.2.0 — Legendas karaoke Kdenlive-first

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
   - `text_corrections` corrige erros ASR; `aligned_words.json` do
     `vf-cut` é reusado antes do CTC (`reused_cut_alignments`);
   - `tail_linger_sec`/`min_last_word_sec`/`timing_offset_ms` controlam sync;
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

## File: vf-captions/instalar_vf_captions.bat
````batch
@echo off
setlocal
chcp 65001 >nul
for %%I in ("%~dp0..") do set "ROOT=%%~fI"
echo vf-captions v1.2.0 - wrapper do instalador unificado vf-studio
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
echo vf-captions v1.2.0 - wrapper do preparador unificado vf-studio
if not exist "%ROOT%\preparar_pasta_vf_studio.bat" (
    echo ERRO: pacote isolado detectado. Use o bundle vf-studio unificado.
    pause
    exit /b 1
)
call "%ROOT%\preparar_pasta_vf_studio.bat" %*
exit /b %errorlevel%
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
def _validate_project(args: argparse.Namespace) -> int
⋮----
payload = validate_final_project(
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
license_label = " ".join(
metadata = " · ".join(
source_link = ""
⋮----
source_href = html.escape(item.source_url, quote=True)
source_link = (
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
temporary = path.with_name(f".{path.name}.tmp")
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

## File: vf-broll/tests/test_broll_phase3_mcp_cli_setup.py
````python
ROOT = Path(__file__).resolve().parents[1]
⋮----
def _broll_job(tmp_path: Path) -> tuple[Path, Path]
⋮----
source = tmp_path / "source.mp4"
⋮----
transcript = EditedTranscript(
transcript_path = tmp_path / "edited_transcript.json"
⋮----
profile = KdenliveProfile(
clip = KdenliveClipItem(
base = BaseTimeline(
base_path = tmp_path / "base_timeline.json"
⋮----
job = JobState(
job_path = tmp_path / "job_state.json"
⋮----
def _write_png(path: Path) -> Path
⋮----
def test_mcp_tools_registered_and_full_flow(tmp_path: Path) -> None
⋮----
media = tmp_path / "media"
⋮----
output = tmp_path / "out"
⋮----
async def _run() -> tuple[dict, dict, dict, dict]
⋮----
health = await client.call_tool("broll_health", {})
slots = await client.call_tool(
search = await client.call_tool(
candidate = search.data["candidates"][0]
applied = await client.call_tool(
⋮----
report = validate_kdenlive_file(
⋮----
manifest = read_json_model(
⋮----
def test_mcp_structured_errors(tmp_path: Path) -> None
⋮----
image = _write_png(tmp_path / "ok.png")
missing = tmp_path / "missing.png"
⋮----
async def _run() -> tuple[dict, dict, dict]
⋮----
no_input = await client.call_tool(
missing_asset = await client.call_tool(
empty_query = await client.call_tool(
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
entry = persisted["mcp"]["vf-broll"]
⋮----
global_dir = home / ".config" / "opencode"
⋮----
def test_wrappers_agents_and_readme_contract() -> None
⋮----
install_wrapper = (ROOT / "instalar_vf_broll.bat").read_text(
prepare_wrapper = (
unified_install = (
unified_prepare = (
agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
readme = (ROOT / "README.md").read_text(encoding="utf-8")
````

## File: vf-captions/src/vf_captions/__init__.py
````python
"""vf-captions: selective Kdenlive karaoke captions."""
⋮----
__version__ = "1.2.0"
⋮----
__all__ = ["__version__"]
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
words = _sentence_words(sentence)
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
index = 0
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
selected: list[tuple[str, float, float, CaptionStylePreset]] = []
⋮----
next_sentence_start = (
repaired = _repair_sentence_words(
repaired = _apply_text_corrections(repaired, text_corrections)
⋮----
midpoint = (start + end) / 2.0
chosen = _chosen_range(midpoint, ranges)
⋮----
style = resolve_preset(
⋮----
normalised: list[tuple[str, float, float, CaptionStylePreset]] = []
⋮----
next_start = selected[index + 1][1]
⋮----
end = start + MIN_WORD_CS_SEC
⋮----
next_limit = (
limit = min(next_limit, edited_duration_sec)
⋮----
active = _active_tail_range(chunk, ranges)
⋮----
limit = min(limit, active.end_sec + RANGE_TAIL_EPS_SEC)
target = min(
⋮----
"""Filter transcript words by ranges and group them into caption chunks."""
project_width = width or transcript.width
project_height = height or transcript.height
explicit_ranges = bool(ranges)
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
⋮----
covers_all = (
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
caption_mode: CaptionMode = "full"
highlight_mode: Literal["active_word", "karaoke_fill"] = "active_word"
tail_linger_sec: float = Field(default=0.22, ge=0.0)
timing_offset_ms: int = 0
selected_moments: list[SmartCaptionMoment] = Field(
range_presets: list[dict[str, Any]] = Field(default_factory=list)
reused_cut_alignments: int = Field(default=0, ge=0)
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
alignment_reason: str = ""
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
explicit_ranges = [
effective_mode: CaptionMode = (
selected_moments: list[SmartCaptionMoment] = []
computed_ranges = explicit_ranges
⋮----
computed_ranges = []
⋮----
computed_ranges = select_first_seconds_range(
⋮----
selected_moments = select_smart_caption_ranges(
⋮----
computed_ranges = [
⋮----
source_video = _resolve_path(job_path.parent, job.source_video)
range_windows = [
⋮----
cut_aligned_words_path = _find_cut_aligned_words(
⋮----
reused_cut_alignments = int(
⋮----
alignment_applied = bool(alignment.get("applied"))
effective_tail_linger_sec = (
max_sentence_tail_expand_sec = (
chunks = build_caption_chunks(
range_presets = _range_presets(computed_ranges, selected_moments)
source_stem = Path(job.source_video).stem
stage_path: Path | None = None
⋮----
stem = _project_stem(job, project_name)
kdenlive_path = output / f"{stem}.kdenlive"
⋮----
stem = f"{source_stem}_captions"
kdenlive_path = canonical_final_kdenlive_path(
stage_path = stage_kdenlive_path(output, source_stem, "captions")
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

## File: vf-captions/pyproject.toml
````toml
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project]
name = "vf-captions"
version = "1.2.0"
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
align = [
    "torch>=2.5",
    "transformers>=4.48",
]

[dependency-groups]
dev = [
    "pytest>=8.3",
    "ruff>=0.8",
]

[project.scripts]
vf-captions = "vf_captions.cli:main"
vf-captions-mcp = "vf_captions.mcp_server:main"

[[tool.uv.index]]
name = "pytorch-cu128"
url = "https://download.pytorch.org/whl/cu128"
explicit = true

[tool.uv.sources]
torch = { index = "pytorch-cu128" }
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

## File: vf-captions/README.md
````markdown
# vf-captions v1.2.0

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
health checks e registra todos os MCPs. O alinhamento CTC é opcional:
`uv sync --extra align`.

## CLI

```bash
vf-captions health
vf-captions presets --orientation 9:16
vf-captions suggest-smart --job-state ./work/job_state.json
vf-captions generate --output-dir ./captions \
  --job-state ./work/job_state.json \
  --mode smart --smart-hook-preset opus_punch --align-words off
vf-captions generate --output-dir ./captions \
  --job-state ./work/job_state.json --range 1.0:3.0
vf-captions render ./captions/projeto.kdenlive ./captions/preview.mp4 --mode preview
```

`generate` **não** gera MP4. `render` é sempre opt-in e usa `melt`.

## MCP (5 tools)

- `captions_health` — FFmpeg, melt, NVENC, fontes, ASR e versões.
- `captions_presets` — 5 estilos elegantes 16:9/9:16 (legados opcionais).
- `captions_suggest_smart` — momentos-chave somente leitura.
- `captions_generate` — gera `.ass`/`.srt`, manifesto e `.kdenlive`.
- `captions_render` — render opt-in via `melt`.

## Estilos

- `editorial_gold`, `opus_punch`, `cyber_neon`, `cinema_pill`,
  `mono_terminal`: cada um resolve automaticamente 16:9 ou 9:16.
- `auto`: horizontal → `editorial_gold`; vertical → `opus_punch`.
- Legados `yt_*`/`short_*` continuam aceitos por `preset` e aparecem em
  `captions_presets` com `include_legacy=True`.

## Modos

- `full`: legenda toda a fala.
- `first_30s`: cobre os primeiros 30 s (+ grace de frase).
- `smart`: ganchos dos primeiros 30 s + melhores momentos do corpo,
  respeitando `min_gap_sec` e `max_coverage_ratio`.
- `ranges`: apenas as faixas informadas (retrocompatível).

## Sincronia

- `tail_linger_sec`: mantém a última palavra visível sem invadir o próximo chunk.
- `min_last_word_sec`: piso de duração da última palavra.
- `timing_offset_ms`: deslocamento global com clamp em `0.0`.
- `align_words`: `off`, `auto` (silencioso sem dependências) ou `ctc`.

## Desenvolvimento

```bash
uv sync --group dev
uv run ruff check src tests
uv run pytest -q
```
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
post_candidates = extract_post_transcript_glossary_candidates(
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
stage_path: Path | None = None
final_path: Path | None = None
⋮----
kind = "resolve"
⋮----
kind = "premiere"
⋮----
kind = "kdenlive"
stage_path = output / "stages" / f"{stem}_cut.kdenlive"
final_path = output / f"{stem}_final.kdenlive"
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
def test_mcp_suggest_smart_is_read_only(tmp_path: Path) -> None
⋮----
async def _run() -> tuple[dict, dict]
⋮----
suggestion = await client.call_tool(
missing = await client.call_tool(
⋮----
def test_mcp_generate_smart_mode(tmp_path: Path) -> None
⋮----
generated = asyncio.run(_run())
⋮----
ass_text = Path(generated["ass_path"]).read_text(encoding="utf-8")
⋮----
def test_mcp_generate_ctc_without_align_extra(tmp_path: Path) -> None
⋮----
def test_cli_suggest_smart_subprocess(tmp_path: Path) -> None
⋮----
result = subprocess.run(
⋮----
payload = json.loads(result.stdout)
⋮----
def test_cli_health_subprocess() -> None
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

## File: vf-core/src/vf_core/__init__.py
````python
"""vf-core: shared media, transcript and review primitives."""
⋮----
__version__ = "1.1.0"
⋮----
__all__ = [
````

## File: vf-core/src/vf_core/contracts.py
````python
"""Universal Pydantic contracts and atomic JSON I/O."""
⋮----
T = TypeVar("T", bound=BaseModel)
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
⋮----
license: str = ""
⋮----
provider: str = ""
⋮----
@model_validator(mode="after")
    def _check_source_url(self) -> ReviewItem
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
av_group_key = str(meta.get("av_group_key") or entry.asset_id)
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
"""Compile a cumulative Kdenlive project from a JobState envelope."""
⋮----
base = _load_base_timeline(job, job_path)
assets = [asset.model_copy(deep=True) for asset in base.assets]
tracks = [track.model_copy(deep=True) for track in base.tracks]
used_asset_ids = {asset.asset_id for asset in assets}
existing_names = {track.name for track in tracks}
bin_asset_ids: dict[tuple[str, str], str] = {
subtitle_ass_path = ""
video_entries: list[tuple[str, AssetEntry]] = []
music_entries: list[tuple[str, AssetEntry]] = []
sfx_entries: list[tuple[str, AssetEntry]] = []
dialogue_gain_db: float | None = None
dialogue_wav_raw: str = ""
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
video_tracks = _allocate_tracks(
⋮----
spec = KdenliveProjectSpec(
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
video = tmp_path / "broll_long.mp4"
⋮----
manifest_path = _write_manifest(tmp_path, "broll.json", manifest)
⋮----
output = tmp_path / "broll_long.kdenlive"
⋮----
chains = [
⋮----
expected_chain_out = frames_to_mlt_timecode(299, 30, 1)
⋮----
expected_entry_out = frames_to_mlt_timecode(89, 30, 1)
broll_entries = [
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
def _xml_property(element: ET.Element, name: str) -> str
⋮----
prop = element.find(f"property[@name='{name}']")
⋮----
def _filter_props(element: ET.Element) -> list[dict[str, str]]
⋮----
filters: list[dict[str, str]] = []
⋮----
props = {
⋮----
producers = {
⋮----
playlist_id = playlist.get("id") or ""
⋮----
producer = producers.get(entry.get("producer") or "")
⋮----
resource = _xml_property(producer, "resource")
⋮----
track_ids = {
⋮----
music_path = tmp_path / "music.wav"
⋮----
sfx_path = tmp_path / "whoosh.wav"
⋮----
click_path = tmp_path / "click.wav"
⋮----
captions_path = _write_manifest(tmp_path, "captions.json", captions)
audio_path = _write_manifest(tmp_path, "audio.json", audio)
⋮----
output = tmp_path / "with_audio.kdenlive"
⋮----
a1_tractor = _tractor_for_playlist(
⋮----
a1_gain_filters = [
⋮----
music_volume = [
⋮----
music_levels = [
⋮----
sfx_volume = [
⋮----
legacy = StageManifest.model_validate(
⋮----
output = tmp_path / "dialogue_only.kdenlive"
⋮----
a1_tractor = _tractor_for_playlist(root, a1_playlist)
levels = [
⋮----
producers = {}
⋮----
element_id = element.get("id") or ""
⋮----
count = 0
⋮----
music_path = tmp_path / "loop_music.wav"
⋮----
segments = [
⋮----
output = tmp_path / "loop_dedup.kdenlive"
⋮----
dialogue_wav = tmp_path / "dialogue_a1_norm.wav"
⋮----
output = tmp_path / "dialogue_wav.kdenlive"
⋮----
playlist_el = root.find(f"playlist[@id='{dialogue_playlist}']")
⋮----
video_playlist_el = root.find(
⋮----
tractor = _tractor_for_playlist(root, dialogue_playlist)
⋮----
def test_dialogue_wav_missing_fails_closed(tmp_path: Path) -> None
⋮----
presenter = tmp_path / "presenter.mp4"
⋮----
early = tmp_path / "early_broll.mp4"
⋮----
output = tmp_path / "crop_corners.kdenlive"
⋮----
early_number = int(early_playlist.removeprefix("playlist"))
presenter_number = int(
⋮----
services = [
⋮----
def test_public_envelope_api() -> None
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
registry = json.loads(
⋮----
source = REPO_ROOT / str(recipe["source"])
destination = root / str(recipe["source"])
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
broll = payload["mcp"]["vf-broll"]
⋮----
audio = payload["mcp"]["vf-audio"]
⋮----
shorts_entry = payload["mcp"]["vf-shorts"]
⋮----
motion_entry = payload["mcp"]["vf-motion"]
⋮----
agents_text = (target / "AGENTS.md").read_text(encoding="utf-8")
⋮----
recipe_command_path = (
⋮----
recipe_guide = target / "MCP_GUIDES" / "teste-completo.md"
⋮----
recipe_command = (
⋮----
command_text = recipe_command.read_text(encoding="utf-8")
⋮----
second = vf_studio_setup.register_mcps(
⋮----
summary = vf_studio_setup.create_quick_test(workspace)
⋮----
quick_payload = json.loads(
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
⋮----
custom_agents = "# meu guia customizado\n"
⋮----
other_command = target / ".opencode" / "commands" / "meu-comando.md"
⋮----
def test_recipe_covers_every_registered_mcp() -> None
⋮----
recipe_text = (
⋮----
prefix = mcp["name"].removeprefix("vf-")
⋮----
minimal_workspace = _fake_workspace(tmp_path / "min-case")
minimal_target = tmp_path / "min-case" / "project"
⋮----
minimal = vf_studio_setup.register_mcps(
⋮----
minimal_payload = json.loads(
⋮----
youtube_workspace = _fake_workspace(tmp_path / "yt-case")
youtube_target = tmp_path / "yt-case" / "project"
⋮----
youtube = vf_studio_setup.register_mcps(
⋮----
bad_workspace = _fake_workspace(tmp_path / "bad-case")
bad_target = tmp_path / "bad-case" / "project"
⋮----
workspace = _fake_workspace(tmp_path / "versioned-case")
versioned = workspace / "vf-cut-4.4.1"
⋮----
resolved = vf_studio_setup._resolve_package_dir(
⋮----
target = tmp_path / "versioned-case" / "project"
⋮----
guide_copy = target / "MCP_GUIDES" / "vf-cut-AGENTS.md"
⋮----
newest = workspace / "vf-cut-4.5.0"
⋮----
second_target = tmp_path / "versioned-case" / "project2"
⋮----
second_payload = json.loads(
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
echo  vf-studio v2.1.0 - instalador unificado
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
taskkill /F /IM vf-broll-mcp.exe >nul 2>nul
taskkill /F /IM vf-audio-mcp.exe >nul 2>nul
taskkill /F /IM vf-shorts-mcp.exe >nul 2>nul
taskkill /F /IM vf-motion-mcp.exe >nul 2>nul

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

echo [4/5] Sincronizando vf-core, vf-cut, vf-captions, vf-broll, vf-audio, vf-shorts e vf-motion...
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
      "extras": ["asr", "align"],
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
      "extras": ["matte"],
      "health_entry": "vf-motion"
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
      "extras": ["asr", "align"],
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
      "extras": ["matte"],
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
    }
  ]
}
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
echo  vf-studio v2.1.0 - preparar pasta de edicao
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

set "PROFILE=all"
set "PROFILE_ARG=%~2"
if defined PROFILE_ARG (
    if "%PROFILE_ARG:~0,10%"=="--profile=" set "PROFILE=!PROFILE_ARG:~10!"
    if "%PROFILE_ARG%"=="--profile" set "PROFILE=%~3"
)
echo Sincronizando pacotes e registrando MCPs (perfil %PROFILE%) em "%TARGET_DIR%"...
uv run --no-project python "%~dp0tools\vf_studio_setup.py" prepare "%TARGET_DIR%" --create --profile "%PROFILE%"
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
def _crop_active(clip: KdenliveClipItem) -> bool
⋮----
crop = clip.crop
⋮----
crop_filter = ET.SubElement(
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
⋮----
audio_track = spec.tracks[1]
clip = audio_track.clips[0]
update: dict[str, object] = {"gain_db": clip_gain_db}
⋮----
new_clip = clip.model_copy(update=update)
new_track = audio_track.model_copy(update={"clips": [new_clip]})
tracks = list(spec.tracks)
⋮----
output = tmp_path / "clip_gain_keyframes.kdenlive"
⋮----
entry = playlist0.find("entry")
⋮----
volume_filters = [
⋮----
tractor1 = root.find("tractor[@id='tractor1']")
⋮----
tractor_volume = [
⋮----
output = tmp_path / "clip_gain_constant.kdenlive"
⋮----
volume_filter = volume_filters[0]
⋮----
def test_gain_db_bounds_are_validated() -> None
⋮----
base = _make_real_mp4(tmp_path / "gain_base.mp4")
⋮----
loud_project = tmp_path / "gain_0db.kdenlive"
⋮----
loud_root = ET.parse(loud_project).getroot()
loud_tractor = loud_root.find("tractor[@id='tractor1']")
⋮----
quiet_project = tmp_path / "gain_m12db.kdenlive"
⋮----
quiet_root = ET.parse(quiet_project).getroot()
quiet_tractor = quiet_root.find("tractor[@id='tractor1']")
⋮----
gain_filters = [
⋮----
loud_render = render_kdenlive_mp4(
quiet_render = render_kdenlive_mp4(
⋮----
delta_db = quiet_lufs - loud_lufs
⋮----
def _filter_map(element: ET.Element) -> dict[str, str]
⋮----
def test_no_internal_added_on_user_filters(tmp_path: Path) -> None
⋮----
gained_track = audio_track.model_copy(update={"gain_db": -12.0})
⋮----
spec = spec.model_copy(update={"tracks": tracks})
output = tmp_path / "native.kdenlive"
⋮----
internal = [
⋮----
by_id = {
fadein = _filter_map(by_id["fadein"])
⋮----
fadeout = _filter_map(by_id["fadeout"])
⋮----
volume = _filter_map(by_id["volume"])
⋮----
transform_props = _filter_map(transform)
⋮----
video_clip = spec.tracks[0].clips[0]
new_clip = video_clip.model_copy(
new_track = spec.tracks[0].model_copy(update={"clips": [new_clip]})
⋮----
output = tmp_path / "crop_corners.kdenlive"
⋮----
entry = playlist2.find("entry")
⋮----
services = [
⋮----
crop_filter = next(
crop_props = _filter_map(crop_filter)
⋮----
corners_filter = next(
corners_props = _filter_map(corners_filter)
⋮----
elsewhere = tmp_path / "elsewhere"
⋮----
root = tmp_path / "workspace"
deep = root / "a" / "b" / "c"
⋮----
loaded = load_workspace_env(deep)
⋮----
empty_dir = tmp_path / "empty"
⋮----
raw = tmp_path / f"frame-{width}x{height}-{seconds:.2f}.rgb"
⋮----
def _make_split_video(path: Path) -> Path
⋮----
def test_crop_melt_split_screen_no_leak(tmp_path: Path) -> None
⋮----
video = _make_split_video(tmp_path / "split.mp4")
⋮----
project = tmp_path / "crop.kdenlive"
⋮----
rendered = render_kdenlive_mp4(
frame = _extract_frame(
# MLT crop keeps the remaining half at natural size inside the
# qtblend rect: the red left half must be fully gone (no leak)
# and the green right half is visible in the center.
⋮----
center_pixel = frame[640, 360].astype(int)
⋮----
def test_corners_melt_25d(tmp_path: Path) -> None
⋮----
melt = find_melt()
⋮----
query = subprocess.run(
⋮----
blue = _make_real_mp4(tmp_path / "corners_blue.mp4")
⋮----
green = tmp_path / "corners_green.mp4"
⋮----
project = tmp_path / "corners.kdenlive"
⋮----
frame = _extract_rgb(Path(rendered.output_path), 1.0, tmp_path)
center = frame[360, 640].astype(int)
corner = frame[10, 10].astype(int)
````

## File: README.md
````markdown
# VF Studio

Workspace único das ferramentas de edição VF:

| Componente | Versão | Papel |
| --- | --- | --- |
| [`vf-core`](vf-core/README.md) | 1.1.0 | Primitivas compartilhadas de mídia, contratos de transcrição e revisão |
| [`vf-cut`](vf-cut/README.md) | 4.4.1 | Motor standalone de decupagem com MCP, planner e export NLE/Recut |
| [`vf-captions`](vf-captions/README.md) | 1.2.0 | Legendas karaoke seletivas `.ass`/`.srt` nativas do Kdenlive |
| [`vf-broll`](vf-broll/README.md) | 1.2.0 | B-roll free com fallback keyless, Ken Burns e compilação Kdenlive-first |
| [`vf-audio`](vf-audio/README.md) | 1.2.0 | Música/SFX free, ganho `-16 LUFS`, ducking e compilação Kdenlive-first |
| [`vf-shorts`](vf-shorts/README.md) | 1.1.0 | Shorts 9:16 com face tracking, full-face e split-screen |
| [`vf-motion`](vf-motion/README.md) | 1.1.0 | Web Animation com alfa real, 2.5D e texto atrás do apresentador |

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
├── vf-broll/                       # B-roll free + Ken Burns Kdenlive-first
├── vf-audio/                       # música/SFX free + ducking Kdenlive-first
├── vf-shorts/                      # Shorts 9:16 (face tracking + split)
├── vf-motion/                      # Web Animation alfa + 2.5D + texto atrás
├── recipes/                        # /teste-completo, /decupar, /youtube, /shorts
├── .env.example                    # modelo de chaves gratuitas opcionais
└── releases/                       # uma pasta por versão, no máximo 3
```

## Novidades v2.1.0

- `vf-core` 1.1.0: `configure_clean_cli()`, atribuição completa
  (`creator`/`license_version`/`source_url` validada),
  `map_edited_window_to_source()` para consumidores `2b`,
  `validator.py` (`vf-core validate-project` + `CREDITS.md`),
  helpers `stages/` + `<stem>_final.kdenlive` e descoberta resiliente
  de pastas versionadas (`vf-cut-4.4.1`) no setup.
- `vf-cut`: health fail-closed do alinhador, paridade total CLI
  (`transcript`, `plan --trim-clips/@arquivo.json`), trims aditivos,
  gates com `export_blocked`/`blocking_reasons` e glossário em 5 âncoras.
- `vf-captions` 1.2.0: reuso de `aligned_words.json` do `vf-cut`,
  smart sem frase truncada (`smart_max_moments=0` auto-escala),
  `range_presets` e `text_corrections`.
- `vf-broll`/`vf-audio` 1.2.0: retry `504`, over-fetch/relevância/
  queries EN/upscale warning (broll); anti-vocal, trim RMS de SFX
  15–45 s, loudness auditável e batching do `dialogue_a1_norm.wav` (audio).
- Hotfix `2b`: `vf-shorts` 1.1.0 com face tracking por segmentos-fonte,
  loop do bottom no split-screen e ganchos sem conector suspenso;
  `vf-motion` 1.1.0 com `text_behind` por segmentos, `web_scroll`
  (6ª tool) e templates responsivos 16:9/9:16.
- Receitas no contrato final único `<stem>_final.kdenlive` (+ `stages/`)
  com etapa obrigatória `vf-core validate-project` gerando
  `final_validation_report.json` e `CREDITS.md`.

## Novidades v2.0.0

- Hotfixes da v1.5.x: XML nativo Kdenlive 26.08.2 sem `internal_added` em
  filtros editáveis, registro fail-closed de todos os MCPs (incl. `vf-cut`),
  `dialogue_wav` normalizado na A1 do `vf-audio` 1.1.0 (ducking real 0.40 s,
  Archive keyless + UA Wikimedia), cover-crop e densidade
  `1 vídeo + 1 imagem / 45 s` no `vf-broll` 1.1.0 (Archive/NASA keyless) e
  CTC vetorizado GPU no `vf-captions` 1.1.1 (`extras: asr+align` ativos).
- `vf-shorts` 1.0.0: ganchos virais, face tracking OpenCV suavizado,
  projetos `full_face` e `split_screen` 9:16 em envelope próprio.
- `vf-motion` 1.0.0: 6 templates Web Animation com alfa real (VP9
  `yuva420p` via Edge/Chrome local), captura web, 2.5D `frei0r.c0rners`
  e Texto Atrás do Apresentador com matte ≤8 s.
- Perfis de MCP (`all`, `youtube`, `shorts`, `minimal`) no instalador e
  receitas oficiais `/decupar`, `/youtube`, `/shorts`, `/teste-completo`.
- `/teste-completo` gera 1 `.kdenlive` longo unificado
  (`<stem>_completo.kdenlive`) + 3 projetos de Shorts distintos.

## Novidades v1.5.0

- `vf-audio` 1.0.0: busca free em cascata (`Freesound`/`Jamendo` opcionais →
  `Openverse`/`Wikimedia` keyless → pasta local curada), ganho de diálogo
  `-16 LUFS` na A1, música com ducking na A2, SFX na A3, `review_audio.html`,
  5 tools MCP e compilação cumulativa sem MP4 automático.
- `vf-core`: ganho de trilha/clipe (`gain_db`), `StageManifest.meta` e
  roteamento determinístico `A1` (diálogo), `A2` (música) e `A3` (SFX).
- Receita ativável `/teste-completo`: exercita `vf-cut`, `vf-captions`,
  `vf-broll` e `vf-audio` sobre o vídeo da pasta raiz em um único comando,
  instalada automaticamente em toda pasta preparada.
- Instalador unificado v1.5.0 com os 5 pacotes e 4 MCPs.

## Novidades v1.4.0

- `vf-captions` 1.1.0: correção da última palavra/flicker, alinhador CTC
  opcional, 5 estilos elegantes auto-adaptáveis e modos `full`, `first_30s`,
  `smart` e `ranges`.
- `vf-broll` 1.0.0: busca free em cascata (`Pexels`/`Pixabay` opcionais →
  `Openverse`/`Wikimedia` keyless → pasta local), Ken Burns `qtblend`,
  `review.html`, 5 tools MCP e compilação cumulativa em V2/V3.
- `vf-core`: `kdenlive:id` em todos os `<entry>` e `asset_duration_frames`
  para B-roll com `source_in_frame > 0`.
- Instalador unificado v1.4.0 com os 4 pacotes e 3 MCPs.

## Instalação

O fluxo oficial é único para todo o workspace. Os `.bat` dentro dos pacotes
são apenas wrappers de compatibilidade.

### Windows

1. Baixe o bundle único `vf-studio-v2.1.0-windows.zip` em
   [`releases/v2.1.0/`](releases/v2.1.0/) e extraia.
2. Execute **`instalar_vf_studio.bat`** uma única vez.
   Ele instala `vf-core[asr]`, `vf-cut[align]`, `vf-captions[asr,align]`,
   `vf-broll`, `vf-audio`, `vf-shorts` e `vf-motion[matte]`, valida
   FFmpeg/ffprobe e registra os 6 MCPs.
3. O instalador cria `TesteRapido/` já com `opencode.json`, guias, as
   receitas oficiais e todos os MCPs para teste imediato.
4. Para outra pasta, execute:
   ```bat
   preparar_pasta_vf_studio.bat "C:\Caminho\Da\Sua\Pasta"
   preparar_pasta_vf_studio.bat "C:\Caminho\Da\Sua\Pasta" --profile youtube
   ```
   Perfis: `all` (padrão, 6 MCPs), `youtube` (sem shorts), `shorts`
   (sem motion) e `minimal` (`vf-cut` + `vf-captions`). Todos incluem
   `vf-cut`; perfil inválido falha fechado.

### Teste completo (`/teste-completo`)

Coloque um vídeo (`.mp4`/`.mkv`/`.mov`) na raiz da pasta preparada, abra o
OpenCode nela e digite `/teste-completo` (ou peça *"faça um teste completo
usando o vídeo na pasta raiz"*). A receita encadeia `vf-cut` →
`vf-captions` (smart alinhado) → `vf-broll` (1+1 a cada 45 s) →
`vf-audio` → `vf-motion` → `vf-shorts` em modo `2b`, sem MP4 automático,
e entrega o `.kdenlive` longo unificado (`<stem>_final.kdenlive`, com
intermediários em `stages/` e validação `vf-core validate-project` +
`CREDITS.md`) mais 3 Shorts (`short_01`–`short_03`) em
`teste_completo_out/`. O setup grava
as receitas em `MCP_GUIDES/` e `.opencode/commands/`. Chaves opcionais de
API ficam no modelo `.env.example` (nunca commite valores reais).

### Python wheels

```bash
uv pip install vf_core-1.1.0-py3-none-any.whl
uv pip install vf_cut-4.4.1-py3-none-any.whl
uv pip install vf_captions-1.2.0-py3-none-any.whl
uv pip install vf_broll-1.2.0-py3-none-any.whl
uv pip install vf_audio-1.2.0-py3-none-any.whl
uv pip install vf_shorts-1.1.0-py3-none-any.whl
uv pip install vf_motion-1.1.0-py3-none-any.whl
vf-core health
vf-cut health
vf-captions health
vf-broll health
vf-audio health
vf-shorts health
vf-motion health
```

Consulte [`vf-core/README.md`](vf-core/README.md),
[`vf-cut/README.md`](vf-cut/README.md),
[`vf-captions/README.md`](vf-captions/README.md),
[`vf-broll/README.md`](vf-broll/README.md),
[`vf-audio/README.md`](vf-audio/README.md),
[`vf-shorts/README.md`](vf-shorts/README.md) e
[`vf-motion/README.md`](vf-motion/README.md) para requisitos, comandos e
fluxo de edição.

## Release

O release atual é [`v2.1.0`](https://github.com/ticosanjr/vf-studio/releases/tag/v2.1.0):
**vf-studio v2.1.0 — auditoria fechada: sincronia `2b`, atribuição
completa e validação final**, com `vf-core` 1.1.0, `vf-cut` 4.4.1,
`vf-captions` 1.2.0, `vf-broll` 1.2.0, `vf-audio` 1.2.0,
`vf-shorts` 1.1.0 e `vf-motion` 1.1.0. Assets e checksums em
[`releases/v2.1.0/`](releases/v2.1.0/); o histórico fica nas pastas por
versão em [`releases/`](releases/). O `v2.0.0` trouxe `vf-shorts` +
`vf-motion` + perfis; o `v1.5.1` foi um snapshot do código `v1.5.0`.

Cada release exige um repomix novo e mantém no máximo 3 versões em
`releases/`.
````
