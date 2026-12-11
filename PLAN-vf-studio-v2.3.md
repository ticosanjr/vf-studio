## TL;DR

* **Objetivo:** Eliminar os travamentos do `motion_apply` (preflight de matte sem download implícito, `rembg` em subprocesso matável, `motion_health` consistente, gráficos a `<= 30 fps`, `progress.json` vivo, retorno persistido e `has_alpha` real para VP9a), impedir legendas alongadas após o fim da fala (clamp acústico RMS 10 ms + teto de palavra final + `tail_linger_sec` transparente + bloqueio de início de frase truncada + ponteiro explícito para `aligned_words.json`), corrigir os defeitos reais do XML `v2.2.0` (música flat em `-12 dB` com salto para `0 dB` no fim, crop duplo em `broll_15.mkv`, `broll_23.mkv` em `3.8 s`, arquivos baixados na raiz, `..._final_final.kdenlive`, `perspective_01` sem criador), evoluir `qa_sheet.py` (timeout adaptativo + amostras dirigidas em overlays + QA por Short), isolar caches em `broll_pool/`/`audio_pool/` com bloqueio NASA fora de tema espacial, detectar facecam PIP nos cantos em Shorts e endurecer `vf-cut` (stopword única `"um"`, paralelismo retórico e frase truncada).
* **Plano:** 7 fases em ordem sequencial (`Fase 1` -> `Fase 7`).
* **Critério global de pronto:** `ruff check src tests` e `pytest -q` com exit code `0` e `0 failed` nos 7 pacotes (`vf-core`, `vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`, `vf-shorts`, `vf-motion`), todos os comandos `health` retornando `"ok": true` (sem contradição `matte_ok` vs `matte_health.ok`) e provas reais via `melt.exe`, `vf-core validate-project` e `vf-core qa-sheet`.

## Protocolo de Execução (OpenCode | DeepSeek V4.1 Flash 1017)

* Execute 1 fase por sessão limpa, respeitando estritamente a ordem numérica (`Fase 1` -> `Fase 7`).
* Leia SOMENTE os arquivos listados em `LER` e `EDITAR` da fase atual antes de editar.
* **Proibido:** tocar arquivos fora da lista; truncar código (`...`, `TODO`, `pass`, placeholders); silenciar exceções; desativar, pular ou enfraquecer testes/linters; adicionar dependências não listadas; implementar síntese procedural de áudio/SFX/música ou mídia fake em `src/`; mockar `ffmpeg`/`ffprobe`/`melt` nos testes de mídia (rede HTTP em testes unitários usa `httpx.MockTransport`); gerar `.mp4` automaticamente fora das tools `*_render`; escrever a flag NVENC proibida com underscore sob `src/`; tocar no `opencode.json` global (`~/.config/opencode/` ou `%APPDATA%\opencode`); quebrar `test_v41_package_version` ou `test_v42_installers_show_version_441` no `vf-cut`.
* **Qualidade obrigatória no escopo tocado:** funções curtas e coesas, *early returns*, DRY, tipagem estrita, remoção de código morto e imports não usados.
* **Circuit Breaker:** Execute a validação exata ao final da fase. Em falha, faça no máximo 2 tentativas de correção focada. Persistindo o erro, PARE imediatamente e retorne: arquivo, linha, causa provável e output bruto do erro.

## Fase 1: `vf-core` v1.3 — QA Sheet Adaptativo e Dirigido, Pools Isolados no Validator, Camadas `V1–V4` e Probe `has_alpha` [P0]

### TL;DR

Corrige o timeout de `8.0 s` no `qa_sheet.py` e passa a amostrar os pontos reais de B-roll/motion/perspective/camera_fx, expande isenções do `validator.py` para `audio_pool/` e `cache/`, separa faixas lógicas `V1`/`V2`/`V3`/`V4` no `envelope.py` e adiciona `probe_webm_has_alpha()` no `ffmpeg.py` + `cut_aligned_words_path` opcional no `JobState`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-core/src/vf_core/{contracts,ffmpeg,envelope,validator,qa_sheet,cli,__init__}.py` | Inspecionar implementações atuais da v1.2 |
| LER | `vf-core/tests/test_core_phase4_envelope.py` e `test_core_phase5_validator_and_mapping.py` | Conferir asserções de envelope, validator e qa_sheet |
| EDITAR | `vf-core/pyproject.toml` e `vf-core/src/vf_core/__init__.py` | Atualizar versão para `"1.3.0"` e reexportar `probe_webm_has_alpha` |
| EDITAR | `vf-core/src/vf_core/contracts.py` | Adicionar `cut_aligned_words_path: str = ""` opcional em `JobState` |
| EDITAR | `vf-core/src/vf_core/ffmpeg.py` | Adicionar `probe_webm_has_alpha(path: Path) -> bool` checando tag `alpha_mode=1` via `ffprobe` e confirmando 1 frame decodificado com `-c:v libvpx-vp9` em `rgba` |
| EDITAR | `vf-core/src/vf_core/envelope.py` | Separar faixas lógicas determinísticas por faixa de `z_hint` (`0` -> `V1`, `10` -> `V2` B-roll, `15..25` -> `V3` graphics/perspective/web_scroll/sign, `30+` -> `V4` presenter matte; criar `V4` somente se houver item com `z_hint >= 30`), sem misturar `z_hint=10` com `z_hint=15/20` |
| EDITAR | `vf-core/src/vf_core/validator.py` | Isentar `audio_pool/` e `cache/` na checagem `zero_mp4`; reportar `video_track_roles` no resultado; consultar `broll_catalog.json`/`audio_catalog.json` como fallback de `creator`/`license` quando algum manifesto vier sem `creator` |
| EDITAR | `vf-core/src/vf_core/qa_sheet.py` | (1) Timeout default adaptativo (`timeout_sec: float = 0.0` -> `max(120.0, 20.0 * count + total_sec * 0.05)`, `per_frame_timeout >= 25.0 s`); (2) parâmetro `job_state_path: str |
| EDITAR | `vf-core/src/vf_core/cli.py` | Adicionar `--job-state` e default `--timeout 0` (adaptativo) no subcomando `qa-sheet` |
| EDITAR | `vf-core/tests/test_core_phase4_envelope.py` e `test_core_phase5_validator_and_mapping.py` | Testar: `envelope.py` separando `z_hint=10` em `V2`, `z_hint=15/20` em `V3` e `z_hint=30` em `V4`; `validator.py` isentando `audio_pool/` e `cache/` e fazendo fallback no catálogo; `qa_sheet.py` com timestamps dirigidos, proporção `9:16` e `per_frame_timeout >= 25 s`; `probe_webm_has_alpha` |
| NÃO TOCAR | `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-audio/*`, `vf-shorts/*`, `vf-motion/*` | Pacotes irmãos tratados nas fases seguintes |

