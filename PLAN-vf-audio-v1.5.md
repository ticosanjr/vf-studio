## TL;DR

* **Objetivo:** Evoluir `vf-core` com ganho de trilha/clipe e roteamento `A1`/`A2`/`A3` no `envelope.py`, construir o pacote irmão **`vf-audio` v1.0.0** (busca free Freesound/Jamendo -> fallback keyless Openverse/Wikimedia -> pasta local curada, zero síntese procedural, medição `-16 LUFS` da fala em modo `2b`, ducking determinístico na música A2, SFX sincronizados na A3, `review.html` e `.kdenlive` cumulativo sem MP4 automático) e integrar tudo no instalador unificado `vf-studio` v1.5.0 junto com a **receita ativável de teste completo (`/teste-completo`)** cobrindo todos os MCPs instalados sobre o vídeo da pasta raiz.
* **Plano:** 6 fases em ordem sequencial (`Fase 1` -> `Fase 6`).
* **Critério global de pronto:** `ruff check src tests` e `pytest -q` com exit code `0` e `0 failed` nos 5 pacotes/alvos (`vf-core`, `vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`), `vf-audio health` retornando `"ok": true`, teste real de ganho/ducking validado via `melt.exe` + `measure_loudness()` e receita `/teste-completo` instalada e validada pelo `test_studio_setup.py`.

## Protocolo de Execução (OpenCode | DeepSeek V4.1 Flash 1017)

* Execute 1 fase por sessão limpa, respeitando estritamente a ordem numérica (`Fase 1` -> `Fase 6`).
* Leia SOMENTE os arquivos listados em `LER` e `EDITAR` da fase atual antes de editar.
* **Proibido:** tocar arquivos fora da lista; truncar código (`...`, `TODO`, `pass`, placeholders); silenciar exceções; desativar, pular ou enfraquecer testes/linters; adicionar dependências não listadas; implementar qualquer síntese procedural de áudio/SFX/música; inventar endpoints inexistentes (ex.: Pixabay Audio); mockar `ffmpeg`/`ffprobe`/`melt` nos testes de mídia (rede HTTP em testes unitários usa `httpx.MockTransport`); gerar `.mp4` automaticamente em `audio_apply`; escrever flag NVENC proibida com underscore sob `src/`; tocar no `opencode.json` global (`~/.config/opencode/` ou `%APPDATA%\opencode`); criar abstrações fora do especificado.
* **Qualidade obrigatória no escopo tocado:** funções curtas e coesas, *early returns*, DRY, tipagem estrita, remoção de código morto e imports não usados.
* **Circuit Breaker:** Execute a validação exata ao final da fase. Em falha, faça no máximo 2 tentativas de correção focada. Persistindo o erro, PARE imediatamente e retorne: arquivo, linha, causa provável e output bruto do erro.

## Fase 1: `vf-core` — Ganho de Trilha/Clipe (`kdenlive.py`), `StageManifest.meta` e Roteamento `A1`/`A2`/`A3` (`envelope.py`) [P0]

### TL;DR

