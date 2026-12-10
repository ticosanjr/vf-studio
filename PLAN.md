## TL;DR

* **Objetivo:** Implementar no repositório `vf_studio` (baseado no `vf-cut` v4.4.1) a biblioteca isolada `src/vf_core` com compilador `.kdenlive` nativo v26.08.2 (MLT 7.43.0) + runner `melt.exe` NVENC + transcrição dual (`2C`) + `review.html`/`transcript_check.html`, conectar a ponte `edited_transcript.json` + `job_state.json` no `vf_cut` e atualizar `vf_cut.nle.write_kdenlive()` para o schema v1.1 aceito pelo Kdenlive 26.08.2.

* **Plano:** 4 fases em ordem sequencial (`Fase 1` -> `Fase 4`).
* **Critério global de pronto:** `uv sync --extra align && uv run ruff check src tests && uv run pytest -q && uv run vf-core health` com exit code `0`, `0 failed` em toda a suíte (`vf_cut` + `vf_core`) e render real validado via `melt.exe` NVENC.

## Protocolo de Execução (OpenCode | DeepSeek V4.1 Flash 1017)

* Execute 1 fase por sessão limpa, respeitando estritamente a ordem numérica (`Fase 1`, `Fase 2`, `Fase 3`, `Fase 4`).
* Leia SOMENTE os arquivos listados em `LER` e `EDITAR` da fase atual antes de editar.
* **Proibido:** tocar arquivos fora da lista; truncar código (`...`, `TODO`, `pass`, placeholders); silenciar exceções; desativar, pular ou enfraquecer testes/linters; adicionar dependências não listadas; implementar qualquer síntese procedural de áudio/SFX/música; mockar `ffmpeg`/`ffprobe`/`melt` nos testes de mídia; escrever o nome proibido de flag NVENC com underscore em qualquer arquivo sob `src/` (inclusive comentários/docstrings); tocar no `opencode.json` global (`~/.config/opencode/`); criar abstrações fora do especificado.
* **Qualidade obrigatória no escopo tocado:** funções curtas e coesas, *early returns*, DRY, tipagem estrita, remoção de código morto e imports não usados.
* **Circuit Breaker:** Execute a validação exata ao final da fase. Em falha, faça no máximo 2 tentativas de correção focada. Persistindo o erro, PARE imediatamente e retorne: arquivo, linha, causa provável e output bruto do erro.

## Fase 1: Módulo Isolado `src/vf_core` — Contratos Universais e Primitivas de Mídia [P0]

### TL;DR

Cria o pacote interno isolado `src/vf_core` dentro do repositório `vf_studio` com contratos Pydantic universais de passagem entre etapas (`EditedTranscript`, `StageManifest`, `JobState`, `ReviewItem`) e primitivas FFmpeg/NVENC/áudio/fontes/browser validadas com binários reais.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `pyproject.toml` | Conferir `packages`, `scripts`, `ruff` e restrições de testes existentes antes de editar |
| LER | `src/vf_cut/media.py` | Referência das flags FFmpeg/NVENC/loudnorm já validadas no Windows |
| LER | `src/vf_cut/models.py` | Alinhar `SAMPLE_RATE = 48000` e frações `fps_num`/`fps_den` |
| LER | `tests/test_phase1_asr_media.py` | Conferir `test_source_avoids_forbidden_ffmpeg_flags` aplicado a `src/**/*.py` |
| LER | `tests/test_v33_installers_and_cleanup.py` | Conferir invariantes de `pyproject.toml` que não podem quebrar |
| LER | `tests/test_v42_windows_ctc_and_editorial_fixes.py` | Conferir invariantes de `pyproject.toml` e versão |
| EDITAR | `pyproject.toml` | Incluir `"src/vf_core"` em `[tool.hatch.build.targets.wheel] packages`, `"vf_core"` em `[tool.ruff.lint.isort] known-first-party` e `vf-core = "vf_core.cli:main"` em `[project.scripts]` |
| CRIAR | `src/vf_core/__init__.py` | Exportar `__version__ = "1.0.0"` |
| CRIAR | `src/vf_core/contracts.py` | Schemas Pydantic estritos (`EditedWord`, `EditedSentence`, `EditedTranscript`, `AssetEntry`, `StageManifest`, `JobState`, `ReviewItem`) e I/O atômico UTF-8 |
| CRIAR | `src/vf_core/ffmpeg.py` | `MediaProbe`, `CoreMediaError`, `find_ffmpeg`, `find_ffprobe`, `probe_media`, `run_ffmpeg_safe`, `build_filter_complex_args`, `atomic_replace_with_lock_fallback` |
| CRIAR | `src/vf_core/nvenc.py` | `NvencProbe`, `probe_nvenc`, `nvenc_args` |
| CRIAR | `src/vf_core/audio.py` | `measure_loudness`, `normalize_loudness_2pass`, `read_wav_mono_float32` (zero síntese procedural) |
| CRIAR | `src/vf_core/fonts.py` | `prepare_isolated_fonts_dir` |
| CRIAR | `src/vf_core/browser.py` | `find_windows_browser` |
| CRIAR | `tests/test_core_phase1_media.py` | Testes reais de contratos, isolamento AST (`0` imports de `vf_cut`), FFmpeg/ffprobe, NVENC, loudnorm 2-pass, WAV 16/24-bit, fontes isoladas e browser |
| NÃO TOCAR | `src/vf_cut/*` | Nenhuma edição em `vf_cut` nesta fase |
| NÃO TOCAR | `AGENTS.md`, `README.md`, `*.bat` | Protegidos por testes contratuais do `vf_cut` |

**Contratos e Invariantes:**

