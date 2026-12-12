# vf-studio v2.14.0 — motion sem travamento, cleanup seguro, aligner tolerante e legendas transparentes — 2026-12-12

Release editorial sobre a v2.13.0, implementando o
`PLAN-vf-studio-v2.14.0.md` (5 fases): fim do travamento percebido
no `motion_apply` (Chromium persistente por lote com progresso por
item + ETA e modo background), proteção de Shorts/jobs derivados
no cleanup de mídia, `align_scope="all_kept"` tolerante a clipes
tokenless, cache de `verify_audio` por assinatura, filtro AI no
apply de B-roll, correção do 404 do Coverr e do pumping de
ducking, diff explicado e veto de frase incompleta nas legendas
`smart`, penalidade de CTA/adjacência nos hooks de Shorts e
receitas operacionais atualizadas.

## Fase 1 — `vf-motion` 1.12.0 (fim do travamento no `motion_apply`)

- Lote renderiza em **um único Chromium headless** persistente
  (página nova por gráfico, VP9a `-row-mt 1 -cpu-used 4` com alfa
  real fail-closed); cache hits nunca abrem o browser.
- `motion_apply_result.json` incremental por item (`job_id`,
  `items_completed`, `current_item`, `elapsed_sec`, `eta_sec`).
- Modo `background=True` com registry em processo (fallback em
  disco) + tools `motion_status`/`motion_cancel` (MCP e CLI).
- `MotionPlacement.duration_sec` deriva `end_sec` automaticamente
  com erro explícito de limites.

## Fase 2 — `vf-core` 1.12.0 + `vf-broll` 1.13.0 + `vf-audio` 1.13.0

- `collect_referenced_media_paths()` recursivo: cleanup nunca
  apaga mídia referenciada por Shorts/jobs derivados
  (`short_*`, `stages/`…), normalizando barras Windows/POSIX.
- Guia B-roll truncado em limite de palavra sempre fechando
  aspas; `editorial_checks.cross_stage_duplicate_sources` no
  validator e no `--summary`.
- `vf-broll`: `is_ai_generated_candidate()` também no apply
  (`broll_ai_generated_blocked`; mídia `approved` nunca bloqueada),
  âncoras diversificadas no par vídeo+imagem, stopwords residuais
  fora das queries e `low_relevance` por item no lote.
- `vf-audio`: circuit-breaker do Coverr música (404/410 marca o
  endpoint morto uma única vez) e ducking sem pumping (pausas
  <0,90 s seguem ducked; sem elevação nos últimos 0,40 s).

## Fase 3 — `vf-cut` 4.4.1 (aligner tolerante + verify em cache)

- `align_scope="all_kept"` pula clipes tokenless (`"."`) com
  `skipped_tokenless_clip_ids`, sem abortar os clipes válidos;
  erros reais de modelo/CUDA seguem fail-closed.
- `verify_audio` com cache por `plan_signature`
  (`verify_cached`, `force_verify` invalida; cache corrompido cai
  para verify completo).
- `auto_apply_safe_actions=True` com rollback (nunca introduz
  `destructive_drop_warnings` nem inversão de take) e registro em
  `auto_applied_actions`.
- Gates coerentes: continuidade suprimida para `ABORTED`/
  `RETAKE_CANDIDATE` cobertos ≥70%, sugestão de boundary sempre
  válida, `RiskyCut.severity`, glossário pós-transcrição limpo e
  `text_corrections` compartilhado via `JobState` até o roteiro.

## Fase 4 — `vf-captions` 1.13.0 + `vf-shorts` 1.10.0

- `smart` veta momentos sem pontuação final quando há candidato
  completo na mesma janela (`_ends_complete_sentence`), com
  fallback gracioso para ASR sem pontuação.
- `CaptionGenerateResult` expõe `selection_diff`
  (`collision_v3`/`collision_v2`/`substituted` com substituto),
  `reused_cut_alignments_unit="sentences"` e
  `reused_cut_words_count`.
- `vf-shorts`: `_CTA_PATTERNS` com penalidade −2,5 (`cta_penalty`)
  e `min_separation_sec=15.0` entre hooks em vídeos ≥180 s
  (fallback sem separação só sem candidatos espaçados suficientes).

## Fase 5 — Consolidação v2.14.0 (receitas + wrappers + release)

- Receitas (`teste_completo`, `youtube`, `shorts`, `short_viral`):
  `motion_apply(background=True)` + polling `motion_status`,
  tempos reais (verify em cache, motion ~1–2 min),
  `auto_apply_safe_actions`, `baixar_assets.bat --fetch-matte`
  para `text_behind` sem matte, inspeção visual obrigatória dos
  `qa_contact_sheet.png` e `cross_stage_duplicate_sources == []`.
- Versões sincronizadas nos wrappers (`vf-core` 1.12.0,
  `vf-cut` 4.4.1, `vf-captions` 1.13.0, `vf-broll` 1.13.0,
  `vf-audio` 1.13.0, `vf-shorts` 1.10.0, `vf-motion` 1.12.0);
  nenhum `PLAN-vf-studio-*.md` na raiz; releases mantêm as 3
  últimas (v2.12.1–v2.14.0).

## Validação

Gate global dos 7 pacotes verde (com melt real): ruff limpo em
todos (**incluindo `tools/*.py`**), `0 failed`
(vf-core 196, vf-cut 670, vf-captions 100, vf-broll 100,
vf-audio 88, vf-shorts 45, vf-motion 86) e todos os `health`
com `"ok": true`.
