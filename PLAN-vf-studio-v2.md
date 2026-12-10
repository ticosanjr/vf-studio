## TL;DR

* **Objetivo:** Corrigir na raiz todos os problemas observados na `v1.5.0` (ausência de `vf-cut` no `opencode.json`, filtros ocultos por `internal_added="237"` no Kdenlive GUI, áudio alto/sem ducking/A1 travado por true peak, Wikimedia HTTP 403, falta de vídeos B-roll/SFX keyless, imagens sem cover-crop e CTC inativo no `vf-captions`), implementar **`vf-shorts` v1.0.0** (OpusClip 9:16 com face tracking + split-screen), implementar **`vf-motion` v1.0.0** (Web Animation com alfa real via Edge/Chrome + captura web + 2.5D `frei0r.c0rners` + Texto Atrás do Apresentador) e finalizar o **`vf-studio` v2.0.0** com perfis de MCP e receita `/teste-completo` gerando **1 `.kdenlive` longo unificado** (com decupagem + `>= 1` vídeo e `1` imagem B-roll a cada `45 s` + áudio nivelado/ducked/SFX + motion + legendas smart alinhadas) **e 3 projetos `.kdenlive` de 3 Shorts distintos**, sem nenhum `.mp4` automático.
* **Plano:** 9 fases em ordem sequencial (`Fase 1` -> `Fase 9`).
* **Critério global de pronto:** `ruff check src tests` e `pytest -q` com exit code `0` e `0 failed` nos 7 pacotes (`vf-core`, `vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`, `vf-shorts`, `vf-motion`) + todos os `health` com `"ok": true` + provas reais via `melt.exe` + `test_studio_setup.py` validando os 6 MCPs e a receita `/teste-completo`.

## Protocolo de Execução (OpenCode | DeepSeek V4.1 Flash 1017)

* Execute 1 fase por sessão limpa, respeitando estritamente a ordem numérica (`Fase 1` -> `Fase 9`).
* Leia SOMENTE os arquivos listados em `LER` e `EDITAR` da fase atual antes de editar.
* **Proibido:** tocar arquivos fora da lista; truncar código (`...`, `TODO`, `pass`, placeholders); silenciar exceções; desativar, pular ou enfraquecer testes/linters; adicionar dependências não listadas; implementar síntese procedural de áudio/SFX/música ou vídeo/imagem fake em código de produção; mockar `ffmpeg`/`ffprobe`/`melt` nos testes de mídia (rede HTTP em testes unitários usa `httpx.MockTransport`); gerar `.mp4` automaticamente fora das tools `*_render`; escrever a flag NVENC proibida com underscore sob `src/`; tocar no `opencode.json` global (`~/.config/opencode/` ou `%APPDATA%\opencode`); criar abstrações fora do especificado.
* **Qualidade obrigatória no escopo tocado:** funções curtas e coesas, *early returns*, DRY, tipagem estrita, remoção de código morto e imports não usados.
* **Circuit Breaker:** Execute a validação exata ao final da fase. Em falha, faça no máximo 2 tentativas de correção focada. Persistindo o erro, PARE imediatamente e retorne: arquivo, linha, causa provável e output bruto do erro.

## Fase 1: Hotfix `vf-core` — XML Nativo Kdenlive 26.08.2, `crop`, `2.5D`, `dialogue_wav`, `.env` e Fix Registro `vf-cut` [P0]

### TL;DR