* **Isolamento AST obrigatório:** Nenhum arquivo em `src/vf_core/` pode importar `vf_cut`.
* **`src/vf_core/contracts.py`** (todos com `model_config = ConfigDict(extra="forbid")`):
* `EditedWord`: `word: str`, `edited_start_sec: float = Field(ge=0.0)`, `edited_end_sec: float = Field(ge=0.0)`, `source_start_sec: float = Field(ge=0.0)`, `source_end_sec: float = Field(ge=0.0)`, `clip_id: str = ""`, `prob: float = Field(default=1.0, ge=0.0, le=1.0)` — `model_validator` exige `edited_end_sec >= edited_start_sec` e `source_end_sec >= source_start_sec`.
* `EditedSentence`: `id: int = Field(ge=0)`, `clip_id: str = ""`, `edited_start_sec: float = Field(ge=0.0)`, `edited_end_sec: float = Field(ge=0.0)`, `source_start_sec: float = Field(ge=0.0)`, `source_end_sec: float = Field(ge=0.0)`, `text: str`, `words: list[EditedWord] = Field(default_factory=list)` — exige `edited_end_sec >= edited_start_sec` e `source_end_sec >= source_start_sec`.
* `EditedTranscript`: `schema_version: Literal[1] = 1`, `origin: Literal["vf_cut", "fallback_asr"] = "vf_cut"`, `language: str = "pt"`, `source_video: str = Field(min_length=1)`, `edited_video: str = ""`, `fps_num: int = Field(gt=0)`, `fps_den: int = Field(gt=0)`, `width: int = Field(gt=0)`, `height: int = Field(gt=0)`, `edited_duration_sec: float = Field(ge=0.0)`, `sentences: list[EditedSentence] = Field(default_factory=list)`.
* `AssetEntry`: `asset_id: str = Field(pattern=r"^[a-zA-Z0-9_-]{1,64}$")`, `stage: Literal["captions", "broll", "motion", "audio", "shorts"]`, `kind: Literal["video", "image", "card", "audio", "music", "sfx", "subtitle"]`, `path: str = Field(min_length=1)`, `start_sec: float = Field(ge=0.0)`, `end_sec: float = Field(gt=0.0)`, `duration_sec: float = Field(gt=0.0)`, `z_hint: int = Field(default=10, ge=0, le=50)`, `has_alpha: bool = False`, `provider: str = "local"`, `license: str = "unknown"`, `source_url: str = ""`, `approved: bool = True`, `meta: dict[str, Any] = Field(default_factory=dict)` — exige `end_sec > start_sec`.
* `StageManifest`: `schema_version: Literal[1] = 1`, `stage: Literal["captions", "broll", "motion", "audio", "shorts"]`, `base_video: str = Field(min_length=1)`, `assets: list[AssetEntry] = Field(default_factory=list)`, `kdenlive_path: str = ""`, `preview_path: str = ""`, `created_at_utc: str = Field(min_length=1)`.
* `JobState`: `schema_version: Literal[1] = 1`, `job_id: str = Field(min_length=1)`, `project_dir: str = Field(min_length=1)`, `source_video: str = Field(min_length=1)`, `base_video: str = ""`, `edited_transcript_path: str = ""`, `kdenlive_path: str = ""`, `completed_stages: list[str] = Field(default_factory=list)`, `skipped_stages: list[str] = Field(default_factory=list)`, `manifests: dict[str, str] = Field(default_factory=dict)`.
* `ReviewItem`: `asset_id: str = Field(pattern=r"^[a-zA-Z0-9_-]{1,64}$")`, `kind: Literal["video", "image", "audio", "card"]`, `local_path: str = Field(min_length=1)`, `start_sec: float = Field(ge=0.0)`, `end_sec: float = Field(gt=0.0)`, `spoken_context: str = ""`, `title: str = ""`, `note: str = ""`, `license: str = ""`, `provider: str = ""`.
* `write_json_atomic(path: Path, payload: BaseModel | dict[str, Any]) -> Path`: grava em arquivo temporário `.tmp.<uuid>` no mesmo diretório em UTF-8 sem BOM e aplica `os.replace()`.
* `read_json_model(path: Path, model_cls: type[T]) -> T`: lê com `utf-8-sig` e valida com `model_cls.model_validate_json()`.


* **`src/vf_core/ffmpeg.py`:**
* `CoreMediaError(RuntimeError)` com atributos `code: str`, `command: str`, `stderr_tail: str`.
* `MediaProbe(BaseModel)`: `path`, `duration_sec`, `width`, `height`, `fps_num`, `fps_den`, `total_frames`, `has_video`, `has_audio`, `sample_rate`, `channels`, `bit_rate`, `audio_bit_rate`, `video_stream_index`, `audio_stream_index`, `video_codec`, `audio_codec`, `pix_fmt`, `file_size`.
* `run_ffmpeg_safe(argv, *, timeout=120.0, cancel_event=None, stage="ffmpeg") -> subprocess.CompletedProcess[str]`: injeta `-nostdin -hide_banner -nostats` em `ffmpeg` (`-hide_banner` em `ffprobe`), `stdin=subprocess.DEVNULL`, `encoding="utf-8"`, `errors="replace"`, `CREATE_NO_WINDOW | CREATE_NEW_PROCESS_GROUP` no Windows (`start_new_session=True` no POSIX), poll `0.25 s`, kill de árvore (`taskkill /PID <pid> /T /F` / `os.killpg`), preview do comando limitado a `500` chars em erros.
* `build_filter_complex_args(graph: str, work_dir: Path, name: str = "filter.txt") -> list[str]`: inline `["-filter_complex", graph]` para `<= 5000` chars; acima disso grava arquivo UTF-8 atômico e usa `-/filter_complex` (se suportado por `ffmpeg -h`, cacheado) ou `-filter_complex_script`.
* `atomic_replace_with_lock_fallback(tmp_path: Path, target_path: Path, *, auto_suffix_if_locked: bool = True) -> tuple[Path, str | None]`: em `PermissionError`, tenta `<stem>_2<suffix>`..`<stem>_99<suffix>` quando `True` ou levanta `CoreMediaError(code="output_file_locked")` quando `False`.


* **`src/vf_core/nvenc.py`:** `probe_nvenc()` cacheado (`lru_cache(maxsize=1)`), testa `h264_nvenc` com `-spatial-aq 1` (hífen) -> sem AQ -> `libx264`; `nvenc_args(probe, *, quality="final", preset="", cq=None) -> list[str]`.
* **`src/vf_core/audio.py`:** `measure_loudness(path) -> tuple[float, float]`, `normalize_loudness_2pass(source_path, output_path, *, target_lufs=-16.0, true_peak_dbtp=-1.5, sample_rate=48000) -> dict[str, float]` (passe corretivo linear se `abs(measured - target_lufs) > 0.6`, sempre escrevendo em `.tmp.<uuid>` antes de `os.replace`), `read_wav_mono_float32(path) -> tuple[np.ndarray, int]` suportando PCM 16/24/32-bit alinhado. Proibido qualquer gerador procedural de som.
* **`src/vf_core/fonts.py`:** `prepare_isolated_fonts_dir(work_dir, font_names=("arial.ttf", "segoeui.ttf", "DejaVuSans.ttf", "LiberationSans-Regular.ttf")) -> Path` copiando `1..3` TTFs reais para `work_dir / "fonts"`, falhando fail-closed com `CoreMediaError(code="font_not_found")` se `0` fontes forem encontradas.
* **`src/vf_core/browser.py`:** `find_windows_browser() -> Path | None` buscando `msedge.exe`/`chrome.exe` nas pastas padrão do Windows + `shutil.which` (`msedge`, `chrome`, `google-chrome`, `chromium`).

