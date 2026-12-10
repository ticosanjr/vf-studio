## TL;DR

* **Objetivo:** Evoluir o workspace `vf-studio` (`vf-core` + `vf-cut`) para operar 100% em **modo `2b` Kdenlive-first sem MP4 intermediário** (clipes brutos recortados em V1/A1 + compilador cumulativo `envelope.py` + `AVSplit` 0-based) e implementar o novo pacote irmão **`vf-captions` v1.0** (legendas karaoke `.ass` seletivas 16:9/9:16 nativas do Kdenlive 26.08.2, MCP + CLI + instaladores locais).


* **Plano:** 5 fases em ordem sequencial (`Fase 1` -> `Fase 5`).
* **Critério global de pronto:** `ruff check src tests` e `pytest -q` com exit code `0` e `0 failed` nos três pacotes (`vf-core`, `vf-cut`, `vf-captions`), sem geração automática de `.mp4` no fluxo normal, com provas reais via `melt.exe` nos testes automatizados.

## Protocolo de Execução (OpenCode | DeepSeek V4.1 Flash 1017)

* Execute 1 fase por sessão limpa, respeitando estritamente a ordem numérica (`Fase 1` -> `Fase 5`).
* Leia SOMENTE os arquivos listados em `LER` e `EDITAR` da fase atual antes de editar.
* **Proibido:** tocar arquivos fora da lista; truncar código (`...`, `TODO`, `pass`, placeholders); silenciar exceções; desativar, pular ou enfraquecer testes/linters; adicionar dependências não listadas; implementar qualquer síntese procedural de áudio/SFX/música; mockar `ffmpeg`/`ffprobe`/`melt` nos testes de mídia; escrever o nome proibido de flag NVENC com underscore em qualquer arquivo sob `src/`; tocar no `opencode.json` global (`~/.config/opencode/` ou `%APPDATA%\opencode`); criar abstrações fora do especificado.
* **Qualidade obrigatória no escopo tocado:** funções curtas e coesas, *early returns*, DRY, tipagem estrita, remoção de código morto e imports não usados.
* **Circuit Breaker:** Execute a validação exata ao final da fase. Em falha, faça no máximo 2 tentativas de correção focada. Persistindo o erro, PARE imediatamente e retorne: arquivo, linha, causa provável e output bruto do erro.

## Fase 1: `vf-core` — Fix `AVSplit` 0-based, `BaseTimeline`, `envelope.py` e Limpeza [P0]

### TL;DR

