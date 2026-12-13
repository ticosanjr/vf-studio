# vf-studio v3.0.0 — versão definitiva: cache por vídeo, pasta limpa, Shorts centrados e cascata pós-review — 2026-12-13

Release consolidada sobre a v2.15.0, implementando o
`PLAN-vf-studio-v3.0.0.md` (6 fases) e resolvendo todos os
defeitos comprovados nos projetos reais: centralização quebrada
nos Shorts por duplo crop, gaps pretos de 0,100 s e tela preta
final no `dark_channel`, pumping de ducking, sobreposição de
`camera_fx` com B-roll/motion e mojibake UTF-8 — com cache
compartilhado por vídeo (`_vf_cache/`), layout limpo (`_dados/`),
descongelamento do `vf-cut` 4.5.0, `verify_audio` incremental
por *source*, `scene_map` multi-frame, `run_metrics.json` e
`repomix.config.json` sem truncamento de `src/`.

## Fase 1 — `vf-core` 1.14.0 (fundação)

- `video_cache.py`: fingerprint SHA-256 por vídeo, índice de
  cache e `clone_cached_base_job` (miss nunca reutiliza base de
  vídeo editado).
- `ProjectLayout` (`_dados/`), `tidy_project_output`,
  `record_stage_metric` e coleta recursiva de referências.
- Envelope sem duplo-crop e sem `<blank>` entre B-rolls em
  `hide_v1`; `scene_map` multi-frame com subdivisão por
  classificação; ocupação `v1_camera_fx`; validator com
  cobertura/black-gaps do DarkChannel e detector de duplo-crop;
  perfis completos (descrições + glossário IA/tech); CLI
  `cache-status`/`clone-base-job`/`organize-output`.

## Fase 2 — `vf-cut` 4.5.0 (descongelado)

- Reuso global: Whisper/decupagem 1x por vídeo via `_vf_cache/`
  (`cut_reuse_or_status` clona base verificada em <0,1 s).
- Verify incremental por intervalos de *source* (cache 4.6):
  aparar o início não invalida os chunks finais.
- Auto-apply em lote com rollback + realinhamento CTC dos clips
  recém-aparados; deduplicação de `media.py`/`setup_local.py`
  contra o `vf-core`; `targets=["kdenlive"]` default e estado
  em `_dados/` com publicação da base no cache compartilhado.

## Fase 3 — `vf-shorts` 1.12.0 (Shorts centrados)

- Fim do duplo-crop: `full_face` com crop único exato por
  segmento (sem `qtblend` 3413 px), tracking multi-frame com
  mediana robusta e fallback global, `AudioEnvelope` fatiado
  do job pai e internos em `_dados/` (só o `.kdenlive` na raiz).

## Fase 4 — `vf-broll` 1.15.0 + `vf-audio` 1.15.0

- `full_cover` contíguo sem teto de slots (gap 0, `transition=
  "cut"`), `sparse`/`dense` fora das janelas `v1_camera_fx`.
- Ducking anti-pumping unificado (envelope e sentenças),
  polimento fundido ao loudnorm com cache de diálogo em
  `_vf_cache/`, cues `hide_v1` proporcionais sem SFX após o
  último B-roll e saídas em `_dados/`.

## Fase 5 — `vf-captions` 1.15.0 + `vf-motion` 1.13.0

- Legendas em `_dados/legendas/` com `.kdenlive` final na raiz
  referenciando o `.ass` absoluto.
- `camera_fx` evita V2/V3/V4/tela, aviso explícito de matte
  ausente no `text_behind`, artefatos em `_dados/` e
  `motion_apply_review` com cascata pós-review desacoplada.

## Fase 6 — Consolidação v3.0.0 (receitas + repomix + release)

- 14 receitas alinhadas: reuso obrigatório do `_vf_cache/`
  (zero Whisper repetido), `organize-output` ao final,
  contradições removidas (Shorts em `lower_third`, DarkChannel
  100% sem gaps, `motion_apply(background=True)` nas receitas
  técnicas) e inspeção visual das contact sheets.
- `repomix.config.json` na raiz (ignora releases/testes legados,
  preserva 100% de `src/` sem truncamento); versões
  sincronizadas (`vf-core` 1.14.0, `vf-cut` 4.5.0,
  `vf-captions`/`vf-broll`/`vf-audio` 1.15.0, `vf-shorts`
  1.12.0, `vf-motion` 1.13.0); releases mantêm as 3 últimas
  (v2.14.0–v3.0.0).

## Validação

Gate global dos 7 pacotes verde (com melt real): ruff limpo em
todos (**incluindo `tools/*.py`**), `0 failed`
(vf-core 207, vf-cut 674, vf-captions 107, vf-broll 103,
vf-audio 91, vf-shorts 49, vf-motion 89) e todos os `health`
com `"ok": true`.