**Passos (ordem estrita):**

1. Ler os 6 arquivos listados em `LER` (verificar especialmente `test_source_avoids_forbidden_ffmpeg_flags` e `pyproject.toml`).
2. Editar `pyproject.toml` adicionando `"src/vf_core"` ao wheel, `"vf_core"` em `known-first-party` e `vf-core = "vf_core.cli:main"` em `[project.scripts]` (sem alterar `version`, `dependencies` ou `optional-dependencies`).
3. Criar `src/vf_core/__init__.py` e `src/vf_core/contracts.py`.
4. Criar `src/vf_core/ffmpeg.py`, `src/vf_core/nvenc.py`, `src/vf_core/audio.py`, `src/vf_core/fonts.py` e `src/vf_core/browser.py`.
5. Criar `tests/test_core_phase1_media.py` validando:
* Isolamento AST de `src/vf_core/` (`0` imports de `vf_cut`);
* Schemas de `contracts.py` (`extra="forbid"`, regex de `asset_id` bloqueando `../evil`, BOM em `read_json_model`, escrita atômica);
* MP4 real gerado com `run_ffmpeg_safe` + `probe_media` + `build_filter_complex_args` (inline e `> 5000` chars) + `atomic_replace_with_lock_fallback` com `PermissionError` simulado;
* `probe_nvenc()` e `nvenc_args()`;
* `normalize_loudness_2pass` em WAV real (`-26 LUFS` -> `-16.0 ± 0.8 LUFS`, `TP <= -1.5 dBTP`, inclusive com `source_path == output_path`) e `read_wav_mono_float32` em PCM 16-bit e 24-bit;
* `prepare_isolated_fonts_dir` copiando `1..3` TTFs e `find_windows_browser()` sem exceção.



**Edge Cases e Erros Previstos:**

* `AssetEntry(asset_id="../x", ...)` -> `ValidationError`.
* `normalize_loudness_2pass` com `source_path == output_path` -> destino temporário `.tmp.<uuid>` antes de `os.replace`, nunca passa mesmo caminho como input e output ao FFmpeg.
* Timeout em `run_ffmpeg_safe` -> mata árvore de processos e levanta `CoreMediaError(code="ffmpeg_timeout")`.
* Ausência de fontes TTF no diretório buscado -> `CoreMediaError(code="font_not_found")`.

**Validação (PASS/FAIL):**