Remove `internal_added="237"` de todos os filtros editáveis em `vf-core/kdenlive.py`, adiciona suporte nativo a `crop`, `frei0r.c0rners` (2.5D) e substituição de áudio normalizado na `A1` via `envelope.py` (sem tocar nos cortes de vídeo da `V1`), cria o loader `.env` e blinda `tools/vf_studio_setup.py` para que `vf-cut` nunca fique ausente do `opencode.json`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-core/src/vf_core/kdenlive.py` | Inspecionar emissão de filtros `qtblend`, `volume`, `fadein`, `fadeout` e `KdenliveClipItem` |
| LER | `vf-core/src/vf_core/envelope.py` | Inspecionar alocação de bin assets, `A1` e trilhas `V2+`/`A2+` |
| LER | `vf-core/src/vf_core/__init__.py` | Conferir reexportações públicas |
| LER | `tools/vf_studio_setup.py` | Auditar `register_mcps` e `create_quick_test` para garantir inclusão obrigatória de `vf-cut` e todos os MCPs |
| LER | `vf-core/tests/test_core_phase2_kdenlive_and_melt.py` | Conferir testes de filtros e `melt.exe` |
| LER | `vf-core/tests/test_core_phase4_envelope.py` | Conferir testes de `envelope.py` |
| LER | `vf-core/tests/test_studio_setup.py` | Conferir testes de `register_mcps` e `create_quick_test` |
| CRIAR | `vf-core/src/vf_core/env.py` | `load_workspace_env(search_from: Path |
| EDITAR | `vf-core/src/vf_core/kdenlive.py` | Remover `internal_added="237"` de filtros de usuário (`qtblend`, `volume`, `fadein`, `fadeout`, `fade_from_black`, `fade_to_black`, `crop`, `frei0r.c0rners`); alinhar `qtblend`/`volume`/`fadein`/`fadeout` ao XML nativo 26.08.2; adicionar `KdenliveCropSpec` e `KdenliveCornersSpec` em `KdenliveClipItem` |
| EDITAR | `vf-core/src/vf_core/envelope.py` | Deduplicar bin assets por `(kind, resolved_path)`; suportar `manifest.meta["dialogue_wav_path"]` substituindo apenas a trilha `A1` mantendo `V1` intacta; propagar `meta["crop"]`, `meta["corners"]` e `z_hint` ordenado (`V2`, `V3`, `V4`) |
| EDITAR | `vf-core/src/vf_core/__init__.py` | Reexportar `load_workspace_env`, `KdenliveCropSpec`, `KdenliveCornersSpec` |
| EDITAR | `tools/vf_studio_setup.py` | Garantir em `register_mcps()` que todos os MCPs selecionados (incluindo `"vf-cut"` no padrão) sejam gravados e validados no JSON final (fail-closed `SetupError("missing_registered_mcp")`) |
| EDITAR | `vf-core/tests/test_core_phase2_kdenlive_and_melt.py` | Travar ausência de `internal_added` em filtros de clipe/ganho ativo; testar `load_workspace_env`; adicionar provas reais no `melt.exe` para `crop` (split-screen sem vazamento) e `frei0r.c0rners` (2.5D) |
| EDITAR | `vf-core/tests/test_core_phase4_envelope.py` | Testar deduplicação de bin asset em loop, `dialogue_wav_path` na `A1` mantendo `V1` multi-corte, e propagação de `crop`/`corners`/`z_hint` |
| EDITAR | `vf-core/tests/test_studio_setup.py` | Asserção explícita garantindo `"vf-cut"` presente em `opencode.json` em `register_mcps()` e `create_quick_test()` |
| NÃO TOCAR | `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-audio/*` | Pacotes irmãos tratados nas fases seguintes |

**Contratos e Invariantes:**

* **`vf-core/src/vf_core/env.py`:** `load_workspace_env(search_from: Path | None = None) -> list[str]` procura `.env` em `Path.cwd()` e subindo até 4 níveis de `search_from` (ou `Path(__file__).resolve()`), faz parse `KEY=VALUE` removendo aspas externas e ignorando comentários `#`, preenche `os.environ[key]` apenas se ausente/vazia e retorna somente os nomes das chaves carregadas (nunca valores).
* **XML nativo Kdenlive 26.08.2 (`vf-core/src/vf_core/kdenlive.py`):**
* `internal_added="237"` é permitido **apenas** nos 3 filtros mixer desabilitados (`disable="1"`), nos filtros master (`disable="1"`), nas `<transition>` de sequência e em `avfilter.subtitles`.
* Todos os filtros editáveis de clipe e de ganho ativo de trilha **NUNCA** emitem `internal_added`.
* `qtblend`: sem `in`/`out` na tag `<filter>`, com propriedades `rotate_center="0"`, `mlt_service="qtblend"`, `kdenlive_id="qtblend"`, `compositing="0"`, `distort="0"`, `rect` com opacidade `%.6f`, `rotate_anchor`, `rotation` e `kdenlive:collapsed="0"`.
* `volume` (clipe e trilha ativa): `window="75"`, `max_gain="20dB"`, `channel_mask="-1"`, `mlt_service="volume"`, `kdenlive_id="volume"`, `level`, `kdenlive:collapsed="0"`.
* `fadein`/`fadeout` de áudio: `window="75"`, `max_gain="20dB"`, `channel_mask="-1"`, `mlt_service="volume"`, `kdenlive_id="fadein"`/`"fadeout"`, `gain="0"`, `end="1"` (ou `gain="1"`, `end="0"` no fadeout) com `in`/`out` no tempo da fonte.
* `KdenliveCropSpec(BaseModel)` (`extra="forbid"`): `left: int = Field(default=0, ge=0)`, `right: int = Field(default=0, ge=0)`, `top: int = Field(default=0, ge=0)`, `bottom: int = Field(default=0, ge=0)` — emitido como `<filter><property name="mlt_service">crop</property><property name="kdenlive_id">crop</property><property name="left">...</property><property name="right">...</property><property name="top">...</property><property name="bottom">...</property><property name="center">0</property><property name="use_profile">0</property><property name="kdenlive:collapsed">0</property></filter>` **antes** de `qtblend`.
* `KdenliveCornersSpec(BaseModel)` (`extra="forbid"`): `tl_x: float`, `tl_y: float`, `tr_x: float`, `tr_y: float`, `br_x: float`, `br_y: float`, `bl_x: float`, `bl_y: float` (todos `[0.0, 1.0]`), `feather: float = Field(default=0.0, ge=0.0, le=1.0)` — emitido como filtro `mlt_service="frei0r.c0rners"`, `kdenlive_id="frei0r.c0rners"` com propriedades `"0"`..`"7"` (coordenadas), `"8"="0.333333"`, `"9"="0.333333"`, `"10"="0"`, `"11"=f"{feather:.6f}"`, `kdenlive:collapsed="0"` **antes** de `qtblend`.


* **`vf-core/src/vf_core/envelope.py`:**
* Deduplicação de bin: chave `(asset.kind, Path(asset.path).expanduser().resolve().as_posix())` reutiliza o mesmo `asset_id` do bin em múltiplos `KdenliveClipItem` (ex.: 4 loops da mesma música viram 1 item no Project Bin).
* Quando `manifest.stage == "audio"` e `manifest.meta.get("dialogue_wav_path")` apontar para um WAV existente: adiciona o WAV como asset de áudio no bin e substitui os clipes de `A1` por 1 clipe contínuo `[0, total_video_frames)` apontando para esse WAV (`av_group_key=""`), preservando **100% dos cortes de vídeo em `V1**` e `0` `.mp4` gerado.
* Ordenação determinística de trilhas de vídeo em `envelope.py`: entradas de `broll` e `motion` ordenadas por `(entry.z_hint, entry.start_sec)`, garantindo `V1` (base) < `V2` (B-roll `z_hint=10`) < `V3` (motion/letreiro `z_hint=20`) < `V4` (apresentador recortado `z_hint=30`).



**Passos (ordem estrita):**

1. Ler os 7 arquivos listados em `LER`.
2. Criar `vf-core/src/vf_core/env.py` e editar `vf-core/src/vf_core/{kdenlive,envelope,__init__}.py`.
3. Editar `tools/vf_studio_setup.py` garantindo registro e validação fail-closed de todos os MCPs esperados (incluindo `"vf-cut"`).
4. Atualizar `test_core_phase2_kdenlive_and_melt.py` (incluindo testes reais no `melt.exe` para `crop` em split-screen 720x1280 e `frei0r.c0rners` 2.5D), `test_core_phase4_envelope.py` e `test_studio_setup.py`.

**Edge Cases e Erros Previstos:**

* `dialogue_wav_path` listado em `manifests/audio.json` mas arquivo ausente em disco -> fail-closed `FileNotFoundError("dialogue_wav_missing")`.
* `KdenliveCropSpec(left=0, right=0, top=0, bottom=0)` -> não emitir filtro `crop` vazio.
* `frei0r.c0rners` indisponível em ambiente Linux sem pacote `frei0r` -> `validate_kdenlive_file()` valida o XML normalmente; subteste `melt.exe` de 2.5D verifica disponibilidade de `frei0r.c0rners` em `melt -query filters` antes de rodar assert de pixels.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-core && uv run ruff check src tests && uv run pytest -q`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff` e `0 failed` (com provas reais no `melt.exe` passando no Windows).

## Fase 2: Hotfix `vf-audio` v1.1 — Diálogo `-16 LUFS` Sem Clipping (`normalized_wav`), Ducking Real (`0.40 s`) e SFX Keyless Sem 403 [P0]

### TL;DR

Corrige os 3 bugs reais do `vf-audio`: quando o true peak impede atingir `-16 LUFS` na `A1` só com ganho linear (ex.: `-26.97 LUFS` travado em `+4.43 dB`), gera automaticamente `assets/audio/dialogue_a1_norm.wav` via `normalize_loudness_2pass` (mantendo `V1` intacta e `0` `.mp4`); pré-atenua o WAV da música no disco com ducking em pausas `>= 0.40 s`; e corrige Wikimedia 403 (User-Agent oficial) + adiciona **Internet Archive** keyless para garantir SFX e música mesmo sem chaves de API.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-audio/src/vf_audio/{models,dialogue,ducking,providers,pipeline,mcp_server}.py` | Inspecionar implementação atual completa do `vf-audio` |
| LER | `vf-audio/tests/test_audio_phase{1_providers,2_ducking_and_cues,3_kdenlive_e2e,4_mcp_cli_setup}.py` | Conferir testes atuais |
| EDITAR | `vf-audio/src/vf_audio/__init__.py` e `vf-audio/pyproject.toml` | Atualizar versão para `"1.1.0"` |
| EDITAR | `vf-audio/src/vf_audio/models.py` | Adicionar `"archive"` em `AudioProvider`, `DialogueNormMode = Literal["auto", "track_gain", "normalized_wav"]`, e campos `dialogue_mode_used: str = ""` e `dialogue_wav_path: str = ""` em `AudioApplyResult` |
| EDITAR | `vf-audio/src/vf_audio/dialogue.py` | Implementar `build_normalized_dialogue_wav(base_timeline, dest_wav_path, *, target_lufs=-16.0, true_peak_dbtp=-1.5)` costurando apenas o áudio (`-vn`) de todos os clipes da `A1` em sincronia exata de frames + `normalize_loudness_2pass()` |
| EDITAR | `vf-audio/src/vf_audio/ducking.py` | Alterar defaults para `merge_pause_sec=0.40`, `ramp_down_sec=0.18`, `ramp_up_sec=0.45` |
| EDITAR | `vf-audio/src/vf_audio/providers.py` | Chamar `load_workspace_env()`, usar User-Agent Wikimedia-compliant (`VFStudio/2.0 ([https://github.com/ticosanjr/vf-studio](https://github.com/ticosanjr/vf-studio); contact@bernardes.ai) httpx`) + header `Api-User-Agent`, corrigir Wikimedia com `filetype:audio`, adicionar provedor keyless `archive` (Internet Archive `mediatype:audio`, licenças `publicdomain`/`zero`/`by`), e fallback automático de token curto (`whoosh`, `click`, `bell`, `chime`) para SFX |
| EDITAR | `vf-audio/src/vf_audio/pipeline.py` | Em `apply_audio_project()`: (1) se `dialogue_mode == "normalized_wav"` ou (`dialogue_mode == "auto"` e `target_lufs - (measured_lufs + linear_gain) > 1.5`), gerar `assets/audio/dialogue_a1_norm.wav` (`-16.0 LUFS / -1.5 dBTP`) e gravar `meta["dialogue_wav_path"]` em `manifests/audio.json` (zerando `dialogue_gain_db` na trilha); (2) pré-atenuar música WAV para `-16 + base_gain_db` (`-34 LUFS` default) e aplicar keyframes relativos `0 dB` / `duck_gain_db - base_gain_db` (`-12 dB`) |
| EDITAR | `vf-audio/src/vf_audio/mcp_server.py` e `cli.py` | Expor `dialogue_mode: Literal["auto", "track_gain", "normalized_wav"] = "auto"` em `audio_apply` e `--dialogue-mode` no CLI |
| EDITAR | `vf-audio/tests/test_audio_phase{1_providers,2_ducking_and_cues,3_kdenlive_e2e,4_mcp_cli_setup}.py` | Validar User-Agent Wikimedia, provedor keyless `archive`, fallback de token curto SFX, `dialogue_mode="auto"` ativando `dialogue_a1_norm.wav` num vídeo `-27 LUFS` com pico alto, WAV de música pré-atenuado (`<= -28 LUFS`), ducking real em pausa de `0.6 s` no `melt.exe` e 1 único bin asset para música em loop |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-broll/*` | Pacotes irmãos congelados nesta fase |

**Contratos e Invariantes:**

* **`USER_AGENT` em `providers.py`:** `"VFStudio/2.0 ([https://github.com/ticosanjr/vf-studio](https://github.com/ticosanjr/vf-studio); contact@bernardes.ai) httpx"` enviado em `User-Agent` e `Api-User-Agent`.
* **`build_normalized_dialogue_wav(base_timeline, dest_wav_path, *, target_lufs=-16.0, true_peak_dbtp=-1.5) -> dict[str, Any]`:**
* Itera os clipes da `A1` de `base_timeline` em ordem de `timeline_in_frame`, insere silêncio exato para eventuais gaps, extrai cada trecho de áudio (`-vn`, `48000 Hz`, estéreo, `pcm_s16le`) em blocos (`<= 16` clipes por invocação FFmpeg para não estourar limite de linha de comando Windows), concatena e normaliza via `vf_core.audio.normalize_loudness_2pass()` gravando atomicamente em `dest_wav_path`.
* Valida via `probe_media(dest_wav_path)` que `abs(wav_duration - expected_duration) <= 0.25 s`.


* **Música pré-atenuada + ducking real:** `assets/audio/<uid>.wav` recebe normalização `-16 LUFS` + ganho linear `base_gain_db` (default `-18 dB` -> `-34 LUFS`). Keyframes de ducking no XML operam em valores relativos (`0.0 dB` nas pausas `>= 0.40 s`, `duck_gain_db - base_gain_db` = `-12.0 dB` durante a fala).

**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Atualizar `vf-audio/pyproject.toml`, `src/vf_audio/{__init__,models,dialogue,ducking,providers,pipeline,mcp_server,cli}.py`.
3. Atualizar os 4 arquivos de teste de `vf-audio` cobrindo todas as correções com provas reais de FFmpeg e `melt.exe`.

**Edge Cases e Erros Previstos:**

* Vídeo com pico de `-2.0 dBTP` e fala a `-27 LUFS` (`raw_gain=+11`, `peak_headroom=+0.5`) em `dialogue_mode="auto"` -> aciona `dialogue_a1_norm.wav`, atingindo `-16.0 ± 1.0 LUFS` e `TP <= -1.5 dBTP` sem clipping e com `0` `.mp4`.
* Vídeo com `dialogue_mode="track_gain"` -> preserva estritamente os clipes originais em `A1` aplicando apenas `gain_db` na trilha.
* Query SFX multi-palavra retornando `0` em Openverse/Wikimedia/Archive -> tenta fallback com 1º token (`"whoosh"`, `"click"`, `"pop"`, `"bell"`) antes de retornar lista vazia.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-audio && uv run ruff check src tests && uv run pytest -q && uv run vf-audio health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-audio health` retornando `"ok": true`.

## Fase 3: Hotfix `vf-broll` v1.1 — Cover-Crop Full-Frame, Densidade `1 Vídeo + 1 Imagem / 45 s` e Vídeos Keyless Sem 403 [P0]

### TL;DR

Corrige todos os problemas reais do `vf-broll`: User-Agent Wikimedia-compliant + `prop=imageinfo` + `filetype:video`, adiciona provedores keyless de vídeo (**Internet Archive** e **NASA Images/Video**) + `.env`, aplica *cover-crop* full-frame (`ImageOps.fit` `1.20x` Lanczos) em toda imagem para preencher 100% da tela com Ken Burns visível, e gera slots pareados garantindo **pelo menos 1 vídeo e 1 imagem para cada 45 segundos** do vídeo editado.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-broll/src/vf_broll/{models,providers,slot_selector,pipeline,mcp_server,cli}.py` | Inspecionar implementação atual completa do `vf-broll` |
| LER | `vf-broll/tests/test_broll_phase{1_providers_and_motion,2_kdenlive_e2e,3_mcp_cli_setup}.py` | Conferir testes atuais |
| EDITAR | `vf-broll/pyproject.toml` e `vf-broll/src/vf_broll/__init__.py` | Atualizar versão para `"1.1.0"` |
| EDITAR | `vf-broll/src/vf_broll/models.py` | Adicionar `"archive"` e `"nasa"` em `BrollProvider` e `suggested_motion: KenBurnsMotion = "zoom_in"` em `BrollSlotSuggestion` |
| EDITAR | `vf-broll/src/vf_broll/providers.py` | Chamar `load_workspace_env()`, corrigir Wikimedia (`User-Agent` + `Api-User-Agent` conformes, `prop=imageinfo`, `filetype:video`), adicionar `_archive_video_candidates()` (Internet Archive MP4 CC0/PD `<= 60 MB`) e `_nasa_video_candidates()` (`[https://images-api.nasa.gov/search?media_type=video](https://images-api.nasa.gov/search?media_type=video)`, domínio público), e fallback de query curta |
| EDITAR | `vf-broll/src/vf_broll/slot_selector.py` | Implementar `density_sec: float = 45.0` e `pair_video_and_image: bool = True`: para cada janela de `45 s`, gera **1 slot `"video"` e 1 slot `"image"**` (mínimo 1 de cada em vídeos `< 45 s`), alternando `suggested_motion` (`zoom_in`, `pan_left`, `zoom_out`, `pan_right`) |
| EDITAR | `vf-broll/src/vf_broll/pipeline.py` | Preparar toda imagem via `_prepare_cover_image()` (`ImageOps.exif_transpose` + `ImageOps.fit` para `1.20x` do canvas em `assets/broll/<asset_id>.png`) para eliminar bordas laterais/imagens pequenas no meio da tela |
| EDITAR | `vf-broll/src/vf_broll/mcp_server.py` e `cli.py` | Atualizar defaults de `broll_suggest_slots` (`max_slots=0`, `density_sec=45.0`, `pair_video_and_image=True`) |
| EDITAR | `vf-broll/tests/test_broll_phase{1_providers_and_motion,2_kdenlive_e2e,3_mcp_cli_setup}.py` | Validar User-Agent Wikimedia, `archive` + `nasa` via `MockTransport`, regra `>= 1 vídeo + 1 imagem / 45 s` (ex.: `900 s` -> `>= 20` vídeos + `>= 20` imagens), cover-crop 100% full-frame de imagem vertical `736x1472` no `melt.exe` (zero barras pretas nas bordas) e ausência de `internal_added` nos filtros `qtblend` |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-audio/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **Densidade em `slot_selector.py::suggest_broll_slots(transcript, *, max_slots=0, min_gap_sec=10.0, slot_duration_sec=4.0, skip_initial_sec=2.0, density_sec=45.0, pair_video_and_image=True)`:**
* Calcula `window_count = max(1, int(math.floor(duration / density_sec)))` quando `duration >= density_sec`, senão `1`.
* Para cada janela `w` em `0..window_count-1`: seleciona 1 slot `"video"` na 1ª metade da janela e 1 slot `"image"` na 2ª metade da janela (respeitando `min_gap_sec`, buscando a sentença mais rica de cada metade ou ancorando no centro da metade se a fala estiver contínua), garantindo `video_slots >= window_count` e `image_slots >= window_count` quando `max_slots == 0`.
* Se `max_slots > 0`, trunca mantendo equilíbrio vídeo/imagem ao longo de todo o vídeo.


* **Cover-crop em `pipeline.py::_prepare_cover_image`:** garante dimensões pares `int(round(canvas_w * 1.20))` × `int(round(canvas_h * 1.20))` (ex.: `2304x1296` em 16:9, `1296x2304` em 9:16), sempre RGB sem transparência quebrada, gravado atomicamente em `output_dir / "assets" / "broll" / f"{asset_id}.png"`.
* **Cascata de vídeo keyless:** `pexels` -> `pixabay` -> `archive` -> `nasa` -> `wikimedia` -> `local`.

**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Editar `vf-broll/pyproject.toml` e `vf-broll/src/vf_broll/{__init__,models,providers,slot_selector,pipeline,mcp_server,cli}.py`.
3. Atualizar os 3 arquivos de teste de `vf-broll` incluindo prova real no `melt.exe` de imagem vertical `736x1472` cobrindo 100% do canvas `1280x720` sem barras pretas e se movendo em `qtblend`.

**Edge Cases e Erros Previstos:**

* Vídeo curto (`20 s`) -> `window_count = 1`, retorna `1` slot `"video"` + `1` slot `"image"` dentro de `[2.0, 20.0]` sem sobreposição.
* Imagem com orientação EXIF rotacionada -> corrigida por `ImageOps.exif_transpose` antes do `fit`.
* Vídeo B-roll baixado de Internet Archive/NASA com áudio -> `envelope.py` monta em trilha `V2` com `hide="audio"` e `set.test_audio="1"`, garantindo que nunca vaze áudio do B-roll por cima do apresentador.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-broll && uv run ruff check src tests && uv run pytest -q && uv run vf-broll health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-broll health` retornando `"ok": true`.

## Fase 4: Hotfix `vf-captions` v1.1.1 — Alinhador CTC Vetorizado GPU Real + Ativação no Registry [P0]

### TL;DR

Substitui o Viterbi lento em loop Python de `vf-captions/aligner.py` por Viterbi vetorizado NumPy com pad `0.15 s`, normalização PT-BR de números/acentos, delimitador `|` e cache em disco, configura `pytorch-cu128` em `vf-captions/pyproject.toml` e ativa `extras: ["asr", "align"]` no `mcp_registry.json` para que o alinhamento fonético rode de fato na RTX 3060.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-cut/src/vf_cut/aligner.py` | Referência do Viterbi vetorizado NumPy e normalização PT-BR (somente leitura; proibido importar `vf_cut`) |
| LER | `vf-captions/pyproject.toml` | Conferir `sources` e `optional-dependencies` |
| LER | `vf-captions/src/vf_captions/{aligner,chunker,models,pipeline,mcp_server}.py` | Inspecionar integração atual do alinhador |
| LER | `mcp_registry.json` | Conferir extras de `vf-captions` |
| LER | `vf-core/tests/test_studio_setup.py` | Conferir asserções de extras no registry |
| EDITAR | `vf-captions/pyproject.toml` | Atualizar versão para `"1.1.1"`, adicionar `[[tool.uv.index]] pytorch-cu128` (`explicit = true`) e `torch = { index = "pytorch-cu128" }` em `[tool.uv.sources]` |
| EDITAR | `vf-captions/src/vf_captions/__init__.py` | Atualizar `__version__ = "1.1.1"` |
| EDITAR | `vf-captions/src/vf_captions/aligner.py` | Implementar Viterbi vetorizado NumPy, `ALIGNER_PAD_SEC = 0.15`, normalização PT-BR de dígitos e acentos, delimitador ` |
| EDITAR | `vf-captions/src/vf_captions/{models,chunker,pipeline,mcp_server}.py` | Expor `alignment_reason` em `CaptionGenerateResult`, `aligner` em `captions_health`, e quando `alignment_applied=True` usar `max_sentence_tail_expand_sec=0.12` + `effective_tail_linger=min(tail_linger_sec, 0.14)` |
| EDITAR | `mcp_registry.json` e `vf-core/tests/test_studio_setup.py` | Atualizar `extras` de `vf-captions` para `["asr", "align"]` em `packages` e `mcps` |
| EDITAR | `vf-captions/tests/test_captions_sync_fix.py` | Adicionar testes do Viterbi vetorizado (números `"2026"`, `"30%"`, acentos `"ação público"`, delimitador ` |
| NÃO TOCAR | `vf-cut/*`, `vf-broll/*`, `vf-audio/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **Isolamento AST:** `0` imports de `vf_cut` em `vf-captions/src/vf_captions/`.
* **Sem `AutoProcessor`/`pyctcdecode`/`kenlm`:** monta `Wav2Vec2Processor(feature_extractor=Wav2Vec2FeatureExtractor.from_pretrained(...), tokenizer=Wav2Vec2CTCTokenizer.from_pretrained(...))` e move inputs para o device real do modelo.
* **Cache em disco:** chave SHA-256 de `(model_id, round(source_start, 3), round(source_end, 3), text)` gravada atomicamente em `cache_dir / "aligned_captions_cache.json"`.

**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Editar `vf-captions/pyproject.toml` e `vf-captions/src/vf_captions/{__init__,aligner,models,chunker,pipeline,mcp_server}.py`.
3. Editar `mcp_registry.json` e `vf-core/tests/test_studio_setup.py`.
4. Atualizar `vf-captions/tests/test_captions_sync_fix.py`.

**Edge Cases e Erros Previstos:**

* Palavra só pontuação (`"..."`, `"—"`) -> interpolada entre vizinhas sem falhar o Viterbi.
* CUDA OOM -> fallback único para CPU com `device_used="cpu"`.
* Cache JSON corrompido -> ignorado sem falhar, sobrescrito atomicamente ao final.

**Validação (PASS/FAIL):**

* **Comando:** `(cd vf-core && uv run ruff check src tests && uv run pytest -q) && (cd vf-captions && uv sync --group dev --extra asr --extra align && uv run ruff check src tests && uv run pytest -q && uv run vf-captions health)`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-captions health` retornando `"ok": true` e `"aligner": {"ok": true, ...}`.

## Fase 5: Criar `vf-shorts` v1.0 — Core (`hook_selector`, `face_tracker` OpenCV) e Pipeline 9:16 (`FULL_FACE` + `SPLIT_SCREEN`) [P0]

### TL;DR

Cria o pacote irmão **`vf-shorts` v1.0.0** (sem PyTorch duplicado; usa `opencv-python-headless` offline), selecionando 3–5 ganchos virais (`25–55 s`), rastreando o rosto do apresentador com deadzone + EMA (`<= 25` keyframes `qtblend`), fatiando `BaseTimeline` + `EditedTranscript` para pasta-envelope 9:16 própria do Short e montando projetos `full_face` e `split_screen` comprovados via `melt.exe`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-core/src/vf_core/{kdenlive,envelope,transcript,melt}.py` | Usar `KdenliveCropSpec`, `BaseTimeline`, `compile_envelope_kdenlive`, `resolve_transcript`, `render_kdenlive_mp4` |
| LER | `vf-broll/pyproject.toml` | Espelhar configuração `hatchling`, `ruff`, `pytest` |
| CRIAR | `vf-shorts/pyproject.toml` | Pacote `vf-shorts` (`fastmcp>=2.12,<3`, `numpy>=1.26`, `opencv-python-headless>=4.10`, `pillow>=10`, `pydantic>=2.8`, `vf-core` editável `../vf-core`; dev `pytest`, `ruff`) |
| CRIAR | `vf-shorts/src/vf_shorts/__init__.py` | Exportar `__version__ = "1.0.0"` |
| CRIAR | `vf-shorts/src/vf_shorts/models.py` | Schemas `ConfigDict(extra="forbid")`: `ShortLayout`, `ShortHookCandidate`, `FaceTrackPoint`, `ShortCreateResult` |
| CRIAR | `vf-shorts/src/vf_shorts/hook_selector.py` | `suggest_short_hooks()` selecionando `>= 3` ganchos não sobrepostos (`25–55 s`, frases completas, score transparente e `recommended_layout`) |
| CRIAR | `vf-shorts/src/vf_shorts/face_tracker.py` | `track_speaker_centers()` (OpenCV Haar embutido em `cv2.data.haarcascades`, amostragem `2 fps` via FFmpeg) e `build_smoothed_crop_keyframes()` (deadzone `9%`, EMA `0.25`, cap `<= 25` keyframes) |
| CRIAR | `vf-shorts/src/vf_shorts/pipeline.py` | `slice_base_timeline()`, `slice_edited_transcript()`, `create_short_project()` (zero `.mp4` automático) e `render_short_kdenlive()` (opt-in via `melt.exe`) |
| CRIAR | `vf-shorts/tests/test_shorts_phase1_hooks_and_tracker.py` | Testes de isolamento AST, `suggest_short_hooks`, suavização/deadzone/cap `<= 25` keyframes e execução real do tracker |
| CRIAR | `vf-shorts/tests/test_shorts_phase2_kdenlive_e2e.py` | Testes E2E reais com FFmpeg + `melt.exe` provando `full_face` 9:16 e `split_screen` (metade superior azul + metade inferior verde + `.ass` 9:16, sem vazamento entre metades e `0` `.mp4` automático) |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-audio/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **Isolamento AST:** `vf-shorts/src/vf_shorts/` importa apenas stdlib, `cv2`, `numpy`, `PIL`, `pydantic`, `fastmcp` e `vf_core`.
* **`slice_base_timeline(base, start_sec, end_sec, *, target_width=1080, target_height=1920)`:** recorta todos os clipes de `V1`/`A1` que intersectam `[start_frame, end_frame)` reindexando `timeline_in_frame` a partir de `0` (mantendo `source_in_frame` real no vídeo bruto — modo `2b` sem MP4 intermediário).
* **`slice_edited_transcript(transcript, start_sec, end_sec, *, target_width=1080, target_height=1920)`:** desloca `edited_start_sec`/`edited_end_sec` por `-start_sec` preservando `source_start_sec`/`source_end_sec` (compatível com alinhador CTC do `vf-captions` direto no Short).
* **`create_short_project(...)`:**
* `layout == "full_face"`: `V1` com `qtblend` cover (`1080x1920`) seguindo `5..25` keyframes suavizados do `face_tracker`.
* `layout == "split_screen"`: `top_h = int(round(target_height * split_ratio))` (par), `bottom_h = target_height - top_h`. `V1` (apresentador) aplica `KdenliveCropSpec` + `qtblend` restrito ao retângulo superior `(0, 0, target_width, top_h)`; `V2` (metade inferior) recebe `bottom_media_path` (imagem cover-cropped `target_width x bottom_h` ou vídeo B-roll/tela) ou segunda instância do vídeo original recortada para `(0, top_h, target_width, bottom_h)` quando `bottom_media_path is None`.
* Grava em `output_dir / short_name/`: `<short_name>_base_timeline.json`, `<short_name>_edited_transcript.json`, `<short_name>_job_state.json` e `<short_name>.kdenlive`. Zero `.mp4` gerado.



**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Criar `vf-shorts/pyproject.toml` e `vf-shorts/src/vf_shorts/{__init__,models,hook_selector,face_tracker,pipeline}.py`.
3. Criar `test_shorts_phase1_hooks_and_tracker.py` e `test_shorts_phase2_kdenlive_e2e.py` (com render real no `melt.exe` validando pixels da metade superior e inferior do split-screen e dimensões `720x1280`).

**Edge Cases e Erros Previstos:**

* Vídeo `< 25 s` em `suggest_short_hooks` -> aceita janela única se `>= 8.0 s`, senão `[]`.
* `bottom_media_path` inexistente -> `FileNotFoundError("short_bottom_media_missing")`.
* `end_sec <= start_sec` ou `start_sec >= edited_duration_sec` -> `ValueError("invalid_short_bounds")`.
* Rosto ausente por vários segundos -> mantém último `anchor_cx` estável sem salto.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-shorts && uv sync --group dev && uv run ruff check src tests && uv run pytest -q`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff` e `0 failed` (com prova real de split-screen no `melt.exe` passando no Windows).

## Fase 6: `vf-shorts` — MCP (4 Tools), CLI, `setup_local.py`, Wrappers e `AGENTS.md` [P1]

### TL;DR

Expõe as 4 tools MCP (`shorts_health`, `shorts_suggest_hooks`, `shorts_create`, `shorts_render`) e o CLI do `vf-shorts`, cria `setup_local.py`, wrappers `.bat`, `AGENTS.md` (`<= 60` linhas) e `README.md`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-shorts/src/vf_shorts/{models,hook_selector,pipeline}.py` | Conectar tools MCP e CLI |
| LER | `vf-audio/src/vf_audio/{mcp_server,cli,setup_local}.py` | Espelhar padrão de `@tool_guard`, CLI e registro local |
| LER | `vf-audio/instalar_vf_audio.bat` e `preparar_pasta_vf_audio.bat` | Espelhar wrappers Windows |
| CRIAR | `vf-shorts/src/vf_shorts/mcp_server.py` | FastMCP stdio (`vf-shorts`) com 4 tools + `@tool_guard` |
| CRIAR | `vf-shorts/src/vf_shorts/cli.py` | CLI `vf-shorts` (`health`, `suggest-hooks`, `create`, `render`) |
| CRIAR | `vf-shorts/src/vf_shorts/setup_local.py` | Registro local seguro de `"vf-shorts"` em `<TARGET_DIR>/opencode.json` |
| CRIAR | `vf-shorts/instalar_vf_shorts.bat` e `preparar_pasta_vf_shorts.bat` | Wrappers do instalador unificado |
| CRIAR | `vf-shorts/AGENTS.md` e `vf-shorts/README.md` | Playbook (`<= 60` linhas) e documentação |
| CRIAR | `vf-shorts/tests/test_shorts_phase3_mcp_cli_setup.py` | Testes das 4 tools MCP, CLI `vf-shorts health`, `setup_local.py` isolado (`HOME` + `USERPROFILE`), wrappers `.bat` e `AGENTS.md <= 60` linhas |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-audio/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **4 Tools MCP:**
1. `shorts_health(work_dir: str = "") -> dict[str, Any]`
2. `shorts_suggest_hooks(job_state_path: str = "", video_path: str = "", transcript_path: str = "", max_hooks: int = 5, min_duration_sec: float = 25.0, max_duration_sec: float = 55.0) -> dict[str, Any]`
3. `shorts_create(output_dir: str, start_sec: float, end_sec: float, job_state_path: str = "", video_path: str = "", transcript_path: str = "", layout: Literal["full_face", "split_screen"] = "full_face", bottom_media_path: str = "", bottom_media_start_sec: float = 0.0, subtitle_ass_path: str = "", track_face: bool = True, split_ratio: float = 0.50, short_name: str = "short_01") -> dict[str, Any]`
4. `shorts_render(kdenlive_path: str, output_mp4_path: str = "", mode: Literal["preview", "final"] = "final", use_nvenc: bool = True, auto_suffix_if_locked: bool = True) -> dict[str, Any]`



**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Criar `vf-shorts/src/vf_shorts/{mcp_server,cli,setup_local}.py`, wrappers `.bat`, `AGENTS.md` (`<= 60` linhas) e `README.md`.
3. Criar `vf-shorts/tests/test_shorts_phase3_mcp_cli_setup.py`.

**Edge Cases e Erros Previstos:**

* `shorts_create` sem `job_state_path` nem `video_path` -> `{"ok": False, "error_code": "missing_short_input", ...}`.
* `setup_local.py` em config global -> `SetupError("global_config_forbidden")`.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-shorts && uv run ruff check src tests && uv run pytest -q && uv run vf-shorts health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff` e `0 failed` e `vf-shorts health` retornando `"ok": true`.

## Fase 7: Criar `vf-motion` v1.0 — Templates Web Animation (Alfa Real `VP9 yuva420p`), Captura Web, 2.5D e Texto Atrás do Apresentador [P0]

### TL;DR

Cria o pacote irmão **`vf-motion` v1.0.0** com 6 templates HTML/CSS/JS parametrizados renderizados frame-a-frame via Edge/Chrome local (`playwright` sem baixar Chromium extra) em `WebM VP9 yuva420p` com **canal alfa real**, captura de URL web com scroll suave, helper 2.5D (`KdenliveCornersSpec`) e segmentador local de pessoa para o efeito **Texto Atrás do Apresentador** (recortando apenas a janela de 3–5 s do letreiro).

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-core/src/vf_core/{browser,ffmpeg,kdenlive}.py` | Usar `find_windows_browser`, `run_ffmpeg_safe`, `probe_media`, `KdenliveCornersSpec` |
| LER | `vf-broll/pyproject.toml` | Espelhar configuração `hatchling`, `ruff`, `pytest` |
| CRIAR | `vf-motion/pyproject.toml` | Pacote `vf-motion` (`fastmcp>=2.12,<3`, `numpy>=1.26`, `pillow>=10`, `playwright>=1.48`, `pydantic>=2.8`, `vf-core` editável `../vf-core`; extra `matte = ["onnxruntime>=1.19", "rembg>=2.0"]`; dev `pytest`, `ruff`) |
| CRIAR | `vf-motion/src/vf_motion/__init__.py` | Exportar `__version__ = "1.0.0"` |
| CRIAR | `vf-motion/src/vf_motion/models.py` | Schemas `ConfigDict(extra="forbid")`: `MotionTemplateKind`, `MotionGraphicSpec`, `WebScrollSpec`, `TextBehindSpec`, `Perspective25DSpec`, `MotionPlacement`, `MotionApplyResult` |
| CRIAR | `vf-motion/src/vf_motion/templates.py` | 6 templates HTML/CSS/JS determinísticos com relógio controlado `window.__vfSetTime(t_sec)` (100% offline, zero CDN): `kpi_counter`, `bar_chart`, `lower_third`, `news_card`, `kinetic_title`, `callout_box` |
| CRIAR | `vf-motion/src/vf_motion/renderer.py` | `render_html_alpha_webm()` (lança `find_windows_browser()` via Playwright, avança `window.__vfSetTime(frame/fps)` frame a frame, captura PNG transparente `omit_background=True` e encoda `libvpx-vp9 -pix_fmt yuva420p` via pipe FFmpeg) + `capture_web_scroll_mp4()` + `perspective_preset_corners()` (2.5D `tilt_left`/`tilt_right`) |
| CRIAR | `vf-motion/src/vf_motion/subject_matte.py` | `render_foreground_alpha_webm()` recortando **apenas** `[start_sec, end_sec]` (`<= 8.0 s`) do vídeo original via `rembg` (`u2net_human_seg`) + feather `1.5 px` na máscara alfa -> `WebM VP9 yuva420p` (import lazy do extra `[matte]`, fail-closed `matte_dependency_missing` se ausente, plugável via `segment_frame_fn` em testes) |
| CRIAR | `vf-motion/tests/test_motion_phase1_templates_and_render.py` | Testes de isolamento AST, validação dos 6 templates (zero URL externa/CDN), prova real de render alfa (`yuva420p` com pixels transparentes + opacos mudando entre `t=0.2 s` e `t=1.2 s` usando Edge/Chrome local), presets 2.5D e `render_foreground_alpha_webm` com `segment_frame_fn` sobre MP4 real |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-audio/*`, `vf-shorts/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **Isolamento AST:** `vf-motion/src/vf_motion/` importa apenas stdlib, `numpy`, `PIL`, `playwright`, `pydantic`, `fastmcp`, `vf_core` e (lazy) `rembg`/`onnxruntime`.
* **Relógio determinístico em `templates.py`:** cada template recebe `params: dict[str, Any]` (`html.escape` em todo texto), declara fundo `background: transparent` e expõe `window.__vfSetTime = function(t) { ... }` (zero dependência de `requestAnimationFrame` em tempo real -> FPS exato, zero frames dropados).
1. `kpi_counter`: `value_from`, `value_to`, `prefix`, `suffix`, `label`, `accent_color` (anima contagem ease-out + card flutuante).
2. `bar_chart`: `title`, `bars: list[{label, value, color?}]` (anima barras crescendo suavemente).
3. `lower_third`: `name`, `role`, `accent_color` (barra lateral animada + entrada/saída suave).
4. `news_card`: `source`, `headline`, `highlight` (card editorial moderno com entrada em slide).
5. `kinetic_title`: `title`, `subtitle`, `accent_color` (título grande para usar sozinho ou atrás do apresentador em `text_behind`).
6. `callout_box`: `badge`, `text`, `position` (`top_right`/`top_left`/`bottom_center`).


* **`render_html_alpha_webm(html_content, output_webm, *, width=1920, height=1080, fps=30, duration_sec=3.0) -> MediaProbe`:**
* Localiza `executable_path = find_windows_browser()` (fail-closed `CoreMediaError(code="browser_not_found")` se `None`).
* Inicia Playwright Chromium apontando para `executable_path` (sem baixar navegador próprio), `viewport={"width": width, "height": height}`, carrega HTML, avança `0..total_frames-1` chamando `page.evaluate("t => window.__vfSetTime(t)", frame / fps)`, captura PNG RGBA `omit_background=True` e envia via stdin pipe para FFmpeg (`-f image2pipe -vcodec png -r {fps} -i - -c:v libvpx-vp9 -pix_fmt yuva420p -auto-alt-ref 0 -b:v 0 -crf 30`) em arquivo `.tmp.<uuid>.webm` + `os.replace()`.
* Valida via `probe_media()` que `has_video is True` e `pix_fmt == "yuva420p"`.


* **`subject_matte.py::render_foreground_alpha_webm(source_video, source_start_sec, duration_sec, output_webm, *, fps=30, max_duration_sec=8.0, feather_px=1.5, segment_frame_fn=None)`:**
* Rejeita `duration_sec > max_duration_sec` com `ValueError("matte_window_too_long")` (impede travamento rodando segmentação em vídeo longo inteiro).
* Extrai frames da janela exata via FFmpeg, gera máscara alfa (via `segment_frame_fn` ou `rembg.new_session("u2net_human_seg")` com feather gaussiano), aplica na imagem RGBA e encoda `WebM VP9 yuva420p` atômico.



**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Criar `vf-motion/pyproject.toml` e `vf-motion/src/vf_motion/{__init__,models,templates,renderer,subject_matte}.py`.
3. Criar `vf-motion/tests/test_motion_phase1_templates_and_render.py` comprovando: zero CDN nos 6 templates, escape XSS, render real de `kpi_counter` com canal alfa real (`yuva420p`, pixels com `alpha == 0` no fundo e `alpha > 200` no card, mudando entre `t=0.2 s` e `t=1.2 s`, pulando apenas o subteste de browser se `find_windows_browser() is None`), presets 2.5D e `render_foreground_alpha_webm` com `segment_frame_fn` em MP4 real.

**Edge Cases e Erros Previstos:**

* `duration_sec > 8.0` em `render_foreground_alpha_webm` -> `ValueError("matte_window_too_long")`.
* Extra `[matte]` ausente e `segment_frame_fn is None` -> `RuntimeError("matte_dependency_missing")`.
* Browser não encontrado -> `CoreMediaError(code="browser_not_found")`.
* `bar_chart` com `bars=[]` -> `ValidationError`.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-motion && uv sync --group dev && uv run ruff check src tests && uv run pytest tests/test_motion_phase1_templates_and_render.py -q`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff` e `0 failed`.

## Fase 8: `vf-motion` — Pipeline Kdenlive-First (`V3`/`V4`, `review_motion.html`), E2E Real `melt.exe`, MCP (5 Tools) e CLI [P1]

### TL;DR

Implementa `vf-motion/src/vf_motion/pipeline.py` (aplicação cumulativa de gráficos Web Animation em `V3`, 2.5D via `corners` e *Texto Atrás do Apresentador* em 3 camadas `V1` fundo + `V3` letreiro + `V4` apresentador recortado, gerando `review_motion.html` e `.kdenlive` sem MP4 automático), comprova composição com transparência real no `melt.exe` e expõe 5 tools MCP + CLI + wrappers + `AGENTS.md`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-core/src/vf_core/{envelope,review,melt}.py` | Usar `upsert_stage_manifest`, `compile_envelope_kdenlive`, `build_review_html`, `render_kdenlive_mp4` |
| LER | `vf-motion/src/vf_motion/{models,templates,renderer,subject_matte}.py` | Conectar pipeline, MCP e CLI |
| LER | `vf-shorts/src/vf_shorts/{mcp_server,cli,setup_local}.py` | Espelhar padrão de `@tool_guard`, CLI e `setup_local.py` |
| CRIAR | `vf-motion/src/vf_motion/pipeline.py` | `apply_motion_project()` (zero `.mp4` automático; gera `manifests/motion.json`, `review_motion.html` e `.kdenlive` cumulativo preservando `cut`/`captions`/`broll`/`audio`) e `render_motion_kdenlive()` (opt-in via `melt.exe`) |
| CRIAR | `vf-motion/src/vf_motion/mcp_server.py` | FastMCP stdio (`vf-motion`) com 5 tools + `@tool_guard` |
| CRIAR | `vf-motion/src/vf_motion/cli.py` | CLI `vf-motion` (`health`, `templates`, `render-graphic`, `apply`, `render`) |
| CRIAR | `vf-motion/src/vf_motion/setup_local.py` | Registro local seguro de `"vf-motion"` em `<TARGET_DIR>/opencode.json` |
| CRIAR | `vf-motion/instalar_vf_motion.bat`, `preparar_pasta_vf_motion.bat`, `AGENTS.md`, `README.md` | Wrappers do instalador unificado, playbook (`<= 60` linhas) e docs |
| CRIAR | `vf-motion/tests/test_motion_phase2_kdenlive_and_mcp.py` | Teste E2E real com FFmpeg + `melt.exe` comprovando gráfico transparente sobre `V1` (fundo azul de `V1` continua visível ao redor do card), efeito 2.5D, 3 camadas do *Texto Atrás*, `review_motion.html`, 5 tools MCP, CLI `vf-motion health`, `setup_local.py` e `AGENTS.md <= 60` linhas |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-audio/*`, `vf-shorts/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **5 Tools MCP em `vf-motion/src/vf_motion/mcp_server.py`:**
1. `motion_health(work_dir: str = "") -> dict[str, Any]` (verifica FFmpeg, `melt_ok`, NVENC, `browser_path`, `playwright_ok`, `matte_ok`, `frei0r_corners_ok`).
2. `motion_templates() -> dict[str, Any]` (lista os 6 templates, parâmetros obrigatórios e exemplos).
3. `motion_render_graphic(output_dir: str, template: str, params: dict[str, Any], duration_sec: float = 3.5, width: int = 1920, height: int = 1080, fps: int = 30, name: str = "graphic_01") -> dict[str, Any]` (gera apenas o asset `WebM VP9 yuva420p` transparente).
4. `motion_apply(output_dir: str, items: list[dict[str, Any]], job_state_path: str = "", video_path: str = "", transcript_path: str = "", generate_review_html: bool = True, project_name: str = "") -> dict[str, Any]` (suporta itens `kind="graphic"` em `z_hint=20`, `kind="perspective_25d"` aplicando `corners` sobre mídia em `z_hint=15`, e `kind="text_behind"` emitindo letreiro em `z_hint=20` + apresentador recortado em `z_hint=30`; zero `.mp4` gerado).
5. `motion_render(kdenlive_path: str, output_mp4_path: str = "", mode: Literal["preview", "final"] = "final", use_nvenc: bool = True, auto_suffix_if_locked: bool = True) -> dict[str, Any]`.



**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Criar `vf-motion/src/vf_motion/{pipeline,mcp_server,cli,setup_local}.py`, wrappers `.bat`, `AGENTS.md` (`<= 60` linhas) e `README.md`.
3. Criar `vf-motion/tests/test_motion_phase2_kdenlive_and_mcp.py` com render real no `melt.exe` comprovando transparência real sobre `V1`, preservação de `cut`/`captions`/`broll`/`audio` no `job_state.json`, `review_motion.html`, 5 tools MCP e CLI `vf-motion health`.

**Edge Cases e Erros Previstos:**

* `motion_apply` com `items=[]` -> `{"ok": False, "error_code": "empty_motion_items", ...}`.
* `motion_apply` com item `text_behind` apontando fora do `BaseTimeline` -> `{"ok": False, "error_code": "motion_out_of_bounds", ...}`.
* `motion_render_graphic` com template desconhecido -> `{"ok": False, "error_code": "unknown_motion_template", ...}`.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-motion && uv run ruff check src tests && uv run pytest -q && uv run vf-motion health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-motion health` retornando `"ok": true`.

## Fase 9: `vf-studio` v2.0.0 — Perfis de MCP, Receitas Oficiais e `/teste-completo` Unificado (1 Longo Completo + 3 Shorts) [P1]

### TL;DR

Finaliza a unificação do workspace **`vf-studio` v2.0.0**: registra todos os 7 pacotes e 6 MCPs em `mcp_registry.json`, adiciona perfis de MCP (`--profile all|youtube|shorts|minimal`) em `tools/vf_studio_setup.py` e `preparar_pasta_vf_studio.bat` (sempre preservando `vf-cut`), cria `.env.example` + receitas `/decupar`, `/youtube`, `/shorts`, e atualiza `/teste-completo` para gerar **1 `.kdenlive` longo final unificado** (com decupagem + `>= 1` vídeo e `1` imagem B-roll por `45 s` + áudio nivelado/ducked/SFX + motion + legendas smart alinhadas) **+ 3 `.kdenlive` de 3 Shorts diferentes**, validando a suíte completa de todo o repositório.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `mcp_registry.json` | Conferir estrutura atual de `packages`, `mcps` e `recipes` |
| LER | `tools/vf_studio_setup.py` | Adicionar suporte a `profiles` (`all`, `youtube`, `shorts`, `minimal`) e instalação de múltiplas receitas |
| LER | `recipes/teste_completo.md` | Atualizar para os 6 MCPs, regra `>= 1 vídeo + 1 imagem / 45 s`, `.kdenlive` final único com tudo e 3 Shorts distintos |
| LER | `instalar_vf_studio.bat` e `preparar_pasta_vf_studio.bat` | Atualizar `taskkill` de todos os 6 MCPs, `--profile` opcional e versão `v2.0.0` |
| LER | `vf-core/tests/test_studio_setup.py` | Atualizar testes do registry, perfis, receitas e contrato de `/teste-completo` |
| LER | `README.md` | Documentar `vf-studio` v2.0.0 completo (7 pacotes, 6 MCPs, perfis, `.env.example` e 4 receitas) |
| CRIAR | `.env.example` | Modelo limpo com chaves gratuitas opcionais (`PEXELS_API_KEY`, `PIXABAY_API_KEY`, `FREESOUND_API_KEY`, `JAMENDO_CLIENT_ID`) |
| CRIAR | `recipes/decupar.md`, `recipes/youtube.md`, `recipes/shorts.md` | Receitas oficiais enxutas para produção diária |
| EDITAR | `recipes/teste_completo.md` | Atualizar receita canônica cobrindo todos os 6 MCPs (`vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`, `vf-motion`, `vf-shorts`), regra `>= 1 vídeo + 1 imagem / 45 s`, **1 `.kdenlive` final unificado** (`<stem>_completo.kdenlive`) com tudo junto e **3 `.kdenlive` de 3 Shorts diferentes** (`short_01`, `short_02`, `short_03`), zero `.mp4` automático |
| EDITAR | `mcp_registry.json` | Registrar os 7 pacotes (`vf-core`, `vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`, `vf-shorts`, `vf-motion`), 6 MCPs, `profiles` (`all`, `youtube`, `shorts`, `minimal`) e 4 `recipes` (`teste-completo`, `decupar`, `youtube`, `shorts`) |
| EDITAR | `tools/vf_studio_setup.py` | Suportar `--profile` em `prepare` e `register_mcps()`, validar inclusão de todos os MCPs do perfil selecionado (sempre contendo `vf-cut`), instalar as 4 receitas em `MCP_GUIDES/` e `.opencode/commands/` e atualizar `TesteRapido/LEIA-ME.txt` |
| EDITAR | `instalar_vf_studio.bat`, `preparar_pasta_vf_studio.bat`, `README.md` | Atualizar para `vf-studio v2.0.0`, `taskkill` dos 6 `*-mcp.exe`, encaminhar `--profile` opcional em `preparar_pasta_vf_studio.bat` |
| EDITAR | `vf-core/tests/test_studio_setup.py` | Validar os 7 pacotes, 6 MCPs, os 4 perfis (`vf-cut` presente em todos), as 4 receitas instaladas em `MCP_GUIDES/` + `.opencode/commands/`, e travar contrato de que `recipes/teste_completo.md` exercita todos os 6 MCPs, exige `45` segundos (`1` vídeo + `1` imagem), `1` `.kdenlive` final unificado (`_completo.kdenlive`) e `3` projetos de Shorts (`short_01`, `short_02`, `short_03`) |
| NÃO TOCAR | `vf-cut/src/*`, `vf-captions/src/*`, `vf-broll/src/*`, `vf-audio/src/*`, `vf-shorts/src/*`, `vf-motion/src/*` | Motores congelados nesta fase |

**Contratos e Invariantes:**

* **`mcp_registry.json` v2.0.0:**
* `packages` (7): `vf-core[asr]`, `vf-cut[align]`, `vf-captions[asr,align]`, `vf-broll[]`, `vf-audio[]`, `vf-shorts[]`, `vf-motion[matte]`.
* `mcps` (6): `vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`, `vf-shorts`, `vf-motion`.
* `profiles`:
* `all`: `["vf-cut", "vf-captions", "vf-broll", "vf-audio", "vf-shorts", "vf-motion"]` (padrão).
* `youtube`: `["vf-cut", "vf-captions", "vf-broll", "vf-audio", "vf-motion"]`.
* `shorts`: `["vf-cut", "vf-captions", "vf-broll", "vf-audio", "vf-shorts"]`.
* `minimal`: `["vf-cut", "vf-captions"]`.


* `recipes`: `teste-completo`, `decupar`, `youtube`, `shorts`.


* **Contrato obrigatório de `recipes/teste_completo.md`:**
1. **Passo 0:** descobre 1 vídeo na pasta raiz (`*.mp4`, `*.mkv`, `*.mov`), cria `teste_completo_out/`.
2. **Etapa 1 (`vf-cut`):** `cut_health` -> `cut_analyze` -> `cut_transcript` -> `cut_plan` (gates + `verify_audio=True`) -> `cut_export(targets=["kdenlive"], output_dir="teste_completo_out")`.
3. **Etapa 2 (`vf-captions`):** `captions_health` -> `captions_suggest_smart` -> `captions_generate(..., caption_mode="smart", smart_hook_preset="opus_punch", preset="editorial_gold", highlight_mode="active_word", align_words="auto")`.
4. **Etapa 3 (`vf-broll`):** `broll_health` -> `broll_suggest_slots(max_slots=0, density_sec=45.0, pair_video_and_image=True)` -> busca e aplica **pelo menos 1 vídeo e 1 imagem para cada 45 segundos** do vídeo editado (com variedade de `zoom_in`, `zoom_out`, `pan_left`, `pan_right` e cover-crop full-frame) -> `broll_apply(..., generate_review_html=True)`.
5. **Etapa 4 (`vf-audio`):** `audio_health` -> `audio_suggest_cues` -> `audio_search` (`1` música + `>= 3` SFX) -> `audio_apply(..., dialogue_mode="auto", normalize_dialogue=True, dialogue_target_lufs=-16.0, base_gain_db=-18.0, duck_gain_db=-30.0, generate_review_html=True)`.
6. **Etapa 5 (`vf-motion` — Compilação Final Unificada do Vídeo Longo):** `motion_health` -> `motion_render_graphic` (pelo menos 1 gráfico `kpi_counter` ou `bar_chart` + 1 `lower_third`) -> `motion_apply(..., project_name="<stem>_completo", generate_review_html=True)` incluindo `>= 1` gráfico Web Animation em `V3`, `1` efeito `perspective_25d` e (se `[matte]` disponível) `1` efeito `text_behind` — gerando **1 único arquivo `.kdenlive` final (`teste_completo_out/<stem>_completo.kdenlive`)** contendo **tudo junto no mesmo projeto**: decupagem (`V1`/`A1`), B-rolls vídeo+imagem (`V2`), motion (`V3`/`V4`), áudio nivelado/ducked/SFX (`A1`/`A2`/`A3`) e legendas smart alinhadas (`.ass`).
7. **Etapa 6 (`vf-shorts` — 3 Projetos `.kdenlive` de 3 Shorts Diferentes):** `shorts_health` -> `shorts_suggest_hooks(max_hooks=5)` -> escolher **3 ganchos distintos** e chamar `shorts_create` 3 vezes gerando `short_01/short_01.kdenlive` (`layout="full_face"`), `short_02/short_02.kdenlive` (`layout="split_screen"` com B-roll da Etapa 3 em `bottom_media_path`) e `short_03/short_03.kdenlive` (`layout="split_screen"` ou `"full_face"`), rodando `captions_generate(..., caption_mode="full", preset="opus_punch", align_words="auto")` sobre o `job_state_path` de cada um dos 3 Shorts (atualizando cada `short_0X.kdenlive` com legendas 9:16).
8. **Etapa 7 (Relatório Final — 0 `.mp4`):** lista o caminho do `.kdenlive` longo unificado (`<stem>_completo.kdenlive`), os 3 projetos `.kdenlive` de Shorts (`short_01`, `short_02`, `short_03`), `review.html`/`review_audio.html`/`review_motion.html`, tabela de licenças/atribuições e estatísticas (quantidade de vídeos/imagens B-roll vs meta `1+1 / 45 s`, status do alinhamento CTC e modo de normalização A1).



**Passos (ordem estrita):**

1. Ler os 6 arquivos listados em `LER`.
2. Criar `.env.example`, `recipes/decupar.md`, `recipes/youtube.md`, `recipes/shorts.md` e atualizar `recipes/teste_completo.md`.
3. Editar `mcp_registry.json`, `tools/vf_studio_setup.py`, `instalar_vf_studio.bat`, `preparar_pasta_vf_studio.bat` e `README.md`.
4. Atualizar `vf-core/tests/test_studio_setup.py`.
5. Executar a validação global nos 7 pacotes do workspace.

**Edge Cases e Erros Previstos:**

* `preparar_pasta_vf_studio.bat "C:\Pasta"` sem `--profile` -> usa `profile="all"` (registrando todos os 6 MCPs, incluindo `vf-cut`).
* `preparar_pasta_vf_studio.bat "C:\Pasta" --profile invalido` -> falha fail-closed com `SetupError("unknown_profile")`.
* Vídeo de teste curto (`< 90 s`) na Etapa 6 -> `shorts_suggest_hooks` gera 3 janelas menores (ou quantas couberem sem sobreposição, avisando explicitamente se o vídeo for curto demais para 3 Shorts distintos).
* `instalar_vf_studio.bat` -> preservar `chcp 65001`, `PYTHONUTF8=1`, `PYTHONIOENCODING=utf-8` e `taskkill` de todos os 6 `*-mcp.exe` sem quebrar os testes v4.2 do `vf-cut`.

**Validação (PASS/FAIL):**

* **Comando:**
```bash
(cd vf-core && uv run ruff check src tests && uv run pytest -q) && (cd vf-cut && uv run ruff check src tests && uv run pytest -q) && (cd vf-captions && uv run ruff check src tests && uv run pytest -q && uv run vf-captions health) && (cd vf-broll && uv run ruff check src tests && uv run pytest -q && uv run vf-broll health) && (cd vf-audio && uv run ruff check src tests && uv run pytest -q && uv run vf-audio health) && (cd vf-shorts && uv run ruff check src tests && uv run pytest -q && uv run vf-shorts health) && (cd vf-motion && uv run ruff check src tests && uv run pytest -q && uv run vf-motion health)

```


* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` nos 7 pacotes (`vf-core`, `vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`, `vf-shorts`, `vf-motion`) e todos os `health` retornando `"ok": true`.