Corrige os índices `AVSplit` de `1`-based para `0`-based em `vf-core/src/vf_core/kdenlive.py`, adiciona `BaseTimeline` e o compilador cumulativo de Pasta-Envelope (`envelope.py`) suportando trilhas cortadas (`2b`, sem MP4 intermediário) e `.mp4` avulso (`2C`), e remove duplicatas obsoletas de testes/docs.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-core/src/vf_core/kdenlive.py` | Inspecionar construção de `groups` (`AVSplit`), `KdenliveProjectSpec`, `compile_kdenlive_project` |
| LER | `vf-core/src/vf_core/contracts.py` | Inspecionar `JobState`, `StageManifest`, `AssetEntry`, `write_json_atomic`, `read_json_model` |
| LER | `vf-core/src/vf_core/ffmpeg.py` | Usar `probe_media` no fallback `.mp4` avulso |
| LER | `vf-core/tests/test_core_phase1_media.py` | Conferir cobertura antes de remover duplicata |
| LER | `vf-core/tests/test_phase1_core_media.py` | Verificar se há algum teste único a migrar antes de remover |
| LER | `vf-core/tests/test_core_phase2_kdenlive_and_melt.py` | Conferir asserções atuais de `groups` (`AVSplit`) |
| LER | `vf-core/tests/test_core_phase3_transcript_review_cli.py` | Conferir cobertura antes de remover duplicata |
| LER | `vf-core/tests/test_phase2_transcript_and_review.py` | Verificar se há algum teste único a migrar antes de remover |
| EDITAR | `vf-core/src/vf_core/contracts.py` | Adicionar `base_timeline_path: str = ""` em `JobState` |
| EDITAR | `vf-core/src/vf_core/kdenlive.py` | Corrigir `track_index` de `AVSplit` para `0`-based (mantendo `b_track` `1`-based nas `<transition>`) |
| CRIAR | `vf-core/src/vf_core/envelope.py` | `BaseTimeline`, `base_timeline_from_video`, `upsert_stage_manifest`, `compile_envelope_kdenlive` |
| EDITAR | `vf-core/src/vf_core/__init__.py` | Reexportar `BaseTimeline`, `base_timeline_from_video`, `upsert_stage_manifest`, `compile_envelope_kdenlive` |
| EDITAR | `vf-core/tests/test_core_phase2_kdenlive_and_melt.py` | Atualizar/travar asserção `AVSplit` 0-based (`"0:<frame>:-1"` áudio e `"1:<frame>:-1"` vídeo) |
| CRIAR | `vf-core/tests/test_core_phase4_envelope.py` | Testes de `BaseTimeline` multi-clipe (sem MP4 intermediário), fallback `.mp4` avulso, mesclagem de manifestos (`captions`, `broll`, `audio`) e preservação de estágios |
| REMOVER | `vf-core/tests/test_phase1_core_media.py` | Duplicata integral de `test_core_phase1_media.py` (migrar antes qualquer caso único se existir) |
| REMOVER | `vf-core/tests/test_phase2_transcript_and_review.py` | Duplicata integral de `test_core_phase3_transcript_review_cli.py` (migrar antes qualquer caso único se existir) |
| REMOVER | `PLAN.md` | Plano legado de layout pacote único na raiz, divergente do layout `vf-core/` + `vf-cut/` |
| NÃO TOCAR | `vf-cut/*` | Alterações no `vf-cut` ficam isoladas na Fase 2 |

**Contratos e Invariantes:**

* **`AVSplit` 0-based em `vf-core/src/vf_core/kdenlive.py`:** No `Sequence Tractor`, `kdenlive:sequenceproperties.groups` referencia trilhas com índice `0`-based na ordem das trilhas ordenadas (`0..A-1` para trilhas de áudio, `A..A+V-1` para trilhas de vídeo), ex.: com 1 áudio + 1 vídeo, `"0:<timeline_in>:-1"` (áudio) e `"1:<timeline_in>:-1"` (vídeo). As `<transition>` mantêm `a_track="0"` (`black_track`) e `b_track="1".."A+V"`.


* **`JobState` (`vf-core/src/vf_core/contracts.py`):** adicionar campo retrocompatível `base_timeline_path: str = ""` (mantendo `extra="forbid"`).
* **`vf-core/src/vf_core/envelope.py`:**
* `BaseTimeline(BaseModel)` (`ConfigDict(extra="forbid")`): `schema_version: Literal[1] = 1`, `source_video: str = Field(min_length=1)`, `edited_duration_sec: float = Field(ge=0.0)`, `profile: KdenliveProfile`, `assets: list[KdenliveAsset]`, `tracks: list[KdenliveTrackSpec]`.
* `base_timeline_from_video(video_path: Path) -> BaseTimeline`: executa `probe_media(video_path)`, falha fail-closed com `CoreMediaError(code="invalid_video")` se `not probe.has_video or probe.total_frames <= 0`, e monta `BaseTimeline` com 1 asset e trilhas `A1` (se `probe.has_audio`, senão trilha `A1` vazia para cumprir invariante de `KdenliveProjectSpec`) + `V1` com 1 clipe integral `[0, total_frames)`.
* `upsert_stage_manifest(job_state_path: Path, manifest: StageManifest, manifest_path: Path, *, kdenlive_path: Path | None = None) -> JobState`: grava `manifest` atomicamente em `manifest_path`, lê `JobState`, adiciona `manifest.stage` em `completed_stages` sem duplicatas, registra `manifests[manifest.stage] = str(manifest_path.resolve())`, atualiza `kdenlive_path` se informado (preservando `source_video`, `base_video`, `base_timeline_path`, `edited_transcript_path` e todos os outros manifestos), e grava `JobState` atomicamente.
* `compile_envelope_kdenlive(job_state_path: Path, output_kdenlive_path: Path, *, sequence_name: str = "Sequence 1", use_relative_inside_root: bool = False) -> Path`:
1. Lê `JobState` em `job_state_path`.
2. Carrega `BaseTimeline` de `job_state.base_timeline_path` quando preenchido (modo `2b`: mantém todos os clipes individuais do vídeo bruto em `V1`/`A1`, sem exigir `base_video` `.mp4`); se `base_timeline_path` for vazio, usa `base_timeline_from_video(Path(job_state.base_video or job_state.source_video))`.
3. Lê cada `StageManifest` listado em `job_state.manifests` (ignorando assets com `approved is False`, falhando fail-closed com `FileNotFoundError("manifest_missing")` se o caminho listado em `job_state.manifests` não existir):
* `stage == "captions"`: seleciona o `AssetEntry` com `kind == "subtitle"` e extensão `.ass` como `subtitle_ass_path`.
* `stage in {"broll", "motion"}`: adiciona novos `KdenliveAsset` (`video` ou `image`) + clipes em trilhas de vídeo adicionais ordenadas por `z_hint` (`V2`, `V3`, ...), aplicando `meta.get("transform_keyframes")` e fades se presentes.
* `stage == "audio"`: adiciona novos `KdenliveAsset` (`audio`) + clipes em trilhas de áudio adicionais (`A2`, `A3`, ...) aplicando `meta.get("volume_keyframes")` e fades se presentes.


4. Compila atomicamente via `compile_kdenlive_project(spec, output_kdenlive_path, use_relative_inside_root=use_relative_inside_root)`.





**Passos (ordem estrita):**

1. Ler os 8 arquivos listados em `LER`; se `test_phase1_core_media.py` ou `test_phase2_transcript_and_review.py` tiver algum teste único ausente nos equivalentes `test_core_phase*`, migrar esse teste antes da remoção.
2. Editar `vf-core/src/vf_core/contracts.py` adicionando `base_timeline_path: str = ""` em `JobState`.
3. Editar `vf-core/src/vf_core/kdenlive.py` corrigindo o índice `AVSplit` para `0`-based.
4. Criar `vf-core/src/vf_core/envelope.py` e atualizar `vf-core/src/vf_core/__init__.py`.
5. Remover `vf-core/tests/test_phase1_core_media.py`, `vf-core/tests/test_phase2_transcript_and_review.py` e `PLAN.md`.
6. Atualizar `vf-core/tests/test_core_phase2_kdenlive_and_melt.py` (travar `AVSplit` 0-based) e criar `vf-core/tests/test_core_phase4_envelope.py` validando: modo `2b` com `BaseTimeline` de 2 cortes e `base_video=""` + manifesto `captions` gerando `.kdenlive` v1.1 válido; modo `.mp4` avulso com `base_timeline_path=""`; `upsert_stage_manifest` preservando estágios prévios (`cut`, `broll`) ao adicionar `captions`; rejeição de `manifest_missing` e assets `approved=False` ignorados.

**Edge Cases e Erros Previstos:**

* `JobState` com `base_timeline_path=""` e `base_video=""` apontando para `source_video` inexistente -> `FileNotFoundError` / `CoreMediaError` fail-closed.
* `StageManifest` de `captions` com `assets=[]` -> compila `.kdenlive` válido com `subtitle_ass_path=""`.
* Dois `AssetEntry` no mesmo `z_hint` com tempos sobrepostos -> alocar automaticamente em nova trilha de vídeo superior ou falhar com `kdenlive_track_overlap` somente quando na mesma trilha explícita.
* Isolamento AST: `vf-core` continua com `0` imports de `vf_cut`.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-core && uv sync --group dev && uv run ruff check src tests && uv run pytest -q`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff` e `0 failed` em toda a suíte `vf-core`.

## Fase 2: Ponte `2b` Sem MP4 no `vf-cut` (`base_timeline.json` + `job_state.json`) [P0]

### TL;DR

Refatora `vf-cut/src/vf_cut/nle.py` para expor `build_kdenlive_spec()` e `build_base_timeline()` sem duplicação (DRY) e atualiza `mcp_server.py` para emitir `<stem>_base_timeline.json`, `<stem>_edited_transcript.json` e `<stem>_job_state.json` em `output_dir` mesmo quando `cut_export` rodar apenas `targets=["kdenlive"]` (sem gerar `.mp4`).

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-core/src/vf_core/envelope.py` | Usar `BaseTimeline` e `compile_envelope_kdenlive` |
| LER | `vf-cut/src/vf_cut/nle.py` | Extrair `build_kdenlive_spec` e `build_base_timeline` (DRY) |
| LER | `vf-cut/src/vf_cut/mcp_server.py` | Inspecionar `_bridge_export_artifacts` e `_export_impl` |
| LER | `vf-cut/tests/test_v44_bridge_and_kdenlive26.py` | Verificar testes existentes de ponte e `AVSplit` |
| LER | `vf-cut/tests/test_v44_bridge_contract.py` | Verificar se há algum teste único antes de consolidar duplicata |
| LER | `vf-cut/tests/test_phase4_nle_and_mcp.py` | Conferir asserções de Kdenlive |
| EDITAR | `vf-cut/src/vf_cut/nle.py` | Adicionar `build_kdenlive_spec(plan)` e `build_base_timeline(plan)` usados por `write_kdenlive()` |
| EDITAR | `vf-cut/src/vf_cut/mcp_server.py` | Em `_bridge_export_artifacts()`, emitir `base_timeline.json`, `edited_transcript.json` e `job_state.json` em `output_dir` e `work/` mesmo sem alvo MP4 (`targets=["kdenlive"]` ou `["kdenlive", "recut"]`) |
| EDITAR | `vf-cut/tests/test_v44_bridge_and_kdenlive26.py` | Atualizar asserção `AVSplit` 0-based e adicionar teste E2E `2b` (`targets=["kdenlive"]` sem MP4 -> `job_state.json` + `base_timeline.json` -> recompilação por `vf_core.envelope.compile_envelope_kdenlive` + render real via `melt.exe`) |
| REMOVER | `vf-cut/tests/test_v44_bridge_contract.py` | Consolidar qualquer teste único em `test_v44_bridge_and_kdenlive26.py` para eliminar duplicação |
| NÃO TOCAR | `vf-cut/src/vf_cut/{asr,aligner,clips,acoustic,verify,render,recut,planner,planner_trims,planner_gates,planner_build,planner_reports,setup_local}.py` | Motor de decupagem, render e Recut preservados intactos |
| NÃO TOCAR | `vf-cut/AGENTS.md`, `vf-cut/README.md`, `vf-cut/*.bat` | Protegidos por testes contratuais v3.3/v4.2 |

**Contratos e Invariantes:**

* `vf_cut.nle.build_kdenlive_spec(plan: CutPlan) -> KdenliveProjectSpec`: constrói `KdenliveProjectSpec` com `profile` real do vídeo, asset `source` absoluto e trilhas `A1` + `V1` (reaproveitando `_kdenlive_audio_clips` e `_kdenlive_video_clips`). `write_kdenlive(plan, output_path)` apenas delega para `compile_kdenlive_project(build_kdenlive_spec(plan), Path(output_path), use_relative_inside_root=False)`.
* `vf_cut.nle.build_base_timeline(plan: CutPlan) -> BaseTimeline`: deriva de `build_kdenlive_spec(plan)` com `source_video=str(Path(plan.source_path).expanduser().resolve())` e `edited_duration_sec=plan.edited_duration_sec`.
* `_bridge_export_artifacts()` em `vf-cut/src/vf_cut/mcp_server.py`:
* Determina o prefixo seguro por vídeo (sem colisão em exports concorrentes no mesmo `output_dir`): se existir `primary` MP4 (`final` ou `preview`), usa `primary_path.stem`; senão, se existir alvo `kdenlive` com `ok == True`, usa `Path(kdenlive["path"]).stem`; senão usa `Path(plan.source_path).stem`.
* Quando `(work / "edited_transcript.json").is_file()`:
* Grava `work / "base_timeline.json"` e `output / f"{artifact_stem}_base_timeline.json"` via `write_json_atomic(build_base_timeline(plan))`;
* Grava `output / f"{artifact_stem}_edited_transcript.json"` (atualizando `edited_video` se houver `primary` MP4, ou mantendo `edited_video=""` quando não houver MP4);
* Grava `work / "job_state.json"` e `output / f"{artifact_stem}_job_state.json"` com `completed_stages=["cut"]`, `source_video`, `base_video` (`""` quando sem MP4), `base_timeline_path`, `edited_transcript_path` e `kdenlive_path`;
* Retorna no payload de `_export_impl` as chaves `"edited_transcript_path"`, `"base_timeline_path"` e `"job_state_path"` (mantendo 100% das chaves já existentes).





**Passos (ordem estrita):**

1. Ler os 6 arquivos listados em `LER`; migrar qualquer teste único de `test_v44_bridge_contract.py` para `test_v44_bridge_and_kdenlive26.py`.
2. Editar `vf-cut/src/vf_cut/nle.py` adicionando `build_kdenlive_spec()` e `build_base_timeline()`.
3. Editar `vf-cut/src/vf_cut/mcp_server.py` atualizando `_bridge_export_artifacts()` para o modo `2b` sem MP4.
4. Remover `vf-cut/tests/test_v44_bridge_contract.py` e atualizar `vf-cut/tests/test_v44_bridge_and_kdenlive26.py` cobrindo:
* `AVSplit` 0-based (`"0:..."` e `"1:..."`);
* `cut_export(..., targets=["kdenlive"])` sem gerar nenhum `.mp4` em `output_dir`, confirmando existência e validade de `<stem>_base_timeline.json`, `<stem>_edited_transcript.json` e `<stem>_job_state.json` com `base_video == ""`;
* Recompilação desse `job_state.json` via `vf_core.envelope.compile_envelope_kdenlive()` + render real via `melt.exe` confirmando duração editada correta;
* Exports concorrentes no mesmo `output_dir` (com MP4 e apenas `targets=["kdenlive"]`) sem colisão de arquivos.



**Edge Cases e Erros Previstos:**

* `cut_export(targets=["recut"])` sem `kdenlive` nem MP4 -> ainda grava `base_timeline.json` e `job_state.json` válidos sem falhar.
* `cut_export(dry_run=True)` -> não grava `base_timeline.json`, `edited_transcript.json` nem `job_state.json`.
* `test_v44_concurrency_and_verify_safety.py`, `test_v15_recut_payload.py` e `test_phase4_nle_and_mcp.py` -> devem continuar 100% verdes.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-cut && uv sync --extra align && uv run ruff check src tests && uv run pytest -q`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff` e `0 failed` em 100% da suíte `vf-cut`.

## Fase 3: Criar `vf-captions` v1.0 — Pacote, Presets 16:9 / 9:16 e Motor Karaoke `.ass` [P0]

### TL;DR

Cria o pacote irmão `vf-captions/` (conectado ao `../vf-core` editável), seus contratos Pydantic, os 6 presets 16:9/9:16 com fontes nativas Windows, o chunker seletivo por faixas de tempo (`ranges`) e o escritor `.ass` no formato exato do Kdenlive 26.08.2 (`[Kdenlive Extradata]`) + `.srt`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-core/src/vf_core/contracts.py` | Alinhar campos exatos de `EditedTranscript`, `EditedSentence`, `EditedWord` |
| LER | `vf-core/pyproject.toml` | Espelhar configuração `hatchling`, `ruff` e `pytest` do workspace |
| CRIAR | `vf-captions/pyproject.toml` | Pacote `vf-captions` (`vf-core` editável `../vf-core`, `fastmcp>=2.12,<3`, `numpy>=1.26`, `pydantic>=2.8`; extra `asr = ["vf-core[asr]"]`; dev `pytest`, `ruff`) |
| CRIAR | `vf-captions/src/vf_captions/__init__.py` | Exportar `__version__ = "1.0.0"` |
| CRIAR | `vf-captions/src/vf_captions/models.py` | Schemas `ConfigDict(extra="forbid")`: `CaptionRange`, `CaptionWordTiming`, `CaptionChunk`, `CaptionPlan`, `CaptionGenerateResult` |
| CRIAR | `vf-captions/src/vf_captions/presets.py` | 6 presets (3 horizontal 16:9, 3 vertical 9:16 com safe zone `margin_v=420`), checagem de fontes instaladas no SO e `resolve_preset("auto", w, h)` |
| CRIAR | `vf-captions/src/vf_captions/chunker.py` | Filtro seletivo de `ranges` + agrupamento em `list[CaptionChunk]` com normalização monotônica |
| CRIAR | `vf-captions/src/vf_captions/ass_writer.py` | Escritor `.ass` nativo do Kdenlive 26.08.2 (`[Kdenlive Extradata]`, `active_word` e `karaoke_fill`) + `.srt` + `validate_ass_file()` |
| CRIAR | `vf-captions/tests/test_captions_phase1_ass.py` | Testes de modelos, presets, isolamento AST (`0` imports de `vf_cut`), seletividade de `ranges`, modos `active_word`/`karaoke_fill`, acentos PT-BR, escape ASS e fail-closed |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*` | Pacotes irmãos congelados nesta fase |

**Contratos e Invariantes:**

* **Isolamento AST:** `vf-captions/src/vf_captions/` importa apenas stdlib, `pydantic`, `numpy`, `fastmcp` e `vf_core` (`0` imports de `vf_cut`).
* **Scripts em `vf-captions/pyproject.toml`:** `vf-captions = "vf_captions.cli:main"` e `vf-captions-mcp = "vf_captions.mcp_server:main"` (criados na Fase 5).
* **`presets.py`** — 6 presets com cores ASS `&HAABBGGRR` validadas por regex `^&H[0-9A-Fa-f]{8}$` e fontes padrão presentes no Windows (`Arial` / `Segoe UI` / `Impact`):
* 16:9 (`1920x1080`, `alignment=2`, `margin_v=76`, `margin_l=140`, `margin_r=140`):
* `yt_clean`: `Arial`, `font_size=56`, `bold=False`, `uppercase=False`, primária `&H00FFFFFF`, ativa `&H0000D7FF`, `border_style=1`, `outline=2.5`, `shadow=1.0`, `max_words_per_line=6`, `max_lines=2`, `max_chars_per_line=42`.
* `yt_bold_karaoke`: `Arial`, `font_size=66`, `bold=True`, `uppercase=True`, primária `&H00FFFFFF`, ativa `&H0000E5FF`, `border_style=1`, `outline=3.5`, `shadow=1.5`, `max_words_per_line=4`, `max_lines=1`, `max_chars_per_line=26`.
* `yt_minimal_box`: `Segoe UI`, `font_size=52`, `bold=False`, `uppercase=False`, primária `&H00FFFFFF`, ativa `&H0000D7FF`, `back_ass_color=&H80000000`, `border_style=3`, `outline=6.0`, `shadow=0.0`, `max_words_per_line=6`, `max_lines=2`, `max_chars_per_line=42`.


* 9:16 (`1080x1920`, `alignment=2`, `margin_v=420`, `margin_l=90`, `margin_r=90`):
* `short_opus_yellow`: `Arial`, `font_size=84`, `bold=True`, `uppercase=True`, primária `&H00FFFFFF`, ativa `&H0000E5FF`, `border_style=1`, `outline=4.0`, `shadow=2.0`, `max_words_per_line=3`, `max_lines=2`, `max_chars_per_line=18`.
* `short_opus_green`: `Arial`, `font_size=84`, `bold=True`, `uppercase=True`, primária `&H00FFFFFF`, ativa `&H0055FF33`, `border_style=1`, `outline=4.0`, `shadow=2.0`, `max_words_per_line=3`, `max_lines=2`, `max_chars_per_line=18`.
* `short_clean_white`: `Segoe UI`, `font_size=72`, `bold=True`, `uppercase=False`, primária `&H00FFFFFF`, ativa `&H00F8BD38`, `border_style=1`, `outline=3.0`, `shadow=1.5`, `max_words_per_line=4`, `max_lines=2`, `max_chars_per_line=22`.


* `resolve_preset(preset_name: str, width: int, height: int) -> CaptionStylePreset`: `"auto"` -> `short_opus_yellow` se `height > width`, senão `yt_bold_karaoke`; desconhecido -> `ValueError("unknown_caption_preset")`.


* **`chunker.py::build_caption_chunks(...)`:** 
* `ranges == ()`: cobre `[0.0, transcript.edited_duration_sec]`.
* `ranges != ()`: rejeita sobreposição (`ValueError("overlapping_caption_ranges")`), ordena por `start_sec`, inclui **somente** palavras cujo ponto médio `(edited_start_sec + edited_end_sec) / 2` cai dentro de algum `[r.start_sec, r.end_sec]`, aplicando `r.preset` se informado.
* Fallback quando `sentence.words == []` e `sentence.text.strip()`: distribui `[edited_start_sec, edited_end_sec]` linearmente entre `text.split()` proporcional ao comprimento de caracteres.
* Garante `word.end_sec >= word.start_sec + 0.06` (clampado ao início da próxima palavra) e `chunk[i+1].start_sec >= chunk[i].end_sec` (zero sobreposição de `Dialogue`).


* **`ass_writer.py`** — cabeçalho compatível com Kdenlive 26.08.2:


* `[Script Info]`: `; Script generated by vf-captions 1.0.0`, `LayoutResX`, `LayoutResY`, `PlayResX`, `PlayResY`, `ScaledBorderAndShadow: yes`, `ScriptType: v4.00+`, `WrapStyle: 0`, `YCbCr Matrix: None`.
* `[Kdenlive Extradata]`: `MaxLayer: 0` e `DefaultStyles: <lista separada por vírgula dos estilos usados>`.
* `[V4+ Styles]`: 1 `Style:` por preset usado (formato de 23 colunas idêntico ao Kdenlive 26.08.2; `Bold` = `-1` ou `0`).
* `[Events]`:
* `highlight_mode == "active_word"` (padrão): para cada palavra `k` do chunk, emite 1 `Dialogue:` no slot `[slot_start_k, slot_end_k]` sem lacunas nem sobreposição, destacando palavra `k` com `{\c<active_ass_color>\fscx108\fscy108}` e as demais com `{\c<primary_ass_color>\fscx100\fscy100}` (`\N` entre linha 1 e 2).
* `highlight_mode == "karaoke_fill"`: 1 `Dialogue:` por chunk usando `{\kf<cs>}` por palavra com `SecondaryColour = primary_ass_color` e `PrimaryColour = active_ass_color`.


* `escape_ass_text()`: escapa `\`, `{`, `}` e quebras literais `\r`/`\n`.
* Fail-closed: `dialogue_count == 0` -> `ValueError("empty_ass_events")`.
* `write_captions_files()`: grava `.ass` e `.srt` atomicamente em UTF-8 sem BOM e executa `validate_ass_file(ass_path)`.





**Passos (ordem estrita):**

1. Ler `vf-core/src/vf_core/contracts.py` e `vf-core/pyproject.toml`.
2. Criar `vf-captions/pyproject.toml`, `vf-captions/src/vf_captions/__init__.py`, `models.py` e `presets.py`.
3. Criar `vf-captions/src/vf_captions/chunker.py` e `ass_writer.py`.
4. Criar `vf-captions/tests/test_captions_phase1_ass.py` validando: isolamento AST, os 6 presets + `"auto"`, `CaptionRange` invertido/sobreposto, seletividade por `ranges` (0 eventos fora das faixas), override de preset por range, cabeçalho `[Kdenlive Extradata]`, `active_word` sequencial sem sobreposição, `karaoke_fill`, acentos PT-BR (`"ação, público, já, órgão, é, à"`), escape de `{chaves}` e `empty_ass_events`.

**Edge Cases e Erros Previstos:**

* `CaptionRange(start_sec=5.0, end_sec=5.0)` ou `end_sec < start_sec` -> `ValidationError("range_invalid_bounds")`.
* `ranges` sem nenhuma palavra dentro -> `ValueError("empty_ass_events")`, sem gravar `.ass` vazio.
* Palavra com `start_sec == end_sec` -> duração mínima `0.06 s` (clampada à próxima palavra) e `>= 1 cs` no `\kf`.
* Timestamps `>= 3600 s` -> formatados como `1:01:01.25` (ASS) e `01:01:01,250` (SRT).

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-captions && uv sync --group dev && uv run ruff check src tests && uv run pytest tests/test_captions_phase1_ass.py -q`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff` e `0 failed`.

## Fase 4: Pipeline Kdenlive-First do `vf-captions` (Envelope `2b` Sem MP4 + `.mp4` Avulso + E2E Real `melt.exe`) [P0]

### TL;DR

Implementa `vf-captions/src/vf_captions/pipeline.py` conectando o motor `.ass` ao `vf_core.envelope` (modo `2b` lendo `job_state.json` + `base_timeline.json` sem gerar `.mp4`, e modo `.mp4` avulso `2C`) e comprova com `melt.exe` real em teste automatizado que o karaoke seletivo acende dinamicamente palavra a palavra dentro do range e altera 0 pixels fora do range.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-core/src/vf_core/envelope.py` | Usar `BaseTimeline`, `base_timeline_from_video`, `upsert_stage_manifest`, `compile_envelope_kdenlive` |
| LER | `vf-core/src/vf_core/transcript.py` | Usar `resolve_transcript` no modo `.mp4` avulso (`2C`) |
| LER | `vf-core/src/vf_core/melt.py` | Usar `render_kdenlive_mp4` no render opt-in e no teste E2E real |
| LER | `vf-captions/src/vf_captions/{models,presets,chunker,ass_writer}.py` | Integrar geração de `.ass`/`.srt` |
| CRIAR | `vf-captions/src/vf_captions/pipeline.py` | `generate_captions_project()` (Kdenlive-first, sem gerar MP4 por padrão) e `render_captions_kdenlive()` (opt-in explícito via `melt.exe`) |
| CRIAR | `vf-captions/tests/test_captions_phase2_kdenlive_e2e.py` | Testes E2E reais com FFmpeg + `melt.exe` em modo `2b` multi-corte (sem MP4 intermediário) e modo `9:16`, comprovando pixel-diff seletivo e troca de destaque karaoke entre palavra 1 e palavra 2 |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* `generate_captions_project(*, output_dir: Path, job_state_path: Path | None = None, video_path: Path | None = None, transcript_path: Path | None = None, preset: str = "auto", ranges: Sequence[CaptionRange | dict[str, Any]] = (), highlight_mode: Literal["active_word", "karaoke_fill"] = "active_word", max_words_per_line: int = 0, max_lines: int = 0, uppercase: bool | None = None, language: str = "pt", glossary: Sequence[str] = (), allow_fallback_asr: bool = True, project_name: str = "") -> CaptionGenerateResult`:
* **Exige entrada válida:** precisa de `job_state_path` OU `video_path` (se ambos ausentes -> `ValueError("missing_caption_input")`).
* **Modo Envelope `2b` (`job_state_path` informado):**
1. Carrega `JobState` via `read_json_model(job_state_path, JobState)`.
2. Carrega `EditedTranscript` de `transcript_path` (se informado) ou `job_state.edited_transcript_path` (fail-closed `FileNotFoundError("transcript_not_found")` se ausente).
3. Determina resolução/FPS do projeto a partir de `BaseTimeline` (`job_state.base_timeline_path`) se existir, senão de `EditedTranscript` (`width`, `height`, `fps_num`, `fps_den`). **Não** exige existência de `base_video` `.mp4` e **não** gera nenhum `.mp4`.
4. Define nome do projeto Kdenlive: `<project_name>.kdenlive` (padrão `<stem>_captions.kdenlive` em `output_dir`) e sidecar `<kdenlive_path>.ass` (`<stem>_captions.kdenlive.ass`) + `<stem>_captions.srt` + `assets/captions/captions_plan.json`.


5. Grava `manifests/captions.json` (`StageManifest(stage="captions", base_video=job_state.base_video or job_state.source_video, assets=[AssetEntry(asset_id="captions_ass", stage="captions", kind="subtitle", path=str(ass_path.resolve()), start_sec=first_start, end_sec=last_end, duration_sec=last_end-first_start, z_hint=40, ...)], kdenlive_path=str(kdenlive_path.resolve()), ...)`).
6. Atualiza `job_state_path` (ou `output_dir / job_state_path.name` se `output_dir != job_state_path.parent`) via `upsert_stage_manifest()`, preservando `cut` e quaisquer outros manifestos existentes.
7. Compila o `.kdenlive` cumulativo via `compile_envelope_kdenlive(updated_job_state_path, kdenlive_path)`.


* **Modo Standalone `.mp4` avulso (`job_state_path is None` e `video_path` informado):**
1. Resolve transcrição via `resolve_transcript(video_path, transcript_path=transcript_path, work_dir=output_dir / "work", language=language, glossary=glossary, allow_fallback_asr=allow_fallback_asr)`.
2. Cria `base_timeline.json` via `base_timeline_from_video(video_path)` e `job_state.json` inicial em `output_dir`, seguindo então exatamente os mesmos passos 4–7 acima (DRY — zero duplicação entre modo `2b` e modo `.mp4`).


* **Garantia `2b`:** `generate_captions_project()` **nunca** invoca `melt.exe` nem gera arquivo `.mp4`.


* `render_captions_kdenlive(kdenlive_path: Path, output_mp4_path: Path | None = None, *, mode: Literal["preview", "final"] = "final", use_nvenc: bool = True, auto_suffix_if_locked: bool = True) -> MeltRenderResult`:
* Renderização opt-in explícita delegando diretamente para `vf_core.melt.render_kdenlive_mp4()`.





**Passos (ordem estrita):**

1. Ler os módulos listados de `vf-core` e `vf-captions`.
2. Implementar `vf-captions/src/vf_captions/pipeline.py` (usando fluxo unificado DRY para ambos os modos).
3. Criar `vf-captions/tests/test_captions_phase2_kdenlive_e2e.py` com **FFmpeg + `melt.exe` reais (zero mocks de mídia)**:
* **Teste E2E `2b` multi-corte sem MP4 intermediário:** cria vídeo bruto `6.0 s` (`1280x720@30`, fundo azul + áudio senoide), cria `BaseTimeline` mantendo 2 cortes `[0.5–2.5 s]` e `[3.5–5.5 s]` (`4.0 s` editados, `base_video=""`), cria `edited_transcript.json` cobrindo `0.0–4.0 s` (`"Primeiro teste ação rápida agora"`) e `job_state.json` com `completed_stages=["cut"]`;
* Roda `generate_captions_project(..., ranges=[{"start_sec": 1.0, "end_sec": 3.0}], highlight_mode="active_word")`:
* Afirma que **zero** arquivos `.mp4` foram criados em `output_dir`;
* Afirma `validate_kdenlive_file(result.kdenlive_path)["ok"] is True`, `video_clips == 2`, `audio_clips == 2`, `subtitle_file == ass_path.resolve().as_posix()`;
* Afirma que `job_state.json` preservou `"cut"` e adicionou `"captions"`;


* Chama `render_captions_kdenlive()` (somente no teste via `melt.exe` real; pular subteste apenas se `find_melt() is None`) e comprova por extração de frames RGB + NumPy:
* Duração final `≈ 4.0 s` (`<= 0.20 s` de tolerância);
* Frame `t=0.4 s` e `t=3.6 s` (fora do range): `changed_ratio < 0.0005` vs render sem legenda;
* Frame `t=1.5 s` e `t=2.5 s` (dentro do range): `changed_ratio > 0.003` vs fundo base;
* Frame no meio da palavra 1 dentro do range difere do frame no meio da palavra 2 (`changed_ratio > 0.0005`), provando que o destaque karaoke `active_word` realmente muda de cor/escala no `melt.exe`.


* **Teste 9:16:** vídeo vertical `720x1280@30` (`3.0 s`) em modo standalone `.mp4` com `preset="auto"` -> seleciona `short_opus_yellow`, gera `.kdenlive` `720x1280` + `.ass` com `PlayResX: 1080 / PlayResY: 1920` e valida no `melt.exe`.



**Edge Cases e Erros Previstos:**

* Chamada sem `job_state_path` nem `video_path` -> `ValueError("missing_caption_input")`.
* `job_state.json` com `manifests={"broll": ...}` pré-existente -> preservado intacto em `job_state.json` e recompilado junto no `.kdenlive`.
* Caminho com espaços e acentos (`C:\...\vídeo ação\`) -> `av.filename` em POSIX sem corromper acentos e validado no `melt.exe`.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-captions && uv run ruff check src tests && uv run pytest tests/test_captions_phase1_ass.py tests/test_captions_phase2_kdenlive_e2e.py -q`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff` e `0 failed` (com render real via `melt.exe` passando no Windows).

## Fase 5: MCP, CLI, Instaladores Locais e `AGENTS.md` do `vf-captions` [P1]

### TL;DR

Expõe as 4 tools MCP do `vf-captions` (`captions_health`, `captions_presets`, `captions_generate`, `captions_render`), o CLI `vf-captions`, os instaladores Windows isolados (`instalar_vf_captions.bat` / `preparar_pasta_vf_captions.bat`) e o `AGENTS.md` enxuto, fechando com validação global dos 3 pacotes do workspace.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-captions/src/vf_captions/pipeline.py` | Conectar `generate_captions_project` e `render_captions_kdenlive` |
| LER | `vf-captions/src/vf_captions/presets.py` | Conectar `list_presets` e checagem de fontes do SO |
| LER | `vf-cut/src/vf_cut/setup_local.py` | Espelhar padrão exato de registro local no `opencode.json` (preservando outros MCPs e bloqueando global) |
| LER | `vf-cut/instalar_vf_cut.bat` | Espelhar padrão de instalador Windows UTF-8 |
| LER | `vf-cut/preparar_pasta_vf_cut.bat` | Espelhar padrão de preparador de pasta com strip de barras invertidas |
| CRIAR | `vf-captions/src/vf_captions/mcp_server.py` | Servidor FastMCP stdio (`vf-captions`) com 4 tools + `@tool_guard` estruturado |
| CRIAR | `vf-captions/src/vf_captions/cli.py` | CLI `vf-captions` (`health`, `presets`, `generate`, `render`) |
| CRIAR | `vf-captions/src/vf_captions/setup_local.py` | Registra `"vf-captions"` apenas em `<TARGET_DIR>/opencode.json` (preservando `"vf-cut"` e outros MCPs, `.bak`, `PYTHONUTF8=1`, bloqueando global) |
| CRIAR | `vf-captions/instalar_vf_captions.bat` | Instalador Windows 1-clique (`uv sync`, FFmpeg/ffprobe, `vf-captions health`) |
| CRIAR | `vf-captions/preparar_pasta_vf_captions.bat` | Registra `vf-captions` localmente na pasta de edição escolhida |
| CRIAR | `vf-captions/AGENTS.md` | Playbook enxuto (`<= 55` linhas) para o OpenCode (modo `2b` sem MP4 por padrão, ranges seletivos, 16:9/9:16) |
| CRIAR | `vf-captions/README.md` | Documentação curta de instalação, CLI e 4 tools MCP |
| CRIAR | `vf-captions/tests/test_captions_phase3_mcp_cli_setup.py` | Testes das 4 tools MCP, CLI subprocesso, `setup_local.py` isolado no Windows (`HOME` + `USERPROFILE`), `.bat` e contrato de `AGENTS.md` |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **4 Tools MCP em `vf-captions/src/vf_captions/mcp_server.py`:**
1. `captions_health(work_dir: str = "") -> dict[str, Any]`: retorna `ok`, `version`, `vf_core_version`, `ffmpeg`, `ffprobe`, `melt_path`, `melt_ok`, `nvenc`, `preset_fonts_status`, `asr_available`.
2. `captions_presets(orientation: Literal["all", "16:9", "9:16"] = "all") -> dict[str, Any]`: retorna lista detalhada dos presets.
3. `captions_generate(output_dir: str, job_state_path: str = "", video_path: str = "", transcript_path: str = "", preset: str = "auto", ranges: list[dict[str, Any]] | None = None, highlight_mode: Literal["active_word", "karaoke_fill"] = "active_word", max_words_per_line: int = 0, max_lines: int = 0, uppercase: bool | None = None, language: str = "pt", glossary: list[str] | None = None, allow_fallback_asr: bool = True, project_name: str = "") -> dict[str, Any]`: executa `generate_captions_project()` (zero `.mp4` gerado) e retorna `ok`, `kdenlive_path`, `ass_path`, `srt_path`, `manifest_path`, `job_state_path`, `preset_used`, `chunk_count`, `dialogue_count`, `transcript_origin`.
4. `captions_render(kdenlive_path: str, output_mp4_path: str = "", mode: Literal["preview", "final"] = "final", use_nvenc: bool = True, auto_suffix_if_locked: bool = True) -> dict[str, Any]`: export opt-in de `.mp4` via `render_captions_kdenlive()`.


* **`@tool_guard`:** mapeia erros para `{"ok": False, "error_code": ..., "message": ..., "fix_hint": ...}` cobrindo `missing_caption_input`, `unknown_caption_preset`, `overlapping_caption_ranges`, `empty_ass_events`, `transcript_not_found`, `asr_dependency_missing`, `invalid_transcript_schema`, `melt_not_found`, `output_file_locked`, `validation_error`, `media_error`.
* **`setup_local.py`:** lê `opencode.json` com `utf-8-sig`, gera `opencode.json.bak`, preserva integralmente `"vf-cut"` e quaisquer outros MCPs, grava UTF-8 sem BOM com `"PYTHONUTF8": "1"` e `"PYTHONIOENCODING": "utf-8"`, recusa `~/.config/opencode` e `%APPDATA%\opencode` com `SetupError("global_config_forbidden")`, e copia `VF_CAPTIONS_GUIDE.md` se `AGENTS.md` já existir (nunca sobrescreve `AGENTS.md` existente do `vf-cut`).

**Passos (ordem estrita):**

1. Ler os 5 arquivos listados em `LER`.
2. Implementar `vf-captions/src/vf_captions/mcp_server.py`, `cli.py` e `setup_local.py`.
3. Criar `vf-captions/instalar_vf_captions.bat`, `preparar_pasta_vf_captions.bat`, `AGENTS.md` (`<= 55` linhas citando apenas as 4 tools registradas) e `README.md`.
4. Criar `vf-captions/tests/test_captions_phase3_mcp_cli_setup.py` validando:
* Registro das 4 tools no FastMCP + execução real de `captions_health`, `captions_presets("9:16")`, `captions_generate` (confirmando 0 `.mp4` gerado e `.kdenlive` válido) e erro estruturado `unknown_caption_preset`;
* Subprocesso `uv run vf-captions health` retornando `"ok": true`;
* `setup_local.py` (isolando `HOME` e `USERPROFILE` via `monkeypatch`) preservando `opencode.json` com UTF-8 BOM + `"vf-cut"` existente + `AGENTS.md` existente (gravando `VF_CAPTIONS_GUIDE.md`) e recusando config global;
* Conteúdo obrigatório dos `.bat` e `AGENTS.md <= 55` linhas.


5. Executar a validação global nos 3 pacotes (`vf-core`, `vf-cut` e `vf-captions`).

**Edge Cases e Erros Previstos:**

* Pasta de edição já preparada com `preparar_pasta_vf_cut.bat` (já contém `opencode.json` com `"vf-cut"` e `AGENTS.md`) -> `preparar_pasta_vf_captions.bat` preserva `"vf-cut"`, adiciona `"vf-captions"` e grava guia separado `VF_CAPTIONS_GUIDE.md` sem sobrescrever `AGENTS.md`.
* `stderr` em console Windows `cp1252` com acentos PT-BR -> protegido com `errors="replace"`.
* `captions_generate` com `.mp4` sem `edited_transcript.json` e `allow_fallback_asr=False` -> retorna `{"ok": false, "error_code": "transcript_not_found", ...}`.

**Validação (PASS/FAIL):**

* **Comando:**
```bash
(cd vf-core && uv run ruff check src tests && uv run pytest -q) && (cd vf-cut && uv run ruff check src tests && uv run pytest -q) && (cd vf-captions && uv sync --group dev && uv run ruff check src tests && uv run pytest -q && uv run vf-captions health)

```


* **PASS:** Exit code `0`, `All checks passed!` no `ruff` e `0 failed` nos 3 pacotes (`vf-core`, `vf-cut`, `vf-captions`) + `vf-captions health` com `"ok": true`.
