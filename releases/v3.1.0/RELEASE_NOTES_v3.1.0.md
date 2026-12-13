# vf-studio v3.1.0 — faxina profunda: fingerprint completo, cache-prune, loudnorm unificado e vf-cut 5.0.0 sem legado — 2026-12-13

Release consolidada sobre a v3.0.0, implementando o
`PLAN-vf-studio-v3.1.0.md` (5 fases) e fechando os defeitos
remanescentes dos projetos reais: fingerprint do `_vf_cache/`
baseado em `mtime` (cópias/edições escapavam), escrita de
relatórios fora do `_dados/` com links HTML quebrados,
duplicação de loudnorm entre `vf-core`/`vf-cut`/`vf-audio`,
exportadores legados e renderizador FFmpeg no `vf-cut`,
`verify_audio` incremental desalinhado após trims+descarte,
PNGs temporários do face tracking dos Shorts e contradições
nas receitas — com `repomix.config.json` completo e
`repomix.src.config.json` *src-only* sem truncamento.

## Fase 1 — `vf-core` 1.15.0 (núcleo)

- Fingerprint SHA-256 streaming do arquivo inteiro (blocos de
  1 MiB): imune a cópias/`mtime_ns`, 1 byte alterado invalida.
- `prune_video_cache` (`vf-core cache-prune`, fail-closed) e
  `is_shared_cache_disabled()` (`VF_STUDIO_DISABLE_SHARED_CACHE`)
  respeitados por clone/index/update.
- `normalize_loudness_2pass(pre_filter=...)` unificado:
  a cadeia de polish entra nas duas passadas do `loudnorm`.
- Escrita nativa em `_dados/`: `validator`, `qa_sheet`,
  `review` e `timeline_occupancy` resolvem pela raiz do
  projeto (`resolve_project_root`/`uses_dados_layout`) e
  gravam em `_dados/relatorios/` — links relativos válidos a
  partir de `_dados/revisao/`, layout legado v1 preservado.
- Glossário IA/tech completo nos perfis `bernardes_ai` e
  `canal_principal` (builtin + `channels/*.json` em paridade).

## Fase 2 — `vf-cut` 5.0.0 (aposentadoria do legado)

- Removidos `recut.py`, `render.py` (FFmpeg), `write_resolve`
  e `write_premiere`; `nle.py` só-Kdenlive
  (`NleKind = Literal["kdenlive"]`).
- `preview`/`final` opt-in renderizam o `.kdenlive` gerado
  via `vf_core.melt.render_kdenlive_mp4` (fail-closed
  `melt_missing`); targets legados retornam
  `unsupported_export_target`. Exports serializados por lock
  de `work_dir`.
- Deduplicação completa de `media.py`/`setup_local.py`
  contra o `vf_core` (probe preservando start-times e
  nb_frames de áudio).

## Fase 3 — `vf-cut` 5.0.0 (verify + paridade CLI)

- `verify_audio` incremental v5.0: janelas sujas calculadas
  estritamente em tempo editado atual a partir de segmentos
  alterados e junções de *source* novas — descarte de clipe
  do meio junto com trim anterior não gera mais falso hit na
  nova emenda, e o eco na junção continua detectado.
- CLI `vf-cut reuse-or-status` (paridade MCP↔CLI 7/7) e
  cache compartilhado desligável via
  `VF_STUDIO_DISABLE_SHARED_CACHE` em analyze/export/reuse.

## Fase 4 — `vf-audio` 1.16.0 + `vf-shorts` 1.13.0

- `dialogue.py` delega o loudnorm fundido para
  `vf_core.normalize_loudness_2pass(pre_filter=...)` (zero
  parsing manual de stderr) e respeita o cache desabilitado.
- `face_tracker.py` lê frames em RAM via `cv2.VideoCapture`
  (fallback por pipe raw BGR) — zero PNG temporário em disco.
- QA dos Shorts grava `qa_contact_sheet.png`/`qa_report.html`
  direto em `_dados/relatorios/`; raiz só com o `.kdenlive`.

## Fase 5 — Consolidação v3.1.0

- Receitas corrigidas: inspeção visual adequada por formato
  nos vídeos longos (DarkChannel: zero frames pretos),
  caminho `_dados/relatorios/qa_contact_sheet.png` e
  `reuse-or-status`/`cache-prune` nas receitas principais.
- `docs/CHANNELS.md` com os 9 presets embutidos; wrappers
  `.bat` e README sincronizados (`vf-core` 1.15.0, `vf-cut`
  5.0.0, `vf-captions`/`vf-broll` 1.15.0, `vf-audio` 1.16.0,
  `vf-shorts` 1.13.0, `vf-motion` 1.13.0).
- Dois Repomix: completo (`repomix-vf-studio-v3.1.0.md`) e
  *src-only* (`repomix-vf-studio-v3.1.0-src.md`, 100% de
  `*/src/**/*.py` verificado); releases mantêm as 3 últimas
  (v2.15.0–v3.1.0).

## Validação

Gate global dos 7 pacotes verde (com melt real): ruff limpo
em todos (**incluindo `tools/*.py`**), `0 failed`
(vf-core 217, vf-cut 627, vf-captions 107, vf-broll 103,
vf-audio 92, vf-shorts 50, vf-motion 89 = 1285 testes) e
todos os `health` com `"ok": true`.
