# vf-studio v2.3.0 — Fim dos hangs, sincronia física de legendas, pools isolados e defeitos do XML v2.2.0 corrigidos — 2026-12-11

Release de consolidação: implementa integralmente o
`PLAN-vf-studio-v2.3.md` (7 fases) sobre a v2.2.0, eliminando os
travamentos do `motion_apply`, impedindo legendas alongadas após o
fim da fala, corrigindo os defeitos reais do XML v2.2.0 (ducking flat
com salto para 0 dB, crop duplo, clipe 3,8 s, downloads na raiz,
`_final_final`, perspective sem criador), evoluindo o QA visual,
isolando caches em pools e endurecendo o `vf-cut` — sem nenhum
`.mp4` automático nos fluxos normais.

## Fase 1 — `vf-core` 1.3.0

- `qa_sheet.py`: timeout adaptativo (`max(120, 20·count + total·0.05)`,
  `per_frame >= 25 s`), amostras dirigidas via `job_state_path`
  (B-roll/motion/perspective/`camera_fx`) com fallback uniforme,
  células `"MM:SS.d | {label}"` e proporção preservada (9:16).
  CLI: `--job-state` e `--timeout 0` adaptativo.
- `envelope.py`: faixas lógicas determinísticas por `z_hint`
  (1–14 → `V2` B-roll, 15–25 → `V3` graphics/perspective/web_scroll/
  sign, ≥26 → `V4` presenter; `V4` só existe havendo item ≥26),
  sem misturar bandas nem compartilhar buckets entre elas.
- `validator.py`: `zero_mp4` isenta `audio_pool/` e `cache/`
  (além de `broll_pool/` e assets), reporta `video_track_roles` e
  usa `broll_catalog.json`/`audio_catalog.json` como fallback de
  `creator`/`license`.
- `probe_webm_has_alpha()` (tag `alpha_mode=1` + decode `libvpx` em
  RGBA) reexportado; `JobState.cut_aligned_words_path` opcional.

## Fase 2 — `vf-motion` 1.3.0

- Fim do hang de ~20 min: preflight de matte sem download implícito
  (`matte_model_not_cached` instantâneo; download só com
  `allow_matte_download=True`), inferência `rembg` em **subprocesso
  isolado matável** (kill da árvore no timeout, nunca thread presa),
  sessão com `init_timeout_sec`.
- Saúde coerente: `matte_ok == matte_health["ok"]` sempre, com
  `matte_installed` separado.
- Gráficos WebM a `min(fps, 30)`, `TaskProgress` com throttle,
  `has_alpha` real via `probe_webm_has_alpha` gravado no manifesto.
- Persistência à prova de interrupção: `progress.json` por item,
  `meta["warnings"]` no manifesto e `motion_apply_result.json`
  atômico (+ `result_json_path`).
- `perspective_25d` herda `creator`/`license`/`provider` do
  `broll_catalog.json` por path resolvido quando vem sem criador.

## Fase 3 — `vf-captions` 1.4.0

- Clamp acústico RMS 10 ms (`_clamp_words_to_speech_end`): palavra
  final (e qualquer palavra >0,9 s) em silêncio contínuo ≥120 ms
  recua para o último bin ativo + 0,05 s; áudio mudo preserva tempos.
- Teto de duração da palavra final esticada quando seguida de
  silêncio ≥0,25 s; tokens hifenizados do ASR mesclados
  (`e` + `-mail` → `e-mail`).
- `tail_linger_sec` transparente: honrado até 0,25 s limitado só
  pelo gap; redução gera warning `tail_linger_clamped` +
  `tail_linger_note` com motivo exato.
- Smart: momentos não começam mais em continuação de frase
  (conector após frase sem pontuação terminal recua/avança), hook
  cobre o trecho forte de 4–23 s, `exclude_terms` filtra
  interjeições lixo (default seguro; `[]` desativa).
- Reuso explícito: `JobState.cut_aligned_words_path` lido pelo
  pipeline e `reuse_reason` distingue
  `cut_cache_only_covers_trimmed_clips` do reuso total.

## Fase 4 — `vf-broll` 1.4.0

