## TL;DR

* **Objetivo:** Aplicar o hotfix `vf-studio v2.12.1` fechando as pendências da `v2.12.0`: extra `vision` (`opencv-python-headless`) no `vf-core` + `mcp_registry.json` para `vf-core scene-map` standalone, cache do `CascadeClassifier` e filtro `blocked` no thumbnail `.kdenlive`, auditoria/completude das 3 linhas truncadas nas Fases 3 e 5 (`vf-broll` e `vf-audio`), exposição de `render_compact_script` (`vf-core script` + `<stem>_edited_script.txt`), `which="edited"|"source"` em `locate_phrase`, `shorts_locate_phrase` + `make_tool_guard` em `vf-shorts`, `align_scope="all_kept"` em `recipes/decupar.md`, correção de docs/wrappers e limpeza de `PLAN-vf-studio-v2.12.0.md`.
* **Plano:** 2 fases em ordem sequencial (`Fase 1` -> `Fase 2`).
* **Critério global de pronto:** `ruff check src tests` e `pytest -q` com exit code `0` e `0 failed` nos 7 pacotes (`vf-core`, `vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`, `vf-shorts`, `vf-motion`) + `tools/{configure_apis,vf_studio_setup,fetch_assets}.py`, todos os `health` retornando `"ok": true`, `repomix` atualizado e fluxo de release da `v2.12.1` concluído com PASS.

## Protocolo de Execução (OpenCode | DeepSeek V4.1 Flash 1017)

* Execute 1 fase por sessão limpa, respeitando estritamente a ordem numérica (`Fase 1` -> `Fase 2`).
* Leia SOMENTE os arquivos listados em `LER` e `EDITAR` da fase atual antes de editar.
* **Preservação obrigatória (zero destruição):** todas as mudanças são aditivas e retrocompatíveis. Não remova funções públicas, campos legados, exportadores existentes nem testes anteriores.
* **Proibido:** tocar arquivos fora da lista; importar pacotes irmãos entre si (apenas dependência unidirecional em `vf-core`); importar `vf_cut` em `vf-core` ou `vf-captions`; importar `vf_core` em `tools/vf_studio_setup.py`; alterar `vf-cut/src/vf_cut/{__init__,recut}.py`, `vf-cut/pyproject.toml`, `vf-cut/AGENTS.md` ou `vf-cut/*.bat`; colocar `@lru_cache` em `find_ffmpeg`, `find_ffprobe`, `find_melt` ou `find_windows_browser`; truncar código (`...`, `TODO`, `pass`, placeholders); silenciar exceções; desativar, pular ou enfraquecer testes/linters; adicionar dependências além de `opencv-python-headless` no extra `vision` do `vf-core`; implementar síntese procedural de áudio/SFX/música ou mídia fake em `src/`; mockar `ffmpeg`/`ffprobe`/`melt` nos testes de mídia (HTTP em testes unitários usa `httpx.MockTransport`); gerar `.mp4` automaticamente fora das tools `*_render`; escrever a flag NVENC proibida com underscore sob `src/`; tocar no `opencode.json` global (`~/.config/opencode/` ou `%APPDATA%\opencode`).
* **Qualidade obrigatória no escopo tocado:** funções curtas e coesas, *early returns*, DRY, tipagem estrita, remoção de código morto e imports não usados.
* **Circuit Breaker:** Execute a validação exata ao final da fase. Em falha, faça no máximo 2 tentativas de correção focada. Persistindo o erro, PARE imediatamente e retorne: arquivo, linha, causa provável e output bruto do erro.

## Fase 1: `vf-core` v1.10.1 (`[vision]` + `qa_sheet`/`scene_map`) + Auditoria e Fechamento `vf-broll` v1.11.1 e `vf-audio` v1.11.1 [P0]

### TL;DR

