# vf-studio v2.15.0 — legendas em 3 tamanhos e 3 posições, verify incremental e cascata pós-review — 2026-12-12

Release editorial sobre a v2.14.0, implementando o
`PLAN-vf-studio-v2.15.0.md` (5 fases): 3 tamanhos de legenda
(`pequena` 1.0x, `media` 1.3x, `grande` 1.6x com quebra
proporcional) e 3 posições verticais (`bottom`, `lower_third`,
`center`) com variação por trecho/momento, amostragem de
legendas no `qa_contact_sheet.png`, cortes limpos sem flash
preto entre B-rolls colados, guarda anti-loop curto em
`split_screen`/`faceless_broll`, recálculo em cascata de áudio
e legendas após `broll_apply_review` (sem acoplamento entre
pacotes irmãos) e `verify_audio` incremental por chunk (±3,0 s).

## Fase 1 — `vf-core` 1.13.0 (infraestrutura compartilhada)

- `CaptionSize`/`CaptionPosition` + `caption_size`/
  `caption_position` no `ChannelProfile` (legados `pequena`/
  `bottom`; Paula/tech/aula `media`; news `grande`; dark
  `grande`+`lower_third`), espelhados nos JSONs de `channels/`.
- Emenda limpa na V2: B-rolls colados (gap ≤0,10 s) ou com
  `transition="cut"` não emitem fade preto na junção.
- `qa_sheet` amostra frames com legenda ativa por estilo ASS
  (até 6 amostras, rótulo `caption {style} @…`), sem remover
  amostras obrigatórias de motion.
- `refresh_downstream_stages` + `vf-core refresh-downstream`:
  replay de `audio`/`captions` via CLI dos irmãos a partir de
  `JobState.stale_stages`/`replay_spec`, zero imports cruzados.

## Fase 2 — `vf-captions` 1.14.0 (tamanhos, posições, replay)

- `apply_size_and_position()`: escala fonte/outline e reduz
  `max_chars_per_line`/`max_words_per_line` proporcionalmente;
  `lower_third` (alignment 2, margin 22%) e `center`
  (alignment 5); `pequena`+`bottom` preserva o preset exato.
- `caption_size`/`caption_position` por `CaptionRange`/momento/
  chunk, herança do `channel_profile` (retrato → `lower_third`),
  `size_rotation` em faixas cronológicas e `sizes_used`.
- `replay_spec` no manifesto + `vf-captions replay`
  (fail-closed sem spec) recalculando anticolisão pós-review.

## Fase 3 — `vf-broll` 1.14.0 + `vf-audio` 1.14.0 + `vf-shorts` 1.11.0

- `vf-broll`: `transition` (`auto`/`fade`/`cut`) no placement e
  no manifesto; `broll_apply_review` marca estágios stale e
  recalcula áudio/legendas em cascata (`refresh_downstream`).
- `vf-audio`: `replay_spec` no manifesto + `vf-audio replay`
  realinhando SFX aos anchors atuais de B-roll/motion (mesmos
  arquivos, mesma música/polimento).
- `vf-shorts`: guarda anti-loop de bottom em vídeo
  (`short_bottom_media_excessive_loop`, trava opcional
  `max_loop_repeats`) e defaults de legenda por layout
  (`media` no `screen_speaker_split`, `grande` nos demais,
  sempre `lower_third`).

## Fase 4 — `vf-cut` 4.4.1 (`verify_audio` incremental)

- Cache `verify_chunks_cache.json` por hash de PCM do chunk +
  `asr_key`: chunks fora das janelas alteradas (±3,0 s) são
  reutilizados com rebase exato de timestamps, sem montar o
  modelo quando nada muda; `force_verify`, troca de
  modelo/hotwords ou cache corrompido retranscrevem tudo.
- `VerifySummary` expõe `incremental_chunks_reused`/
  `incremental_chunks_transcribed`; detectores rodam sobre o
  stream completo recombinado (paridade editorial).

## Fase 5 — Consolidação v2.15.0 (receitas + wrappers + release)

- `teste_completo` exercita os 3 tamanhos (longo com
  `size_rotation`; Shorts `pequena`/`media`/`grande` em
  `lower_third`, `short_02` com múltiplos B-rolls distintos) e
  valida legibilidade nas contact sheets; as 10 receitas de
  canal/Shorts alinhadas aos defaults `3a`/`4a`.
- Versões sincronizadas (`vf-core` 1.13.0, `vf-cut` 4.4.1,
  `vf-captions` 1.14.0, `vf-broll` 1.14.0, `vf-audio` 1.14.0,
  `vf-shorts` 1.11.0, `vf-motion` 1.12.0); nenhum
  `PLAN-vf-studio-*.md` na raiz; releases mantêm as 3 últimas
  (v2.13.0–v2.15.0).

## Validação

Gate global dos 7 pacotes verde (com melt real): ruff limpo em
todos (**incluindo `tools/*.py`**), `0 failed`
(vf-core 199, vf-cut 671, vf-captions 106, vf-broll 101,
vf-audio 89, vf-shorts 46, vf-motion 86) e todos os `health`
com `"ok": true`.