**Contratos e Invariantes:**

* **`qa_sheet.py`:** `timeout_sec <= 0` calcula `budget = max(120.0, 20.0 * len(frame_indices) + total_sec * 0.05)` e `per_frame_timeout = max(25.0, budget / len(frame_indices))`; cada célula exibe `"MM:SS.d | {label}"`.
* **`envelope.py` (faixas lógicas):** `z_hint=10` nunca compartilha trilha com `z_hint in [15, 25]` ou `z_hint >= 30`; sobreposições dentro do mesmo grupo abrem faixa extra adjacente apenas quando necessário.
* **`validator.py`:** `zero_mp4` isenta `source_video`, arquivos referenciados em manifestos e subpastas `broll_pool/`, `audio_pool/`, `cache/`, `assets/broll/` e `assets/motion/`.

**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Editar `pyproject.toml`, `__init__.py`, `contracts.py`, `ffmpeg.py`, `envelope.py`, `validator.py`, `qa_sheet.py` e `cli.py`.
3. Atualizar os 2 arquivos de teste de `vf-core`.

**Edge Cases e Erros Previstos:**

* `job_state_path` com manifestos vazios -> fallback limpo para amostragem uniforme de `max_frames`.
* Projeto `9:16` (Short) passado para `qa_sheet.py` -> manter proporção vertical na miniatura sem distorção.
* `probe_webm_has_alpha` em arquivo inexistente ou corrompido -> retorna `False` sem levantar exceção.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-core && uv run ruff check src tests && uv run pytest -q && uv run vf-core health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-core health` com `"ok": true`.

## Fase 2: `vf-motion` v1.3 — Fim do Hang (`preflight` + Subprocesso `rembg` + `30 fps` + `progress.json` + Persistência de Retorno + `has_alpha` Real) [P0]

### TL;DR

Elimina as causas do travamento de ~20 min no `motion_apply`: unifica `matte_ok == matte_health["ok"]`, executa preflight imediato de cache `.onnx` sem download implícito, move inferência `rembg` para subprocesso isolado matável via `_kill_process_tree()`, renderiza WebMs gráficos a `min(fps, 30)`, atualiza `progress.json` durante o render, persiste `motion_apply_result.json` + `meta["warnings"]`, corrige `has_alpha` via `probe_webm_has_alpha` e herda `creator`/`license` do `broll_catalog.json` quando `local_path` vier sem `candidate_id`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-motion/src/vf_motion/{models,renderer,subject_matte,pipeline,mcp_server,cli}.py` | Inspecionar implementação atual da v1.2 |
| LER | `vf-motion/tests/test_motion_phase{1_templates_and_render,2_kdenlive_and_mcp}.py` | Conferir asserções de saúde, timeout, fallback e alfa |
| EDITAR | `vf-motion/pyproject.toml` e `vf-motion/src/vf_motion/__init__.py` | Atualizar versão para `"1.3.0"` |
| EDITAR | `vf-motion/src/vf_motion/models.py` | Adicionar `allow_matte_download: bool = False` em `MotionPlacement` e `result_json_path: str = ""` em `MotionApplyResult` |
| EDITAR | `vf-motion/src/vf_motion/subject_matte.py` | (1) `matte_health_check(smoke_test=False, timeout_sec=15.0)`: retornar `ok = bool(deps_ok and model_cached)` (e `smoke_ok` quando `smoke_test=True`); (2) checar `matte_model_cached()` antes de qualquer trabalho: se `not cached and not allow_matte_download`, levantar imediatamente `FileNotFoundError("matte_model_not_cached")` em `< 0.1 s`; (3) executar sessão + inferência `rembg` em subprocesso Python isolado (`python -m vf_motion.subject_matte --worker ...`) gerenciado por `Popen` + `deadline` + `_kill_process_tree()` em timeout (nunca `ThreadPoolExecutor` preso em `with`), atualizando `TaskProgress` por frame |
| EDITAR | `vf-motion/src/vf_motion/renderer.py` | (1) Renderizar gráficos WebM com `effective_fps = min(int(fps), 30)`; (2) atualizar `TaskProgress` a cada `min(10, max(1, total_frames // 10))` frames e no mínimo a cada `1.0 s`; (3) usar `probe_webm_has_alpha()` para reportar `has_alpha` real |
| EDITAR | `vf-motion/src/vf_motion/pipeline.py` | (1) No `text_behind`, rodar preflight `matte_health_check()` antes de renderizar/iniciar subprocesso: se `not model_cached and not allow_matte_download`, pular matte instantaneamente com warning `"matte_model_not_cached"` (se `fallback_on_matte_error=True`) ou erro tipado; (2) no `perspective_25d`, se `creator` estiver vazio e `local_path` bater por path resolvido com entrada em `broll_catalog.json` em `output_dir` ou `job_dir`, herdar `creator`, `license`, `license_version`, `source_url` e `provider`; (3) atualizar `progress.json` a cada item, persistir `warnings` em `manifests/motion.json -> meta["warnings"]` e escrever atomicamente `output_dir / "motion_apply_result.json"`; (4) gravar `has_alpha=probe_webm_has_alpha(dest)` em `AssetEntry.meta` |
| EDITAR | `vf-motion/src/vf_motion/mcp_server.py` | Em `_health_payload()`, definir `matte_ok = bool(matte_report["ok"])` e expor `matte_installed` separado; expor `allow_matte_download: bool = False` em `motion_apply` |
| EDITAR | `vf-motion/tests/test_motion_phase{1_templates_and_render,2_kdenlive_and_mcp}.py` | Testar: `matte_ok == matte_health["ok"]` sem `.onnx`; preflight pulando matte em `< 0.5 s` com `"matte_model_not_cached"`; subprocesso `subject_matte` morto em `< 2 s` no timeout; `render_html_alpha_webm` reportando `has_alpha=True` e `<= 30 fps`; `perspective_25d` herdando `creator` de `broll_catalog.json` via `local_path`; persistência de `motion_apply_result.json` e `meta["warnings"]` |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-audio/*`, `vf-shorts/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **Saúde coerente:** `matte_ok` é sempre `bool(matte_health["ok"])`; `matte_installed` indica apenas disponibilidade de `rembg`/`onnxruntime`.
* **Zero download implícito:** com `allow_matte_download=False` (default), `motion_apply` nunca baixa `u2net_human_seg.onnx`.
* **Cancelamento real:** timeout no `subject_matte` executa `taskkill /F /T /PID` (Windows) / `SIGKILL` (POSIX) no subprocesso worker.
* **Persistência à prova de interrupção:** `output_dir / "motion_apply_result.json"` e `manifests/motion.json -> meta["warnings"]` são escritos atomicamente ao concluir.

**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Editar `pyproject.toml`, `__init__.py`, `models.py`, `subject_matte.py`, `renderer.py`, `pipeline.py` e `mcp_server.py`.
3. Atualizar os 2 arquivos de teste de `vf-motion`.

**Edge Cases e Erros Previstos:**

* `local_path` de `perspective_25d` ausente no catálogo -> mantém metadados recebidos sem erro.
* `broll_catalog.json` ausente ou inválido -> ignora lookup e registra warning `"catalog_lookup_skipped"`.
* `rembg` instalado sem `.onnx` cacheado -> `matte_ok=False`, `matte_installed=True`, `model_cached=False`.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-motion && uv run ruff check src tests && uv run pytest -q && uv run vf-motion health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-motion health` retornando `"ok": true` com `matte_ok == matte_health["ok"]`.

## Fase 3: `vf-captions` v1.4 — Clamp Acústico RMS, `tail_linger_sec` Transparente, Início de Frase Completo e Reuso Explícito de `aligned_words.json` [P0]

### TL;DR

Impede legendas presas na tela após o fim da fala com clamp acústico RMS 10 ms sobre o áudio real + teto de duração da palavra final, corrige o clamp silencioso de `tail_linger_sec`, impede `smart_selector` de começar no meio da frase ou pular `4–23 s` do hook, filtra interjeições lixo opcionais, normaliza `"e -mail"` -> `"e-mail"` e lê `JobState.cut_aligned_words_path` com `reuse_reason` explícito.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-captions/src/vf_captions/{models,aligner,chunker,smart_selector,pipeline,mcp_server,cli}.py` | Inspecionar implementação atual da v1.3 |
| LER | `vf-captions/tests/test_captions_sync_fix.py` e `test_captions_styles_and_smart.py` | Conferir asserções de alinhamento, `tail_linger_sec` e smart |
| EDITAR | `vf-captions/pyproject.toml` e `vf-captions/src/vf_captions/__init__.py` | Atualizar versão para `"1.4.0"` |
| EDITAR | `vf-captions/src/vf_captions/models.py` | Adicionar `tail_linger_note: str = ""` em `CaptionGenerateResult` e garantir `warnings` + `effective_tail_linger_sec` no retorno MCP |
| EDITAR | `vf-captions/src/vf_captions/aligner.py` | (1) Adicionar `_clamp_words_to_speech_end(words, audio_16k, sample_rate=16000, *, min_word_sec=0.06, release_sec=0.05)`: para a última palavra de cada sentença (e qualquer palavra `> 0.9 s`), calcula RMS 10 ms local + piso de ruído e recua `end_sec` para o último bin ativo (`> floor + 8 dB`) + `release_sec` quando o final estiver em silêncio contínuo `>= 120 ms`; (2) ler também `JobState.cut_aligned_words_path` ao procurar `aligned_words.json` e distinguir `reuse_reason`: `"ok"`, `"cut_aligned_words_not_found"`, `"cut_cache_only_covers_trimmed_clips"` |
| EDITAR | `vf-captions/src/vf_captions/chunker.py` | (1) Mesclar tokens hifenizados quebrados pelo ASR (`["e", "-mail"]` / `["e", "-", "mail"]` -> `["e-mail"]`, preservando `[start_sec, end_sec]`); (2) aplicar teto de duração para palavra final esticada (`min(raw_end, start + max(0.38, len(text) * 0.12 + 0.24))` quando seguida de silêncio `>= 0.25 s`); (3) permitir `tail_linger_sec` até `0.25` (limitado apenas pelo gap até o próximo chunk — sem clamp oculto em `0.12`) e preencher `tail_linger_note` + `"tail_linger_clamped"` em `warnings` se houver redução |
| EDITAR | `vf-captions/src/vf_captions/smart_selector.py` | (1) Bloquear início de `SmartCaptionMoment` quando `group[0]` começar por letra minúscula ou conector de continuação (`que`, `mas`, `ou`, `porque`, `pois`, `entao`, `onde`, `como`, `porem`) e a sentença anterior não tiver pontuação terminal `.!?`, recuando 1 sentença ou avançando para a próxima frase completa; (2) no hook `[0, 30s]`, permitir até 2 momentos consecutivos ou janela estendida para cobrir trechos fortes em `4–23 s`; (3) adicionar `exclude_terms: Sequence[str] = ()` com default seguro filtrando interjeições rudes/lixo ASR (`"porra"`, `"caralho"`) nos momentos smart |
| EDITAR | `vf-captions/src/vf_captions/{pipeline,mcp_server,cli}.py` | Passar `cut_aligned_words_path` do `JobState` para `align_transcript_ranges`; aplicar `_clamp_words_to_speech_end` usando áudio fonte ou `dialogue_wav_path` quando disponível; expor `exclude_terms`; retornar sempre `warnings`, `effective_tail_linger_sec`, `tail_linger_note` e `reuse_reason` no payload MCP |
| EDITAR | `vf-captions/tests/test_captions_sync_fix.py` e `test_captions_styles_and_smart.py` | Testar: áudio sintético (tom `0.0–0.8 s` + silêncio `0.8–2.2 s`) com palavra esticada até `2.1 s` recuada pelo clamp RMS para `<= 0.92 s`; `"e -mail"` -> `"e-mail"`; `tail_linger_sec=0.22` respeitado quando há gap e `tail_linger_note` preenchido quando reduzido; momento smart não começando em `"que é muito mais fácil"`; hook cobrindo `4–23 s`; reuso via `JobState.cut_aligned_words_path` |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-broll/*`, `vf-audio/*`, `vf-shorts/*`, `vf-motion/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **Fim físico da legenda (`_clamp_words_to_speech_end`):** quando o fim da palavra cai em silêncio contínuo (`rms <= floor + 8 dB` por `>= 120 ms`), recua `end_sec` para `last_active_end + 0.05 s`, nunca ultrapassando `0.15 s` do fim acústico da voz (preservando `min_word_sec=0.06`).
* **Transparência `tail_linger_sec`:** se `effective_tail_linger_sec < requested_tail_linger_sec`, inclui `"tail_linger_clamped"` em `warnings` e o motivo exato em `tail_linger_note`.
* **Isolamento AST mantido:** `0` imports de `vf_cut` em `vf-captions/src/vf_captions/`.

**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Editar `pyproject.toml`, `__init__.py`, `models.py`, `aligner.py`, `chunker.py`, `smart_selector.py`, `pipeline.py`, `mcp_server.py` e `cli.py`.
3. Atualizar `test_captions_sync_fix.py` e `test_captions_styles_and_smart.py`.

**Edge Cases e Erros Previstos:**

* Áudio mudo/zerado na janela -> `_clamp_words_to_speech_end` preserva o timestamp original sem zerar a palavra.
* `exclude_terms=()` passado explicitamente -> desativa o filtro de interjeições.
* Frase 0 do vídeo começando com minúscula -> permitida (sem sentença anterior).

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-captions && uv run ruff check src tests && uv run pytest -q && uv run vf-captions health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-captions health` com `"ok": true`.

## Fase 4: `vf-broll` v1.4 — Pool Isolado, Bloqueio NASA Fora de Tema, Resolução Mínima, Fix Crop Duplo e Duração Exata [P0]

### TL;DR

Isola downloads em `output_dir/broll_pool/` (zero mídia solta na raiz), bloqueia NASA para queries sem termos espaciais, adiciona `providers` allowlist por chamada, evita vídeos `< 960 px` e prioriza imagens `>= 1280 px`, remove o `avfilter.crop` duplo em vídeos `.mkv` já pré-recortados (`broll_15.mkv`), corrige `broll_23.mkv` (`3.8 s -> 4.0 s`), avisa sobre `source_id` repetido e adiciona `broll_cleanup_unused`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-broll/src/vf_broll/{models,providers,slot_selector,pipeline,mcp_server,cli}.py` | Inspecionar implementação atual da v1.3 |
| LER | `vf-broll/tests/test_broll_phase{1_providers_and_motion,2_kdenlive_e2e,3_mcp_cli_setup}.py` | Conferir asserções de busca, catálogo e apply |
| EDITAR | `vf-broll/pyproject.toml` e `vf-broll/src/vf_broll/__init__.py` | Atualizar versão para `"1.4.0"` |
| EDITAR | `vf-broll/src/vf_broll/providers.py` | (1) Salvar downloads sempre em `output_dir / "broll_pool"` (nunca direto em `output_dir`); (2) bloquear automaticamente `nasa` quando a query não contiver termo espacial (`_SPACE_QUERY_TERMS`); (3) aceitar `providers: Sequence[str] |
| EDITAR | `vf-broll/src/vf_broll/pipeline.py` | (1) Em `_prepare_video_clip`: garantir duração exata do slot via `-stream_loop -1 -t {duration}` sempre que `source_available < duration + 0.05` (corrige `broll_23.mkv` em `3.8 s`); (2) nunca anexar `KdenliveCropSpec` (`avfilter.crop`) ao `KdenliveClipItem` de vídeo `.mkv` já normalizado para `(canvas_width, canvas_height)` por `_prepare_video_clip` (elimina crop duplo em `broll_15.mkv`); (3) emitir warning `"broll_duplicate_source: ..."` se o mesmo `candidate_id` ou `source_url` entrar em mais de 1 slot; (4) implementar `cleanup_unused_broll_pool(output_dir)` removendo arquivos em `broll_pool/` não referenciados em `manifests/broll.json` (mantendo o catálogo JSON) |
| EDITAR | `vf-broll/src/vf_broll/{mcp_server,cli}.py` | Expor `providers: list[str] |
| EDITAR | `vf-broll/AGENTS.md` | Documentar `broll_cleanup_unused` e `broll_pool/` mantendo `<= 60` linhas |
| EDITAR | `vf-broll/tests/test_broll_phase{1_providers_and_motion,2_kdenlive_e2e,3_mcp_cli_setup}.py` | Testar: downloads em `broll_pool/` (zero mídia na raiz); `nasa` bloqueado em `"computer work"` e liberado em `"earth orbit satellite"`; allowlist `providers=["wikimedia"]`; vídeo `3.8 s` virando exatamente `4.0 s` no `.mkv`; vídeo `.mkv` pré-recortado gerando `0` filtros `avfilter.crop` no XML; warning `broll_duplicate_source`; `broll_cleanup_unused`; `6` tools MCP |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-audio/*`, `vf-shorts/*`, `vf-motion/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **Zero poluição na raiz:** nenhuma chamada `broll_search` grava `.mp4`/`.webm`/`.png`/`.jpg` diretamente em `output_dir/`; tudo vai para `output_dir / "broll_pool"`.
* **Zero crop duplo:** todo vídeo `.mkv` produzido por `_prepare_video_clip` já sai no canvas `(canvas_width, canvas_height)` com `cover`/`blur_bg`/`custom_bg` aplicado -> `KdenliveClipItem.crop = None`.
* **Allowlist `nasa`:** `_SPACE_QUERY_TERMS = ("space", "nasa", "orbit", "satellite", "mars", "moon", "planet", "galaxy", "rocket", "astronaut", "earth", "solar", "cosmos", "iss", "telescope")`.

**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Editar `pyproject.toml`, `__init__.py`, `providers.py`, `pipeline.py`, `mcp_server.py`, `cli.py` e `AGENTS.md`.
3. Atualizar os 3 arquivos de teste de `vf-broll`.

**Edge Cases e Erros Previstos:**

* `providers=["nasa"]` explícito pelo chamador em query corporativa -> allowlist explícita vence o filtro automático.
* `broll_cleanup_unused` sem `manifests/broll.json` -> falha fail-closed (`FileNotFoundError`).
* `broll_search` retornando `0` candidatos após relevância -> `candidates=[]` e `warnings` não-vazio.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-broll && uv run ruff check src tests && uv run pytest -q && uv run vf-broll health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-broll health` com `"ok": true`.

## Fase 5: `vf-audio` v1.4 (Fix Ducking/Salto `0 dB`, `audio_pool/`, Warnings `0` Itens) + `vf-cut` (Fix `_final_final`, Stopword Overlap, Paralelismo, Frase Truncada) [P0]

### TL;DR

Corrige no `vf-audio` o bug real do XML (música flat em `-12 dB` sem ducking + salto para `0 dB` no último loop), isola downloads em `audio_pool/`, garante `warnings` em busca com `0` resultados e refina sinônimos de `"whoosh"`. No `vf-cut`, usa `vf_core.canonical_final_kdenlive_path` (fim de `..._final_final.kdenlive`), propaga `cut_aligned_words_path` no `JobState`, ignora `boundary_overlap` de 1 stopword (`"um"`), amplia paralelismo retórico e impede `suggested_action` que corta antes de preposição deixando frase truncada.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-audio/src/vf_audio/{ducking,providers,pipeline,mcp_server}.py` | Inspecionar causa do ducking flat `-12 dB` e salto para `0 dB` no último loop |
| LER | `vf-cut/src/vf_cut/{mcp_server,planner_gates,asr}.py` | Inspecionar `_export_impl`, `_boundary_residuals`, `_internal_restart_residuals`, `_broken_continuity_warnings` e `extract_post_transcript_glossary_candidates` |
| LER | `vf-audio/tests/test_audio_phase{1_providers,2_ducking_and_cues,3_kdenlive_e2e}.py` e `vf-cut/tests/test_v45_cli_parity_health_and_gates.py` | Conferir asserções atuais |
| EDITAR | `vf-audio/pyproject.toml` e `vf-audio/src/vf_audio/__init__.py` | Atualizar versão para `"1.4.0"` |
| EDITAR | `vf-audio/src/vf_audio/ducking.py` e `pipeline.py` | (1) Garantir em todos os segmentos de loop da cama musical que `duck_gain_db` seja aplicado nos intervalos de fala relativos a cada segmento (corrigindo offsets de cada loop) e que o último ponto de cada segmento seja `<= base_gain_db` (nunca `0.0 dB` quando `base_gain_db < 0`); (2) emitir warning `"music_ducking_no_speech_intervals"` se nenhum intervalo de fala intersectar a música |
| EDITAR | `vf-audio/src/vf_audio/providers.py` e `mcp_server.py` | (1) Baixar sempre em `output_dir / "audio_pool"` (nunca na raiz); (2) quando `count == 0`, adicionar `"audio_search_no_results: ..."` em `warnings`; (3) para SFX de transição (`"whoosh"`/`"swoosh"`), tentar sinônimos `("whoosh", "swoosh", "swish")` e descartar títulos com `"wind"`, `"snow"`, `"rain"`, `"storm"`, `"sonification"`; (4) implementar `cleanup_unused_audio_pool` + 6ª tool MCP `audio_cleanup_unused` |
| EDITAR | `vf-cut/src/vf_cut/mcp_server.py` | (1) Em `_export_impl`, usar `canonical_final_kdenlive_path(output_dir, source_stem)` de `vf_core` (elimina `..._final_final.kdenlive` quando o vídeo já termina em `_final`); (2) gravar `cut_aligned_words_path` no `JobState` exportado quando `work_dir / "aligned_words.json"` existir |
| EDITAR | `vf-cut/src/vf_cut/planner_gates.py` | (1) Em `_boundary_residuals` / `_short_boundary_echo_residuals`, não bloquear quando o overlap for 1 única stopword/artigo (`"um"`, `"uma"`, `"o"`, `"a"`) sem eco exato na borda com pontuação; (2) ampliar `_RHETORICAL_PREFIX_TOKENS` e tolerância de `_is_rhetorical_parallelism` para cláusulas paralelas repetidas no mesmo clipe (`"não precisa..."`, `"você não vai..."`, `"sem precisar..."`); (3) em `_validate_suggested_action`, omitir `trim_end_before_word_index` quando o corte deixar sintagma truncado logo antes de preposição dependente (`"de"`, `"do"`, `"da"`, `"para"`, `"com"`, `"em"`, `"que"`); (4) em `_broken_continuity_warnings`, elevar severidade quando clipe descartado introduzir marcador ordinal (`"primeiro"`, `"segundo"`, `"terceiro"`) antes de frase anafórica (`"É o que..."`) |
| EDITAR | `vf-cut/src/vf_cut/asr.py` | Em `extract_post_transcript_glossary_candidates`, descartar frases contendo conectores discursivos (`"entao"`, `"agora"`, `"depois"`, `"quando"`, `"porque"`, `"mais"`) evitando `"Gemini Agent Então"` |
| EDITAR | `vf-audio/AGENTS.md` | Documentar `audio_cleanup_unused` e `audio_pool/` mantendo `<= 60` linhas |
| EDITAR | `vf-audio/tests/test_audio_phase{1_providers,2_ducking_and_cues,3_kdenlive_e2e}.py` e `vf-cut/tests/test_v45_cli_parity_health_and_gates.py` | Testar: 8 loops de `music_bed` com ducking real sob fala (`duck_gain_db`) e último ponto do 8º loop `<= base_gain_db` (nunca `0 dB`); `audio_search` com `0` itens retornando `warnings` não-vazio; bloqueio de `"snow wind"` para `"whoosh"`; downloads em `audio_pool/`; `audio_cleanup_unused`; `vf-cut` exportando `video_final.kdenlive` (não `video_final_final.kdenlive`) quando o vídeo é `video_final.mp4`; `cut_aligned_words_path` gravado no `JobState`; `boundary_overlap` de 1 artigo `"um"` não bloqueando; `suggested_action` não cortando antes de `"de..."` deixando `"Você teria coragem"` órfão; glossário rejeitando `"Gemini Agent Então"` |
| NÃO TOCAR | `vf-core/*`, `vf-captions/*`, `vf-broll/*`, `vf-shorts/*`, `vf-motion/*`, `vf-cut/src/vf_cut/{__init__,recut}.py`, `vf-cut/pyproject.toml`, `vf-cut/*.bat`, `vf-cut/AGENTS.md` | Preserva contratos v4.1/v4.2 |

**Contratos e Invariantes:**

* **Envelope de volume A2 (`vf-audio/ducking.py`):** todo keyframe gerado em qualquer segmento de loop satisfaz `duck_gain_db <= db <= base_gain_db` (nunca `0.0 dB` quando `base_gain_db < 0`).
* **Nome único no `vf-cut`:** `video_final.mp4` -> `canonical_final_kdenlive_path` -> `video_final.kdenlive` (idêntico aos estágios seguintes).
* **Guard de trim truncado (`vf-cut/planner_gates.py`):** antes de manter `trim_end_before_word_index`, verifica se `clip.words[idx].text` é preposição dependente ligada ao sintagma anterior; se for, remove a sugestão de trim destrutiva.

**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Editar `vf-audio` (`pyproject.toml`, `src/vf_audio/{__init__,ducking,providers,pipeline,mcp_server}.py`, `AGENTS.md`) e seus testes.
3. Editar `vf-cut` (`src/vf_cut/{mcp_server,planner_gates,asr}.py`) e `test_v45_cli_parity_health_and_gates.py`.

**Edge Cases e Erros Previstos:**

* `music_bed` em vídeo sem frases faladas no transcript -> mantém `base_gain_db` constante e emite `"music_ducking_no_speech_intervals"`.
* Testes legados `test_v36`/`test_v40`/`test_v44` esperando eco exato de 1 palavra após `.!?` -> preservar eco terminal intacto (só ignorar 1 artigo `"um"` sem pontuação terminal).
* `audio_cleanup_unused` sem `manifests/audio.json` -> falha fail-closed (`FileNotFoundError`).

**Validação (PASS/FAIL):**

* **Comando:** `(cd vf-audio && uv run ruff check src tests && uv run pytest -q && uv run vf-audio health) && (cd vf-cut && uv run ruff check src tests && uv run pytest -q && uv run vf-cut health)`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` em `vf-audio` e `vf-cut` e ambos os `health` com `"ok": true`.

## Fase 6: `vf-shorts` v1.3 — Detecção de Facecam PIP nos Cantos por Segmento + QA Visual por Short [P0]

### TL;DR

Corrige `face_points: 0` em vídeos híbridos (talking-head + screen recording com facecam pequena no canto): adiciona detector de PIP/facecam nos 4 cantos (crops em alta resolução com CLAHE + Haar), rastreia por segmento da `BaseTimeline` permitindo mudar o enquadramento entre tela cheia e câmera, e gera `qa_contact_sheet.png` vertical por Short via `generate_qa_sheet=True`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-shorts/src/vf_shorts/{models,face_tracker,pipeline,mcp_server,cli}.py` | Inspecionar implementação atual da v1.2 |
| LER | `vf-shorts/tests/test_shorts_phase{1_hooks_and_tracker,2_kdenlive_e2e,3_mcp_cli_setup}.py` | Conferir asserções de tracking e split-screen |
| EDITAR | `vf-shorts/pyproject.toml` e `vf-shorts/src/vf_shorts/__init__.py` | Atualizar versão para `"1.3.0"` |
| EDITAR | `vf-shorts/src/vf_shorts/models.py` | Adicionar `qa_sheet_path: str = ""` e `segment_tracking: list[dict[str, Any]] = Field(default_factory=list)` em `ShortCreateResult` |
| EDITAR | `vf-shorts/src/vf_shorts/face_tracker.py` | (1) Adicionar `_detect_corner_facecam(image_bgr, cascade)`: inspeciona os 4 cantos (quadrantes `36% x 42%` com upscale `1.5x` + CLAHE) na ordem `top_right`, `bottom_right`, `top_left`, `bottom_left`, retornando `(cx, cy)` global e `tracking_method="corner_facecam"`; (2) executar detecção por segmento da `BaseTimeline` na ordem `haar_face` -> `corner_facecam` -> `haar_upperbody` -> `motion_centroid` -> `centered_fallback`, evitando que a UI de tela cheia puxe o centroide quando houver facecam no canto |
| EDITAR | `vf-shorts/src/vf_shorts/{pipeline,mcp_server,cli}.py` | (1) Propagar `segment_tracking` em `ShortCreateResult`; (2) adicionar `generate_qa_sheet: bool = False` e `qa_timeout_sec: float = 0.0` em `create_short_project` / `shorts_create`, chamando `vf_core.generate_qa_contact_sheet()` com amostras em `[0.2 * dur, 0.5 * dur, 0.8 * dur]` e preenchendo `qa_sheet_path` |
| EDITAR | `vf-shorts/tests/test_shorts_phase{1_hooks_and_tracker,2_kdenlive_e2e,3_mcp_cli_setup}.py` | Testar: vídeo sintético com rosto/alvo no canto superior direito (`cx ≈ 0.85`, `cy ≈ 0.20`) detectado via `corner_facecam` sem cortar o canto; vídeo híbrido com 2 segmentos gerando 2 entradas em `segment_tracking`; geração real de `qa_contact_sheet.png` vertical `9:16` |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-audio/*`, `vf-motion/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **Ordem de detecção por segmento:** `haar_face` -> `corner_facecam` -> `haar_upperbody` -> `motion_centroid` -> `centered_fallback`.
* **`tracking_method`:** um de `"haar_face"`, `"corner_facecam"`, `"haar_upperbody"`, `"motion_centroid"`, `"manual_hint"`, `"centered_fallback"`.
* **`qa_sheet_path`:** quando `generate_qa_sheet=True`, gera `short_dir / "qa_contact_sheet.png"` sem criar `.mp4`.

**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Editar `pyproject.toml`, `__init__.py`, `models.py`, `face_tracker.py`, `pipeline.py`, `mcp_server.py` e `cli.py`.
3. Atualizar os 3 arquivos de teste de `vf-shorts`.

**Edge Cases e Erros Previstos:**

* Facecam próxima da borda direita (`cx = 0.88`) -> `desired_x` clampado em `[target_width - rect_w, 0]` mantendo a borda direita sem faixa preta.
* `generate_qa_sheet=True` sem `melt.exe` -> não aborta criação do Short; registra warning `"qa_sheet_failed: melt_not_found"`.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-shorts && uv run ruff check src tests && uv run pytest -q && uv run vf-shorts health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-shorts health` com `"ok": true`.

## Fase 7: Consolidação `vf-studio` v2.3.0 — Receitas, Wrappers, Limpeza de `PLAN-vf-studio-v2.2.md` e Validação Global [P1]

### TL;DR

Atualiza `recipes/{teste_completo,youtube,shorts}.md` para o fluxo v2.3.0 (`broll_pool/`, `audio_pool/`, `broll_cleanup_unused`/`audio_cleanup_unused`, preflight de matte sem download implícito, `motion_apply_result.json`, `qa-sheet --job-state --timeout 0` e `generate_qa_sheet=True` nos Shorts), sincroniza versões/docs para `v2.3.0`, remove `PLAN-vf-studio-v2.2.md` após checagem e executa a validação global nos 7 pacotes.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `recipes/{teste_completo,youtube,shorts}.md` | Conferir instruções e comandos atuais |
| LER | `instalar_vf_studio.bat`, `preparar_pasta_vf_studio.bat`, `README.md` | Conferir cabeçalhos e linhas obrigatórias |
| LER | `vf-core/tests/test_studio_setup.py` e `vf-cut/tests/test_v42_windows_ctc_and_editorial_fixes.py` | Conferir asserções contratuais |
| EDITAR | `recipes/{teste_completo,youtube,shorts}.md` | Incluir: `broll_pool/`/`audio_pool/`, `broll_cleanup_unused`/`audio_cleanup_unused` pós-apply, checagem `matte_ok` (sem download implícito), `motion_apply_result.json`, `qa-sheet --job-state <job_state> --timeout 0`, `generate_qa_sheet=True` nos 3 Shorts e nota de que `sample_only=True` não retorna `post_glossary_candidates` |
| EDITAR | `instalar_vf_studio.bat`, `preparar_pasta_vf_studio.bat`, `README.md` | Atualizar para `vf-studio v2.3.0` preservando `chcp 65001`, `PYTHONUTF8=1`, `PYTHONIOENCODING=utf-8` e `taskkill` dos 6 `*-mcp.exe` |
| EDITAR | `vf-core/{instalar_vf_core,preparar_pasta_vf_core}.bat`, `vf-core/README.md`, `vf-captions/{AGENTS.md,README.md}`, `vf-broll/README.md`, `vf-audio/README.md`, `vf-shorts/{AGENTS.md,README.md}`, `vf-motion/{AGENTS.md,README.md}` e wrappers `.bat` | Sincronizar versões (`1.3.0`/`1.4.0`) mantendo todo `AGENTS.md <= 60` linhas |
| EDITAR | `vf-core/tests/test_studio_setup.py` | Validar em `recipes/teste_completo.md` os termos `broll_pool`, `audio_pool`, `broll_cleanup_unused`, `audio_cleanup_unused`, `--job-state`, `motion_apply_result.json` e `generate_qa_sheet` |
| REMOVER | `PLAN-vf-studio-v2.2.md` | Remover plano histórico após confirmar que nenhum teste em `*/tests/` referencia o arquivo |
| NÃO TOCAR | `vf-cut/src/*`, `vf-cut/AGENTS.md`, `vf-cut/*.bat` | Protegidos pelos testes contratuais do `vf-cut` |

**Contratos e Invariantes:**

* Todo `AGENTS.md` editado mantém `<= 60` linhas e referencia apenas tools registradas nos respectivos servidores FastMCP.
* `instalar_vf_studio.bat` preserva todas as linhas exigidas por `vf-cut/tests/test_v42_windows_ctc_and_editorial_fixes.py`.

**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Verificar via busca se algum arquivo em `*/tests/` referencia `PLAN-vf-studio-v2.2.md`; remover somente se não houver referência.
3. Editar `recipes/`, `instalar_vf_studio.bat`, `preparar_pasta_vf_studio.bat`, `README.md`, docs e wrappers `.bat` listados.
4. Atualizar `vf-core/tests/test_studio_setup.py`.
5. Executar a validação global nos 7 pacotes.

**Edge Cases e Erros Previstos:**

* Quebra de guarda contratual em `test_wrappers_agents_and_readme_contract` de algum pacote irmão -> manter strings obrigatórias verificadas pelos testes existentes.

**Validação (PASS/FAIL):**

* **Comando:**
```bash
(cd vf-core && uv run ruff check src tests && uv run pytest -q && uv run vf-core health) && (cd vf-cut && uv run ruff check src tests && uv run pytest -q && uv run vf-cut health) && (cd vf-captions && uv run ruff check src tests && uv run pytest -q && uv run vf-captions health) && (cd vf-broll && uv run ruff check src tests && uv run pytest -q && uv run vf-broll health) && (cd vf-audio && uv run ruff check src tests && uv run pytest -q && uv run vf-audio health) && (cd vf-shorts && uv run ruff check src tests && uv run pytest -q && uv run vf-shorts health) && (cd vf-motion && uv run ruff check src tests && uv run pytest -q && uv run vf-motion health)

```


* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` nos 7 pacotes (`vf-core`, `vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`, `vf-shorts`, `vf-motion`) e todos os `health` retornando `"ok": true`. 
