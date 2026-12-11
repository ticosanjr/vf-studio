# vf-studio v2.7.0 — Otimização sem funcionalidades novas: thread-safety, paralelismo limitado e fim dos gargalos N+1 — 2026-12-11

Release de otimização pura (zero funcionalidades novas, `vf-cut/*`
congelado, versões dos pacotes inalteradas) sobre a v2.6.0,
implementando o `PLAN-vf-studio-v2.7.0.md` em 5 fases: elimina
condições de corrida e vazamento de handles no Windows, acelera
lotes com paralelismo limitado e determinístico, remove I/O/spawns
N+1 e deduplica helpers via `vf_core.fold_text`.

## Fase 1 — `vf-core` + `tools/vf_studio_setup.py`

- `SearchCache` thread-safe (`Lock` em load/get/set, snapshot
  invalidado por `(mtime_ns, size)` e reset ao apagar o arquivo).
- `clean_project_cache` fail-closed com manifesto corrompido
  (`invalid_manifest_json`, pools preservados).
- `progress.py`/`env.py` delegando à escrita atômica com UUID;
  `normalize_loudness_2pass` com temporários UUID registrados
  antes dos spawns e removidos no `finally`; leitor WAV tolerante
  a 0 frames.
- `melt.py` com **1 único `ET.parse`** (fps do mesmo `root`,
  `parsed_root` no validate) e `_run_melt` com `stderr` em arquivo.
- `qa_sheet` com `cancel_event` propagado aos extratores de frame.
- `fold_text` central em `vf_core` (reexportado) e índice de fontes
  via `os.scandir` cacheado (`@lru_cache`).
- `tools/vf_studio_setup.py` 100% stdlib: escrita atômica com UUID
  preservando BOM UTF-8 existente.

## Fase 2 — `vf-motion`: paralelismo seguro + SVG blindado

- Pré-render paralelo dos HTML independentes com
  `max_workers=2`, `cancel_event`, snapshot protegido por lock e
  consolidação na ordem original (`assets`/`items_status`/
  warnings); erro faz fail-closed com snapshot `failed` antes de
  propagar.
- Handles de `stderr`/perfis Chromium fechados e removidos em
  `finally` (sucesso, timeout e exceção).
- `_number()` rejeita `NaN`/`inf`; fatias negativas do donut são
  clampadas — zero `"nan"`/`"inf"` no HTML/SVG.
- `camera_fx` usando `vf_core.fold_text` (alias `_fold` mantido).

## Fase 3 — `vf-captions`: reuso O(1), ASS monotônico, DRY

- Índice pré-construído por tupla de tokens normalizados para o
  reuso de `aligned_words.json` (lookup O(1) antes do
  `SequenceMatcher`, desempate pela ocorrência mais próxima).
- Eventos ASS quantizados em centissegundos com monotonicidade
  estrita (`start_cs >= prev_end_cs`, `end_cs >= start_cs + 1`)
  no modo palavra ativa e no karaoke.
- Extração de áudio editado apenas até
  `max(chunk.end_sec) + 0.5` quando não há
  `dialogue_a1_norm.wav`.
- `smart_selector._fold_token` delegando para `vf_core.fold_text`.

## Fase 4 — `vf-broll` + `vf-audio`: fim dos N+1

- `broll_search_batch` deduplica queries idênticas, executa as
  únicas com `max_workers=2` e grava `broll_catalog.json` **1 vez**
  (ordem do lote preservada, duplicadas incluídas).
- Probes de mídia memoizados por caminho durante o apply do broll.
- `measure_dialogue_gain_db` extrai segmentos em lote (atrim+concat,
  grupos de até 16): de N spawns para 1–2, mesma medição.
- Preparo de SFX deduplicado por
  `(caminho normalizado, max_duration)` e paralelizado
  (`max_workers=3`, `cancel_event`, ordem determinística).

## Fase 5 — `vf-shorts` + sincronização final

- Cascades Haar cacheadas (`lru_cache`, XML ausente cacheia `None`
  sem exceção) e fallback FFmpeg em **1 spawn por segmento**
  (rawvideo fatiado por `w*h*3`).
- `_fold_token`/dangling do hook_selector via `vf_core.fold_text`.
- Auditoria de paridade de versões README/bats × `pyproject.toml`
  nos 7 pacotes (já sincronizada, nenhuma divergência encontrada).
- Removido `PLAN-vf-studio-v2.6.0.md` (histórico).

## Validação

Gate global dos 7 pacotes verde (com melt real): ruff limpo em
todos (**incluindo `tools/configure_apis.py` e
`tools/vf_studio_setup.py`**), `0 failed`
(vf-core 133+1 skipped, vf-cut 644, vf-captions 79+1 skipped,
vf-broll 65, vf-audio 56, vf-shorts 32, vf-motion 54) e todos os
`health` com `"ok": true`.
