# vf-studio v2.12.1 — hotfix de completude: visão standalone, script compacto e locate por fonte — 2026-12-12

Hotfix editorial sobre a v2.12.0, implementando o
`PLAN-vf-studio-v2.12.1.md` (2 fases): fecha as pendências da
v2.12.0 com o extra `vision` (`opencv-python-headless`) no
`vf-core` para o `vf-core scene-map` standalone, cache do
`CascadeClassifier`, filtro de janelas bloqueadas no thumbnail
`.kdenlive`, auditoria/completude das linhas truncadas das Fases
3/5 (`vf-broll`/`vf-audio`), exposição do roteiro compacto
(`vf-core script` + `<stem>_edited_script.txt`),
`locate_phrase(which="edited"|"source")`, `shorts_locate_phrase`
com `make_tool_guard` no `vf-shorts` e sincronização de
docs/wrappers para a v2.12.1.

## Fase 1 — `vf-core` 1.10.1 + auditoria `vf-broll` 1.11.1 / `vf-audio` 1.11.1

- Extra opcional `vision = ["opencv-python-headless>=4.10,<5"]`
  no `vf-core` (o 5.x removeu `CascadeClassifier` dos bindings;
  o teto preserva a API Haar) e `mcp_registry.json` com
  `extras: ["asr", "vision"]`.
- `_load_face_cascade()` com `@lru_cache(maxsize=1)` em
  `scene_map.py` e `qa_sheet.py` (degrada limpo sem cv2/cascade).
- Thumbnail `.kdenlive` filtra frames em janelas bloqueadas
  (V2/V3/screen via `timeline_occupancy`) antes do melt, com
  fallback uniforme se tudo estiver bloqueado.
- `vf-broll`: `duration_sec: float | None` (default 3,2 s no
  apply) e warning `broll_skipped_screen_recording_windows`
  na sugestão de slots.
- `vf-audio`: limiar do envelope em `noise_floor + 6 dB`,
  `build_speech_intervals(audio_envelope=...)` com fallback
  idêntico ao transcript e herança de
  `music_min_duration_sec`/`local_music_dir`/`local_sfx_dir`
  na busca via `JobState.channel_profile`.

## Fase 2 — Ergonomia LLM + consolidação v2.12.1

- `locate_phrase(..., which="edited"|"source")` retrocompatível:
  `which="source"` lê `source_transcript_path` e devolve `[]`
  quando ausente; CLI `locate-phrase --which` e novo subcomando
  `vf-core script [--which] [--no-times]`.
- `vf-cut` grava `<stem>_edited_script.txt` (roteiro compacto)
  ao lado do transcript editado no export (nunca em dry-run),
  com `edited_script_path` no retorno e `cut_locate_phrase` na
  tabela do README.
- `vf-shorts` 1.8.1: `tool_guard` migrado para
  `vf_core.mcp_common.make_tool_guard` preservando
  `error_code`/`message`/`fix_hint`, nova tool
  `shorts_locate_phrase` (+ CLI `locate-phrase`).
- Receitas/docs: `align_scope="all_kept"` em `/decupar`,
  `local_broll_dir` em `docs/CHANNELS.md`, `baixar_assets.bat`
  só pausa em chamada interativa (`%~1` vazio) e versões
  sincronizadas (`vf-core` 1.10.1, `vf-cut` 4.4.1,
  `vf-captions` 1.11.0, `vf-broll` 1.11.1, `vf-audio` 1.11.1,
  `vf-shorts` 1.8.1, `vf-motion` 1.10.0); plano v2.12.0 removido;
  releases mantêm as 3 últimas (v2.11.0–v2.12.1).

## Validação

Gate global dos 7 pacotes verde (com melt real): ruff limpo em
todos (**incluindo `tools/*.py`**), `0 failed`
(vf-core 187, vf-cut 662, vf-captions 94, vf-broll 94,
vf-audio 85, vf-shorts 41, vf-motion 78) e todos os `health`
com `"ok": true`; `build_scene_map` real executando com cv2
do extra `vision`.
