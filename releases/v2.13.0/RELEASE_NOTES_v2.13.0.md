# vf-studio v2.13.0 — legendas sem piscar, B-roll específico, câmera híbrida e 10 formatos dedicados — 2026-12-12

Release editorial sobre a v2.12.1, implementando o
`PLAN-vf-studio-v2.13.0.md` (6 fases): correção definitiva do
piscar das legendas (contiguidade exata em centissegundos, bridge
inter-chunk ≤0,40 s e zero `\fad` em transições contínuas),
especificidade de busca do B-roll (banimento/expansão de termos
genéricos, corte mínimo de relevância e modos `dense`/`full_cover`),
os 6 movimentos de câmera `V1` com corte seco de 1 frame em modo
híbrido, áudio puro + `hide_v1` no DarkChannel, abertura automática
da pasta de aprovados e 10 perfis/comandos slash dedicados.

## Fase 1 — `vf-core` 1.11.0 + `fetch_assets`

- `ChannelProfile` estendido (densidade smart, câmera, cobertura
  de B-roll, toggles de música/SFX/gráficos e `hide_v1`) com os 6
  novos perfis built-in (`paula_simples`, `paula_full`,
  `dark_channel`, `tech_demo`, `news_rapido`, `aula_limpa`) e
  JSONs-espelho em `channels/` (9 perfis, paridade por teste).
- `JobState.hide_v1`: com ele ativo, o envelope compila a V1 sem
  clips de vídeo (fundo preto sob a V2, A1 intacta).
- `wrap_audio_to_black_mkv`: áudio puro vira `.mkv` preto com
  áudio preservado (nunca `.mp4`, escrita atômica com limpeza).
- `fetch_assets` sem flags cria `approved/{sfx,music,broll}` e
  abre a pasta no Explorer (`--open-folder`/`--no-open`
  controlam; `--status` nunca abre).

## Fase 2 — `vf-captions` 1.12.0 (zero piscar)

- Eventos contíguos em centissegundos dentro do chunk
  (`end[i] == start[i+1]`) e bridge inter-chunk de até 0,40 s
  estendendo o último evento do chunk anterior.
- `\fad` apenas na abertura de bloco isolado após silêncio
  >0,40 s — nunca em transições contínuas (modos `active_word`
  e `karaoke_fill`).
- Densidade smart por minuto/janela e `allow_over_broll`
  herdados do `ChannelProfile`.

## Fase 3 — `vf-motion` 1.11.0 (câmera híbrida)

- 6 curvas exatas em escala 1,00↔`intensity` (default 1,14):
  `zoom_in`, `zoom_out`, `drop_in`, `drop_out`,
  `drop_in_slow_zoom_out`, `slow_zoom_in_drop_out` — drops com
  transição de exatamente 1 frame, sem suavização.
- `suggest_camera_fx(mode="hybrid"|"cadence", allowed_effects)`;
  herança de `camera_fx_enabled`/`_mode`/`_styles` e
  `motion_graphics_enabled` do perfil (`dark_channel` retorna
  zero sugestões e descarta itens desabilitados no apply).
- Tool/CLI `mode` e `allowed_effects` expostos.

## Fase 4 — `vf-broll` 1.12.0 (buscas específicas)

- `_GENERIC_BANNED_QUERIES` + mapa de cenas visuais: nenhuma
  query emitida é termo genérico solto; toda saída tem ≥2
  palavras concretas em inglês.
- `_sanitize_visual_query` expande genéricos de 1 palavra antes
  do HTTP (`broll_generic_query_expanded`) e o corte
  `min_relevance_score=0,18` filtra candidatos online
  irrelevantes (nunca a pasta `approved/`).
- Modos `dense` (2–3 slots de 4–8 s/45 s) e `full_cover`
  (contíguo 0→fim em blocos de 4–8 s) herdados do perfil;
  apply fecha micro-lacunas em `full_cover`/`hide_v1`.

## Fase 5 — `vf-cut` áudio puro + `vf-audio` 1.12.0 + `vf-shorts` 1.9.0

- `vf-cut`: entrada de áudio puro vira canvas `.mkv` cacheado e
  o export grava `hide_v1` (áudio puro ou perfil DarkChannel).
- `vf-audio`: `music_enabled`/`sfx_enabled` do perfil — voz-only
  (Paula Simples/Aula Limpa) normaliza a A1 sem música/SFX nem
  avisos falsos; sugestões filtradas pelo perfil.
- `vf-shorts`: layout `faceless_broll` (V1 vazia, V2 100%
  coberta rodando a cada ~4 s, erro fechado sem mídia) e
  `split_screen` com `bottom_media_paths` rotativos a cada ~5 s.

## Fase 6 — Consolidação v2.13.0 (10 receitas + release)

- 10 receitas/comandos dedicados (`/paula-simples`,
  `/paula-full`, `/dark-channel`, `/tech-demo`, `/news-rapido`,
  `/aula-limpa`, `/short-viral`, `/short-demo`,
  `/short-split-broll`, `/short-dark`) registradas no
  `mcp_registry.json` (14 no total) e instaladas via
  `register_mcps` (`.opencode/commands/` + `MCP_GUIDES/`).
- Versões sincronizadas (`vf-core` 1.11.0, `vf-cut` 4.4.1,
  `vf-captions` 1.12.0, `vf-broll` 1.12.0, `vf-audio` 1.12.0,
  `vf-shorts` 1.9.0, `vf-motion` 1.11.0); plano v2.13.0 removido;
  releases mantêm as 3 últimas (v2.12.0–v2.13.0).

## Validação

Gate global dos 7 pacotes verde (com melt real): ruff limpo em
todos (**incluindo `tools/*.py`**), `0 failed`
(vf-core 192, vf-cut 663, vf-captions 98, vf-broll 97,
vf-audio 86, vf-shorts 43, vf-motion 82) e todos os `health`
com `"ok": true`.
