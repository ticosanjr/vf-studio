# vf-studio v2.9.0 — Windows sem travar, .env persistente, legendas sem travar, WebMs legíveis e pipeline na ordem certa — 2026-12-12

Release editorial sobre a v2.8.0, implementando o
`PLAN-vf-studio-v2.9.0.md` (7 fases): zera `attributions_complete=
false` em `captions_ass` e `PermissionError` em `progress.json`
no Windows, persiste chaves de API em `~/.vf-studio/.env`,
elimina legendas travadas e caixas sobrepostas no `.ass`,
torna WebMs legíveis (fontes grandes, tempo mínimo de leitura,
sync por `anchor_text`, sem re-render duplicado), brolls
precisos na palavra sem tocar cedo demais, SFX básicos curtos
alinhados a mudanças de tela, rosto inteiro nos Shorts com o
novo `screen_speaker_split` e a ordem canônica de pipeline
nas receitas (`cut → broll → motion → audio → captions →
shorts → validate`).

## Fase 1 — `vf-core` 1.7.0 + `configure_apis.py`

- Retry com backoff (0,02–0,40 s) em `write_text_atomic` contra
  `PermissionError` do Windows; `TaskProgress` tolera negação
  residual do heartbeat sem abortar renders.
- `.env` persistente em `~/.vf-studio/.env`: precedência
  ambiente > workspace > usuário; `configure_apis.py` grava no
  persistente (espelhando no local existente) e `--env-file`
  segue isolado para testes.
- Validador honesto: `captions_ass` gerado é isento de
  atribuição (mídia externa `unknown` continua reprovando),
  `V4` só com asset visual `z_hint >= 30` e
  `validate-project --summary` compacto.
- Anticolisão `V2×V3` no envelope: B-roll sobre WebM sem
  `allow_broll_overlap` é aparado (≥ 2,0 s livres) ou suprimido.

## Fase 2 — `vf-captions` 1.8.0

- Zero legenda travada: chunks partidos em pausas ≥ 0,40 s,
  teto físico em toda palavra, eventos nunca esticados sobre
  silêncio e clamp RMS em palavras internas longas
  (`clamped_chunks_count` no lugar do spam de warnings).
- Zero caixas sobrepostas: `BorderStyle=3` sem zoom/escala
  (`max_lines=1`, `outline ≤ 6`), pop limitado em
  `BorderStyle=1`; modo `smart` desvia de WebMs (V3) e
  B-rolls (V2) via janelas bloqueadas/suaves dos manifestos.
- `captions_ass` com `provider/license="generated"`.

## Fase 3 — `vf-motion` 1.7.0

- Tipografia grande nos 12 templates (corpo ≥ 30 px em 1080p,
  cards de 1580 px, entrada 0,45 s) e
  `compute_min_readable_duration` (4,5–12,0 s por contagem de
  palavras) aplicado com `enforce_reading_time`.
- Sync por `anchor_text` à palavra exata do transcript (nunca
  antes de ser citada), `asset_id` auto (`g01`/`persp01`/
  `tb01`), reuso de `.webm` pré-renderizado com alfa sem
  re-renderizar (opaco falha fechado) e
  `meta["allow_broll_overlap"]` nos entries V3.
- `camera_fx` só em ênfases semânticas reais (hook, pivô,
  métrica com unidade, pergunta, fechamento), desviando de
  B-roll **e** WebMs, com `spoken_text`/`trigger_reason`.

## Fase 4 — `vf-broll` 1.8.0

- Sync preciso: `anchor_word` sanitizada (sem `.5`/`3,`),
  `pre_roll_sec=0.15` e início nunca antes da sentença;
  queries nominais EN curtas, sem genéricos.
- Zero sobreposição em `V2` (apara ≥ 1,8 s / empurra ≥ 1,5 s /
  descarta com `broll_overlap_dropped`).
- Circuit-breaker 429 por provedor no lote, warnings
  deduplicados (máx. 25), `candidate_id` dentro do catálogo,
  `shared_cache_dir` e `capability_summary` no health.

## Fase 5 — `vf-audio` 1.8.0

- SFX estritamente básicos (`whoosh`/`click`/`pop`/`hit`) só em
  mudanças reais de tela — zero midpoint inventado com
  manifestos visuais; fonte ≤ 3,5 s e sem termos estranhos
  (`laser`, `compilation`, …) na busca.
- `min_duration_sec` por kind (60 s música / 0 s SFX),
  `candidate_id` no catálogo, cache compartilhado e
  `MusicPlacement.asset_id` opcional resolvido do catálogo.

## Fase 6 — `vf-shorts` 1.5.0 + `vf-cut` 4.4.1 cirúrgico

- Rosto nunca cortado na borda: caixa facial (`bw`/`bh`/
  `in_corner`) do tracker e `compute_safe_face_crop` em todos
  os layouts; novo `screen_speaker_split` (cabeça em cima,
  tela embaixo); `aligned_words.json` do `vf-cut` propagado
  ao envelope do Short para reuso CTC.
- `vf-cut` (sem bump, fronteiras congeladas intactas):
  `trim_end_before_word_index=0` vira `drop_clip_ids`, merge
  aceita `confirm_verify/keep` via canais `add_*`,
  `gate_evaluated` no payload do plano e enumerações
  retóricas (`"Não tem MP4…"`, `"Outra guarda xícara…"`) fora
  do bloqueio de restart.

## Fase 7 — Consolidação v2.9.0

- Receitas na nova ordem canônica (motion antes de áudio,
  áudio antes de legendas), com `anchor_text`,
  `enforce_reading_time`, `screen_speaker_split`,
  `allow_attribution=True` e `--summary` na validação.
- Docs de APIs com o `.env` persistente; versões sincronizadas
  nos bats/README (`vf-cut` intocado em 4.4.1); planos antigos
  removidos; releases mantêm as 3 últimas (v2.7.0–v2.9.0).

## Validação

Gate global dos 7 pacotes verde (com melt real): ruff limpo em
todos (**incluindo `tools/*.py`**), `0 failed`
(vf-core 147+1 skipped, vf-cut 648, vf-captions 86+1 skipped,
vf-broll 75, vf-audio 69, vf-shorts 36, vf-motion 67) e todos
os `health` com `"ok": true`.
