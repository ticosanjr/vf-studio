## TL;DR

* **Objetivo:** Executar refatoração técnica pura (zero novas funcionalidades, `vf-cut/*` congelado) para eliminar bugs silenciosos no Windows (`normcase`, escrita atômica sem UUID, afinidade de thread no `MotionBrowserSession`, divergência `themes/*.json` × built-ins, handles HTTP), acelerar gargalos reais (`qa_sheet` paralelo `max_workers=3`, `probe_webm_has_alpha` em 1 `ffprobe` + NumPy view, `SearchCache` com pruning + cache por `mtime`, `@lru_cache` nas fontes, tuning VP9a no `vf-motion`, pré-recorte `.mkv` paralelo `max_workers=3` no `vf-broll`), unificar os 5 `setup_local.py` duplicados via `vf-core` e remover `PLAN-vf-studio-v2.4.0.md`.
* **Plano:** 5 fases em ordem sequencial (`Fase 1` -> `Fase 5`).
* **Critério global de pronto:** `ruff check src tests` e `pytest -q` com exit code `0` e `0 failed` nos 7 pacotes (`vf-core`, `vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`, `vf-shorts`, `vf-motion`) + `tools/configure_apis.py`, e todos os comandos `health` retornando `"ok": true`.

## Protocolo de Execução (OpenCode | DeepSeek V4.1 Flash 1017)

* Execute 1 fase por sessão limpa, respeitando estritamente a ordem numérica (`Fase 1` -> `Fase 5`).
* Leia SOMENTE os arquivos listados em `LER` e `EDITAR` da fase atual antes de editar.
* **Proibido:** tocar arquivos fora da lista; adicionar novas funcionalidades ou mudar assinaturas/contratos públicos existentes; truncar código (`...`, `TODO`, `pass`, placeholders); silenciar exceções; desativar, pular ou enfraquecer testes/linters; adicionar dependências não listadas; colocar `@lru_cache` em `find_ffmpeg`, `find_ffprobe`, `find_melt` ou `find_windows_browser`; mockar `ffmpeg`/`ffprobe`/`melt` nos testes de mídia; escrever a flag NVENC proibida com underscore sob `src/`; tocar no `opencode.json` global (`~/.config/opencode/` ou `%APPDATA%\opencode`); tocar em `vf-cut/*`.
* **Qualidade obrigatória no escopo tocado:** funções curtas e coesas, *early returns*, DRY, tipagem estrita, remoção de código morto e imports não usados.
* **Circuit Breaker:** Execute a validação exata ao final da fase. Em falha, faça no máximo 2 tentativas de correção focada. Persistindo o erro, PARE imediatamente e retorne: arquivo, linha, causa provável e output bruto do erro.

## Fase 1: `vf-core` (Parte 1) + `configure_apis.py` — Correções Windows (`normcase`/UUID), `SearchCache` Otimizado, `TaskProgress` Thread-Safe e Sync de Temas [P0]

### TL;DR