Habilita `vf-core scene-map` standalone via extra `vision` (`opencv-python-headless`) no `vf-core` e `mcp_registry.json`, cacheia o classificador Haar em `scene_map.py`/`qa_sheet.py`, aplica o filtro `blocked` na variante `.kdenlive` de `extract_thumbnail_candidates`, e audita/completa os requisitos das linhas truncadas da `v2.12.0` em `vf-broll` e `vf-audio`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-core/pyproject.toml`, `vf-core/src/vf_core/{__init__,scene_map,qa_sheet}.py`, `mcp_registry.json` | Inspecionar extras atuais do `vf-core`, `CascadeClassifier` e variante `.kdenlive` de `extract_thumbnail_candidates` |
| LER | `vf-broll/pyproject.toml`, `vf-broll/src/vf_broll/{__init__,models,slot_selector}.py` | Auditar o que foi realmente implementado após truncamento de tabela na Fase 3 da `v2.12.0` |
| LER | `vf-audio/pyproject.toml`, `vf-audio/src/vf_audio/{__init__,ducking,cues,pipeline,mcp_server}.py` | Auditar o que foi realmente implementado após truncamento de tabela na Fase 5 da `v2.12.0` |
| LER | `vf-core/tests/test_core_phase6_themes_env_workspace.py`, `vf-broll/tests/test_broll_phase{1_providers_and_motion,2_kdenlive_e2e}.py`, `vf-audio/tests/test_audio_phase{2_ducking_and_cues,3_kdenlive_e2e,4_mcp_cli_setup}.py` | Conferir contratos e cobertura de testes existentes |
| EDITAR | `vf-core/pyproject.toml`, `vf-core/src/vf_core/__init__.py` e `mcp_registry.json` | Atualizar `vf-core` para `"1.10.1"`; adicionar extra opcional `vision = ["opencv-python-headless>=4.10"]` em `vf-core/pyproject.toml`; atualizar `extras` do pacote `vf-core` em `mcp_registry.json` para `["asr", "vision"]` |
| EDITAR | `vf-core/src/vf_core/scene_map.py` e `vf-core/src/vf_core/qa_sheet.py` | Extrair helper `@lru_cache(maxsize=1)` para carregar `cv2.CascadeClassifier(haarcascade_frontalface_default.xml)` uma única vez em cada módulo; na variante `.kdenlive` de `extract_thumbnail_candidates` (`qa_sheet.py`), filtrar os índices candidatos contra janelas `blocked` (`V2`, `V3`, `screen_recording` via `load_timeline_occupancy`) antes da extração via `melt`, usando fallback completo apenas se 100% dos frames estiverem bloqueados |
| EDITAR | `vf-broll/pyproject.toml` e `vf-broll/src/vf_broll/{__init__,models,slot_selector}.py` | Atualizar `vf-broll` para `"1.11.1"` e completar o que faltar da Fase 3 da `v2.12.0`: `BrollPlacement.anchor_phrase` e `BrollPlacement.duration_sec` opcionais; `suggest_broll_slots` aceitando `scene_map` e `avoid_screen_recording=True` com exclusão de janelas `is_screen_recording=True` e warnings específicos |
| EDITAR | `vf-audio/pyproject.toml` e `vf-audio/src/vf_audio/{__init__,ducking,cues,pipeline,mcp_server}.py` | Atualizar `vf-audio` para `"1.11.1"` e completar o que faltar da Fase 5 da `v2.12.0`: `audio_envelope` no ducking físico, supressão `V3` via `vf_core.timeline_occupancy` em `cues.py`, herança de `JobState.channel_profile` e adoção de `vf_core.mcp_common` |
| EDITAR | `vf-core/tests/test_core_phase6_themes_env_workspace.py`, `vf-broll/tests/test_broll_phase{1_providers_and_motion,2_kdenlive_e2e}.py`, `vf-audio/tests/test_audio_phase{2_ducking_and_cues,3_kdenlive_e2e}.py` | Adicionar/completar testes provando `scene-map` real com `opencv-python-headless`, cache de `CascadeClassifier`, filtro `blocked` em thumbnail `.kdenlive`, `BrollPlacement.duration_sec`/`avoid_screen_recording` e `vf-audio` (`AudioEnvelope` + `timeline_occupancy` + `ChannelProfile`) |
| NÃO TOCAR | `vf-cut/*`, `vf-captions/*`, `vf-motion/*`, `vf-shorts/*` | Pacotes fora do escopo da Fase 1 |

**Contratos e Invariantes:**

* **`vf-core` extra `vision`:** `uv sync --extra asr --extra vision` em `vf-core` instala `opencv-python-headless` sem alterar a instalação mínima padrão (`uv sync`). `mcp_registry.json` declara `"extras": ["asr", "vision"]` para `vf-core`.
* **Cache Haar (`scene_map.py` e `qa_sheet.py`):** `_load_face_cascade()` usa `@lru_cache(maxsize=1)` e retorna `cv2.CascadeClassifier` pronto (ou `None` se `cascade.empty()`). Proibido colocar `@lru_cache` em `find_ffmpeg`, `find_ffprobe`, `find_melt` ou `find_windows_browser`.
* **Thumbnail `.kdenlive` filtrado:** quando `job_state_path` é informado em `extract_thumbnail_candidates(kdenlive_path, ...)`, frames cujo timestamp `frame / fps` cai dentro de `occupancy.intervals(tracks=("V2", "V3", "screen_recording"))` são descartados antes de chamar `melt`; se todos os frames amostrados caírem em áreas bloqueadas, faz fallback para a grade uniforme original.
* **Completude `vf-broll` (`models.py` + `slot_selector.py`):**
* `BrollPlacement`: campos `anchor_phrase: str = ""` e `duration_sec: float | None = Field(default=None, gt=0.0)`; permite `start_sec=0.0` e `end_sec=0.0` quando `anchor_phrase` não for vazio.
* `suggest_broll_slots(..., scene_map: SceneMap | None = None, avoid_screen_recording: bool = True)`: exclui intervalos com `is_screen_recording=True` de `scene_map`; emite `"broll_skipped_screen_recording_windows"` quando pular janelas e `"broll_all_segments_screen_recording"` com `slots=[]` se 100% do vídeo for gravação de tela.


* **Completude `vf-audio` (`ducking.py` + `cues.py` + `pipeline.py` + `mcp_server.py`):**
* `build_speech_intervals` / `build_ducking_keyframes` aceitam `audio_envelope: AudioEnvelope | None = None`: quando presente e com `rms_db_10ms` não vazio, refina pausas reais onde `rms <= noise_floor_db + 6.0` por `>= 0.55 s` (fallback inalterado quando `None`).
* `cues.py` delega janelas de supressão `V3` para `vf_core.timeline_occupancy`.
* `pipeline.py` e `mcp_server.py` herdam `voice_polish`, `ducking_mode`, `music_min_duration_sec`, `local_music_dir` e `local_sfx_dir` de `JobState.channel_profile` quando não informados explicitamente (parâmetro explícito sempre vence), passam `load_audio_envelope(job)` para ducking e usam `vf_core.mcp_common`.



**Passos (ordem estrita):**

1. Ler todos os arquivos listados em `LER` antes de editar qualquer arquivo.
2. Editar `vf-core/pyproject.toml`, `vf-core/src/vf_core/__init__.py` e `mcp_registry.json`; executar `cd vf-core && uv sync --extra asr --extra vision`.
3. Editar `vf-core/src/vf_core/scene_map.py` e `vf-core/src/vf_core/qa_sheet.py` aplicando o cache de `CascadeClassifier` e o filtro `blocked` na variante `.kdenlive` de `extract_thumbnail_candidates`.
4. Comparar `vf-broll/src/vf_broll/{models,slot_selector}.py` contra os contratos acima; implementar/ajustar o que estiver ausente ou divergente e atualizar versão para `"1.11.1"`.
5. Comparar `vf-audio/src/vf_audio/{ducking,cues,pipeline,mcp_server}.py` contra os contratos acima; implementar/ajustar o que estiver ausente ou divergente e atualizar versão para `"1.11.1"`.
6. Atualizar os arquivos de teste listados cobrindo fluxo principal e edge cases.

**Edge Cases e Erros Previstos:**

* `extract_thumbnail_candidates(kdenlive_path, ..., job_state_path=job)` em projeto onde 100% da duração tem `V2` ou `screen_recording` -> faz fallback limpo para frames uniformes sem retornar lista vazia nem lançar erro.
* `BrollPlacement(candidate_id="x", start_sec=0.0, end_sec=0.0, anchor_phrase="")` -> continua falhando na validação Pydantic (sem `anchor_phrase`, exige `end_sec > start_sec`).
* `vf-audio` recebendo `AudioEnvelope(rms_db_10ms=[])` -> ignora envelope vazio e mantém exatamente o comportamento por intervalos de fala.
* `cv2.CascadeClassifier(...).empty() == True` -> `_load_face_cascade()` retorna `None` e `scene_map`/`qa_sheet` degradam limpo para `has_face=False` sem crash.

**Validação (PASS/FAIL):**

* **Comando:**
```bash
(cd vf-core && uv sync --extra asr --extra vision && uv run ruff check src tests ../tools/configure_apis.py ../tools/vf_studio_setup.py ../tools/fetch_assets.py && uv run pytest -q && uv run vf-core health) && (cd vf-broll && uv run ruff check src tests && uv run pytest -q && uv run vf-broll health) && (cd vf-audio && uv run ruff check src tests && uv run pytest -q && uv run vf-audio health)

```


* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` nos 3 pacotes (`vf-core`, `vf-broll`, `vf-audio`), todos os `health` retornando `"ok": true` e teste real de `build_scene_map` executando com `cv2` no ambiente `vf-core`.

## Fase 2: Ergonomia LLM (`vf-core script`, `edited_script.txt`, `locate_phrase(which=...)`, `shorts_locate_phrase`), Docs/Wrappers `v2.12.1`, Limpeza, `repomix` e Release [P1]

### TL;DR

Expõe `render_compact_script` ao LLM (`vf-core script` + `<stem>_edited_script.txt` no `cut_export`), habilita `which="source"|"edited"` no `locate_phrase`, padroniza `vf-shorts` v1.8.1 (`make_tool_guard` + `shorts_locate_phrase`), fecha ajustes de `recipes/decupar.md`, `docs/CHANNELS.md` e `baixar_assets.bat`, remove `PLAN-vf-studio-v2.12.0.md`, executa validação global, `repomix` e fluxo de release da `v2.12.1`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-core/src/vf_core/{transcript,cli}.py`, `vf-core/tests/{test_core_phase3_transcript_review_cli,test_studio_setup}.py` | Inspecionar `_load_transcript_source`, `locate_phrase`, `render_compact_script` e subcomandos CLI |
| LER | `vf-cut/src/vf_cut/mcp_server.py`, `vf-cut/README.md`, `vf-cut/tests/{test_v44_bridge_and_kdenlive26,test_v42_windows_ctc_and_editorial_fixes,test_v34_gate_guards_caches_and_bats}.py` | Inspecionar `_export_impl` e guardas contratuais do `vf-cut` |
| LER | `vf-shorts/pyproject.toml`, `vf-shorts/src/vf_shorts/{__init__,mcp_server,cli}.py`, `vf-shorts/{AGENTS,README}.md`, `vf-shorts/tests/test_shorts_phase{2_kdenlive_e2e,3_mcp_cli_setup}.py` | Inspecionar `tool_guard`, registro de tools MCP e testes de `vf-shorts` |
| LER | `recipes/decupar.md`, `docs/CHANNELS.md`, `baixar_assets.bat`, `README.md`, `instalar_vf_studio.bat`, `preparar_pasta_vf_studio.bat` | Conferir textos, flags e versões atuais antes de editar |
| EDITAR | `vf-core/src/vf_core/{transcript,cli}.py` | (1) Em `locate_phrase` / `_load_transcript_source`: aceitar `which: Literal["edited", "source"] = "edited"` — quando `transcript` for `JobState` ou caminho para `*_job_state.json` e `which == "source"`, carregar `job.source_transcript_path` (retornando `[]` se vazio/ausente); (2) em `cli.py`, adicionar `--which {edited,source}` em `locate-phrase` e criar subcomando `script <transcript_or_job_state> [--which {edited,source}] [--no-times]` imprimindo `render_compact_script(...)` |
| EDITAR | `vf-cut/src/vf_cut/mcp_server.py` e `vf-cut/README.md` | Em `_export_impl`, gravar `<stem>_edited_script.txt` via `vf_core.render_compact_script` + `write_text_atomic` ao lado de `<stem>_edited_transcript.json` e incluir `"edited_script_path"` no retorno; adicionar `cut_locate_phrase` à tabela de tools em `vf-cut/README.md` preservando todas as seções existentes |
| EDITAR | `vf-shorts/pyproject.toml`, `vf-shorts/src/vf_shorts/{__init__,mcp_server,cli}.py`, `vf-shorts/{AGENTS,README}.md` | Atualizar `vf-shorts` para `"1.8.1"`; migrar `tool_guard` em `mcp_server.py` para `vf_core.mcp_common.make_tool_guard` (preservando `_FIX_HINTS`, códigos de erro e assinaturas); adicionar tool MCP `shorts_locate_phrase(job_state_path, query, near_sec=None, max_matches=5, which="edited")` e subcomando CLI `locate-phrase`; atualizar `AGENTS.md` (`<= 60` linhas) e `README.md` |
| EDITAR | `recipes/decupar.md`, `docs/CHANNELS.md`, `baixar_assets.bat`, `README.md`, `instalar_vf_studio.bat`, `preparar_pasta_vf_studio.bat`, `vf-core/{README.md,instalar_vf_core.bat,preparar_pasta_vf_core.bat}`, `vf-broll/{instalar_vf_broll.bat,preparar_pasta_vf_broll.bat}`, `vf-audio/{instalar_vf_audio.bat,preparar_pasta_vf_audio.bat}`, `vf-shorts/{instalar_vf_shorts.bat,preparar_pasta_vf_shorts.bat}` | (1) Adicionar `align_scope="all_kept"` ao passo de `cut_plan` em `recipes/decupar.md`; (2) adicionar `local_broll_dir` na tabela `## Campos` de `docs/CHANNELS.md`; (3) em `baixar_assets.bat`, executar `pause` apenas quando `%~1` for vazio (`if "%~1"=="" pause`) para não travar chamadas CLI; (4) sincronizar versão do workspace e wrappers fora de `vf-cut` para `vf-studio v2.12.1` (`vf-core 1.10.1`, `vf-cut 4.4.1`, `vf-captions 1.11.0`, `vf-broll 1.11.1`, `vf-audio 1.11.1`, `vf-shorts 1.8.1`, `vf-motion 1.10.0`) preservando 100% das guardas contratuais do `vf-cut` |
| EDITAR | `vf-core/tests/{test_core_phase3_transcript_review_cli,test_studio_setup}.py`, `vf-cut/tests/test_v44_bridge_and_kdenlive26.py`, `vf-shorts/tests/test_shorts_phase{2_kdenlive_e2e,3_mcp_cli_setup}.py` | Testar `locate_phrase(..., which="source")`, CLI `vf-core script`, `<stem>_edited_script.txt` no `cut_export`, `shorts_locate_phrase` + `make_tool_guard`, `align_scope="all_kept"` em `recipes/decupar.md`, `local_broll_dir` em `docs/CHANNELS.md` e ausência de `PLAN-vf-studio-v2.12.0.md` |
| REMOVER | `PLAN-vf-studio-v2.12.0.md` | Limpeza da raiz após confirmar ausência de referências em `*/tests/` |
| NÃO TOCAR | `vf-cut/src/vf_cut/{__init__,recut}.py`, `vf-cut/pyproject.toml`, `vf-cut/AGENTS.md`, `vf-cut/*.bat`, `vf-captions/*`, `vf-motion/*` | Fronteiras congeladas e pacotes sem delta na Fase 2 |

**Contratos e Invariantes:**

* **`locate_phrase(..., which="edited" | "source")`:** mantém default `"edited"` (100% retrocompatível). Com `which="source"` sobre um `JobState` sem `source_transcript_path` preenchido ou arquivo inexistente, retorna `[]` sem lançar exceção. Com `EditedTranscript` direto (não `JobState`), `which` é aceito como no-op.
* **CLI `vf-core script`:** imprime texto UTF-8 limpo retornado por `render_compact_script(transcript, include_sentence_times=not args.no_times)` e sai com `0`; se `which == "source"` e `source_transcript_path` não existir, imprime erro JSON estruturado em stderr e sai com `1`.
* **`vf-cut` compatibilidade estrita:** `vf_cut.__version__ == "4.4.1"`, `recut.py` isolado, `AGENTS.md` e `*.bat` do `vf-cut` intactos, `<stem>_edited_script.txt` gerado apenas fora de `dry_run=True`.
* **`vf-shorts` MCP:** expõe `shorts_locate_phrase` com retorno `{"ok": True, "query": str, "which": str, "count": int, "matches": list[dict]}`; erros continuam mapeados com `error_code` e `fix_hint` via `make_tool_guard` (ou wrapper enxuto preservando `fix_hint`).

**Passos (ordem estrita):**

1. Ler todos os arquivos listados em `LER`.
2. Editar `vf-core/src/vf_core/{transcript,cli}.py` adicionando `which` em `locate_phrase` e subcomando `script`.
3. Editar `vf-cut/src/vf_cut/mcp_server.py` (geração de `<stem>_edited_script.txt`) e `vf-cut/README.md`.
4. Editar `vf-shorts/pyproject.toml`, `vf-shorts/src/vf_shorts/{__init__,mcp_server,cli}.py` e `vf-shorts/{AGENTS,README}.md`.
5. Verificar ausência de referências a `PLAN-vf-studio-v2.12.0.md` em `*/tests/` e remover `PLAN-vf-studio-v2.12.0.md`; editar `recipes/decupar.md`, `docs/CHANNELS.md`, `baixar_assets.bat`, `README.md` e wrappers `.bat` fora de `vf-cut` sincronizando para `v2.12.1`.
6. Atualizar os arquivos de teste listados em `vf-core`, `vf-cut` e `vf-shorts`.
7. Executar a validação global completa nos 7 pacotes + `tools/`.
8. Inspecionar configurações/scripts existentes no repositório (`repomix.config.*`, `releases/`, scripts de build/release, workflows em `.github/` e últimas tags/commits `git log -n 5 --oneline` / `git tag --sort=-v:refname`) para confirmar o comando exato de `repomix` e o fluxo oficial de release do `vf-studio`; executar `repomix` gerando/atualizando o snapshot da `v2.12.1` e executar o fluxo completo de release do projeto (`v2.12.1`: build/empacotamento, checksums, commit/tag/publicação conforme configurado no repositório).

**Edge Cases e Erros Previstos:**

* `locate_phrase(job_state_path, "termo", which="source")` em job antigo sem `source_transcript_path` -> retorna `[]` sem crash.
* `cut_export(..., dry_run=True)` -> não escreve `<stem>_edited_script.txt` no disco.
* `baixar_assets.bat --status` chamado por script/CI -> executa `fetch_assets.py --status` e encerra imediatamente sem bloquear em `pause`; duplo clique sem argumentos (`%~1 == ""`) mantém `pause` ao final.
* `vf-core/tests/test_studio_setup.py` ou `vf-cut/tests/test_v42_windows_ctc_and_editorial_fixes.py` checando strings específicas em `.bat` -> preservar todas as strings/passos obrigatórios nos `.bat`.

**Validação (PASS/FAIL):**

* **Comando:**
```bash
(cd vf-core && uv run ruff check src tests ../tools/configure_apis.py ../tools/vf_studio_setup.py ../tools/fetch_assets.py && uv run pytest -q && uv run vf-core health) && (cd vf-cut && uv run ruff check src tests && uv run pytest -q && uv run vf-cut health) && (cd vf-captions && uv run ruff check src tests && uv run pytest -q && uv run vf-captions health) && (cd vf-broll && uv run ruff check src tests && uv run pytest -q && uv run vf-broll health) && (cd vf-audio && uv run ruff check src tests && uv run pytest -q && uv run vf-audio health) && (cd vf-shorts && uv run ruff check src tests && uv run pytest -q && uv run vf-shorts health) && (cd vf-motion && uv run ruff check src tests && uv run pytest -q && uv run vf-motion health)

```


Seguido pelos comandos confirmados no Passo 8 para `repomix` e release da `v2.12.1` (verificando exit code `0`, arquivo `repomix` atualizado sem `PLAN-vf-studio-v2.12.0.md` e artefatos/tag da release `v2.12.1` íntegros).
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` nos 7 pacotes (`vf-core`, `vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`, `vf-shorts`, `vf-motion`), todos os `health` retornando `"ok": true`, `PLAN-vf-studio-v2.12.0.md` ausente, `repomix` gerado/atualizado e release `v2.12.1` concluída sem erros.
