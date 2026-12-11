## TL;DR

* **Objetivo:** Corrigir todas as falhas reais de produção da `v2.1.0` (hang sem timeout em `text_behind`/HTML, erro de `kdenlive_id="crop"` ao abrir `short_02.kdenlive`, `source_in` além da duração real do B-roll, downloads de `1,08 GB`, mídias que não preenchem `16:9`/`9:16`, apresentador deslocado nos Shorts com `face_points=0`, legendas passando da fala e sem movimento perceptível, `cut_plan` ignorando parâmetros sem `add_` em `merge`, índice relativo no `suggested_action` do clipe 86, falso positivo de paralelismo retórico em `INTERNAL_RESTART`, `read_progress.complete` prematuro, SFX falados do Lingua Libre, `validator.py` reprovando `.mp4` do pool e `*_final_final.kdenlive`) e entregar **Camera FX na `V1**`, **fundo desfocado/customizado (`blur_bg`/`custom_bg`)**, **review interativo com frases faladas e Drag & Drop**, **rotação dos 5 estilos de legenda**, **timeouts + heartbeat em todas as tarefas longas** e **QA visual automático (`qa_contact_sheet.png`)**.
* **Plano:** 7 fases em ordem sequencial (`Fase 1` -> `Fase 7`).
* **Critério global de pronto:** `ruff check src tests` e `pytest -q` com exit code `0` e `0 failed` nos 7 pacotes (`vf-core`, `vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`, `vf-shorts`, `vf-motion`), todos os comandos `health` retornando `"ok": true`, provas reais via `melt.exe` e `vf-core validate-project` + `vf-core qa-sheet` passando em envelope completo.

## Protocolo de Execução (OpenCode | DeepSeek V4.1 Flash 1017)

* Execute 1 fase por sessão limpa, respeitando estritamente a ordem numérica (`Fase 1` -> `Fase 7`).
* Leia SOMENTE os arquivos listados em `LER` e `EDITAR` da fase atual antes de editar.
* **Proibido:** tocar arquivos fora da lista; truncar código (`...`, `TODO`, `pass`, placeholders); silenciar exceções; desativar, pular ou enfraquecer testes/linters; adicionar dependências não listadas; implementar síntese procedural de áudio/SFX/música ou mídia fake em `src/`; mockar `ffmpeg`/`ffprobe`/`melt` nos testes de mídia (rede HTTP em testes unitários usa `httpx.MockTransport`); gerar `.mp4` automaticamente fora das tools `*_render`; escrever a flag NVENC proibida com underscore sob `src/`; tocar no `opencode.json` global (`~/.config/opencode/` ou `%APPDATA%\opencode`); quebrar `test_v41_package_version` ou `test_v42_installers_show_version_441` no `vf-cut`.
* **Qualidade obrigatória no escopo tocado:** funções curtas e coesas, *early returns*, DRY, tipagem estrita, remoção de código morto e imports não usados.
* **Circuit Breaker:** Execute a validação exata ao final da fase. Em falha, faça no máximo 2 tentativas de correção focada. Persistindo o erro, PARE imediatamente e retorne: arquivo, linha, causa provável e output bruto do erro.

## Fase 1: `vf-core` v1.2 — Timeouts/Progresso, Fix `avfilter.crop`, `v1_camera_fx`, Validator Preciso, Review Drag & Drop e QA Visual [P0]

### TL;DR

