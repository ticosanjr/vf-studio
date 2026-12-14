# vf-studio v3.4.0 — Legenda nativa do Kdenlive de volta, letreiros face-safe, rotação/pré-voo e trim cirúrgico — 2026-12-14

Release consolidada sobre a v3.3.0, implementando o
`PLAN-vf-studio-v3.4.0.md` (7 fases) e corrigindo os dois
bloqueadores P0 observados no Kdenlive real (legendas que
pararam de aparecer na GUI e letreiros HTML tampando o rosto
do apresentador) e todos os achados P1/P2 da execução
`/teste-completo`.

## Fase 1 — `vf-core` 1.17.0 (fundação)

- Contrato nativo de legendas do Kdenlive 26.08.2: sidecar
  `<projeto>.kdenlive.ass` ao lado do `.kdenlive` (cópia
  atômica), `subtitlesList` com `"file"` relativo e
  `av.filename` absoluto do sidecar; `tidy_project_output`
  preserva o sidecar na raiz e `caption_plan.json` vai para
  `_dados/legendas/`.
- `MediaProbe.rotation/display_width/display_height`
  normalizados (0/90/180/270 via `tags.rotate` ou
  `side_data_list`); QA de Shorts com ponto estável de
  motion, grade full-span e `motion_multiview`; CLI tolerante
  a `BrokenPipeError` (exit 0).

## Fase 2 — `vf-captions` 1.17.0 (estilo Default)

- `render_ass` sempre emite o estilo `Default` (clonado do
  primeiro preset) em `[V4+ Styles]`, headers completos e
  UTF-8 sem BOM — compatível com o `SubtitleModel` do
  Kdenlive 26.08.2.
- Pipeline falha fechado com `ass_sidecar_missing` se o
  sidecar não existir após a compilação do envelope.
- `_merge_hyphen_tokens` junta `word1` + `-word2` só quando
  o char após `-` é letra (`"ex" + "-diretores"` →
  `"ex-diretores"`; `"-16"`/`"-5%"` ficam separados).

## Fase 3 — `vf-motion` 1.15.0 (rosto livre)

- Sistema de dock face-safe nos 16 templates (`.dock-right`
  /`.dock-left` 38vw, topos 36vw, `.dock-bottom` acima das
  legendas via `--vf-bottom-safe`, `.dock-center` só
  explícito), cartões com fundo mínimo
  `rgba(15, 23, 42, 0.94)` e piso de alfa no tema.
- `_resolve_face_safe_dock`: apresentador centralizado
  (ou sem `scene_map`) alterna laterais por índice — nunca
  `center` em auto; rodapés embaixo; tela em `top_right` com
  warning; `text_behind` protegido com
  `text_behind_segment_not_presenter_face`.
- `_webm_cache_digest` inclui o dock resolvido; contadores
  de `motion_status` precisos por união de IDs
  (`_batch_done_ids` + durações por item para o ETA).

## Fase 4 — `vf-broll` 1.17.0 (rotação e janelas)

- Vídeos 90°/270° rejeitados em buscas `landscape` pelas
  dimensões de exibição (`broll_video_rotated_orientation_mismatch`);
  `.mkv` preparados saem com `rotate=0`.
- `anchor_word` estritamente dentro de `[start, end]`
  (janela passada ao `_pick_anchor_word`, fallback no
  próprio `covered_text`); slots deslocam dentro da janela
  de 45 s quando parte dela é gravação de tela, mantendo
  1V+1I sempre que houver trecho de apresentador.
- Bônus de resolução `>=1920px: +0.25` e warning
  `broll_image_below_hd_resolution` para imagem <1600px;
  `cleanup_unused_broll_pool` limpa os dois diretórios de
  pool com `freed_bytes`/`kept_referenced_count`,
  preservando referências de qualquer `.kdenlive`
  (inclusive `short_*`).

## Fase 5 — `vf-shorts` 1.15.0 (pré-voo e split)

- Hooks cientes de `scene_map`: `has_face_ratio`/
  `pip_corner_ratio`/`screen_recording_ratio` em todo
  candidato, penalidade anti-PiP com
  `pip_corner_risk_avoid_full_face_or_split` e
  `screen_speaker_split` para hooks em tela.
- `screen_speaker_split` espelha na V2 só segmentos de
  tela (`screen_frac >= 0.35`); segmentos de apresentador
  full usam `full_face` em tela cheia na V1 — zero
  duplicação da apresentadora.
- Mídia inferior rotacionada é normalizada para
  `<asset>_upright.mkv` (`rotate=0`) com warning
  `short_bottom_media_autorotated`.

## Fase 6 — `vf-cut` 5.2.0 + `vf-audio` 1.18.0

- `verify` sugere `trim_end_before_word_index` +
  `expected_end_before_word` para eco de cauda em clipe
  longo (≥8 palavras, eco <50%), preservando o conteúdo
  único em vez de descartar o clipe.
- `cut_plan(update_mode="replace")` acusa
  `replace_dropped_previous_trims` (inclusive no
  `dry_run`) quando trims do plano anterior desaparecem.
- `vf-audio` avisa `audio_sfx_repeated_same_file` ao
  reutilizar o mesmo arquivo ≥3× e o replay rotaciona
  arquivos por categoria (round-robin sem repetir o mesmo
  som consecutivamente quando há alternativa).

## Fase 7 — Consolidação v3.4.0

- 14 receitas alinhadas (sidecar `.kdenlive.ass` na raiz,
  pré-voo `scene_map` para `text_behind` e hooks, curadoria
  de `_dados/revisao/broll_candidates.html`, inspeção de
  `_dados/relatorios/thumbnails/thumbnails_sheet.png` e
  `_dados/relatorios/YOUTUBE_UPLOAD.md`, QA pós-legenda com
  cobertura total, `channel_profile` desde a decupagem,
  motion ~12–15 s/gráfico e variação de SFX).
- Wrappers `.bat` e docs sincronizados
  (`vf-core 1.17.0`, `vf-cut 5.2.0`, `vf-captions 1.17.0`,
  `vf-broll 1.17.0`, `vf-audio` 1.18.0, `vf-shorts` 1.15.0,
  `vf-motion` 1.15.0).
- Repomix dividido em 3: completo, `src-core-cut` e
  `src-media` (100% de `src/` verificado nos splits);
  releases mantêm as 3 últimas (v3.1.0–v3.4.0).

## Assets

- `vf-studio-v3.4.0-windows.zip` (bundle Windows sem
  `tests/` nem `releases/`)
- 7 wheels + 7 sdists (`vf_core` 1.17.0, `vf_cut` 5.2.0,
  `vf_captions` 1.17.0, `vf_broll` 1.17.0,
  `vf_audio` 1.18.0, `vf_shorts` 1.15.0,
  `vf_motion` 1.15.0)
- 3 Repomix (`repomix-vf-studio-v3.4.0.md`,
  `-src-core-cut.md`, `-src-media.md`)
- `SHA256SUMS-v3.4.0.txt`

## Validação

Gate global dos 7 pacotes verde (com melt real): ruff limpo
em todos (**incluindo `tools/*.py`**), `0 failed`
(vf-core 237, vf-cut 636, vf-captions 116, vf-broll 115,
vf-audio 97, vf-shorts 56, vf-motion 98 = 1355 testes) e
todos os `health` com `"ok": true`.
