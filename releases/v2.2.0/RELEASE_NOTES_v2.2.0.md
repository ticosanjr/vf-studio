# vf-studio v2.2.0 — Sincronia cirúrgica, `blur_bg`/`custom_bg`, Drag & Drop, `camera_fx` na V1 e QA visual — 2026-12-11

Release de consolidação: implementa integralmente o
`PLAN-vf-studio-v2.2.md` (7 fases) sobre a v2.1.0, corrigindo na raiz
as falhas reais de produção da auditoria (crop MLT inválido, merges e
leituras incompletas no `vf-cut`, desync de legendas, downloads de
vídeo gigantes no B-roll, SFX com voz falada, Shorts com barras
pretas) e adicionando Camera FX na `V1`, revisão interativa por
Drag & Drop, rotação de estilos de legenda, timeouts/heartbeat em
todas as tarefas longas e QA visual automático — sem nenhum `.mp4`
automático nos fluxos normais.

## Fase 1 — `vf-core` 1.2.0 (base para todas as fases)

- `progress.py`: `TaskProgress` (heartbeat atômico `progress.json`) e
  `compute_task_timeout` proporcional.
- `qa_sheet.py` + `vf-core qa-sheet`: contact sheet visual do projeto
  final (frames via melt, fallback `.mkv`).
- `avfilter.crop` substitui o `crop` MLT inválido (sem `in`/`out`);
  compilação falha fechada com `clip_exceeds_asset_duration`.
- Review `review.html` **interativo**: Drag & Drop troca a mídia
  entre slots no navegador e exporta `review_overrides.json` para
  reaplicação (`overrides_path`); `spoken_context` e timecodes ficam
  fixos por slot.
- Envelope: `source_in` clampado pela duração do asset,
  `strip_final_suffix`, `_apply_v1_camera_fx` (split da `V1` em
  fronteiras FX preservando frames/`source_in`).
- Validador: `.mp4` referenciado (manifesto ou `broll_pool/`,
  `assets/broll/`, `assets/motion/`) não conta como síntese;
  atribuição exigida só para licenças `BY`/`BY-SA`.

## Fase 2 — `vf-cut` (versão 4.4.1 preservada)

- `merge` falha fechado sem `add_*`
  (`merge_mode_requires_add_params` + `fix_hint`).
- Suggested actions resolvem índices de palavra **originais**;
  paralelismo retórico deixou de bloquear `INTERNAL_RESTART`.
- `read_progress.complete` exige 100% dos IDs lidos e
  `next_offset is None` (paginação completa obrigatória).
- Glossário endurecido (cap 20, frequência ≥ 2, sem verbos comuns);
  heartbeat `TaskProgress` em analyze/verify.

## Fase 3 — `vf-captions` 1.3.0

- Sincronia cirúrgica: blanks do Viterbi aparados, última palavra
  clampada em `source_end + 0.04`, sem herdar pad/decupagem;
  `tail_linger` efetivo `min(tail, 0.12)` com warning
  `tail_linger_clamped`.
- Reuso `aligned_words.json` com descoberta em `work/` e
  `reuse_reason` (`ok`, `off`, `cut_aligned_words_not_found`,
  `invalid_cut_cache_json`, `no_overlapping_sentences_in_cut_cache`).
- Smart anti-conector estendido (`...`, `…`, `,`, `:`, `;`) e
  `style_rotation` dos 5 estilos (gancho preserva o preset).
- Animação pop/quique (`\fscx` via `\t(...)`) + `\fad(50,30)` sem
  quebrar o contrato de estilos; CTC com deadline
  (`ctc_align_timeout`) e heartbeat.
- Shorts in-place: job `short_XX` atualiza o próprio
  `short_XX.kdenlive`.

## Fase 4 — `vf-broll` 1.3.0

- Teto rígido de vídeo `<= 40 MB` / `<= 180 s` (HEAD pre-check +
  download em streaming abortável) em todos os provedores.
- `fit_mode` (`auto`/`cover`/`blur_bg`/`custom_bg`): `blur_bg` com
  fundo desfocado escurecido + mídia inteira; `custom_bg` com fundo
  em `V2` atrás do foreground recortado (alfa real em vídeo).
- Todo vídeo é pré-cortado em `assets/broll/<uid>.mkv` (duração exata
  do placement, `source_in_frame=0`, loop quando o fonte é curto).
