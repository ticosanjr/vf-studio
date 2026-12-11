## TL;DR

* **Objetivo:** Fechar todas as pendências de produção e qualidade da `v2.6.0`: (1) eliminar definitivamente travamentos do `motion_apply` (renderização HTML em subprocesso isolado com watchdog + `stderr` em arquivo + `kill_process_tree` + persistência incremental de `motion_apply_result.json` + `has_alpha` real + fallback de letreiro no `text_behind`); (2) eliminar legendas travadas após o fim da fala (clamp acústico RMS 10 ms incondicional sobre áudio editado + teto de duração por palavra + reuso de `aligned_words.json` por similaridade textual); (3) alinhar B-rolls às palavras-chave (`0.5–1.0 s` de pré-roll antes da `anchor_word`), propagar créditos para `.mkv`, permitir `candidate_id` puro, adicionar busca em lote (`broll_search_batch`) e evoluir `review.html` com destaque colorido da `anchor_word`, palavras cobertas e seletor de mídia alternativa; (4) restringir SFX aos clássicos testados com mixagem sutil (`-20 dB` a `-14 dB`) sincronizada a mudanças reais na tela + fix de licença da música e arredondamento de loop; (5) corrigir `vf-shorts` (`.mkv` em `bottom_media_path`, fallback FFmpeg + skin-cluster + diagnóstico no face tracking, hooks sem fragmentos) e `vf-cut` (`prefer_trim_tail`, anáfora retórica do clipe 132, glossário limpo + `sample_only`); e (6) exigir `>= 5` animações HTML no `/teste-completo`.
* **Plano:** 7 fases em ordem sequencial (`Fase 1` -> `Fase 7`).
* **Critério global de pronto:** `ruff check src tests` e `pytest -q` com exit code `0` e `0 failed` nos 7 pacotes (`vf-core`, `vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`, `vf-shorts`, `vf-motion`) + `tools/configure_apis.py`, todos os `health` retornando `"ok": true` e provas reais via `melt.exe` + `vf-core validate-project`.

## Protocolo de Execução (OpenCode | DeepSeek V4.1 Flash 1017)

* Execute 1 fase por sessão limpa, respeitando estritamente a ordem numérica (`Fase 1` -> `Fase 7`).
* Leia SOMENTE os arquivos listados em `LER` e `EDITAR` da fase atual antes de editar.
* **Proibido:** tocar arquivos fora da lista; truncar código (`...`, `TODO`, `pass`, placeholders); silenciar exceções; desativar, pular ou enfraquecer testes/linters; adicionar dependências não listadas; implementar síntese procedural de áudio/SFX/música ou mídia fake em `src/`; mockar `ffmpeg`/`ffprobe`/`melt` nos testes de mídia (HTTP em testes unitários usa `httpx.MockTransport`); gerar `.mp4` automaticamente fora das tools `*_render`; escrever a flag NVENC proibida com underscore sob `src/`; tocar no `opencode.json` global (`~/.config/opencode/` ou `%APPDATA%\opencode`); quebrar `test_v41_package_version`, `test_v42_installers_show_version_441` ou tocar em `vf-cut/AGENTS.md` / `vf-cut/*.bat` / `vf-cut/pyproject.toml`.
* **Qualidade obrigatória no escopo tocado:** funções curtas e coesas, *early returns*, DRY, tipagem estrita, remoção de código morto e imports não usados.
* **Circuit Breaker:** Execute a validação exata ao final da fase. Em falha, faça no máximo 2 tentativas de correção focada. Persistindo o erro, PARE imediatamente e retorne: arquivo, linha, causa provável e output bruto do erro.

## Fase 1: `vf-core` v1.5 — Fix Rounding de Duração, Atribuição Honesta (`unknown`), Progress por Stage e `review.html` com Palavra-Chave + Seletor de Alternativas [P0]

### TL;DR

