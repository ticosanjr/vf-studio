## TL;DR

* **Objetivo:** Elevar o `vf-studio` para a `v2.7.0` 100% focado em Kdenlive com acabamento editorial de canal: eliminar micro-clipes órfãos na `V1` em volta de `camera_fx`, eliminar fade duplo em `slide_in_*`, validar `fade_to_black` no `melt.exe`, adicionar guias nativos Kdenlive + `ChannelProfile` (`bernardes_ai`, `canal_principal`) + `YOUTUBE_UPLOAD.md` + `vf-broll apply-review`, implementar `voice_polish` na `A1`, alinhamento acústico de pico nos SFX, playlist multi-trilha musical + ducking adaptativo para `tight`, pacing variável de B-roll (`2.5–5.5 s`), `perspective_25d` polido e anticolisão bidirecional entre legendas e motion graphics.
* **Plano:** 6 fases em ordem sequencial (`Fase 1` -> `Fase 6`).
* **Critério global de pronto:** `ruff check src tests` e `pytest -q` com exit code `0` e `0 failed` nos 7 pacotes (`vf-core`, `vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`, `vf-shorts`, `vf-motion`) + `tools/{configure_apis,vf_studio_setup}.py`, todos os `health` retornando `"ok": true`, zero micro-clipes `< 12` frames na `V1` e provas reais via `melt.exe`.

## Protocolo de Execução (OpenCode | DeepSeek V4.1 Flash 1017)

* Execute 1 fase por sessão limpa, respeitando estritamente a ordem numérica (`Fase 1` -> `Fase 6`).
* Leia SOMENTE os arquivos listados em `LER` e `EDITAR` da fase atual antes de editar.
* **Proibido:** tocar arquivos fora da lista; tocar em `vf-cut/*` (exceto leitura de testes de guarda na Fase 6); criar/estender exportadores DaVinci Resolve, Premiere ou Recut; importar pacotes irmãos em `vf-core` ou importar `vf_cut` em `vf-captions`/`vf-core`; truncar código (`...`, `TODO`, `pass`, placeholders); silenciar exceções; desativar, pular ou enfraquecer testes/linters; adicionar dependências não listadas; implementar síntese procedural de áudio/SFX/música ou mídia fake em `src/`; mockar `ffmpeg`/`ffprobe`/`melt` nos testes de mídia (HTTP em testes unitários usa `httpx.MockTransport`); gerar `.mp4` automaticamente fora das tools `*_render`; escrever a flag NVENC proibida com underscore sob `src/`; tocar no `opencode.json` global (`~/.config/opencode/` ou `%APPDATA%\opencode`).
* **Qualidade obrigatória no escopo tocado:** funções curtas e coesas, *early returns*, DRY, tipagem estrita, remoção de código morto e imports não usados.
* **Circuit Breaker:** Execute a validação exata ao final da fase. Em falha, faça no máximo 2 tentativas de correção focada. Persistindo o erro, PARE imediatamente e retorne: arquivo, linha, causa provável e output bruto do erro.

## Fase 1: `vf-core` v1.6 — Fim dos Micro-Clipes `V1`, Guias Nativos Kdenlive, `ChannelProfile`, `YOUTUBE_UPLOAD.md` e Prova `fade_to_black` [P0]

### TL;DR

