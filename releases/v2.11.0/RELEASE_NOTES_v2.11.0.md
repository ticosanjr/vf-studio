# vf-studio v2.11.0 — mídia aprovada local, guias B-roll com query/provider, validação editorial e alfa VP9a real — 2026-12-12

Release editorial sobre a v2.10.0, implementando o
`PLAN-vf-studio-v2.11.0.md` (7 fases): bibliotecas locais de mídia
aprovada (`~/.vf-studio/approved/{sfx,music,broll}`) consumidas
pelo `vf-broll` e pelo `vf-audio` com `source_mode`
(auto/aprovados/online), guias B-roll no formato
`B-roll [provider] "query"`, `editorial_checks` no
`validate-project` (alfa de motion, fontes duplicadas, cobertura
das janelas de 45 s e overlaps V3/V4), alfa VP9a real verificado
fail-closed no `vf-motion`, resgate com trim de pico para SFX
online longos, sincronia por segmento no
`screen_speaker_split`, reuso CTC em formato editado nos Shorts,
higienização de texto no modo smart e correções cirúrgicas de
gate/trim/glossário/`align_scope` no `vf-cut`.

## Fase 1 — `vf-core` 1.9.0

- `approved_media.py`: resolução por precedência (explícito →
  `$VF_STUDIO_APPROVED_DIR` → `approved/` do projeto →
  `~/.vf-studio/approved`), listagem determinística ignorando
  ocultos/`.tmp`/0-byte e `ChannelProfile.local_broll_dir`.
- Guias B-roll `B-roll [provider] "query"` (≤ 60 chars, nunca
  `asset_id` de pool) gerados após a supressão `V2×V3` — zero
  guia fantasma.
- `editorial_checks` no validador: alfa real de cada WebM de
  motion, fontes de B-roll duplicadas, cobertura vídeo+imagem
  por janela de 45 s e overlaps V3/V4 (warning; erro com
  `strict_editorial`); `--summary` expõe o bloco.
- QA visual com `100%` dos assets de motion amostrados;
  `clean-cache` devolve `retention_reason`/`pool_vs_assets_note`.

## Fase 2 — `vf-motion` 1.9.0

- VP9a fail-closed: WebM sem alfa reprova com
  `motion_webm_missing_alpha` (probe real via ffprobe).
- `quote_card` consertado (aspas de bloco, tipografia dinâmica,
  truncamento em limite de palavra, pills condicionais a
  `show_*`), `position=top|bottom` no kinetic e `text_behind`
  com fallback em letreiro re-renderizado na faixa segura
  (`meta["fallback_band"]`).
- Zero overlap V3: resolução por deslocamento (+0,30 s)/trim/
  descarte com telemetria `planned/applied/anchor_shift/
  has_alpha/cached` por item.

## Fase 3 — `vf-broll` 1.10.0

- Mídia aprovada integrada: no `auto`, todos os aprovados entram
  e o online só completa; `approved_only` é zero-HTTP
  (`approved_broll_dir_empty`); `provider="approved"` no
  `health`/catálogo; placements preservam `query`/`provider`.
- Filtro fail-closed de termos inseguros (NSFW), pré-filtro de
  duração, dedup entre queries por chave composta com claim
  atômico (catálogo acumula `"queries"` em vez de descartar),
  bônus de resolução no ranking e log de warnings acima de 25.
- `allow_duplicates`/`duplicate_sources` explícitos e
  `retention_reason` no cleanup.

## Fase 4 — `vf-audio` 1.10.0

- Default estrito: pasta de aprovados não-vazia ⇒ somente
  aprovados para SFX e música (zero HTTP, sem vazamento do cache
  de busca online; vazio ⇒ online normal).
- Resgate de SFX longos: candidatos de 3,5–12 s adiados só são
  baixados para preencher o limite (`needs_peak_trim` no
  catálogo) e cortados na janela do pico RMS ao aplicar.
- Filtro de vocais com frases (`hip hop vocal`, `feat.`, `ft.`);
  `approved_media` no `health` e `retention_reason` no cleanup.

## Fase 5 — `vf-shorts` 1.7.0 + `vf-captions` 1.10.0

- `screen_speaker_split`: sem `bottom_media_path`, a V2 espelha
  **cada segmento decupado** da V1 (frames idênticos por clip) e
  o crop/qtblend do apresentador é por segmento a partir do
  tracking daquele trecho.
- O `aligned_words.json` propagado também grava
  `edited_start_sec/edited_end_sec` relativos ao Short; o
  `vf-captions` aceita os dois formatos (samples 48 kHz ou
  segundos editados) — `reused_cut_alignments >= 1` provado E2E.
- Higienização smart: espaços duplicados colapsados, pontuação
  solta colada e primeira letra capitalizada preservando marcas
  (`OpenAI`, `iPhone`, `n8n`).

## Fase 6 — `vf-cut` 4.4.1 cirúrgico

- Suggestions acionáveis-ou-`None`: índices de trim validados
  posicionalmente no validator e ações órfãs sem alvo viram
  `None`; apply falha fechado com
  `PlannerError("trim_index_out_of_range: ...")`.
- Conflito drop×trim coerente (o residual vira o drop sugerido,
  nunca some); glossário sem stopwords comuns (`deles`, `vão`,
  `pra`, `pro`, `quem`…).
- `align_scope="all_kept"` no `cut_plan` (MCP incluído) alinha
  todos os mantidos; em `dry_run`, `aligned_clip_ids` vem só do
  cache, sem carregar o aligner. WAV bruto de análise com UUID
  e `setup_local` Windows via `write_text_atomic` +
  `default_global_config_dirs`.

## Fase 7 — Consolidação v2.11.0

- `docs/MIDIA_APROVADA.md` (estrutura, precedência e regras por
  pacote) referenciado no README e nas receitas; receitas
  atualizadas com `align_scope`, `source_mode`,
  `shared_cache_dir`, exigência de `has_alpha == true`,
  proibição de `allow_broll_overlap=true` como contorno e
  checagens de `editorial_checks`.
- Versões sincronizadas (`vf-core` 1.9.0, `vf-cut` 4.4.1,
  `vf-captions` 1.10.0, `vf-broll` 1.10.0, `vf-audio` 1.10.0,
  `vf-shorts` 1.7.0, `vf-motion` 1.9.0) nos wrappers `.bat` e
  no README; plano v2.10.0 removido; releases mantêm as 3
  últimas (v2.9.0–v2.11.0).

## Validação

Gate global dos 7 pacotes verde (com melt real): ruff limpo em
todos (**incluindo `tools/*.py`**), `0 failed`
(vf-core 163+1 skipped, vf-cut 656, vf-captions 90+1 skipped,
vf-broll 84, vf-audio 81, vf-shorts 39, vf-motion 73) e todos
os `health` com `"ok": true`.
