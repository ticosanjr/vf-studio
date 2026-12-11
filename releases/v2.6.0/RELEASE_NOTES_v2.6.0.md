# vf-studio v2.6.0 — Produção sem travamentos: motion isolado, legendas com clamp acústico, B-roll na palavra-chave, SFX sutis e correções em shorts/cut — 2026-12-11

Release de fechamento de produção sobre a v2.5.0, implementando o
`PLAN-vf-studio-v2.6.0.md` (7 fases): elimina definitivamente os
travamentos do `motion_apply` (subprocesso isolado com watchdog),
as legendas presas após o fim da fala (clamp acústico incondicional),
alinha B-rolls à palavra-chave com créditos propagados, restringe
os SFX aos clássicos sutis ancorados na tela, corrige `vf-shorts`
e o `vf-cut` cirurgicamente, e exige `>= 5` animações HTML no
`/teste-completo`.

## Fase 1 — `vf-core` 1.5.0

- Fix de arredondamento: clipes de áudio/vídeo com estouro de
  `<= 2` frames são clampados no envelope; estouro real continua
  falhando, agora com mensagem rica
  (`asset_id=… path=… source_in=… duration=… asset_duration=…`).
- Atribuição honesta: `license` vazia/`unknown` marca
  `attributions_complete=False` (isenções local/generated mantidas).
- `TaskProgress` grava também `progress_{stage}.json` por etapa
  (o `progress.json` default é preservado).
- `ReviewItem`/`review.html`: `candidate_id`, `anchor_word`
  destacada em `<mark class="anchor-word">` + timecode,
  `covered_text` marcado, seletor de alternativas que troca o
  preview do card e exporta `candidate_id`/`local_path` no
  `review_overrides.json` — 100% offline, sempre escapado.

## Fase 2 — `vf-motion` 1.5.0 (anti-hang definitivo)

- Cada gráfico HTML roda em subprocesso isolado matável
  (`python -m vf_motion.renderer --worker`) com `stderr` em
  arquivo (zero deadlock de pipe), perfil Chromium temporário
  (via `launch_persistent_context`) limpo no `finally` e
  `kill_process_tree` em timeout — zero Chromium/FFmpeg órfão.
- `motion_apply_result.json` incremental (`running` → por item →
  `failed`/`completed`), `status`/`items_status` no resultado e
  `has_alpha` real no `motion_render_graphic` e nos assets.
- `text_behind` renderiza o letreiro antes do matte; sem o `.onnx`
  cacheado e com fallback, o letreiro entra em `V3` com warning
  `matte_model_not_cached_sign_only_fallback`.

## Fase 3 — `vf-captions` 1.6.0 (fim da legenda travada)

- Clamp acústico RMS 10 ms **incondicional** sobre o áudio editado
  real (`dialogue_a1_norm.wav` ou trilha recomposta da
  `BaseTimeline`): última palavra de todo chunk recua para o fim
  da fala ativa + `min(tail_linger, 0.14)`; áudio uniforme não
  encolhe nada.
- Teto físico por palavra no chunker
  (`max(0.45, min(1.35, len*0.11 + 0.25))` s) e trava no
  `ass_writer` (`end <= last_word.end + 0.14`).
- Reuso de `aligned_words.json` por sequência textual normalizada
  (run exato ou fuzzy `>= 0.85`, com shift para o relógio da
  sentença) quando a sobreposição temporal exata falha.

## Fase 4 — `vf-broll` 1.6.0 (sincronia com a palavra-chave)

- Slots alinhados à `anchor_word` com pré-roll de 0,5–1,0 s
  (`pre_roll_sec`), `covered_text`, queries em inglês de
  2–4 palavras sempre.
- `candidate_id` puro no apply (sem `asset_id`/`local_path`),
  créditos do catálogo propagados ao `.mkv` (zero `unknown`),
  `alternatives` por query/kind no `review.html`, troca de mídia
  via `overrides_path` e aviso de upscale só abaixo de 1200 px.
- `broll_search_batch` (7ª tool + CLI `search-batch`) com 1 único
  cliente/catálogo; Pixabay imagem prefere `fullHDURL`/`imageURL`.

## Fase 5 — `vf-audio` 1.6.0 (SFX clássicos sutis)

- Taxonomia testada de 11 categorias com ganhos de −20 a −14 dB
  (ambience −28) e queries curtas; `suggest_audio_cues` ancora SFX
  em mudanças reais na tela (B-roll, gráficos/KPI, perspective,
  camera_fx) lendo os manifestos `broll` + `motion`.
- `SfxPlacement` com `category` e aliases `start_sec`→`at_sec` /
  `duration_sec`→`max_duration_sec` (canônicos prevalecem).
- Licença do catálogo preservada (nunca rebaixa `CC-BY` para
  `local_curated`), loop de música com duração útil em frames
  inteiros e fallback automático de query SFX multi-palavra para
  as tags curtas da taxonomia.

## Fase 6 — `vf-shorts` 1.4.0 + `vf-cut` cirúrgico (4.4.1 intacto)

- Shorts: `.mkv` aceito em `bottom_media_path`; face tracking com
  extração FFmpeg por frame de fallback, estágio `skin_region`
  (cluster YCrCb) e diagnóstico por segmento
  (`frames_decoded`, `mean_luma`, `reason`,
  `suggested_speaker_x_hint`); hooks sem fragmentos
  preposicionais nem inícios em continuação.
- Cut: `prefer_trim_tail` sanitizado antes do `ClipTrim`;
  anáfora retórica (`você não vai… você não vai…`, tolerando 1
  auxiliar comum e sem pontuação) não bloqueia mais, retakes
  reais continuam bloqueando; glossário com stoplist ampliada,
  conectores quebrando runs próprios e candidatos também no
  `sample_only=True`. Versão, `AGENTS.md`, bats e `pyproject`
  do `vf-cut` intocados.

## Fase 7 — Consolidação v2.6.0

- Receitas atualizadas: `matte_ok` como pré-requisito,
  `update_mode` replace/merge, teto de 2 passadas de ASR,
  `broll_search_batch` + candidate puro + pré-roll, SFX sutis na
  tela, **>= 5 animações HTML** no `/teste-completo` (≥3 no
  `/youtube`), cleanup só no fim (após os Shorts) e validação com
  `attributions_complete == true`.
- Versões sincronizadas: `vf-core` 1.5.0, `vf-cut` 4.4.1,
  `vf-captions` 1.6.0, `vf-broll` 1.6.0, `vf-audio` 1.6.0,
  `vf-shorts` 1.4.0, `vf-motion` 1.5.0 (bats, docs e guardas).
- Removido `PLAN-vf-studio-v2.5.0.md` (histórico).

## Validação

Gate global dos 7 pacotes verde (com melt real): ruff limpo em
todos (**incluindo `tools/configure_apis.py`**), `0 failed`
(vf-core 128+1 skipped, vf-cut 644, vf-captions 77+1 skipped,
vf-broll 64, vf-audio 54, vf-shorts 31, vf-motion 53) e todos os
`health` com `"ok": true`.