* **Comando:** `uv sync --extra align && uv run ruff check src tests && uv run pytest tests/test_core_phase1_media.py tests/test_phase1_asr_media.py tests/test_v33_installers_and_cleanup.py tests/test_v42_windows_ctc_and_editorial_fixes.py -q`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff` e `0 failed`.

## Fase 2: Compilador `.kdenlive` v26.08.2 (MLT 7.43.0) e Runner `melt.exe` NVENC [P0]

### TL;DR

Implementa `src/vf_core/kdenlive.py` (gerador e validador determinístico do XML nativo do Kdenlive 26.08.2 / `docversion 1.1`) e `src/vf_core/melt.py` (localização e renderização automática em MP4 via `melt.exe` + NVENC), validados por teste real com vídeo, imagem animada, áudio e legenda `.ass`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `src/vf_core/ffmpeg.py` | Usar `probe_media`, `MediaProbe`, `CoreMediaError`, `atomic_replace_with_lock_fallback` |
| LER | `src/vf_core/nvenc.py` | Usar `probe_nvenc` para escolher `h264_nvenc` ou `libx264` no `melt.exe` |
| CRIAR | `src/vf_core/kdenlive.py` | Schemas de projeto Kdenlive 26.08.2, `frames_to_mlt_timecode`, `compute_kdenlive_file_hash`, `compile_kdenlive_project`, `validate_kdenlive_file` |
| CRIAR | `src/vf_core/melt.py` | `MeltRenderResult`, `find_melt`, `render_kdenlive_mp4` |
| CRIAR | `tests/test_core_phase2_kdenlive_and_melt.py` | Testes de aritmética de frames/timecode (60/30/25 fps), schema XML v1.1 (16:9 e 9:16), `.ass` com `[Kdenlive Extradata]`, validação fail-closed e render real via `melt.exe` com verificação `ffprobe` + pixel-diff |
| NÃO TOCAR | `src/vf_cut/*` | Nenhuma edição em `vf_cut` nesta fase |

**Contratos e Invariantes:**

* **Aritmética exata de tempo MLT (`kdenlive.py`)** baseada no schema real do Kdenlive 26.08.2 / MLT 7.43.0:


* `frames_to_mlt_timecode(frame: int, fps_num: int, fps_den: int) -> str`: converte `frame` para milissegundos `total_ms = int(round((frame * fps_den * 1000) / fps_num))` formatado como `HH:MM:SS.mmm`.
* **Regra inclusiva vs. exclusiva (zero erro off-by-1):**
* Em `<entry in="..." out="...">`, `<chain out="...">`, `<producer out="...">` e `<tractor out="...">`, `out` é **inclusivo**: `out_frame = max(in_frame, end_frame_exclusive - 1)`.
* Em `<blank length="...">`, `<property name="kdenlive:duration">`, e `<property name="length">` de imagens (`qimage`), o valor é **duração exclusiva** (`duration_frames`, sem subtrair `1`).
* `<property name="kdenlive:maxduration">` recebe `total_duration_frames` (inteiro).


* **Regra de keyframes de filtro (`qtblend`, `volume`, `fadein`, `fadeout`):** os timestamps nos atributos `in`/`out` e nas strings de keyframe (`rect`, `rotate_anchor`, `rotation`, `level`) são sempre expressos no **tempo da fonte do clipe** (`clip.source_in_frame + offset_frames`), nunca resetados para `0` em clipes cortados no meio da fonte (exceção: `brightness` `fade_from_black`/`fade_to_black` usa `alpha` relativo ao próprio filtro `00:00:00.000=...;<dur>=...`, igual ao comportamento real observado).




* **Hash de arquivo Kdenlive:** `compute_kdenlive_file_hash(path: Path) -> str`: se o arquivo existir e `size > 2_000_000`, `md5(first_1_000_000_bytes + last_1_000_000_bytes).hexdigest()`; se existir e `size <= 2_000_000`, `md5(full_bytes).hexdigest()`; se não existir (teste sintético), `md5(path.as_posix().encode("utf-8")).hexdigest()`.
* **Modelos de entrada em `kdenlive.py**` (`ConfigDict(extra="forbid")`):
* `KdenliveProfile`: `width: int`, `height: int`, `fps_num: int`, `fps_den: int`, `description: str = ""`, `profile_id: str = ""`, `colorspace: int = 709` — calcula automaticamente `display_aspect_num`/`display_aspect_den` reduzidos via `math.gcd(width, height)` (suporta 16:9 `1920x1080` e 9:16 `1080x1920`).
* `KdenliveAsset`: `asset_id: str`, `path: str`, `kind: Literal["video", "audio", "image"]`, `duration_frames: int = Field(gt=0)`, `width: int = 0`, `height: int = 0`, `fps_num: int = 0`, `fps_den: int = 1`, `sample_rate: int = 48000`, `channels: int = 2`, `video_index: int = 0`, `audio_index: int = 1`, `bit_rate: int = 0`, `file_size: int = 0`.
* `KdenliveTransformKeyframe`: `frame_offset: int = Field(ge=0)` (relativo ao início do clipe), `x: int`, `y: int`, `width: int = Field(gt=0)`, `height: int = Field(gt=0)`, `opacity: float = Field(default=1.0, ge=0.0, le=1.0)`, `rotation: float = 0.0`.
* `KdenliveVolumeKeyframe`: `frame_offset: int = Field(ge=0)`, `db: float`.
* `KdenliveClipItem`: `asset_id: str`, `timeline_in_frame: int = Field(ge=0)`, `source_in_frame: int = Field(ge=0)`, `duration_frames: int = Field(gt=0)`, `av_group_key: str = ""` (liga vídeo V e áudio A no JSON `AVSplit`), `fade_in_frames: int = Field(default=0, ge=0)`, `fade_out_frames: int = Field(default=0, ge=0)`, `video_fade_in_frames: int = Field(default=0, ge=0)`, `video_fade_out_frames: int = Field(default=0, ge=0)`, `transform_keyframes: list[KdenliveTransformKeyframe] = Field(default_factory=list)`, `volume_keyframes: list[KdenliveVolumeKeyframe] = Field(default_factory=list)`.
* `KdenliveTrackSpec`: `name: str`, `kind: Literal["audio", "video"]`, `clips: list[KdenliveClipItem] = Field(default_factory=list)`, `mute: bool = False`, `hide: bool = False`.
* `KdenliveProjectSpec`: `profile: KdenliveProfile`, `assets: list[KdenliveAsset]`, `tracks: list[KdenliveTrackSpec]` (mínimo 1 trilha de áudio e 1 trilha de vídeo), `subtitle_ass_path: str = ""`, `sequence_name: str = "Sequence 1"`.


* **Estrutura XML obrigatória gerada por `compile_kdenlive_project(spec: KdenliveProjectSpec, output_path: Path, *, use_relative_inside_root: bool = True) -> Path**`:


1. `<mlt LC_NUMERIC="en_US.UTF-8" producer="main_bin" root="<output_dir_posix>" version="7.43.0">` com `<?xml version='1.0' encoding='utf-8'?>`.
2. `<profile .../>` exato conforme `spec.profile`.
3. Um `<chain>` (ou `<producer mlt_service="qimage">` para imagem) **bin** para cada `KdenliveAsset`, com `kdenlive:id` inteiro único (`>= 4`), `kdenlive:control_uuid="{<uuid>}"`, `kdenlive:folderid="-1"`, `kdenlive:clip_type` (`0` vídeo/AV, `1` áudio, `2` imagem), `kdenlive:file_size`, `kdenlive:file_hash`.
4. `<producer id="producer0" ...>` (`black_track`, `length="2147483647"`, `eof="continue"`, `resource="black"`, `mlt_service="color"`, `kdenlive:playlistid="black_track"`, `mlt_image_format="rgba"`, `set.test_audio="0"`).
5. Para cada trilha (todas as trilhas `"audio"` primeiro, depois todas as trilhas `"video"`):
* Clones dedicados de `<chain>` por trilha (áudio: `set.test_audio="0"`, `set.test_image="1"`, `xml="was here"`; vídeo: `set.test_audio="1"`, `set.test_image="0"`, `xml="was here"`; imagens usam o `<producer qimage>` direto) mantendo o mesmo `kdenlive:id` e `kdenlive:control_uuid` do bin;
* Par de playlists (`playlistA` com `<blank>` + `<entry>` ordenados por `timeline_in_frame`, rejeitando sobreposição na mesma trilha com `ValueError("kdenlive_track_overlap")`; `playlistB` vazia); em trilhas de áudio, ambas as playlists trazem `<property name="kdenlive:audio_track">1</property>`;
* Sub-tractor `<tractor id="tractorN" in="00:00:00.000" out="<seq_out>">` envolvendo as duas playlists (`hide="video"` para áudio, `hide="audio"` para vídeo), mais os 3 filtros internos `volume`/`panner`/`audiolevel` (`internal_added="237"`, `disable="1"`) nas trilhas de áudio.


6. `Sequence Tractor` (`kdenlive:producer_type="17"`, `kdenlive:id="3"`, `kdenlive:folderid="2"`, `kdenlive:uuid="{<seq_uuid>}"`, `kdenlive:sequenceproperties.documentuuid="{<seq_uuid>}"`, `tracksCount`, `groups` JSON com pares `AVSplit` para todo `av_group_key` compartilhado entre vídeo e áudio, `guides="[]"`, `globalSubtitleStyles="[]"`):
* `<track producer="producer0"/>` seguido pelos sub-tractors de áudio e depois pelos sub-tractors de vídeo;
* Transições `mlt_service="mix"` (`a_track="0"`, `b_track=idx`, `internal_added="237"`, `always_active="1"`, `accepts_blanks="1"`, `sum="1"`) para cada trilha de áudio e `mlt_service="qtblend"` (`a_track="0"`, `b_track=idx`, `compositing="0"`, `distort="0"`, `rotate_center="0"`, `internal_added="237"`, `always_active="1"`) para cada trilha de vídeo;
* Filtros master `volume` + `panner` (`internal_added="237"`, `disable="1"`);
* Se `spec.subtitle_ass_path` não for vazio: validar que o arquivo existe e contém `[Events]` + pelo menos 1 linha `Dialogue:`, formatar `ass_posix = Path(spec.subtitle_ass_path).expanduser().resolve().as_posix()` (sem escape de barra invertida!), gravar em `kdenlive:sequenceproperties.subtitlesList` (`[{"file": ass_posix, "id": 0, "name": "Subtitles"}]`) **E** adicionar `<filter><property name="mlt_service">avfilter.subtitles</property><property name="av.alpha">1</property><property name="internal_added">237</property><property name="av.filename">{ass_posix}</property></filter>`.


7. `<playlist id="main_bin">` com `kdenlive:folder.-1.2="Sequences"`, `kdenlive:sequenceFolder="2"`, `kdenlive:docproperties.activetimeline="{<seq_uuid>}"`, `kdenlive:docproperties.opensequences="{<seq_uuid>}"`, `kdenlive:docproperties.uuid="{<seq_uuid>}"`, `kdenlive:docproperties.version="1.1"`, `kdenlive:docproperties.kdenliveversion="26.08.2"`, `kdenlive:docproperties.audioChannels="2"`, `kdenlive:docproperties.profile="<profile_id>"`, `xml_retain="1"` e `<entry>` para o `Sequence Tractor` e cada asset do bin.
8. `<tractor id="tractor_project" in="00:00:00.000" out="<seq_out>">` com `<property name="kdenlive:projectTractor">1</property>` e `<track in="00:00:00.000" out="<seq_out>" producer="<seq_tractor_id>"/>`.
9. Escrita atômica `.tmp.<uuid>` -> `validate_kdenlive_file()` -> `os.replace()`.


* **`validate_kdenlive_file(path: Path) -> dict[str, Any]`:** faz `ET.parse()`, exige `docproperties.version == "1.1"`, `kdenlive:projectTractor == "1"`, `kdenlive:producer_type == "17"`, `black_track`, correspondência de `activetimeline == sequence uuid`, presença de `avfilter.subtitles` quando `subtitlesList` não for vazia, e retorna `ok`, `version`, `audio_tracks`, `video_tracks`, `audio_clips`, `video_clips`, `subtitle_file`, `total_frames`.
* **`src/vf_core/melt.py`:**
* `find_melt() -> Path | None`: checa `os.environ.get("VF_MELT_PATH")` -> `shutil.which("melt")` / `shutil.which("melt-7")` -> `C:\Program Files\kdenlive\bin\melt*.exe` -> `%LOCALAPPDATA%\Programs\kdenlive\bin\melt*.exe`.
* `render_kdenlive_mp4(project_path: Path, output_path: Path, *, mode: Literal["preview", "final"] = "final", use_nvenc: bool = True, timeout: float = 900.0, auto_suffix_if_locked: bool = True) -> MeltRenderResult`:
* Valida `validate_kdenlive_file(project_path)["ok"] is True` e localiza `melt` (fail-closed `CoreMediaError(code="melt_not_found")` se ausente).
* Prepend `str(melt_path.parent)` em `env["PATH"]`, `cwd=str(project_path.parent)`, `stdin=subprocess.DEVNULL`, `CREATE_NO_WINDOW | CREATE_NEW_PROCESS_GROUP`, kill de árvore em timeout.
* Seleciona codec via `probe_nvenc()` quando `use_nvenc=True` (`vcodec=h264_nvenc`, `preset=p1`/`p4`, `cq=28`/`19`), fallback `vcodec=libx264`; grava em `.tmp.<uuid>.mp4` com `f=mp4`, `pix_fmt=yuv420p`, `acodec=aac`, `ab=128k` (preview) ou `192k` (final), `terminate_on_pause=1`.
* Valida o MP4 gerado com `probe_media()` (duração coerente `<= max(2/fps, 0.20s)` vs `total_frames / fps`) e move via `atomic_replace_with_lock_fallback()`.





**Passos (ordem estrita):**

1. Ler `src/vf_core/ffmpeg.py` e `src/vf_core/nvenc.py`.
2. Implementar `src/vf_core/kdenlive.py`.
3. Implementar `src/vf_core/melt.py`.
4. Criar `tests/test_core_phase2_kdenlive_and_melt.py` cobrindo:
* Testes unitários de `frames_to_mlt_timecode` (25, 30, 60 e 30000/1001 fps), regra inclusiva `out` vs exclusiva `length`, `compute_kdenlive_file_hash` e rejeição de sobreposição na mesma trilha (`kdenlive_track_overlap`);
* Geração e validação XML v1.1 para 16:9 (`1920x1080@60`) e 9:16 (`1080x1920@30`), verificando `docversion=1.1`, `producer_type=17`, `projectTractor=1`, `AVSplit` groups, keyframes `qtblend` em tempo de fonte (`source_in + offset`), fades de áudio/vídeo e dupla ligação de `.ass` (`subtitlesList` + `avfilter.subtitles`);
* Teste real com FFmpeg + Pillow + `melt.exe`: gera MP4 base (`4.0 s`, `1280x720@30`, fundo azul + áudio senoide) + imagem PNG vermelha (`1.0 s`) + `.ass` com `[Kdenlive Extradata]` e texto PT-BR (`"Teste ação rápida"`), compila `e2e.kdenlive`, roda `render_kdenlive_mp4()` via `melt.exe` real (se `find_melt()` retornar `None`, pular apenas este subteste com mensagem explícita; no Windows com Kdenlive instalado ele DEVE rodar), e comprova por `probe_media()` + extração real de frame com FFmpeg que (a) duração bate `<= 0.20 s`, (b) pixels vermelhos da imagem aparecem no tempo esperado, (c) frame com legenda difere do frame base (`changed_ratio > 0.002`).



**Edge Cases e Erros Previstos:**

* Dois clipes sobrepostos na mesma trilha (`clip[i+1].timeline_in_frame < clip[i].timeline_in_frame + clip[i].duration_frames`) -> `ValueError("kdenlive_track_overlap")`.
* `subtitle_ass_path` apontando para arquivo inexistente ou sem linhas `Dialogue:` -> `ValueError("invalid_subtitle_ass")`.
* `melt.exe` não instalado -> `find_melt()` retorna `None` e `render_kdenlive_mp4()` levanta `CoreMediaError(code="melt_not_found")`.
* Asset em drive Windows diferente do `.kdenlive` (`C:\` vs `D:\`, onde `os.path.relpath` levanta `ValueError`) -> manter caminho POSIX absoluto sem falhar.
* Clipe cortado em `source_in_frame = 1800` (30 s) com animação `qtblend` de `0..60` frames -> keyframes gravados em `00:00:30.000=...;00:00:31.000=...` (tempo da fonte, nunca `00:00:00.000`).

**Validação (PASS/FAIL):**

* **Comando:** `uv run ruff check src tests && uv run pytest tests/test_core_phase2_kdenlive_and_melt.py -q`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff` e `0 failed` (com teste real do `melt.exe` passando no Windows).

## Fase 3: `src/vf_core` — Transcrição Dual (`2C`), `review.html`, `transcript_check.html` e CLI `vf-core` [P0]

### TL;DR

Completa `src/vf_core` com `resolve_transcript()` (lê `edited_transcript.json` ou transcreve `.mp4` avulso sob demanda), `build_review_html()`, `build_transcript_check_html()` e o CLI `vf-core` (`health`, `check-transcript`, `render-kdenlive`).

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `src/vf_core/contracts.py` | Usar `EditedTranscript`, `EditedSentence`, `EditedWord`, `ReviewItem`, `write_json_atomic`, `read_json_model` |
| LER | `src/vf_core/ffmpeg.py` | Usar `run_ffmpeg_safe`, `probe_media`, `CoreMediaError` |
| LER | `src/vf_core/nvenc.py` | Usar `probe_nvenc` no `vf-core health` |
| LER | `src/vf_core/fonts.py` | Usar `prepare_isolated_fonts_dir` no `vf-core health` |
| LER | `src/vf_core/browser.py` | Usar `find_windows_browser` no `vf-core health` |
| LER | `src/vf_core/melt.py` | Usar `find_melt` e `render_kdenlive_mp4` no `vf-core` CLI |
| CRIAR | `src/vf_core/transcript.py` | `discover_transcript_path` e `resolve_transcript` (entrada dual `2C`, import lazy de `faster_whisper`) |
| CRIAR | `src/vf_core/review.py` | `build_review_html` (curadoria estática de assets) e `build_transcript_check_html` (player clicável para validar sincronia de `edited_transcript.json`) |
| CRIAR | `src/vf_core/cli.py` | CLI `vf-core` (`health`, `check-transcript`, `render-kdenlive`) |
| EDITAR | `src/vf_core/__init__.py` | Reexportar API pública estável (`resolve_transcript`, `build_review_html`, `build_transcript_check_html`, `compile_kdenlive_project`, `validate_kdenlive_file`, `render_kdenlive_mp4`) |
| CRIAR | `tests/test_core_phase3_transcript_review_cli.py` | Testes de descoberta/fallback ASR, `review.html`, `transcript_check.html` e subcomandos CLI reais |
| NÃO TOCAR | `src/vf_cut/*` | Nenhuma edição em `vf_cut` nesta fase |

**Contratos e Invariantes:**

* `discover_transcript_path(video_path: Path, explicit_path: Path | None = None) -> Path | None`:
* Se `explicit_path` foi passado e existe -> retorna `explicit_path.resolve()`; se não existe -> levanta `FileNotFoundError("transcript_not_found")`.
* Sem `explicit_path`, testa em ordem exata:
1. `video_path.with_name(f"{video_path.stem}_edited_transcript.json")`
2. `video_path.with_name("edited_transcript.json")`
3. `video_path.parent / "work" / "edited_transcript.json"`




* `resolve_transcript(video_path: Path, *, transcript_path: Path | None = None, work_dir: Path | None = None, language: str = "pt", model_size: str = "large-v3", glossary: Sequence[str] = (), allow_fallback_asr: bool = True, model_factory: Callable[..., Any] | None = None) -> tuple[EditedTranscript, Path]`:
* Valida `video_path.is_file()` (`FileNotFoundError("video_not_found")`).
* Se `discover_transcript_path()` encontrar arquivo -> valida com `read_json_model(..., EditedTranscript)` (em erro de schema levanta `ValueError("invalid_transcript_schema")`) e retorna sem acionar Whisper.
* Se ausente e `allow_fallback_asr=False` -> `FileNotFoundError("transcript_not_found")`.
* Se ausente e `allow_fallback_asr=True` -> verifica `probe_media(video_path).has_audio` (senão `CoreMediaError(code="no_audio_stream")`), extrai WAV 16 kHz mono temporário, usa `model_factory` ou importa `faster_whisper.WhisperModel` sob demanda (em `ImportError`, levanta `RuntimeError("asr_dependency_missing")`), grava atomicamente `<dest>/<stem>_edited_transcript.json` (`origin="fallback_asr"`) com timestamps monotônicos em `[0.0, duration_sec]`, e limpa o WAV temporário em `finally`.


* `build_review_html(project_dir, items, *, output_name="review.html", title="VF Studio — Revisão de Assets") -> Path`:
* Valida `100%` dos `local_path` existentes em disco (senão `FileNotFoundError(f"asset_missing: {path}")`).
* HTML5 UTF-8 estático autocontido (zero CDN/URL externa, `html.escape` + escape de `</` em JSON inline, paths relativos com fallback `as_uri()` entre drives diferentes no Windows), players inline `<video controls muted>`, `<audio controls>`, `<img>`, badge `[MM:SS–MM:SS]`, botões `Aprovar`/`Rejeitar` e botão **Copiar Decisões (JSON)** com fallback `<textarea>` para `file://`.


* `build_transcript_check_html(video_path: Path, transcript_path: Path, output_html: Path) -> Path`:
* HTML5 UTF-8 estático com `<video id="player" controls>` + sentenças e palavras clicáveis (`player.currentTime = edited_start_sec; player.play()`) e destaque ao vivo no evento `timeupdate`.


* `src/vf_core/cli.py`:
* `vf-core health [--work-dir DIR]`: imprime JSON com `ok`, `version`, `ffmpeg`, `ffprobe`, `nvenc`, `melt_path`, `melt_ok`, `fonts_ok`, `browser_path`, `asr_available`.
* `vf-core check-transcript <video> [--transcript PATH] [--out PATH] [--fallback-asr]`: gera `transcript_check.html` e imprime JSON com `ok`, `html_path`, `sentence_count`, `word_count`, `edited_duration_sec`.
* `vf-core render-kdenlive <project.kdenlive> <output.mp4> [--mode preview|final] [--cpu]`: executa `render_kdenlive_mp4()` e imprime JSON do resultado.



**Passos (ordem estrita):**

1. Ler os 6 módulos listados de `src/vf_core/`.
2. Implementar `src/vf_core/transcript.py` e `src/vf_core/review.py`.
3. Implementar `src/vf_core/cli.py` e atualizar `src/vf_core/__init__.py`.
4. Criar `tests/test_core_phase3_transcript_review_cli.py` validando:
* Precedência de `discover_transcript_path`, falha `invalid_transcript_schema`, falha `transcript_not_found`, falha `asr_dependency_missing`, falha `no_audio_stream` e fluxo completo de fallback com `model_factory` fake em MP4 real;
* `build_review_html` (escape XSS `<script>`, ausência de CDN `http://`/`https://`, `asset_missing`) e `build_transcript_check_html`;
* Subprocessos reais `uv run vf-core health` e `uv run vf-core check-transcript`.



**Edge Cases e Erros Previstos:**

* Texto da fala contendo `</script>` -> escapado como `<\/script>` no bloco JSON e via `html.escape()` no DOM.
* Drives Windows distintos entre `video_path` e `output_html` -> fallback para `video_path.resolve().as_uri()`.
* `vf-core check-transcript` em vídeo sem `edited_transcript.json` e sem `--fallback-asr` -> exit code `!= 0` com JSON `{"ok": false, "error_code": "transcript_not_found"}`.

**Validação (PASS/FAIL):**

* **Comando:** `uv run ruff check src tests && uv run pytest tests/test_core_phase1_media.py tests/test_core_phase2_kdenlive_and_melt.py tests/test_core_phase3_transcript_review_cli.py -q && uv run vf-core health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` em toda a suíte `vf_core` e `vf-core health` retornando `"ok": true`.

## Fase 4: Ponte `edited_transcript.json` + `job_state.json` e Upgrade Kdenlive 26.08.2 no `vf_cut` [P0]

### TL;DR

Integra o `vf_cut` ao `vf_core`: adiciona emissão atômica de `edited_transcript.json` e `job_state.json` em `planner_reports.py`/`mcp_server.py`, atualiza `nle.write_kdenlive()` + `validate_nle_file()` para gerar XML Kdenlive 26.08.2 (`docversion 1.1`) abrível sem erro e renderizável via `melt.exe`, mantendo `0 failed` em toda a suíte do repositório.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `src/vf_core/contracts.py` | Usar `EditedWord`, `EditedSentence`, `EditedTranscript`, `JobState`, `write_json_atomic` |
| LER | `src/vf_core/kdenlive.py` | Usar `KdenliveProjectSpec`, `compile_kdenlive_project`, `validate_kdenlive_file` |
| LER | `src/vf_cut/models.py` | Conferir campos exatos de `MediaInfo`, `AtomicClip`, `Word`, `CutSegment`, `CutPlan` |
| LER | `src/vf_cut/planner_reports.py` | Local de `_write_outputs` e `PlanBuild` (proibido importar `vf_cut.planner`) |
| LER | `src/vf_cut/planner.py` | Local exato da chamada a `_write_outputs` em `build_cut_plan` (manter `<= 650` linhas) |
| LER | `src/vf_cut/nle.py` | Local exato de `write_kdenlive` e `_validate_kdenlive` |
| LER | `src/vf_cut/mcp_server.py` | Retornos de `_plan_impl` e escrita de artefatos em `_export_impl` |
| LER | `tests/test_phase4_nle_and_mcp.py` | Conferir asserções exatas sobre Kdenlive em `test_nle_writers_emit_expected_clips_and_offsets` e `test_nle_hard_cut_has_no_audio_offset` |
| LER | `tests/test_v43_refactor_and_polish.py` | Conferir guardas de tamanho de `planner.py` e imports circulares |
| LER | `tests/test_v44_concurrency_and_verify_safety.py` | Conferir teste de exports concorrentes no mesmo `output_dir` |
| EDITAR | `src/vf_cut/planner_reports.py` | Adicionar `build_edited_transcript()`, `write_edited_transcript()` e gravação em `_write_outputs(..., language="pt")` |
| EDITAR | `src/vf_cut/planner.py` | Repassar `language=verify_language` para `_write_outputs` (máximo 3 linhas alteradas) |
| EDITAR | `src/vf_cut/nle.py` | Atualizar `write_kdenlive()` para compilar XML Kdenlive 26.08.2 via `vf_core.kdenlive` (preservando offsets J/L-cut e fades) e atualizar `_validate_kdenlive()` para validar o schema v1.1 |
| EDITAR | `src/vf_cut/mcp_server.py` | Retornar `edited_transcript_path` em `_plan_impl`; em `_export_impl`, atualizar `edited_video` e gravar `<stem>_edited_transcript.json` + `<stem>_job_state.json` (sem corrida em exports concorrentes) |
| EDITAR | `tests/test_phase4_nle_and_mcp.py` | Atualizar asserções XML de Kdenlive para o schema v1.1 (`docversion 1.1`, sub-tractors A1/V1, contagem de `<entry>` e detecção de J/L-cut) sem enfraquecer validações |
| CRIAR | `tests/test_v44_bridge_and_kdenlive26.py` | Testes do mapeamento 48 kHz -> `EditedTranscript`, exports concorrentes, Kdenlive 26.08.2 real renderizado no `melt.exe` e geração de `transcript_check.html` |
| NÃO TOCAR | `src/vf_cut/{asr,aligner,clips,acoustic,verify,render,recut,planner_trims,planner_gates,planner_build,setup_local}.py` | Motor de decupagem, render e Recut preservados intactos |
| NÃO TOCAR | `AGENTS.md`, `README.md`, `instalar_vf_cut.bat`, `preparar_pasta_vf_cut.bat` | Protegidos por testes contratuais existentes |

**Contratos e Invariantes:**

* **Mapeamento 48 kHz -> `EditedTranscript` em `planner_reports.py::build_edited_transcript(plan, clips, *, language="pt", edited_video="") -> EditedTranscript`:**
* Percorre `plan.segments` em ordem de `timeline_in_frame`; usa `[segment.audio_source_in_sample, segment.audio_source_out_sample]` e `offset = segment.audio_timeline_in_sample - segment.audio_source_in_sample` (mantendo sincronia exata com a voz inclusive em `j_cut`/`l_cut`).
* Filtra apenas `AtomicClip` com `kind == "speech"` e `clip_id not in set(plan.dropped_clip_ids)` que intersectam o segmento; para cada `word` cuja interseção tenha duração `> 0`, clampada em `[0.0, plan.edited_duration_sec]` com monotonicidade estrita (`edit_start >= last_end`).
* Clipes divididos em 2 segmentos (por `excise_ranges` ou `discard_ranges`) geram 2 `EditedSentence`s distintas contendo apenas as palavras sobreviventes de cada lado.
* `dry_run=True` continua sem gravar `edited_transcript.json`.
* Proibido importar `vf_cut.planner` em `planner_reports.py`.


* **Upgrade `write_kdenlive(plan: CutPlan, output_path: str | Path) -> Path` em `src/vf_cut/nle.py`:**
* Constrói `KdenliveProjectSpec` com:
* `profile`: `width=plan.media.width`, `height=plan.media.height`, `fps_num=plan.media.fps_num`, `fps_den=plan.media.fps_den` (nunca hardcode 25 fps);
* `assets`: 1 `KdenliveAsset(asset_id="source", path=str(Path(plan.source_path).expanduser().resolve()), kind="video", duration_frames=max(1, plan.media.total_frames), width=plan.media.width, height=plan.media.height, fps_num=plan.media.fps_num, fps_den=plan.media.fps_den, sample_rate=plan.media.sample_rate, channels=plan.media.channels or 2, video_index=plan.media.video_stream_index, audio_index=plan.media.audio_stream_index, bit_rate=plan.media.bit_rate)`;
* `tracks`:
* Trilha `A1` (`kind="audio"`): 1 `KdenliveClipItem` por `CutSegment` usando `_samples_to_frames(segment.audio_timeline_in_sample, plan)`, `_samples_to_frames(segment.audio_source_in_sample, plan)`, duração `max(1, _samples_to_frames(segment.audio_source_out_sample, plan) - _samples_to_frames(segment.audio_source_in_sample, plan))`, `fade_in_frames` / `fade_out_frames` convertidos de `segment.fade_in_samples`/`fade_out_samples` (quando `> 0`), e `av_group_key=segment.clip_id`;
* Trilha `V1` (`kind="video"`): 1 `KdenliveClipItem` por `CutSegment` usando `segment.timeline_in_frame`, `segment.source_in_frame`, `duration_frames = segment.source_out_frame - segment.source_in_frame` e `av_group_key=segment.clip_id`;


* Chama `compile_kdenlive_project(spec, Path(output_path), use_relative_inside_root=False)`.


* **`_validate_kdenlive()` em `src/vf_cut/nle.py`:** valida via `vf_core.kdenlive.validate_kdenlive_file(file_path)`, exige `video_clips == len(plan.segments)` e `audio_clips == len(plan.segments)`, e calcula `audio_offset_detected` comparando `in`/`out` dos `<entry>` da trilha de áudio A1 contra os da trilha de vídeo V1 (com tolerância `1` frame quando `expect_audio_offset` é `None`/`False`, e `> 0` quando `True`, preservando o contrato existente de `NleValidation`).


* **Escrita segura em `mcp_server.py::_export_impl`:**
* Prefere `"final"`, senão `"preview"` como `primary_mp4` quando `dry_run=False`; registra também `kdenlive_path` se o alvo `"kdenlive"` teve sucesso.
* Quando `(work / "edited_transcript.json").is_file()`:
* Se houver `primary_mp4`: atualiza `edited_video = str(primary_mp4.resolve())` atomicamente em `work / "edited_transcript.json"`, grava `output / f"{primary_mp4.stem}_edited_transcript.json"` e `output / f"{primary_mp4.stem}_job_state.json"` + `work / "job_state.json"` (`JobState` com `completed_stages=["cut"]`, `base_video`, `edited_transcript_path`, `kdenlive_path`);
* Retorna `"edited_transcript_path"` e `"job_state_path"` no dicionário de resposta de `_export_impl` preservando 100% das chaves existentes.





**Passos (ordem estrita):**

1. Ler os 10 arquivos listados em `LER`.
2. Editar `src/vf_cut/planner_reports.py` e `src/vf_cut/planner.py` (confirmando `len(planner.py) <= 650` linhas).
3. Editar `src/vf_cut/nle.py` delegando Kdenlive para `vf_core.kdenlive`.
4. Editar `src/vf_cut/mcp_server.py` para retornar `edited_transcript_path` no `_plan_impl` e emitir `<stem>_edited_transcript.json` + `<stem>_job_state.json` no `_export_impl`.
5. Atualizar `tests/test_phase4_nle_and_mcp.py` para o XML Kdenlive v1.1.
6. Criar `tests/test_v44_bridge_and_kdenlive26.py` validando:
* Mapeamento 48 kHz -> `EditedTranscript` (clipe descartado ausente, clipe excisado dividido em 2 sentenças, monotonicidade, `dry_run=True` intacto);
* `write_kdenlive()` em plano real (`hard` e `j_cut`) validando `docversion == "1.1"`, `projectTractor == "1"`, `producer_type == "17"`, FPS exato `60/1`, `AVSplit` groups, e renderização real via `vf_core.melt.render_kdenlive_mp4()` confirmando duração via `ffprobe`;
* Dois `cut_export` concorrentes no mesmo `output_dir` gravando `<stem>_edited_transcript.json` e `<stem>_job_state.json` distintos sem colisão, descobertos automaticamente por `vf_core.transcript.resolve_transcript(mp4, allow_fallback_asr=False)`;
* Geração real de `transcript_check.html` via `vf_core.review.build_transcript_check_html()`.



**Edge Cases e Erros Previstos:**

* `cut_export` apenas com `targets=["recut", "kdenlive"]` (sem MP4) -> não falha por falta de `primary_mp4`; grava `job_state.json` em `work` com `kdenlive_path` preenchido e `base_video=""`.
* `CutPlan` em `j_cut`/`l_cut` onde `audio_timeline_in_sample` de dois segmentos adjacentes compartilha fronteira deslocada -> ajuste para evitar sobreposição de arredondamento de 1 frame na playlist de áudio A1 (`next_in = max(next_in, prev_end)`).
* `cut_plan.json` legado em `work` sem `edited_transcript.json` -> `_export_impl` mantém funcionamento normal sem levantar exceção.
* `test_v15_recut_payload.py`, `test_v43_refactor_and_polish.py` e `test_v44_concurrency_and_verify_safety.py` -> devem passar 100% sem modificações.

**Validação (PASS/FAIL):**

* **Comando:** `uv sync --extra align && uv run ruff check src tests && uv run pytest -q && uv run vf-core health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` em 100% da suíte (`vf_cut` + `vf_core`) e `vf-core health` com `"ok": true` e `"melt_ok": true`.
