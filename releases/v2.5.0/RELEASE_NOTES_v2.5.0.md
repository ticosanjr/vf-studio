# vf-studio v2.5.0 — Refatoração técnica: Windows sem bugs silenciosos, paralelismo em qa_sheet/broll e setups MCP unificados — 2026-12-11

Release de refatoração pura (zero funcionalidades novas, `vf-cut/*`
congelado, versões dos pacotes inalteradas) sobre a v2.4.0,
implementando o `PLAN-vf-studio-v2.5.0.md` em 5 fases sequenciais:
elimina bugs silenciosos no Windows, acelera gargalos reais com
paralelismo determinístico e unifica os setups locais dos MCPs via
`vf-core` — sem nenhum `.mp4` automático nos fluxos normais.

## Fase 1 — `vf-core` + `tools/configure_apis.py`: correções Windows

- Caminhos comparados com `os.path.normcase(str(resolved))` em
  `clean_project_cache` e no catálogo do validator
  (`_load_catalogs`/`_catalog_lookup`, inclusive basenames):
  referência com variação de caixa não apaga mais arquivo usado.
- `write_text_atomic(path, content, *, encoding="utf-8")` promovido
  em `workspace.py` (temp com UUID + `os.replace`, alias mantido);
  `_write_text_atomic` local do validator (sem UUID) removido.
- `TaskProgress._write` serializado com `threading.Lock`: updates
  concorrentes de `ThreadPoolExecutor` não intercalam nem corrompem
  o JSON de progresso.
- `SearchCache` otimizado: snapshot em memória invalidado por
  `(st_mtime_ns, st_size)` (hit sem releitura) e pruning de
  entradas expiradas (`now - saved_at > ttl`) no `set()`.
- Validator com **um único parse XML** (`parsed_root` compartilhado
  com `validate_kdenlive_file`).
- Paridade exata garantida por teste entre `_BUILTIN_THEMES` e
  `themes/*.json`; `_default_http_get` fecha resposta e
  `HTTPError` (com guarda para mocks sem `close`).

## Fase 2 — `vf-core`: kill único, probe alfa 1-pass, qa_sheet paralelo, setup DRY

- `kill_process_tree(process | None)` público em `vf_core.ffmpeg`
  (alias `_kill_process_tree` mantido), reutilizado por `melt.py`;
  seguro para `None`/processo encerrado (POSIX `killpg` + `wait`,
  Windows `taskkill /F /T /PID` com fallback).
- `probe_webm_has_alpha` em **1 único `ffprobe`**
  (`-show_entries stream=...:stream_tags=alpha_mode`) + decode via
  `libvpx-vp9` e view NumPy zero-copy
  (`np.frombuffer(...)[3::4].min() < 255`), sem cópia de bytes.
- `qa_sheet` paralelo: `ThreadPoolExecutor(max_workers=min(3, n))`
  com `deadline`/`cancel_event` compartilhados, arquivos isolados
  por índice e ordem final sempre crescente de `position`;
  `fps`/`total_frames` lidos em 1 único parse XML.
- `register_mcp_package()` + `mcp_setup_cli()` em
  `vf_core.setup_local` com hooks injetáveis (recusa diretório
  global, backup antes de escrever, preserva outros servidores e
  `environment`, injeta env UTF-8, escrita atômica).

## Fase 3 — `vf-motion` thread-safe/VP9a + `vf-captions` cache/escrita

- `MotionBrowserSession` seguro sob event loop: com loop rodando,
  launch/render/close executam numa única worker thread dedicada
  (`ThreadPoolExecutor(max_workers=1)`); sem loop, thread atual
  sem overhead. `render_html_alpha_webm(browser=session)` despacha
  para essa thread; browser cru mantém o caminho direto.
- Tuning VP9a no encode alfa: `-row-mt 1 -cpu-used 4
  -deadline good`, preservando `-pix_fmt yuva420p` e
  `-auto-alt-ref 0` (alfa real validado).
- `_kill_process_tree` reutilizado de `vf_core`
  (renderer e `subject_matte`), sem duplicação local.
- `vf-captions`: `@lru_cache(maxsize=1)` em
  `_installed_font_keys()` retornando `frozenset` imutável;
  `_atomic_write` delegando para `vf_core.write_text_atomic`.

## Fase 4 — `vf-broll`: pré-recorte `.mkv` paralelo

- Preparo de placements extraído para `_prepare_single_placement`
  e executado com `ThreadPoolExecutor(max_workers=min(3, n))`
  (direto sem pool com 0–1 item), `cancel_event` impedindo novos
  FFmpegs após a primeira falha, futures pendentes canceladas e
  exceção original propagada sem manifesto gravado.
- Determinismo total: ids únicos no pré-pass sequencial, warnings
  de duplicidade no pré-pass existente e consolidação por índice
  original — `assets`, `review_items` e warnings na ordem
  sequencial exata; `TaskProgress` atualizado pelos workers.
- README do pacote com os 10 movimentos na seção `## Movimentos`.

## Fase 5 — Unificação dos 5 `setup_local.py` + limpeza + gate global

- `vf-audio`, `vf-broll`, `vf-captions`, `vf-motion` e `vf-shorts`
  delegam `run()`/`main()` ao `register_mcp_package`/
  `mcp_setup_cli` do core, mantendo `_global_config_dirs`,
  `_project_root`, `_mcp_command`, `_guide_source` e
  `run_self_check` próprios (monkeypatch por módulo continua
  funcionando); `SetupError` é a mesma classe do core nos 5.
- Parâmetro opcional `preserve_bom` no `register_mcp_package`
  (default preserva; wrappers passam `False`) para reproduzir o
  descarte de BOM que os testes pré-existentes dos pacotes exigem.
- Removido `PLAN-vf-studio-v2.4.0.md` (sem referências em testes).

## Validação

Gate global dos 7 pacotes verde (com melt real): ruff limpo em
todos (**incluindo `tools/configure_apis.py`**), `0 failed`
(vf-core 123+1 skipped, vf-captions 73+1 skipped, vf-broll 60,
vf-motion 48, vf-cut/vf-audio/vf-shorts inalterados) e todos os
`health` com `"ok": true` top-level.
