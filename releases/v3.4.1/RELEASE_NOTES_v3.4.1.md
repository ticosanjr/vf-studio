# vf-studio v3.4.1 — Auditoria pós-v3.4.0 fechada: anticolisão `_dados/legendas/`, dock↔`screen_zone`, cache hit com catálogo e Repomix split sem compressão — 2026-12-15

Polimento sobre a v3.4.0 implementando o
`PLAN-vf-studio-v3.4.1.md` (4 fases) e fechando todos os bugs
objetivos de código encontrados na auditoria da v3.4.0.

## Fase 1 — `vf-core` 1.17.1 + `vf-captions` 1.17.1 (helpers `_dados/`)

- `copy_kdenlive_with_sidecar` (projeto + `.kdenlive.ass`,
  early-return same-file) e `catalog_search_dirs` (base, raiz
  e `_dados/{state,revisao,intermediarios}`, deduplicado)
  centralizados no `vf-core`; `*_catalog.json` arquivados em
  `_dados/state/` pelo tidy.
- `dashboard.html` e `YOUTUBE_UPLOAD.md` gravados em
  `_dados/relatorios/` no layout novo (raiz no legado), com
  hrefs resolvidos a partir do destino e artefatos de Shorts
  buscados em `<short>/_dados/relatorios/` primeiro.
- `resolve_target_kdenlive_path` preserva o stem exato com
  `project_name` explícito (sem `_final` forçado);
  `vf-captions` usa o helper de cópia nos snapshots `stages/`.

## Fase 2 — `vf-motion` 1.15.1 (dock ↔ screen_zone)

- `_caption_windows` lê `captions_plan.json`/`caption_plan.json`
  em `_dados/legendas/` (output, raiz do projeto, manifesto),
  restaurando a anticolisão real com o `vf-captions`.
- `AssetEntry.screen_zone` sincronizado com o dock face-safe
  resolvido (explícito vence; rodapé grava `"bottom"` e ativa
  o `\an8` das legendas); `_dock_by_index` resolvido antes do
  cálculo de `bottom_safe`.
- `dock` exposto em `MotionGraphicSpec`,
  `motion_render_graphic` (MCP) e `vf-motion render-graphic
  --dock`; catálogos via `catalog_search_dirs`; snapshots
  com sidecar.

## Fase 3 — `vf-broll` 1.17.1 + `vf-audio` 1.18.1 (cache/catálogos)

- Cache hit de `search_broll`/`search_audio` persiste o
  catálogo do `output_dir` atual (paridade hit/miss) e o
  broll respeita `_used_ids` no hit (sem duplicar candidatos
  entre queries do lote, sem retorno vazio prematuro).
- `broll_candidates.html` em `_dados/revisao/` quando o
  layout existe; `_pick_anchor_word(window=(start, end))` no
  apply do broll com segundo clampado ao placement.
- `_find_captions_plan` do áudio lê `_dados/legendas/` (dois
  nomes); cleanup de áudio case-insensitive no Windows
  (`_norm` em paths/nomes de referência); catálogos e
  snapshots via helpers do core nos dois pacotes.

## Fase 4 — Consolidação v3.4.1

- `vf-cut/AGENTS.md` sem a menção legada
  `<video_stem>_kdenlive.kdenlive`; receitas com caminhos
  `_dados/` completos e `vf-core qa-sheet` pós-legenda
  explícito por Short na Etapa 6 do `/teste-completo`;
  estimativa de motion ~12–15 s/gráfico no `youtube.md`.
- Repomix split sem compressão (`"compress": false`, zero
  `⋮----`, 100% de `src/` verificado) para inspeção integral.
- Wrappers `.bat` sincronizados (`vf-core` 1.17.1,
  `vf-cut` 5.2.0, `vf-captions` 1.17.1, `vf-broll` 1.17.1,
  `vf-audio` 1.18.1, `vf-shorts` 1.15.0, `vf-motion` 1.15.1);
  releases mantêm as 3 últimas (v3.3.0–v3.4.1).

## Assets

- `vf-studio-v3.4.1-windows.zip` (bundle Windows sem
  `tests/` nem `releases/`)
- 7 wheels + 7 sdists
- 3 Repomix (completo compress; splits sem compressão)
- `SHA256SUMS-v3.4.1.txt`

## Validação

Gate global dos 7 pacotes verde (com melt real): ruff limpo
em todos (**incluindo `tools/*.py`**), `0 failed`
(vf-core 241, vf-cut 636, vf-captions 116, vf-broll 120,
vf-audio 101, vf-shorts 56, vf-motion 103 = 1373 testes) e
todos os `health` com `"ok": true`.