Centraliza timeouts proporcionais e heartbeat (`progress.py`), migra `crop` para `avfilter.crop` compatível com Kdenlive 26.08.2, impede `in`/`out` além da duração real do asset e `*_final_final.kdenlive`, adiciona `v1_camera_fx` no `envelope.py`, corrige falsos positivos do `validator.py`, torna `review.html` interativo com frases faladas + Drag & Drop + export JSON, e cria `qa_sheet.py` (`vf-core qa-sheet`).

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-core/src/vf_core/{contracts,kdenlive,envelope,validator,review,melt,cli,__init__}.py` | Inspecionar implementações atuais da v1.1 |
| LER | `vf-core/tests/test_core_phase2_kdenlive_and_melt.py`, `test_core_phase4_envelope.py` e `test_core_phase5_validator_and_mapping.py` | Conferir asserções de `crop`, `envelope`, `validator` e `review` |
| CRIAR | `vf-core/src/vf_core/progress.py` | `TaskProgress` (escrita atômica de `progress.json`) e `compute_task_timeout()` |
| CRIAR | `vf-core/src/vf_core/qa_sheet.py` | `generate_qa_contact_sheet()` extraindo frames reais via `melt.exe` com timeout por frame e gerando `qa_contact_sheet.png` + `qa_report.html` |
| EDITAR | `vf-core/pyproject.toml` e `vf-core/src/vf_core/__init__.py` | Atualizar versão para `"1.2.0"`, adicionar `"pillow>=10"` às dependências e reexportar `TaskProgress`, `compute_task_timeout`, `generate_qa_contact_sheet`, `strip_final_suffix` |
| EDITAR | `vf-core/src/vf_core/contracts.py` | Conferir `start_sec`/`end_sec` em `ReviewItem` e adicionar `motion: str = ""` e `slot_index: int = Field(default=-1)` |
| EDITAR | `vf-core/src/vf_core/kdenlive.py` | Substituir emissão de `crop` por `avfilter.crop` (`av.w`, `av.h`, `av.x`, `av.y`, sem `internal_added` e sem `in`/`out`); falhar fail-closed com `ValueError("clip_exceeds_asset_duration")` em `_build_playlist` quando `source_in_frame + duration_frames > asset.duration_frames` para vídeo/áudio; emitir `audio_index="-1"` em bin assets com `channels == 0` |
| EDITAR | `vf-core/src/vf_core/envelope.py` | Implementar `strip_final_suffix(stem)` em `canonical_final_kdenlive_path` (fim de `*_final_final.kdenlive`); aplicar `manifest.meta.get("v1_camera_fx")` na `V1` dividindo clipes nas fronteiras `[fx_start_frame, fx_end_frame)`; clampar `source_in_frame` em `max(0, asset_duration_frames - duration_frames)` quando necessário |
| EDITAR | `vf-core/src/vf_core/validator.py` | Isentar da checagem `zero_mp4` o `source_video` e `.mp4` referenciados em manifestos ou sob `broll_pool/`, `assets/broll/` e `assets/motion/`; exigir `creator` apenas quando a licença pedir atribuição (`BY`, `BY-SA`, `CC-BY`), isentando `provider in {"local", "generated"}` e `stage in {"captions", "motion"}` com licença `generated`; deduplicar linhas do `CREDITS.md` por `(resolved_path, license, creator)` |
| EDITAR | `vf-core/src/vf_core/review.py` | Evoluir `build_review_html` (estático, zero CDN, escape HTML) com timecode `MM:SS → MM:SS`, `spoken_context` destacado, badge de movimento/licença/autor, toggle `Aprovado/Rejeitado`, seletor de movimento, Drag & Drop HTML5 trocando mídia entre slots e botões **"Baixar `review_overrides.json`"** e **"Copiar JSON"** |
| EDITAR | `vf-core/src/vf_core/cli.py` | Adicionar subcomando `qa-sheet <kdenlive> --output-dir DIR [--max-frames 8] [--timeout 60]` retornando exit code `0` iff `ok is True` |
| EDITAR | `vf-core/tests/test_core_phase2_kdenlive_and_melt.py`, `test_core_phase4_envelope.py` e `test_core_phase5_validator_and_mapping.py` | Atualizar/adicionar testes: `avfilter.crop` real no `melt.exe` (split-screen sem vazamento), `clip_exceeds_asset_duration`, `canonical_final_kdenlive_path(out, "video_final_final")` -> `video_final.kdenlive`, `v1_camera_fx` mantendo soma exata de frames, `validator.py` aceitando `.mp4` em `broll_pool/` e reprovando `render.mp4` solto, deduplicação `CREDITS.md`, `review.html` com `draggable="true"`/`spoken_context`/`review_overrides.json`, `TaskProgress` e `qa_sheet.py` real via `melt.exe` |
| NÃO TOCAR | `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-audio/*`, `vf-shorts/*`, `vf-motion/*` | Pacotes irmãos tratados nas fases seguintes |

**Contratos e Invariantes:**

* **`vf-core/src/vf_core/progress.py`:**
* `compute_task_timeout(work_units: float, *, base_sec: float = 30.0, per_unit_sec: float = 1.0, max_sec: float = 300.0) -> float`: retorna `min(max_sec, base_sec + max(0.0, work_units) * per_unit_sec)`.
* `TaskProgress(work_dir: Path, stage: str, total: int, *, filename: str = "progress.json")`: método `update(current: int, message: str = "") -> None` grava atomicamente `{stage, current, total, percent, message, updated_at_utc, elapsed_sec}`; método `done(message: str = "ok") -> None` força `current=total, percent=100.0`.


* **`vf-core/src/vf_core/kdenlive.py` (`avfilter.crop`):**
* Para `KdenliveCropSpec(left, right, top, bottom)` com `any > 0` sobre `(src_w, src_h)` do asset (fallback `(profile.width, profile.height)`): `crop_w = max(2, src_w - left - right)`, `crop_h = max(2, src_h - top - bottom)`, `crop_x = left`, `crop_y = top`.
* Emite antes de `qtblend`: `<filter id="filterN"><property name="mlt_service">avfilter.crop</property><property name="kdenlive_id">avfilter.crop</property><property name="av.w">{crop_w}</property><property name="av.h">{crop_h}</property><property name="av.x">{crop_x}</property><property name="av.y">{crop_y}</property><property name="kdenlive:collapsed">0</property></filter>`.
* Em `_build_playlist`, para `asset.kind in {"video", "audio"}`, se `clip.source_in_frame + clip.duration_frames > asset.duration_frames`, levanta `ValueError("clip_exceeds_asset_duration")`.


* **`vf-core/src/vf_core/envelope.py`:**
* `strip_final_suffix(stem: str) -> str`: remove ocorrências repetidas de `_final` ao final do `stem`; `canonical_final_kdenlive_path` sempre retorna `output_dir / f"{strip_final_suffix(stem)}_final.kdenlive"`.
* `_apply_v1_camera_fx(v1_track, fx_items, profile)`: cada item possui `{"start_sec": float, "end_sec": float, "effect": str, "keyframes": list[dict]}`; divide clipes da `V1` apenas nas fronteiras `[fx_start_frame, fx_end_frame)`, preserva `source_in_frame` e soma total de frames, remapeia `frame_offset` para o clipe local e limpa `av_group_key=""` nas fatias criadas quando `A1` não estiver substituída por `dialogue_wav_path` (evitando `AVSplit` órfão).


* **`vf-core/src/vf_core/qa_sheet.py`:**
* `generate_qa_contact_sheet(kdenlive_path: Path, output_dir: Path, *, timestamps_sec: Sequence[float] | None = None, max_frames: int = 8, timeout_sec: float = 60.0) -> dict[str, Any]`.
* Se `find_melt() is None`: retorna `{"ok": False, "error_code": "melt_not_found"}`.
* Extrai cada frame isoladamente (`in={frame} out={frame}` via `melt.exe` com timeout por frame = `max(8.0, timeout_sec / count)`) para `.png` em `tempfile.TemporaryDirectory` (fallback para 1 frame via `avformat` `.mkv` + FFmpeg se PNG direto não produzir arquivo), monta grade com Pillow (`qa_contact_sheet.png`, timecode estampado em cada célula) e `qa_report.html`.


* **`vf-core/src/vf_core/review.py`:**
* Cada card traz `data-asset-id`, `data-start-sec`, `data-end-sec`, `data-slot-index`, `draggable="true"`, texto `spoken_context` e JS inline (`dragstart`/`dragover`/`drop`) trocando a mídia entre os slots mantendo os timecodes/frases fixos no slot.
* Botão de export gera `review_overrides.json` com schema `{"schema_version": 1, "items": [{"asset_id": str, "slot_index": int, "start_sec": float, "end_sec": float, "approved": bool, "motion": str}, ...]}`.



**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Criar `vf-core/src/vf_core/progress.py` e `qa_sheet.py`; editar `pyproject.toml`, `__init__.py`, `contracts.py`, `kdenlive.py`, `envelope.py`, `validator.py`, `review.py` e `cli.py`.
3. Atualizar os 3 arquivos de teste de `vf-core` comprovando `avfilter.crop` e `qa_sheet.py` no `melt.exe` real.

**Edge Cases e Erros Previstos:**

* `stem = "video_final_final"` -> `strip_final_suffix` retorna `"video"` -> `video_final.kdenlive`.
* `clip.source_in_frame + clip.duration_frames > asset.duration_frames` em `kdenlive.py` -> `ValueError("clip_exceeds_asset_duration")`.
* Dois `v1_camera_fx` sobrepostos -> segundo ignorado com warning em vez de quebrar split de `V1`.
* `melt.exe` excedendo timeout em `qa_sheet.py` -> mata árvore de processo e retorna `{"ok": False, "error_code": "qa_sheet_timeout"}`.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-core && uv sync --group dev && uv run ruff check src tests && uv run pytest -q && uv run vf-core health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-core health` com `"ok": true`.

## Fase 2: `vf-cut` — Merge Fail-Closed, Fix Índice Original no Gate, Paralelismo Retórico, Paginação Real e Glossário Limpo [P0]

### TL;DR

Corrige os 5 bugs reais do `vf-cut` reportados no teste de 15 min mantendo `__version__ = "4.4.1"`: erro explícito ao passar parâmetros não-`add_` em `update_mode="merge"`, uso de `word.index` original em `suggested_action` (fim do erro do clipe 86), tolerância a paralelismo retórico em `INTERNAL_RESTART` (clipes 16 e 132), correção de `read_progress.complete` na paginação, filtro anti-ruído em `post_glossary_candidates` e heartbeat `TaskProgress`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-cut/src/vf_cut/{mcp_server,planner_build,planner_gates,planner_trims,asr}.py` | Inspecionar `_plan_impl`, `_record_read_state`, `_clip_gate`, `_internal_restart_residuals`, `_validate_suggested_action` e `extract_post_transcript_glossary_candidates` |
| LER | `vf-cut/tests/test_v45_cli_parity_health_and_gates.py` e `test_v31_read_coverage_gate.py` | Conferir contratos de merge, paginação e gates |
| EDITAR | `vf-cut/src/vf_cut/planner_gates.py` | (1) Resolver índices de `trim_start_at_word_index`, `trim_end_before_word_index` e `excise_ranges` sempre por `working_clip.words[pos].index` (índice original pré-trim) e validar `expected_*_word` contra `original_clips_by_id` (quando fornecido); (2) implementar `_is_rhetorical_parallelism()` ignorando falsos positivos de `INTERNAL_RESTART` em listas paralelas com prefixo funcional/negativo repetido seguido de conteúdo disjunto |
| EDITAR | `vf-cut/src/vf_cut/planner_build.py` | Passar `original_clips_by_id` para `_clip_gate` se `_clip_gate` receber `working_clips` já aparados |
| EDITAR | `vf-cut/src/vf_cut/asr.py` | Endurecer `extract_post_transcript_glossary_candidates()`: descartar tokens `< 3` chars (exceto acrônimo maiúsculo `>= 2` chars com frequência `>= 2`), stopwords e verbos comuns; exigir frequência `>= 2` para termos simples; limitar a `20` termos (retornando `[]` quando nada qualificar) |
| EDITAR | `vf-cut/src/vf_cut/mcp_server.py` | (1) Em `_plan_impl`: se `update_mode == "merge"` e houver valor não-vazio em `discard_clip_ids`, `trim_clips`, `confirm_keep_clip_ids`, `confirm_drop_clip_ids` ou `confirm_verify_clip_ids`, falhar antes de planejar/verificar com `ValueError("merge_mode_requires_add_params")` + entrada em `_FIX_HINTS`; (2) em `_record_read_state`/`_transcript_impl`: `read_progress.complete` exige `len(read_ids) >= len(all_ids)` E `next_offset is None`, resetando `read_state.json` quando `transcript_sha256` ou `total_clips` divergir; (3) emitir `TaskProgress` em `_analyze_impl` e `_plan_impl(..., verify_audio=True)` |
| EDITAR | `vf-cut/tests/test_v45_cli_parity_health_and_gates.py` | Cobrir: `merge_mode_requires_add_params`; clipe pré-aparado (`trim_start_at_word_index=3`) emitindo `suggested_action` com índices originais (`19..22`) aceitos sem `trim_word_mismatch`; paralelismo retórico (`"não precisa X, não precisa Y"` e `"você não vai X, você não vai Y"`) não bloqueando enquanto retake real continua bloqueando; `cut_transcript(offset=0, limit=40)` sobre 141 clipes retornando `read_progress.complete is False`; `post_glossary_candidates` rejeitando `"E"`, `"O"`, `"A"` |
| NÃO TOCAR | `vf-cut/src/vf_cut/{__init__,recut}.py`, `vf-cut/pyproject.toml`, `vf-cut/*.bat`, `vf-cut/AGENTS.md` | Preserva contratos v4.1/v4.2 |

**Contratos e Invariantes:**

* **Mapeamento de índice original (`planner_gates.py`):** toda função que cria `trim_start_at_word_index`, `trim_end_before_word_index` ou `excise_ranges` em `suggested_action` usa `working_clip.words[pos].index` (nunca `pos` cru quando `pos` vem de clipe já aparado), garantindo que `planner_trims._apply_clip_trims_ex` valide contra `original_clip.words` sem `trim_word_mismatch`.
* **`_is_rhetorical_parallelism(left_tokens, right_tokens)`:** retorna `True` quando o prefixo repetido tem `2..4` tokens funcionais/negativos/modais (`"nao precisa"`, `"voce nao vai"`, `"sem precisar"`, `"pode fazer"`, `"voce pode"`) seguido em ambas as cláusulas por `>= 2` tokens de conteúdo disjuntos (interseção `== 0`). Retakes com cláusula esquerda truncada (`< 2` tokens de conteúdo após o prefixo) continuam retornando `False` e bloqueando.
* **Merge fail-closed:** `update_mode="merge"` com qualquer lista não-vazia nos campos de substituição sem `add_` retorna `{"ok": False, "error_code": "merge_mode_requires_add_params", "fix_hint": "Use add_trim_clips/add_discard_clip_ids/add_confirm_* com update_mode='merge' ou troque para update_mode='replace'."}` antes de gastar tempo com `verify_audio`.

**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Editar `vf-cut/src/vf_cut/{planner_gates,planner_build,asr,mcp_server}.py`.
3. Atualizar `vf-cut/tests/test_v45_cli_parity_health_and_gates.py` e rodar toda a suíte `vf-cut`.

**Edge Cases e Erros Previstos:**

* `cut_plan(..., update_mode="merge", verify_audio=True)` sem listas não-`add_` -> continua operando normalmente.
* `cut_transcript(offset=0, limit=40)` com `total_clips == 30` -> `complete == True` e `next_offset is None`.
* Retake real após paralelismo parcial -> bloqueado normalmente pelos gates v4.4.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-cut && uv run ruff check src tests && uv run pytest -q && uv run vf-cut health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` em toda a suíte `vf-cut` e `vf-cut health` com `"ok": true`.

## Fase 3: `vf-captions` v1.3 — Sincronia Cirúrgica, Movimento Pop/Bounce, Rotação de Estilos, Reuso `aligned_words.json` e Shorts In-Place [P0]

### TL;DR

Corrige legendas que ultrapassam a fala (trim de blanks finais do Viterbi e bloqueio de expansão até `pad_after` quando `alignment_applied=True`), adiciona animação real `\t(...)` pop/bounce preservando o `_STYLE_CONTRACT` dos 5 estilos, expõe `style_rotation`, corrige descoberta/reuso de `aligned_words.json` com `reuse_reason`, reporta clamp de `tail_linger_sec`, bloqueia términos em reticências/vírgula no `smart_selector`, atualiza `short_XX.kdenlive` in-place e adiciona `TaskProgress` + timeout no CTC.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-captions/src/vf_captions/{models,aligner,smart_selector,chunker,ass_writer,presets,pipeline,mcp_server,cli}.py` | Inspecionar implementação atual da v1.2 |
| LER | `vf-captions/tests/test_captions_sync_fix.py` e `test_captions_styles_and_smart.py` | Conferir `_STYLE_CONTRACT` e asserções de path |
| EDITAR | `vf-captions/pyproject.toml` e `vf-captions/src/vf_captions/__init__.py` | Atualizar versão para `"1.3.0"` |
| EDITAR | `vf-captions/src/vf_captions/models.py` | Adicionar `reuse_reason: str = ""`, `effective_tail_linger_sec: float = 0.0` e `warnings: list[str] = Field(default_factory=list)` em `CaptionGenerateResult` |
| EDITAR | `vf-captions/src/vf_captions/aligner.py` | (1) Aparar `blank_id` final no Viterbi e clampar `source_end` da última palavra em `min(source_end, sentence.source_end_sec + 0.04)` (nunca herdar `+0.15 s` do `ALIGNER_PAD_SEC`); (2) procurar `aligned_words.json` em `job_dir`, `job_dir/work`, `job_dir.parent/work` e `project_dir/work`, casar sentenças por sequência normalizada com tolerância `1.0 s`, reportar sempre `reuse_reason`; (3) aplicar `compute_task_timeout` + `TaskProgress` no loop CTC |
| EDITAR | `vf-captions/src/vf_captions/smart_selector.py` | (1) Bloquear término de `SmartCaptionMoment` em reticências (`...`/`…`), vírgula (`,`), dois-pontos (`:`), ponto e vírgula (`;`) ou `_DANGLING_END_TOKENS`, estendendo até `+3.5 s` ou recuando 1 sentença; (2) adicionar `style_rotation: Sequence[str] = ()` alternando estilos ciclicamente nos momentos do corpo (preservando `hook_preset` nos ganchos) |
| EDITAR | `vf-captions/src/vf_captions/chunker.py` | Quando `alignment_applied=True`, **não** expandir `w_last` até `sentence.edited_end_sec` (que contém `pad_after_ms` de silêncio), aplicando apenas `effective_tail_linger = min(tail_linger_sec, 0.12)` e registrando aviso `"tail_linger_clamped"` em `warnings` quando `effective_tail_linger != tail_linger_sec` |
| EDITAR | `vf-captions/src/vf_captions/presets.py` e `ass_writer.py` | Adicionar `animate_pop: bool = True` em `CaptionStylePreset` (e `animate: bool = True` em `render_ass`), emitindo na palavra ativa `{\c<active>\fscx100\fscy100\t(0,70,\fscx<pop>\fscy<pop>)\t(70,170,\fscx<active_scale>\fscy<active_scale>)}` onde `pop = preset.active_scale_pct + 6` e `active_scale = preset.active_scale_pct` (preserva `_STYLE_CONTRACT`!) + `\fad(50,30)` no início do chunk |
| EDITAR | `vf-captions/src/vf_captions/{pipeline,mcp_server,cli}.py` | Expor `style_rotation: list[str] |
| EDITAR | `vf-captions/tests/test_captions_sync_fix.py` e `test_captions_styles_and_smart.py` | Testar: fim CTC clampado sem vazar `+0.15 s` nem `pad_after`; warning `"tail_linger_clamped"`; tag `\t(` presente no `.ass` preservando `active_scale` de cada preset; bloqueio de final `"Workspace Education..."`; `style_rotation` aplicando os 5 estilos no mesmo `.ass`; reuso de `aligned_words.json` dentro de `work/` + `reuse_reason`; atualização in-place de `short_01.kdenlive` |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-broll/*`, `vf-audio/*`, `vf-shorts/*`, `vf-motion/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **Precisão temporal CTC:** `source_end <= sentence.source_end_sec + 0.04` e `chunker.py` não expande `w_last` até `sentence.edited_end_sec` quando `alignment_applied=True`.
* **Animação preservando contratos:** `\t(0,70,\fscx{pop}\fscy{pop})\t(70,170,\fscx{scale}\fscy{scale})` usa `scale = preset.active_scale_pct` (mantendo asserts de `test_captions_styles_and_smart.py` intactos) e `pop = scale + 6`.
* **`reuse_reason` explícito:** valores possíveis incluem `"ok"`, `"cut_aligned_words_not_found"`, `"invalid_cut_cache_json"`, `"no_overlapping_sentences_in_cut_cache"`.

**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Editar `vf-captions/pyproject.toml` e `vf-captions/src/vf_captions/{__init__,models,aligner,smart_selector,chunker,presets,ass_writer,pipeline,mcp_server,cli}.py`.
3. Atualizar `test_captions_sync_fix.py` e `test_captions_styles_and_smart.py`.

**Edge Cases e Erros Previstos:**

* `style_rotation` com nome inválido -> `ValueError("unknown_caption_preset")`.
* Palavra curta (`0.08 s`) com `\t(0,70,...)` -> clamp nativo do `libass` sem artefato.
* `aligned_words.json` encontrado sem interseção -> `reused_cut_alignments=0` e `reuse_reason="no_overlapping_sentences_in_cut_cache"`.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-captions && uv run ruff check src tests && uv run pytest -q && uv run vf-captions health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-captions health` com `"ok": true`.

## Fase 4: `vf-broll` v1.3 — `blur_bg`/`custom_bg`, Pré-Corte `.mkv`, Limite `40 MB / 180 s`, `candidate_id`, Queries Conceituais e Drag & Drop [P0]

### TL;DR

Impõe teto rígido `<= 40 MB` e `<= 180 s` (com `HEAD` pre-check e streaming abortável), pré-recorta vídeos em `assets/broll/<uid>.mkv` (fim de `in`/`out` fora do limite e de downloads de `1,08 GB`), adiciona `fit_mode` (`auto`/`cover`/`blur_bg`/`custom_bg`) para mídias que não preenchem o frame, salva `broll_catalog.json` (`candidate_id`), melhora queries PT→EN por conceito, cobre a última janela (`ceil`), preenche `spoken_context` no `review.html` e aceita `overrides_path` do Drag & Drop.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-broll/src/vf_broll/{models,providers,slot_selector,pipeline,mcp_server,cli}.py` | Inspecionar implementação atual da v1.2 |
| LER | `vf-broll/tests/test_broll_phase{1_providers_and_motion,2_kdenlive_e2e,3_mcp_cli_setup}.py` | Conferir testes existentes |
| EDITAR | `vf-broll/pyproject.toml` e `vf-broll/src/vf_broll/__init__.py` | Atualizar versão para `"1.3.0"` |
| EDITAR | `vf-broll/src/vf_broll/models.py` | Adicionar `FitMode = Literal["auto", "cover", "blur_bg", "custom_bg"]`; em `BrollPlacement`: adicionar `candidate_id: str = ""`, tornar `local_path: str = ""` opcional quando `candidate_id` informado, adicionar `fit_mode: FitMode = "auto"` e `background_image_path: str = ""` |
| EDITAR | `vf-broll/src/vf_broll/providers.py` | Aplicar `MAX_VIDEO_BYTES = 40 * 1024 * 1024` e `MAX_VIDEO_DURATION_SEC = 180.0` em todos os provedores (`HEAD` pre-check + streaming abortável + timeout `60 s`); over-fetch `6x` priorizando imagens `width >= 1600`; limpar HTML de `extmetadata.Artist`/`Credit`/`Attribution` na Wikimedia para preencher `creator`; persistir candidatos baixados em `output_dir / "broll_catalog.json"` |
| EDITAR | `vf-broll/src/vf_broll/slot_selector.py` | Cobrir a última janela (`ceil` quando cauda `>= 20 s`, fechando `855–895 s`); substituir tradução literal PT→EN por mapeamento semântico de conceitos (`"corrida de ia"` -> `"artificial intelligence chip technology"`, `"em casa"` não vira `"house footage"`) com blocklist (`"day footage"`, `"b-roll footage"`, `"house footage"`, `"running footage"`) |
| EDITAR | `vf-broll/src/vf_broll/pipeline.py` | Resolver `candidate_id` via `broll_catalog.json`; aceitar `overrides_path: Path |
| EDITAR | `vf-broll/src/vf_broll/{mcp_server,cli}.py` | Expor `overrides_path: str = ""`, `background_image_path: str = ""` e `default_fit_mode: str = "auto"` em `broll_apply` e CLI |
| EDITAR | `vf-broll/tests/test_broll_phase{1_providers_and_motion,2_kdenlive_e2e,3_mcp_cli_setup}.py` | Testar: rejeição de vídeo `> 40 MB` ou `> 180 s`; aplicação por `candidate_id`; queries conceituais sem `"house footage"`/`"running footage"`; última janela `855–895 s` coberta; `blur_bg` e `custom_bg` em imagem vertical + vídeo `4:3` no `melt.exe` real (zero barras pretas); `spoken_context` preenchido no `review.html`; troca de slots via `overrides_path` |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-audio/*`, `vf-shorts/*`, `vf-motion/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **Pré-corte de vídeo (`_prepare_video_clip`):** nunca referencia vídeo externo de `1 GB` diretamente no `.kdenlive`; sempre gera `assets/broll/<uid>.mkv` (nunca `.mp4`), sem trilha de áudio (`-an`), duração exata `end_sec - start_sec`, `source_in_frame=0`. Se `probe.duration_sec < duration`, aplica `-stream_loop -1 -t {duration}`.
* **Regra `fit_mode="auto"`:** se `|src_ar / canvas_ar - 1.0| > 0.22`, aplica automaticamente `blur_bg` (fundo desfocado escurecido + mídia inteira nítida centralizada); caso contrário aplica `cover`.
* **`candidate_id`:** `broll_catalog.json` armazena `{candidate_id: {local_path, kind, title, creator, license, license_version, source_url, width, height, duration_sec}}` e falha com `ValueError("broll_candidate_not_found")` se um ID não existir no catálogo.

**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Editar `vf-broll/pyproject.toml` e `vf-broll/src/vf_broll/{__init__,models,providers,slot_selector,pipeline,mcp_server,cli}.py`.
3. Atualizar os 3 arquivos de teste de `vf-broll` (incluindo provas reais no `melt.exe` para `blur_bg`, `custom_bg` e `overrides_path`).

**Edge Cases e Erros Previstos:**

* `fit_mode="custom_bg"` sem `background_image_path` existente -> `FileNotFoundError("broll_background_missing")`.
* `HEAD` não suportado pelo servidor remoto -> streaming aborta assim que total de bytes lidos exceder `40 MB`, apaga `.tmp` e emite warning `"broll_video_too_large"`.
* `broll_apply` com `candidate_id` e `local_path` ambos vazios -> `ValidationError`.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-broll && uv run ruff check src tests && uv run pytest -q && uv run vf-broll health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-broll health` com `"ok": true`.

## Fase 5: `vf-audio` v1.3 (SFX Anti-Voz + Distribuição + `candidate_id`) + `vf-shorts` v1.2 (Rastreamento Multi-Estágio + Split-Screen Full) [P0]

### TL;DR

Elimina voz falada em SFX no `vf-audio` (bloqueio Lingua Libre/pronúncias + `audio_catalog.json` + distribuição uniforme de SFX pela timeline + queries validadas) e corrige o enquadramento/erro de abertura dos Shorts no `vf-shorts` (tracker multi-estágio CLAHE + `alt2`/`default`/`profile`/`upperbody` + `motion_centroid` + warning explícito em `centered_fallback` + `avfilter.crop` preenchendo `100%` da metade inferior do `split_screen`).

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-audio/src/vf_audio/{models,providers,cues,dialogue,pipeline,mcp_server,cli}.py` | Inspecionar implementação atual do `vf-audio` |
| LER | `vf-shorts/src/vf_shorts/{models,face_tracker,pipeline,mcp_server,cli}.py` | Inspecionar implementação atual do `vf-shorts` |
| LER | `vf-audio/tests/test_audio_phase{1_providers,2_ducking_and_cues,3_kdenlive_e2e}.py` e `vf-shorts/tests/test_shorts_phase{1_hooks_and_tracker,2_kdenlive_e2e}.py` | Conferir testes existentes |
| EDITAR | `vf-audio/pyproject.toml` e `vf-audio/src/vf_audio/__init__.py` | Atualizar versão para `"1.3.0"` |
| EDITAR | `vf-audio/src/vf_audio/models.py` | Permitir `candidate_id: str = ""` em `MusicPlacement` e `SfxPlacement` (`local_path: str = ""` opcional quando `candidate_id` informado) |
| EDITAR | `vf-audio/src/vf_audio/providers.py` | Bloquear `_SFX_SPEECH_BLOCKLIST` (Lingua Libre, `ll-q`, pronúncias, voz falada) quando `kind == "sfx"`; persistir `output_dir / "audio_catalog.json"`; aplicar `compute_task_timeout` em downloads e `prepare_audio_wav` |
| EDITAR | `vf-audio/src/vf_audio/cues.py` | Distribuir os `max_sfx` cues uniformemente em buckets por toda a timeline (não concentrados nos primeiros 67 s) e usar queries de alto acerto (`"ambient instrumental"`, `"electronic instrumental"`, `"piano instrumental"`, `"whoosh"`, `"click"`, `"chime"`, `"bell"`) |
| EDITAR | `vf-audio/src/vf_audio/{dialogue,pipeline}.py` | Resolver `candidate_id` via `audio_catalog.json`; aplicar `compute_task_timeout` + `TaskProgress` em `build_normalized_dialogue_wav` |
| EDITAR | `vf-shorts/pyproject.toml` e `vf-shorts/src/vf_shorts/__init__.py` | Atualizar versão para `"1.2.0"` |
| EDITAR | `vf-shorts/src/vf_shorts/models.py` | Adicionar `tracking_method: str = ""`, `speaker_cx_median: float = 0.5` e `warnings: list[str] = Field(default_factory=list)` em `ShortCreateResult` |
| EDITAR | `vf-shorts/src/vf_shorts/face_tracker.py` | Implementar detecção multi-estágio offline: CLAHE `960 px` -> `alt2` -> `default` -> `profile` (+ espelhado) -> `upperbody` -> **centroide de movimento inter-frame** na faixa superior `65%` (`motion_centroid`, clamp `cx in [0.20, 0.80]`) -> `centered_fallback`; retornar `(points, tracking_method)` com `compute_task_timeout` + `TaskProgress` |
| EDITAR | `vf-shorts/src/vf_shorts/{pipeline,mcp_server,cli}.py` | Aceitar `speaker_x_hint: float |
| EDITAR | `vf-audio/tests/test_audio_phase{1_providers,2_ducking_and_cues,3_kdenlive_e2e}.py` e `vf-shorts/tests/test_shorts_phase{1_hooks_and_tracker,2_kdenlive_e2e}.py` | Testar: rejeição de `"LL-Q1860 (eng)-Vealhurl-whoosh.wav"` e `"Pronunciation of whoosh"` em SFX; `audio_apply` via `candidate_id`; SFX distribuídos em vídeo de `900 s`; `motion_centroid` detectando apresentador deslocado (`cx ≈ 0.65`) quando Haar retorna `0`; warning explícito em `centered_fallback`; `split_screen` preenchendo 100% da metade inferior com `avfilter.crop` no `melt.exe` |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-motion/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **`_SFX_SPEECH_BLOCKLIST` (`vf-audio/providers.py`):** `("lingua libre", "ll-q", "pronunciation", "pronounced", "spoken", "speech", "voice", "vocal", "saying", "en-us-", "en-uk-", "fr-", "pt-", "es-", "de-")` inspecionada em `title`, `source_url`, `download_url` e `creator` quando `kind == "sfx"`.
* **`tracking_method` (`vf-shorts/face_tracker.py`):** um de `"haar_face"`, `"haar_upperbody"`, `"motion_centroid"`, `"manual_hint"`, `"centered_fallback"`. Sempre que `tracking_method == "centered_fallback"`, adiciona `"face_tracking_fallback_centered"` em `ShortCreateResult.warnings`.
* **`split_screen` sem barras:** a metade inferior recebe `KdenliveCropSpec` (`avfilter.crop`, sem `in`/`out`) cobrindo a razão `target_width / bottom_h` (em `cover`) ou proxy `.mkv` `target_width x bottom_h` composto sobre fundo desfocado (em `blur_bg`).

**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Editar `vf-audio` (`pyproject.toml`, `src/vf_audio/*`) e seus testes.
3. Editar `vf-shorts` (`pyproject.toml`, `src/vf_shorts/*`) e seus testes (incluindo prova real no `melt.exe` com `avfilter.crop` na metade superior e inferior do `split_screen`).

**Edge Cases e Erros Previstos:**

* Vídeo totalmente estático sem rosto -> `tracking_method="centered_fallback"` e warning explícito.
* `speaker_x_hint=0.62` -> força `cx=0.62` e `tracking_method="manual_hint"`.
* `audio_apply` com `candidate_id` ausente no catálogo -> `{"ok": False, "error_code": "audio_candidate_not_found"}`.

**Validação (PASS/FAIL):**

* **Comando:** `(cd vf-audio && uv run ruff check src tests && uv run pytest -q && uv run vf-audio health) && (cd vf-shorts && uv run ruff check src tests && uv run pytest -q && uv run vf-shorts health)`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` em `vf-audio` e `vf-shorts` e ambos os `health` com `"ok": true`.

## Fase 6: `vf-motion` v1.2 — Anti-Hang/Timeouts (`text_behind` Rápido + Playwright) e Novo Motor `camera_fx` na `V1` [P0]

### TL;DR

Elimina travamentos sem timeout no `vf-motion` (prazos rígidos proporcionais + `TaskProgress` no Playwright e no `rembg`, inferência `rembg` otimizada em `640px@<=30fps` com timeout de inicialização e fallback seguro, e `matte_model_cached` + smoke-test em `motion_health`), adiciona `blur_bg` em `perspective_25d` e cria `camera_fx.py` (`zoom_in`, `zoom_out`, `punch_in`, `punch_out`, `drift_pan` na `V1` sincronizados ao transcript).

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-motion/src/vf_motion/{models,renderer,subject_matte,pipeline,mcp_server,cli}.py` | Inspecionar implementação atual da v1.1 |
| LER | `vf-motion/AGENTS.md` e `vf-motion/tests/test_motion_phase{1_templates_and_render,2_kdenlive_and_mcp}.py` | Conferir contagem de tools MCP e testes existentes |
| CRIAR | `vf-motion/src/vf_motion/camera_fx.py` | `suggest_camera_fx()` (evita intervalos cobertos por `broll_manifest`) e `build_camera_fx_keyframes()` (`zoom_in`, `zoom_out`, `punch_in`, `punch_out`, `drift_pan`) |
| EDITAR | `vf-motion/pyproject.toml` e `vf-motion/src/vf_motion/__init__.py` | Atualizar versão para `"1.2.0"` |
| EDITAR | `vf-motion/src/vf_motion/models.py` | Adicionar `CameraFxKind = Literal["zoom_in", "zoom_out", "punch_in", "punch_out", "drift_pan"]`, `CameraFxSuggestion`, `"camera_fx"` em `MotionPlacementKind`, `effect: CameraFxKind |
| EDITAR | `vf-motion/src/vf_motion/renderer.py` | Impor `timeout_sec` proporcional (`compute_task_timeout(total_frames, base_sec=30, per_unit_sec=0.5, max_sec=240)`), `page.set_default_timeout(15000)`, verificação de deadline a cada frame, kill de árvore de processo em timeout (`TimeoutError("motion_render_timeout")`) e `TaskProgress` |
| EDITAR | `vf-motion/src/vf_motion/subject_matte.py` | Limitar FPS de extração a `min(fps, 30)` e rodar `rembg` em `matte_max_width=640` (reaplicando máscara bilinear + feather no tamanho original); executar `rembg.new_session("u2net_human_seg")` em `ThreadPoolExecutor(max_workers=1)` com `init_timeout_sec=45.0` e `shutdown(wait=False, cancel_futures=True)` no timeout; aplicar `timeout_sec` total checado a cada frame (`TimeoutError("matte_timeout")`); emitir `TaskProgress`; implementar `matte_health_check(smoke_test=False, timeout_sec=15.0)` checando cache local `~/.u2net/u2net_human_seg.onnx` / `U2NET_HOME` sem baixar pesos |
| EDITAR | `vf-motion/src/vf_motion/{pipeline,mcp_server,cli}.py` | Suportar `kind="camera_fx"` gravando `meta["v1_camera_fx"]` no `manifests/motion.json`; preparar `perspective_25d` com `blur_bg` se aspect ratio divergir; em `text_behind`, se `matte_timeout` ou `matte_dependency_missing` ocorrer com `fallback_on_matte_error=True`, emitir warning e manter o letreiro (`V3`) sem travar; adicionar 7ª tool MCP `motion_suggest_camera_fx` + CLI `suggest-camera-fx` + `smoke_matte: bool = False` em `motion_health` |
| EDITAR | `vf-motion/AGENTS.md` | Documentar `motion_suggest_camera_fx` e `camera_fx` mantendo `<= 60` linhas |
| EDITAR | `vf-motion/tests/test_motion_phase{1_templates_and_render,2_kdenlive_and_mcp}.py` | Testar: `matte_timeout` disparando em `< 2 s` com `segment_frame_fn` lento e `timeout_sec=0.5`; `motion_render_timeout`; downscale `640px` mantendo dimensões originais na saída; `suggest_camera_fx` desviando de B-rolls; `camera_fx` (`zoom_in` + `punch_in`) validado no `melt.exe` real na `V1`; fallback seguro em `text_behind`; contagem de `7` tools MCP |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-audio/*`, `vf-shorts/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **Seleção `suggest_camera_fx(transcript, *, broll_manifest=None, max_effects=12, min_gap_sec=18.0)`:**
* Ignora janelas que intersectam assets aprovados em `broll_manifest`.
* Mapeia conteúdo falado: gancho `< 30 s` / pergunta / métrica -> `punch_in` (drop-in/drop-out `intensity=1.14`); contraste/virada (`mas`, `porém`, `segredo`, `erro`, `cuidado`, `resultado`) -> `zoom_in` (`1.00 -> 1.12`); fechamento/conclusão -> `zoom_out` (`1.12 -> 1.00`); fala contínua `> 25 s` sem B-roll -> `drift_pan` (`1.06x` suave).


* **Anti-hang obrigatório:** toda chamada Playwright e `rembg` possui deadline explícito; em `TimeoutError`, encerra handles/subprocessos sem travar o MCP e retorna código tipado (`motion_render_timeout` / `matte_timeout`).

**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Criar `vf-motion/src/vf_motion/camera_fx.py` e editar `pyproject.toml`, `__init__.py`, `models.py`, `renderer.py`, `subject_matte.py`, `pipeline.py`, `mcp_server.py`, `cli.py` e `AGENTS.md`.
3. Atualizar os 2 arquivos de teste de `vf-motion` (incluindo timeout rápido e prova real de `camera_fx` no `melt.exe`).

**Edge Cases e Erros Previstos:**

* `rembg` travado baixando modelo na 1ª execução -> `init_timeout_sec=45.0` dispara `matte_timeout` limpo (e `fallback_on_matte_error=True` mantém o letreiro em `V3`).
* Vídeo inteiro coberto por B-roll -> `suggest_camera_fx` retorna `[]` sem erro.
* Clipe `V1` mais curto que `0.5 s` dentro de `punch_in` -> ignorado com warning.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-motion && uv run ruff check src tests && uv run pytest -q && uv run vf-motion health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-motion health` com `"ok": true`.

## Fase 7: Consolidação `vf-studio` v2.2.0 — Receitas Alinhadas à API, Variedade Total, QA Visual, Limpeza e Validação Global [P1]

### TL;DR

Alinha `recipes/{teste_completo,youtube,shorts}.md` às assinaturas reais das tools MCP, ativa variedade completa no `/teste-completo` (rotação dos 5 estilos de legenda, `camera_fx` na `V1`, `blur_bg`/`cover`/4 motions no B-roll, SFX anti-voz distribuídos, 3 Shorts distintos, `validate-project` e `qa-sheet` via `uv run --project`), remove os 5 `PLAN-*.md` obsoletos, sincroniza versões/docs para `v2.2.0` e executa a validação global dos 7 pacotes.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `recipes/{teste_completo,youtube,shorts,decupar}.md` | Auditar assinaturas reais contra cada `mcp_server.py` |
| LER | `instalar_vf_studio.bat`, `preparar_pasta_vf_studio.bat`, `README.md` | Conferir cabeçalhos e linhas obrigatórias |
| LER | `vf-core/tests/test_studio_setup.py` e `vf-cut/tests/test_v42_windows_ctc_and_editorial_fixes.py` | Conferir guardas contratuais |
| EDITAR | `recipes/teste_completo.md` | Alinhar 100% à API: (1) `vf-cut`: `add_trim_clips`/`add_discard_clip_ids` em `merge`, ler todas as páginas até `complete == true`, checar `export_blocked == false`, não repetir ASR se `post_glossary_candidates == []`; (2) `vf-captions`: `caption_mode="smart"`, `smart_max_moments=0`, `smart_hook_preset="opus_punch"`, `style_rotation=["editorial_gold", "cyber_neon", "cinema_pill", "mono_terminal", "opus_punch"]`, `align_words="auto"`; (3) `vf-broll`: `broll_suggest_slots(max_slots=0, density_sec=45.0, pair_video_and_image=True)`, aplicar por `candidate_id` com `fade_in_sec`/`fade_out_sec` **dentro de cada item**, variando `zoom_in`/`zoom_out`/`pan_left`/`pan_right` e `fit_mode="blur_bg"` em mídia não-16:9; (4) `vf-audio`: `audio_search(allow_vocals=False)` (1 música instrumental + `>= 3` SFX sem voz), aplicar por `candidate_id` com `loop`/`base_gain_db`/`duck_gain_db` **dentro do item de música** e `dialogue_mode="auto"`; (5) `vf-motion`: `motion_suggest_camera_fx` + `motion_apply` com `camera_fx` na `V1` (`zoom_in`, `zoom_out`, `punch_in`, `punch_out`, `drift_pan`), `>= 2` templates gráficos, `1` `perspective_25d` e `text_behind` (com `fallback_on_matte_error=True` se `matte_ok`) -> `<stem>_final.kdenlive` único; (6) `vf-shorts`: 3 Shorts distintos (`short_01` `full_face`, `short_02` `split_screen` com B-roll vídeo, `short_03` `split_screen`/`full_face` com `bottom_fit_mode="blur_bg"`) + `captions_generate(..., caption_mode="full", preset="opus_punch")` atualizando cada `short_0X.kdenlive` in-place; (7) `uv run --project <raiz>/vf-core vf-core validate-project <final> --job-state <job_state>` + `uv run --project <raiz>/vf-core vf-core qa-sheet <final> --output-dir teste_completo_out` |
| EDITAR | `recipes/youtube.md` e `recipes/shorts.md` | Alinhar assinaturas (`candidate_id`, campos por item, `camera_fx`, `uv run --project`, atualização in-place de `short_XX.kdenlive`) |
| EDITAR | `instalar_vf_studio.bat`, `preparar_pasta_vf_studio.bat`, `README.md` | Atualizar para `vf-studio v2.2.0` preservando `chcp 65001`, `PYTHONUTF8=1`, `PYTHONIOENCODING=utf-8` e `taskkill` dos 6 `*-mcp.exe` |
| EDITAR | `vf-captions/AGENTS.md`, `vf-broll/AGENTS.md`, `vf-audio/AGENTS.md`, `vf-shorts/AGENTS.md`, `vf-motion/README.md` e wrappers `.bat` respectivos | Sincronizar versões (`1.3.0`/`1.2.0`) e recursos (`style_rotation`, `candidate_id`, `blur_bg`, `overrides_path`, `camera_fx`, `motion_suggest_camera_fx`) mantendo todo `AGENTS.md <= 60` linhas |
| EDITAR | `vf-core/tests/test_studio_setup.py` | Validar em `recipes/teste_completo.md` os 6 MCPs, `style_rotation`, `candidate_id`, `camera_fx`, `blur_bg`, `uv run --project`, `validate-project`, `qa-sheet`, `CREDITS.md`, `short_01`/`short_02`/`short_03`, e ausência de `fade_in_sec`/`duck_gain_db` escritos como argumentos top-level de `broll_apply`/`audio_apply` |
| REMOVER | `PLAN-2b-vf-captions.md`, `PLAN-vf-audio-v1.5.md`, `PLAN-vf-captions-v1.1-vf-broll.md`, `PLAN-vf-studio-v2.md`, `PLAN-vf-studio-v2.1.md` | Remover planos históricos após confirmar que nenhum teste referencia esses nomes |
| NÃO TOCAR | `vf-cut/src/*`, `vf-cut/AGENTS.md`, `vf-cut/*.bat` | Protegidos pelos testes contratuais do `vf-cut` |

**Contratos e Invariantes:**

* Nenhum argumento exclusivo de item (`fade_in_sec`, `loop`, `base_gain_db`, `duck_gain_db`) aparece como parâmetro top-level nas receitas.
* Todo `AGENTS.md` alterado permanece `<= 60` linhas e referencia apenas tools registradas no respectivo FastMCP.
* Comandos `vf-core` nas receitas usam `uv run --project`, funcionando sem `vf-core` no `PATH` do Windows.

**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Verificar por busca se algum arquivo em `*/tests/` referencia `PLAN-*.md`; remover apenas os não referenciados.
3. Editar `recipes/{teste_completo,youtube,shorts}.md`, `instalar_vf_studio.bat`, `preparar_pasta_vf_studio.bat`, `README.md` e os `AGENTS.md`/`README.md`/wrappers `.bat` indicados.
4. Atualizar `vf-core/tests/test_studio_setup.py`.
5. Executar a validação global nos 7 pacotes.

**Edge Cases e Erros Previstos:**

* Quebra de guarda contratual em `test_wrappers_agents_and_readme_contract` de algum pacote irmão -> manter strings obrigatórias verificadas pelos testes existentes.
* Quebra de `vf-cut/tests/test_v42_windows_ctc_and_editorial_fixes.py` -> manter `chcp 65001`, `PYTHONUTF8=1`, `PYTHONIOENCODING=utf-8` e `taskkill` em `instalar_vf_studio.bat`.

**Validação (PASS/FAIL):**

* **Comando:**
```bash
(cd vf-core && uv run ruff check src tests && uv run pytest -q && uv run vf-core health) && (cd vf-cut && uv run ruff check src tests && uv run pytest -q && uv run vf-cut health) && (cd vf-captions && uv run ruff check src tests && uv run pytest -q && uv run vf-captions health) && (cd vf-broll && uv run ruff check src tests && uv run pytest -q && uv run vf-broll health) && (cd vf-audio && uv run ruff check src tests && uv run pytest -q && uv run vf-audio health) && (cd vf-shorts && uv run ruff check src tests && uv run pytest -q && uv run vf-shorts health) && (cd vf-motion && uv run ruff check src tests && uv run pytest -q && uv run vf-motion health)

```


* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` nos 7 pacotes (`vf-core`, `vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`, `vf-shorts`, `vf-motion`) e todos os `health` retornando `"ok": true`. 
