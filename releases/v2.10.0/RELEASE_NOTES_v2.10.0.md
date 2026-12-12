# vf-studio v2.10.0 — blindagem Windows, ducking sem pumping, downloads compartilhados e pipeline mais rápido — 2026-12-12

Release editorial sobre a v2.9.0, implementando o
`PLAN-vf-studio-v2.10.0.md` (6 fases): corrige defeitos
residuais reais (pumping de ducking em `tight_adaptive`,
guias fantasmas de B-rolls suprimidos, precedência/limpeza de
`--unset` no `configure_apis.py`, `SearchCache` multi-processo,
`hook_selector` sugerindo `screen_speaker_split`, escritas
não-atômicas no `vf-cut`/`ffmpeg.py`/`vf_studio_setup.py`,
`probe_webm_has_alpha` sem guards Windows), acelera com cache
compartilhado de downloads + cache de WebMs por hash +
`cut_transcript(only_flagged=True)` e elimina a duplicação
DRY dos `setup_local.py`.

## Fase 1 — `vf-core` 1.8.0 + `tools/`

- Blindagem Windows: retry com backoff em
  `replace_file_atomic` e `vf_studio_setup._write_config`,
  guards (`-nostdin`, `DEVNULL`, timeout, `CREATE_NO_WINDOW`)
  no `probe_webm_has_alpha`, `stderr_file` fechado antes de
  ler/deletar no `melt`.
- `SearchCache.set` relê do disco e mescla (multi-instância
  sem perda de chaves); `clean_project_cache` limpa `.tmp`
  em `assets/`/`cache/` e reporta `freed/remaining_bytes`;
  capítulos cortados em limite de palavra.
- Precedência `.env` única (ambiente > workspace >
  `~/.vf-studio/.env`, vazios não sombreiam) no runtime e no
  `configure_apis.py`; `--unset` limpa também o espelho local
  quando a chave existe nele.
- Guias gerados após a supressão `V2×V3` (zero guia fantasma)
  e helpers públicos de `setup_local` para os irmãos.

## Fase 2 — `vf-audio` 1.9.0

- Fim do pumping no `tight_adaptive`: só volta à base após
  pausa ≥ 0,55 s; breaths com envelope suave simétrico
  (rampas 0,35 s + platô 0,40 s a `duck+4,5 dB`, longe de
  transições ±1,5 s).
- Cues ignoram B-rolls suprimidos por WebMs `V3` e priorizam
  âncoras de motion no desempate de bucket.
- Downloads compartilhados: `<shared>/downloads/` reusado
  entre vídeos sem re-baixar (cópia atômica; corrompido é
  re-baixado).

## Fase 3 — `vf-broll` 1.9.0

- Mesmo cache compartilhado de downloads (tracking do
  Unsplash preservado) e ranking de imagens com bônus de
  resolução (`≥1920px +0,15`, `≥1280px +0,07`, `<900px −0,10`)
  sobre a relevância textual, reduzindo `broll_image_upscaled`.

## Fase 4 — `vf-motion` 1.8.0

- Snap `V1` blindado: snap que intersectaria `V2`/`V3`,
  excederia a duração ou encolheria abaixo de 1,0 s é
  rejeitado por borda.
- Cache de WebMs por hash SHA-256 de conteúdo (template,
  params, duração, tema, bottom-safe, dimensões/fps):
  re-execuções idênticas não re-renderizam Playwright/VP9;
  qualquer mudança invalida (`meta["cached"]`).

## Fase 5 — `vf-shorts` 1.6.0 + `vf-captions` 1.9.0

- `hook_selector` recomenda `screen_speaker_split` quando o
  trecho menciona tela/código.
- Reuso CTC em Shorts provado E2E: o `aligned_words.json`
  propagado é encontrado e reutilizado pelo `vf-captions`
  sobre o job do Short (`reused >= 1`).
- Monotonicidade de centissegundos global no `.ass`,
  inclusive entre chunks consecutivos.

## Fase 6 — `vf-cut` 4.4.1 cirúrgico + consolidação

- Escritas delegadas a `vf_core.write_text_atomic` (retry
  Windows) em media/aligner/nle/planner_reports/verify e
  WAVs temporários com UUID + `finally` (sem lixo em `work/`).
- `cut_transcript(only_flagged=True)`: só clipes flagados
  (com `numbered_words`), sem tocar o `read_state` — o gate
  `require_full_read` fica intacto.
- Versões sincronizadas nos bats/README (`vf-cut` intocado
  em 4.4.1); plano v2.9.0 removido; releases mantêm as 3
  últimas (v2.8.0–v2.10.0).

## Validação

Gate global dos 7 pacotes verde (com melt real): ruff limpo em
todos (**incluindo `tools/*.py`**), `0 failed`
(vf-core 158+1 skipped, vf-cut 651, vf-captions 88+1 skipped,
vf-broll 77, vf-audio 75, vf-shorts 37, vf-motion 69) e todos
os `health` com `"ok": true`.
