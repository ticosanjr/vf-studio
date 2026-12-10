## TL;DR

* **Objetivo:** Corrigir os bugs reais de sincronia/flicker da última palavra no `vf-captions` e de metadados no `vf-core` (`kdenlive:id` em `<entry>` e `asset_duration_frames` no `envelope.py`), evoluir `vf-captions` para `v1.1.0` (modos `full`, `first_30s`, `smart` priorizando os primeiros 30 s, 5 estilos elegantes auto-adaptáveis 16:9/9:16 e alinhador CTC opcional), e implementar o próximo módulo do `vf-studio`: **`vf-broll` v1.0.0** (busca free Pexels/Pixabay -> fallback keyless Wikimedia/Openverse -> pasta local, zero síntese procedural, imagens animadas via `qimage`+`qtblend` Ken Burns, `review.html` e compilação cumulativa na trilha V2 do `.kdenlive` sem MP4 intermediário).
* **Plano:** 6 fases em ordem sequencial (`Fase 1` -> `Fase 6`).
* **Critério global de pronto:** `ruff check src tests` e `pytest -q` com exit code `0` e `0 failed` nos 4 pacotes (`vf-core`, `vf-cut`, `vf-captions`, `vf-broll`) + `vf-captions health` e `vf-broll health` com `"ok": true` e provas reais via `melt.exe`.

## Protocolo de Execução (OpenCode | DeepSeek V4.1 Flash 1017)

* Execute 1 fase por sessão limpa, respeitando estritamente a ordem numérica (`Fase 1` -> `Fase 6`).
* Leia SOMENTE os arquivos listados em `LER` e `EDITAR` da fase atual antes de editar.
* **Proibido:** tocar arquivos fora da lista; truncar código (`...`, `TODO`, `pass`, placeholders); silenciar exceções; desativar, pular ou enfraquecer testes/linters; adicionar dependências não listadas; implementar síntese procedural de áudio/vídeo/imagem; mockar `ffmpeg`/`ffprobe`/`melt` nos testes de mídia (rede HTTP em testes unitários usa `httpx.MockTransport`); gerar `.mp4` automaticamente em `captions_generate` ou `broll_apply`; escrever o nome proibido de flag NVENC com underscore sob `src/`; tocar no `opencode.json` global (`~/.config/opencode/` ou `%APPDATA%\opencode`); criar abstrações fora do especificado.
* **Qualidade obrigatória no escopo tocado:** funções curtas e coesas, *early returns*, DRY, tipagem estrita, remoção de código morto e imports não usados.
* **Circuit Breaker:** Execute a validação exata ao final da fase. Em falha, faça no máximo 2 tentativas de correção focada. Persistindo o erro, PARE imediatamente e retorne: arquivo, linha, causa provável e output bruto do erro.

## Fase 1: Correção de Sincronia da Última Palavra (`vf-captions`) + Ajustes `vf-core` (`kdenlive:id` e `envelope.py`) [P0]

### TL;DR

