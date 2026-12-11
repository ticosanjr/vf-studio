## TL;DR

* **Objetivo:** Otimizar performance, eliminar condições de corrida/vazamento de handles no Windows, remover duplicações DRY e sincronizar versões/limpeza no `vf-studio` sem adicionar funcionalidades novas e mantendo `vf-cut/*` congelado.
* **Plano:** 5 fases em ordem sequencial (`Fase 1` -> `Fase 5`).
* **Critério global de pronto:** `ruff check src tests` e `pytest -q` com exit code `0` e `0 failed` nos 7 pacotes (`vf-core`, `vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`, `vf-shorts`, `vf-motion`) + `tools/{configure_apis,vf_studio_setup}.py`, todos os `health` retornando `"ok": true` e `PLAN-vf-studio-v2.6.0.md` removido.

## Protocolo de Execução (OpenCode | DeepSeek V4.1 Flash 1017)

* Execute 1 fase por sessão limpa, respeitando estritamente a ordem numérica (`Fase 1` -> `Fase 5`).
* Leia SOMENTE os arquivos listados em `LER` e `EDITAR` da fase atual antes de editar.
* **Proibido:** tocar arquivos fora da lista; adicionar funcionalidades novas ou quebrar contratos públicos existentes; truncar código (`...`, `TODO`, `pass`, placeholders); silenciar exceções; desativar, pular ou enfraquecer testes/linters; adicionar dependências não listadas; colocar `@lru_cache` em `find_ffmpeg`, `find_ffprobe`, `find_melt` ou `find_windows_browser`; importar `vf_core` em `tools/vf_studio_setup.py`; mockar `ffmpeg`/`ffprobe`/`melt` nos testes de mídia (HTTP em testes unitários usa `httpx.MockTransport`); escrever a flag NVENC proibida com underscore sob `src/`; tocar no `opencode.json` global (`~/.config/opencode/` ou `%APPDATA%\opencode`); tocar em `vf-cut/*`.
* **Qualidade obrigatória no escopo tocado:** funções curtas e coesas, *early returns*, DRY, tipagem estrita, remoção de código morto e imports não usados.
* **Circuit Breaker:** Execute a validação exata ao final da fase. Em falha, faça no máximo 2 tentativas de correção focada. Persistindo o erro, PARE imediatamente e retorne: arquivo, linha, causa provável e output bruto do erro.

## Fase 1: `vf-core` + `tools/vf_studio_setup.py` — Thread-Safety (`SearchCache`), Handles Windows, XML 1-Pass no `melt.py`, `fold_text` Compartilhado e Escrita Atômica com UUID [P0]

### TL;DR