Corrige `clip_exceeds_asset_duration` por arredondamento de frames (com mensagem identificando `asset_id`/arquivo), faz `validator.py` marcar `attributions_complete=False` quando houver `unknown`, grava `progress_{stage}.json` por etapa sem sobrescrever outras etapas e evolui `ReviewItem`/`review.html` para destacar a palavra-chave central (`anchor_word`), as palavras cobertas e permitir trocar a mídia por alternativas diretamente no card.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-core/src/vf_core/{contracts,kdenlive,envelope,validator,review,progress,__init__}.py` | Inspecionar contratos atuais da v1.4 |
| LER | `vf-core/tests/{test_core_phase2_kdenlive_and_melt,test_core_phase4_envelope,test_core_phase5_validator_and_mapping}.py` | Conferir asserções de `kdenlive`, `envelope`, `validator` e `review` |
| EDITAR | `vf-core/pyproject.toml` e `vf-core/src/vf_core/__init__.py` | Atualizar versão para `"1.5.0"` |
| EDITAR | `vf-core/src/vf_core/contracts.py` | Em `ReviewItem`, adicionar `candidate_id: str = ""`, `anchor_word: str = ""`, `anchor_word_sec: float | None = None`, `covered_text: str = ""` e `alternatives: list[dict[str, Any]] = Field(default_factory=list)` |
| EDITAR | `vf-core/src/vf_core/kdenlive.py` e `vf-core/src/vf_core/envelope.py` | (1) Em `envelope.py`, clampar `duration_frames` de clipes de áudio/vídeo em `max(1, asset.duration_frames - source_in_frame)` quando o arredondamento ultrapassar `asset.duration_frames` em `<= 2` frames (ex.: loop de `83.355 s` a `60 fps`); (2) em `kdenlive.py`, quando `source_in_frame + duration_frames > asset.duration_frames`, incluir `asset_id`, `asset.path`, `source_in_frame`, `duration_frames` e `asset.duration_frames` na mensagem de `ValueError("clip_exceeds_asset_duration: ...")` |
| EDITAR | `vf-core/src/vf_core/validator.py` | Marcar `attributions_complete = False` (adicionando `asset_id` em `incomplete_attributions`) sempre que um asset não-local e não-gerado tiver `license` vazia ou `"unknown"` (independente de ser `CC-BY`) |
| EDITAR | `vf-core/src/vf_core/progress.py` | Em `TaskProgress._write_locked`, além de gravar `self.filename` (default `progress.json` preservado para retrocompatibilidade), gravar também `progress_{safe_stage}.json` na mesma pasta para que cada etapa mantenha seu próprio histórico sem ser sobrescrita |
| EDITAR | `vf-core/src/vf_core/review.py` | Evoluir `build_review_html` (100% offline, zero CDN, escape HTML): (1) exibir `spoken_context` com trecho `covered_text` marcado visualmente (fundo/sublinhado destacado) e a `anchor_word` destacada em cor vibrante própria (`<mark class="anchor-word">`) + timecode `anchor_word_sec`; (2) quando `alternatives` não estiver vazio (ou sempre via seletor + campo de alternativa), renderizar dropdown/miniaturas permitindo trocar o vídeo/imagem do card com atualização instantânea do preview `<video>`/`<img>` e dos atributos `data-candidate-id`/`data-local-path`; (3) exportar `candidate_id` e `local_path` em cada item de `review_overrides.json` |
| EDITAR | `vf-core/tests/{test_core_phase2_kdenlive_and_melt,test_core_phase4_envelope,test_core_phase5_validator_and_mapping}.py` | Testar: mensagem rica de `clip_exceeds_asset_duration` com `asset_id`; clamp de `<= 2` frames de arredondamento no `envelope.py`; `validator.py` retornando `attributions_complete=False` para asset com `license="unknown"`; `TaskProgress` gravando `progress.json` + `progress_{stage}.json`; `review.html` renderizando `<mark class="anchor-word">`, `covered_text`, seletor de alternativas e exportando `candidate_id`/`local_path` |
| NÃO TOCAR | `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-audio/*`, `vf-shorts/*`, `vf-motion/*` | Pacotes irmãos tratados nas fases seguintes |

**Contratos e Invariantes:**

* **`kdenlive.py` (`clip_exceeds_asset_duration`):** formato obrigatório `f"clip_exceeds_asset_duration: asset_id={clip.asset_id} path={asset.path} source_in={clip.source_in_frame} duration={clip.duration_frames} asset_duration={asset.duration_frames}"`.
* **`validator.py` (`unknown`):** `unknown_license = entry["license"].strip().casefold() in {"", "unknown"}`; se `not generated_exempt and not provider_exempt and unknown_license`, adiciona `asset_id` em `incomplete` e falha `attributions_complete`.
* **`review.py` (`review_overrides.json`):** cada item exportado contém `{"asset_id": str, "slot_index": int, "start_sec": float, "end_sec": float, "approved": bool, "motion": str, "candidate_id": str, "local_path": str}`.
* **`progress.py`:** `safe_stage = re.sub(r"[^A-Za-z0-9_-]+", "_", self.stage).strip("_") or "stage"`; quando `self.filename == "progress.json"`, grava atomicamente tanto `progress.json` quanto `f"progress_{safe_stage}.json"`.

**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Editar `pyproject.toml`, `__init__.py`, `contracts.py`, `kdenlive.py`, `envelope.py`, `validator.py`, `progress.py` e `review.py`.
3. Atualizar os 3 arquivos de teste de `vf-core`.

**Edge Cases e Erros Previstos:**

* `envelope.py` recebendo clipe que estoura em `> 2` frames reais (erro real, não rounding) -> continua levantando `clip_exceeds_asset_duration` fail-closed.
* `anchor_word` contendo caracteres HTML (`<script>`) ou não aparecendo literalmente em `covered_text` -> escapado com `html.escape()` e exibido em badge dedicado no cabeçalho do card sem quebrar o layout.
* `ReviewItem.alternatives` vazio -> esconde dropdown mantendo o card limpo e Drag & Drop funcional.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-core && uv run ruff check src tests && uv run pytest -q && uv run vf-core health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-core health` com `"ok": true`.

## Fase 2: `vf-motion` v1.5 — Anti-Hang Definitivo (Subprocesso Isolado por Gráfico + Zero Deadlock de Pipe + Persistência Incremental + Fallback Letreiro + `has_alpha` Real) [P0]

### TL;DR

Elimina definitivamente o travamento no `motion_apply` (frame `0/120` + Chromium órfão): move cada renderização HTML Playwright para um subprocesso isolado matável (`python -m vf_motion.renderer --worker`) com `stderr` em arquivo temporário (fim de deadlock de pipe no Windows) e perfil temporário limpo em `finally`, grava `motion_apply_result.json` incrementalmente a cada item, expõe `has_alpha` real no `motion_render_graphic` e garante que `text_behind` com `fallback_on_matte_error=True` insira o letreiro em `V3` mesmo sem o `.onnx` cacheado.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-motion/src/vf_motion/{models,renderer,pipeline,mcp_server,cli}.py` | Inspecionar `MotionBrowserSession`, `render_html_alpha_webm`, `apply_motion_project`, `text_behind` e `motion_render_graphic` |
| LER | `vf-motion/tests/test_motion_phase{1_templates_and_render,2_kdenlive_and_mcp}.py` | Conferir asserções de `MotionBrowserSession`, timeout, `text_behind` e `motion_apply_result.json` |
| EDITAR | `vf-motion/pyproject.toml` e `vf-motion/src/vf_motion/__init__.py` | Atualizar versão para `"1.5.0"` |
| EDITAR | `vf-motion/src/vf_motion/models.py` | Adicionar `has_alpha: bool = False` em `MotionRenderResult` (se ainda não existir) e `status: Literal["running", "completed", "partial", "failed"] = "completed"` + `items_status: list[dict[str, Any]] = Field(default_factory=list)` em `MotionApplyResult` |
| EDITAR | `vf-motion/src/vf_motion/renderer.py` | (1) Em `render_html_alpha_webm`: redirecionar `stderr` do FFmpeg para arquivo temporário (NUNCA `subprocess.PIPE` sem drenagem, evitando deadlock do buffer de 4 KB no Windows!) e lançar Chromium com `--user-data-dir` temporário dedicado limpo no `finally`; (2) implementar modo CLI worker (`python -m vf_motion.renderer --worker <job.json>`) que renderiza 1 gráfico HTML em processo isolado + `render_html_alpha_webm_isolated(..., timeout_sec=...)` usando `subprocess.Popen` + `deadline` + `vf_core.kill_process_tree()` em timeout/aborto (eliminando 100% de Chrome órfão!); (3) em `apply` multi-gráfico, usar `render_html_alpha_webm_isolated` como motor principal (mantendo `MotionBrowserSession` funcional e retrocompatível para testes unitários, com fallback automático para worker isolado em caso de falha/timeout) |
| EDITAR | `vf-motion/src/vf_motion/pipeline.py` | (1) Gravar `output_dir / "motion_apply_result.json"` **incrementalmente**: ao iniciar (`status="running"`), após CADA item processado (atualizando `items_status`, `warnings` e `assets` concluídos) e em `finally`/`except` (`status="completed"`/`"partial"`/`"failed"`); (2) em `text_behind`: renderizar o letreiro `text_behind_XX_sign.webm` ANTES do matte; se `matte_ok` for `False` (`matte_model_not_cached`) e `fallback_on_matte_error=True`, anexar `text_behind_XX_sign.webm` em `V3` (`z_hint=20`) e registrar warning `"matte_model_not_cached_sign_only_fallback"` (nunca descartar o letreiro silenciosamente!); (3) em `render_graphic_asset`, preencher `has_alpha = probe_webm_has_alpha(dest)` explicitamente |
| EDITAR | `vf-motion/src/vf_motion/{mcp_server,cli}.py` | Garantir `has_alpha` no retorno de `motion_render_graphic`, `status`/`items_status` no retorno de `motion_apply`, e `progress_motion.json` via `TaskProgress` |
| EDITAR | `vf-motion/tests/test_motion_phase{1_templates_and_render,2_kdenlive_and_mcp}.py` | Testar: renderização sequencial de `>= 3` gráficos distintos via `apply_motion_project` usando worker isolado (zero hang, `has_alpha == True` em todos); timeout no worker isolado disparando `motion_render_timeout` em `< 3 s` sem processo órfão; `motion_apply_result.json` existindo com `status="failed"`/`"partial"` e `items_status` preenchido mesmo quando o 2º item falha; `text_behind` sem `.onnx` com `fallback_on_matte_error=True` incluindo `text_behind_01_sign.webm` no `.kdenlive` e emitindo `"matte_model_not_cached_sign_only_fallback"` |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-audio/*`, `vf-shorts/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **Worker isolado (`vf_motion.renderer`):** cada item HTML executado por `apply_motion_project` roda em subprocesso Python dedicado (`[sys.executable, "-m", "vf_motion.renderer", "--worker", str(spec_path)]`) com `timeout_sec` explícito (`compute_task_timeout(total_frames, base_sec=40, per_unit_sec=0.6, max_sec=180)`). Em timeout, chama `kill_process_tree(proc)` e remove o temp dir de perfil Chromium; em erro de 1 gráfico dentro de um lote com `fallback_on_item_error=False` (padrão), grava `motion_apply_result.json` (`status="failed"`) antes de levantar o erro tipado.
* **Zero pipe deadlock:** nenhum `Popen` de FFmpeg em `renderer.py` usa `stderr=subprocess.PIPE` sem drenagem; usa `open(stderr_log_path, "wb")` em `TemporaryDirectory` e lê a cauda do arquivo somente se `returncode != 0`.
* **`text_behind` fallback útil:** com `fallback_on_matte_error=True` e sem `.onnx` cacheado, o letreiro (`sign.webm`) entra obrigatoriamente em `V3` (`z_hint=20`), sem tentar download nem travar.

**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Editar `pyproject.toml`, `__init__.py`, `models.py`, `renderer.py`, `pipeline.py`, `mcp_server.py` e `cli.py`.
3. Atualizar os 2 arquivos de teste de `vf-motion`.

**Edge Cases e Erros Previstos:**

* 5 gráficos seguidos (`lower_third`, `kpi_counter`, `line_chart`, `comparison_table`, `timeline_steps`) no mesmo `motion_apply` -> 5 subprocessos isolados limpos, `0` Chrome órfãos, `motion_apply_result.json` com `5` itens `"ok"` e `has_alpha=True`.
* `text_behind` com `fallback_on_matte_error=False` e `.onnx` ausente -> falha rápido (`< 0.5 s`) com `matte_model_not_cached` e grava `motion_apply_result.json` com `status="failed"`.
* Falha no item 3 de 5 -> itens 1 e 2 já registrados em `motion_apply_result.json` antes do erro ser retornado.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-motion && uv run ruff check src tests && uv run pytest -q && uv run vf-motion health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-motion health` com `"ok": true`.

## Fase 3: `vf-captions` v1.6 — Fim Definitivo da Legenda Travada (Clamp Acústico Incondicional no Áudio Editado + Teto de Palavra + Reuso CTC por Texto) [P0]

### TL;DR

Acaba com o último caso residual de legenda travada na tela: aplica o clamp acústico RMS 10 ms incondicionalmente na palavra final de cada chunk usando o áudio editado real (`dialogue_a1_norm.wav` ou extração por `BaseTimeline`), impõe teto duro de duração de palavra/chunk antes de silêncio e corrige o reuso de `aligned_words.json` do `vf-cut` fazendo matching por sequência textual normalizada além de sobreposição temporal exata.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-captions/src/vf_captions/{aligner,chunker,ass_writer,pipeline,mcp_server}.py` | Inspecionar como `_clamp_words_to_speech_end`, `align_transcript_ranges` e `build_caption_chunks` operam hoje |
| LER | `vf-captions/tests/{test_captions_sync_fix,test_captions_styles_and_smart,test_captions_v11_e2e_melt}.py` | Conferir testes de sincronia e renderização no `melt.exe` |
| EDITAR | `vf-captions/pyproject.toml` e `vf-captions/src/vf_captions/__init__.py` | Atualizar versão para `"1.6.0"` |
| EDITAR | `vf-captions/src/vf_captions/aligner.py` | (1) Em `_match_cut_cache_sentence` (reuso de `aligned_words.json` do `vf-cut`): quando sobreposição temporal exata não casar (ex.: após trim/excisão ou em Shorts), fazer fallback para matching por sequência de tokens normalizados (subsequência exata ou `SequenceMatcher >= 0.85` dentro de janela `±15 s`, ou qualquer posição se a frase tiver `>= 4` palavras e for única no cache!), remapeando para `edited_start_sec`/`edited_end_sec` via `BaseTimeline` ou delta da frase; (2) extrair helper público `clamp_chunks_to_edited_audio(chunks, audio_16k, sample_rate=16000, *, tail_linger_sec=0.14)` que verifica o envelope RMS 10 ms real no áudio editado para a última palavra de **todo** chunk (mesmo quando `align_words="off"` ou CTC falhou!), recuando `last_word.end_sec` e `chunk.end_sec` para `last_active_speech_end + min(tail_linger_sec, 0.14)` sempre que houver silêncio contínuo `>= 100 ms` no fim do evento |
| EDITAR | `vf-captions/src/vf_captions/chunker.py` e `vf-captions/src/vf_captions/ass_writer.py` | (1) Em `chunker.py`: impor teto físico por palavra `max_word_sec = max(0.45, min(1.35, len(word.text) * 0.11 + 0.25))` para a palavra final de cada chunk quando seguida de silêncio ou fim de sentença (impede palavra solta de 3–5 s mesmo sem áudio); (2) em `ass_writer.py`: garantir em `_active_word_events` que `end` da última palavra do chunk nunca ultrapasse `min(chunk.end_sec, last_word.end_sec + 0.14)` |
| EDITAR | `vf-captions/src/vf_captions/pipeline.py` | Carregar áudio editado 16 kHz (preferindo `dialogue_a1_norm.wav` no `output_dir/assets/audio/` ou manifesto de áudio; caso ausente, extraindo fatia via `BaseTimeline` + `source_video` ou `base_video` quando disponível) e aplicar `clamp_chunks_to_edited_audio()` sobre todos os chunks antes de gravar o `.ass` |
| EDITAR | `vf-captions/tests/{test_captions_sync_fix,test_captions_styles_and_smart}.py` | Testar: (a) chunk com última palavra esticada até `4.5 s` sobre áudio real com silêncio a partir de `1.2 s` sendo cortado para `<= 1.40 s` mesmo com `align_words="off"`; (b) teto físico de palavra final sem áudio evitando legenda travada por `3.0 s`; (c) reuso de `aligned_words.json` por sequência textual mesmo com deslocamento temporal de `5 s` (elevando `reused_cut_alignments > 0`) |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-broll/*`, `vf-audio/*`, `vf-shorts/*`, `vf-motion/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **Dupla barreira contra legenda travada:**
1. Barreira textual/temporal (`chunker.py`): nenhuma palavra final de chunk sem palavra seguinte imediata pode durar mais que `max(0.45, min(1.35, len(text) * 0.11 + 0.25))` s.
2. Barreira acústica (`clamp_chunks_to_edited_audio` sobre áudio editado real): se os últimos `>= 100 ms` do evento estiverem em silêncio (`rms <= local_floor + 8.0 dB`), recua `end_sec` para `last_active_end + min(tail_linger_sec, 0.14)` (preservando mínimo de `0.08 s`).


* **Isolamento AST mantido:** `0` imports de `vf_cut` em `vf-captions/src/vf_captions/`.

**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Editar `pyproject.toml`, `__init__.py`, `aligner.py`, `chunker.py`, `ass_writer.py` e `pipeline.py`.
3. Atualizar `test_captions_sync_fix.py` e `test_captions_styles_and_smart.py`.

**Edge Cases e Erros Previstos:**

* Vídeo sintético totalmente mudo em teste unitário (`rms` uniforme) -> `clamp_chunks_to_edited_audio` detecta ausência de contraste acústico e não encolhe palavras válidas.
* Dois clipes repetidos com mesmo texto no `aligned_words.json` -> matching textual escolhe o candidato com menor distância temporal para `sentence.source_start_sec`.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-captions && uv run ruff check src tests && uv run pytest -q && uv run vf-captions health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-captions health` com `"ok": true`.

## Fase 4: `vf-broll` v1.6 — Sincronia com Palavra-Chave (`0.5–1.0 s` Antes), Créditos no `.mkv`, `candidate_id` Puro, `broll_search_batch` e Alternativas no Review [P0]

### TL;DR

Alinha todo B-roll à palavra-chave falada (`start_sec = anchor_word_sec - 0.75 s`, mantendo a imagem/vídeo na tela enquanto a palavra é dita), gera queries contextuais multi-palavra, aceita `candidate_id` puro no `broll_apply` (sem exigir `local_path` nem `asset_id`), propaga `creator`/`license`/`source_url`/`provider` para os `.mkv` pré-cortados (fim dos 20 `unknown` no `CREDITS.md`), adiciona `broll_search_batch` e envia `anchor_word`, `covered_text` e `alternatives` para o novo `review.html` (reaplicáveis via `overrides_path`).

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-broll/src/vf_broll/{models,slot_selector,providers,pipeline,mcp_server,cli}.py` | Inspecionar modelos, seletor de slots, provedores e `apply_broll_project` atuais da v1.5 |
| LER | `vf-broll/tests/test_broll_phase{1_providers_and_motion,2_kdenlive_e2e,3_mcp_cli_setup}.py` | Conferir asserções de slot, busca, apply e contagem de tools |
| EDITAR | `vf-broll/pyproject.toml` e `vf-broll/src/vf_broll/__init__.py` | Atualizar versão para `"1.6.0"` |
| EDITAR | `vf-broll/src/vf_broll/models.py` | (1) Em `BrollSlotSuggestion`, adicionar `anchor_word: str = ""`, `anchor_word_sec: float = 0.0` e `covered_text: str = ""`; (2) em `BrollPlacement`, tornar `asset_id: str = ""` opcional (auto-preenchido por `candidate_id` ou `broll_XX`), adicionar `anchor_word: str = ""`, `anchor_word_sec: float | None = None`, `covered_text: str = ""`, `alternatives: list[dict[str, Any]] = Field(default_factory=list)` e permitir `candidate_id` puro sem exigir `local_path` na validação inicial |
| EDITAR | `vf-broll/src/vf_broll/slot_selector.py` | (1) Para cada slot, selecionar a melhor `anchor_word` dentre `sentence.words` (termo visual/entidade/conceito de maior especificidade, nunca stopword); (2) posicionar `start_sec = max(window_start, anchor_word.edited_start_sec - pre_roll_sec)` com `pre_roll_sec: float = 0.75` (clampado `[0.5, 1.0]`) garantindo `start_sec <= anchor_word.edited_start_sec` e `end_sec >= anchor_word.edited_end_sec + 1.0` (palavra-chave no centro/início da aparição do B-roll!); (3) preencher `covered_text` com todas as palavras do transcript cujo intervalo intersecta `[start_sec, end_sec]`; (4) melhorar `_queries()` e `_CONCEPT_QUERIES` para sempre gerar queries contextuais em inglês de `2–4` palavras (entidade + cena, bloqueando 1 palavra genérica como `"running"`, `"house"`, `"day"`) |
| EDITAR | `vf-broll/src/vf_broll/providers.py` | (1) No provedor Pixabay imagem, preferir `fullHDURL` / `imageURL` quando presentes (reduzindo upscales desnecessários de 1280px); (2) adicionar `search_broll_batch(queries: Sequence[dict[str, Any]], output_dir: Path, *, ...)` executando `N` buscas em lote com 1 único `httpx.Client` + `SearchCache` (baixando até `limit=2` por slot para alimentar `alternatives` sem duplicar downloads) |
| EDITAR | `vf-broll/src/vf_broll/pipeline.py` | (1) Resolver `candidate_id` via `broll_catalog.json` ANTES de validar `local_path`, auto-preenchendo `asset_id` se vazio e **sempre propagando** `creator`, `license`, `license_version`, `source_url` e `provider` do catálogo tanto para imagens `.png` quanto para vídeos pré-cortados `.mkv` (`AssetEntry`); (2) suportar `candidate_id`/`local_path` dentro de `overrides_path` (`review_overrides.json`) para trocar o vídeo/imagem de um slot; (3) auto-preencher `anchor_word`, `anchor_word_sec`, `covered_text` (via `EditedTranscript`) e `alternatives` (outros candidatos da mesma query/kind no `broll_catalog.json`) em cada `ReviewItem`; (4) diferenciar aviso `broll_image_upscaled` para imagens `< 1200 px` (evitando poluir com 20 avisos em fotos HD `1280 px` do Pixabay que já usam `cover`/`blur_bg`) |
| EDITAR | `vf-broll/src/vf_broll/{mcp_server,cli}.py` | Adicionar 7ª tool MCP `broll_search_batch` + CLI `search-batch`; expor `pre_roll_sec: float = 0.75` em `broll_suggest_slots`; garantir que `broll_apply` aceite item com apenas `{"candidate_id", "start_sec", "end_sec"}` |
| EDITAR | `vf-broll/AGENTS.md` e `vf-broll/README.md` | Atualizar para `v1.6.0`, documentar `broll_search_batch` (7 tools), `pre_roll_sec` (`0.5–1.0 s` antes da `anchor_word`), `candidate_id` puro e seletor de alternativas no `review.html` (mantendo `AGENTS.md <= 60` linhas) |
| EDITAR | `vf-broll/tests/test_broll_phase{1_providers_and_motion,2_kdenlive_e2e,3_mcp_cli_setup}.py` | Testar: slot contendo palavra `"xadrez"` em `t=10.0 s` gerando `start_sec == 9.25` (`0.75 s` antes), `end_sec >= 11.5`, `anchor_word == "xadrez"` e `covered_text` exato; `broll_apply` com item `{"candidate_id": ..., "start_sec": ..., "end_sec": ...}` (sem `local_path` nem `asset_id`) propagando `creator`/`license`/`source_url` para o `.mkv` no manifesto (zero `"unknown"`); `broll_search_batch` com 3 queries reutilizando 1 client; troca de mídia via `overrides_path` (`candidate_id` alternativo); contagem de `7` tools MCP |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-audio/*`, `vf-shorts/*`, `vf-motion/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **Regra de sincronia da palavra-chave:** para toda `BrollSlotSuggestion` com `anchor_word` localizado em `EditedWord(edited_start_sec=t_w, edited_end_sec=t_we)`, `0.5 <= (t_w - start_sec) <= 1.0` (exceto quando `t_w < 0.5`, clampando em `0.0`) e `end_sec >= t_we`.
* **Zero `unknown` no `.mkv`:** `_prepare_video_clip` nunca apaga nem deixa de copiar `creator`, `license`, `license_version`, `source_url` e `provider` do candidato original para o `AssetEntry` do `.mkv` gerado.
* **`broll_apply` ergonômico:** item `{"candidate_id": "pixabay-video-123", "start_sec": 9.25, "end_sec": 13.25}` é 100% válido sem `asset_id` nem `local_path`.

**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Editar `pyproject.toml`, `__init__.py`, `models.py`, `slot_selector.py`, `providers.py`, `pipeline.py`, `mcp_server.py`, `cli.py`, `AGENTS.md` e `README.md`.
3. Atualizar os 3 arquivos de teste de `vf-broll`.

**Edge Cases e Erros Previstos:**

* `sentence.words` vazio no transcript -> fallback para ponto médio da sentença e `anchor_word` extraído do texto.
* `broll_search_batch` com uma query retornando 0 itens -> não aborta o lote; retorna `items=[]` + `warnings` para aquela query e conclui as demais.
* `overrides_path` trocando `candidate_id` por ID inexistente -> falha fail-closed com `ValueError("broll_candidate_not_found")`.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-broll && uv run ruff check src tests && uv run pytest -q && uv run vf-broll health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-broll health` com `"ok": true`.

## Fase 5: `vf-audio` v1.6 — SFX Clássicos Testados Alinhados a Mudanças na Tela, Mixagem Sutil (`-20..-14 dB`), Aliases de Schema e Fix de Licença/Loop [P0]

### TL;DR

Restringe e ancora os SFX em `vf-audio` às **mudanças reais na tela** (B-roll, gráficos/cards, `perspective_25d`, `camera_fx`) usando o catálogo clássico testado (`whoosh`, `riser`, `hit`, `click`, `pop`, `typewriter`, `shutter`, `sub_drop`, `ding`, `glitch`) em volumes sutis (`-20 dB` a `-14 dB`) e queries curtas de alto acerto; aceita aliases intuitivos em `SfxPlacement`, corrige a sobrescrita de licença `"CC-BY"` -> `"local_curated"` na música e previne estouro de frame em loops de duração quebrada (`83.355 s`).

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-audio/src/vf_audio/{models,cues,providers,ducking,pipeline,mcp_server,cli}.py` | Inspecionar `SfxPlacement`, `suggest_audio_cues`, `search_audio` e `apply_audio_project` da v1.5 |
| LER | `vf-audio/tests/test_audio_phase{1_providers,2_ducking_and_cues,3_kdenlive_e2e}.py` | Conferir asserções de cues, provedores, licença e apply |
| EDITAR | `vf-audio/pyproject.toml` e `vf-audio/src/vf_audio/__init__.py` | Atualizar versão para `"1.6.0"` |
| EDITAR | `vf-audio/src/vf_audio/models.py` | (1) Adicionar `SfxCategory = Literal["whoosh", "riser", "hit", "click", "pop", "typewriter", "shutter", "sub_drop", "ding", "glitch", "ambience"]` e `category: SfxCategory = "whoosh"` em `SfxPlacement` / `AudioCueSuggestion`; (2) em `SfxPlacement`, adicionar `model_validator(mode="before")` aceitando aliases `start_sec` -> `at_sec` e `duration_sec` -> `max_duration_sec` (e removendo `end_sec` se derivado `max_duration_sec = end_sec - at_sec`), mantendo `at_sec`/`max_duration_sec` canônicos e default `gain_db: float = -18.0` (mais sutil que `-12 dB`) |
| EDITAR | `vf-audio/src/vf_audio/cues.py` | Definir `SFX_TAXONOMY` (mapa de cada uma das 11 categorias para `default_gain_db` sutil e queries curtas testadas: `whoosh: -18 dB ["whoosh","swoosh","swish"]`, `riser: -18 dB ["riser","swell","sweep"]`, `hit: -14 dB ["impact","boom","hit"]`, `click: -20 dB ["click","mouse click","button"]`, `pop: -18 dB ["pop","bubble","blip"]`, `typewriter: -20 dB ["keyboard","typing","typewriter"]`, `shutter: -18 dB ["shutter","camera click"]`, `sub_drop: -16 dB ["bass drop","sub drop","boom"]`, `ding: -18 dB ["bell","chime","ding"]`, `glitch: -18 dB ["glitch","static"]`, `ambience: -28 dB ["room tone","ambience"]`); em `suggest_audio_cues()`, aceitar `motion_manifest: StageManifest | None = None` e ancorar SFX prioritariamente em **mudanças visuais reais** (entrada de B-roll -> `whoosh`/`glitch`; entrada de gráfico/card -> `click`/`pop`; `kpi_counter`/número -> `hit`; `perspective_25d` -> `shutter`; `camera_fx` punch/snap -> `whoosh`; fechamento de bloco -> `sub_drop`/`ding`) com espaçamento mínimo e distribuição equilibrada ao longo da timeline |
| EDITAR | `vf-audio/src/vf_audio/providers.py` | Quando `kind == "sfx"` e a query corresponder a uma categoria de `SFX_TAXONOMY` (ou multi-palavra com `0` resultados como `"whoosh transition"` / `"cinematic riser"`), simplificar automaticamente para as tags curtas comprovadas da taxonomia antes de desistir com `0` resultados |
| EDITAR | `vf-audio/src/vf_audio/ducking.py` e `vf-audio/src/vf_audio/pipeline.py` | (1) Em `pipeline.py`, preservar `license`, `license_version`, `creator`, `provider` e `source_url` vindos de `audio_catalog.json` (via `candidate_id` OU lookup por `local_path`) sem sobrescrever `CC-BY` por `local_curated`; (2) em `ducking.py`/`pipeline.py`, ao montar segmentos de loop da música (`build_looped_music_segments`), calcular duração efetiva do WAV preparado com margem de segurança de `-1` frame (`floor(probe.duration_sec * fps) / fps`) garantindo `0` erros `clip_exceeds_asset_duration` em trilhas de duração quebrada (ex.: `83.355 s` a `60 fps`); (3) em `audio_suggest_cues` (`mcp_server.py`), carregar automaticamente `manifests/motion.json` do `JobState` além de `manifests/broll.json` |
| EDITAR | `vf-audio/AGENTS.md` e `vf-audio/README.md` | Atualizar para `v1.6.0`, documentar schema exato de `SfxPlacement` (`at_sec`, `max_duration_sec`, `category`, `gain_db` sutil `-20..-14 dB`) e SFX ancorados em mudanças de tela (mantendo `AGENTS.md <= 60` linhas) |
| EDITAR | `vf-audio/tests/test_audio_phase{1_providers,2_ducking_and_cues,3_kdenlive_e2e}.py` | Testar: `suggest_audio_cues` com `broll_manifest` + `motion_manifest` posicionando SFX exatamente nas entradas visuais (`whoosh`/`click`/`hit`/`shutter`) com ganhos em `[-20, -14] dB`; fallback automático de query multi-palavra (`"whoosh transition"`) para `"whoosh"`; `SfxPlacement` aceitando `start_sec`/`duration_sec` como aliases; `apply_audio_project` preservando `license="CC-BY"` do catálogo (não `"local_curated"`); loop de música com duração quebrada (`83.355 s` / `3.355 s` a `60 fps`) compilando no `.kdenlive` sem `clip_exceeds_asset_duration` |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-shorts/*`, `vf-motion/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **Mixagem sutil obrigatória:** todos os `default_gain_db` em `SFX_TAXONOMY` ficam em `[-28.0, -14.0]` dB (`whoosh=-18`, `click=-20`, `pop=-18`, `typewriter=-20`, `shutter=-18`, `hit=-14`, `riser=-18`, `sub_drop=-16`, `ding=-18`, `glitch=-18`).
* **SFX somente em eventos visuais/estruturais:** quando `broll_manifest` ou `motion_manifest` possuem itens aprovados, `suggest_audio_cues` prioriza `100%` dos cues sobre esses eventos de mudança na tela (usando cortes da `BaseTimeline` apenas se não houver overlays suficientes).
* **Zero perda de licença:** asset resolvido de `audio_catalog.json` nunca recebe `license="local_curated"`.

**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Editar `pyproject.toml`, `__init__.py`, `models.py`, `cues.py`, `providers.py`, `ducking.py`, `pipeline.py`, `mcp_server.py`, `AGENTS.md` e `README.md`.
3. Atualizar os 3 arquivos de teste de `vf-audio`.

**Edge Cases e Erros Previstos:**

* `SfxPlacement` recebendo `start_sec` E `at_sec` simultaneamente -> `at_sec` prevalece sem erro.
* Música de `3.355 s` em loop até `12.0 s` a `60 fps` -> nenhum segmento excede `asset.duration_frames`.
* Busca de SFX por `"cinematic riser"` sem resultados -> cai para `"riser"`, `"swell"`, `"sweep"` mantendo filtro anti-voz ativo.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-audio && uv run ruff check src tests && uv run pytest -q && uv run vf-audio health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-audio health` com `"ok": true`.

## Fase 6: `vf-shorts` v1.4 (`.mkv` em `bottom_media`, Face Tracking com Fallback FFmpeg + Skin + Diagnóstico, Hooks Completos) + `vf-cut` Cirúrgico (`prefer_trim_tail`, Anáfora Clipe 132, Glossário Limpo) [P0]

### TL;DR

Corrige `vf-shorts` para aceitar `.mkv` em `bottom_media_path`, recuperar detecção de apresentador quando `cv2.VideoCapture`/Haar falham (extração FFmpeg fallback + cluster de pele YCrCb + diagnóstico por segmento com `suggested_speaker_x_hint`) e bloquear hooks terminando em fragmentos preposicionais (`"com Teams."`); e aplica 3 correções cirúrgicas no `vf-cut` (`prefer_trim_tail` aceito/sanitizado no `cut_plan`, anáfora retórica `"você não vai… você não vai…"` no clipe 132 e glossário limpo inclusive no `sample_only=True`) mantendo `vf-cut` v4.4.1 intacto.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-shorts/src/vf_shorts/{face_tracker,hook_selector,pipeline,models}.py` | Inspecionar validação de `bottom_media_path`, tracker e `suggest_short_hooks` |
| LER | `vf-cut/src/vf_cut/{models,planner_gates,asr,mcp_server}.py` | Inspecionar `ClipTrim`, `_is_rhetorical_parallelism`, `extract_post_transcript_glossary_candidates` e `_analyze_impl` |
| LER | `vf-shorts/tests/test_shorts_phase{1_hooks_and_tracker,2_kdenlive_e2e}.py` e `vf-cut/tests/test_v45_cli_parity_health_and_gates.py` | Conferir testes existentes antes de editar |
| EDITAR | `vf-shorts/pyproject.toml` e `vf-shorts/src/vf_shorts/__init__.py` | Atualizar versão para `"1.4.0"` |
| EDITAR | `vf-shorts/src/vf_shorts/pipeline.py` | Ampliar extensões aceitas em `bottom_media_path` para incluir `.mkv`, `.webm`, `.mov`, `.mp4`, `.png`, `.jpg`, `.jpeg`, `.webp` (eliminando `invalid_bottom_media` ao reusar `assets/broll/*.mkv`) |
| EDITAR | `vf-shorts/src/vf_shorts/face_tracker.py` | (1) Se `cv2.VideoCapture` não abrir ou devolver 0 frames válidos, fazer fallback automático extraindo frames BGR via `ffmpeg -ss <t> -i <video> -frames:v 1 -f rawvideo -pix_fmt bgr24`; (2) após `haar_face`, `corner_facecam`, `haar_upperbody` e `motion_centroid`, adicionar fallback `_detect_skin_region()` (cluster de tons de pele em espaço `YCrCb` nos 70% superiores ou nos 4 quadrantes de canto, retornando `tracking_method="skin_region"`); (3) anexar diagnóstico objetivo por segmento em `segment_tracking` (`reason`, `mean_luma`, `frames_decoded`, `suggested_speaker_x_hint`) |
| EDITAR | `vf-shorts/src/vf_shorts/hook_selector.py` | Bloquear término de hook em fragmento preposicional curto (`<= 3` palavras iniciando por `com`/`para`/`de`/`em`/`por`/`sobre`/`no`/`na`/`do`/`da`, ex.: `"com Teams."`) ou sentença inicial em continuação (`que`/`mas`/`porque`/`então`), estendendo ou recuando 1 sentença |
| EDITAR | `vf-cut/src/vf_cut/mcp_server.py` | (1) Antes de validar `ClipTrim` em `_plan_impl` (`trim_clips` / `add_trim_clips`), remover chaves meramente informativas emitidas por `suggested_action` (como `prefer_trim_tail`) evitando erro `extra_forbidden`; (2) em `_analyze_impl(..., sample_only=True)`, rodar `extract_post_transcript_glossary_candidates` sobre `sample_text` (como pseudo-clipe) e retornar os candidatos em `post_glossary_candidates` |
| EDITAR | `vf-cut/src/vf_cut/planner_gates.py` | Ampliar `_is_rhetorical_parallelism` para detectar anáfora retórica tanto em cláusulas separadas por pontuação quanto sem pontuação (ex.: `"você não vai X, você não vai Y"` / `"você não vai perder… você não vai precisar…"`, tolerando até 1 verbo auxiliar comum no complemento desde que os substantivos/complementos principais difiram), mantendo 100% dos testes de retake real bloqueando |
| EDITAR | `vf-cut/src/vf_cut/asr.py` | Endurecer `extract_post_transcript_glossary_candidates`: adicionar stoplist PT-BR ampliada (`"nao"`, `"ate"`, `"empresa"`, `"empresas"`, `"pessoa"`, `"pessoas"`, `"coisa"`, `"coisas"`, `"mundo"`, `"tempo"`, `"forma"`, `"jeito"`, `"gente"`, `"tudo"`, `"nada"`, `"aqui"`, `"agora"`, `"entao"`, `"pode"`, `"vai"`, `"tem"`) e descartar runs de maiúsculas terminando em verbo/conector curto (`"e"`, `"é"`, `"ou"`, `"de"`, `"da"`, `"do"`, evitando `"Google É"`) |
| EDITAR | `vf-shorts/tests/test_shorts_phase{1_hooks_and_tracker,2_kdenlive_e2e}.py` e `vf-cut/tests/test_v45_cli_parity_health_and_gates.py` | Testar: `shorts_create` aceitando `.mkv` real como `bottom_media_path`; `face_tracker` usando fallback FFmpeg + `skin_region` + emitindo diagnóstico por segmento (`mean_luma`, `frames_decoded`, `reason`); `hook_selector` rejeitando final `"com Teams."`; `vf-cut` `_plan_impl` aceitando `trim_clips` copiado diretamente com `prefer_trim_tail=True`; anáfora `"você não vai perder seu emprego, você não vai ficar pra trás"` não bloqueando; `extract_post_transcript_glossary_candidates` rejeitando `"não"`, `"até"`, `"empresa"`, `"Google É"` e retornando candidatos em `sample_only=True` |
| NÃO TOCAR | `vf-core/*`, `vf-captions/*`, `vf-broll/*`, `vf-audio/*`, `vf-motion/*`, `vf-cut/src/vf_cut/{__init__,recut}.py`, `vf-cut/pyproject.toml`, `vf-cut/*.bat`, `vf-cut/AGENTS.md` | Protege contratos v4.1/v4.2 do `vf-cut` |

**Contratos e Invariantes:**

* **`vf-shorts/pipeline.py`:** `.mkv` é tratado como vídeo válido em `bottom_media_path` com `cover`/`blur_bg` idêntico a `.mp4`.
* **`vf-shorts/face_tracker.py`:** cada item de `segment_tracking` inclui `{"segment_index": int, "tracking_method": str, "cx": float, "frames_decoded": int, "mean_luma": float, "reason": str, "suggested_speaker_x_hint": float}`.
* **`vf-cut` compatibilidade:** `vf_cut.__version__` permanece `"4.4.1"`, `ClipTrim` mantém `extra="forbid"`, e `mcp_server._sanitize_trim_dict` remove apenas a chave informativa `"prefer_trim_tail"` antes da validação do modelo.

**Passos (ordem estrita):**

1. Ler todos os arquivos listados em `LER`.
2. Editar `vf-shorts` (`pyproject.toml`, `__init__.py`, `pipeline.py`, `face_tracker.py`, `hook_selector.py`) e seus testes.
3. Editar `vf-cut` (`mcp_server.py`, `planner_gates.py`, `asr.py`) e `test_v45_cli_parity_health_and_gates.py`.

**Edge Cases e Erros Previstos:**

* Vídeo totalmente escuro (`mean_luma < 12.0`) -> `reason="dark_frame"`, `tracking_method="centered_fallback"`, sem crash.
* `vf-cut` retake real `"você não vai... você não vai conseguir abrir"` -> continua bloqueando `INTERNAL_RESTART` (cláusula esquerda truncada).
* `sample_only=True` em vídeo sem nenhum termo técnico/próprio -> `post_glossary_candidates == []`.

**Validação (PASS/FAIL):**

* **Comando:** `(cd vf-shorts && uv run ruff check src tests && uv run pytest -q && uv run vf-shorts health) && (cd vf-cut && uv run ruff check src tests && uv run pytest -q && uv run vf-cut health)`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` em `vf-shorts` e `vf-cut` (100% das regressões v1.1–v4.5 passando) e ambos os `health` com `"ok": true`.

## Fase 7: Consolidação `vf-studio` v2.6.0 — Receitas (`>= 5` Web Animations + Ordem de Cleanup + Schemas Exatos), Docs, Limpeza `PLAN-vf-studio-v2.5.0.md` e Validação Global [P1]

### TL;DR

Atualiza `recipes/{teste_completo,youtube,shorts,decupar}.md` para a `v2.6.0` exigindo `>= 5` animações HTML no `/teste-completo`, alinhando `cut_plan` merge/replace ao `vf-cut/AGENTS.md` com teto de 2 passadas de ASR, documentando pré-requisitos de `text_behind`, usando `broll_search_batch` + `candidate_id` puro + SFX sutis sincronizados a mudanças de tela e movendo `clean-cache`/`broll_cleanup_unused` para o fim (após os Shorts); sincroniza versões/wrappers, remove `PLAN-vf-studio-v2.5.0.md` e valida os 7 pacotes.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `recipes/{teste_completo,youtube,shorts,decupar}.md`, `instalar_vf_studio.bat`, `preparar_pasta_vf_studio.bat`, `README.md` | Conferir contratos e guardas atuais |
| LER | `vf-core/tests/test_studio_setup.py` e `vf-cut/tests/test_v42_windows_ctc_and_editorial_fixes.py` | Conferir asserções contratuais antes de editar |
| EDITAR | `recipes/teste_completo.md` | Atualizar para `v2.6.0`: (1) **Pré-requisito explícito no topo:** `matte_ok` (`u2net_human_seg.onnx` não baixa implicitamente; se `false`, `text_behind` entra em modo letreiro fallback); (2) **`vf-cut`:** `sample_only=True` já devolve `post_glossary_candidates`; teto rígido de **no máximo 2 passadas de ASR** (parar após 1ª passada com glossário); semântica unificada `update_mode="replace"` para lista completa e `update_mode="merge"` apenas com `add_*` / `verify_audio=True`; (3) **`vf-captions`:** `caption_mode="smart"`, rotação dos 5 estilos, `theme` opcional, checagem de `reused_cut_alignments`; (4) **`vf-broll`:** `broll_suggest_slots(..., pre_roll_sec=0.75)` alinhado à `anchor_word`, `broll_search_batch` em lote, `broll_apply` por `candidate_id` puro, `review.html` com palavra-chave destacada e seletor de alternativas (NÃO rodar `broll_cleanup_unused` ainda se quiser preservar originais); (5) **`vf-audio`:** `audio_suggest_cues` lendo `broll` + `motion` manifests, SFX clássicos testados (`whoosh`, `click`, `pop`, `hit`, `shutter`, `sub_drop`, `ding`, `glitch`) ancorados em mudanças na tela com `gain_db` sutil (`-20 dB` a `-14 dB`) e schema `at_sec`/`max_duration_sec`; (6) **`vf-motion`:** exigir **pelo menos 5 animações HTML distintas** distribuídas ao longo do vídeo inteiro (`lower_third`, `kpi_counter`, `line_chart` ou `bar_chart`, `comparison_table`, e `timeline_steps` ou `bullet_checklist` ou `quote_card`), mais `camera_fx` na `V1`, `1` `perspective_25d` e `1` `text_behind` (fallback letreiro se `matte_ok == false`), conferindo `motion_apply_result.json` e `has_alpha == true`; (7) **`vf-shorts`:** 3 Shorts com `generate_qa_sheet=True` (aceitando `.mkv` em `bottom_media_path` e reportando diagnóstico `segment_tracking`) + legendas 9:16 in-place; (8) **Validação, QA, Dashboard e Limpeza Final:** `vf-core validate-project` (`ok == true` e `attributions_complete == true`), `vf-core qa-sheet --job-state --timeout 0`, `vf-core dashboard` e só então `vf-core clean-cache` |
| EDITAR | `recipes/{youtube,shorts,decupar}.md` | Alinhar as mesmas regras (`teto 2 passadas ASR`, `broll_search_batch`, `candidate_id` puro, SFX clássicos sutis `at_sec`/`max_duration_sec`, `>= 3` animações HTML no `/youtube`, cleanup no final após Shorts) |
| EDITAR | `instalar_vf_studio.bat`, `preparar_pasta_vf_studio.bat`, `README.md`, `vf-core/README.md`, `vf-captions/README.md`, `vf-shorts/{AGENTS.md,README.md}`, `vf-motion/{AGENTS.md,README.md}` e wrappers `.bat` (exceto `vf-cut`) | Sincronizar versões para `vf-studio v2.6.0` (`vf-core 1.5.0`, `vf-captions 1.6.0`, `vf-broll 1.5.0`, `vf-audio 1.5.0`, `vf-shorts 1.3.0`, `vf-motion 1.4.0`), mantendo todo `AGENTS.md <= 60` linhas e preservando todas as guardas de `instalar_vf_studio.bat` |
| EDITAR | `vf-core/tests/test_studio_setup.py` | Validar em `recipes/teste_completo.md` a presença de `broll_search_batch`, `anchor_word`, `at_sec`, `max_duration_sec`, `5` animações HTML (`lower_third`, `kpi_counter`, `line_chart`, `comparison_table`, `timeline_steps`), `attributions_complete`, `dashboard` e `clean-cache` ao final |
| REMOVER | `PLAN-vf-studio-v2.5.0.md` | Limpeza da raiz após confirmar ausência de referências em `*/tests/` |
| NÃO TOCAR | `vf-cut/*` | Protegido pelos testes contratuais do `vf-cut` |

**Contratos e Invariantes:**

* Nenhum `AGENTS.md` editado excede `60` linhas.
* `instalar_vf_studio.bat` e `preparar_pasta_vf_studio.bat` preservam 100% das strings exigidas por `vf-cut/tests/test_v42_windows_ctc_and_editorial_fixes.py` e `test_v34_gate_guards_caches_and_bats.py`.
* `recipes/teste_completo.md` exige explicitamente `>= 5` animações HTML distintas distribuídas no vídeo e posiciona a limpeza de cache após a criação dos Shorts.

**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Verificar via busca se algum arquivo em `*/tests/` referencia `PLAN-vf-studio-v2.5.0.md`; remover se não houver referência.
3. Editar `recipes/`, `instalar_vf_studio.bat`, `preparar_pasta_vf_studio.bat`, `README.md`, docs e wrappers `.bat` (fora `vf-cut`).
4. Atualizar `vf-core/tests/test_studio_setup.py`.
5. Executar a validação global nos 7 pacotes + `tools/configure_apis.py`.

**Edge Cases e Erros Previstos:**

* Teste de contrato em algum pacote irmão checando versão ou string em `.bat`/`README.md` -> executar `pytest` nos 7 pacotes ao final para confirmar `0` regressões.

**Validação (PASS/FAIL):**

* **Comando:**
```bash
(cd vf-core && uv run ruff check src tests ../tools/configure_apis.py && uv run pytest -q && uv run vf-core health) && (cd vf-cut && uv run ruff check src tests && uv run pytest -q && uv run vf-cut health) && (cd vf-captions && uv run ruff check src tests && uv run pytest -q && uv run vf-captions health) && (cd vf-broll && uv run ruff check src tests && uv run pytest -q && uv run vf-broll health) && (cd vf-audio && uv run ruff check src tests && uv run pytest -q && uv run vf-audio health) && (cd vf-shorts && uv run ruff check src tests && uv run pytest -q && uv run vf-shorts health) && (cd vf-motion && uv run ruff check src tests && uv run pytest -q && uv run vf-motion health)

```


* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` nos 7 pacotes (`vf-core`, `vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`, `vf-shorts`, `vf-motion`) e todos os `health` retornando `"ok": true`. 