Corrige a causa-raiz da última palavra sumir antes de ser falada e do flicker entre palavras em `vf-captions` (extensão acústica por `sentence.edited_end_sec`, piso `min_last_word_sec`, `tail_linger_sec`, slots contíguos no `active_word` e alinhador CTC opcional), e corrige `kdenlive.py` (`kdenlive:id` nos `<entry>`) e `envelope.py` (`asset_duration_frames` para clipes V2 com `source_in_frame > 0`) no `vf-core`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-core/src/vf_core/kdenlive.py` | Inspecionar escrita de `<entry>` nas playlists |
| LER | `vf-core/src/vf_core/envelope.py` | Inspecionar construção de `KdenliveAsset` em `_allocate_tracks` |
| LER | `vf-captions/pyproject.toml` | Conferir versão e `[project.optional-dependencies]` |
| LER | `vf-captions/src/vf_captions/models.py` | Inspecionar `CaptionRange`, `CaptionChunk`, `CaptionPlan`, `CaptionGenerateResult` |
| LER | `vf-captions/src/vf_captions/chunker.py` | Auditar `_selected_words`, `_normalise_words` e `build_caption_chunks` |
| LER | `vf-captions/src/vf_captions/ass_writer.py` | Auditar `_active_word_events` e `_karaoke_events` |
| LER | `vf-captions/src/vf_captions/pipeline.py` | Auditar preparação do `EditedTranscript` antes do chunking |
| EDITAR | `vf-core/src/vf_core/kdenlive.py` | Emitir `<property name="kdenlive:id">{kdenlive_id}</property>` dentro de cada `<entry>` nas playlists |
| EDITAR | `vf-core/src/vf_core/envelope.py` | Ler `meta.get("asset_duration_frames")`, `width`, `height`, `fps_num`, `fps_den` ao montar `KdenliveAsset` de B-roll/motion/áudio, garantindo `asset.duration_frames >= source_in_frame + clip_duration_frames` |
| EDITAR | `vf-core/tests/test_core_phase2_kdenlive_and_melt.py` | Asserção travando `<property name="kdenlive:id">` dentro de cada `<entry>` |
| EDITAR | `vf-core/tests/test_core_phase4_envelope.py` | Teste cobrindo `AssetEntry` de vídeo com `source_in_frame > 0` e `asset_duration_frames` garantindo `<chain out>` suficiente |
| EDITAR | `vf-captions/pyproject.toml` | Atualizar versão para `"1.1.0"` e adicionar extra opcional `align = ["torch>=2.5", "transformers>=4.48"]` (sem `pyctcdecode`/`kenlm`) |
| EDITAR | `vf-captions/src/vf_captions/__init__.py` | Atualizar `__version__ = "1.1.0"` |
| EDITAR | `vf-captions/src/vf_captions/models.py` | Adicionar `alignment_applied: bool = False` e `aligned_sentences: int = 0` em `CaptionGenerateResult` e `tail_linger_sec`/`timing_offset_ms` em `CaptionPlan` |
| EDITAR | `vf-captions/src/vf_captions/chunker.py` | Implementar `_repair_sentence_words()` (extensão até `sentence.edited_end_sec` + `min_last_word_sec=0.22` + `timing_offset_ms`) e `_apply_chunk_tail_linger()` (`tail_linger_sec=0.22` sem colisão) |
| EDITAR | `vf-captions/src/vf_captions/ass_writer.py` | Tornar slots em `_active_word_events` estritamente contíguos sobre `[chunk.start_sec, chunk.end_sec]` (zero flicker intra-chunk; última palavra permanece visível até `chunk.end_sec`) |
| CRIAR | `vf-captions/src/vf_captions/aligner.py` | Alinhador CTC opcional lazy (`align_transcript_ranges`) operando apenas nas faixas selecionadas do `source_video` (WAV 16 kHz temporário, sem MP4) |
| EDITAR | `vf-captions/src/vf_captions/pipeline.py` | Integrar `align_transcript_ranges()` (`align_words: Literal["off", "auto", "ctc"] = "off"`) e repassar `tail_linger_sec`, `min_last_word_sec`, `timing_offset_ms` |
| CRIAR | `vf-captions/tests/test_captions_sync_fix.py` | Testes reproduzindo última palavra prematura do Whisper, zero flicker intra-chunk, `tail_linger_sec` sem colisão, `timing_offset_ms` e `aligner.py` (`off`/`auto`/`ctc`/modelo fake) |
| NÃO TOCAR | `vf-cut/*` | Pacote `vf-cut` congelado nesta fase |

**Contratos e Invariantes:**

* **`vf-core/src/vf_core/kdenlive.py`:** todo `<entry producer="..." in="..." out="...">` contém `<property name="kdenlive:id">{kdenlive_id}</property>` correspondente ao `kdenlive:id` do bin asset.
* **`vf-core/src/vf_core/envelope.py`:** em `_allocate_tracks`, `asset_frames = max(source_in + duration, _meta_int(meta, "asset_duration_frames", 0))`, propagando também `width`, `height`, `fps_num`, `fps_den` quando presentes em `entry.meta`.
* **`vf-captions/src/vf_captions/chunker.py`:**
* `_repair_sentence_words(sentence, next_sentence_start, edited_duration_sec, *, min_last_word_sec=0.22, timing_offset_ms=0)`:
1. Aplica `delta = timing_offset_ms / 1000.0`, clampando em `[0.0, edited_duration_sec]`.
2. Define `upper_cap = min(edited_duration_sec, next_sentence_start - 0.02)` (ou `edited_duration_sec` na última sentença).
3. Na última palavra `w_last` da sentença: se `sentence.edited_end_sec + delta > w_last_end`, estende `w_last_end = min(sentence.edited_end_sec + delta, w_last_end + 0.45, upper_cap)`.
4. Se `w_last_end - w_last_start < min_last_word_sec`, estende `w_last_end = min(w_last_start + min_last_word_sec, upper_cap)`.
5. Garante monotonicidade estrita (`start >= prev_end`, `end >= start + 0.06` clampado à próxima palavra e a `edited_duration_sec`).


* `_apply_chunk_tail_linger(chunks, *, edited_duration_sec, ranges, tail_linger_sec=0.22)`:
* Para cada chunk `i`: calcula `next_limit = chunks[i+1].start_sec - 0.02` (ou `edited_duration_sec` no último).
* Se `ranges` foi informado explicitamente (não cobre o vídeo todo), também limita `range_cap = active_range.end_sec + 0.35`.
* Estende `chunk.end_sec` e `chunk.words[-1].end_sec` para `min(next_limit, range_cap, edited_duration_sec, chunk.end_sec + tail_linger_sec)` sem jamais retroceder o fim original nem sobrepor `chunks[i+1].start_sec`.


* **`vf-captions/src/vf_captions/ass_writer.py::_active_word_events`:**
* Para cada `chunk` com palavras `w_0 .. w_{n-1}`:
* `slot_start(0) = chunk.start_sec`; para `k > 0`, `slot_start(k) = max(prev_slot_end, w_k.start_sec)`.
* Para `k < n - 1`, `slot_end(k) = max(slot_start(k) + 0.01, w_{k+1}.start_sec)` (fecha lacunas curtas intra-chunk evitando flicker).
* Para `k == n - 1`, `slot_end(n - 1) = max(slot_start(n - 1) + 0.01, chunk.end_sec)`.


* **`vf-captions/src/vf_captions/aligner.py`:**
* `align_transcript_ranges(transcript: EditedTranscript, source_video: Path, ranges: Sequence[tuple[float, float]], *, mode: Literal["off", "auto", "ctc"] = "off", device: str = "auto", model_loader: Callable[..., Any] | None = None) -> tuple[EditedTranscript, dict[str, Any]]`.
* `mode == "off"` retorna imediatamente sem importar `torch`/`transformers`.
* Sem `torch`/`transformers` (e `model_loader is None`): `mode == "auto"` retorna `(transcript, {"applied": False, "aligned_sentences": 0, "reason": "optional_dependency_missing"})`; `mode == "ctc"` levanta `RuntimeError("aligner_unavailable")`.
* Com modelo disponível: extrai apenas as janelas `source_start_sec..source_end_sec` das sentenças que intersectam `ranges` para WAV 16 kHz mono temporário via `vf_core.ffmpeg.run_ffmpeg_safe`, alinha com Viterbi CTC (`Wav2Vec2FeatureExtractor` + `Wav2Vec2CTCTokenizer` + `AutoModelForCTC`, modelo PT `lgris/wav2vec2-large-xlsr-open-brazilian-portuguese-v2`), atualiza `edited_start_sec`/`edited_end_sec` preservando `offset = old_edited_start - old_source_start`, e remove o WAV temporário em `finally`.

**Passos (ordem estrita):**

1. Ler os 7 arquivos listados em `LER`.
2. Editar `vf-core/src/vf_core/kdenlive.py`, `envelope.py` e atualizar `test_core_phase2_kdenlive_and_melt.py` e `test_core_phase4_envelope.py`.
3. Editar `vf-captions/pyproject.toml`, `src/vf_captions/__init__.py`, `models.py`, `chunker.py` e `ass_writer.py`.
4. Criar `vf-captions/src/vf_captions/aligner.py` e integrá-lo em `vf-captions/src/vf_captions/pipeline.py`.
5. Criar `vf-captions/tests/test_captions_sync_fix.py` validando:
* Sentença `0.00–2.40 s` cuja última palavra termina em `1.75 s` -> último `Dialogue:` termina em `>= 2.20 s` e `<= 2.62 s`;
* Duas palavras no mesmo chunk separadas por `0.12 s` -> `Dialogue` 0 termina exatamente no `Start` do `Dialogue` 1 (zero flicker);
* Dois chunks com gap de `0.05 s` -> `tail_linger_sec` nunca causa sobreposição (`end_0 <= start_1`);
* `timing_offset_ms=-200` com palavra em `0.05 s` -> clampado em `0.00 s`;
* `align_transcript_ranges` em `off`, `auto` sem `torch`, `ctc` levantando `aligner_unavailable`, e `model_loader` fake corrigindo deslocamento de `180 ms` na última palavra preservando `edited_start - source_start`.

**Edge Cases e Erros Previstos:**

* `tail_linger_sec=0.0` -> mantém comportamento sem extensão adicional além da recuperação acústica.
* Palavra final no fim absoluto do vídeo (`edited_duration_sec`) -> clampada em `edited_duration_sec`.
* `source_video` ausente quando `align_words="ctc"` -> `FileNotFoundError("video_not_found")`; quando `align_words="auto"` -> retorna `applied=False` sem falhar.
* Isolamento AST de `vf-captions`: `0` imports de `vf_cut`.

**Validação (PASS/FAIL):**

* **Comando:** `(cd vf-core && uv run ruff check src tests && uv run pytest -q) && (cd vf-captions && uv sync --group dev && uv run ruff check src tests && uv run pytest -q)`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff` e `0 failed` em `vf-core` e `vf-captions`.

## Fase 2: 5 Estilos Elegantes Auto-Adaptáveis (16:9 e 9:16) + Smart Captions (`full`, `first_30s`, `smart`, `ranges`) [P0]

### TL;DR

Adiciona 5 estilos elegantes auto-adaptáveis para 16:9 e 9:16 em `presets.py` (com aliases retrocompatíveis para os 6 presets antigos) e implementa `smart_selector.py` + `caption_mode` (`full`, `first_30s`, `smart`, `ranges`) priorizando os momentos-chave dos primeiros 30 segundos.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-captions/src/vf_captions/presets.py` | Inspecionar `CaptionStylePreset`, `PRESETS`, `_FONT_ALIASES`, `preset_fonts_status`, `resolve_preset` |
| LER | `vf-captions/src/vf_captions/ass_writer.py` | Inspecionar `_style_line` e tags `\fscx`/`\fscy` |
| LER | `vf-captions/src/vf_captions/models.py` | Estender com `CaptionMode` e `SmartCaptionMoment` |
| LER | `vf-captions/src/vf_captions/pipeline.py` | Integrar `caption_mode`, `first_seconds`, `smart_*` |
| LER | `vf-captions/tests/test_captions_phase1_ass.py` | Conferir asserções atuais de `PRESETS` e `resolve_preset("auto", ...)` |
| LER | `vf-captions/tests/test_captions_phase2_kdenlive_e2e.py` | Conferir asserção de `preset="auto"` em vídeo 9:16 |
| EDITAR | `vf-captions/src/vf_captions/presets.py` | Adicionar `outline_ass_color`, `active_scale_pct`, `description`, `font_fallbacks`, os 5 estilos elegantes auto-adaptáveis (16:9 e 9:16), resolução de fonte instalada e manutenção dos 6 nomes legados |
| EDITAR | `vf-captions/src/vf_captions/ass_writer.py` | Usar `preset.outline_ass_color` no `Style:` e `preset.active_scale_pct` no `active_word` |
| CRIAR | `vf-captions/src/vf_captions/smart_selector.py` | `select_first_seconds_range()` e `select_smart_caption_ranges()` com pontuação determinística priorizando os primeiros 30 s |
| EDITAR | `vf-captions/src/vf_captions/models.py` | Adicionar `CaptionMode = Literal["full", "first_30s", "smart", "ranges"]`, `SmartCaptionMoment` e campos `caption_mode` / `selected_moments` em `CaptionPlan` e `CaptionGenerateResult` |
| EDITAR | `vf-captions/src/vf_captions/pipeline.py` | Suportar `caption_mode`, `first_seconds`, `smart_max_moments`, `smart_max_coverage`, `smart_hook_window_sec`, `smart_hook_preset` mantendo retrocompatibilidade quando `ranges` explícito for passado |
| EDITAR | `vf-captions/tests/test_captions_phase1_ass.py` | Atualizar asserções de `resolve_preset("auto", ...)` para os novos padrões (`editorial_gold` 16:9 / `opus_punch` 9:16) mantendo validação dos legados |
| EDITAR | `vf-captions/tests/test_captions_phase2_kdenlive_e2e.py` | Atualizar asserção de `preset_used` em 9:16 `auto` (`opus_punch`) |
| CRIAR | `vf-captions/tests/test_captions_styles_and_smart.py` | Testes dos 5 estilos em 16:9 e 9:16, aliases legados, fallback de fonte e dos 4 modos (`full`, `first_30s`, `smart`, `ranges`) |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*` | Pacotes congelados |

**Contratos e Invariantes:**

* **5 Estilos Elegantes Auto-Adaptáveis em `presets.py**` (cada nome resolve automaticamente a variante `16:9` `1920x1080` ou `9:16` `1080x1920` `margin_v=420` conforme `width`/`height`):
1. `editorial_gold`: `Segoe UI` (fallback `Arial`), `bold=True`, `uppercase=False`, primária `&H00F8FAFC`, ativa `&H004FBFEE`, `outline_ass_color=&H00141414`, `border_style=1`, `outline=2.4`, `shadow=1.5`, `active_scale_pct=104` (`16:9`: `font_size=58`, `5` palavras × `2` linhas, `36` chars, `margin_v=78`; `9:16`: `font_size=74`, `3` × `2`, `20` chars, `margin_v=420`).
2. `opus_punch`: `Impact` (fallback `Arial`), `bold=False`, `uppercase=True`, primária `&H00FFFFFF`, ativa `&H0000E5FF`, `outline_ass_color=&H00000000`, `border_style=1`, `outline=4.2`, `shadow=2.2`, `active_scale_pct=110` (`16:9`: `font_size=70`, `4` × `1`, `24` chars, `margin_v=82`; `9:16`: `font_size=88`, `3` × `2`, `18` chars, `margin_v=420`).
3. `cyber_neon`: `Bahnschrift` (fallback `Segoe UI`, `Arial`), `bold=True`, `uppercase=True`, primária `&H00F0ECE2`, ativa `&H00F8BD38`, `outline_ass_color=&H002A170F`, `border_style=1`, `outline=3.2`, `shadow=1.6`, `active_scale_pct=106` (`16:9`: `font_size=62`, `4` × `2`, `28` chars, `margin_v=78`; `9:16`: `font_size=78`, `3` × `2`, `18` chars, `margin_v=420`).
4. `cinema_pill`: `Calibri` (fallback `Segoe UI`, `Arial`), `bold=True`, `uppercase=False`, primária `&H00FFFFFF`, ativa `&H0099E86E`, `outline_ass_color=&H6614100C`, `back_ass_color=&H6614100C`, `border_style=3`, `outline=8.0`, `shadow=0.0`, `active_scale_pct=102` (`16:9`: `font_size=54`, `6` × `2`, `40` chars, `margin_v=74`; `9:16`: `font_size=68`, `4` × `2`, `22` chars, `margin_v=420`).
5. `mono_terminal`: `Consolas` (fallback `Courier New`, `Arial`), `bold=True`, `uppercase=False`, primária `&H00F1E8E2`, ativa `&H003C78FB`, `outline_ass_color=&H5518120B`, `back_ass_color=&H5518120B`, `border_style=3`, `outline=7.0`, `shadow=0.0`, `active_scale_pct=103` (`16:9`: `font_size=50`, `5` × `2`, `34` chars, `margin_v=74`; `9:16`: `font_size=62`, `3` × `2`, `19` chars, `margin_v=420`).


* **Auto + Legados + Fontes:**
* `resolve_preset("auto", width, height)` -> `opus_punch` se `height > width`, senão `editorial_gold`.
* Os 6 nomes legados (`yt_clean`, `yt_bold_karaoke`, `yt_minimal_box`, `short_opus_yellow`, `short_opus_green`, `short_clean_white`) permanecem em `PRESETS` e aceitos em `resolve_preset()`.
* `resolve_installed_font(preset)` escolhe a primeira fonte disponível no SO em `(preset.font_name, *preset.font_fallbacks)` (atualizar `_FONT_ALIASES` e `preset_fonts_status()` para incluir `Bahnschrift`, `Calibri`, `Consolas`, `Arial`, `Segoe UI`, `Impact`).
* `list_presets(orientation="all")` retorna os 5 estilos elegantes (nas orientações solicitadas) com `description`, mantendo os legados acessíveis via `include_legacy: bool = False`.


* **`smart_selector.py`:**
* `select_first_seconds_range(transcript, *, first_seconds=30.0, sentence_grace_sec=2.0, preset="") -> list[CaptionRange]`: exige `first_seconds > 0` (`ValueError("invalid_first_seconds")`); inclui todas as sentenças com `edited_start_sec < first_seconds` e estende até `min(last_sentence.edited_end_sec, edited_duration_sec)` se terminar dentro de `first_seconds + sentence_grace_sec`.
* `select_smart_caption_ranges(transcript, *, hook_window_sec=30.0, max_moments=8, max_coverage_ratio=0.28, min_gap_sec=18.0, min_moment_sec=2.2, max_moment_sec=8.5, always_include_hook=True, hook_preset="", body_preset="") -> list[SmartCaptionMoment]`:
* Agrupa sentenças adjacentes em janelas candidatas de `min_moment_sec..max_moment_sec` sem quebrar frase no meio.
* Pontuação transparente por janela: `hook_first_30s` (`+3.0`, `is_hook=True`), `metric_or_number` (`+2.0`), `question_or_emphasis` (`+1.5`), `editorial_turn` (`+1.5` para termos PT-BR/EN de virada/contraste/atenção), `tech_or_entity` (`+1.0`).
* Etapa 1 (Gancho `0..hook_window_sec`): garante `1–2` momentos de maior pontuação dentro dos primeiros `hook_window_sec` (quando houver fala), aplicando `hook_preset` se informado.
* Etapa 2 (Corpo `> hook_window_sec`): seleciona por `score` decrescente respeitando `min_gap_sec`, `len <= max_moments` e cobertura `<= max_coverage_ratio` (para vídeos `> 60 s`).
* Retorna ordenado por `start_sec` crescente, zero sobreposição.




* **Precedência de `caption_mode` em `pipeline.py`:**
* `caption_mode: CaptionMode | None = None`: se `None`, usa `"ranges"` quando `ranges` não for vazio, senão `"full"` (100% retrocompatível).
* `caption_mode == "ranges"` com `ranges` vazio -> `ValueError("missing_caption_ranges")`.
* `caption_mode == "first_30s"` -> usa `select_first_seconds_range`.
* `caption_mode == "smart"` -> usa `select_smart_caption_ranges`, salva `selected_moments` em `CaptionPlan` (`captions_plan.json`) e retorna em `CaptionGenerateResult`.

**Passos (ordem estrita):**

1. Ler os 6 arquivos listados em `LER`.
2. Editar `vf-captions/src/vf_captions/presets.py` e `ass_writer.py`.
3. Criar `vf-captions/src/vf_captions/smart_selector.py` e atualizar `models.py` e `pipeline.py`.
4. Atualizar `test_captions_phase1_ass.py` e `test_captions_phase2_kdenlive_e2e.py` para o novo `"auto"`.
5. Criar `vf-captions/tests/test_captions_styles_and_smart.py` validando:
* Todos os 5 estilos em `1920x1080` e `1080x1920` (`margin_v >= 400` em 9:16, cores ASS válidas, `[V4+ Styles]` com `outline_ass_color` e `active_scale_pct` distintos);
* Aliases legados `yt_*`/`short_*` continuam funcionando;
* Vídeo simulado de `180 s`: `full` cobre todas as falas, `first_30s` corta após `30 s` (+ grace de frase), `smart` garante gancho `is_hook=True` nos primeiros 30 s, respeita `min_gap_sec` e `max_coverage_ratio`, e aplica `smart_hook_preset="opus_punch"` + `preset="editorial_gold"` no mesmo `.ass`;
* Vídeo curto (`20 s`) em `first_30s` e `smart` funciona sem erro.

**Edge Cases e Erros Previstos:**

* Vídeo sem fala nos primeiros 30 s em `caption_mode="first_30s"` -> `ValueError("empty_ass_events")`.
* Vídeo sem fala nos primeiros 30 s em `caption_mode="smart"` -> seleciona normalmente os momentos-chave do restante sem quebrar.
* `first_seconds <= 0` -> `ValueError("invalid_first_seconds")`.
* `caption_mode="ranges"` sem `ranges` -> `ValueError("missing_caption_ranges")`.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-captions && uv run ruff check src tests && uv run pytest -q`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff` e `0 failed`.

## Fase 3: `vf-captions` v1.1 — MCP (`captions_suggest_smart`), CLI, `AGENTS.md` e Prova E2E Real `melt.exe` [P1]

### TL;DR

Expõe `captions_suggest_smart` (5ª tool MCP) e os novos parâmetros (`caption_mode`, `first_seconds`, `smart_*`, `tail_linger_sec`, `timing_offset_ms`, `align_words`) no MCP e CLI do `vf-captions`, atualiza `AGENTS.md`/`README.md` e comprova no `melt.exe` real a sincronia da última palavra e os modos `first_30s`/`smart`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-captions/src/vf_captions/mcp_server.py` | Inspecionar tools, `@tool_guard` e `_FIX_HINTS` |
| LER | `vf-captions/src/vf_captions/cli.py` | Inspecionar argumentos CLI existentes |
| LER | `vf-captions/AGENTS.md` | Conferir instruções atuais e limite de linhas |
| LER | `vf-captions/README.md` | Conferir documentação atual |
| LER | `vf-captions/tests/test_captions_phase3_mcp_cli_setup.py` | Conferir asserções de contagem de tools e `AGENTS.md` |
| EDITAR | `vf-captions/src/vf_captions/mcp_server.py` | Adicionar `captions_suggest_smart`, atualizar `captions_presets` e `captions_generate` com os novos parâmetros e novos códigos em `_FIX_HINTS` |
| EDITAR | `vf-captions/src/vf_captions/cli.py` | Adicionar subcomando `suggest-smart` e flags `--mode`, `--first-seconds`, `--smart-max-moments`, `--smart-hook-preset`, `--tail-linger`, `--min-last-word`, `--offset-ms`, `--align-words` em `generate` |
| EDITAR | `vf-captions/AGENTS.md` | Atualizar guia (`<= 60` linhas) cobrindo os 5 estilos elegantes, modos `full`/`first_30s`/`smart`/`ranges`, `captions_suggest_smart`, `tail_linger_sec`/`align_words` |
| EDITAR | `vf-captions/README.md` | Documentar `vf-captions` v1.1, os 5 estilos, modos e 5 tools MCP |
| EDITAR | `vf-captions/tests/test_captions_phase3_mcp_cli_setup.py` | Atualizar para 5 tools MCP, validar `captions_suggest_smart`, CLI e `AGENTS.md <= 60` linhas |
| CRIAR | `vf-captions/tests/test_captions_v11_e2e_melt.py` | Teste E2E real com FFmpeg + `melt.exe` comprovando: (a) última palavra continua visível além do fim prematuro do Whisper; (b) `first_30s` e `smart` (gancho `opus_punch` + corpo `editorial_gold`) alteram pixels apenas nos momentos selecionados |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*` | Pacotes congelados |

**Contratos e Invariantes:**

* **5ª Tool MCP `captions_suggest_smart`:**
* `captions_suggest_smart(job_state_path: str = "", video_path: str = "", transcript_path: str = "", hook_window_sec: float = 30.0, max_moments: int = 8, max_coverage_ratio: float = 0.28, min_gap_sec: float = 18.0, hook_preset: str = "opus_punch", body_preset: str = "editorial_gold") -> dict[str, Any]`
* Somente leitura (não grava `.kdenlive`/`.ass`), retorna `ok`, `moments`, `suggested_ranges`, `hook_count`, `total_captioned_sec`, `coverage_ratio`.


* **`captions_generate`:** adiciona `caption_mode: str = ""`, `first_seconds: float = 30.0`, `smart_max_moments: int = 8`, `smart_max_coverage: float = 0.28`, `smart_hook_window_sec: float = 30.0`, `smart_hook_preset: str = ""`, `tail_linger_sec: float = 0.22`, `min_last_word_sec: float = 0.22`, `timing_offset_ms: int = 0`, `align_words: Literal["off", "auto", "ctc"] = "off"`; retorna também `caption_mode`, `selected_moments`, `alignment_applied`, `aligned_sentences`. Nunca gera `.mp4`.
* **`_FIX_HINTS`:** inclui `missing_caption_ranges`, `invalid_first_seconds`, `aligner_unavailable`.

**Passos (ordem estrita):**

1. Ler os 5 arquivos listados em `LER`.
2. Editar `vf-captions/src/vf_captions/mcp_server.py` e `cli.py`.
3. Editar `vf-captions/AGENTS.md` (`<= 60` linhas, citando apenas as 5 tools registradas) e `README.md`.
4. Atualizar `test_captions_phase3_mcp_cli_setup.py` e criar `test_captions_v11_e2e_melt.py` com FFmpeg + `melt.exe` reais (pular apenas o subteste `melt` se `find_melt() is None`).

**Edge Cases e Erros Previstos:**

* `captions_suggest_smart` sem `job_state_path` nem `video_path` -> `{"ok": False, "error_code": "missing_caption_input", ...}`.
* `captions_generate` com `caption_mode=""` e `ranges=[...]` -> inferência automática `"ranges"` preservando 100% de retrocompatibilidade.
* `captions_generate` com `align_words="ctc"` sem `torch` -> `{"ok": False, "error_code": "aligner_unavailable", ...}`.

**Validação (PASS/FAIL):**

* **Comando:** `(cd vf-core && uv run ruff check src tests && uv run pytest -q) && (cd vf-captions && uv run ruff check src tests && uv run pytest -q && uv run vf-captions health)`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` em `vf-core` e `vf-captions` e `vf-captions health` com `"ok": true`.

## Fase 4: Criar `vf-broll` v1.0 — Contratos, Provedores Free com Fallback Keyless e Keyframes Ken Burns [P0]

### TL;DR

Cria o novo pacote irmão `vf-broll/` (conectado ao `../vf-core` editável) com seus contratos Pydantic, buscadores de vídeos e imagens free em cascata (`Pexels` -> `Pixabay` -> fallback 100% keyless `Openverse`/`Wikimedia Commons` -> pasta local, zero síntese procedural), download com validação de integridade/resolução e gerador determinístico de keyframes `qtblend` (`zoom_in`, `zoom_out`, `pan_left`, `pan_right`).

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-core/src/vf_core/contracts.py` | Alinhar `AssetEntry`, `StageManifest`, `JobState`, `ReviewItem` |
| LER | `vf-core/src/vf_core/kdenlive.py` | Conferir campos de `KdenliveTransformKeyframe` (`frame_offset`, `x`, `y`, `width`, `height`, `opacity`, `rotation`) |
| LER | `vf-captions/pyproject.toml` | Espelhar configuração `hatchling`, `ruff` e `pytest` do workspace |
| CRIAR | `vf-broll/pyproject.toml` | Pacote `vf-broll` (`fastmcp>=2.12,<3`, `httpx>=0.27`, `numpy>=1.26`, `pillow>=10`, `pydantic>=2.8`, `vf-core` editável `../vf-core`; dev `pytest`, `ruff`) |
| CRIAR | `vf-broll/src/vf_broll/__init__.py` | Exportar `__version__ = "1.0.0"` |
| CRIAR | `vf-broll/src/vf_broll/models.py` | Schemas `ConfigDict(extra="forbid")`: `BrollCandidate`, `BrollSlotSuggestion`, `BrollPlacement`, `BrollApplyResult`, `KenBurnsMotion` |
| CRIAR | `vf-broll/src/vf_broll/motion.py` | `build_ken_burns_keyframes()` gerando keyframes `qtblend` suaves (`zoom_in`, `zoom_out`, `pan_left`, `pan_right`, `static`, zoom `1.00->1.06`) e cálculo de enquadramento cover para 16:9 e 9:16 |
| CRIAR | `vf-broll/src/vf_broll/providers.py` | Busca unificada em cascata (`pexels`, `pixabay`, `openverse`, `wikimedia`, `local`), download seguro atômico com validação de imagem (`Pillow`) / vídeo (`probe_media`) e filtro mínimo de resolução |
| CRIAR | `vf-broll/tests/test_broll_phase1_providers_and_motion.py` | Testes de isolamento AST (`0` imports de `vf_cut`/`vf_captions`), cascata de provedores com `httpx.MockTransport` (incluindo fallback keyless sem chaves API e pasta local), rejeição de assets corrompidos/pequenos e geometria exata de `zoom_in`/`zoom_out`/`pan_left`/`pan_right` |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **Isolamento AST:** `vf-broll/src/vf_broll/` importa apenas stdlib, `httpx`, `numpy`, `PIL`, `pydantic`, `fastmcp` e `vf_core` (`0` imports de `vf_cut` ou `vf_captions`).
* **Scripts em `vf-broll/pyproject.toml`:** `vf-broll = "vf_broll.cli:main"` e `vf-broll-mcp = "vf_broll.mcp_server:main"` (criados na Fase 6).
* **`models.py`:**
* `KenBurnsMotion = Literal["zoom_in", "zoom_out", "pan_left", "pan_right", "static"]`
* `BrollCandidate`: `candidate_id`, `kind: Literal["video", "image"]`, `provider: Literal["pexels", "pixabay", "openverse", "wikimedia", "local"]`, `title`, `license`, `source_url`, `download_url`, `local_path: str = ""`, `width: int = 0`, `height: int = 0`, `duration_sec: float = 0.0`, `query: str = ""`.
* `BrollPlacement`: `asset_id: str = Field(pattern=r"^[a-zA-Z0-9_-]{1,64}$")`, `local_path: str = Field(min_length=1)`, `kind: Literal["video", "image"]`, `start_sec: float = Field(ge=0.0)`, `end_sec: float = Field(gt=0.0)`, `source_in_sec: float = Field(default=0.0, ge=0.0)`, `motion: KenBurnsMotion = "zoom_in"`, `zoom_factor: float = Field(default=1.06, ge=1.0, le=1.18)`, `fade_in_sec: float = Field(default=0.20, ge=0.0, le=1.0)`, `fade_out_sec: float = Field(default=0.20, ge=0.0, le=1.0)`, `z_hint: int = Field(default=10, ge=1, le=35)`, `approved: bool = True`, `spoken_context: str = ""`, `title: str = ""`, `provider: str = "local"`, `license: str = "unknown"`, `source_url: str = ""` — `model_validator` exige `end_sec > start_sec`.


* **`motion.py::build_ken_burns_keyframes(motion, *, canvas_width, canvas_height, duration_frames, zoom_factor=1.06) -> list[dict[str, Any]]`:**
* Calcula `sw = int(round(canvas_width * zoom_factor))`, `sh = int(round(canvas_height * zoom_factor))`, `dx = sw - canvas_width`, `dy = sh - canvas_height`, `end_offset = max(1, duration_frames - 1)`.
* `zoom_in`: `0 -> (0, 0, canvas_width, canvas_height)` até `end_offset -> (-dx // 2, -dy // 2, sw, sh)`.
* `zoom_out`: `0 -> (-dx // 2, -dy // 2, sw, sh)` até `end_offset -> (0, 0, canvas_width, canvas_height)`.
* `pan_left`: `0 -> (0, -dy // 2, sw, sh)` até `end_offset -> (-dx, -dy // 2, sw, sh)`.
* `pan_right`: `0 -> (-dx, -dy // 2, sw, sh)` até `end_offset -> (0, -dy // 2, sw, sh)`.
* `static`: `[0 -> (0, 0, canvas_width, canvas_height)]`.


* **`providers.py` — Cascata determinística sem síntese procedural:**
* Ordem padrão para `"video"`: `pexels` (se `PEXELS_API_KEY`) -> `pixabay` (se `PIXABAY_API_KEY`) -> `wikimedia` (keyless, vídeos MP4/WebM) -> `local` (se `local_media_dir`).
* Ordem padrão para `"image"`: `pexels` (se `PEXELS_API_KEY`) -> `pixabay` (se `PIXABAY_API_KEY`) -> `openverse` (keyless API pública `api.openverse.org/v1/images/`, filtrando licenças `cc0`/`pdm`/`by`/`by-sa`) -> `wikimedia` (keyless `commons.wikimedia.org/w/api.php`) -> `local` (se `local_media_dir`).
* `providers_status() -> dict[str, Any]`: reporta quais chaves estão configuradas e que `openverse` e `wikimedia` estão sempre disponíveis sem chave.
* Todo download usa `httpx.Client` com `User-Agent` explícito (`vf-broll/1.0`), timeout `20 s`, escrita atômica `.tmp.<uuid>` e validação real: imagens abertas via `PIL.Image` com `max(w, h) >= min_long_side` (`640`), vídeos validados via `vf_core.ffmpeg.probe_media()` com `has_video is True` e `duration_sec > 0`. Se um provedor falhar (HTTP 429/5xx/timeout), registra o erro em `provider_warnings` e segue para o próximo provedor da cascata; se nenhum provedor retornar resultados válidos, retorna `candidates=[]` + `warnings` explícitos (nunca inventa mídia procedural).

**Passos (ordem estrita):**

1. Ler os 3 arquivos listados em `LER`.
2. Criar `vf-broll/pyproject.toml`, `vf-broll/src/vf_broll/__init__.py` e `models.py`.
3. Criar `vf-broll/src/vf_broll/motion.py` e `providers.py`.
4. Criar `vf-broll/tests/test_broll_phase1_providers_and_motion.py` validando:
* Isolamento AST (`0` imports de `vf_cut`/`vf_captions`);
* Cascata com `httpx.MockTransport`: sem chaves API (`PEXELS_API_KEY`/`PIXABAY_API_KEY` vazias) cai automaticamente para `openverse` e `wikimedia`; com `PEXELS_API_KEY` simulando HTTP 429 cai para `pixabay`/`openverse`; busca em `local_media_dir` encontra MP4/PNG locais reais;
* Download rejeita arquivo corrompido ou imagem menor que `640 px`;
* Geometria de `zoom_in`, `zoom_out`, `pan_left`, `pan_right` e `static` em `1920x1080` e `1080x1920` (coordenadas dentro dos bounds e `opacity=1.0`).

**Edge Cases e Erros Previstos:**

* Nenhuma chave de API definida + sem internet + `local_media_dir` com arquivos locais -> retorna os assets da pasta local sem erro.
* Imagem baixada em formato `.webp` ou `CMYK` -> convertida/validada para `.png`/RGB via Pillow se necessário para compatibilidade segura com `qimage` do MLT.
* `BrollPlacement(end_sec <= start_sec)` -> `ValidationError`.
* URL retornando HTML em vez de imagem/vídeo -> falha na validação Pillow/`probe_media`, remove `.tmp` e descarta candidato.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-broll && uv sync --group dev && uv run ruff check src tests && uv run pytest tests/test_broll_phase1_providers_and_motion.py -q`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff` e `0 failed`.

## Fase 5: Pipeline Kdenlive-First do `vf-broll` (Sugestão de Slots, `review.html`, Envelope V2 e E2E Real `melt.exe`) [P0]

### TL;DR

Implementa `slot_selector.py` e `pipeline.py` no `vf-broll` (sugestão determinística de pontos de B-roll a partir de `edited_transcript.json`, geração de `review.html` via `vf_core.review`, gravação de `manifests/broll.json`, compilação cumulativa em V2 do `.kdenlive` preservando `cut` e `captions`, zero `.mp4` automático) e comprova com `melt.exe` real que a imagem animada (`zoom_in`/`pan_left`) aparece e se move sobre V1 sem apagar as legendas.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-core/src/vf_core/envelope.py` | Usar `upsert_stage_manifest`, `compile_envelope_kdenlive`, `base_timeline_from_video` |
| LER | `vf-core/src/vf_core/review.py` | Usar `build_review_html` e `ReviewItem` |
| LER | `vf-core/src/vf_core/transcript.py` | Usar `resolve_transcript` no modo `.mp4` avulso |
| LER | `vf-broll/src/vf_broll/{models,motion,providers}.py` | Integrar modelos, Ken Burns e provedores |
| CRIAR | `vf-broll/src/vf_broll/slot_selector.py` | `suggest_broll_slots()` extraindo janelas espaçadas do `EditedTranscript` com palavras-chave limpas para busca |
| CRIAR | `vf-broll/src/vf_broll/pipeline.py` | `apply_broll_project()` (Kdenlive-first, sem MP4, gera `review.html` + `manifests/broll.json` + `.kdenlive` cumulativo) e `render_broll_kdenlive()` (opt-in via `melt.exe`) |
| CRIAR | `vf-broll/tests/test_broll_phase2_kdenlive_e2e.py` | Testes reais com FFmpeg + Pillow + `melt.exe`: envelope com `cut` + `captions` + `broll` (1 imagem animada `pan_left` + 1 vídeo B-roll em V2), comprovando 0 `.mp4` automático, `review.html` gerado, legendas preservadas e movimento real dos pixels da imagem entre `t_inicio` e `t_fim` no `melt.exe` |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **`slot_selector.py::suggest_broll_slots(transcript: EditedTranscript, *, max_slots: int = 12, min_gap_sec: float = 10.0, slot_duration_sec: float = 4.0, skip_initial_sec: float = 2.0) -> list[BrollSlotSuggestion]`:**
* Percorre sentenças após `skip_initial_sec`, extrai substantivos/termos de conteúdo (filtrando stopwords PT-BR/EN), pontua sentenças ricas em termos visuais/concretos/entidades/números e retorna até `max_slots` janelas espaçadas por `>= min_gap_sec`, cada uma com `start_sec`, `end_sec`, `spoken_context`, `suggested_queries` (2–3 queries curtas prontas para busca) e `recommended_kind` (`"video"` ou `"image"`).


* **`pipeline.py::apply_broll_project(*, output_dir: Path, placements: Sequence[BrollPlacement | dict[str, Any]], job_state_path: Path | None = None, video_path: Path | None = None, transcript_path: Path | None = None, generate_review_html: bool = True, project_name: str = "") -> BrollApplyResult`:**
* Exige `job_state_path` OU `video_path` (`ValueError("missing_broll_input")`) e `len(placements) > 0` (`ValueError("empty_broll_placements")`).
* Valida existência física de `100%` dos `local_path` antes de gravar qualquer arquivo (`FileNotFoundError("broll_asset_missing")`).
* Para cada `placement`:
* Se `kind == "image"`: abre com Pillow para checar dimensões, gera `transform_keyframes = build_ken_burns_keyframes(...)` no tamanho do `profile` do projeto, e grava em `AssetEntry.meta` (`transform_keyframes`, `video_fade_in_frames`, `video_fade_out_frames`, `width`, `height`, `motion`).
* Se `kind == "video"`: roda `probe_media()` para obter `asset_duration_frames`, `width`, `height`, `fps_num`, `fps_den`, calcula `source_in_frame` a partir de `source_in_sec` (clampando para não exceder a duração do vídeo B-roll), e grava em `AssetEntry.meta` (incluindo `transform_keyframes` se `motion != "static"`).


* Grava `manifests/broll.json` (`StageManifest(stage="broll", ...)`), atualiza `job_state.json` via `upsert_stage_manifest()` (preservando `cut`, `captions` e quaisquer outros manifestos!) e compila `<stem>.kdenlive` cumulativo via `compile_envelope_kdenlive()`.
* Quando `generate_review_html=True`: gera `output_dir / "review.html"` via `vf_core.review.build_review_html()` listando todos os itens com `spoken_context`, licença e provedor.
* **Nunca** gera `.mp4` em `apply_broll_project()`.


* **`render_broll_kdenlive()`:** wrapper opt-in explícito para `vf_core.melt.render_kdenlive_mp4()`.

**Passos (ordem estrita):**

1. Ler os módulos listados de `vf-core` e `vf-broll`.
2. Criar `vf-broll/src/vf_broll/slot_selector.py` e `pipeline.py`.
3. Criar `vf-broll/tests/test_broll_phase2_kdenlive_e2e.py` com **FFmpeg + Pillow + `melt.exe` reais**:
* Montar envelope com `BaseTimeline` (vídeo base azul `6.0 s`, 2 cortes) + manifesto `captions` pré-existente (`.ass` ativo em `4.2–5.4 s`);
* Criar 1 imagem PNG com quadrado vermelho à direita (`1920x1080`) + 1 vídeo B-roll verde (`2.0 s`, `1280x720@30`);
* Rodar `apply_broll_project` com a imagem em `0.5–2.5 s` (`motion="pan_left"`, `zoom_factor=1.10`) e o vídeo B-roll em `3.0–4.0 s`:
* Afirmar `0` `.mp4` gerados em `output_dir`;
* Afirmar `review.html` gerado e válido;
* Afirmar `job_state.json` contém `["cut", "captions", "broll"]` e ambos os manifestos `captions` + `broll`;
* Afirmar `validate_kdenlive_file(kdenlive_path)["ok"] is True`, `video_tracks >= 2` e `subtitle_file` preservado;


* Renderizar no teste via `render_broll_kdenlive()` (`melt.exe` real, pular apenas se `find_melt() is None`) e provar via frames RGB + NumPy:
* Em `t=1.0 s` vs `t=2.0 s`, o padrão da imagem animada (`pan_left`) deslocou-se visivelmente (`frame_diff > 0.005`);
* Em `t=3.5 s`, o vídeo B-roll verde aparece sobre V1;
* Em `t=4.8 s`, a legenda `.ass` continua visível intacta.

**Edge Cases e Erros Previstos:**

* `placement` de vídeo com `source_in_sec` + duração maior que o arquivo B-roll -> clamp automático de `source_in_sec` ou erro explícito `ValueError("broll_video_too_short")` quando o vídeo inteiro for menor que `0.2 s`.
* `placement` com `approved=False` -> gravado no `manifests/broll.json` e listado no `review.html`, mas ignorado na compilação `.kdenlive` pelo `envelope.py`.
* Dois `placements` sobrepostos no tempo -> `envelope.py` aloca automaticamente em trilhas `V2` e `V3` sem falhar com `kdenlive_track_overlap`.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-broll && uv run ruff check src tests && uv run pytest -q`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff` e `0 failed` (com teste real do `melt.exe` passando no Windows).

## Fase 6: MCP, CLI, `AGENTS.md` do `vf-broll` e Integração no Instalador Unificado `vf-studio` [P1]

### TL;DR

Expõe as 5 tools MCP e o CLI do `vf-broll`, cria os wrappers `.bat` + `AGENTS.md`/`README.md`, registra `vf-broll` em `mcp_registry.json` e `instalar_vf_studio.bat` e valida a suíte completa de todos os 4 pacotes do workspace `vf-studio`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-broll/src/vf_broll/{models,providers,slot_selector,pipeline}.py` | Conectar tools MCP e CLI |
| LER | `vf-captions/src/vf_captions/{mcp_server,setup_local}.py` | Espelhar padrão exato de `@tool_guard` e `setup_local.py` |
| LER | `mcp_registry.json` | Registrar pacote e MCP `vf-broll` |
| LER | `instalar_vf_studio.bat` | Adicionar `taskkill` de `vf-broll-mcp.exe` e atualizar mensagem/versão `v1.4.0` |
| LER | `preparar_pasta_vf_studio.bat` | Atualizar cabeçalho de versão `v1.4.0` |
| LER | `vf-core/tests/test_studio_setup.py` | Conferir asserções de pacotes/MCPs no registry unificado |
| LER | `vf-cut/tests/test_v42_windows_ctc_and_editorial_fixes.py` | Conferir asserções sobre `instalar_vf_studio.bat` |
| CRIAR | `vf-broll/src/vf_broll/mcp_server.py` | Servidor FastMCP stdio (`vf-broll`) com 5 tools + `@tool_guard` |
| CRIAR | `vf-broll/src/vf_broll/cli.py` | CLI `vf-broll` (`health`, `suggest-slots`, `search`, `apply`, `render`) |
| CRIAR | `vf-broll/src/vf_broll/setup_local.py` | Registro local seguro de `"vf-broll"` em `<TARGET_DIR>/opencode.json` (preservando outros MCPs, bloqueando global) |
| CRIAR | `vf-broll/instalar_vf_broll.bat` | Wrapper para `instalar_vf_studio.bat` |
| CRIAR | `vf-broll/preparar_pasta_vf_broll.bat` | Wrapper para `preparar_pasta_vf_studio.bat` |
| CRIAR | `vf-broll/AGENTS.md` | Playbook enxuto (`<= 60` linhas) cobrindo busca free/fallback keyless, `review.html`, Ken Burns e modo `2b` sem MP4 |
| CRIAR | `vf-broll/README.md` | Documentação curta de chaves opcionais (`PEXELS_API_KEY`/`PIXABAY_API_KEY`), fallback keyless, CLI e 5 tools MCP |
| EDITAR | `mcp_registry.json` | Adicionar `vf-broll` em `packages` e `mcps` |
| EDITAR | `instalar_vf_studio.bat` | Adicionar `taskkill /F /IM vf-broll-mcp.exe >nul 2>nul` e atualizar título para `vf-studio v1.4.0` |
| EDITAR | `preparar_pasta_vf_studio.bat` | Atualizar título para `vf-studio v1.4.0` |
| EDITAR | `vf-core/tests/test_studio_setup.py` | Atualizar conjunto esperado de pacotes (`vf-core`, `vf-cut`, `vf-captions`, `vf-broll`) e MCPs (`vf-cut`, `vf-captions`, `vf-broll`) |
| CRIAR | `vf-broll/tests/test_broll_phase3_mcp_cli_setup.py` | Testes das 5 tools MCP, CLI subprocesso, `setup_local.py` isolado (`HOME` + `USERPROFILE`), wrappers `.bat` e `AGENTS.md <= 60` linhas |
| NÃO TOCAR | `vf-cut/src/*`, `vf-captions/src/*` | Código de produção dos pacotes irmãos congelado |

**Contratos e Invariantes:**

* **5 Tools MCP em `vf-broll/src/vf_broll/mcp_server.py`:**
1. `broll_health(work_dir: str = "") -> dict[str, Any]`
2. `broll_suggest_slots(job_state_path: str = "", video_path: str = "", transcript_path: str = "", max_slots: int = 12, min_gap_sec: float = 10.0, slot_duration_sec: float = 4.0) -> dict[str, Any]`
3. `broll_search(query: str, output_dir: str, kind: Literal["any", "video", "image"] = "any", orientation: Literal["landscape", "portrait", "any"] = "landscape", limit: int = 5, local_media_dir: str = "", providers: list[str] | None = None) -> dict[str, Any]`
4. `broll_apply(output_dir: str, items: list[dict[str, Any]], job_state_path: str = "", video_path: str = "", transcript_path: str = "", generate_review_html: bool = True, project_name: str = "") -> dict[str, Any]`
5. `broll_render(kdenlive_path: str, output_mp4_path: str = "", mode: Literal["preview", "final"] = "final", use_nvenc: bool = True, auto_suffix_if_locked: bool = True) -> dict[str, Any]`


* **`mcp_registry.json`:** adiciona `{"name": "vf-broll", "path": "vf-broll", "extras": [], "health_entry": "vf-broll"}` em `packages` e `{"name": "vf-broll", "project": "vf-broll", "extras": [], "entry": "vf-broll-mcp", "guide": "vf-broll/AGENTS.md"}` em `mcps`.
* **Variáveis de ambiente opcionais:** `PEXELS_API_KEY` e `PIXABAY_API_KEY` nunca são gravadas hardcoded em `opencode.json` nem logadas em erros.

**Passos (ordem estrita):**

1. Ler os 7 arquivos listados em `LER`.
2. Criar `vf-broll/src/vf_broll/{mcp_server,cli,setup_local}.py`, `instalar_vf_broll.bat`, `preparar_pasta_vf_broll.bat`, `AGENTS.md` (`<= 60` linhas) e `README.md`.
3. Editar `mcp_registry.json`, `instalar_vf_studio.bat`, `preparar_pasta_vf_studio.bat` e `vf-core/tests/test_studio_setup.py`.
4. Criar `vf-broll/tests/test_broll_phase3_mcp_cli_setup.py` validando as 5 tools MCP, CLI `uv run vf-broll health`, `setup_local.py`, wrappers `.bat` e `AGENTS.md <= 60` linhas.
5. Executar a validação global nos 4 pacotes do workspace.

**Edge Cases e Erros Previstos:**

* `broll_apply` sem `job_state_path` nem `video_path` -> `{"ok": False, "error_code": "missing_broll_input", ...}`.
* `broll_apply` com `local_path` inexistente -> `{"ok": False, "error_code": "broll_asset_missing", ...}`.
* `instalar_vf_studio.bat` alterado -> manter `chcp 65001`, `PYTHONUTF8=1`, `PYTHONIOENCODING=utf-8` e `taskkill` de `vf-cut-mcp.exe` para não quebrar `vf-cut/tests/test_v42_windows_ctc_and_editorial_fixes.py`.

**Validação (PASS/FAIL):**

* **Comando:**
```bash
(cd vf-core && uv run ruff check src tests && uv run pytest -q) && (cd vf-cut && uv run ruff check src tests && uv run pytest -q) && (cd vf-captions && uv run ruff check src tests && uv run pytest -q && uv run vf-captions health) && (cd vf-broll && uv sync --group dev && uv run ruff check src tests && uv run pytest -q && uv run vf-broll health)

```


* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` nos 4 pacotes (`vf-core`, `vf-cut`, `vf-captions`, `vf-broll`), `vf-captions health` e `vf-broll health` com `"ok": true`.
