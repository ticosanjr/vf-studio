# vf-studio v2.12.0 — barramento de dados compartilhado, posicionamento por frase e ferramentas de canal — 2026-12-12

Release editorial sobre a v2.11.0, implementando o
`PLAN-vf-studio-v2.12.0.md` (7 fases): um **Barramento de Dados
Compartilhado** opcional e retrocompatível no `JobState`
(`channel_profile`, `source_transcript_path`,
`audio_envelope_path`, `scene_map_path`, `glossary`), a tool
determinística `locate_phrase` para posicionamento por
palavras/frases sem sobrecarregar o LLM, `timeline_occupancy` +
`mcp_common` no `vf-core`, proteção de gravação de tela e
`broll_candidates.html` no `vf-broll`, 4 templates técnicos e
posicionamento consciente do rosto no `vf-motion`, consumo direto
do barramento no `vf-audio`/`vf-captions`, `SHORTS_UPLOAD.md`,
`extract-thumbnails` e o utilitário opt-in `fetch-assets`.

## Fase 1 — `vf-core` 1.10.0

- Campos opcionais no `JobState` + `EditedWord.timing_source`
  (`whisper`/`ctc`) e modelo `AudioEnvelope` com
  `load_audio_envelope` tolerante (ausente ⇒ `None`).
- `locate_phrase` (exato dobrado + fuzzy com supressão de
  overlap; aceita transcript, arquivo ou job state; nunca
  alucina tempos), `render_compact_script` e sanitizador
  pós-ASR (`5 .5` → `5.5`, glossário com fuzzy conservador).
- `timeline_occupancy` como fonte única de janelas
  (V2/V3/V4/captions/screen) com subtração reutilizada pelo
  envelope; `scene_map` (rosto/tela por segmento, 1 passe
  OpenCV com handle sempre fechado); `mcp_common`
  (`make_tool_guard`, `resolve_job_profile`,
  `load_job_transcript`); CLI `locate-phrase`/`scene-map`.

## Fase 2 — `vf-cut` 4.4.1 cirúrgico

- Publicação limpa: `edited_transcript.json` com
  `timing_source="ctc"` nos clipes alinhados + texto higienizado,
  `source_transcript.json` pré-decupagem preservado e
  `edited_audio_envelope.json` mapeado dos bins já calculados.
- `channel_profile`/`glossary` gravados no `JobState`
  (`cut_analyze` mescla o glossário do perfil) e nova tool
  `cut_locate_phrase` (`clip_id`, índices de palavra e
  `numbered_words` exatos).

## Fase 3 — `vf-broll` 1.11.0

- Posicionamento por frase: `anchor_phrase` + `duration_sec`
  resolvidos via `locate_phrase` (pré-roll 0,15 s, meta com
  `anchor_phrase`/`anchor_resolved_sec`), falha fechada
  `broll_anchor_phrase_not_found` e 9ª tool
  `broll_locate_phrase`.
- Proteção de tela: slots pulam segmentos
  `is_screen_recording` do `scene_map` (100% tela ⇒ vazio +
  warning) e placements explícitos sobre tela avisam
  `broll_over_screen_recording`.
- Herança de `ChannelProfile` (durações de slot e
  `local_broll_dir`) e `broll_candidates.html` top-3 por query
  para curadoria visual rápida.

## Fase 4 — `vf-motion` 1.10.0

- 4 templates técnicos (16 no total): `code_block`,
  `terminal_command`, `architecture_flow` e `prompt_card`, com
  tipografia ≥26 px, escape total e pisos de leitura próprios.
- `anchor_text` unificado em `vf_core.locate_phrase` (busca
  ad-hoc removida), `end_sec` derivado do tempo mínimo de
  leitura quando só há âncora, herança de tema do perfil,
  cards laterais no lado oposto ao rosto via `scene_map`,
  fallback de `text_behind` reusando a banda do mapa e tool
  `motion_locate_phrase`.
- `subject_matte`: executores encerram em `finally` com
  `shutdown(wait=False, cancel_futures=True)` — timeout não
  trava mais o worker.

## Fase 5 — `vf-audio` 1.11.0 + `vf-captions` 1.11.0

- Áudio: ducking físico pelas pausas reais do
  `edited_audio_envelope.json`, cues consultando
  `timeline_occupancy` e herança de `voice_polish`/
  `ducking_mode` do perfil.
- Legendas: reuso CTC direto de palavras `timing_source="ctc"`
  no transcript (custo zero, sem wav2vec2), clamp acústico pelo
  envelope sem extrair WAV, anticolisão smart via occupancy e
  herança automática de `channel_profile`.

## Fase 6 — `vf-shorts` 1.8.0 + ferramentas de canal

- Shorts reutilizam o `scene_map.json` no tracking (sem
  re-rodar OpenCV), preservam `timing_source="ctc"` no
  transcript fatiado, herdam hint/perfil do job e geram
  `SHORTS_UPLOAD.md` por Short.
- `vf-core extract-thumbnails`: candidatos ranqueados por
  nitidez/exposição (pulando janelas ocupadas/tela), PNGs
  1920×1080 + sheet, linkados no `dashboard.html`.
- `tools/fetch_assets.py` + `baixar_assets.bat` (opt-in):
  `--init-approved`, `--status` (zero download) e
  `--fetch-matte` atômico com validação de tamanho/SHA.

## Fase 7 — Consolidação v2.12.0

- Receitas atualizadas para o fluxo leve (`channel_profile`
  1 vez, `scene-map`, `locate_phrase`/`anchor_phrase`,
  `broll_candidates.html`, 16 templates e
  `extract-thumbnails`); docs `CHANNELS`/`MIDIA_APROVADA`
  com herança via barramento e `baixar_assets.bat`.
- Versões sincronizadas (`vf-core` 1.10.0, `vf-cut` 4.4.1,
  `vf-captions` 1.11.0, `vf-broll` 1.11.0, `vf-audio` 1.11.0,
  `vf-shorts` 1.8.0, `vf-motion` 1.10.0); plano v2.11.0 removido;
  releases mantêm as 3 últimas (v2.10.0–v2.12.0).

## Validação

Gate global dos 7 pacotes verde (com melt real): ruff limpo em
todos (**incluindo `tools/*.py`**), `0 failed`
(vf-core 184, vf-cut 661, vf-captions 94, vf-broll 92,
vf-audio 83, vf-shorts 40, vf-motion 78) e todos os `health`
com `"ok": true`.