Blinda `vf-core` e `tools/vf_studio_setup.py` contra condições de corrida e travamento de handles/pipes no Windows (`SearchCache` com lock, `qa_sheet` fechando imagens Pillow + subpastas isoladas por frame, `melt.py` com 1 único `ET.parse` e stderr seguro, `audio.py`/`env.py`/`progress.py`/`vf_studio_setup.py` com escrita atômica UUID) e centraliza `fold_text` + cache de índice de fontes.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-core/src/vf_core/{workspace,progress,env,audio,melt,qa_sheet,fonts,transcript,__init__}.py` e `tools/vf_studio_setup.py` | Inspecionar implementações atuais antes de editar |
| LER | `vf-core/tests/{test_core_phase1_media,test_core_phase2_kdenlive_and_melt,test_core_phase5_validator_and_mapping,test_core_phase6_themes_env_workspace,test_studio_setup}.py` | Conferir contratos e testes existentes |
| EDITAR | `vf-core/src/vf_core/workspace.py` | (1) Proteger `SearchCache._load`, `get` e `set` com `threading.Lock()`; (2) resetar `_snapshot_key = None` e `_snapshot_payload = None` quando `cache_path` não existir; (3) em `clean_project_cache`, falhar fail-closed (`ValueError("invalid_manifest_json")`) se algum arquivo em `manifests/*.json` estiver corrompido (nunca apagar pools quando um manifesto não puder ser lido) |
| EDITAR | `vf-core/src/vf_core/progress.py` e `vf-core/src/vf_core/env.py` | (1) Em `progress.py`, delegar escrita atômica para `write_text_atomic` e evitar escrita duplicada quando `self.filename == f"progress_{safe_stage}.json"`; (2) em `env.py`, delegar gravação final de `upsert_env_key` para `write_text_atomic` (UUID + limpeza garantida de `.tmp` em erro) |
| EDITAR | `vf-core/src/vf_core/audio.py` | (1) Em `normalize_loudness_2pass`, usar sufixo UUID nos WAVs temporários (`temporary` e `corrected`) e garantir remoção de todos em bloco `finally`; (2) no leitor WAV, tratar `nframes == 0` retornando array `float32` vazio sem crash |
| EDITAR | `vf-core/src/vf_core/melt.py` | (1) Fazer **1 único `ET.parse(project)**` em `render_kdenlive_mp4`, passando `parsed_root=root` para `validate_kdenlive_file` e extraindo `fps_num`/`fps_den` do mesmo `root`; (2) garantir que `_run_melt` drene `stderr` com segurança (ou redirecione para arquivo temporário fechado antes da leitura/remoção) sem risco de deadlock de pipe 4 KB no Windows |
| EDITAR | `vf-core/src/vf_core/qa_sheet.py` | (1) Garantir em `_fallback_frame_via_mkv` que cada chamada use diretório temporário exclusivo (impedindo colisão em `project.mkv` sob `ThreadPoolExecutor`); (2) propagar `cancel_event` para `_extract_frame_png`/`_fallback_frame_via_mkv` checando antes de cada spawn; (3) garantir `with Image.open(frame_path) as image:` em `_build_contact_sheet` para não manter handles abertos durante limpeza do `TemporaryDirectory` no Windows |
| EDITAR | `vf-core/src/vf_core/fonts.py`, `vf-core/src/vf_core/transcript.py` e `vf-core/src/vf_core/__init__.py` | (1) Em `fonts.py`, usar `os.scandir` em helper cacheado `@lru_cache(maxsize=1)` `_discover_font_files()` (suportando `.cache_clear()`) para evitar varredura repetida de `C:\Windows\Fonts`; (2) em `transcript.py`, adicionar `fold_text(text: str) -> str` (NFKD + remoção de marcas combinantes + `casefold()`); (3) reexportar `fold_text` em `vf-core/src/vf_core/__init__.py` |
| EDITAR | `tools/vf_studio_setup.py` | Sem importar `vf_core`, atualizar `_write_config` para usar arquivo temporário com `uuid4().hex` + `os.replace` + limpeza de `.tmp` em `except` e preservar BOM UTF-8 se `opencode.json` já possuía BOM |
| EDITAR | `vf-core/tests/{test_core_phase1_media,test_core_phase6_themes_env_workspace,test_studio_setup}.py` | Testar: `SearchCache` concorrente em threads (`ThreadPoolExecutor`) sem corrupção + invalidação ao apagar arquivo; `clean_project_cache` falhando fail-closed com manifesto corrompido sem deletar `broll_pool`; `fold_text("Ação Épica")` -> `"acao epica"`; leitor WAV com 0 frames; `vf_studio_setup._write_config` preservando BOM UTF-8 e não deixando `.tmp` |
| NÃO TOCAR | `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-audio/*`, `vf-shorts/*`, `vf-motion/*` | Pacotes irmãos tratados nas fases seguintes |

**Contratos e Invariantes:**

* **`fold_text(text: str) -> str`:** normaliza com `unicodedata.normalize("NFKD", str(text or "").casefold())` removendo caracteres com `unicodedata.combining(ch) != 0`.
* **`SearchCache`:** todas as operações de leitura/atualização de `_snapshot_key`, `_snapshot_payload` e arquivo em disco são serializadas pelo `self._lock = threading.Lock()`.
* **`tools/vf_studio_setup.py`:** permanece 100% stdlib (zero import de `vf_core`) para funcionar durante bootstrap antes do `uv sync`.
* **Handles Windows:** todo arquivo temporário e toda imagem Pillow abertos em `qa_sheet.py`, `melt.py` e `audio.py` são fechados antes de `os.replace` ou encerramento de `TemporaryDirectory`.

**Passos (ordem estrita):**

1. Ler todos os arquivos listados em `LER`.
2. Editar `workspace.py`, `progress.py`, `env.py`, `audio.py`, `melt.py`, `qa_sheet.py`, `fonts.py`, `transcript.py`, `__init__.py` e `tools/vf_studio_setup.py`.
3. Atualizar os 3 arquivos de teste listados.

**Edge Cases e Erros Previstos:**

* `clean_project_cache` com `manifests/broll.json` contendo JSON truncado -> levanta `ValueError("invalid_manifest_json")` e mantém 100% dos arquivos em `broll_pool/` e `audio_pool/`.
* `TaskProgress(work_dir, "motion", 5, filename="progress_motion.json")` -> grava `progress_motion.json` apenas uma vez por update.
* `SearchCache.cache_path` apagado externamente após `set()` -> próximo `get()` retorna `None` e limpa snapshot em memória.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-core && uv run ruff check src tests ../tools/configure_apis.py ../tools/vf_studio_setup.py && uv run pytest -q && uv run vf-core health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-core health` com `"ok": true`.

## Fase 2: `vf-motion` — Paralelismo Seguro (`max_workers=2`), Limpeza Estrita de Perfis Chromium/Logs e Blindagem SVG (`NaN`/`inf`) [P0]

### TL;DR

Acelera lotes multi-gráfico do `motion_apply` (~2× mais rápido em 5 animações HTML) rodando até 2 workers isolados simultâneos com lock em `motion_apply_result.json`, garante remoção de diretórios temporários/logs fechados no Windows, blinda `_number()` e gráficos SVG contra `NaN`/`inf` e usa `vf_core.fold_text` em `camera_fx.py`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-motion/src/vf_motion/{renderer,pipeline,templates,camera_fx}.py` | Inspecionar worker isolado, loop de `apply_motion_project`, templates SVG e `_fold` |
| LER | `vf-motion/tests/test_motion_phase{1_templates_and_render,2_kdenlive_and_mcp}.py` | Conferir asserções de render isolado, `motion_apply_result.json`, templates e `camera_fx` |
| EDITAR | `vf-motion/src/vf_motion/renderer.py` | (1) Garantir em `render_html_alpha_webm` e `render_html_alpha_webm_isolated` que o handle do arquivo de `stderr` do FFmpeg seja fechado (`with open(...)` ou `.close()`) ANTES de ler a cauda ou remover o diretório temporário no Windows; (2) garantir remoção best-effort (`shutil.rmtree(..., ignore_errors=True)`) do `--user-data-dir` temporário do Chromium e do arquivo `spec.json` do worker em `finally`, tanto em sucesso quanto em timeout/exceção |
| EDITAR | `vf-motion/src/vf_motion/pipeline.py` | (1) Quando `apply_motion_project` tiver `>= 2` placements HTML independentes (`graphic`/`lower_third`/`callout_box`/etc.), renderizá-los via `ThreadPoolExecutor(max_workers=min(2, len(html_jobs)))` com `cancel_event` compartilhado e `threading.Lock()` protegendo gravações incrementais de `motion_apply_result.json` e `TaskProgress`; (2) consolidar `assets`, `items_status` e `warnings` sempre na ordem determinística original dos placements; (3) em erro fail-closed, sinalizar `cancel_event`, cancelar futures pendentes e persistir `motion_apply_result.json` com `status="failed"` antes de propagar |
| EDITAR | `vf-motion/src/vf_motion/templates.py` | (1) Em `_number(value, default=0.0)`, rejeitar `NaN`/`inf` (`not math.isfinite(parsed)`) retornando `default`; (2) validar em `_line_chart`, `_donut_chart`, `_comparison_table`, `_timeline_steps` e `_bullet_checklist` listas vazias/inválidas de forma fail-closed ou limpa (zero divisão por zero e zero `"nan"`/`"inf"` no HTML/SVG) |
| EDITAR | `vf-motion/src/vf_motion/camera_fx.py` | Substituir `_fold` local por `fold_text` de `vf_core` (mantendo `_fold = fold_text` se algum teste importar diretamente) |
| EDITAR | `vf-motion/tests/test_motion_phase{1_templates_and_render,2_kdenlive_and_mcp}.py` | Testar: `apply_motion_project` com `3` gráficos HTML em paralelo preservando ordem exata em `assets`/`items_status` e `has_alpha == True` em todos; falha no 2º item persistindo `motion_apply_result.json` (`status="failed"`) sem deixar temp dirs órfãos; `render_template("line_chart", ...)` e `donut_chart` com `float("nan")`/`"inf"` sem emitir `"nan"` no SVG |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-audio/*`, `vf-shorts/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **Paralelismo limitado (`max_workers <= 2`):** `apply_motion_project` nunca abre mais de 2 subprocessos Chromium+VP9 simultâneos; para `1` gráfico HTML executa direto sem abrir pool.
* **Determinismo de saída:** `assets`, `items_status` e `warnings` do `MotionApplyResult` mantêm exatamente a ordem de entrada dos `placements`.
* **Zero `NaN`/`inf` em SVG:** `_number(float("nan"), 0.0) == 0.0` e `_number(float("inf"), 0.0) == 0.0`.

**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Editar `renderer.py`, `pipeline.py`, `templates.py` e `camera_fx.py`.
3. Atualizar os 2 arquivos de teste de `vf-motion`.

**Edge Cases e Erros Previstos:**

* `apply_motion_project` com 1 item `text_behind` + 2 gráficos HTML -> `text_behind` mantém ordem de `z_hint` correta e não disputa `motion_apply_result.json` sem lock.
* Windows segurando handle de arquivo dentro do `--user-data-dir` por alguns ms após `kill_process_tree` -> `shutil.rmtree(profile_dir, ignore_errors=True)` não mascara o erro original (`motion_render_timeout`).

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-motion && uv run ruff check src tests && uv run pytest -q && uv run vf-motion health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-motion health` com `"ok": true`.

## Fase 3: `vf-captions` — Índice O(1) no Reuso CTC, Monotonicidade de Centissegundos no ASS, Extração Seletiva de Áudio e DRY [P0]

### TL;DR

Acelera o reuso de `aligned_words.json` com índice O(1) por sequência normalizada antes do `SequenceMatcher`, garante monotonicidade estrita em centissegundos no `.ass` (eliminando eventos zero-length ou sobrepostos após arredondamento), evita extrair áudio fora das janelas selecionadas quando `dialogue_a1_norm.wav` não existir e reutiliza `vf_core.fold_text`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-captions/src/vf_captions/{aligner,ass_writer,pipeline,smart_selector}.py` | Inspecionar `_match_cut_cache_sentence`, `_active_word_events`, carregamento de áudio em `pipeline.py` e `_fold_token` |
| LER | `vf-captions/tests/{test_captions_phase1_ass,test_captions_sync_fix,test_captions_styles_and_smart}.py` | Conferir asserções de ASS, alinhamento e smart selector |
| EDITAR | `vf-captions/src/vf_captions/aligner.py` | (1) Pré-indexar as entradas de `aligned_words.json` por tupla de tokens normalizados (`dict[tuple[str, ...], list[...]]`) uma única vez antes do loop de sentenças, fazendo lookup O(1) antes do fallback `SequenceMatcher` (desempate por menor distância temporal); (2) garantir fechamento/remoção em `finally` de qualquer WAV temporário criado no alinhamento |
| EDITAR | `vf-captions/src/vf_captions/ass_writer.py` | Em `_active_word_events` e `_karaoke_events`, quantizar bordas em centissegundos inteiros (`int(round(t * 100))`) garantindo `start_cs >= prev_end_cs` e `end_cs >= start_cs + 1` (eliminando eventos de duração `0.00 s` ou sobrepostos por arredondamento de float no libass/Kdenlive) |
| EDITAR | `vf-captions/src/vf_captions/pipeline.py` | Quando `dialogue_a1_norm.wav` não existir e o clamp acústico precisar extrair áudio via `BaseTimeline`/`source_video`, extrair apenas a faixa necessária até `max(chunk.end_sec) + 0.5` (ou somente os clipes que intersectam os chunks, evitando decodificar 15 min inteiros em `caption_mode="first_seconds"`/`"smart"`), sempre limpando WAV temporário em `finally` |
| EDITAR | `vf-captions/src/vf_captions/smart_selector.py` | Delegar `_fold_token` para `vf_core.fold_text` (mantendo filtragem de caracteres não-alfanuméricos existente) |
| EDITAR | `vf-captions/tests/{test_captions_phase1_ass,test_captions_sync_fix}.py` | Testar: duas palavras muito curtas adjacentes (`1.004 s -> 1.006 s` e `1.006 s -> 1.009 s`) gerando eventos ASS estritamente crescentes em centissegundos com duração `>= 0.01 s` e sem sobreposição; lookup O(1) no cache do `vf-cut` mostrando a ocorrência mais próxima no tempo quando a frase aparece 2 vezes no vídeo |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-broll/*`, `vf-audio/*`, `vf-shorts/*`, `vf-motion/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **Monotonicidade ASS:** para todo par de linhas `Dialogue:` consecutivas no `.ass`, `start_cs[i] >= end_cs[i-1]` e `end_cs[i] >= start_cs[i] + 1`.
* **Isolamento AST mantido:** `vf-captions/src/vf_captions/` continua com `0` imports de `vf_cut`.
* **Zero vazamento de temporários:** nenhum WAV auxiliar de extração/alinhamento permanece em disco após retorno ou exceção.

**Passos (ordem estrita):**

1. Ler todos os arquivos listados em `LER`.
2. Editar `aligner.py`, `ass_writer.py`, `pipeline.py` e `smart_selector.py`.
3. Atualizar `test_captions_phase1_ass.py` e `test_captions_sync_fix.py`.

**Edge Cases e Erros Previstos:**

* Chunk com 5 palavras espremidas em `0.03 s` -> cada evento recebe `>= 0.01 s` sem nunca gerar `end_cs < start_cs`.
* Cache `aligned_words.json` com duas frases idênticas em `t=10 s` e `t=200 s` -> sentença em `t=198 s` escolhe a entrada de `t=200 s`.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-captions && uv run ruff check src tests && uv run pytest -q && uv run vf-captions health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-captions health` com `"ok": true`.

## Fase 4: `vf-broll` + `vf-audio` — Fim dos Gargalos N+1 (Batch Deduplicado + Catálogo 1-Write no `vf-broll`; Extração em Lote + Deduplicação/Paralelismo de SFX no `vf-audio`) [P1]

### TL;DR

Elimina I/O e spawns N+1 nos dois pacotes de mídia: `broll_search_batch` deduplica queries idênticas, roda buscas com concorrência limitada (`max_workers=2`) e grava `broll_catalog.json` uma única vez ao fim do lote; `vf-broll/pipeline.py` carrega o catálogo uma única vez; `vf-audio/dialogue.py` substitui N spawns de FFmpeg em `measure_dialogue_gain_db` por extração em lote; `vf-audio/pipeline.py` deduplica e paraleliza (`max_workers=3`) o preparo dos WAVs de SFX e corrige a tipagem de `cues.py`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-broll/src/vf_broll/{providers,pipeline,slot_selector}.py` | Inspecionar `search_broll_batch`, leitura/escrita de `broll_catalog.json`, `apply_broll_project` e `_fold` |
| LER | `vf-audio/src/vf_audio/{dialogue,pipeline,cues}.py` | Inspecionar `measure_dialogue_gain_db`, preparo de música/SFX em `apply_audio_project` e tipos em `cues.py` |
| LER | `vf-broll/tests/test_broll_phase{1_providers_and_motion,2_kdenlive_e2e}.py` e `vf-audio/tests/test_audio_phase{2_ducking_and_cues,3_kdenlive_e2e}.py` | Conferir testes existentes de batch, apply, loudness e SFX |
| EDITAR | `vf-broll/src/vf_broll/providers.py` | Em `search_broll_batch`: (1) deduplicar consultas idênticas `(query_norm, kind, orientation, limit)` dentro do mesmo lote para não repetir chamadas HTTP nem downloads; (2) executar as consultas únicas com `ThreadPoolExecutor(max_workers=min(2, len(unique)))` (ou sequencial para 1 query) reutilizando o `SearchCache` thread-safe; (3) consolidar e gravar `broll_catalog.json` **1 única vez** atomicamente ao final do lote (eliminando N reescritas completas do JSON), preservando a ordem exata das entradas do lote |
| EDITAR | `vf-broll/src/vf_broll/pipeline.py` e `vf-broll/src/vf_broll/slot_selector.py` | (1) Em `pipeline.py`, carregar `broll_catalog.json` uma única vez no início de `apply_broll_project` e cachear `probe_media(path)` por caminho resolvido durante a chamada; garantir remoção de temporários `.tmp` em `finally`; (2) em `slot_selector.py`, delegar `_fold` para `vf_core.fold_text` |
| EDITAR | `vf-audio/src/vf_audio/dialogue.py` | Em `measure_dialogue_gain_db`, substituir o loop de 1 spawn `ffmpeg` por segmento por extração em lote (reutilizando filtro `atrim` + `concat` em grupos de até 16 segmentos, mesmo padrão de `_extract_batch`), reduzindo de N para 1–2 spawns de `ffmpeg` sem mudar o áudio medido |
| EDITAR | `vf-audio/src/vf_audio/pipeline.py` e `vf-audio/src/vf_audio/cues.py` | (1) Em `pipeline.py`, deduplicar preparo de SFX pela chave `(os.path.normcase(str(resolved_source)), round(max_duration_sec, 3))` dentro do mesmo lote para converter cada som reutilizado apenas 1 vez; quando houver `>= 2` assets de áudio distintos a preparar, prepará-los com `ThreadPoolExecutor(max_workers=min(3, count))` com `cancel_event` e ordem determinística; (2) em `cues.py`, corrigir anotação de `anchors` para `list[tuple[float, float, SfxCategory, str, list[str]]]` |
| EDITAR | `vf-broll/tests/test_broll_phase1_providers_and_motion.py` e `vf-audio/tests/test_audio_phase{2_ducking_and_cues,3_kdenlive_e2e}.py` | Testar: `search_broll_batch` com 2 queries duplicadas + 1 distinta fazendo apenas 2 buscas HTTP e gravando `broll_catalog.json` 1 única vez; `measure_dialogue_gain_db` sobre timeline multi-clipe (`>= 4` clipes) executando `<= 2` spawns de extração FFmpeg e produzindo o mesmo `dialogue_gain_db`; `apply_audio_project` com 3 placements reusando o mesmo SFX convertendo-o apenas 1 vez |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-shorts/*`, `vf-motion/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **Ordem preservada em `search_broll_batch`:** o retorno mantém exatamente o mesmo número e ordem de itens que a lista de queries de entrada (inclusive quando há queries duplicadas no lote).
* **Deduplicação de SFX (`vf-audio`):** se o mesmo `whoosh.wav` for colocado em `t=5 s`, `t=30 s` e `t=60 s` com o mesmo `max_duration_sec`, o FFmpeg prepara 1 único WAV em `assets/audio/` reutilizado pelos 3 clipes no `.kdenlive`.
* **Mesma precisão de loudness:** `measure_dialogue_gain_db` continua medindo exatamente os mesmos segmentos até `max_sample_sec`.

**Passos (ordem estrita):**

1. Ler todos os arquivos listados em `LER`.
2. Editar `vf-broll/src/vf_broll/{providers,pipeline,slot_selector}.py`.
3. Editar `vf-audio/src/vf_audio/{dialogue,pipeline,cues}.py`.
4. Atualizar os 3 arquivos de teste listados.

**Edge Cases e Erros Previstos:**

* `search_broll_batch` com `queries=[]` -> retorna vazio sem criar `broll_catalog.json` corrompido.
* `measure_dialogue_gain_db` com 1 único segmento -> extrai em 1 único spawn sem `concat` desnecessário.
* `apply_audio_project` com o mesmo SFX usado com `max_duration_sec=1.5` e `max_duration_sec=0.8` -> chaves distintas geram dois WAVs separados sem colisão de nome.

**Validação (PASS/FAIL):**

* **Comando:** `(cd vf-broll && uv run ruff check src tests && uv run pytest -q && uv run vf-broll health) && (cd vf-audio && uv run ruff check src tests && uv run pytest -q && uv run vf-audio health)`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` em `vf-broll` e `vf-audio` e ambos os `health` com `"ok": true`.

## Fase 5: `vf-shorts` (Cache Haar + Release `VideoCapture` + FFmpeg 1-Spawn por Segmento) + Sincronização de Versões, Limpeza `PLAN-vf-studio-v2.6.0.md` e Validação Global [P1]

### TL;DR

Elimina vazamento de handle do `cv2.VideoCapture`, cacheia os classificadores Haar em memória, substitui N spawns de FFmpeg por frame no fallback do `face_tracker.py` por 1 spawn por segmento, unifica `_fold_token` via `vf_core.fold_text`, corrige a divergência de versões em docs/wrappers (v2.6.0), remove `PLAN-vf-studio-v2.6.0.md` e valida os 7 pacotes.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-shorts/src/vf_shorts/{face_tracker,hook_selector}.py` e `vf-shorts/tests/test_shorts_phase1_hooks_and_tracker.py` | Inspecionar carregamento Haar, `VideoCapture`, fallback FFmpeg e `_fold_token` |
| LER | `README.md`, `instalar_vf_studio.bat`, `preparar_pasta_vf_studio.bat`, `vf-core/README.md`, `vf-broll/{README.md,instalar_vf_broll.bat,preparar_pasta_vf_shorts.bat}`, `vf-audio/{README.md,instalar_vf_audio.bat,preparar_pasta_vf_shorts.bat}`, `vf-shorts/{README.md,instalar_vf_shorts.bat,preparar_pasta_vf_shorts.bat}`, `vf-motion/{README.md,instalar_vf_motion.bat,preparar_pasta_vf_motion.bat}` | Auditar strings de versão divergentes deixadas pelo typo da v2.6.0 |
| LER | `vf-core/tests/test_studio_setup.py` e `vf-cut/tests/test_v42_windows_ctc_and_editorial_fixes.py` | Confirmar todas as asserções contratuais em `.bat` e `README.md` |
| EDITAR | `vf-shorts/src/vf_shorts/face_tracker.py` | (1) Cachear carregamento dos `cv2.CascadeClassifier` em helper `@lru_cache(maxsize=4)` `_load_cascade(filename: str)` (evitando reler XML do disco em cada segmento); (2) envolver todo uso de `cv2.VideoCapture` em `try / finally: cap.release()` (impedindo lock de arquivo no Windows); (3) no fallback FFmpeg quando `VideoCapture` falhar, extrair os frames amostrados de um segmento em **1 único spawn** de `ffmpeg` (`-ss start -t dur -vf fps=...,scale=... -f rawvideo -pix_fmt bgr24`) fatiando o buffer por `w * h * 3` em vez de 1 spawn por frame |
| EDITAR | `vf-shorts/src/vf_shorts/hook_selector.py` | Substituir normalização Unicode duplicada em `_fold_token` e `_ends_with_dangling_token` por `vf_core.fold_text` |
| EDITAR | `vf-shorts/tests/test_shorts_phase1_hooks_and_tracker.py` | Testar: fallback FFmpeg extraindo múltiplos frames de um segmento com apenas `1` chamada de subprocesso FFmpeg; `_load_cascade` reutilizando instância cacheada |
| EDITAR | `README.md`, `instalar_vf_studio.bat`, `preparar_pasta_vf_studio.bat` e docs/wrappers `.bat` com versão divergente (apenas fora de `vf-cut`) | Sincronizar todas as referências de versão com os respectivos `pyproject.toml` (`vf-core 1.5.0`, `vf-cut 4.4.1`, `vf-captions 1.6.0`, `vf-broll 1.6.0`, `vf-audio 1.6.0`, `vf-shorts 1.4.0`, `vf-motion 1.5.0`), preservando todas as guardas de `instalar_vf_studio.bat` e todo `AGENTS.md <= 60` linhas |
| REMOVER | `PLAN-vf-studio-v2.6.0.md` | Limpeza da raiz após confirmar ausência de referências em `*/tests/` |
| NÃO TOCAR | `vf-cut/*` | Protegido pelos testes contratuais do `vf-cut` |

**Contratos e Invariantes:**

* **FFmpeg fallback 1-spawn por segmento (`face_tracker.py`):** para um segmento de `D` segundos com `N` amostras (`N >= 1`), o fallback FFmpeg faz exatamente `1` spawn de `ffmpeg` (com `timeout` explícito e `-nostdin`) e converte o buffer `rawvideo` (`bgr24`) em `N` frames NumPy `(height, width, 3)`.
* **Handles liberados:** `cv2.VideoCapture.release()` é sempre executado em `finally`, inclusive em exceções.
* **Paridade de versões:** cada `README.md` e `*.bat` de pacote (exceto `vf-cut`, congelado em `4.4.1`) exibe exatamente a versão declarada em seu `pyproject.toml`.

**Passos (ordem estrita):**

1. Ler todos os arquivos listados em `LER`.
2. Editar `vf-shorts/src/vf_shorts/{face_tracker,hook_selector}.py` e `vf-shorts/tests/test_shorts_phase1_hooks_and_tracker.py`.
3. Corrigir versões divergentes em `README.md` e wrappers `.bat` fora de `vf-cut`.
4. Verificar via busca que nenhum arquivo em `*/tests/` referencia `PLAN-vf-studio-v2.6.0.md`; remover `PLAN-vf-studio-v2.6.0.md`.
5. Executar a validação global nos 7 pacotes + `tools/`.

**Edge Cases e Erros Previstos:**

* Segmento muito curto (`< 0.2 s`) no fallback FFmpeg -> usar `-frames:v 1` sem `fps` zero/negativo e validar `len(raw) >= frame_bytes`.
* `cv2.CascadeClassifier` com arquivo XML ausente na instalação -> retorna `None` cacheado sem levantar exceção.

**Validação (PASS/FAIL):**

* **Comando:**
```bash
(cd vf-core && uv run ruff check src tests ../tools/configure_apis.py ../tools/vf_studio_setup.py && uv run pytest -q && uv run vf-core health) && (cd vf-cut && uv run ruff check src tests && uv run pytest -q && uv run vf-cut health) && (cd vf-captions && uv run ruff check src tests && uv run pytest -q && uv run vf-captions health) && (cd vf-broll && uv run ruff check src tests && uv run pytest -q && uv run vf-broll health) && (cd vf-audio && uv run ruff check src tests && uv run pytest -q && uv run vf-audio health) && (cd vf-shorts && uv run ruff check src tests && uv run pytest -q && uv run vf-shorts health) && (cd vf-motion && uv run ruff check src tests && uv run pytest -q && uv run vf-motion health)

```


* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` nos 7 pacotes (`vf-core`, `vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`, `vf-shorts`, `vf-motion`) e todos os `health` retornando `"ok": true`. 
