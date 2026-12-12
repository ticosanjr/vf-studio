## TL;DR

* **Objetivo:** Evoluir o `vf-studio` para a `v2.12.0` implementando o **Barramento de Dados Compartilhado** opcional e enxuto (`JobState` com `source_transcript_path`, `edited_transcript_path` com CTC embutido, `audio_envelope_path`, `scene_map_path`, `channel_profile` e `glossary`), a tool determinística `locate_phrase` para posicionamento por palavras/frases sem sobrecarregar o LLM, `timeline_occupancy` + `mcp_common` em `vf-core` (sem destruir código existente), proteção de gravação de tela no `vf-broll`, `broll_candidates.html`, 4 templates técnicos + posicionamento consciente do rosto no `vf-motion`, `SHORTS_UPLOAD.md`, `extract-thumbnails` e `fetch-assets` (`u2net_human_seg.onnx` + pastas `approved/`).
* **Plano:** 7 fases em ordem sequencial (`Fase 1` -> `Fase 7`).
* **Critério global de pronto:** `ruff check src tests` e `pytest -q` com exit code `0` e `0 failed` nos 7 pacotes (`vf-core`, `vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`, `vf-shorts`, `vf-motion`) + `tools/{configure_apis,vf_studio_setup,fetch_assets}.py`, todos os `health` retornando `"ok": true` e provas reais via `melt.exe`.

## Protocolo de Execução (OpenCode | DeepSeek V4.1 Flash 1017)

* Execute 1 fase por sessão limpa, respeitando estritamente a ordem numérica (`Fase 1` -> `Fase 7`).
* Leia SOMENTE os arquivos listados em `LER` e `EDITAR` da fase atual antes de editar.
* **Preservação obrigatória (zero destruição):** todas as mudanças são aditivas e retrocompatíveis. Não remova funções públicas, campos legados, exportadores existentes nem testes anteriores. Todo novo arquivo/campo do barramento no `JobState` deve ser opcional com fallback limpo para o comportamento atual quando ausente.
* **Proibido:** tocar arquivos fora da lista; importar pacotes irmãos entre si (apenas dependência unidirecional em `vf-core`); importar `vf_cut` em `vf-core` ou `vf-captions`; importar `vf_core` em `tools/vf_studio_setup.py`; alterar `vf-cut/src/vf_cut/{__init__,recut}.py`, `vf-cut/pyproject.toml`, `vf-cut/AGENTS.md` ou `vf-cut/*.bat`; colocar `@lru_cache` em `find_ffmpeg`, `find_ffprobe`, `find_melt` ou `find_windows_browser`; truncar código (`...`, `TODO`, `pass`, placeholders); silenciar exceções; desativar, pular ou enfraquecer testes/linters; adicionar dependências não listadas; implementar síntese procedural de áudio/SFX/música ou mídia fake em `src/`; mockar `ffmpeg`/`ffprobe`/`melt` nos testes de mídia (HTTP em testes unitários usa `httpx.MockTransport`); gerar `.mp4` automaticamente fora das tools `*_render`; escrever a flag NVENC proibida com underscore sob `src/`; tocar no `opencode.json` global (`~/.config/opencode/` ou `%APPDATA%\opencode`).
* **Qualidade obrigatória no escopo tocado:** funções curtas e coesas, *early returns*, DRY, tipagem estrita, remoção de código morto e imports não usados.
* **Circuit Breaker:** Execute a validação exata ao final da fase. Em falha, faça no máximo 2 tentativas de correção focada. Persistindo o erro, PARE imediatamente e retorne: arquivo, linha, causa provável e output bruto do erro.

## Fase 1: `vf-core` v1.10 — Barramento de Dados Compartilhado (`JobState`, `locate_phrase`, Sanitizador Pós-ASR, `timeline_occupancy`, `scene_map` e `mcp_common`) [P0]

### TL;DR