Elimina fatias órfãs (`< 0.20 s`) na `V1` ao aplicar `v1_camera_fx`, adiciona suporte a guias nativos em `kdenlive:sequenceproperties.guides`, verifica/padroniza `fade_to_black` no `melt.exe`, cria o sistema de `ChannelProfile` (`channels/bernardes_ai.json`, `channels/canal_principal.json`) e gera `YOUTUBE_UPLOAD.md` com capítulos + créditos linkado no `dashboard.html`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-core/src/vf_core/{contracts,kdenlive,envelope,workspace,cli,__init__}.py` e `vf-core/pyproject.toml` | Inspecionar compilação `V1`, `v1_camera_fx`, `fade_to_black`, `dashboard.html` e CLI atuais |
| LER | `vf-core/tests/{test_core_phase2_kdenlive_and_melt,test_core_phase4_envelope,test_core_phase6_themes_env_workspace}.py` | Conferir asserções de XML Kdenlive, envelope e workspace |
| CRIAR | `vf-core/src/vf_core/profiles.py` | Modelo `ChannelProfile` (`extra="forbid"`, `frozen=True`), presets built-in (`default`, `bernardes_ai`, `canal_principal`), `load_channel_profile()` e `list_channel_profiles()` |
| CRIAR | `channels/bernardes_ai.json`, `channels/canal_principal.json` e `docs/CHANNELS.md` | Perfis JSON prontos por canal e documentação objetiva |
| EDITAR | `vf-core/pyproject.toml` e `vf-core/src/vf_core/__init__.py` | Atualizar versão para `"1.6.0"` e reexportar `KdenliveGuide`, `ChannelProfile`, `load_channel_profile`, `list_channel_profiles`, `build_youtube_upload_md` |
| EDITAR | `vf-core/src/vf_core/contracts.py` | Adicionar `screen_zone: Literal["bottom", "top", "left", "right", "center", "fullscreen", ""] = ""` em `AssetEntry` e `KdenliveGuide(BaseModel)` (`pos: int = Field(ge=0)`, `comment: str = Field(min_length=1)`, `type: int = Field(default=0, ge=0, le=8)`) |
| EDITAR | `vf-core/src/vf_core/kdenlive.py` | (1) Adicionar `guides: list[KdenliveGuide] = Field(default_factory=list)` em `KdenliveProjectSpec` e serializar em `<property name="kdenlive:sequenceproperties.guides">` ordenado por `pos` (deduplicando `(pos, comment)`); (2) auditar os keyframes de `fade_to_black` (garantindo que o último frame do clipe em `V2` fade realmente para `alpha=0` no `melt.exe`, corrigindo timecodes relativos/absolutos se o teste real detectar fade inoperante) |
| EDITAR | `vf-core/src/vf_core/envelope.py` | (1) Ao fatiar clipes da `V1` para `v1_camera_fx`, aplicar `min_sliver_frames = max(12, int(round(0.20 * fps)))`: se `fx_start - clip.timeline_in_frame < min_sliver_frames`, encaixar `fx_start = clip.timeline_in_frame`; se `clip_end - fx_end < min_sliver_frames`, encaixar `fx_end = clip_end`, garantindo `0` micro-clipes órfãos de `1..11` frames na `V1`; (2) gerar guias nativos automáticos (`guides`) a partir dos manifestos (`type=0` início `00:00`, `type=1` B-rolls, `type=2` animações/motion, `type=3` `camera_fx`) respeitando limite máximo (`max_guides=80`, sempre priorizando capítulos e motion) |
| EDITAR | `vf-core/src/vf_core/workspace.py` e `vf-core/src/vf_core/cli.py` | (1) Adicionar `build_youtube_upload_md(output_dir: Path, *, job_state_path: Path | None = None) -> Path` gerando `output_dir / "YOUTUBE_UPLOAD.md"` (100% offline) com capítulos `MM:SS` espaçados a partir do transcript/guias (sempre começando em `00:00`), seção `## Créditos` copiada de `CREDITS.md` se existir e resumo técnico do projeto; (2) incluir `YOUTUBE_UPLOAD.md` nos links de `build_project_dashboard_html`; (3) adicionar subcomandos CLI `profiles` e `youtube-pack <output_dir> [--job-state PATH]` |
| EDITAR | `vf-core/tests/{test_core_phase2_kdenlive_and_melt,test_core_phase4_envelope,test_core_phase6_themes_env_workspace}.py` | Testar: `v1_camera_fx` próximo de corte `V1` (`3` frames e `1` frame de folga) produzindo `0` clipes `< 12` frames na `V1`; guias nativos serializados em `kdenlive:sequenceproperties.guides` passando `validate_kdenlive_file`; prova real no `melt.exe` de `fade_to_black` em `V2` (pixel do frame antes do fade diferente do último frame onde `V1` volta visível); `ChannelProfile` (precedência + paridade com `channels/*.json`); `build_youtube_upload_md` + CLI `profiles`/`youtube-pack` |
| NÃO TOCAR | `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-audio/*`, `vf-shorts/*`, `vf-motion/*` | Pacotes irmãos tratados nas fases seguintes |

**Contratos e Invariantes:**

* **`ChannelProfile` (`vf-core/src/vf_core/profiles.py`):**
* Campos (`ConfigDict(extra="forbid", frozen=True)`): `name: str`, `description: str = ""`, `theme: str = "default"`, `caption_preset: str = "yt_bold_karaoke"`, `caption_mode: Literal["smart", "first_seconds", "full", "ranges"] = "smart"`, `voice_polish: Literal["off", "clean", "broadcast"] = "clean"`, `ducking_mode: Literal["standard", "tight_adaptive"] = "tight_adaptive"`, `music_min_duration_sec: float = 60.0`, `broll_min_duration_sec: float = 2.5`, `broll_max_duration_sec: float = 5.5`, `speaker_x_hint: float | None = None`, `local_music_dir: str = ""`, `local_sfx_dir: str = ""`, `default_glossary: list[str] = Field(default_factory=list)`.
* Precedência de `load_channel_profile(name="default", *, profile_path=None, search_from=None)`: `profile_path` -> `<search_from>/channel_profile.json` -> `<repo_root>/channels/<name>.json` -> preset built-in; desconhecido levanta `ValueError("unknown_channel_profile")`.


* **Zero micro-clipes `V1`:** após `_apply_v1_camera_fx` no `envelope.py`, todo clipe gerado por split de `camera_fx` (exceto clipes originais do `BaseTimeline` já mais curtos que `min_sliver_frames`) tem `duration_frames >= min_sliver_frames`.
* **Guias Kdenlive:** `kdenlive:sequenceproperties.guides` contém JSON válido `[{"pos": int, "comment": str, "type": int}, ...]` aceito pelo `validate_kdenlive_file` e renderizável pelo `melt.exe`.

**Passos (ordem estrita):**

1. Ler todos os arquivos listados em `LER`.
2. Criar `vf-core/src/vf_core/profiles.py`, `channels/bernardes_ai.json`, `channels/canal_principal.json` e `docs/CHANNELS.md`.
3. Editar `pyproject.toml`, `__init__.py`, `contracts.py`, `kdenlive.py`, `envelope.py`, `workspace.py` e `cli.py`.
4. Atualizar os 3 arquivos de teste de `vf-core` incluindo prova real no `melt.exe` do `fade_to_black`.

**Edge Cases e Erros Previstos:**

