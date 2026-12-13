# vf-studio v3.3.0 — Shorts sem letterbox, DarkChannel 100% contíguo, layout `_dados/` unificado e cache completo — 2026-12-13

Release consolidada sobre a v3.1.0, implementando o
`PLAN-vf-studio-v3.3.0.md` (7 fases) e corrigindo todos os
defeitos P0/P1/P2 comprovados nas 4 sessões reais
(`/teste-completo`, `/dark-channel`, `/short-split-broll`,
`/short-viral`): letterbox no `full_face`, tela preta final
do DarkChannel, cópias de `job_state` na raiz, naming errado
em Shorts, `scene_map`/`text_corrections` não propagados,
pool de mídia por projeto, `motion_status` congelado,
legendas smart abaixo da densidade do perfil, mídia de IA
sem filtro estrutural e defaults divergentes do `vf-cut`.

## Fase 1 — `vf-core` 1.16.0 (fundação)

- `resolve_or_copy_job_state`/`resolve_target_kdenlive_path`
  centrais (fim da cópia para a raiz e da colisão
  `_job_state_1.json`); clone com paths absolutos,
  auto-seleção de base e herança de `scene_map` +
  `text_corrections`; pool global `~/.vf-studio/pool/`.
- `camera_fx` **composto** sobre o transform base cover
  (sem sobrescrever nem letterboxar) e filtrado sob janelas
  V2; gate DarkChannel bloqueante (`ok=False`); detector exato
  de letterbox/duplo-crop em Shorts; QA multi-frame (≥6);
  `vf-core melt-path` e `scene-map` com reuso do `_vf_cache/`.

## Fase 2 — `vf-cut` 5.1.0 (contratos)

- Defaults unificados (`tight`), `project_dir=output`, stem
  limpo sem `_kdenlive_` duplicado; base publicada com
  `aligned_words.json`/`scene_map.json`/`base_meta.json`.
- `replace` preserva alucinações automáticas; aviso prévio
  `may_trigger_destructive_drop`; probe local por palavra no
  verify para restarts inaudíveis; stopwords PT fora do
  glossário sugerido.

## Fase 3 — `vf-shorts` 1.14.0 (enquadramento definitivo)

- `full_face` cover-fill `qtblend` sem `avfilter.crop`,
  provado por pixel real no melt (zero barras pretas,
  apresentador centrado, inclusive com `camera_fx`); PiP de
  canto com zoom 1.45× e warning; `kdenlive_path` gravado no
  job; rotação proporcional de `bottom_media_paths` sem
  re-encodar duplicados; QA sheet multi-frame pós-legenda.

## Fase 4 — `vf-broll` 1.16.0 (DarkChannel + busca)

- `full_cover` contíguo gap 0 (sem o recorte de 0,10 s),
  `.mkv` com margem de +0,12 s e gate DarkChannel verde sem
  cirurgia manual; filtro estrutural `allow_ai_generated`
  na busca, dedup `exclude_candidate_ids` com
  `queries_matched` no catálogo, pool global de downloads,
  queries visuais EN limpas e `_dados/` completo (review,
  naming de Short, cleanup).

## Fase 5 — `vf-audio` 1.17.0 + `vf-motion` 1.14.0

- Naming/`_dados/` unificados nos dois (job copy central,
  `short_XX.kdenlive` preservado, reviews em
  `_dados/revisao/` com links válidos); pool global de
  áudio; `motion_status` ao vivo (`ok=True` rodando,
  `items_status` por item do batch, `elapsed_sec` crescente).

## Fase 6 — `vf-captions` 1.16.0 (densidade alvo)

- `smart_captions_per_min` como alvo real com relaxamento
  de gap e fill determinístico (~3 momentos/45 s no
  `dark_channel`); `min_gap_sec` exposto em MCP/CLI;
  paridade `suggest`↔`generate` (mesmas janelas de
  ocupação); herança de `text_corrections` do job.

## Fase 7 — Consolidação v3.3.0

- 14 receitas alinhadas (`short_viral` cutaway tela cheia
  com B-roll antes de Motion e QA pós-legenda; herança de
  `short_XX.kdenlive`; clone-base-job sem flags; pool e
  `melt-path` documentados).
- Repomix dividido em 3: completo, `src-core-cut` e
  `src-media` (100% de `src/` verificado nos splits);
  releases mantêm as 3 últimas (v3.0.0–v3.3.0).

## Validação

Gate global dos 7 pacotes verde (com melt real): ruff limpo
em todos (**incluindo `tools/*.py`**), `0 failed`
(vf-core 232, vf-cut 633, vf-captions 112, vf-broll 110,
vf-audio 95, vf-shorts 53, vf-motion 91 = 1326 testes) e
todos os `health` com `"ok": true`.