Cria a camada leve de dados compartilhados no `vf-core` sem acoplar pacotes irmãos: campos opcionais no `JobState` (`channel_profile`, `source_transcript_path`, `audio_envelope_path`, `scene_map_path`, `glossary`), `EditedWord.timing_source`, tool/helper `locate_phrase` + `render_compact_script` + `sanitize_transcript_text`, resolvedor único `timeline_occupancy.py`, analisador de cena/rosto/tela `scene_map.py`, utilitário `mcp_common.py` e CLI `locate-phrase`/`scene-map`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-core/src/vf_core/{contracts,transcript,envelope,profiles,cli,__init__}.py` e `vf-core/pyproject.toml` | Inspecionar modelos `JobState`/`EditedWord`/`EditedTranscript`, `envelope.py` e CLI atuais |
| LER | `vf-core/tests/{test_core_phase1_media,test_core_phase3_transcript_review_cli,test_core_phase4_envelope,test_core_phase6_themes_env_workspace}.py` | Conferir contratos e testes existentes |
| CRIAR | `vf-core/src/vf_core/timeline_occupancy.py` | Fonte única de verdade para intervalos ocupados (`V2`, `V3`, `V4`, `captions`, `screen_recording`) e subtração/encaixe seguro de janelas |
| CRIAR | `vf-core/src/vf_core/scene_map.py` | Modelo `SceneSegment`/`SceneMap` + gerador `build_scene_map(base_timeline, output_path)` (1 passe leve OpenCV com `VideoCapture` fechado em `finally`: detecta `cx, cy, bw, bh, in_corner, is_screen_recording` por segmento editado) |
| CRIAR | `vf-core/src/vf_core/mcp_common.py` | Helpers DRY opcionais para servidores MCP (`make_tool_guard`, `resolve_job_profile`, `load_job_transcript`) sem alterar assinaturas externas |
| EDITAR | `vf-core/pyproject.toml` e `vf-core/src/vf_core/__init__.py` | Atualizar versão para `"1.10.0"` e reexportar `PhraseMatch`, `locate_phrase`, `render_compact_script`, `sanitize_transcript_text`, `TimelineOccupancy`, `load_timeline_occupancy`, `SceneSegment`, `SceneMap`, `build_scene_map`, `load_scene_map`, `AudioEnvelope`, `load_audio_envelope` |
| EDITAR | `vf-core/src/vf_core/contracts.py` | (1) Adicionar `timing_source: Literal["whisper", "ctc"] = "whisper"` em `EditedWord`; (2) adicionar campos opcionais em `JobState`: `channel_profile: str = ""`, `source_transcript_path: str = ""`, `audio_envelope_path: str = ""`, `scene_map_path: str = ""`, `glossary: list[str] = Field(default_factory=list)`; (3) adicionar modelo `AudioEnvelope(BaseModel)` (`sample_rate: int = 16000`, `hop_ms: int = 10`, `noise_floor_db: float = -55.0`, `rms_db_10ms: list[float]`) |
| EDITAR | `vf-core/src/vf_core/transcript.py` | (1) Implementar `PhraseMatch(BaseModel)` (`query`, `matched_text`, `start_sec`, `end_sec`, `source_start_sec`, `source_end_sec`, `sentence_id`, `word_start_index`, `word_end_index`, `timing_source`, `score`) e `locate_phrase(transcript, query, *, near_sec=None, window_sec=None, max_matches=5, min_score=0.72) -> list[PhraseMatch]` (match exato normalizado via `fold_text` primeiro, depois janela deslizante com `SequenceMatcher`, suportando 1 palavra ou frase multi-sentença e retornando todas as ocorrências ordenadas por proximidade a `near_sec` ou cronologia); (2) implementar `render_compact_script(transcript, *, include_sentence_times=True) -> str` (texto limpo legível `[00:12] frase...` sem despejar timestamps por palavra, reduzindo tokens do LLM); (3) implementar `sanitize_transcript_text(transcript, *, glossary=(), replacements=None) -> EditedTranscript` corrigindo decimais quebrados (`5 .5` -> `5.5`, `2 ,2%` -> `2,2%`), espaços antes de pontuação e capitalização/grafia de termos do `glossary` via matching exato/fonético seguro (nunca alterando timestamps nem contagem de sentenças) |
| EDITAR | `vf-core/src/vf_core/envelope.py` e `vf-core/src/vf_core/cli.py` | (1) Em `envelope.py`, delegar cálculo de janelas de supressão `V3` para `timeline_occupancy.py` (mantendo comportamento idêntico); (2) em `cli.py`, adicionar subcomandos `locate-phrase <transcript_or_job_state> <query> [--near-sec] [--max-matches]` e `scene-map <job_state> [--output PATH]` |
| EDITAR | `vf-core/tests/{test_core_phase1_media,test_core_phase3_transcript_review_cli,test_core_phase4_envelope}.py` | Testar: retrocompatibilidade de `JobState` antigo sem novos campos; `locate_phrase` encontrando 1 palavra, frase de 4 palavras, frase cruzando duas sentenças e desempate por `near_sec`; `render_compact_script` compacto; `sanitize_transcript_text` colando `5 .5` -> `5.5`, `2 ,2%` -> `2,2%` e corrigindo `"antropic"` -> `"Anthropic"` preservando timestamps; `timeline_occupancy` bloqueando `V3` e `screen_recording`; `build_scene_map` sobre vídeo real sintético fechando handles e gravando `scene_map.json`; CLI `locate-phrase` |
| NÃO TOCAR | `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-audio/*`, `vf-shorts/*`, `vf-motion/*` | Pacotes irmãos tratados nas fases seguintes |

**Contratos e Invariantes:**

* **`locate_phrase` determinístico:** aceita `EditedTranscript`, caminho para `edited_transcript.json` ou caminho para `*_job_state.json`. Retorna `[]` se não houver match `>= min_score` (nunca alucina timestamp). Quando `near_sec` é fornecido e `window_sec` é positivo, prioriza ocorrências em `[near_sec - window_sec, near_sec + window_sec]`.
* **`SceneMap` (`scene_map.json`):** `is_screen_recording` é `True` quando o segmento apresenta facecam de canto (`in_corner=True` com `bw < 0.22`) OU alta densidade de bordas retangulares/texto de UI sem rosto central grande (`bw < 0.16` e razão de bordas horizontais/verticais típica de tela de computador); quando OpenCV não estiver instalado, falha de forma controlada (`CoreMediaError("opencv_unavailable")`) sem quebrar `vf-core` sem OpenCV.
* **Retrocompatibilidade estrita:** todos os campos novos de `JobState` e `EditedWord` possuem defaults válidos; nenhum teste ou JSON da `v2.11.0` quebra.

**Passos (ordem estrita):**

1. Ler todos os arquivos listados em `LER`.
2. Criar `vf-core/src/vf_core/{timeline_occupancy,scene_map,mcp_common}.py`.
3. Editar `pyproject.toml`, `__init__.py`, `contracts.py`, `transcript.py`, `envelope.py` e `cli.py`.
4. Atualizar os 3 arquivos de teste de `vf-core`.

**Edge Cases e Erros Previstos:**

* `locate_phrase` com query vazia ou apenas pontuação (`"..."`) -> retorna `[]` imediatamente.
* `sanitize_transcript_text` em sentença com `words=[]` -> higieniza `sentence.text` sem falhar.
* `load_audio_envelope` / `load_scene_map` quando o campo no `JobState` está vazio ou o arquivo não existe -> retorna `None` (nunca lança exceção bloqueante).

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-core && uv run ruff check src tests ../tools/configure_apis.py ../tools/vf_studio_setup.py && uv run pytest -q && uv run vf-core health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-core health` com `"ok": true`.

## Fase 2: `vf-cut` — Publicação Limpa no Barramento (CTC Embutido no `edited_transcript.json`, Preservação do `source_transcript`, `edited_audio_envelope.json` e `cut_locate_phrase`) [P0]

### TL;DR

Faz o `vf-cut` entregar dados completos e prontos para todos os outros MCPs sem quebrar `4.4.1` nem os testes existentes: preserva o `source_transcript.json` original (pré-decupagem) ao lado do `edited_transcript.json` (pós-decupagem com tempos CTC embutidos e `timing_source="ctc"`), exporta `edited_audio_envelope.json` (RMS 10 ms já calculado pelo `vf-cut`), grava `channel_profile` e `glossary` no `JobState` e adiciona a tool `cut_locate_phrase` para o agente localizar `clip_id` e `word_index` exatos de qualquer palavra/frase sem paginar JSON gigante.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-cut/src/vf_cut/{planner_reports,planner,mcp_server,cli}.py` | Inspecionar `build_edited_transcript`, geração do `JobState` em `_export_impl` e tools MCP |
| LER | `vf-cut/tests/{test_v44_bridge_and_kdenlive26,test_v45_cli_parity_health_and_gates}.py` | Conferir contratos de `edited_transcript.json`, `job_state.json` e contagem/nomes de tools |
| EDITAR | `vf-cut/src/vf_cut/planner_reports.py` | (1) Em `build_edited_transcript(plan, clips, *, aligned_clip_ids=None, glossary=None)`: marcar `timing_source="ctc"` em toda `EditedWord` pertencente a um `clip_id` presente em `plan.aligned_clip_ids` (mantendo `"whisper"` nos demais) e aplicar `vf_core.sanitize_transcript_text` sobre o texto pós-decupagem (preservando timestamps originais); (2) adicionar `build_source_transcript(plan, clips) -> EditedTranscript` preservando 100% do transcript original (pré-decupagem, com todos os clipes em tempo da fonte) para consulta/comparação; (3) adicionar `build_edited_audio_envelope(plan, rms_db_10ms) -> AudioEnvelope` mapeando o `rms_10ms.npy` já computado pelo `vf-cut` exatamente sobre os segmentos mantidos em `plan.segments` (10 ms por bin, com `noise_floor_db`) |
| EDITAR | `vf-cut/src/vf_cut/mcp_server.py` e `vf-cut/src/vf_cut/cli.py` | (1) Em `_export_impl`: salvar `<stem>_source_transcript.json` e `<stem>_audio_envelope.json` junto ao envelope e registrar `source_transcript_path`, `audio_envelope_path`, `glossary` (lido de `transcript.json`/`manifest.json`) e `channel_profile` (parâmetro opcional `channel_profile: str = ""` em `cut_export`) no `JobState`; (2) adicionar `_locate_phrase_impl(work_dir, query, *, near_sec=None, max_matches=5)` e expor como tool MCP `cut_locate_phrase` + subcomando CLI `locate-phrase`: busca no `transcript.json` (pré-decupagem) e retorna `clip_id`, `word_start_index`, `word_end_index`, `matched_text`, `source_start_sec`, `source_end_sec` e `numbered_words` do clipe (reduzindo tokens ao montar `trim_clips`/`excise_ranges`); (3) se `channel_profile` for passado em `cut_analyze`, mesclar `profile.default_glossary` no `glossary` automaticamente |
| EDITAR | `vf-cut/tests/{test_v44_bridge_and_kdenlive26,test_v45_cli_parity_health_and_gates}.py` | Testar: `cut_export(targets=["kdenlive"], channel_profile="bernardes_ai")` gravando `source_transcript_path`, `audio_envelope_path`, `channel_profile="bernardes_ai"` e `glossary` no `JobState`; `edited_transcript.json` contendo `timing_source == "ctc"` para clipes em `plan.aligned_clip_ids` e decimais higienizados (`5 .5` -> `5.5`); `source_transcript.json` preservando clipes descartados no tempo original; `edited_audio_envelope.json` com número de bins compatível com `plan.edited_duration_sec`; `cut_locate_phrase` devolvendo `clip_id`, `word_start_index`, `word_end_index` e `numbered_words` exatos |
| NÃO TOCAR | `vf-cut/src/vf_cut/{__init__,recut}.py`, `vf-cut/pyproject.toml`, `vf-cut/AGENTS.md`, `vf-cut/*.bat` | Fronteiras congeladas do `vf-cut` |

**Contratos e Invariantes:**

* **`vf-cut` compatibilidade estrita:** `vf_cut.__version__ == "4.4.1"`, `recut.py` continua isolado (zero import de `vf_core`), `AGENTS.md` e `*.bat` intactos, e 100% dos testes v1.1–v4.5 passando sem regressão.
* **Dois transcripts preservados:** `<stem>_source_transcript.json` guarda o vídeo bruto original (pré-cortes); `<stem>_edited_transcript.json` guarda o vídeo pós-decupagem já com tempos CTC embutidos e texto higienizado.
* **`edited_audio_envelope.json`:** `len(rms_db_10ms)` corresponde a `int(round(plan.edited_duration_sec * 100))` (`±2` bins) sem re-executar FFmpeg.

**Passos (ordem estrita):**

1. Ler todos os arquivos listados em `LER`.
2. Editar `vf-cut/src/vf_cut/{planner_reports,mcp_server,cli}.py`.
3. Atualizar os 2 arquivos de teste de `vf-cut`.

**Edge Cases e Erros Previstos:**

* `rms_10ms.npy` ausente num teste sintético que chama `_export_impl` direto -> `audio_envelope_path` fica `""` sem falhar o export.
* `cut_locate_phrase` com frase ausente -> retorna `{"ok": True, "matches": [], "count": 0}` sem erro.
* Teste existente em `test_phase4_nle_and_mcp.py` checando conjunto exato de nomes de tools MCP do `vf-cut` -> ler `test_phase4_nle_and_mcp.py` se houver falha e atualizar o conjunto esperado de forma explícita apenas para incluir `cut_locate_phrase`.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-cut && uv run ruff check src tests && uv run pytest -q && uv run vf-cut health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-cut health` com `"ok": true`.

## Fase 3: `vf-broll` v1.11 — Posicionamento por Frase (`anchor_phrase` + `broll_locate_phrase`), Proteção de Gravação de Tela (`scene_map`), Herança de `ChannelProfile`, Curadoria Visual (`broll_candidates.html`) e `mcp_common` [P0]

### TL;DR

Simplifica o fluxo do LLM no `vf-broll` permitindo posicionar B-rolls por palavra/frase (`anchor_phrase` resolvido via `vf_core.locate_phrase`) e expondo `broll_locate_phrase`, impede B-roll de tapar gravações de tela lendo `scene_map.json`, herda defaults de `JobState.channel_profile`, gera `broll_candidates.html` com miniaturas dos top-3 candidatos por slot para curadoria visual rápida e adota `vf_core.mcp_common`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-broll/src/vf_broll/{models,slot_selector,providers,pipeline,mcp_server,cli,__init__}.py`, `vf-broll/pyproject.toml` e `vf-broll/{AGENTS,README}.md` | Inspecionar `BrollPlacement`, `suggest_broll_slots`, `search_broll_batch`, `apply_broll_project` e `mcp_server.py` |
| LER | `vf-broll/tests/test_broll_phase{1_providers_and_motion,2_kdenlive_e2e,3_mcp_cli_setup}.py` | Conferir asserções existentes e contagem de tools MCP |
| EDITAR | `vf-broll/pyproject.toml` e `vf-broll/src/vf_broll/__init__.py` | Atualizar versão para `"1.11.0"` |
| EDITAR | `vf-broll/src/vf_broll/models.py` | Em `BrollPlacement`: adicionar `anchor_phrase: str = ""` (opcional) e `duration_sec: float |
| EDITAR | `vf-broll/src/vf_broll/slot_selector.py` | (1) Aceitar `scene_map: SceneMap |
| EDITAR | `vf-broll/src/vf_broll/providers.py` | Em `search_broll_batch`: gerar arquivo offline `<output_dir>/broll_candidates.html` exibindo, para cada query/slot do lote, os top-3 candidatos lado a lado com miniatura/preview local, título, provedor, resolução, duração, licença e `candidate_id` clicável para copiar, retornando `"candidates_html_path"` no resultado |
| EDITAR | `vf-broll/src/vf_broll/pipeline.py` | (1) Em `apply_broll_project`: carregar `ChannelProfile` de `JobState.channel_profile` (se presente) herdando `local_broll_dir`; (2) para todo `BrollPlacement` com `anchor_phrase` preenchido, resolver posição exata via `vf_core.locate_phrase(transcript, placement.anchor_phrase, near_sec=placement.start_sec or None, window_sec=30.0)` aplicando `pre_roll_sec=0.15` (respeitando `start_sec >= sentence.edited_start_sec`) e duração `placement.duration_sec` (ou `3.2 s` default), registrando `meta["anchor_phrase"]` e `meta["anchor_resolved_sec"]`; (3) se `scene_map` existir e `avoid_screen_recording=True`, avisar (`"broll_over_screen_recording"`) se algum placement explícito cair sobre tela ativa |
| EDITAR | `vf-broll/src/vf_broll/{mcp_server,cli}.py`, `vf-broll/AGENTS.md` e `vf-broll/README.md` | (1) Adotar `vf_core.mcp_common` em `mcp_server.py`; (2) herdar `broll_min_duration_sec`, `broll_max_duration_sec`, `local_broll_dir` do `JobState.channel_profile` em `broll_suggest_slots`/`broll_search`/`broll_search_batch`; (3) adicionar 9ª tool MCP `broll_locate_phrase(job_state_path, query, near_sec=None, max_matches=5)` + subcomando CLI `locate-phrase`; (4) atualizar docs para `v1.11.0` (`AGENTS.md <= 60` linhas, `MCP (9 tools)`) |
| EDITAR | `vf-broll/tests/test_broll_phase{1_providers_and_motion,2_kdenlive_e2e,3_mcp_cli_setup}.py` | Testar: `suggest_broll_slots` pulando janela `is_screen_recording=True` de `scene_map`; `apply_broll_project` resolvendo `BrollPlacement(anchor_phrase="inteligência artificial", candidate_id=...)` sem `start_sec`/`end_sec` manuais para a posição exata no transcript; `search_broll_batch` gerando `broll_candidates.html` válido; `broll_locate_phrase` retornando timestamps exatos; herança de `JobState.channel_profile`; contagem de `9` tools MCP |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-audio/*`, `vf-shorts/*`, `vf-motion/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **Posicionamento por frase (zero matemática manual de tempo para o LLM):** `BrollPlacement(candidate_id="...", anchor_phrase="...", duration_sec=3.5)` posiciona o B-roll exatamente sobre a frase falada via `vf_core.locate_phrase`. Se `anchor_phrase` não casar no transcript e `start_sec`/`end_sec` forem ambos ausentes/inválidos, falha fail-closed (`ValueError("broll_anchor_phrase_not_found")`).
* **Proteção de tela:** com `scene_map.json` presente e `avoid_screen_recording=True`, nenhum slot sugerido por `suggest_broll_slots` intersecta segmentos marcados `is_screen_recording=True`.
* **Retrocompatibilidade:** `BrollPlacement` com `start_sec` e `end_sec` explícitos sem `anchor_phrase` continua funcionando idêntico.

**Passos (ordem estrita):**

1. Ler todos os arquivos listados em `LER`.
2. Editar `pyproject.toml`, `__init__.py`, `models.py`, `slot_selector.py`, `providers.py`, `pipeline.py`, `mcp_server.py`, `cli.py`, `AGENTS.md` e `README.md`.
3. Atualizar os 3 arquivos de teste de `vf-broll`.

**Edge Cases e Erros Previstos:**

* Vídeo 100% gravação de tela (`is_screen_recording=True` em todos os segmentos) -> `suggest_broll_slots` retorna `slots=[]` com warning `"broll_all_segments_screen_recording"` (usuário pode passar `avoid_screen_recording=False` se quiser cobrir a tela).
* `broll_candidates.html` com candidatos cujo título contém `<script>` ou caracteres CJK/emoji -> escapado com `html.escape` e salvo em UTF-8.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-broll && uv run ruff check src tests && uv run pytest -q && uv run vf-broll health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-broll health` com `"ok": true`.

## Fase 4: `vf-motion` v1.10 — 4 Templates Técnicos (`code_block`, `terminal_command`, `architecture_flow`, `prompt_card`), Posicionamento Consciente do Rosto (`scene_map`), `locate_phrase` e Fix Timeout `subject_matte` [P0]

### TL;DR

Eleva a qualidade visual para canais técnicos de IA: adiciona 4 templates HTML com alfa VP9a real e tipografia legível (`code_block`, `terminal_command`, `architecture_flow`, `prompt_card`), posiciona automaticamente cards laterais no lado oposto ao rosto via `scene_map.json`, unifica `anchor_text` com `vf_core.locate_phrase` + herança de `ChannelProfile`, expõe `motion_locate_phrase` e corrige o shutdown não-bloqueante do executor no timeout de `subject_matte.py`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-motion/src/vf_motion/{models,templates,pipeline,subject_matte,mcp_server,cli,__init__}.py`, `vf-motion/pyproject.toml` e `vf-motion/{AGENTS,README}.md` | Inspecionar `TEMPLATES`, `TEMPLATE_SCREEN_ZONES`, `compute_min_readable_duration`, `_resolve_anchor_start`, `_create_session` e `mcp_server.py` |
| LER | `vf-motion/tests/test_motion_phase{1_templates_and_render,2_kdenlive_and_mcp}.py` | Conferir asserções de contagem de templates, zonas, render alfa e tools MCP |
| EDITAR | `vf-motion/pyproject.toml` e `vf-motion/src/vf_motion/__init__.py` | Atualizar versão para `"1.10.0"` |
| EDITAR | `vf-motion/src/vf_motion/templates.py` e `vf-motion/src/vf_motion/models.py` | (1) Adicionar 4 novos templates em `TEMPLATES` e `TEMPLATE_SCREEN_ZONES` (total: 16 templates): `code_block` (título + linguagem + linhas de código monospace `>= 28px` + destaque opcional em `highlight_lines`, zona `"center"`, piso `6.5 s`), `terminal_command` (prompt `$ comando` + até 5 linhas de output colorido `>= 28px`, zona `"center"`, piso `5.5 s`), `architecture_flow` (3 a 5 nós conectados por setas SVG animadas, rótulos `>= 28px`, zona `"center"`, piso `6.5 s`), `prompt_card` (rótulo `PROMPT` + texto do prompt `>= 32px` + badge de modelo/parâmetro opcional, zona `"center"`, piso `5.5 s`); (2) todos os 4 templates seguem variáveis CSS do `BrandTheme` (`--vf-accent`, `--vf-bg`, etc.), fundo `rgba(10, 15, 28, 0.94)`, `background: transparent !important` no body e `font-size >= 26px` em todo texto; (3) atualizar `compute_min_readable_duration` para incluir os 4 novos templates; (4) em `MotionPlacement`, permitir `start_sec: float = 0.0` e `end_sec: float = 0.0` quando `anchor_text` for fornecido (derivando `end_sec = start_sec + compute_min_readable_duration(...)` automaticamente) |
| EDITAR | `vf-motion/src/vf_motion/subject_matte.py` | Em `_create_session()` / wrapper de timeout: usar `executor.shutdown(wait=False, cancel_futures=True)` no bloco `finally` após timeout para impedir travamento do worker caso `rembg`/ONNX demore além do deadline |
| EDITAR | `vf-motion/src/vf_motion/pipeline.py` | (1) Substituir busca ad-hoc de `anchor_text` por `vf_core.locate_phrase(transcript, placement.anchor_text, near_sec=placement.start_sec or None, window_sec=25.0 if placement.start_sec > 0 else None)` (DRY + suporte multi-sentença); (2) herdar `theme` de `JobState.channel_profile` quando `theme` e `theme_path` não forem passados; (3) ler `scene_map.json` (se presente em `JobState`): para `callout_box` e `bullet_checklist` sem `position` explícito, escolher automaticamente o lado oposto ao rosto no segmento (`cx < 0.45` -> `"right"`, `cx > 0.55` -> `"left"`); para `text_behind` fallback sem matte, reusar `(cy, bh)` do `scene_map.json` evitando re-abrir o vídeo com OpenCV |
| EDITAR | `vf-motion/src/vf_motion/{mcp_server,cli}.py`, `vf-motion/AGENTS.md` e `vf-motion/README.md` | (1) Adotar `vf_core.mcp_common`; (2) adicionar tool MCP `motion_locate_phrase(job_state_path, query, near_sec=None, max_matches=5)` + subcomando CLI `locate-phrase`; (3) atualizar docs para `v1.10.0` (`16` templates, `AGENTS.md <= 60` linhas) |
| EDITAR | `vf-motion/tests/test_motion_phase{1_templates_and_render,2_kdenlive_and_mcp}.py` | Testar: `render_template` nos 4 novos templates (`code_block`, `terminal_command`, `architecture_flow`, `prompt_card`) verificando `font-size >= 26px` e `compute_min_readable_duration`; render real em `.webm` de `terminal_command` ou `architecture_flow` provando `probe_webm_has_alpha == True`; `apply_motion_project` posicionando `bullet_checklist` no lado direito quando `scene_map.json` indica rosto em `cx=0.25`; `MotionPlacement(kind="graphic", template="prompt_card", anchor_text="...", params=...)` sem `start_sec`/`end_sec` resolvendo automaticamente pelo transcript + tempo mínimo de leitura; herança de `JobState.channel_profile`; `motion_locate_phrase` |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-audio/*`, `vf-shorts/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **16 templates com alfa VP9a real:** todos os 4 novos templates respeitam o piso tipográfico `>= 26px`, `background: transparent !important` e produzem `.webm` validado por `probe_webm_has_alpha == True`.
* **Posicionamento consciente do rosto:** quando `params` já contém `position` explícito, o valor explícito vence; apenas quando omitido usa `scene_map.json` para ir para o lado oposto do rosto.
* **Zero duplicação de código de busca de frase:** toda resolução de `anchor_text` passa por `vf_core.locate_phrase`.

**Passos (ordem estrita):**

1. Ler todos os arquivos listados em `LER`.
2. Editar `pyproject.toml`, `__init__.py`, `models.py`, `templates.py`, `subject_matte.py`, `pipeline.py`, `mcp_server.py`, `cli.py`, `AGENTS.md` e `README.md`.
3. Atualizar os 2 arquivos de teste de `vf-motion`.

**Edge Cases e Erros Previstos:**

* `architecture_flow` com `nodes=[]` -> cai em fallback seguro de 2 nós mínimos ou erro fail-closed limpo (zero divisão por zero no layout SVG).
* `code_block` com código contendo `<tag>`, `&` e `{}` -> 100% escapado com `html.escape` para nunca quebrar o DOM.
* `scene_map.json` ausente -> `callout_box` e `bullet_checklist` mantêm exatamente a posição padrão da `v2.11.0`.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-motion && uv run ruff check src tests && uv run pytest -q && uv run vf-motion health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-motion health` com `"ok": true`.

## Fase 5: `vf-audio` v1.11 + `vf-captions` v1.11 — Consumo Direto do Barramento (`edited_audio_envelope.json`, `timeline_occupancy`, `ChannelProfile` e CTC Direto no `edited_transcript.json`) [P1]

### TL;DR

Conecta `vf-audio` e `vf-captions` diretamente ao barramento do `JobState`, eliminando trabalho duplicado: `vf-audio` herda `ChannelProfile`, usa `edited_audio_envelope.json` para ducking físico em pausas reais e consulta `vf_core.timeline_occupancy` nos cues; `vf-captions` reconhece palavras já alinhadas (`timing_source == "ctc"`) diretamente no `edited_transcript.json`, usa `edited_audio_envelope.json` para clamp instantâneo sem re-extrair WAV, usa `vf_core.timeline_occupancy` na anticolisão `smart` e ambos adotam `vf_core.mcp_common`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-audio/src/vf_audio/{ducking,cues,pipeline,mcp_server,__init__}.py`, `vf-audio/pyproject.toml` e `vf-audio/{AGENTS,README}.md` | Inspecionar `build_ducking_keyframes`, `_v3_suppression_windows`, `apply_audio_project` e `mcp_server.py` |
| LER | `vf-captions/src/vf_captions/{aligner,pipeline,mcp_server,__init__}.py`, `vf-captions/pyproject.toml` e `vf-captions/{AGENTS,README}.md` | Inspecionar reuso CTC, `clamp_chunks_to_edited_audio`, carregamento de janelas bloqueadas e `mcp_server.py` |
| LER | `vf-audio/tests/test_audio_phase{2_ducking_and_cues,3_kdenlive_e2e}.py` e `vf-captions/tests/{test_captions_sync_fix,test_captions_styles_and_smart}.py` | Conferir asserções existentes antes de editar |
| EDITAR | `vf-audio/pyproject.toml`, `vf-audio/src/vf_audio/__init__.py`, `vf-captions/pyproject.toml` e `vf-captions/src/vf_captions/__init__.py` | Atualizar versões para `vf-audio "1.11.0"` e `vf-captions "1.11.0"` |
| EDITAR | `vf-audio/src/vf_audio/{ducking,cues,pipeline,mcp_server}.py` | (1) Em `ducking.py`: aceitar `audio_envelope: AudioEnvelope |
| EDITAR | `vf-captions/src/vf_captions/{aligner,pipeline,mcp_server}.py` | (1) Em `aligner.py`: antes de procurar `aligned_words.json` ou rodar wav2vec2, verificar se todas as palavras da sentença já possuem `word.timing_source == "ctc"` diretamente no `EditedTranscript` — se sim, contabilizar como reutilizado (`reused_cut_alignments += 1`) com custo zero de GPU/CPU!; (2) em `pipeline.py`: quando `dialogue_a1_norm.wav` não existir mas `JobState.audio_envelope_path` existir, usar `AudioEnvelope.rms_db_10ms` diretamente no clamp acústico sem extrair WAV do vídeo; delegar coleta de janelas ocupadas (`V2`/`V3`) em `caption_mode="smart"` para `vf_core.timeline_occupancy`; herdar `JobState.channel_profile` automaticamente quando `channel_profile == ""`; (3) em `mcp_server.py`: adotar `vf_core.mcp_common` |
| EDITAR | `vf-audio/{AGENTS,README}.md` e `vf-captions/{AGENTS,README}.md` | Atualizar docs para `v1.11.0` (`AGENTS.md <= 60` linhas) |
| EDITAR | `vf-audio/tests/test_audio_phase{2_ducking_and_cues,3_kdenlive_e2e}.py` e `vf-captions/tests/{test_captions_sync_fix,test_captions_styles_and_smart}.py` | Testar: `vf-audio` herdando `voice_polish="broadcast"` de `JobState.channel_profile` e usando `edited_audio_envelope.json` no ducking; `vf-captions` reutilizando sentenças com `word.timing_source == "ctc"` diretamente do `edited_transcript.json` sem disparar wav2vec2 (`reused_cut_alignments == len(sentences)`); clamp acústico usando `edited_audio_envelope.json` sem extrair WAV; herança automática de `JobState.channel_profile` no `vf-captions`; isolamento AST (`0` imports de `vf_cut` em `vf-captions`) mantido |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-broll/*`, `vf-shorts/*`, `vf-motion/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **Precedência de parâmetros:** valor passado explicitamente na chamada MCP/CLI sempre vence sobre `JobState.channel_profile`, que vence sobre o default do pacote.
* **Reuso CTC zero-custo:** palavras com `timing_source == "ctc"` no `edited_transcript.json` não disparam modelo wav2vec2 no `vf-captions`.
* **Isolamento AST mantido:** `0` imports de `vf_cut` em `vf-captions/src/vf_captions/`.

**Passos (ordem estrita):**

1. Ler todos os arquivos listados em `LER`.
2. Editar `vf-audio` (`pyproject.toml`, `__init__.py`, `ducking.py`, `cues.py`, `pipeline.py`, `mcp_server.py`, `AGENTS.md`, `README.md`).
3. Editar `vf-captions` (`pyproject.toml`, `__init__.py`, `aligner.py`, `pipeline.py`, `mcp_server.py`, `AGENTS.md`, `README.md`).
4. Atualizar os arquivos de teste listados.

**Edge Cases e Erros Previstos:**

* `JobState` antigo (sem `channel_profile` nem `audio_envelope_path`) -> comportamento 100% idêntico à `v2.11.0`.
* `edited_audio_envelope.json` com `rms_db_10ms=[]` -> ignorado com fallback limpo para intervalos de fala/WAV.

**Validação (PASS/FAIL):**

* **Comando:** `(cd vf-audio && uv run ruff check src tests && uv run pytest -q && uv run vf-audio health) && (cd vf-captions && uv run ruff check src tests && uv run pytest -q && uv run vf-captions health)`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` em `vf-audio` e `vf-captions` e ambos os `health` com `"ok": true`.

## Fase 6: `vf-shorts` v1.8 + `vf-core` Ferramentas de Canal (`fetch-assets`, `extract-thumbnails`, `SHORTS_UPLOAD.md`) [P1]

### TL;DR

Conecta `vf-shorts` ao `scene_map.json` (reutilizando detecção de rosto/tela sem re-varrer OpenCV), propaga `timing_source="ctc"` no transcript do Short, gera `SHORTS_UPLOAD.md` pronto para publicação, cria o extrator de frames para Thumbnail (`vf-core extract-thumbnails`, linkado no `dashboard.html`) e cria o utilitário opt-in `tools/fetch_assets.py` + `baixar_assets.bat` para baixar `u2net_human_seg.onnx` e estruturar `~/.vf-studio/approved/{sfx,music,broll}`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-shorts/src/vf_shorts/{face_tracker,pipeline,mcp_server,__init__}.py`, `vf-shorts/pyproject.toml` e `vf-shorts/{AGENTS,README}.md` | Inspecionar tracking, fatiamento do transcript do Short e criação do projeto |
| LER | `vf-core/src/vf_core/{qa_sheet,workspace,cli}.py` e `vf-shorts/tests/test_shorts_phase{1_hooks_and_tracker,2_kdenlive_e2e}.py` | Inspecionar `qa_sheet.py`, `dashboard.html` e testes existentes |
| CRIAR | `tools/fetch_assets.py`, `baixar_assets.bat` e `vf-core/tests/test_fetch_assets.py` | Utilitário CLI 100% opt-in: `--init-approved` (cria `~/.vf-studio/approved/{sfx,music,broll}` com `LEIA-ME.txt`), `--fetch-matte` (baixa `u2net_human_seg.onnx` no cache do `rembg`/`U2NET_HOME` com validação de tamanho/SHA e escrita atômica) e `--status` (mostra contagem das 3 pastas `approved/` + status do `u2net_human_seg.onnx`) |
| EDITAR | `vf-shorts/pyproject.toml` e `vf-shorts/src/vf_shorts/__init__.py` | Atualizar versão para `"1.8.0"` |
| EDITAR | `vf-shorts/src/vf_shorts/pipeline.py` e `vf-shorts/src/vf_shorts/mcp_server.py` | (1) Em `create_short_project`: herdar `speaker_x_hint` e `channel_profile` do `JobState`; quando `scene_map.json` existir no `JobState`, reutilizar as medições de rosto/tela (`cx, cy, bw, bh, in_corner`) dos segmentos correspondentes (evitando re-rodar OpenCV nos segmentos já cobertos); (2) ao fatiar `edited_transcript.json` para o Short, preservar `word.timing_source` (`"ctc"`) em todas as palavras fatiadas (garantindo reuso imediato de CTC no `vf-captions` do Short); (3) gerar `<short_dir>/SHORTS_UPLOAD.md` (título sugerido baseado no gancho, descrição curta, layout, janela editada, duração e hashtags básicas); (4) adotar `vf_core.mcp_common` em `mcp_server.py` |
| EDITAR | `vf-core/src/vf_core/{qa_sheet,workspace,cli}.py` | (1) Em `qa_sheet.py`, adicionar `extract_thumbnail_candidates(kdenlive_or_video_path, output_dir, *, job_state_path=None, count=5) -> dict[str, Any]`: amostra frames candidatos (evitando janelas `V2`/`V3` e `is_screen_recording` quando `job_state_path` for fornecido), pontua nitidez via variância de Laplaciano + iluminação equilibrada + presença de rosto frontal (se OpenCV disponível, com fallback limpo por nitidez), salva os top-`count` PNGs `1920x1080` em `<output_dir>/thumbnails/thumb_01.png..` + `thumbnails_sheet.png`; (2) em `workspace.py:build_project_dashboard_html`, linkar `thumbnails/thumbnails_sheet.png` e `*/SHORTS_UPLOAD.md` quando existirem; (3) em `cli.py`, adicionar subcomando `extract-thumbnails <video_or_kdenlive> <output_dir> [--job-state PATH] [--count 5]` |
| EDITAR | `vf-shorts/{AGENTS,README}.md` | Atualizar docs para `v1.8.0` (`AGENTS.md <= 60` linhas) |
| EDITAR | `vf-shorts/tests/test_shorts_phase2_kdenlive_e2e.py` e `vf-core/tests/test_core_phase6_themes_env_workspace.py` | Testar: `create_short_project` reutilizando `scene_map.json` sem disparar OpenCV (verificado via contador de chamadas) e preservando `timing_source == "ctc"` no transcript fatiado + gerando `SHORTS_UPLOAD.md`; `extract_thumbnail_candidates` gerando `thumb_01.png` + `thumbnails_sheet.png` sobre vídeo real sintético e linkado no `dashboard.html`; `tools/fetch_assets.py --init-approved --status` (e `--fetch-matte` com `http_get_fn` simulado em `test_fetch_assets.py`, sem download real em teste unitário) |
| NÃO TOCAR | `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-audio/*`, `vf-motion/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **`tools/fetch_assets.py`:** nunca executa downloads automáticos em `--status` ou `--init-approved`; `--fetch-matte` só baixa quando explicitamente solicitado, usando arquivo temporário com UUID + `replace_file_atomic` (zero arquivo parcial).
* **`extract_thumbnail_candidates`:** nunca gera `.mp4`; grava apenas PNGs em `<output_dir>/thumbnails/` e retorna `{"ok": True, "thumbnails": list[str], "sheet_path": str}`.
* **Reuso `scene_map.json` em `vf-shorts`:** se `scene_map.json` não existir no `JobState`, cai automaticamente no tracker Haar por segmento existente (zero regressão).

**Passos (ordem estrita):**

1. Ler todos os arquivos listados em `LER`.
2. Criar `tools/fetch_assets.py`, `baixar_assets.bat` e `vf-core/tests/test_fetch_assets.py`.
3. Editar `vf-shorts` (`pyproject.toml`, `__init__.py`, `pipeline.py`, `mcp_server.py`, `AGENTS.md`, `README.md`).
4. Editar `vf-core/src/vf_core/{qa_sheet,workspace,cli}.py`.
5. Atualizar `vf-shorts/tests/test_shorts_phase2_kdenlive_e2e.py` e `vf-core/tests/test_core_phase6_themes_env_workspace.py`.

**Edge Cases e Erros Previstos:**

* `extract_thumbnail_candidates` em vídeo muito curto (`< 2 s`) com `count=5` -> clampa ao número real de frames disponíveis sem crash nem duplicatas.
* `tools/fetch_assets.py --fetch-matte` quando `u2net_human_seg.onnx` já existe e tem tamanho válido (`> 1 MB`) -> pula download e reporta `"status": "already_cached"` (exceto com `--force`).

**Validação (PASS/FAIL):**

* **Comando:** `(cd vf-core && uv run ruff check src tests ../tools/configure_apis.py ../tools/vf_studio_setup.py ../tools/fetch_assets.py && uv run pytest -q && uv run vf-core health) && (cd vf-shorts && uv run ruff check src tests && uv run pytest -q && uv run vf-shorts health)`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` em `vf-core` e `vf-shorts` e ambos os `health` com `"ok": true`.

## Fase 7: Consolidação `vf-studio` v2.12.0 — Receitas Simplificadas (`locate_phrase` + `scene-map` + `channel_profile`), Docs, Limpeza de Planos e Validação Global [P1]

### TL;DR

Atualiza as receitas para o fluxo leve de baixo consumo de contexto (`channel_profile` 1 vez no `JobState`, `vf-core scene-map`, `locate_phrase`/`anchor_phrase`/`anchor_text`, 4 templates técnicos, `extract-thumbnails`, `baixar_assets.bat`), sincroniza docs e wrappers `.bat` fora de `vf-cut` para `v2.12.0`, remove `PLAN-vf-studio-v2.11.0.md` se presente e executa a validação global nos 7 pacotes.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `recipes/{decupar,youtube,shorts,teste_completo}.md`, `docs/{CHANNELS,MIDIA_APROVADA}.md`, `README.md`, `instalar_vf_studio.bat`, `preparar_pasta_vf_studio.bat` | Conferir estado atual das receitas, docs e instaladores |
| LER | `vf-core/tests/test_studio_setup.py`, `vf-cut/tests/{test_v42_windows_ctc_and_editorial_fixes,test_v34_gate_guards_caches_and_bats}.py` | Confirmar todas as asserções contratuais antes de editar |
| EDITAR | `recipes/{decupar,youtube,shorts,teste_completo}.md` | Atualizar para `v2.12.0`: (1) `vf-cut` com `channel_profile` opcional + `align_scope="all_kept"` + `cut_locate_phrase` para trims cirúrgicos sem paginar JSON gigante; (2) após `cut_export`, rodar `vf-core scene-map <job_state>` 1 única vez (alimentando `vf-broll`, `vf-motion` e `vf-shorts`); (3) no `vf-broll` e `vf-motion`, instruir o agente a escolher palavras no texto limpo e usar `anchor_phrase` / `anchor_text` / `*_locate_phrase` (evitando erro de sincronia e excesso de tokens), citando `broll_candidates.html` e os 16 templates (incluindo `code_block`, `terminal_command`, `architecture_flow`, `prompt_card`); (4) na finalização, adicionar `vf-core extract-thumbnails` antes de `vf-core dashboard` |
| EDITAR | `docs/{CHANNELS,MIDIA_APROVADA}.md`, `README.md`, `instalar_vf_studio.bat`, `preparar_pasta_vf_studio.bat`, `vf-core/{README.md,instalar_vf_core.bat,preparar_pasta_vf_core.bat}`, `vf-captions/{instalar_vf_captions.bat,preparar_pasta_vf_captions.bat}`, `vf-broll/{instalar_vf_broll.bat,preparar_pasta_vf_broll.bat}`, `vf-audio/{instalar_vf_audio.bat,preparar_pasta_vf_audio.bat}`, `vf-shorts/{instalar_vf_shorts.bat,preparar_pasta_vf_shorts.bat}`, `vf-motion/{instalar_vf_motion.bat,preparar_pasta_vf_motion.bat}` | Sincronizar versões para `vf-studio v2.12.0` (`vf-core 1.10.0`, `vf-cut 4.4.1`, `vf-captions 1.11.0`, `vf-broll 1.11.0`, `vf-audio 1.11.0`, `vf-shorts 1.8.0`, `vf-motion 1.10.0`), documentar `baixar_assets.bat`, `scene-map`, `locate-phrase`, `extract-thumbnails` e herança de `ChannelProfile` via `JobState`, preservando 100% das guardas exigidas pelos testes do `vf-cut` |
| EDITAR | `vf-core/tests/test_studio_setup.py` | Validar existência de `baixar_assets.bat` e `tools/fetch_assets.py`; validar em `recipes/teste_completo.md` a presença de `scene-map`, `locate_phrase` (ou `anchor_phrase`), `extract-thumbnails` e ausência de `PLAN-vf-studio-v2.11.0.md` na raiz |
| REMOVER | `PLAN-vf-studio-v2.11.0.md` | Remover se existir na raiz após confirmar ausência de referências em `*/tests/` |
| NÃO TOCAR | `vf-cut/*` | Protegido pelos testes contratuais do `vf-cut` |

**Contratos e Invariantes:**

* Todo `AGENTS.md` editado nos pacotes permanece `<= 60` linhas.
* `instalar_vf_studio.bat` e `preparar_pasta_vf_studio.bat` preservam 100% das strings exigidas por `vf-cut/tests/test_v42_windows_ctc_and_editorial_fixes.py` e `test_v34_gate_guards_caches_and_bats.py`.
* Zero código existente removido sem substituição validada pelos testes dos 7 pacotes.

**Passos (ordem estrita):**

1. Ler todos os arquivos listados em `LER`.
2. Verificar se `PLAN-vf-studio-v2.11.0.md` existe na raiz e não é referenciado em `*/tests/`; remover se existir.
3. Editar `recipes/`, `docs/`, `README.md`, instaladores/wrappers `.bat` (fora `vf-cut`) e `vf-core/tests/test_studio_setup.py`.
4. Executar a validação global nos 7 pacotes + `tools/`.

**Edge Cases e Erros Previstos:**

* Teste de contrato em pacote irmão checando string específica em `.bat` ou `recipes/teste_completo.md` -> rodar a suíte completa nos 7 pacotes ao final para comprovar `0` regressões.

**Validação (PASS/FAIL):**

* **Comando:**
```bash
(cd vf-core && uv run ruff check src tests ../tools/configure_apis.py ../tools/vf_studio_setup.py ../tools/fetch_assets.py && uv run pytest -q && uv run vf-core health) && (cd vf-cut && uv run ruff check src tests && uv run pytest -q && uv run vf-cut health) && (cd vf-captions && uv run ruff check src tests && uv run pytest -q && uv run vf-captions health) && (cd vf-broll && uv run ruff check src tests && uv run pytest -q && uv run vf-broll health) && (cd vf-audio && uv run ruff check src tests && uv run pytest -q && uv run vf-audio health) && (cd vf-shorts && uv run ruff check src tests && uv run pytest -q && uv run vf-shorts health) && (cd vf-motion && uv run ruff check src tests && uv run pytest -q && uv run vf-motion health)

```


* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` nos 7 pacotes (`vf-core`, `vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`, `vf-shorts`, `vf-motion`) e todos os `health` retornando `"ok": true`.