* `v1_camera_fx` cobrindo um clipe `V1` com sobra de `1` frame à esquerda e `3` frames à direita -> ambos os lados são absorvidos pelo clipe com `qtblend` (1 único clipe na `V1`, zero fatias órfãs).
* `build_youtube_upload_md` em pasta sem `CREDITS.md` -> gera `YOUTUBE_UPLOAD.md` válido omitindo a tabela sem falhar.
* `ChannelProfile` com `broll_min_duration_sec > broll_max_duration_sec` -> `ValueError("invalid_broll_duration_bounds")`.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-core && uv run ruff check src tests && uv run pytest -q && uv run vf-core health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-core health` com `"ok": true`.

## Fase 2: `vf-broll` v1.7 — Pacing Variável (`2.5–5.5 s`), Zero Fade Duplo em `slide_in_*` e Comando 1-Passo `apply-review` [P0]

### TL;DR

Substitui o ritmo mecânico de `4.0 s` fixos por pacing variável (`2.5–5.5 s`) guiado pelo tamanho da frase em volta da `anchor_word`, elimina o fade duplo (`fade_from_black` + opacidade `qtblend`) em `slide_in_*` e adiciona `apply_broll_review_overrides` (`vf-broll apply-review` CLI + `broll_apply_review` MCP) para reaplicar `review_overrides.json`, recompilar o `.kdenlive`, atualizar `CREDITS.md` e regenerar `dashboard.html` em uma única chamada.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-broll/src/vf_broll/{models,slot_selector,pipeline,mcp_server,cli}.py` | Inspecionar cálculo de duração de slots, aplicação de fades em `pipeline.py` e registro de tools MCP |
| LER | `vf-broll/tests/test_broll_phase{1_providers_and_motion,2_kdenlive_e2e,3_mcp_cli_setup}.py` | Conferir asserções de duração de slots, filtros XML e contagem de tools |
| EDITAR | `vf-broll/pyproject.toml` e `vf-broll/src/vf_broll/__init__.py` | Atualizar versão para `"1.7.0"` |
| EDITAR | `vf-broll/src/vf_broll/slot_selector.py` | Adicionar parâmetros `variable_pacing: bool = True`, `min_slot_duration_sec: float = 2.5`, `max_slot_duration_sec: float = 5.5` em `suggest_broll_slots()`: quando `variable_pacing=True`, calcular duração do slot pelo arco natural da sentença/entorno da `anchor_word` (`clamp(anchor_end + 1.4 - start, min_slot_duration_sec, max_slot_duration_sec)` ajustado à duração da sentença, nunca igual em todos os slots quando há frases curtas e longas, respeitando `min_gap_sec` e limite da janela); quando `variable_pacing=False`, preservar duração fixa `slot_duration_sec` |
| EDITAR | `vf-broll/src/vf_broll/pipeline.py` | (1) Quando `placement.motion in ("slide_in_right", "slide_in_bottom")`, forçar `fade_in_sec = 0.0` no `AssetEntry` (eliminando fade duplo com a rampa de opacidade `0 -> 1` do `qtblend`); (2) marcar `screen_zone="fullscreen"` nos `AssetEntry` de B-roll; (3) implementar `apply_broll_review_overrides(job_state_path, overrides_path, output_dir, *, theme="", compile_kdenlive=True) -> dict[str, Any]` que lê os itens atuais de `manifests/broll.json`, aplica `overrides_path` (troca de `candidate_id`/`local_path`, `approved`, `motion`, `start_sec`/`end_sec`), executa `apply_broll_project`, roda `validate_final_project` (atualizando `CREDITS.md` e `final_validation_report.json`) e `build_project_dashboard_html` |
| EDITAR | `vf-broll/src/vf_broll/{mcp_server,cli}.py` | (1) Expor `variable_pacing`, `min_slot_duration_sec`, `max_slot_duration_sec` em `broll_suggest_slots` e CLI `suggest-slots`; (2) adicionar 8ª tool MCP `broll_apply_review` e subcomando CLI `apply-review` |
| EDITAR | `vf-broll/AGENTS.md` e `vf-broll/README.md` | Atualizar para `v1.7.0`, documentar pacing variável (`2.5–5.5 s`), `broll_apply_review` (`MCP (8 tools)`) e remoção de fade duplo em `slide_in_*` (mantendo `AGENTS.md <= 60` linhas) |
| EDITAR | `vf-broll/tests/test_broll_phase{1_providers_and_motion,2_kdenlive_e2e,3_mcp_cli_setup}.py` | Testar: `suggest_broll_slots(..., variable_pacing=True)` gerando durações variadas em `[2.5, 5.5] s` (sem sobreposição e contendo `anchor_word`) e `variable_pacing=False` mantendo fixo; clipe com `motion="slide_in_right"` no `.kdenlive` contendo `qtblend` com `opacity 0 -> 1` e **zero** filtro `fade_from_black` (validado no `melt.exe`); `apply_broll_review_overrides` trocando um candidato via `review_overrides.json` e atualizando `.kdenlive`, `CREDITS.md` e `dashboard.html`; contagem de `8` tools MCP |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-audio/*`, `vf-shorts/*`, `vf-motion/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **Zero fade duplo em `slide_in_*`:** para `motion in {"slide_in_right", "slide_in_bottom"}`, o XML Kdenlive do clipe em `V2` tem `0` filtros `fade_from_black` e mantém `fade_to_black` na saída.
* **Pacing variável determinístico:** dado o mesmo transcript, `suggest_broll_slots(..., variable_pacing=True)` é 100% determinístico (sem `random`), com toda duração em `[min_slot_duration_sec, max_slot_duration_sec]` (exceto fim do vídeo) e `start_sec <= anchor_word_sec <= end_sec`.
* **`apply_broll_review_overrides`:** nunca exige que o usuário monte manualmente a lista `items`; lê o estado persistido em `manifests/broll.json`, aplica o diff de `review_overrides.json` e devolve `{"ok": True, "kdenlive_path": str, "credits_path": str, "dashboard_path": str, "validation_ok": bool, "applied_count": int}`.

**Passos (ordem estrita):**

1. Ler todos os arquivos listados em `LER`.
2. Editar `pyproject.toml`, `__init__.py`, `slot_selector.py`, `pipeline.py`, `mcp_server.py`, `cli.py`, `AGENTS.md` e `README.md`.
3. Atualizar os 3 arquivos de teste de `vf-broll`.

**Edge Cases e Erros Previstos:**

* `review_overrides.json` desmarcando todos os itens (`approved=False`) -> compila `.kdenlive` sem B-roll (`applied_count=0`) sem quebrar o envelope.
* `min_slot_duration_sec > max_slot_duration_sec` -> `ValueError("invalid_slot_duration_bounds")`.
* Vídeo curto (`< 10 s`) com `variable_pacing=True` -> duração clampada à duração restante do vídeo sem ultrapassar `transcript.edited_duration_sec`.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-broll && uv run ruff check src tests && uv run pytest -q && uv run vf-broll health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-broll health` com `"ok": true`.

## Fase 3: `vf-audio` v1.7 — `voice_polish` na `A1`, Alinhamento Acústico de Pico nos SFX, Multi-Trilha Musical e Ducking Adaptativo para `tight` [P0]

### TL;DR

Eleva a mixagem do `vf-audio` ao padrão de canal: adiciona cadeia opcional `voice_polish` (`"off" | "clean" | "broadcast"`) na `A1` antes do `loudnorm -16 LUFS`, remove silêncio inicial e alinha o pico RMS dos SFX ao instante exato do corte/transição, adiciona filtro de duração mínima (`>= 60 s`) + playlist multi-trilha musical `music_tracks` com crossfade na `A2` e ducking adaptativo (`ducking_mode="tight_adaptive"`) que faz a trilha respirar em cortes `tight`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-audio/src/vf_audio/{models,dialogue,ducking,providers,pipeline,mcp_server,cli}.py` | Inspecionar `build_normalized_dialogue_wav`, `build_ducking_keyframes`, `search_audio`, `apply_audio_project` e contratos |
| LER | `vf-audio/tests/test_audio_phase{1_providers,2_ducking_and_cues,3_kdenlive_e2e,4_mcp_cli_setup}.py` | Conferir asserções de `merge_pause_sec=0.40`, loudness e SFX |
| EDITAR | `vf-audio/pyproject.toml` e `vf-audio/src/vf_audio/__init__.py` | Atualizar versão para `"1.7.0"` |
| EDITAR | `vf-audio/src/vf_audio/models.py` | (1) Adicionar `VoicePolishPreset = Literal["off", "clean", "broadcast"]` e `DuckingMode = Literal["standard", "tight_adaptive"]`; (2) adicionar `MusicTrackPlacement` (ou permitir `music_tracks: list[MusicPlacement]` em `apply_audio_project` com `crossfade_sec: float = 2.0`); (3) adicionar `align_peak: bool = True` em `SfxPlacement` e `voice_polish: str = "clean"` + `ducking_mode: str = "tight_adaptive"` em `AudioApplyResult` |
| EDITAR | `vf-audio/src/vf_audio/dialogue.py` | Adicionar `voice_polish: VoicePolishPreset = "clean"` em `build_normalized_dialogue_wav()`: antes do `normalize_loudness_2pass`, aplicar pré-filtro leve em FFmpeg quando `voice_polish != "off"` (`"clean"`: `highpass=f=80,acompressor=threshold=-20dB:ratio=2.0:attack=12:release=120:makeup=1`; `"broadcast"`: `highpass=f=85,afftdn=nf=-25,acompressor=threshold=-18dB:ratio=2.5:attack=10:release=110:makeup=2,alimiter=limit=-1.5dB`) e preservar `"off"` sem alteração; incluir `"voice_polish"` no dict de retorno |
| EDITAR | `vf-audio/src/vf_audio/ducking.py` | (1) Preservar `build_speech_intervals(..., merge_pause_sec: float = 0.40)` intacto para retrocompatibilidade dos testes; (2) adicionar `analyze_sfx_envelope(wav_path: Path) -> tuple[float, float]` (retorna `(leading_silence_sec, peak_offset_after_trim_sec)` via RMS 10 ms em `read_wav_mono_float32` do `vf_core`); (3) em `build_ducking_keyframes`, suportar `ducking_mode: DuckingMode = "standard"` e `breath_points_sec: Sequence[float] = ()`: no modo `"tight_adaptive"`, usa `merge_pause_sec = 0.22`, eleva suavemente `+4.5 dB` (`min(base_gain_db, duck_gain_db + 4.5)`) em cada `breath_point` (abertura, transições de bloco/B-roll distantes e fechamento final) por `0.8 s` para evitar `A2` travada em `-30 dB` o vídeo inteiro; (4) adicionar `build_playlist_music_segments(tracks, total_start_sec, total_end_sec, *, crossfade_sec=2.0, fps_num=None, fps_den=None)` para alternar `>= 2` faixas ao longo do vídeo com fade-in/fade-out de transição |
| EDITAR | `vf-audio/src/vf_audio/providers.py` | Em `search_audio(..., kind="music")`, adicionar `min_duration_sec: float = 60.0`: preferir faixas com `duration_sec >= min_duration_sec`; se nenhuma atingir o piso, retornar as mais longas disponíveis com warning `"music_short_track_fallback"` |
| EDITAR | `vf-audio/src/vf_audio/pipeline.py` | (1) Passar `voice_polish` para `build_normalized_dialogue_wav`; (2) no preparo de cada SFX, usar `analyze_sfx_envelope()` para cortar silêncio inicial (`leading_silence_sec > 0.02`) antes de aplicar `max_duration_sec`, e quando `placement.align_peak` for `True` e `category in {"whoosh", "riser", "hit", "shutter", "sub_drop"}`, deslocar `timeline_at = max(0.0, placement.at_sec - min(peak_offset_sec, 0.60))`, salvando `leading_silence_trimmed_sec` e `peak_offset_sec` em `meta`; (3) suportar `music_tracks: Sequence[MusicPlacement] | None = None` (playlist multi-trilha em `A2`) + `ducking_mode: DuckingMode = "tight_adaptive"` extraindo `breath_points_sec` de abertura/fechamento e transições espaçadas (`>= 90 s`) |
| EDITAR | `vf-audio/src/vf_audio/{mcp_server,cli}.py`, `vf-audio/AGENTS.md` e `vf-audio/README.md` | Expor `voice_polish`, `ducking_mode`, `music_tracks` e `min_duration_sec` nas tools MCP/CLI; atualizar docs para `v1.7.0` (mantendo `AGENTS.md <= 60` linhas) |
| EDITAR | `vf-audio/tests/test_audio_phase{1_providers,2_ducking_and_cues,3_kdenlive_e2e}.py` | Testar: `voice_polish="clean"` e `"broadcast"` mantendo loudness final em `[-17.5, -14.5] LUFS` e `true_peak <= -1.0 dBTP`; SFX com `0.40 s` de silêncio inicial + pulso em `0.55 s` tendo silêncio aparado e pico alinhado em `at_sec` (`±30 ms`); `search_audio(kind="music", min_duration_sec=60)` priorizando faixas longas e emitindo `"music_short_track_fallback"` quando só existir faixa curta; `apply_audio_project` com `2` faixas em `music_tracks` + `ducking_mode="tight_adaptive"` gerando keyframes com variação real acima de `-30 dB` no `.kdenlive` |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-audio/*`, `vf-shorts/*`, `vf-motion/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **Retrocompatibilidade do `ducking.py`:** `build_speech_intervals(transcript)` mantém `merge_pause_sec=0.40` por padrão; `build_ducking_keyframes(...)` mantém `ducking_mode="standard"` por padrão quando chamado diretamente sem o argumento, enquanto `apply_audio_project` usa `ducking_mode="tight_adaptive"` por padrão.
* **Alinhamento de pico de SFX:** se o SFX tiver `leading_silence_sec >= 0.02`, o FFmpeg recorta a partir de `max(0.0, leading_silence_sec - 0.015)`; `peak_offset_sec` é clampado em `[0.0, 0.60]` para nunca deslocar o som cedo demais.
* **Multi-trilha `A2`:** os clipes em `A2` continuam estritamente sequenciais sem sobreposição de frames na mesma playlist (`timeline_in[i] >= timeline_out[i-1]`), com `fade_out` e `fade_in` de `crossfade_sec / 2` nas emendas entre faixas diferentes.

**Passos (ordem estrita):**

1. Ler todos os arquivos listados em `LER`.
2. Editar `pyproject.toml`, `__init__.py`, `models.py`, `dialogue.py`, `ducking.py`, `providers.py`, `pipeline.py`, `mcp_server.py`, `cli.py`, `AGENTS.md` e `README.md`.
3. Atualizar os 3 arquivos de teste de `vf-audio`.

**Edge Cases e Erros Previstos:**

* SFX totalmente silencioso (`peak_db <= -70 dBFS`) -> `analyze_sfx_envelope` retorna `(0.0, 0.0)` sem erro nem corte vazio.
* `at_sec = 0.10` com `peak_offset_sec = 0.35` -> `timeline_at` clampado em `0.0` (nunca negativo).
* `music_tracks` com 1 única faixa -> comporta-se exatamente como `music` único com loop seguro.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-audio && uv run ruff check src tests && uv run pytest -q && uv run vf-audio health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-audio health` com `"ok": true`.

## Fase 4: `vf-motion` v1.6 — Snap de `camera_fx` na `V1`, `perspective_25d` Polido e Anticolisão com Legendas (`screen_zone`) [P0]

### TL;DR

Alinha sugestões de `camera_fx` aos cortes reais da `V1` (`<= 0.25 s`), dá acabamento visual ao `perspective_25d` (cartão emoldurado com sombra + entrada/saída suave `qtblend` preservando `frei0r.c0rners` editável) e implementa `screen_zone` + elevação automática (`--vf-bottom-safe`) quando overlays de base coincidem com legendas ativas em `captions_plan.json`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-motion/src/vf_motion/{models,camera_fx,templates,pipeline,mcp_server,cli}.py` | Inspecionar `suggest_camera_fx`, `perspective_25d`, `render_template`, `apply_motion_project` e schemas |
| LER | `vf-motion/tests/test_motion_phase{1_templates_and_render,2_kdenlive_and_mcp}.py` | Conferir asserções de `camera_fx`, `perspective_25d`, templates e `apply_motion_project` |
| EDITAR | `vf-motion/pyproject.toml` e `vf-motion/src/vf_motion/__init__.py` | Atualizar versão para `"1.6.0"` |
| EDITAR | `vf-motion/src/vf_motion/models.py` | Adicionar `ScreenZone = Literal["bottom", "top", "left", "right", "center", "fullscreen"]`, campo opcional `screen_zone: ScreenZone | None = None` em `MotionPlacement`, `polish: bool = True` em `MotionPlacement` (para `perspective_25d`) e `caption_collisions_avoided: int = 0` em `MotionApplyResult` |
| EDITAR | `vf-motion/src/vf_motion/camera_fx.py` | Aceitar `base_timeline: BaseTimeline | None = None` em `suggest_camera_fx()`: quando fornecido, extrair fronteiras de clipes da `V1` em segundos e fazer snap de `start_sec` / `end_sec` de cada sugestão para a borda `V1` mais próxima dentro de `<= 0.25 s` (reduzindo cortes artificiais na `V1`) |
| EDITAR | `vf-motion/src/vf_motion/templates.py` | (1) Adicionar mapa `TEMPLATE_SCREEN_ZONES: dict[str, ScreenZone]` (`lower_third -> "bottom"`, `callout_box -> "top"`, `bullet_checklist -> "right"`, `news_card / kpi_counter / bar_chart / line_chart / donut_chart / comparison_table / timeline_steps / quote_card / kinetic_title -> "center"`) e helper `resolve_screen_zone(template, params)`; (2) suportar parâmetro `bottom_safe_px: int = 72` (injetado como `--vf-bottom-safe: {bottom_safe_px}px` no CSS dos templates inferiores, ex.: `lower_third`, `quote_card`) para elevar o gráfico automaticamente acima das legendas quando houver colisão |
| EDITAR | `vf-motion/src/vf_motion/pipeline.py` | (1) Ler janelas de legenda ativas de `manifests/captions.json` / `captions_plan.json` (via `JobState`) no início de `apply_motion_project`: quando um placement de `screen_zone == "bottom"` (ex.: `lower_third`) sobrepuser janela de legenda ativa, renderizar com `bottom_safe_px=210`, incrementar `caption_collisions_avoided` e registrar `meta["caption_collision_avoided"] = True`; (2) gravar `screen_zone` em todo `AssetEntry` gerado pelo `vf-motion`; (3) em `perspective_25d` com `polish=True`, preparar imagem intermediária PNG com bordas arredondadas, moldura sutil na cor `theme.accent_color` y sombra suave via Pillow sobre canvas transparente (ou aplicar `qtblend` entrada/saída suave `0.25 s` de opacidade `0 -> 1 -> 0` junto com `frei0r.c0rners` no clipe `V3`) |
| EDITAR | `vf-motion/src/vf_motion/{mcp_server,cli}.py`, `vf-motion/AGENTS.md` e `vf-motion/README.md` | Repassar `base_timeline` em `motion_suggest_camera_fx`, atualizar docs para `v1.6.0` (mantendo `AGENTS.md <= 60` linhas) |
| EDITAR | `vf-motion/tests/test_motion_phase{1_templates_and_render,2_kdenlive_and_mcp}.py` | Testar: `suggest_camera_fx` com `base_timeline` encaixando em corte `V1` a `0.15 s`; `apply_motion_project` com `lower_third` sobre janela de `captions_plan.json` elevando `--vf-bottom-safe: 210px` e incrementando `caption_collisions_avoided == 1`; `perspective_25d` polido gerando PNG emoldurado + `frei0r.c0rners` + `qtblend` suave validado no `melt.exe` |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-audio/*`, `vf-shorts/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **`TEMPLATE_SCREEN_ZONES`:** cobre todos os 12 templates HTML; `callout_box` com `position` contendo `"bottom"` resolve para `"bottom"`, `"top"` para `"top"`; `bullet_checklist` resolve para `"left"` ou `"right"` conforme `position`.
* **`perspective_25d` editável:** `frei0r.c0rners` permanece aplicado no clipe `V3` do `.kdenlive` (sem `internal_added="237"`), permitindo ajuste manual no Kdenlive.
* **Zero colisão com legendas:** quando `captions_plan.json` não existir, `bottom_safe_px` permanece `72` (comportamento padrão inalterado).

**Passos (ordem estrita):**

1. Ler todos os arquivos listados em `LER`.
2. Editar `pyproject.toml`, `__init__.py`, `models.py`, `camera_fx.py`, `templates.py`, `pipeline.py`, `mcp_server.py`, `cli.py`, `AGENTS.md` e `README.md`.
3. Atualizar os 2 arquivos de teste de `vf-motion`.

**Edge Cases e Erros Previstos:**

* `captions_plan.json` ausente ou inválido -> ignorado de forma limpa (`caption_collisions_avoided = 0`, sem abortar `motion_apply`).
* `perspective_25d` apontando para vídeo (`.mp4`/`.mkv`) em vez de imagem -> pula moldura Pillow e aplica `frei0r.c0rners` + `qtblend` suave direto no clipe de vídeo.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-motion && uv run ruff check src tests && uv run pytest -q && uv run vf-motion health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-motion health` com `"ok": true`.

## Fase 5: `vf-captions` v1.7 — Anticolisão Reversa com Motion Graphics + Atalho `channel_profile` [P1]

### TL;DR

Completa a anticolisão bidirecional fazendo o `vf-captions` deslocar automaticamente eventos `.ass` para o topo seguro (`\an8`) quando já existirem gráficos de `screen_zone == "bottom"` em `manifests/motion.json`, e adiciona suporte opcional a `channel_profile` (`bernardes_ai` / `canal_principal`) em `captions_generate` e CLI.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-captions/src/vf_captions/{models,ass_writer,pipeline,mcp_server,cli}.py` | Inspecionar `CaptionChunk`, `render_ass`, `generate_captions_project` e parâmetros de `captions_generate` |
| LER | `vf-captions/tests/{test_captions_phase1_ass,test_captions_styles_and_smart}.py` | Conferir asserções de ASS, presets e isolamento AST |
| EDITAR | `vf-captions/pyproject.toml` e `vf-captions/src/vf_captions/__init__.py` | Atualizar versão para `"1.7.0"` |
| EDITAR | `vf-captions/src/vf_captions/models.py` | Adicionar `avoid_bottom_overlap: bool = False` em `CaptionChunk` e `collision_shifts: int = 0` em `CaptionsGenerateResult` |
| EDITAR | `vf-captions/src/vf_captions/ass_writer.py` | Quando `chunk.avoid_bottom_overlap` for `True`, prefixar a tag ASS `{\an8}` nos eventos desse chunk (mantendo `{\fad(50,30)}` e toda estilização de palavra ativa intacta) para reposicionar a legenda na zona superior segura sem colidir com `lower_third`/overlays inferiores |
| EDITAR | `vf-captions/src/vf_captions/pipeline.py` | (1) Suportar parâmetro opcional `channel_profile: str = ""` (quando informado, carrega `load_channel_profile(channel_profile)` e preenche `theme` se `theme == ""` e `preset` se `preset == "auto"`); (2) se `manifests/motion.json` estiver registrado em `JobState`, carregar janelas de assets com `screen_zone == "bottom"`, marcar `avoid_bottom_overlap=True` nos chunks que intersectarem essas janelas e reportar `collision_shifts` no resultado e em `captions_plan.json` |
| EDITAR | `vf-captions/src/vf_captions/{mcp_server,cli}.py`, `vf-captions/AGENTS.md` e `vf-captions/README.md` | Expor `channel_profile: str = ""` em `captions_generate` / CLI; atualizar docs para `v1.7.0` (mantendo `AGENTS.md <= 60` linhas) |
| EDITAR | `vf-captions/tests/{test_captions_phase1_ass,test_captions_styles_and_smart}.py` | Testar: chunk com `avoid_bottom_overlap=True` emitindo `\an8` no `.ass` preservando highlight de palavra ativa; `generate_captions_project` lendo `manifests/motion.json` com asset `screen_zone="bottom"` deslocando apenas os chunks em colisão (`collision_shifts >= 1`); `channel_profile="bernardes_ai"` aplicando `theme` e `preset` do perfil; isolamento AST (`0` imports de `vf_cut`) mantido |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-broll/*`, `vf-audio/*`, `vf-shorts/*`, `vf-motion/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **Zero regressão no modo padrão:** sem `manifests/motion.json` e sem `channel_profile`, o `.ass` gerado permanece idêntico.
* **Isolamento AST mantido:** `vf-captions/src/vf_captions/` continua com `0` imports de `vf_cut`.
* **Prioridade de parâmetros explícitos:** se o usuário passar `channel_profile="bernardes_ai"` E `theme="canal_principal"`, o `theme` explícito vence.

**Passos (ordem estrita):**

1. Ler todos os arquivos listados em `LER`.
2. Editar `pyproject.toml`, `__init__.py`, `models.py`, `ass_writer.py`, `pipeline.py`, `mcp_server.py`, `cli.py`, `AGENTS.md` e `README.md`.
3. Atualizar `test_captions_phase1_ass.py` e `test_captions_styles_and_smart.py`.

**Edge Cases e Erros Previstos:**

* `manifests/motion.json` com apenas assets `screen_zone="center"` ou `"fullscreen"` -> `collision_shifts == 0` (não sobe legenda desnecessariamente).
* `channel_profile` desconhecido -> `ValueError("unknown_channel_profile")` mapeado em `ok=False` pelo `tool_guard`.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-captions && uv run ruff check src tests && uv run pytest -q && uv run vf-captions health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-captions health` com `"ok": true`.

## Fase 6: Consolidação `vf-studio` v2.7.0 — Fluxo 100% Kdenlive-First, Receitas, Docs, Wrappers e Validação Global [P1]

### TL;DR

Consolida o `vf-studio` na `v2.7.0` 100% focado em Kdenlive (sem referências a DaVinci Resolve, Premiere ou Recut nas receitas e docs da raiz), integra `channel_profile`, `voice_polish`, `ducking_mode="tight_adaptive"`, `music_tracks`, pacing variável de B-roll, `vf-broll apply-review`, guias Kdenlive e `vf-core youtube-pack` nas receitas e `README.md`, sincroniza versões/wrappers fora de `vf-cut` e executa a validação global nos 7 pacotes.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `recipes/{decupar,youtube,shorts,teste_completo}.md`, `README.md`, `instalar_vf_studio.bat`, `preparar_pasta_vf_studio.bat` | Conferir instruções e guardas atuais |
| LER | `vf-core/tests/test_studio_setup.py`, `vf-cut/tests/test_v42_windows_ctc_and_editorial_fixes.py` e `vf-cut/tests/test_v34_gate_guards_caches_and_bats.py` | Confirmar todas as asserções contratuais antes de editar `.bat` e docs |
| EDITAR | `recipes/teste_completo.md` | Atualizar para `v2.7.0` 100% Kdenlive: (1) usar `channel_profile` opcional (`bernardes_ai`/`canal_principal`) no início; (2) `vf-cut` exportando exclusivamente `targets=["kdenlive"]`; (3) `vf-broll` com `variable_pacing=True` (`2.5–5.5 s`), `pre_roll_sec=0.75`, `broll_search_batch`, `candidate_id` puro, zero fade duplo em `slide_in_*` e nota de `broll_apply_review` para trocas após `review.html`; (4) `vf-audio` com `voice_polish="clean"`, `ducking_mode="tight_adaptive"`, `min_duration_sec=60` + `music_tracks` (2 trilhas se disponíveis) e SFX clássicos sutis com `align_peak=True`; (5) `vf-motion` com `>= 5` animações HTML distintas, `perspective_25d` polido, `camera_fx` com snap na `V1` e anticolisão com legendas; (6) `vf-shorts` (3 Shorts 9:16 + legendas in-place); (7) finalização: `vf-core validate-project`, `vf-core qa-sheet --job-state --timeout 0`, `vf-core youtube-pack <saida> --job-state <job_state>`, `vf-core dashboard <saida> --job-state <job_state>` e `vf-core clean-cache <saida>` |
| EDITAR | `recipes/{decupar,youtube,shorts}.md` | Alinhar 100% ao fluxo Kdenlive-first `v2.7.0` (sem menções a DaVinci, Premiere ou Recut) com `channel_profile`, `voice_polish`, `ducking_mode="tight_adaptive"`, `variable_pacing`, `broll_apply_review` e `youtube-pack` |
| EDITAR | `README.md`, `instalar_vf_studio.bat`, `preparar_pasta_vf_studio.bat`, `vf-core/{README.md,instalar_vf_core.bat,preparar_pasta_vf_core.bat}`, `vf-broll/{instalar_vf_broll.bat,preparar_pasta_vf_broll.bat}`, `vf-audio/{instalar_vf_audio.bat,preparar_pasta_vf_audio.bat}`, `vf-motion/{instalar_vf_motion.bat,preparar_pasta_vf_motion.bat}`, `vf-captions/{instalar_vf_captions.bat,preparar_pasta_vf_captions.bat}` | Atualizar versão para `vf-studio v2.7.0` (`vf-core 1.6.0`, `vf-captions 1.7.0`, `vf-broll 1.7.0`, `vf-audio 1.7.0`, `vf-shorts 1.4.0`, `vf-motion 1.6.0`), declarar foco exclusivo em Kdenlive no `README.md` (removendo menções a DaVinci/Premiere/Recut fora de `vf-cut`), documentar `channels/`, `docs/CHANNELS.md`, `youtube-pack` e `apply-review`, preservando todas as guardas de `instalar_vf_studio.bat` e `preparar_pasta_vf_studio.bat` |
| EDITAR | `vf-core/tests/test_studio_setup.py` | Validar existência de `channels/bernardes_ai.json`, `channels/canal_principal.json`, `docs/CHANNELS.md`; validar em `recipes/teste_completo.md` a presença de `voice_polish`, `tight_adaptive`, `variable_pacing`, `broll_apply_review`, `youtube-pack` e ausência de `"resolve"`, `"premiere"`, `"recut"` nas receitas da raiz (`recipes/*.md`) |
| NÃO TOCAR | `vf-cut/*` | Protegido pelos testes contratuais do `vf-cut` |

**Contratos e Invariantes:**

* Todo `AGENTS.md` editado nos pacotes permanece `<= 60` linhas.
* Nenhuma receita em `recipes/*.md` menciona DaVinci Resolve, Premiere ou Recut (`targets=["kdenlive"]` exclusivo).
* `instalar_vf_studio.bat` e `preparar_pasta_vf_studio.bat` preservam 100% das strings exigidas por `vf-cut/tests/test_v42_windows_ctc_and_editorial_fixes.py` e `test_v34_gate_guards_caches_and_bats.py`.

**Passos (ordem estrita):**

1. Ler todos os arquivos listados em `LER`.
2. Editar `recipes/{decupar,youtube,shorts,teste_completo}.md`, `README.md`, `instalar_vf_studio.bat`, `preparar_pasta_vf_studio.bat` e docs/wrappers `.bat` (fora `vf-cut`).
3. Atualizar `vf-core/tests/test_studio_setup.py`.
4. Executar a validação global nos 7 pacotes + `tools/`.

**Edge Cases e Erros Previstos:**

* Teste de contrato em algum pacote irmão verificando string específica em `.bat` ou `README.md` -> rodar `pytest` nos 7 pacotes ao final para confirmar `0` regressões.

**Validação (PASS/FAIL):**

* **Comando:**
```bash
(cd vf-core && uv run ruff check src tests ../tools/configure_apis.py ../tools/vf_studio_setup.py && uv run pytest -q && uv run vf-core health) && (cd vf-cut && uv run ruff check src tests && uv run pytest -q && uv run vf-cut health) && (cd vf-captions && uv run ruff check src tests && uv run pytest -q && uv run vf-captions health) && (cd vf-broll && uv run ruff check src tests && uv run pytest -q && uv run vf-broll health) && (cd vf-audio && uv run ruff check src tests && uv run pytest -q && uv run vf-audio health) && (cd vf-shorts && uv run ruff check src tests && uv run pytest -q && uv run vf-shorts health) && (cd vf-motion && uv run ruff check src tests && uv run pytest -q && uv run vf-motion health)

```


* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` nos 7 pacotes (`vf-core`, `vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`, `vf-shorts`, `vf-motion`) e todos os `health` retornando `"ok": true`. 