- Downloads sempre em `broll_pool/` (zero mídia solta na raiz);
  `broll_cleanup_unused` remove não referenciados (fail-closed sem
  manifesto) — 6ª tool MCP.
- NASA bloqueado para queries sem termos espaciais
  (`_SPACE_QUERY_TERMS`); allowlist explícita `providers=["nasa"]`
  vence o bloqueio. Vídeos < 960 px rejeitados; imagens ≥1280 px
  priorizadas.
- Fim do crop duplo: `_prepare_video_clip` normaliza para o canvas
  exato (cover aplicado no `.mkv`) e os clips não recebem
  `avfilter.crop`; fim do clipe curto: duração exata do slot via
  `-stream_loop` + `-t` de saída (3,8 s → 4,0 s).
- Warning `broll_duplicate_source` para `candidate_id`/`source_url`
  repetidos em mais de 1 slot.

## Fase 5 — `vf-audio` 1.4.0 + `vf-cut` (4.4.1 preservado)

- Ducking corrigido: cama normalizada no alvo do diálogo e ganhos
  **absolutos** nos keyframes (`duck_gain_db <= db <= base_gain_db`
  em todos os loops; nunca 0 dB com base negativa) + warning
  `music_ducking_no_speech_intervals`.
- `audio_pool/` para downloads, `audio_search_no_results` em
  `warnings` quando a busca zera, sinônimos `whoosh↔swoosh↔swish` e
  descarte de títulos de clima (`wind/snow/rain/storm/sonification`)
  para SFX de transição; `audio_cleanup_unused` (6ª tool).
- `vf-cut`: export usa `canonical_final_kdenlive_path` (fim do
  `_final_final`), `cut_aligned_words_path` gravado no `JobState`,
  overlap de 1 stopword (`um`) não bloqueia, paralelismo retórico
  ampliado (prefixo 2–6 funcional), guard contra trim que trunca
  frase antes de preposição no meio do sintagma, severidade alta em
  continuidade quebrada com ordinal descartado antes de retomada
  anafórica e glossário sem conectores discursivos.

## Fase 6 — `vf-shorts` 1.3.0

- Detector de facecam PIP nos 4 cantos (`corner_facecam`):
  quadrantes 36%×42% com upscale 1,5× + CLAHE, na ordem
  `haar_face → corner_facecam → haar_upperbody → motion_centroid →
  centered_fallback`, **por segmento** da BaseTimeline — vídeos
  híbridos (tela cheia + câmera no canto) não zeram mais
  `face_points`.
- `segment_tracking` no resultado (método/pontos/`cx_median` por
  segmento); `speaker_cx_median` reflete os pontos detectados.
- QA por Short: `generate_qa_sheet=True` gera
  `qa_contact_sheet.png` vertical 9:16 via `vf-core` (amostras
  dirigidas 20/50/80%); sem melt, warning `qa_sheet_failed:` sem
  abortar a criação.

## Fase 7 — Consolidação

- Receitas `/teste-completo`, `/youtube` e `/shorts` para o fluxo
  v2.3.0 (pools, limpezas pós-apply, preflight de matte,
  `motion_apply_result.json`, `qa-sheet --job-state --timeout 0`,
  `generate_qa_sheet` nos Shorts e nota sobre `sample_only`).
- Guardas estendidas em `vf-core/tests/test_studio_setup.py`
  (termos v2.3.0 na receita-mãe) e versões sincronizadas:
  `vf-core` 1.3.0, `vf-cut` 4.4.1, `vf-captions` 1.4.0,
  `vf-broll` 1.4.0, `vf-audio` 1.4.0, `vf-shorts` 1.3.0,
  `vf-motion` 1.3.0. Bats raiz em `vf-studio v2.3.0`.
- Removido `PLAN-vf-studio-v2.2.md` (histórico).

## Validação

Gate global dos 7 pacotes verde (com melt real): ruff limpo em
todos, `0 failed` (vf-core 94+1 skipped, vf-cut 641, vf-captions
67+1 skipped, vf-broll 54, vf-audio 46, vf-shorts 28, vf-motion 38)
e todos os `health` com `"ok": true` — incluindo
`matte_ok == matte_health.ok` no `vf-motion`.