- `broll_catalog.json` com `candidate_id`; aplicação por
  `candidate_id` herdando créditos; `overrides_path` do Drag & Drop;
  `spoken_context` automático no review.
- Queries conceituais PT→EN (`"corrida de ia"` → `"artificial
  intelligence chip technology"`) com blocklist e cobertura da última
  janela (`ceil`).

## Fase 5 — `vf-audio` 1.3.0 + `vf-shorts` 1.2.0

- `vf-audio`: blocklist anti-voz em SFX (`_SFX_SPEECH_BLOCKLIST`:
  Lingua Libre, `ll-q`, pronúncias, voz falada) nos provedores;
  `audio_catalog.json` + apply por `candidate_id`
  (`audio_candidate_not_found`); SFX distribuídos uniformemente por
  buckets em toda a timeline com queries de alto acerto; timeouts
  proporcionais e heartbeat no diálogo normalizado.
- `vf-shorts`: tracker multi-estágio offline (CLAHE 960 px →
  `alt2`/`default`/`profile` espelhado → `upperbody` →
  `motion_centroid` na faixa superior de 65 % →
  `centered_fallback` com warning `face_tracking_fallback_centered`);
  `speaker_x_hint` força `manual_hint`; retries com
  `tracking_method`/`speaker_cx_median`/`warnings` no resultado.
- Split-screen sem barras: topo e metade inferior com
  `avfilter.crop` cobrindo 100% (rect cover do frame completo);
  `bottom_fit_mode="blur_bg"` compõe proxy desfocado exato.

## Fase 6 — `vf-motion` 1.2.0

- Anti-hang: Playwright com `timeout_sec` proporcional,
  `set_default_timeout(15000)`, deadline por frame,
  `TaskProgress` e kill de árvore de processo
  (`motion_render_timeout`); `rembg` em 640 px@≤30 fps com máscara
  bilinear + feather no tamanho original, sessão em thread com
  `init_timeout_sec=45` e deadline total (`matte_timeout`).
- `matte_health_check(smoke_test)` no `motion_health`
  (`smoke_matte`), sem baixar pesos; cache
  `~/.u2net/u2net_human_seg.onnx`/`U2NET_HOME`.
- Novo motor `camera_fx.py`: `suggest_camera_fx` (desvia de B-roll
  aprovado; gancho/pergunta/métrica → `punch_in`, virada →
  `zoom_in`, fechamento → `zoom_out`, fala contínua → `drift_pan`) e
  `build_camera_fx_keyframes` (`zoom_in`, `zoom_out`, `punch_in`,
  `punch_out`, `drift_pan`). 7ª tool MCP `motion_suggest_camera_fx`
  + CLI `suggest-camera-fx`.
- `perspective_25d` com `blur_bg` automático quando o aspect ratio
  diverge do canvas; `text_behind` com
  `fallback_on_matte_error=True` mantém só o letreiro (warning).

## Fase 7 — Consolidação

- Receitas `/teste-completo`, `/youtube` e `/shorts` alinhadas às
  assinaturas reais: merge/paginação do `vf-cut`, `style_rotation`,
  `candidate_id` e campos por item (fades/ganhos só dentro dos
  itens), `camera_fx`, `bottom_fit_mode`, validação via
  `uv run --project <raiz>/vf-core vf-core validate-project` +
  `qa-sheet`.
- Guarda contratual estendida em `vf-core/tests/test_studio_setup.py`
  (6 MCPs, variedade total, ausência de argumentos por item no nível
  superior).
- Removidos os 5 planos históricos (`PLAN-2b-vf-captions`,
  `PLAN-vf-audio-v1.5`, `PLAN-vf-captions-v1.1-vf-broll`,
  `PLAN-vf-studio-v2`, `PLAN-vf-studio-v2.1`).
- Versões sincronizadas: `vf-core` 1.2.0, `vf-cut` 4.4.1,
  `vf-captions` 1.3.0, `vf-broll` 1.3.0, `vf-audio` 1.3.0,
  `vf-shorts` 1.2.0, `vf-motion` 1.2.0. Bats raiz em `vf-studio v2.2.0`.

## Validação

Gate global dos 7 pacotes verde (com melt real): ruff limpo em
todos, `0 failed` (vf-core 87+1 skipped, vf-cut 635, vf-captions
58+1 skipped, vf-broll 49, vf-audio 42, vf-shorts 25, vf-motion 33)
e todos os `health` com `"ok": true`.