Corrige comparações de caminho sensíveis a caixa no Windows (`clean_project_cache` e `validator`), promove `write_text_atomic` com UUID, torna `TaskProgress` thread-safe, otimiza `SearchCache` (pruning + cache por `mtime_ns`/`size`), remove 2º `ET.parse` no `validator.py`, sincroniza `themes/*.json` com `_BUILTIN_THEMES` e fecha handles HTTP em `tools/configure_apis.py`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-core/src/vf_core/{workspace,validator,progress,themes,kdenlive}.py`, `themes/{bernardes_ai,canal_principal}.json`, `docs/THEMES.md` e `tools/configure_apis.py` | Inspecionar implementações atuais antes de editar |
| LER | `vf-core/tests/{test_core_phase5_validator_and_mapping,test_core_phase6_themes_env_workspace,test_configure_apis}.py` | Conferir asserções de validator, cache, temas e APIs |
| EDITAR | `vf-core/src/vf_core/workspace.py` | (1) Promover `_write_text_atomic` para `write_text_atomic(path: Path, content: str, *, encoding: str = "utf-8") -> Path` (mantendo alias `_write_text_atomic = write_text_atomic`); (2) em `SearchCache`, manter cache em memória invalidado por `(mtime_ns, size)` do arquivo e fazer pruning de entradas expiradas (`now - saved_at > ttl_sec`) em `set()`; (3) em `clean_project_cache`, normalizar todas as chaves de comparação de caminho com `os.path.normcase(str(path.resolve()))` |
| EDITAR | `vf-core/src/vf_core/validator.py` | (1) Substituir `_write_text_atomic` local por `write_text_atomic` de `workspace.py` (UUID no `.tmp`); (2) normalizar chaves de `_load_catalogs` e `_catalog_lookup` com `os.path.normcase(str(resolved))`; (3) evitar 2º `ET.parse(kdenlive)` reutilizando a árvore já parseada ou fazendo um único parse compartilhado |
| EDITAR | `vf-core/src/vf_core/progress.py` | Proteger `_write()` em `TaskProgress` com `threading.Lock()` para uso seguro em `ThreadPoolExecutor` |
| EDITAR | `vf-core/src/vf_core/themes.py` e/ou `themes/{bernardes_ai,canal_principal}.json` | Alinhar `secondary_color` e demais campos entre `_BUILTIN_THEMES` e `themes/*.json` (usando `themes/*.json` e `docs/THEMES.md` como referência após leitura) para que `list_brand_themes()` e `load_brand_theme(name)` retornem objetos idênticos |
| EDITAR | `tools/configure_apis.py` | Garantir fechamento explícito de resposta (`with urllib.request.urlopen(...)`) e de `urllib.error.HTTPError` (`exc.close()` em `finally`) em `_default_http_get` |
| EDITAR | `vf-core/tests/{test_core_phase5_validator_and_mapping,test_core_phase6_themes_env_workspace,test_configure_apis}.py` | Adicionar testes para: `clean_project_cache` e `_catalog_lookup` com variação de caixa em caminho; `SearchCache` fazendo pruning de entradas expiradas e servindo hit sem releitura após `mtime` inalterado; paridade exata entre `list_brand_themes()` e `themes/*.json`; `TaskProgress` concorrente em threads; fechamento de `HTTPError` em `configure_apis.py` |
| NÃO TOCAR | `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-audio/*`, `vf-shorts/*`, `vf-motion/*` | Pacotes irmãos congelados nesta fase |

**Contratos e Invariantes:**

* **`write_text_atomic(path: Path, content: str, *, encoding: str = "utf-8") -> Path`:** cria diretório pai se necessário, escreve em `path.with_name(f".{path.name}.{uuid4().hex}.tmp")`, faz `os.replace` e limpa `.tmp` em `except`.
* **Normalização de caminho:** toda chave de conjunto/dicionário indexada por caminho absoluto em `clean_project_cache()` e `validator._load_catalogs()`/`_catalog_lookup()` usa `os.path.normcase(str(resolved))`.
* **`SearchCache`:** `get()` verifica `stat = cache_path.stat()` e só executa `json.loads` se `(stat.st_mtime_ns, stat.st_size)` diferir do último snapshot em memória; `set()` descarta qualquer entrada com `now - saved_at > self.ttl_sec` antes de persistir.
* **Paridade de temas:** para todo `name` em `("bernardes_ai", "canal_principal")`, `_BUILTIN_THEMES[name] == _load_theme_file(repo_root / "themes" / f"{name}.json")`.

**Passos (ordem estrita):**

1. Ler todos os arquivos listados em `LER`.
2. Editar `workspace.py`, `validator.py`, `progress.py`, `themes.py` / `themes/*.json` e `tools/configure_apis.py`.
3. Atualizar os 3 arquivos de teste listados.

**Edge Cases e Erros Previstos:**

* `SearchCache` com arquivo apagado ou sobrescrito externamente entre dois `get()` -> `stat()` falha ou muda `(mtime_ns, size)`, invalidando snapshot em memória sem retornar dado obsoleto.
* `validator._catalog_lookup` com `path` relativo em `manifests/*.json` -> resolver contra `bases` antes de aplicar `os.path.normcase`.
* `HTTPError` sem atributo `close` (mock customizado em testes) -> usar `close_fn = getattr(exc, "close", None); if callable(close_fn): close_fn()`.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-core && uv run ruff check src tests ../tools/configure_apis.py && uv run pytest -q && uv run vf-core health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-core health` com `"ok": true`.

## Fase 2: `vf-core` (Parte 2) — `kill_process_tree` Único, `probe_webm_has_alpha` 1-Pass, `qa_sheet` Paralelo (`max_workers=3`) e `register_mcp_package` DRY [P0]

### TL;DR

Centraliza `kill_process_tree()` em `vf_core.ffmpeg`, corta 1 `ffprobe` e a cópia de bytes em `probe_webm_has_alpha()`, paraleliza `qa_sheet.py` em até `3` workers com deadline/cancel compartilhados e 1 único parse XML, e cria `register_mcp_package()` + `mcp_setup_cli()` em `vf_core.setup_local` para a unificação DRY dos 5 pacotes MCP.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-core/src/vf_core/{ffmpeg,melt,qa_sheet,setup_local,__init__}.py` | Inspecionar implementações atuais de subprocesso, probe alfa, QA sheet e setup local |
| LER | `vf-broll/src/vf_broll/setup_local.py` | Confirmar o contrato exato dos 5 `setup_local.py` irmãos antes de extrair o helper compartilhado |
| LER | `vf-core/tests/{test_core_phase1_media,test_core_phase5_validator_and_mapping,test_setup_local}.py` | Conferir asserções de mídia, QA sheet e setup local |
| EDITAR | `vf-core/src/vf_core/ffmpeg.py` | (1) Promover `_kill_process_tree` para `kill_process_tree(process: subprocess.Popen[Any] \| None) -> None` (mantendo `_kill_process_tree = kill_process_tree`); (2) otimizar `probe_webm_has_alpha(path)` para fazer **1 único `ffprobe**` (`-show_entries stream=index,codec_type,width,height,pix_fmt:stream_tags=alpha_mode`) e testar alfa via `np.frombuffer(raw, dtype=np.uint8)[3::4].min() < 255` (sem `probe_media()` extra e sem cópia `raw[3::4]`) |
| EDITAR | `vf-core/src/vf_core/melt.py` | Reutilizar `kill_process_tree` de `vf_core.ffmpeg` (removendo duplicação local) |
| EDITAR | `vf-core/src/vf_core/qa_sheet.py` | (1) Ler `fps_num`, `fps_den` e `total_frames` em 1 único parse XML (evitando `validate_kdenlive_file` + `_profile_fps` duplicados quando o XML já foi validado); (2) extrair frames em paralelo com `ThreadPoolExecutor(max_workers=min(3, len(labelled)))` respeitando um `deadline` e `threading.Event` (`cancel_event`) compartilhados, usando arquivos/subpastas isolados por índice (`frame{position:03d}.png` / `sub{position:03d}/`) e preservando a ordem exata no contato final; (3) usar `kill_process_tree` no timeout |
| EDITAR | `vf-core/src/vf_core/setup_local.py` | Adicionar `register_mcp_package(...)` e `mcp_setup_cli(...)` com hooks injetáveis (`global_config_dirs_fn`, `project_root_fn`, `mcp_command_fn`, `guide_source_fn`, `run_self_check_fn`) preservando intactos `SetupError`, `run()` e `main()` existentes do `vf-core` |
| EDITAR | `vf-core/src/vf_core/__init__.py` | Reexportar `write_text_atomic`, `kill_process_tree`, `register_mcp_package` e `mcp_setup_cli` |
| EDITAR | `vf-core/tests/{test_core_phase5_validator_and_mapping,test_setup_local}.py` | Testar: `probe_webm_has_alpha` executando apenas 1 chamada `ffprobe` (contagem via spy/monkeypatch em `subprocess.run`/`run_ffmpeg_safe` sobre WebM real gerado por FFmpeg); `qa_sheet.py` paralelo preservando ordem dos frames e respeitando `cancel_event`/`timeout`; `register_mcp_package` criando/preservando `opencode.json` + backup + `AGENTS.md` + `VF_*_GUIDE.md` e recusando diretório global |
| NÃO TOCAR | `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-audio/*`, `vf-shorts/*`, `vf-motion/*` | Pacotes irmãos tratados nas Fases 3–5 |

**Contratos e Invariantes:**

* **`kill_process_tree(process: subprocess.Popen[Any] \| None) -> None`:** seguro para `None` ou processo já encerrado; no Windows usa `taskkill /F /T /PID <pid>` com fallback `process.kill()`, no POSIX `process.kill()` + `process.wait(timeout=5)`.
* **`qa_sheet.py` paralelo:** `max_workers = max(1, min(3, len(labelled)))`; se qualquer frame exceder `deadline` ou falhar criticamente, seta `cancel_event`, aguarda shutdown limpo e retorna erro estruturado `{"ok": False, "error_code": "qa_sheet_timeout", ...}`; a ordem dos frames na imagem `qa_contact_sheet.png` e no `qa_report.html` é sempre a ordem crescente de `position` (`0..N-1`).
* **`register_mcp_package(...)`:** preserva BOM UTF-8 se existir no `opencode.json`? (conferir padrão em `vf-broll/src/vf_broll/setup_local.py` ao ler!), cria `opencode.json.bak` antes de sobrescrever, recusa qualquer pasta sob `global_config_dirs_fn()`, preserva outros servidores MCP e variáveis `environment` existentes, injeta `PYTHONUTF8=1` e `PYTHONIOENCODING=utf-8` e usa `write_text_atomic`.

**Passos (ordem estrita):**

1. Ler todos os arquivos listados em `LER`.
2. Editar `ffmpeg.py`, `melt.py`, `qa_sheet.py`, `setup_local.py` e `__init__.py`.
3. Atualizar os 2 arquivos de teste listados.

**Edge Cases e Erros Previstos:**

* `qa_sheet.py` com apenas 1 frame -> executa direto sem abrir pool desnecessário (`max_workers=1`).
* `probe_webm_has_alpha` recebendo frame decodificado menor que `width * height * 4` -> retorna `False` sem `ValueError` no `np.frombuffer`.
* `register_mcp_package` com `opencode.json` inválido -> levanta `SetupError` fail-closed antes de gravar backup ou sobrescrever.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-core && uv run ruff check src tests && uv run pytest -q && uv run vf-core health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-core health` com `"ok": true`.

## Fase 3: `vf-motion` (Thread-Safety `MotionBrowserSession` + Tuning VP9a + DRY) + `vf-captions` (Cache de Fontes + `write_text_atomic`) [P0]

### TL;DR

Elimina o risco de falha do Playwright Sync API quando `MotionBrowserSession` é usada sob event loop (worker thread dedicada única), ativa flags de velocidade seguras no VP9a (`-row-mt 1 -cpu-used 4 -deadline good`) preservando alfa real, reutiliza `vf_core.kill_process_tree`, cacheia a varredura de fontes do SO em `vf-captions/presets.py` e reutiliza `vf_core.write_text_atomic` em `ass_writer.py`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-motion/src/vf_motion/{renderer,pipeline,subject_matte}.py` | Inspecionar `MotionBrowserSession`, flags FFmpeg VP9a e `_kill_process_tree` |
| LER | `vf-captions/src/vf_captions/{presets,ass_writer}.py` | Inspecionar `_installed_font_keys` e `_atomic_write` |
| LER | `vf-motion/tests/test_motion_phase{1_templates_and_render,2_kdenlive_and_mcp}.py` e `vf-captions/tests/test_captions_phase1_ass.py` | Conferir testes existentes de browser, alfa e fontes |
| EDITAR | `vf-motion/src/vf_motion/renderer.py` | (1) Substituir `_kill_process_tree` local por `vf_core.kill_process_tree` (mantendo alias `_kill_process_tree = kill_process_tree` se algum teste importar); (2) tornar `MotionBrowserSession` seguro sob event loop (quando `_has_running_loop()` for `True`, cria `ThreadPoolExecutor(max_workers=1)` interno e executa launch, `render_html_alpha_webm` e close sempre nessa mesma thread dedicada; sem event loop, roda na thread atual sem overhead); (3) adicionar `-row-mt 1 -cpu-used 4 -deadline good` no comando `libvpx-vp9` de `render_html_alpha_webm` (caso ausentes), preservando `-pix_fmt yuva420p` e `-auto-alt-ref 0` |
| EDITAR | `vf-motion/src/vf_motion/subject_matte.py` | Se houver `_kill_process_tree` duplicado, reutilizar `vf_core.kill_process_tree` |
| EDITAR | `vf-captions/src/vf_captions/presets.py` | Aplicar `@lru_cache(maxsize=1)` em `_installed_font_keys()` (retornando `frozenset[str]` imutável para impedir mutação acidental do cache) |
| EDITAR | `vf-captions/src/vf_captions/ass_writer.py` | Delegar `_atomic_write` para `vf_core.write_text_atomic` (preservando assinatura e comportamento UTF-8) |
| EDITAR | `vf-motion/tests/test_motion_phase1_templates_and_render.py` e `vf-captions/tests/test_captions_phase1_ass.py` | Testar: `MotionBrowserSession` renderizando 2 gráficos dentro de `asyncio.run(...)` com apenas 1 launch e `probe_webm_has_alpha == True`; `_installed_font_keys()` retornando `frozenset` cacheado (2ª chamada não re-escaneia `_font_roots()`) e respeitando `.cache_clear()` |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-broll/*`, `vf-audio/*`, `vf-shorts/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **`MotionBrowserSession` sob asyncio:** chamar `with MotionBrowserSession() as session: render_html_alpha_webm(..., browser=session)` dentro de uma corrotina `async def` (como ocorre em servidores FastMCP) não levanta erro de Playwright Sync API dentro de event loop e garante encerramento do browser e do executor em `__exit__`.
* **VP9a alfa intacto:** toda saída de `render_html_alpha_webm` continua passando `probe_webm_has_alpha(path) is True`.
* **Cache de fontes seguro:** `_installed_font_keys()` retorna `frozenset[str]` e suporta `_installed_font_keys.cache_clear()`.
* **Isolamento AST mantido:** `vf-captions/src/vf_captions/` continua com `0` imports de `vf_cut`.

**Passos (ordem estrita):**

1. Ler todos os arquivos listados em `LER`.
2. Editar `vf-motion/src/vf_motion/renderer.py` (e `subject_matte.py` somente se houver duplicação de `_kill_process_tree`).
3. Editar `vf-captions/src/vf_captions/{presets,ass_writer}.py`.
4. Atualizar os 2 arquivos de teste listados.

**Edge Cases e Erros Previstos:**

* Exceção durante render do 1º gráfico dentro de `MotionBrowserSession` sob event loop -> `__exit__` fecha o browser na mesma worker thread e faz `executor.shutdown(wait=True)` sem deixar Chromium órfão.
* Teste monkeypatching `_font_roots` em `vf-captions` -> chamar `_installed_font_keys.cache_clear()` no teste novo e verificar que nenhum teste existente quebra.

**Validação (PASS/FAIL):**

* **Comando:** `(cd vf-motion && uv run ruff check src tests && uv run pytest -q && uv run vf-motion health) && (cd vf-captions && uv run ruff check src tests && uv run pytest -q && uv run vf-captions health)`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` em `vf-motion` e `vf-captions` e ambos os `health` com `"ok": true`.

## Fase 4: `vf-broll` — Pré-Recorte `.mkv` Paralelo (`max_workers=3`) e Sync de Documentação [P0]

### TL;DR

Paraleliza o preparo de clipes B-roll em `vf-broll/src/vf_broll/pipeline.py` com `ThreadPoolExecutor(max_workers=min(3, count))` (deadline + cancelamento rápido + ordem determinística preservada) e atualiza a seção `## Movimentos` de `vf-broll/README.md` com os 10 movimentos suportados.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-broll/src/vf_broll/pipeline.py` e `vf-broll/README.md` | Inspecionar loop atual de preparo de vídeo/imagem (`_prepare_video_clip`, `_prepare_image_asset`, `apply_broll_project`) e avisos gerados |
| LER | `vf-broll/tests/test_broll_phase2_kdenlive_e2e.py` e `test_broll_phase3_mcp_cli_setup.py` | Conferir asserções de `apply_broll_project`, nomes de assets e contratos de docs |
| EDITAR | `vf-broll/src/vf_broll/pipeline.py` | Paralelizar o preparo de múltiplos itens aprovados (`>= 2`) usando `ThreadPoolExecutor(max_workers=min(3, len(tasks)))` com `threading.Event` (`cancel_event`) e `TaskProgress` thread-safe; coletar resultados por índice original garantindo ordem determinística de `assets`, `warnings` e `review_items`, e cancelamento rápido de tarefas pendentes se alguma falhar |
| EDITAR | `vf-broll/README.md` | Atualizar a lista em `## Movimentos` para incluir os 10 movimentos (`zoom_in`, `zoom_out`, `pan_left`, `pan_right`, `tilt_up`, `tilt_down`, `diagonal_kb`, `slide_in_right`, `slide_in_bottom`, `static`) |
| EDITAR | `vf-broll/tests/test_broll_phase2_kdenlive_e2e.py` | Adicionar teste de preparo paralelo com `>= 4` vídeos B-roll reais comprovando ordem determinística no manifesto/`.kdenlive`, duração exata e propagação limpa de falha em um item sem deixar `.tmp` órfão |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-audio/*`, `vf-shorts/*`, `vf-motion/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **Determinismo total sob paralelismo:** a lista de `AssetEntry`, `ReviewItem` e `warnings` produzida com `max_workers=3` é idêntica em ordem e conteúdo à execução sequencial.
* **Isolamento por item:** cada worker grava em seu próprio caminho `assets/broll/{asset_id}.mkv` / `.png` via arquivo temporário com UUID, sem compartilhar estado mutável fora do retorno da função worker (exceto `TaskProgress.update`, que é protegido por lock).
* **Cancelamento rápido:** se um item levantar exceção, `cancel_event.set()` impede que workers ainda não iniciados disparem novos FFmpegs, cancela futures pendentes e propaga a primeira exceção.

**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Extrair função pura de preparo por item (`_prepare_single_placement(...)`) e executá-la com `ThreadPoolExecutor(max_workers=min(3, len(approved_items)))` quando houver `>= 2` itens (ou direto quando `1` item).
3. Atualizar `vf-broll/README.md` e `vf-broll/tests/test_broll_phase2_kdenlive_e2e.py`.

**Edge Cases e Erros Previstos:**

* `0` ou `1` item aprovado -> executa sem abrir `ThreadPoolExecutor`.
* 2 itens com `asset_id` diferente mas mesma mídia de origem (`source_url`/`candidate_id`) -> warning `"broll_duplicate_source"` continua emitido em ordem determinística na consolidação pós-pool.
* Falha no item 1 de 4 -> `cancel_event` ativado, exceção original propagada sem corromper `job_state.json`.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-broll && uv run ruff check src tests && uv run pytest -q && uv run vf-broll health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-broll health` com `"ok": true`.

## Fase 5: Unificação DRY dos 5 `setup_local.py`, Limpeza de `PLAN-vf-studio-v2.4.0.md` e Validação Global [P1]

### TL;DR

Refatora os 5 `setup_local.py` (`vf-audio`, `vf-broll`, `vf-captions`, `vf-motion`, `vf-shorts`) para delegar ao `register_mcp_package()`/`mcp_setup_cli()` do `vf-core` preservando todos os hooks de teste, remove `PLAN-vf-studio-v2.4.0.md` da raiz após verificação e executa a validação global nos 7 pacotes.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `{vf-audio,vf-broll,vf-captions,vf-motion,vf-shorts}/src/*/setup_local.py` | Conferir nomes de servidor MCP, scripts, guias (`VF_*_GUIDE.md`) e símbolos expostos em cada módulo |
| LER | `vf-audio/tests/test_audio_phase4_mcp_cli_setup.py`, `vf-broll/tests/test_broll_phase3_mcp_cli_setup.py`, `vf-captions/tests/test_captions_phase3_mcp_cli_setup.py`, `vf-shorts/tests/test_shorts_phase3_mcp_cli_setup.py`, `vf-motion/tests/test_motion_phase2_kdenlive_and_mcp.py` | Verificar todos os `monkeypatch` e símbolos testados em cada `setup_local.py` |
| EDITAR | `vf-audio/src/vf_audio/setup_local.py` | Delegar `run()` e `main()` para `vf_core.setup_local.register_mcp_package` / `mcp_setup_cli` mantendo `SetupError`, `_global_config_dirs`, `_project_root`, `_mcp_command`, `_guide_source`, `run_self_check`, `run` e `main` |
| EDITAR | `vf-broll/src/vf_broll/setup_local.py` | Mesmo wrapper enxuto delegando ao `vf_core.setup_local` |
| EDITAR | `vf-captions/src/vf_captions/setup_local.py` | Mesmo wrapper enxuto delegando ao `vf_core.setup_local` |
| EDITAR | `vf-motion/src/vf_motion/setup_local.py` | Mesmo wrapper enxuto delegando ao `vf_core.setup_local` |
| EDITAR | `vf-shorts/src/vf_shorts/setup_local.py` | Mesmo wrapper enxuto delegando ao `vf_core.setup_local` |
| REMOVER | `PLAN-vf-studio-v2.4.0.md` | Remover plano histórico da raiz após confirmar ausência de referências em `*/tests/` |
| NÃO TOCAR | `vf-cut/*`, `vf-core/src/*` | `vf-cut` congelado; `vf-core` já consolidado na Fase 2 |

**Contratos e Invariantes:**

* **Compatibilidade total de monkeypatch:** dentro de cada `setup_local.py`, `run()` repassa as funções do próprio módulo (`global_config_dirs_fn=_global_config_dirs`, `mcp_command_fn=_mcp_command`, `guide_source_fn=_guide_source`, `run_self_check_fn=run_self_check`) para `register_mcp_package(...)`, garantindo que qualquer teste que faça `monkeypatch.setattr(setup_local, ...)` continue funcionando sem alterar os testes.
* **`SetupError` preservado:** cada módulo reexporta ou herda `vf_core.setup_local.SetupError` de modo que `pytest.raises(setup_local.SetupError)` passe em todos os 5 pacotes.

**Passos (ordem estrita):**

1. Ler os 5 `setup_local.py` e os 5 arquivos de teste listados em `LER`.
2. Refatorar os 5 `setup_local.py` para wrappers curtos sobre `vf_core.setup_local.register_mcp_package` e `mcp_setup_cli`.
3. Verificar via busca que nenhum arquivo em `*/tests/` referencia `PLAN-vf-studio-v2.4.0.md`; remover o arquivo se não houver referência.
4. Executar a validação global nos 7 pacotes + `tools/configure_apis.py`.

**Edge Cases e Erros Previstos:**

* Teste de um pacote verificando `isinstance(exc, setup_local.SetupError)` -> usar `from vf_core.setup_local import SetupError` (mesma classe) nos 5 módulos.
* Teste chamando `setup_local._project_root()` diretamente -> manter `_project_root()` apontando para `Path(__file__).resolve()` do próprio pacote (não do `vf-core`!).

**Validação (PASS/FAIL):**

* **Comando:**
```bash
(cd vf-core && uv run ruff check src tests ../tools/configure_apis.py && uv run pytest -q && uv run vf-core health) && (cd vf-cut && uv run ruff check src tests && uv run pytest -q && uv run vf-cut health) && (cd vf-captions && uv run ruff check src tests && uv run pytest -q && uv run vf-captions health) && (cd vf-broll && uv run ruff check src tests && uv run pytest -q && uv run vf-broll health) && (cd vf-audio && uv run ruff check src tests && uv run pytest -q && uv run vf-audio health) && (cd vf-shorts && uv run ruff check src tests && uv run pytest -q && uv run vf-shorts health) && (cd vf-motion && uv run ruff check src tests && uv run pytest -q && uv run vf-motion health)

```


* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` nos 7 pacotes (`vf-core`, `vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`, `vf-shorts`, `vf-motion`) e todos os `health` retornando `"ok": true`. 
