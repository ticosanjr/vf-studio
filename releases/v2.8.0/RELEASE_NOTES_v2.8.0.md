# vf-studio v2.8.0 — 100% Kdenlive com acabamento de canal: micro-clipes zerados, guias nativos, ChannelProfile, B-roll na palavra-chave e anticolisão legenda↔motion — 2026-12-11

Release editorial sobre a v2.7.0, implementando o
`PLAN-vf-studio-v2.8.0.md` (6 fases): fluxo 100% Kdenlive com
acabamento de canal — zero micro-clipes órfãos na `V1`, guias
nativos do Kdenlive, `ChannelProfile` por canal,
`YOUTUBE_UPLOAD.md`, pacing variável de B-roll com créditos
garantidos, áudio com `voice_polish`/playlist/`tight_adaptive`,
motion com snap/polish/zonas e anticolisão bidirecional entre
legendas e gráficos.

## Fase 1 — `vf-core` 1.6.0

- Fim dos micro-clipes: fatias `< 12` frames (mínimo de 0,20 s)
  ao redor de `camera_fx` são absorvidas pelas bordas do clipe
  `V1` — zero órfãos de 1–11 frames.
- Guias nativos em `kdenlive:sequenceproperties.guides`
  (JSON ordenado/deduplicado), gerados dos manifestos
  (capítulos, B-rolls, motion, camera_fx; cap 80 priorizando
  capítulos e motion) e aceitos pelo validate/melt.
- `fade_to_black` auditado: alpha atinge exatamente 0 no último
  frame do filtro — provado com render real no `melt.exe`.
- `ChannelProfile` (`bernardes_ai`, `canal_principal`, `default`)
  com precedência `profile_path` → `channel_profile.json` local →
  `channels/<name>.json` → builtin, espelhados nos JSONs da raiz.
- `YOUTUBE_UPLOAD.md` (capítulos `MM:SS` + créditos + resumo
  técnico) via `vf-core youtube-pack`, linkado no dashboard;
  CLI `profiles`.

## Fase 2 — `vf-broll` 1.7.0

- Pacing variável determinístico de 2.5–5.5 s pelo arco da
  `anchor_word` (modo fixo legado preservado com
  `variable_pacing=False`).
- Zero fade duplo em `slide_in_*`: `fade_in_sec` forçado a 0
  (só a rampa `qtblend` + fade de saída), `screen_zone=
  "fullscreen"` nos entries.
- `broll_apply_review` (8ª tool + CLI `apply-review`): reaplica
  `review_overrides.json` a partir do manifesto persistido,
  recompila, valida (atualiza `CREDITS.md`) e regenera o
  dashboard em 1 passo.

## Fase 3 — `vf-audio` 1.7.0

- `voice_polish` (`off`/`clean`/`broadcast`) na A1 antes do
  loudnorm −16 LUFS, com true-peak preservado.
- SFX com silêncio inicial aparado e pico alinhado ao corte
  (`align_peak`, clamp de 0,60 s, telemetria no meta).
- Música com duração mínima preferida de 60 s
  (`music_short_track_fallback`), playlist multi-trilha
  `music_tracks` com crossfade e ducking `tight_adaptive`
  (merge 0,22 s + respiros de +4,5 dB nos breath points) —
  retrocompatível com `standard`/`merge_pause_sec=0.40`.

## Fase 4 — `vf-motion` 1.6.0

- `camera_fx` com snap de bordas aos cortes reais da `V1`
  (≤ 0,25 s) quando a `BaseTimeline` é fornecida.
- `perspective_25d` polido: PNG emoldurado (cantos arredondados,
  moldura na cor do tema, sombra suave) + rampa `qtblend`
  0→1→0, com `frei0r.c0rners` preservado e editável.
- `screen_zone` resolvida por template/placement e gravada nos
  assets; overlays de base sobre legendas ativas renderizam com
  `--vf-bottom-safe: 210px` (`caption_collisions_avoided`).

## Fase 5 — `vf-captions` 1.7.0

- Anticolisão reversa: chunks sobrepostos a gráficos
  `screen_zone="bottom"` sobem para `{\an8}`
  (`collision_shifts` no resultado e no plano), sem tocar no
  modo padrão.
- Atalho `channel_profile` no `captions_generate`/CLI:
  preenche tema/preset do perfil só quando ausentes
  (explícitos sempre vencem). Isolamento AST mantido.

## Fase 6 — Consolidação v2.8.0

- Receitas 100% Kdenlive-first: `channel_profile`,
  `voice_polish`, `tight_adaptive`, `music_tracks`, pacing
  variável, `broll_apply_review`, guias e `youtube-pack`;
  cleanup só no fim e `>= 5` animações HTML no `/teste-completo`.
- Versões sincronizadas: `vf-core` 1.6.0, `vf-cut` 4.4.1,
  `vf-captions` 1.7.0, `vf-broll` 1.7.0, `vf-audio` 1.7.0,
  `vf-shorts` 1.4.0, `vf-motion` 1.6.0 (bats, docs, tabela do
  README raiz e guardas; `vf-cut` intocado).

## Validação

Gate global dos 7 pacotes verde (com melt real): ruff limpo em
todos (**incluindo `tools/*.py`**), `0 failed`
(vf-core 138+1 skipped, vf-cut 644, vf-captions 82+1 skipped,
vf-broll 68, vf-audio 61, vf-shorts 32, vf-motion 57) e todos os
`health` com `"ok": true` — incluindo a prova real de
`fade_to_black` e zero micro-clipes `< 12` frames na `V1`.