Adiciona `gain_db` em `KdenliveTrackSpec`/`KdenliveClipItem`, adiciona `meta` opcional em `StageManifest` e evolui `envelope.py` para aplicar ganho na trilha de diálogo `A1` e separar `music` (`A2`) de `sfx` (`A3`), provando a atenuação real em dB via `melt.exe` + `measure_loudness()`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-core/src/vf_core/contracts.py` | Conferir definição atual de `StageManifest` e `AssetEntry` |
| LER | `vf-core/src/vf_core/kdenlive.py` | Conferir sintaxe exata atual de filtros `volume`, `KdenliveTrackSpec` e `KdenliveClipItem` |
| LER | `vf-core/src/vf_core/envelope.py` | Conferir alocação atual de trilhas de áudio e `asset_duration_frames` |
| LER | `vf-core/src/vf_core/audio.py` | Usar `measure_loudness` no teste real de ganho via `melt.exe` |
| LER | `vf-core/tests/test_core_phase2_kdenlive_and_melt.py` | Conferir fixtures reais de `melt.exe` |
| LER | `vf-core/tests/test_core_phase4_envelope.py` | Conferir testes existentes de `envelope.py` |
| EDITAR | `vf-core/src/vf_core/contracts.py` | Adicionar `meta: dict[str, Any] = Field(default_factory=dict)` em `StageManifest` |
| EDITAR | `vf-core/src/vf_core/kdenlive.py` | Adicionar `gain_db: float = Field(default=0.0, ge=-60.0, le=24.0)` em `KdenliveTrackSpec` e `KdenliveClipItem`, emitindo filtro `volume` MLT ativo na trilha e no clipe |
| EDITAR | `vf-core/src/vf_core/envelope.py` | Aplicar `manifest.meta.get("dialogue_gain_db")` na trilha `A1`, separar `kind=="music"` (`A2`) de `kind=="sfx"` (`A3`) e propagar `gain_db` + `asset_duration_frames` + `fade_in_frames`/`fade_out_frames`/`volume_keyframes` |
| EDITAR | `vf-core/tests/test_core_phase2_kdenlive_and_melt.py` | Adicionar teste real com `melt.exe` + `measure_loudness()` provando que `track.gain_db=-12.0` reduz o áudio renderizado em `12 ± 2 dB` |
| EDITAR | `vf-core/tests/test_core_phase4_envelope.py` | Adicionar testes de `dialogue_gain_db` aplicado na `A1` e separação determinística `A1` (diálogo), `A2` (música) e `A3` (SFX) preservando `V1`/`V2` e `.ass` |
| NÃO TOCAR | `vf-cut/*`, `vf-captions/*`, `vf-broll/*` | Pacotes irmãos congelados nesta fase |

**Contratos e Invariantes:**

* **`StageManifest` (`vf-core/src/vf_core/contracts.py`):** adiciona `meta: dict[str, Any] = Field(default_factory=dict)` mantendo `ConfigDict(extra="forbid")` e 100% de retrocompatibilidade com manifestos existentes.
* **`vf-core/src/vf_core/kdenlive.py`:**
* `KdenliveTrackSpec`: `gain_db: float = Field(default=0.0, ge=-60.0, le=24.0)`.
* `KdenliveClipItem`: `gain_db: float = Field(default=0.0, ge=-60.0, le=24.0)`.
* No clipe de áudio: se `clip.volume_keyframes` estiver preenchido, somar `clip.gain_db` ao `db` de cada keyframe no único filtro `volume` (clamped em `[-60.0, 24.0]`); se `clip.volume_keyframes` estiver vazio e `abs(clip.gain_db) >= 0.05`, emitir filtro `volume` (`mlt_service="volume"`, `kdenlive_id="volume"`, `window="75"`, `max_gain="24dB"`, `channel_mask="-1"`, `level=f"{clip.gain_db:.2f}"`).
* Na trilha de áudio (`tractorN`): quando `abs(track.gain_db) >= 0.05`, manter os 3 filtros `internal_added="237"` intactos e anexar filtro `volume` ativo (`mlt_service="volume"`, `kdenlive_id="volume"`, `window="75"`, `max_gain="24dB"`, `channel_mask="-1"`, `level=f"{track.gain_db:.2f}"`, `disable="0"`).
* Validar via `melt.exe` real na Fase 1 que o `level` em dB (formato exato aceito pelo MLT 7.43.0) atenua de fato o áudio no MP4 renderizado.


* **`vf-core/src/vf_core/envelope.py`:**
* Quando `manifest.stage == "audio"`:
* Se `manifest.meta.get("dialogue_gain_db")` for numérico (`abs(val) >= 0.05`), aplica `gain_db` na primeira trilha de áudio (`A1`) herdada do `BaseTimeline` (clampado em `[-12.0, 18.0]`).
* Separa os `AssetEntry` aprovados em dois grupos independentes: `music_entries` (`kind == "music"`) alocados em trilhas `A2+` e `sfx_entries` (`kind in {"sfx", "audio"}`) alocados em trilhas `A3+` (garantindo que música e SFX nunca disputem a mesma trilha).
* Propaga `gain_db = float(entry.meta.get("gain_db", 0.0))` e `asset_duration_frames = max(source_in + duration, _meta_int(entry.meta, "asset_duration_frames", 0))` para cada `KdenliveAsset` e `KdenliveClipItem` de áudio.





**Passos (ordem estrita):**

1. Ler os 6 arquivos listados em `LER`.
2. Editar `vf-core/src/vf_core/contracts.py`, `kdenlive.py` e `envelope.py`.
3. Adicionar o teste real de ganho (`0 dB` vs `-12 dB`) em `vf-core/tests/test_core_phase2_kdenlive_and_melt.py` usando `render_kdenlive_mp4()` + `measure_loudness()` (pular o subteste `melt` apenas se `find_melt() is None`).
4. Adicionar os testes de `dialogue_gain_db` e roteamento `A1`/`A2`/`A3` em `vf-core/tests/test_core_phase4_envelope.py`.

**Edge Cases e Erros Previstos:**

* `gain_db` fora de `[-60.0, 24.0]` -> `ValidationError`.
* `track.gain_db == 0.0` -> nenhum filtro `volume` extra emitido (XML idêntico ao atual).
* `BaseTimeline` sem trilha de áudio quando `dialogue_gain_db` está presente -> ignorar `dialogue_gain_db` sem `IndexError`.
* `manifests/audio.json` contendo apenas `dialogue_gain_db` e `assets=[]` -> compila `.kdenlive` válido aplicando o ganho em `A1`.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-core && uv run ruff check src tests && uv run pytest -q`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff` e `0 failed` (incluindo prova real de atenuação `-12 dB` via `melt.exe` no Windows).

## Fase 2: Criar `vf-audio` v1.0 — Pacote, Contratos, Provedores Free/Keyless/Local e Preparo WAV 48 kHz [P0]

### TL;DR

Cria o pacote irmão `vf-audio/` conectado ao `../vf-core` editável, seus contratos Pydantic, buscadores de música/SFX free em cascata sem síntese procedural (`local` / `Freesound` / `Jamendo` / fallback 100% keyless `Openverse` + `Wikimedia`) com filtros rígidos de licença, e conversor seguro para WAV PCM 48 kHz estéreo.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-core/src/vf_core/contracts.py` | Alinhar `AssetEntry`, `StageManifest`, `JobState`, `ReviewItem` |
| LER | `vf-core/src/vf_core/audio.py` | Usar `measure_loudness`, `normalize_loudness_2pass` |
| LER | `vf-broll/pyproject.toml` | Espelhar configuração `hatchling`, `ruff`, `pytest` e dependências HTTP do workspace |
| CRIAR | `vf-audio/pyproject.toml` | Pacote `vf-audio` (`fastmcp>=2.12,<3`, `httpx>=0.27`, `numpy>=1.26`, `pydantic>=2.8`, `vf-core` editável `../vf-core`; dev `pytest`, `ruff`) |
| CRIAR | `vf-audio/src/vf_audio/__init__.py` | Exportar `__version__ = "1.0.0"` |
| CRIAR | `vf-audio/src/vf_audio/models.py` | Schemas `ConfigDict(extra="forbid")`: `AudioCandidate`, `MusicPlacement`, `SfxPlacement`, `AudioCueSuggestion`, `AudioApplyResult` |
| CRIAR | `vf-audio/src/vf_audio/providers.py` | Busca unificada em cascata (`local`, `freesound`, `jamendo`, `openverse`, `wikimedia`), filtro de licença segura, download atômico e preparo WAV 48 kHz estéreo via FFmpeg real |
| CRIAR | `vf-audio/tests/test_audio_phase1_providers.py` | Testes de isolamento AST (`0` imports de `vf_cut`/`vf_captions`/`vf_broll`, zero síntese procedural), cascata com `httpx.MockTransport` (keyless Openverse/Wikimedia, Freesound `preview-hq-mp3`, Jamendo, pasta local), filtro de licença e conversão real WAV 48 kHz |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-broll/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **Isolamento AST:** `vf-audio/src/vf_audio/` importa apenas stdlib, `httpx`, `numpy`, `pydantic`, `fastmcp` e `vf_core` (`0` imports de `vf_cut`, `vf_captions`, `vf_broll` e zero síntese procedural).
* **Scripts em `vf-audio/pyproject.toml`:** `vf-audio = "vf_audio.cli:main"` e `vf-audio-mcp = "vf_audio.mcp_server:main"` (criados na Fase 5).
* **`models.py`:**
* `AudioKind = Literal["music", "sfx"]`
* `AudioProvider = Literal["local", "freesound", "jamendo", "openverse", "wikimedia"]`
* `AudioCandidate`: `candidate_id`, `kind: AudioKind`, `provider: AudioProvider`, `title`, `license`, `license_safe: bool`, `attribution_required: bool = False`, `source_url: str = ""`, `download_url: str = ""`, `local_path: str = ""`, `duration_sec: float = 0.0`, `sample_rate: int = 0`, `channels: int = 0`, `query: str = ""`.
* `MusicPlacement`: `asset_id: str = Field(pattern=r"^[a-zA-Z0-9_-]{1,64}$")`, `local_path: str = Field(min_length=1)`, `start_sec: float = Field(default=0.0, ge=0.0)`, `end_sec: float = Field(default=0.0, ge=0.0)` (`0.0` = cobre até o fim do vídeo), `loop: bool = True`, `base_gain_db: float = Field(default=-18.0, ge=-48.0, le=0.0)`, `duck_gain_db: float = Field(default=-30.0, ge=-54.0, le=-6.0)`, `fade_in_sec: float = Field(default=1.0, ge=0.0, le=5.0)`, `fade_out_sec: float = Field(default=1.5, ge=0.0, le=8.0)`, `approved: bool = True`, `title: str = ""`, `provider: str = "local"`, `license: str = "local_curated"`, `source_url: str = ""` — exige `duck_gain_db <= base_gain_db`.
* `SfxPlacement`: `asset_id: str = Field(pattern=r"^[a-zA-Z0-9_-]{1,64}$")`, `local_path: str = Field(min_length=1)`, `at_sec: float = Field(ge=0.0)`, `max_duration_sec: float = Field(default=2.5, gt=0.05, le=15.0)`, `gain_db: float = Field(default=-10.0, ge=-48.0, le=6.0)`, `fade_in_sec: float = Field(default=0.01, ge=0.0, le=0.5)`, `fade_out_sec: float = Field(default=0.08, ge=0.0, le=1.0)`, `approved: bool = True`, `reason: str = ""`, `title: str = ""`, `provider: str = "local"`, `license: str = "local_curated"`, `source_url: str = ""`.


* **`providers.py` — Cascata determinística e segurança de direitos autorais:**
* `providers_status() -> dict[str, Any]`: reporta se `FREESOUND_API_KEY` e `JAMENDO_CLIENT_ID` estão configuradas e informa que `openverse`, `wikimedia` e `local` operam sem chave.
* Ordem padrão:
* `kind == "sfx"`: `local` (se `local_audio_dir` informado e `prefer_local=True`) -> `freesound` (se `FREESOUND_API_KEY`; baixa `previews["preview-hq-mp3"]`, nunca `/download/` que exige OAuth2) -> `openverse` (keyless `[https://api.openverse.org/v1/audio/](https://api.openverse.org/v1/audio/)`) -> `wikimedia` (keyless `[https://commons.wikimedia.org/w/api.php](https://commons.wikimedia.org/w/api.php)`) -> `local` (se `prefer_local=False`).
* `kind == "music"`: `local` (se `local_audio_dir` informado e `prefer_local=True`) -> `jamendo` (se `JAMENDO_CLIENT_ID`; `[https://api.jamendo.com/v3.0/tracks/](https://api.jamendo.com/v3.0/tracks/)`) -> `freesound` (se `FREESOUND_API_KEY`) -> `openverse` (keyless) -> `wikimedia` (keyless) -> `local`.


* **Trava de licença (`allow_attribution: bool = False`):**
* Por padrão aceita apenas `CC0` / `PDM` / `Public Domain` / `local_curated` (`attribution_required=False`).
* Quando `allow_attribution=True`, libera também `CC-BY` / `CC-BY-SA` marcando `attribution_required=True` e gravando o crédito/URL no candidato. Licenças `NC`/`ND` ou desconhecidas são rejeitadas em buscas online.


* **Filtro de duração:** para `sfx`, descarta resultados com `duration_sec > 15.0`; para `music`, descarta resultados com `duration_sec < 10.0`.
* **`prepare_audio_wav(source_path: Path, dest_wav_path: Path, *, target_lufs: float | None = None) -> tuple[Path, MediaProbe]`:** converte qualquer áudio válido (`.mp3`, `.ogg`, `.wav`, `.flac`, `.m4a`) para PCM 16-bit 48 kHz estéreo `.wav` atômico via `vf_core.ffmpeg.run_ffmpeg_safe` (e `normalize_loudness_2pass` quando `target_lufs` informado), validando com `probe_media()` (`has_audio is True`, `duration_sec > 0`).
* Se todos os provedores falharem ou não encontrarem resultados, retorna `candidates=[]` + `warnings` explícitos (nunca gera som sintético).



**Passos (ordem estrita):**

1. Ler os 3 arquivos listados em `LER`.
2. Criar `vf-audio/pyproject.toml`, `vf-audio/src/vf_audio/__init__.py` e `vf-audio/src/vf_audio/models.py`.
3. Criar `vf-audio/src/vf_audio/providers.py`.
4. Criar `vf-audio/tests/test_audio_phase1_providers.py` validando:
* Isolamento AST (`0` imports de `vf_cut`/`vf_captions`/`vf_broll` e busca no código-fonte garantindo ausência de síntese procedural);
* Cascata com `httpx.MockTransport`: sem chaves cai para `openverse`/`wikimedia`; com `FREESOUND_API_KEY` usa `preview-hq-mp3` e ignora licença `NC`; com `local_audio_dir` encontra WAV/MP3 locais reais com `license="local_curated"`;
* `prepare_audio_wav()` convertendo áudio real gerado por FFmpeg (no teste) para WAV 48 kHz estéreo + validação de arquivo corrompido rejeitado fail-closed.



**Edge Cases e Erros Previstos:**

* `MusicPlacement(base_gain_db=-24.0, duck_gain_db=-18.0)` -> `ValidationError` (`duck_gain_db` deve ser `<= base_gain_db`).
* Freesound retornando HTTP 429/500 -> registra warning e continua para `openverse`/`wikimedia`.
* Download retornando bytes inválidos/HTML -> `probe_media` falha, `.tmp` é removido e candidato é descartado.
* Arquivo local em subpasta `local_audio_dir/music/` ou `local_audio_dir/sfx/` -> respeitar o filtro de `kind` e palavras-chave do nome.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-audio && uv sync --group dev && uv run ruff check src tests && uv run pytest tests/test_audio_phase1_providers.py -q`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff` e `0 failed`.

## Fase 3: `vf-audio` — Medição de Diálogo `2b` (`-16 LUFS`), Curva de Ducking e Sugestão de Cues SFX [P0]

### TL;DR

Implementa `dialogue.py` (medição rápida de LUFS da fala em modo `2b` direto dos trechos de `BaseTimeline`, sem renderizar MP4), `ducking.py` (gerador de keyframes `volume` suaves sob intervalos de fala + segmentação em loop para trilhas longas) e `cues.py` (sugestão automática de música + pontos de SFX a partir de `BaseTimeline`, `EditedTranscript` e `manifests/broll.json`/`captions.json`).

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-core/src/vf_core/audio.py` | Usar `measure_loudness` |
| LER | `vf-core/src/vf_core/envelope.py` | Inspecionar `BaseTimeline` e `KdenliveClipItem` |
| LER | `vf-core/src/vf_core/kdenlive.py` | Inspecionar `KdenliveVolumeKeyframe` |
| LER | `vf-audio/src/vf_audio/models.py` | Usar `AudioCueSuggestion`, `MusicPlacement`, `SfxPlacement` |
| CRIAR | `vf-audio/src/vf_audio/dialogue.py` | `measure_dialogue_gain_db()` medindo até `90 s` de áudio-only dos clipes mantidos em `BaseTimeline` (ou vídeo único) e calculando `dialogue_gain_db` seguro para `-16.0 LUFS` / `TP <= -1.5 dBTP` |
| CRIAR | `vf-audio/src/vf_audio/ducking.py` | `build_speech_intervals()`, `build_ducking_keyframes()` (rampas suaves sem cliques/excesso de keyframes) e `build_looped_music_segments()` |
| CRIAR | `vf-audio/src/vf_audio/cues.py` | `suggest_audio_cues()` propondo 1 cama musical + SFX espaçados nos ganchos (`captions`), entradas de B-roll (`broll`) e cortes longos (`BaseTimeline`) |
| CRIAR | `vf-audio/tests/test_audio_phase2_ducking_and_cues.py` | Testes reais com FFmpeg para `measure_dialogue_gain_db` (vídeo baixo `-28 LUFS` e vídeo alto `-10 LUFS` respeitando teto de true peak), curvas de ducking, loops de música e sugestões de cues |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-broll/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **`dialogue.py::measure_dialogue_gain_db(base_timeline: BaseTimeline, *, target_lufs: float = -16.0, true_peak_cap_dbtp: float = -1.5, max_sample_sec: float = 90.0) -> dict[str, Any]`:**
* Extrai **apenas áudio** (zero decodificação de vídeo: `-vn`) de até `max_sample_sec` distribuídos pelos clipes da trilha `A1` de `base_timeline` para um WAV temporário em `tempfile.TemporaryDirectory`, mede via `vf_core.audio.measure_loudness()` (`measured_lufs`, `true_peak_dbtp`), calcula:
* `raw_gain = target_lufs - measured_lufs`
* `peak_headroom = true_peak_cap_dbtp - true_peak_dbtp`
* `applied_gain_db = round(max(-12.0, min(18.0, raw_gain, peak_headroom)), 2)`


* Se a trilha `A1` estiver vazia ou `source_video` não tiver áudio, retorna `{"measured_lufs": None, "true_peak_dbtp": None, "dialogue_gain_db": 0.0, "skipped": True}`.


* **`ducking.py`:**
* `build_speech_intervals(transcript: EditedTranscript, *, merge_pause_sec: float = 1.20) -> list[tuple[float, float]]`: mescla sentenças separadas por pausas menores que `merge_pause_sec` para evitar que a música fique "subindo e descendo" entre frases coladas (elimina efeito de bombeamento irritante).
* `build_ducking_keyframes(clip_timeline_start_sec: float, clip_duration_sec: float, speech_intervals: Sequence[tuple[float, float]], *, fps_num: int, fps_den: int, base_gain_db: float = -18.0, duck_gain_db: float = -30.0, ramp_down_sec: float = 0.25, ramp_up_sec: float = 0.70) -> list[dict[str, Any]]`:
* Gera pares `{"frame_offset": int, "db": float}` estritamente crescentes em `frame_offset` dentro de `[0, duration_frames - 1]`.
* Sempre começa com `frame_offset=0` no nível correto (`duck_gain_db` se já houver fala no início, senão `base_gain_db`), desce em `ramp_down_sec` antes do início da fala, mantém `duck_gain_db` durante toda a fala e sobe em `ramp_up_sec` quando entra numa pausa `>= merge_pause_sec`.


* `build_looped_music_segments(start_sec: float, end_sec: float, track_duration_sec: float, *, loop: bool = True, loop_fade_sec: float = 0.40) -> list[tuple[float, float, float, float]]`: divide uma cama musical mais curta que `(end_sec - start_sec)` em segmentos consecutivos `(tl_start, tl_end, fade_in, fade_out)` sem exceder `track_duration_sec` e sem sobreposição.


* **`cues.py::suggest_audio_cues(transcript: EditedTranscript, *, base_timeline: BaseTimeline | None = None, broll_manifest: StageManifest | None = None, captions_plan_path: Path | None = None, max_sfx: int = 10, min_sfx_gap_sec: float = 6.0) -> list[AudioCueSuggestion]`:**
* Sempre sugere `1` cue `kind="music"` cobrindo `[0.0, edited_duration_sec]` com queries neutras/modernas (`"corporate ambient tech"`, `"subtle lo-fi background"`).
* Sugere até `max_sfx` cues `kind="sfx"` respeitando `min_sfx_gap_sec` (prioridade: gancho inicial / transição de `broll_manifest` -> `"whoosh soft"`, momento-chave com número/métrica -> `"pop click subtle"`, virada editorial -> `"riser short"`).



**Passos (ordem estrita):**

1. Ler os 4 arquivos listados em `LER`.
2. Criar `vf-audio/src/vf_audio/dialogue.py`, `ducking.py` e `cues.py`.
3. Criar `vf-audio/tests/test_audio_phase2_ducking_and_cues.py` validando:
* Vídeo real gerado por FFmpeg com senoide baixa (`-28 LUFS`) -> `measure_dialogue_gain_db()` retorna `dialogue_gain_db` positivo aproximando `-16 LUFS` e `true_peak + gain <= -1.5`;
* Vídeo real com senoide alta (`-10 LUFS`) -> `dialogue_gain_db` negativo;
* `build_speech_intervals` mesclando pausas `< 1.2 s` e mantendo pausa de `2.5 s`;
* `build_ducking_keyframes` produzindo offsets estritamente crescentes, valor inicial `duck_gain_db` quando fala começa em `0.0 s`, e queda suave para fala em `3.0–6.0 s`;
* `build_looped_music_segments` cobrindo `120 s` com música de `45 s` em 3 blocos sem exceder `45 s`;
* `suggest_audio_cues` gerando 1 música + SFX sincronizados a entradas de `broll_manifest` respeitando `min_sfx_gap_sec`.



**Edge Cases e Erros Previstos:**

* Vídeo sem fala (`sentences=[]`) -> `build_ducking_keyframes` mantém `base_gain_db` constante sem crash.
* Fala começando em `0.05 s` (`< ramp_down_sec`) -> clamp de `frame_offset` em `0`, sem offsets negativos nem duplicados.
* `track_duration_sec <= 0.2` em `build_looped_music_segments` -> `ValueError("audio_track_too_short")`.
* Áudio 100% digital-zero (`-inf LUFS`) -> `measure_dialogue_gain_db` retorna `dialogue_gain_db=0.0` sem `NaN`/`inf`.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-audio && uv run ruff check src tests && uv run pytest tests/test_audio_phase1_providers.py tests/test_audio_phase2_ducking_and_cues.py -q`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff` e `0 failed`.

## Fase 4: Pipeline Kdenlive-First do `vf-audio` (`A1` Ganho + `A2` Ducking + `A3` SFX + `review.html` + E2E Real `melt.exe`) [P0]

### TL;DR

Implementa `vf-audio/src/vf_audio/pipeline.py` (`apply_audio_project` Kdenlive-first sem gerar `.mp4` e `render_audio_kdenlive` opt-in) e comprova com `melt.exe` real em teste E2E que um envelope contendo `cut` + `captions` + `broll` + `audio` compila sem erro, preserva todas as camadas anteriores e executa ducking audível/mensurável na trilha A2.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-core/src/vf_core/envelope.py` | Usar `upsert_stage_manifest`, `compile_envelope_kdenlive`, `base_timeline_from_video` |
| LER | `vf-core/src/vf_core/review.py` | Usar `build_review_html` e `ReviewItem` |
| LER | `vf-core/src/vf_core/transcript.py` | Usar `resolve_transcript` no modo `.mp4` avulso |
| LER | `vf-core/src/vf_core/melt.py` | Usar `render_kdenlive_mp4` no render opt-in e no E2E |
| LER | `vf-audio/src/vf_audio/{models,providers,dialogue,ducking,cues}.py` | Integrar preparo WAV, ganho A1, ducking A2 e SFX A3 |
| CRIAR | `vf-audio/src/vf_audio/pipeline.py` | `apply_audio_project()` (zero MP4 automático) e `render_audio_kdenlive()` (opt-in via `melt.exe`) |
| CRIAR | `vf-audio/tests/test_audio_phase3_kdenlive_e2e.py` | Teste E2E real com FFmpeg + `melt.exe`: envelope completo (`cut` + `captions` + `broll` + `audio`), comprovando 0 `.mp4` automático, `review.html` válido, 3 trilhas de áudio (`A1`, `A2`, `A3`), preservação de V2/legendas e queda real de energia RMS na música durante a fala no `melt.exe` |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-broll/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* `apply_audio_project(*, output_dir: Path, job_state_path: Path | None = None, video_path: Path | None = None, transcript_path: Path | None = None, music: Sequence[MusicPlacement | dict[str, Any]] = (), sfx: Sequence[SfxPlacement | dict[str, Any]] = (), normalize_dialogue: bool = True, dialogue_target_lufs: float = -16.0, dialogue_gain_db_override: float | None = None, generate_review_html: bool = True, project_name: str = "") -> AudioApplyResult`:
* Exige `job_state_path` OU `video_path` (`ValueError("missing_audio_input")`).
* Exige pelo menos 1 ação útil: `music`, `sfx` ou `normalize_dialogue=True` (se tudo vazio/desligado -> `ValueError("empty_audio_plan")`).
* Valida existência física de `100%` dos `local_path` antes de gravar (`FileNotFoundError("audio_asset_missing")`).
* Prepara os arquivos de música e SFX em `output_dir / "assets" / "audio" / <asset_id>.wav` (48 kHz estéreo PCM via `prepare_audio_wav`, normalizando a música base para `-16.0 LUFS` antes dos ganhos `base_gain_db`/`duck_gain_db` para que `-18 dB` / `-30 dB` tenham comportamento previsível independente do volume original da música baixada!).
* Mede `dialogue_gain_db` via `measure_dialogue_gain_db()` quando `normalize_dialogue=True` e `dialogue_gain_db_override is None` (ou usa o override explícito).
* Para cada `MusicPlacement`: gera segmentos em loop (`build_looped_music_segments`) + `volume_keyframes` (`build_ducking_keyframes`) contra `build_speech_intervals(transcript)`, emitindo `AssetEntry(stage="audio", kind="music", ...)` com `asset_duration_frames`, `fade_in_frames`, `fade_out_frames` e `volume_keyframes` em `meta`.
* Para cada `SfxPlacement`: clamp de duração em `[0.05, min(max_duration_sec, probe.duration_sec, edited_duration_sec - at_sec)]`, emitindo `AssetEntry(stage="audio", kind="sfx", ...)` com `gain_db`, `fade_in_frames`, `fade_out_frames`, `asset_duration_frames` em `meta`.
* Grava `manifests/audio.json` (`StageManifest(stage="audio", meta={"dialogue_gain_db": ..., "measured_lufs": ..., "target_lufs": ...}, ...)`), atualiza `job_state.json` via `upsert_stage_manifest()` (preservando `cut`, `captions`, `broll` e quaisquer outros manifestos) e compila `<stem>.kdenlive` via `compile_envelope_kdenlive()`.
* Quando `generate_review_html=True` e houver itens de música/SFX: gera `output_dir / "review_audio.html"` via `vf_core.review.build_review_html()`.
* **Nunca** gera `.mp4` em `apply_audio_project()`.



**Passos (ordem estrita):**

1. Ler os módulos listados de `vf-core` e `vf-audio`.
2. Criar `vf-audio/src/vf_audio/pipeline.py`.
3. Criar `vf-audio/tests/test_audio_phase3_kdenlive_e2e.py` com **FFmpeg + `melt.exe` reais**:
* Criar vídeo base `6.0 s` (`1280x720@30`) com fala simulada (senoide baixa `-28 LUFS` apenas em `2.0–4.0 s`, silêncio em `0.0–2.0 s` e `4.0–6.0 s`), envelope já contendo `cut` + `captions` + `broll`;
* Criar 1 WAV de música (`3.0 s`, senoide `220 Hz` para forçar loop sobre `6.0 s`) e 1 WAV de SFX (`0.5 s`, senoide `880 Hz` em `at_sec=1.5`);
* Rodar `apply_audio_project(..., music=[...], sfx=[...], normalize_dialogue=True)`:
* Afirmar `0` `.mp4` gerados em `output_dir`;
* Afirmar `review_audio.html` criado;
* Afirmar `job_state.json` contém `["cut", "captions", "broll", "audio"]` com todos os 3 manifestos intactos;
* Afirmar `validate_kdenlive_file(kdenlive_path)` retorna `ok=True`, `audio_tracks >= 3`, `video_tracks >= 2` e `subtitle_file` preservado;


* Rodar teste de ducking isolado via `render_audio_kdenlive()` (`melt.exe` real, pular apenas se `find_melt() is None`) com A1 silenciado (`0 dB` silêncio) + música constante na A2 duckada sob fala fictícia em `2.0–4.0 s`, extraindo o WAV renderizado e provando via NumPy RMS que a música em `2.5–3.5 s` é pelo menos `6 dB` mais baixa do que em `0.3–1.3 s`.



**Edge Cases e Erros Previstos:**

* `SfxPlacement(at_sec >= edited_duration_sec)` -> `ValueError("sfx_out_of_bounds")`.
* `MusicPlacement(approved=False)` -> salvo no `manifests/audio.json` e exibido em `review_audio.html`, mas omitido do `.kdenlive` pelo `envelope.py`.
* Música mais longa que o vídeo (`track_duration_sec > edited_duration_sec`) -> 1 único clipe cortado exatamente em `edited_duration_sec` sem loop desnecessário.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-audio && uv run ruff check src tests && uv run pytest -q`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff` e `0 failed` (com prova real de ducking no `melt.exe` passando no Windows).

## Fase 5: MCP (5 Tools), CLI, `setup_local.py`, Wrappers `.bat` e `AGENTS.md` do `vf-audio` [P1]

### TL;DR

Expõe as 5 tools MCP e o CLI do `vf-audio`, implementa `setup_local.py`, wrappers `.bat`, `AGENTS.md` (`<= 60` linhas) e `README.md`, validados por testes unitários e de subprocesso.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-audio/src/vf_audio/{models,providers,cues,pipeline}.py` | Conectar tools MCP e CLI |
| LER | `vf-broll/src/vf_broll/{mcp_server,cli,setup_local}.py` | Espelhar padrão exato de `@tool_guard`, CLI e `setup_local.py` |
| LER | `vf-broll/instalar_vf_broll.bat` | Espelhar wrapper Windows |
| LER | `vf-broll/preparar_pasta_vf_broll.bat` | Espelhar wrapper Windows |
| CRIAR | `vf-audio/src/vf_audio/mcp_server.py` | Servidor FastMCP stdio (`vf-audio`) com 5 tools + `@tool_guard` estruturado |
| CRIAR | `vf-audio/src/vf_audio/cli.py` | CLI `vf-audio` (`health`, `suggest-cues`, `search`, `apply`, `render`) |
| CRIAR | `vf-audio/src/vf_audio/setup_local.py` | Registro local seguro de `"vf-audio"` em `<TARGET_DIR>/opencode.json` (preservando outros MCPs, bloqueando global) |
| CRIAR | `vf-audio/instalar_vf_audio.bat` | Wrapper para `instalar_vf_studio.bat` |
| CRIAR | `vf-audio/preparar_pasta_vf_audio.bat` | Wrapper para `preparar_pasta_vf_studio.bat` |
| CRIAR | `vf-audio/AGENTS.md` | Playbook enxuto (`<= 60` linhas) cobrindo busca free/keyless/local (zero síntese), ganho A1 `-16 LUFS`, ducking A2, SFX A3, `review_audio.html` e modo `2b` sem MP4 |
| CRIAR | `vf-audio/README.md` | Documentação curta de chaves opcionais (`FREESOUND_API_KEY`, `JAMENDO_CLIENT_ID`), pasta local curada, CLI e 5 tools MCP |
| CRIAR | `vf-audio/tests/test_audio_phase4_mcp_cli_setup.py` | Testes das 5 tools MCP, CLI `vf-audio health`, `setup_local.py` isolado (`HOME` + `USERPROFILE`), wrappers `.bat` e `AGENTS.md <= 60` linhas |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-broll/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **5 Tools MCP em `vf-audio/src/vf_audio/mcp_server.py`:**
1. `audio_health(work_dir: str = "") -> dict[str, Any]`
2. `audio_suggest_cues(job_state_path: str = "", video_path: str = "", transcript_path: str = "", max_sfx: int = 10, min_sfx_gap_sec: float = 6.0) -> dict[str, Any]`
3. `audio_search(query: str, output_dir: str, kind: Literal["music", "sfx"] = "music", limit: int = 5, local_audio_dir: str = "", prefer_local: bool = True, allow_attribution: bool = False, providers: list[str] | None = None) -> dict[str, Any]`
4. `audio_apply(output_dir: str, job_state_path: str = "", video_path: str = "", transcript_path: str = "", music: list[dict[str, Any]] | None = None, sfx: list[dict[str, Any]] | None = None, normalize_dialogue: bool = True, dialogue_target_lufs: float = -16.0, dialogue_gain_db_override: float | None = None, generate_review_html: bool = True, project_name: str = "") -> dict[str, Any]`
5. `audio_render(kdenlive_path: str, output_mp4_path: str = "", mode: Literal["preview", "final"] = "final", use_nvenc: bool = True, auto_suffix_if_locked: bool = True) -> dict[str, Any]`


* **`@tool_guard`:** mapeia `missing_audio_input`, `empty_audio_plan`, `audio_asset_missing`, `sfx_out_of_bounds`, `audio_track_too_short`, `transcript_not_found`, `melt_not_found`, `output_file_locked`, `validation_error`, `media_error`.
* **Segurança de segredos:** `FREESOUND_API_KEY` e `JAMENDO_CLIENT_ID` nunca são gravadas em `opencode.json` nem impressas em logs/erros.

**Passos (ordem estrita):**

1. Ler os 6 arquivos listados em `LER`.
2. Criar `vf-audio/src/vf_audio/{mcp_server,cli,setup_local}.py`, `instalar_vf_audio.bat`, `preparar_pasta_vf_audio.bat`, `AGENTS.md` (`<= 60` linhas) e `README.md`.
3. Criar `vf-audio/tests/test_audio_phase4_mcp_cli_setup.py` validando as 5 tools MCP, `uv run vf-audio health`, `setup_local.py` (preservando BOM + outros MCPs + bloqueando global), wrappers `.bat` e `AGENTS.md <= 60` linhas.

**Edge Cases e Erros Previstos:**

* `audio_apply` sem `job_state_path` nem `video_path` -> `{"ok": False, "error_code": "missing_audio_input", ...}`.
* `audio_apply` com `music=[]`, `sfx=[]`, `normalize_dialogue=False` -> `{"ok": False, "error_code": "empty_audio_plan", ...}`.
* `stderr` em console Windows `cp1252` com acentos PT-BR -> `errors="replace"`.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-audio && uv run ruff check src tests && uv run pytest -q && uv run vf-audio health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-audio health` retornando `"ok": true`.

## Fase 6: Integração `vf-studio` v1.5.0 + Receita Ativável de Teste Completo de Todos os MCPs (`/teste-completo`) [P1]

### TL;DR

Registra `vf-audio` no `mcp_registry.json` e nos instaladores unificados `v1.5.0`, cria a receita modular `recipes/teste_completo.md` exercitando **todos os MCPs e recursos** (`vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`) em 1 comando sobre o vídeo da pasta raiz, e faz `tools/vf_studio_setup.py` instalar automaticamente essa receita em toda pasta preparada (em `MCP_GUIDES/teste-completo.md`, `.opencode/commands/teste-completo.md` e no `AGENTS.md` raiz da pasta).

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `mcp_registry.json` | Conferir lista atual de `packages` e `mcps` |
| LER | `tools/vf_studio_setup.py` | Inspecionar `register_mcps`, `create_quick_test`, geração de `AGENTS.md` e `MCP_GUIDES/` |
| LER | `instalar_vf_studio.bat` | Atualizar `taskkill` e versão `v1.5.0` |
| LER | `preparar_pasta_vf_studio.bat` | Atualizar versão `v1.5.0` |
| LER | `vf-core/tests/test_studio_setup.py` | Conferir asserções do setup unificado |
| LER | `vf-cut/tests/test_v42_windows_ctc_and_editorial_fixes.py` | Conferir guardas contratuais sobre `instalar_vf_studio.bat` |
| LER | `README.md` | Atualizar documentação do workspace com `vf-broll`, `vf-audio` e receita `/teste-completo` |
| CRIAR | `recipes/teste_completo.md` | Receita canônica ativável pelo OpenCode (`teste completo` / `/teste-completo`) encadeando todos os MCPs instalados sobre o vídeo da pasta raiz em modo `2b` sem MP4 automático |
| EDITAR | `mcp_registry.json` | Adicionar `vf-audio` em `packages` e `mcps` e adicionar campo `"recipes": [{"name": "teste-completo", "source": "recipes/teste_completo.md", "description": "Executa teste completo de todos os MCPs instalados sobre o video na pasta raiz"}]` |
| EDITAR | `tools/vf_studio_setup.py` | Em `register_mcps()`: copiar cada receita declarada em `mcp_registry.json` para `<target>/MCP_GUIDES/<name>.md` **e** `<target>/.opencode/commands/<name>.md` (com frontmatter YAML `description`), incluir trigger curto de `/teste-completo` no `<target>/AGENTS.md` gerado e atualizar `TesteRapido/LEIA-ME.txt` explicando como disparar o teste completo |
| EDITAR | `instalar_vf_studio.bat` | Adicionar `taskkill /F /IM vf-audio-mcp.exe >nul 2>nul` e atualizar versão para `vf-studio v1.5.0` mantendo todas as linhas exigidas por `test_v42_windows_ctc_and_editorial_fixes.py` |
| EDITAR | `preparar_pasta_vf_studio.bat` | Atualizar versão para `vf-studio v1.5.0` |
| EDITAR | `README.md` | Documentar todos os pacotes (`vf-core`, `vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`) e como rodar `/teste-completo` |
| EDITAR | `vf-core/tests/test_studio_setup.py` | Validar `vf-audio` no registry, instalação da receita em `MCP_GUIDES/teste-completo.md` + `.opencode/commands/teste-completo.md`, referência no `AGENTS.md` gerado e contrato de que **todos** os MCPs listados em `mcp_registry.json` aparecem na receita `recipes/teste_completo.md` |
| NÃO TOCAR | `vf-cut/src/*`, `vf-captions/src/*`, `vf-broll/src/*`, `vf-audio/src/*` | Código-fonte dos motores congelado nesta fase |

**Contratos e Invariantes:**

* **`recipes/teste_completo.md` (receita canônica de teste ponta a ponta — extensível para futuros MCPs):**
* **Ativação:** o usuário digita `/teste-completo` ou pede *"faça um teste completo usando o vídeo na pasta raiz"*.
* **Passo 0 — Descoberta do vídeo raiz:** localizar arquivo de vídeo (`*.mp4`, `*.mkv`, `*.mov`) diretamente na pasta raiz do projeto (ignorando subpastas `work/`, `teste_completo_out/`, `exports/`). Se houver `0` vídeos -> parar e avisar; se houver `> 1` -> listar e pedir ao usuário escolher 1 antes de começar; se houver exatamente `1` -> seguir de forma autônoma até o final sem novas perguntas. Criar subpasta `teste_completo_out/`.
* **Etapa 1 — `vf-cut` (Decupagem modo `2b` sem MP4):** `cut_health` -> `cut_analyze` (com auto-glossário `sample_only=True` se o usuário não passou glossário) -> `cut_transcript` (ler 100%) -> `cut_plan` (resolver gates + `verify_audio=True` até `verify_passed == true`) -> `cut_export(targets=["kdenlive"], output_dir="teste_completo_out")`. Confirmar criação de `*_job_state.json`, `*_base_timeline.json`, `*_edited_transcript.json` e `0` `.mp4`.
* **Etapa 2 — `vf-captions` (Smart Captions + 2 Estilos Elegantes + Sincronia v1.1):** `captions_health` -> `captions_presets` -> `captions_suggest_smart` -> `captions_generate` usando `job_state_path` da Etapa 1, `caption_mode="smart"`, `smart_hook_preset="opus_punch"`, `preset="editorial_gold"`, `highlight_mode="active_word"`, `tail_linger_sec=0.22`, `min_last_word_sec=0.22`, `align_words="auto"`.
* **Etapa 3 — `vf-broll` (Imagens Animadas Ken Burns + Vídeo B-roll em V2 + `review.html`):** `broll_health` -> `broll_suggest_slots(max_slots=4)` -> `broll_search` buscando pelo menos `2` imagens (para aplicar `motion="zoom_in"` e `motion="pan_left"`) e `1` vídeo B-roll (usando cascata automática free API -> keyless Openverse/Wikimedia -> pasta local se fornecida) -> `broll_apply` com `job_state_path` atualizado, `fade_in_sec=0.20`, `fade_out_sec=0.20` e `generate_review_html=True`.
* **Etapa 4 — `vf-audio` (A1 `-16 LUFS` + A2 Música Loop/Ducking + A3 SFX + `review_audio.html`):** `audio_health` -> `audio_suggest_cues(max_sfx=4)` -> `audio_search` buscando `1` trilha `kind="music"` e `2–3` efeitos `kind="sfx"` (cascata free/keyless/local, zero síntese procedural) -> `audio_apply` com `job_state_path` atualizado, `normalize_dialogue=True`, `dialogue_target_lufs=-16.0`, `loop=True`, `base_gain_db=-18.0`, `duck_gain_db=-30.0`, `generate_review_html=True`.
* **Etapa 5 — Relatório de Validação (Zero MP4 automático):** entregar resumo estruturado contendo: caminho do `.kdenlive` final cumulativo para abrir no Kdenlive 26.08.2 (contendo V1/A1 cortes, V2/V3 B-roll + imagens Ken Burns, `.ass` smart karaoke, A1 ganho `-16 LUFS`, A2 música com ducking, A3 SFX), caminhos de `review.html` e `review_audio.html`, tabela de licenças/créditos de todos os assets usados, e pergunta única final oferecendo renderização opt-in via `audio_render` (`melt.exe`) apenas se o usuário pedir.
* **Resiliência controlada na receita:** se em algum ambiente sem internet `broll_search` ou `audio_search` retornar `0` resultados online e não houver pasta local, reportar explicitamente qual etapa ficou sem mídia externa e continuar as demais etapas sem inventar mídia procedural.


* **`tools/vf_studio_setup.py`:**
* `register_mcps()` grava `<target>/MCP_GUIDES/<recipe_name>.md` (cópia limpa da receita) **e** `<target>/.opencode/commands/<recipe_name>.md` (com frontmatter YAML `---\ndescription: ...\n---\n\n` + corpo da receita).
* Quando `<target>/AGENTS.md` for criado pelo setup unificado, inclui instrução explícita: *"Para rodar o teste completo de todos os MCPs instalados sobre o vídeo da pasta raiz, execute `/teste-completo` ou siga `MCP_GUIDES/teste-completo.md`."*
* Retorna `"recipes": [...]` no dicionário de resumo de `register_mcps()` mantendo 100% das chaves existentes.



**Passos (ordem estrita):**

1. Ler os 7 arquivos listados em `LER`.
2. Criar `recipes/teste_completo.md`.
3. Editar `mcp_registry.json`, `tools/vf_studio_setup.py`, `instalar_vf_studio.bat`, `preparar_pasta_vf_studio.bat` e `README.md`.
4. Atualizar `vf-core/tests/test_studio_setup.py` verificando:
* Registry contém todos os 5 pacotes (`vf-core`, `vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`) e 4 MCPs (`vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`) + `recipes`;
* `register_mcps()` e `create_quick_test()` geram `MCP_GUIDES/teste-completo.md`, `.opencode/commands/teste-completo.md` (com frontmatter YAML `description:`) e `AGENTS.md` referenciando `/teste-completo`;
* Teste de contrato garantindo que **cada** MCP registrado em `mcp_registry.json` é explicitamente exercitado em `recipes/teste_completo.md` (impede que futuros MCPs fiquem fora da receita de teste completo).


5. Executar a validação global nos 5 pacotes do workspace.

**Edge Cases e Erros Previstos:**

* Pasta alvo já possui `.opencode/commands/` com outros comandos do usuário -> preservar comandos existentes, atualizando apenas `teste-completo.md`.
* Pasta alvo já possui `AGENTS.md` customizado -> nunca sobrescrever `AGENTS.md` existente; gravar a receita normalmente em `MCP_GUIDES/teste-completo.md` e `.opencode/commands/teste-completo.md`.
* `instalar_vf_studio.bat` -> preservar `chcp 65001`, `PYTHONUTF8=1`, `PYTHONIOENCODING=utf-8` e `taskkill` de `vf-cut-mcp.exe`, `vf-captions-mcp.exe`, `vf-broll-mcp.exe` e `vf-audio-mcp.exe`.

**Validação (PASS/FAIL):**

* **Comando:**
```bash
(cd vf-core && uv run ruff check src tests && uv run pytest -q) && (cd vf-cut && uv run ruff check src tests && uv run pytest -q) && (cd vf-captions && uv run ruff check src tests && uv run pytest -q && uv run vf-captions health) && (cd vf-broll && uv run ruff check src tests && uv run pytest -q && uv run vf-broll health) && (cd vf-audio && uv sync --group dev && uv run ruff check src tests && uv run pytest -q && uv run vf-audio health)

```


* **PASS:** Exit code `0`, `All checks passed!` no `ruff` e `0 failed` nos 5 pacotes (`vf-core`, `vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`), com `vf-captions health`, `vf-broll health` e `vf-audio health` retornando `"ok": true`.
