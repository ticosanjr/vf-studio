## TL;DR

- **Objetivo:** Corrigir os 4 bugs reais descobertos no código `v2.0.0` (`vf-shorts` face tracking fora de sincronia em modo `2b` + `split_screen` sem loop na metade inferior, `vf-motion` `text_behind` fora de sincronia em modo `2b` + `web_scroll` inacessível + templates não responsivos para 9:16) e fechar todas as pendências restantes da auditoria (`vf-core` `validator.py`/`CREDITS.md`/`configure_clean_cli`/`creator`+`license_version`/`stages/`+`*_final.kdenlive`, descoberta `vf-cut*`, `vf-cut` health fail-closed + paridade CLI + fixes de planner/gates/verify/glossário, `vf-captions` reuso `aligned_words.json` + guarda anti-frase-truncada + `range_presets` + `text_corrections`, `vf-broll` retry/over-fetch/relevância/queries EN/upscale warning, `vf-audio` retry/anti-vocal/SFX trim `15–45 s`/loudness warnings + batching `dialogue_a1_norm.wav`).
- **Plano:** 6 fases em ordem sequencial (`Fase 1` -> `Fase 6`).
- **Critério global de pronto:** `ruff check src tests` e `pytest -q` com exit code `0` e `0 failed` nos 7 pacotes (`vf-core`, `vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`, `vf-shorts`, `vf-motion`), todos os `health` retornando `"ok": true` e `vf-core validate-project` validando o envelope final.

## Protocolo de Execução (OpenCode | DeepSeek V4.1 Flash 1017)

- Execute 1 fase por sessão limpa, respeitando estritamente a ordem numérica (`Fase 1` -> `Fase 6`).
- Leia SOMENTE os arquivos listados em `LER` e `EDITAR` da fase atual antes de editar.
- **Proibido:** tocar arquivos fora da lista; truncar código (`...`, `TODO`, `pass`, placeholders); silenciar exceções; desativar, pular ou enfraquecer testes/linters; adicionar dependências não listadas; implementar síntese procedural de áudio/SFX/música ou mídia fake em `src/`; mockar `ffmpeg`/`ffprobe`/`melt` nos testes de mídia (rede HTTP em testes unitários usa `httpx.MockTransport`); gerar `.mp4` automaticamente fora das tools `*_render`; escrever a flag NVENC proibida com underscore sob `src/`; tocar no `opencode.json` global (`~/.config/opencode/` ou `%APPDATA%\opencode`); quebrar `test_v41_package_version` ou `test_v42_installers_show_version_441` no `vf-cut`.
- **Qualidade obrigatória no escopo tocado:** funções curtas e coesas, *early returns*, DRY, tipagem estrita, remoção de código morto e imports não usados.
- **Circuit Breaker:** Execute a validação exata ao final da fase. Em falha, faça no máximo 2 tentativas de correção focada. Persistindo o erro, PARE imediatamente e retorne: arquivo, linha, causa provável e output bruto do erro.

## Fase 1: `vf-core` v1.1 + Setup Resiliente (`vf-cut*`) — Atribuição, `map_edited_window_to_source`, `stages/` + `*_final.kdenlive` e `validator.py` [P0]

### TL;DR

Adiciona `configure_clean_cli()`, `creator`/`license_version`/`source_url` validado, `map_edited_window_to_source()` (usado por `vf-shorts` e `vf-motion` no modo `2b`), helpers de saída limpa (`stages/` + `<stem>_final.kdenlive`), o validador final reutilizável `validator.py` (`vf-core validate-project` + `CREDITS.md`) e descoberta resiliente de pastas versionadas (`vf-cut-4.4.1`) em `tools/vf_studio_setup.py`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
|---|---|---|
| LER | `vf-core/src/vf_core/{contracts,env,envelope,review,cli,__init__}.py` | Inspecionar contratos, envelope, review e CLI atuais |
| LER | `tools/vf_studio_setup.py` | Inspecionar resolução de `package["path"]` e `mcp["project"]` |
| LER | `vf-core/tests/test_studio_setup.py` e `test_core_phase4_envelope.py` | Conferir asserções atuais |
| CRIAR | `vf-core/src/vf_core/validator.py` | `validate_final_project()` verificando trilhas, `0` filtros de usuário com `internal_added="237"`, arquivos físicos existentes, contagem `.mp4 == 0`, status A1 LUFS e atribuições + escrita de `final_validation_report.json` e `CREDITS.md` |
| EDITAR | `vf-core/pyproject.toml` e `vf-core/src/vf_core/__init__.py` | Atualizar versão para `"1.1.0"` e reexportar `configure_clean_cli`, `map_edited_window_to_source`, `canonical_final_kdenlive_path`, `stage_kdenlive_path`, `validate_final_project` |
| EDITAR | `vf-core/src/vf_core/env.py` | Adicionar `configure_clean_cli()` (suprime `DeprecationWarning` de terceiros no stderr + reconfigura stdout/stderr para UTF-8 `errors="replace"`) |
| EDITAR | `vf-core/src/vf_core/contracts.py` | Adicionar `creator: str = ""` e `license_version: str = ""` em `AssetEntry` e `ReviewItem`; validar `source_url` (quando não-vazio: inicia com `http://` ou `https://`, sem espaços e sem truncamento `"..."`) |
| EDITAR | `vf-core/src/vf_core/envelope.py` | Adicionar `map_edited_window_to_source(base: BaseTimeline, start_sec: float, end_sec: float) -> list[dict[str, float]]`, `canonical_final_kdenlive_path(output_dir: Path, stem: str) -> Path` (`<stem>_final.kdenlive`) e `stage_kdenlive_path(output_dir: Path, stem: str, stage: str) -> Path` (`stages/<stem>_<stage>.kdenlive`) |
| EDITAR | `vf-core/src/vf_core/review.py` | Exibir `creator`, `license`, `license_version` e link clicável `source_url` em cada card |
| EDITAR | `vf-core/src/vf_core/cli.py` | Chamar `configure_clean_cli()`, adicionar subcomando `validate-project <kdenlive> --job-state <path> [--output-dir DIR] [--allow-mp4]` e normalizar exit code (`0` se `ok is True`, `1` se `False`) |
| EDITAR | `tools/vf_studio_setup.py` | Implementar `_resolve_package_dir(root, declared_path)` aceitando pasta exata (`vf-cut`) OU pasta versionada (`vf-cut-*`, maior versão) com erro fail-closed `SetupError("package_dir_missing")` e validação pós-gravação garantindo todos os MCPs e guias `MCP_GUIDES/<mcp>-AGENTS.md` presentes |
| CRIAR | `vf-core/tests/test_core_phase5_validator_and_mapping.py` | Testar `configure_clean_cli`, `creator`/`license_version`/`source_url` truncado rejeitado, `map_edited_window_to_source` em `BaseTimeline` multi-corte, `validate_final_project` (PASS, FAIL em MP4 indevido, FAIL em `internal_added` indevido, geração de `CREDITS.md`) e CLI `vf-core validate-project` |
| EDITAR | `vf-core/tests/test_studio_setup.py` | Adicionar teste de bundle com pasta renomeada `vf-cut-4.4.1` provando registro de `vf-cut` no `opencode.json` e cópia de `MCP_GUIDES/vf-cut-AGENTS.md` |
| NÃO TOCAR | `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-audio/*`, `vf-shorts/*`, `vf-motion/*` | Pacotes irmãos tratados nas fases seguintes |

**Contratos e Invariantes:**

- **`map_edited_window_to_source(base: BaseTimeline, start_sec: float, end_sec: float) -> list[dict[str, float]]`:**
  - Percorre os clipes da primeira trilha de vídeo (`V1`) de `base` que intersectam `[start_frame, end_frame)` (respeitando `base.profile.fps_num`/`fps_den`), retornando lista ordenada de `{"edited_start_sec", "edited_end_sec", "source_start_sec", "source_end_sec", "duration_sec"}`.
  - Garante que `sum(duration_sec)` corresponde à cobertura real da janela na `V1` sem confundir tempo editado com tempo bruto.
- **`validate_final_project(kdenlive_path, job_state_path, *, output_dir=None, require_zero_mp4=True, write_reports=True) -> dict[str, Any]`:**
  - Checa: (1) `validate_kdenlive_file(kdenlive_path)["ok"]`; (2) `0` filtros de usuário (`qtblend`, `volume`, `fadein`, `fadeout`, `crop`, `frei0r.c0rners`, `brightness`) com `internal_added="237"`; (3) todos os arquivos referenciados no XML e nos manifestos existem em disco; (4) `mp4_count == 0` em `output_dir` (excluindo `source_video`) quando `require_zero_mp4=True`; (5) resumo de `audio` (`measured_lufs`, `true_peak_dbtp`, `effective_lufs`, `target_reached`); (6) atribuições completas (`creator`, `license`, `license_version`, `source_url`) coletadas offline dos manifestos.
  - Quando `write_reports=True`: escreve atomicamente `final_validation_report.json` e `CREDITS.md` (tabela Markdown pronta para descrição do YouTube) em `output_dir`.
- **`_resolve_package_dir(root, declared)`:** tenta `root / declared`; se ausente, procura `root.glob(f"{declared}-*")` contendo `pyproject.toml` ordenado pela tupla numérica da versão decrescente; se nenhum existir, lança `SetupError(f"package_dir_missing: {declared}")`.

**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Criar `vf-core/src/vf_core/validator.py` e editar `pyproject.toml`, `__init__.py`, `env.py`, `contracts.py`, `envelope.py`, `review.py` e `cli.py`.
3. Editar `tools/vf_studio_setup.py`.
4. Criar `vf-core/tests/test_core_phase5_validator_and_mapping.py` e atualizar `vf-core/tests/test_studio_setup.py`.

**Edge Cases e Erros Previstos:**

- `AssetEntry(source_url="https://flickr.com/photos/123...")` (truncada com `"..."`) ou com espaço -> `ValidationError`.
- `vf-cut-4.4.1` e `vf-cut-4.5.0` presentes lado a lado -> `_resolve_package_dir` escolhe `vf-cut-4.5.0`.
- `validate_final_project` sem `manifests/audio.json` -> valida demais etapas sem falhar e marca `audio_check="not_applicable"`.

**Validação (PASS/FAIL):**

- **Comando:** `cd vf-core && uv run ruff check src tests && uv run pytest -q && uv run vf-core health`
- **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-core health` com `"ok": true`.

## Fase 2: `vf-cut` — Health Fail-Closed, Paridade Total CLI, Trims Aditivos, Pré-Validação de Sugestões e Glossário 5 Âncoras [P0]

### TL;DR

Fecha todas as lacunas reais do `vf-cut` apontadas na auditoria mantendo compatibilidade com os testes legados v1–v4.4 (preservando `__version__ = "4.4.1"`): `cut_health` fail-closed se `aligner.ok` ou `aligner.probe.ok` falhar, CLI com `transcript`, `plan --trim-clips/@arquivo.json`, `configure_clean_cli()` e exit code por `ok`, `_upsert_clip_trims` aditivo, pré-validação de `suggested_action`, separação explícita `export_blocked`/`blocking_reasons` vs `advisory_warnings`, sondagem garantida de `long_silent_gaps` fora de `dry_run`, redução de falsos positivos no `verify`, glossário em 5 âncoras + `post_glossary_candidates` e `cleanup_analysis_wav`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
|---|---|---|
| LER | `vf-cut/src/vf_cut/{cli,mcp_server,planner,planner_trims,planner_gates,asr,verify}.py` | Inspecionar pontos exatos de edição |
| LER | `vf-cut/tests/test_v43_refactor_and_polish.py` e `test_v44_bridge_and_kdenlive26.py` | Conferir limite `planner.py <= 650` linhas e contratos de ponte |
| EDITAR | `vf-cut/src/vf_cut/planner_trims.py` | Alterar `_upsert_clip_trims` para fazer **merge por campo** no mesmo `clip_id` (preserva `trim_start`, `trim_end` e une `excise_ranges` não sobrepostos sem sobrescrever) |
| EDITAR | `vf-cut/src/vf_cut/planner_gates.py` | Adicionar `_validate_suggested_action(action, clips_by_id)` garantindo que todo `trim_start_at_word_index`, `trim_end_before_word_index` e `excise_ranges` sugerido bate com `clip.words[idx].text` (zero `trim_word_mismatch` vindo de sugestão) |
| EDITAR | `vf-cut/src/vf_cut/planner.py` | Garantir em `build_cut_plan(..., dry_run=False)` que `_probe_long_silent_gaps` sonde todos os gaps `"unchecked"` quando `source_path` existir (mantendo `planner.py <= 650` linhas) |
| EDITAR | `vf-cut/src/vf_cut/asr.py` | Ampliar `sample_clips_for_glossary` para 5 âncoras `[10%, 30%, 50%, 70%, 90%]` (teto `100 s`, mantendo compatibilidade com vídeos curtos) e adicionar `extract_post_transcript_glossary_candidates(clips, existing_glossary) -> list[str]` |
| EDITAR | `vf-cut/src/vf_cut/verify.py` | Filtrar falso positivo de eco isolado de 1 token após pontuação terminal forte sem repetição de conteúdo e estruturar separação `pending` vs `confirmed` |
| EDITAR | `vf-cut/src/vf_cut/mcp_server.py` | (1) `_health_impl`: quando `not aligner["ok"]` ou (`probe_aligner=True` e `not aligner["probe"]["ok"]`), definir `ok=False`, `error_code` e `blocking_failures`; (2) `_plan_impl`: retornar `export_blocked`, `blocking_reasons`, `advisory_warnings`, `pending_heard_repetitions`, `confirmed_heard_repetitions`, `unchecked_gaps_count`, `report_paths`; (3) `_analyze_impl`: retornar `post_glossary_candidates`; (4) `_export_impl`: aceitar `cleanup_analysis_wav: bool = False` (remove `work/analysis_16k.wav` somente quando explicitamente `True`) e emitir `stages/<stem>_cut.kdenlive` + `<stem>_final.kdenlive` quando `targets` contiver `"kdenlive"` (mantendo compatibilidade com `output_names`) |
| EDITAR | `vf-cut/src/vf_cut/cli.py` | Chamar `configure_clean_cli()`, adicionar subcomando `transcript`, expandir `health` (`--probe-aligner`), expandir `plan` (`--trim-clips`, `--add-trim-clips`, `--remove-trim-clip-id`, `--discard-ranges`, `--confirm-keep-clip-id`, `--confirm-drop-clip-id`, `--require-full-read` / `--no-require-full-read`, aceitando JSON string ou `@caminho.json` UTF-8) e `export` (`--cleanup-analysis-wav`); retornar exit code `0` iff `payload.get("ok") is True`, senão `1` |
| CRIAR | `vf-cut/tests/test_v45_cli_parity_health_and_gates.py` | Testar: health fail-closed quando `aligner.probe.ok=False`; CLI `transcript`, `plan --trim-clips @arquivo.json` PT-BR, exit code `0`/`1` alinhado a `ok`, zero `DeprecationWarning` no stderr; `_upsert_clip_trims` unindo `excise_ranges` + `trim_end`; pré-validação de `suggested_action`; `export_blocked`/`blocking_reasons` vs `advisory_warnings`; 5 âncoras de glossário + `post_glossary_candidates`; `cleanup_analysis_wav=True` |
| NÃO TOCAR | `vf-cut/src/vf_cut/{__init__,recut}.py`, `vf-cut/pyproject.toml`, `vf-cut/*.bat`, `vf-cut/AGENTS.md` | Preserva contratos v4.1/v4.2 de versão e instaladores |

**Contratos e Invariantes:**

- **`_upsert_clip_trims`:** mescla `trim_start_at_word_index`, `trim_end_before_word_index`, une `excise_ranges` deduplicados (falhando fail-closed com `PlannerError("overlapping_excisions")` se dois `excise_ranges` sobrepuserem) e combina `force = existing.force or incoming.force`.
- **`_validate_suggested_action`:** verifica todo índice sugerido contra `clip.words` antes de anexar em `ResidualRepetition.suggested_action`; se `expected_*_word` divergir, sincroniza com `clip.words[idx].text` ou remove o trim inválido.
- **Health fail-closed (`_health_impl`):** qualquer falha bloqueante (`ffmpeg`, `ffprobe`, `vad_ok`, `aligner.ok`, ou `probe_aligner and not aligner.probe.ok`) força `ok = False` e lista os motivos em `blocking_failures`.
- **CLI (`vf-cut/src/vf_cut/cli.py`):** qualquer argumento JSON aceita `@caminho.json` em `utf-8-sig`, eliminando problemas de acentuação/escaping no PowerShell; exit code sempre alinhado a `bool(payload.get("ok"))`.

**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Editar `vf-cut/src/vf_cut/{planner_trims,planner_gates,planner,asr,verify,mcp_server,cli}.py`.
3. Criar `vf-cut/tests/test_v45_cli_parity_health_and_gates.py`.
4. Rodar `ruff` + toda a suíte `pytest` do `vf-cut` (verificando `test_v41`, `test_v42`, `test_v43`, `test_v44` e `test_v45` 100% verdes).

**Edge Cases e Erros Previstos:**

- `test_v34_asr_hallucinations_and_sample.py` testando `sample_clips_for_glossary` -> garantir que o limite de áudio total (`<= 90 s` ou parâmetro `max_slice_sec`) respeita as asserções existentes desse teste ao distribuir até 5 âncoras.
- `@arquivo_inexistente.json` na CLI -> retorna `{"ok": false, "error_code": "file_not_found", ...}` com exit code `1`.
- `cleanup_analysis_wav=True` quando `analysis_16k.wav` já foi apagado -> noop seguro sem erro.

**Validação (PASS/FAIL):**

- **Comando:** `cd vf-cut && uv run ruff check src tests && uv run pytest -q && uv run vf-cut health`
- **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` em toda a suíte `vf-cut` e `vf-cut health` com `"ok": true`.

## Fase 3: `vf-captions` v1.2 — Reuso `aligned_words.json`, Smart Sem Frase Truncada, `range_presets` e `text_corrections` [P0]

### TL;DR

Evolui `vf-captions` para `v1.2.0`: reutiliza diretamente `work/aligned_words.json` do `vf-cut` antes de rodar inferência CTC, impede momentos smart de terminar em conectores/preposições suspensos (como `"Google One Pessoal ou"`), auto-escala a cobertura smart para vídeos longos (`max_moments=0` -> `12–22%`), expõe `range_presets` por trecho, adiciona `text_corrections` contra erros ASR, aplica `configure_clean_cli()` e grava em `stages/` + `<stem>_final.kdenlive` por padrão.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
|---|---|---|
| LER | `vf-captions/src/vf_captions/{models,aligner,smart_selector,chunker,pipeline,mcp_server,cli}.py` | Inspecionar implementação atual |
| LER | `vf-captions/tests/test_captions_sync_fix.py` e `test_captions_styles_and_smart.py` | Conferir testes existentes |
| EDITAR | `vf-captions/pyproject.toml` e `vf-captions/src/vf_captions/__init__.py` | Atualizar versão para `"1.2.0"` |
| EDITAR | `vf-captions/src/vf_captions/models.py` | Adicionar `range_presets: list[dict[str, Any]] = Field(default_factory=list)` e `reused_cut_alignments: int = 0` em `CaptionPlan` e `CaptionGenerateResult` |
| EDITAR | `vf-captions/src/vf_captions/aligner.py` | Em `align_transcript_ranges(..., cut_aligned_words_path: Path | None = None)`: tentar reaproveitar entradas válidas de `aligned_words.json` do `vf-cut` (timestamps 48 kHz -> segundos) antes de rodar inferência CTC, reportando `reused_cut_alignments` |
| EDITAR | `vf-captions/src/vf_captions/smart_selector.py` | (1) Bloquear término de `SmartCaptionMoment` em token de `_DANGLING_END_TOKENS` (`ou`, `e`, `mas`, `que`, `de`, `do`, `da`, `para`, `com`, `no`, `na`, `a`, `o`, `um`, `uma`, etc.) estendendo até `+2.5 s` para fechar a frase ou recuando 1 sentença; (2) quando `max_moments <= 0`, auto-escalar `max(6, min(28, int(duration // 35)))` mirando `12–22%` de cobertura |
| EDITAR | `vf-captions/src/vf_captions/chunker.py` | Aceitar `text_corrections: Mapping[str, str] | None = None` substituindo termos/frases ASR de forma case-insensitive (preservando `[start_sec, end_sec]`) antes do agrupamento em chunks |
| EDITAR | `vf-captions/src/vf_captions/pipeline.py`, `mcp_server.py`, `cli.py` | Usar `configure_clean_cli()`, detectar `aligned_words.json` ao lado do `job_state` ou em `../work/aligned_words.json`, expor `text_corrections` e `range_presets`, alterar default `smart_max_moments=0` em `captions_suggest_smart`/`captions_generate`, e quando `project_name == ""` gravar `stages/<stem>_captions.kdenlive` + `<stem>_final.kdenlive` (mantendo `use_relative_inside_root=True` e `output / f"{project_name}.kdenlive"` quando `project_name` explícito) |
| EDITAR | `vf-captions/tests/test_captions_sync_fix.py` e `test_captions_styles_and_smart.py` | Testar: reuso de `aligned_words.json` sem invocar o modelo CTC; bloqueio de final `"Google One Pessoal ou"`; cobertura smart `>= 10%` num vídeo de `900 s` com `max_moments=0`; `range_presets` por trecho; `text_corrections={"team minis": "Gemini"}` corrigindo palavras consecutivas |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-broll/*`, `vf-audio/*`, `vf-shorts/*`, `vf-motion/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

- **Isolamento AST mantido:** `0` imports de `vf_cut` em `vf-captions/src/vf_captions/`.
- **Reuso de `aligned_words.json`:** lê o JSON salvo pelo `vf-cut` (`entries: {sha: [Word...]}`), casa palavras por texto normalizado + proximidade de `source_start_sec`/`source_end_sec` (`<= 0.5 s`), converte `start_sample / 48000.0` e `end_sample / 48000.0`, aplica `offset = edited_start - source_start` e pula o forward CTC para essas sentenças.
- **Guarda anti-frase-truncada:** nenhum `SmartCaptionMoment` termina em token de `_DANGLING_END_TOKENS`; se não houver continuação dentro de `+2.5 s`, recua para a sentença anterior válida ou descarta a janela se ficar abaixo de `min_moment_sec`.
- **Retrocompatibilidade:** se `project_name` for passado explicitamente, grava `output / f"{project_name}.kdenlive"`; se `project_name == ""`, grava `<stem>_final.kdenlive` + `stages/<stem>_captions.kdenlive`.

**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Editar `vf-captions/pyproject.toml` e `vf-captions/src/vf_captions/{__init__,models,aligner,smart_selector,chunker,pipeline,mcp_server,cli}.py`.
3. Atualizar `test_captions_sync_fix.py` e `test_captions_styles_and_smart.py`.

**Edge Cases e Erros Previstos:**

- `aligned_words.json` ausente ou com formato inesperado -> ignora sem erro e executa CTC normal.
- `text_corrections` contendo substituição multi-palavra (`"team minis" -> "Gemini"`) -> mescla o span `[w0.start_sec, w1.end_sec]` num único token `"Gemini"` sem quebrar monotonicidade.
- `captions_generate` com `smart_max_moments=8` explícito -> respeita exatamente `8` (retrocompatível).

**Validação (PASS/FAIL):**

- **Comando:** `cd vf-captions && uv run ruff check src tests && uv run pytest -q && uv run vf-captions health`
- **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-captions health` retornando `"ok": true`.

## Fase 4: `vf-broll` v1.2 + `vf-audio` v1.2 — Retry `504`, Relevância/EN/Upscale, Anti-Vocal, Trim SFX `15–45 s` e Atribuição Completa [P0]

### TL;DR

Corrige todas as falhas de provedores e qualidade em `vf-broll` e `vf-audio`: retry/backoff em `429`/`502`/`503`/`504`, over-fetch `4x` + filtro de relevância + queries PT→EN + alerta de upscale em `vf-broll`; filtro anti-vocal (`allow_vocals=False`), recorte RMS do 1º burst (`<= 2.5 s`) em SFX de `15–45 s`, `true_peak_dbtp`/`effective_lufs`/`target_reached` + aviso quando `-16 LUFS` falha e batching de `dialogue_a1_norm.wav` em `vf-audio`; `creator`/`license_version`/`source_url`, `configure_clean_cli()` e `stages/` + `*_final.kdenlive` em ambos.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
|---|---|---|
| LER | `vf-broll/src/vf_broll/{models,providers,slot_selector,pipeline,mcp_server,cli}.py` | Inspecionar implementação atual do `vf-broll` |
| LER | `vf-audio/src/vf_audio/{models,dialogue,providers,pipeline,mcp_server,cli}.py` | Inspecionar implementação atual do `vf-audio` |
| LER | `vf-broll/tests/test_broll_phase{1_providers_and_motion,2_kdenlive_e2e}.py` e `vf-audio/tests/test_audio_phase{1_providers,2_ducking_and_cues,3_kdenlive_e2e}.py` | Conferir testes existentes |
| EDITAR | `vf-broll/pyproject.toml`, `src/vf_broll/__init__.py` e `vf-audio/pyproject.toml`, `src/vf_audio/__init__.py` | Atualizar ambos para `"1.2.0"` |
| EDITAR | `vf-broll/src/vf_broll/models.py` | Adicionar `creator: str = ""`, `license_version: str = ""`, `relevance_score: float = 0.0` em `BrollCandidate` e `creator`/`license_version` em `BrollPlacement` |
| EDITAR | `vf-broll/src/vf_broll/providers.py` | Implementar `_request_with_retry()` (3 tentativas em `429`/`500`/`502`/`503`/`504`/timeout), over-fetch `max(limit * 4, 12)` para não retornar `count=1` ao descartar orientação errada, extração completa de `creator`/`license_version`/`source_url` (rejeitando URLs truncadas com `"..."`), e ranqueamento/filtro de relevância `query` vs `title`/`tags` (descartando resultados off-topic quando houver match relevante ou marcando `low_relevance_match`) |
| EDITAR | `vf-broll/src/vf_broll/slot_selector.py` | Adicionar mapa determinístico PT→EN de conceitos visuais gerando queries limpas em inglês (`"data center server room"`, `"artificial intelligence technology"`, `"office laptop team"`, etc.) no lugar de português fragmentado |
| EDITAR | `vf-broll/src/vf_broll/pipeline.py`, `mcp_server.py`, `cli.py` | Propagar `creator`/`license_version`/`source_url` em `AssetEntry`/`ReviewItem`; emitir aviso `"broll_image_upscaled: ..."` em `result.warnings` quando `source_width < canvas_width`; usar `configure_clean_cli()` e gravar em `stages/` + `<stem>_final.kdenlive` quando `project_name == ""` |
| EDITAR | `vf-audio/src/vf_audio/models.py` | Adicionar `creator: str = ""`, `license_version: str = ""` em `AudioCandidate`/`MusicPlacement`/`SfxPlacement`, e `true_peak_dbtp: float | None = None`, `effective_lufs: float | None = None`, `target_reached: bool = True` em `AudioApplyResult` |
| EDITAR | `vf-audio/src/vf_audio/providers.py` | Implementar `_request_with_retry()`, filtro anti-vocal para `kind="music"` (`allow_vocals: bool = False`, bloqueando `"vocal"`, `"lyrics"`, `"singing"`, `"choir"`, `"rap"`, `"voice"`, `"spoken"` e acrescentando `"instrumental"` à query), aceitar SFX online até `45 s` recortando automaticamente o 1º burst ativo (`<= 2.5 s`) via `read_wav_mono_float32` + fade-out `0.08 s` em `prepare_audio_wav(..., trim_sfx_max_sec=2.5)`, e extrair `creator`/`license_version`/`source_url` completos |
| EDITAR | `vf-audio/src/vf_audio/dialogue.py` | Otimizar `build_normalized_dialogue_wav()` agrupando até `16` clipes por invocação FFmpeg (`filter_complex_script` via `vf_core.ffmpeg.build_filter_complex_args`) em vez de 1 spawn por clipe |
| EDITAR | `vf-audio/src/vf_audio/pipeline.py`, `mcp_server.py`, `cli.py` | Persistir `true_peak_dbtp`, `effective_lufs`, `target_reached` em `manifests/audio.json` e `AudioApplyResult`; emitir aviso explícito `"dialogue_lufs_target_not_reached"` quando `target_reached is False`; expor `allow_vocals: bool = False` em `audio_search`; propagar `creator`/`license_version` em `AssetEntry`/`ReviewItem`; usar `configure_clean_cli()` e gravar em `stages/` + `<stem>_final.kdenlive` quando `project_name == ""` |
| EDITAR | `vf-broll/tests/test_broll_phase{1_providers_and_motion,2_kdenlive_e2e}.py` e `vf-audio/tests/test_audio_phase{1_providers,2_ducking_and_cues,3_kdenlive_e2e}.py` | Testar: retry `504 -> 200`, over-fetch `4x` com descarte de orientação, relevância descartando `"Google Goggles"` para `"data center server room"`, queries EN, `broll_image_upscaled` warning, `creator`/`license_version`, rejeição de `"Electro Vocal Mix"`, recorte RMS de SFX `22 s -> <= 2.5 s`, `true_peak_dbtp` + `dialogue_lufs_target_not_reached` warning em `track_gain` limitado por pico, e `build_normalized_dialogue_wav` em lote com `20` clipes |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-shorts/*`, `vf-motion/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

- **`_request_with_retry` (ambos):** retenta até 3 vezes em `{429, 500, 502, 503, 504}` e `httpx.TimeoutException`, com `retry_delays=(0.4, 1.2)` (configurável para `(0.0, 0.0)` em testes).
- **Anti-vocal (`vf-audio/providers.py`):** com `allow_vocals=False`, faixas contendo termos da blocklist (`vocal`, `lyrics`, `singing`, `singer`, `choir`, `rap`, `spoken`, `voice`, `acapella`) são descartadas; com `allow_vocals=True`, permitidas.
- **Trim RMS de SFX longo (`vf-audio/providers.py`):** quando `kind == "sfx"` e `15.0 < duration <= 45.0`, mede RMS 10 ms via `read_wav_mono_float32`, acha 1º ponto `>= noise_floor + 12 dB`, recorta `[max(0, onset - 0.05), onset + trim_sfx_max_sec]` com fade-out `0.08 s`; se áudio for silêncio puro, descarta o candidato.
- **Loudness auditável (`vf-audio/pipeline.py`):** `target_reached = abs(effective_lufs - dialogue_target_lufs) <= 1.5` (ou `True` se `normalize_dialogue=False`); sempre que `target_reached is False`, adiciona `"dialogue_lufs_target_not_reached"` em `result.warnings`.

**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Editar `vf-broll` (`pyproject.toml`, `src/vf_broll/*`) e seus testes.
3. Editar `vf-audio` (`pyproject.toml`, `src/vf_audio/*`) e seus testes.

**Edge Cases e Erros Previstos:**

- `build_normalized_dialogue_wav` com 1 único clipe -> usa fluxo simples sem `concat` desnecessário; com `> 16` clipes -> divide em macro-blocos de 16 clipes e concatena os blocos.
- Openverse retornando `creator=None` -> grava `"Unknown"` sem falhar validação.
- SFX de `50 s` (`> 45 s`) -> rejeitado imediatamente sem baixar.

**Validação (PASS/FAIL):**

- **Comando:** `(cd vf-broll && uv run ruff check src tests && uv run pytest -q && uv run vf-broll health) && (cd vf-audio && uv run ruff check src tests && uv run pytest -q && uv run vf-audio health)`
- **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` em `vf-broll` e `vf-audio` e ambos os `health` com `"ok": true`.

## Fase 5: Hotfix Modo `2b` em `vf-shorts` v1.1 e `vf-motion` v1.1 (Sincronia Real em Clipes Cortados, Loop Split-Screen, `web_scroll` e Templates 9:16) [P0]

### TL;DR

Corrige os 4 bugs reais descobertos na leitura da `v2.0.0`: (1) `vf-shorts` passa a mapear `track_speaker_centers` pelos intervalos reais de `source_video` via `map_edited_window_to_source(base_timeline)` em modo `2b`, faz loop/tiling do `bottom_media_path` curto no `split_screen` para nunca deixar tela preta, protege `hook_selector` contra conectores suspensos e adapta janelas em vídeos curtos para entregar 3 Shorts; (2) `vf-motion` extrai o apresentador de `text_behind` costurando os clipes reais de `BaseTimeline` no intervalo `[start_sec, end_sec]` (sincronia exata em modo `2b`), expõe `web_scroll` no MCP/pipeline e torna os 6 templates responsivos para `16:9` e `9:16`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
|---|---|---|
| LER | `vf-core/src/vf_core/envelope.py` | Usar `map_edited_window_to_source` |
| LER | `vf-shorts/src/vf_shorts/{face_tracker,hook_selector,pipeline,cli}.py` | Inspecionar rastreamento, split-screen, ganchos e CLI |
| LER | `vf-motion/src/vf_motion/{models,templates,renderer,subject_matte,pipeline,mcp_server,cli}.py` | Inspecionar `text_behind`, `web_scroll`, templates e MCP |
| LER | `vf-shorts/tests/test_shorts_phase{1_hooks_and_tracker,2_kdenlive_e2e}.py` e `vf-motion/tests/test_motion_phase{1_templates_and_render,2_kdenlive_and_mcp}.py` | Conferir testes existentes |
| EDITAR | `vf-shorts/pyproject.toml` e `vf-shorts/src/vf_shorts/__init__.py` | Atualizar versão para `"1.1.0"` |
| EDITAR | `vf-shorts/src/vf_shorts/face_tracker.py` | Adicionar `track_speaker_centers_from_segments(video_path, source_segments, *, sample_fps=2.0)` amostrando cada segmento real `source_start_sec..source_end_sec` e remapeando `time_sec` para o tempo local do Short `[0, short_duration]` (mantendo `track_speaker_centers(video, start, end)` como wrapper retrocompatível) |
| EDITAR | `vf-shorts/src/vf_shorts/hook_selector.py` | Bloquear término de gancho em conector/preposição suspenso e, quando o vídeo for `< 90 s` e `max_hooks >= 3`, adaptar `min_duration_sec` (até `12.0 s`) para retornar até 3 ganchos distintos quando possível |
| EDITAR | `vf-shorts/src/vf_shorts/pipeline.py` e `cli.py` | (1) Usar `map_edited_window_to_source(base, start_sec, end_sec)` -> `track_speaker_centers_from_segments()`; (2) em `layout="split_screen"` com vídeo `bottom_media_path` mais curto que `short_duration`, repetir o clipe em segmentos contíguos até cobrir `100%` de `short_frames` (zero tela preta na metade inferior); (3) chamar `configure_clean_cli()` e normalizar exit code no CLI |
| EDITAR | `vf-motion/pyproject.toml` e `vf-motion/src/vf_motion/__init__.py` | Atualizar versão para `"1.1.0"` |
| EDITAR | `vf-motion/src/vf_motion/models.py` | Adicionar `"web_scroll"` em `MotionPlacementKind`, campos `url: str = ""` e `scroll_speed_px_s: float = Field(default=120.0, ge=0.0)` em `MotionPlacement` e `creator`/`license_version` |
| EDITAR | `vf-motion/src/vf_motion/templates.py` | Tornar `_BASE_CSS` e os 6 templates responsivos usando `width`/`height` (layout adaptado quando `height > width` em `9:16` sem corte horizontal) |
| EDITAR | `vf-motion/src/vf_motion/subject_matte.py` | Adicionar `render_foreground_alpha_webm_from_segments(source_video, source_segments, output_webm, ...)` extraindo e costurando os frames exatos dos clipes reais de `BaseTimeline` antes de aplicar segmentação alfa (mantendo `render_foreground_alpha_webm` retrocompatível) |
| EDITAR | `vf-motion/src/vf_motion/pipeline.py`, `mcp_server.py`, `cli.py` | (1) Em `text_behind`, usar `map_edited_window_to_source(base, placement.start_sec, placement.end_sec)` -> `render_foreground_alpha_webm_from_segments()`; (2) suportar `kind="web_scroll"` em `apply_motion_project` e expor tool `motion_capture_web_scroll` (6ª tool MCP); (3) usar `configure_clean_cli()`, `creator`/`license_version`, e gravar `stages/<stem>_motion.kdenlive` + `<stem>_final.kdenlive` quando `project_name == ""` |
| EDITAR | `vf-shorts/tests/test_shorts_phase{1_hooks_and_tracker,2_kdenlive_e2e}.py` e `vf-motion/tests/test_motion_phase{1_templates_and_render,2_kdenlive_and_mcp}.py` | Testar: (1) `vf-shorts` modo `2b` multi-corte verificando que `track_speaker_centers_from_segments` amostra os `source_start_sec` reais (não os tempos editados) e `split_screen` com vídeo inferior de `1.5 s` sobre Short de `4.0 s` gerando múltiplos clipes cobrindo até o último frame no `melt.exe` (pixel inferior verde em `t=3.5 s`); (2) `vf-motion` `text_behind` em `BaseTimeline` com corte interno (metade vermelha `[0..2 s]` descartada, metade azul `[4..7 s]` mantida -> apresentador recortado em `t=1.0 s` editado tem cor azul, provando sincronia real no `melt.exe`), templates em `1080x1920`, `motion_capture_web_scroll` (6 tools MCP) |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-audio/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

- **`vf-shorts` loop de `bottom_media_path`:** se `bottom_media` for vídeo com `bottom_available_frames < short_frames`, emite `ceil(short_frames / bottom_available_frames)` `KdenliveClipItem`s contíguos na `V2` apontando para o mesmo `bottom_asset` (1 único item no Project Bin), fechando exatamente em `timeline_in_frame + duration_frames == short_frames`.
- **`vf-motion` sincronia `text_behind` em modo `2b`:** `render_foreground_alpha_webm_from_segments` extrai os frames de cada segmento retornado por `map_edited_window_to_source(base, start_sec, end_sec)` em ordem sequencial, garantindo que o recorte em `V4` casa frame a frame com o `V1` mesmo atravessando cortes da decupagem.
- **6 Tools MCP do `vf-motion`:** `motion_health`, `motion_templates`, `motion_render_graphic`, `motion_capture_web_scroll`, `motion_apply`, `motion_render`.

**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Editar `vf-shorts` (`pyproject.toml`, `src/vf_shorts/*`) e seus testes.
3. Editar `vf-motion` (`pyproject.toml`, `src/vf_motion/*`) e seus testes (lembrando de atualizar a asserção de contagem de tools MCP para `6` em `test_motion_phase2_kdenlive_and_mcp.py` e documentar `motion_capture_web_scroll` em `vf-motion/AGENTS.md` `<= 60` linhas).

**Edge Cases e Erros Previstos:**

- `bottom_media_path` vídeo de `0.15 s` -> rejeitado fail-closed (`broll_video_too_short` / `short_bottom_media_too_short`).
- `text_behind` sobre `BaseTimeline` cuja janela `[start_sec, end_sec]` não intersecta nenhum clipe de `V1` -> `ValueError("motion_out_of_bounds")`.
- `motion_capture_web_scroll` com URL inválida (`ftp://` ou vazia) -> `ValidationError`.

**Validação (PASS/FAIL):**

- **Comando:** `(cd vf-shorts && uv run ruff check src tests && uv run pytest -q && uv run vf-shorts health) && (cd vf-motion && uv run ruff check src tests && uv run pytest -q && uv run vf-motion health)`
- **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` em `vf-shorts` e `vf-motion` e ambos os `health` com `"ok": true`.

## Fase 6: Consolidação `vf-studio` v2.1.0 — Receitas (`*_final.kdenlive` + `validate-project` + `CREDITS.md`), Docs Sincronizados e Validação Global [P1]

### TL;DR

Atualiza `recipes/teste_completo.md` e `recipes/youtube.md` para o novo contrato (`<stem>_final.kdenlive`, `stages/`, `allow_vocals=False`, `vf-core validate-project`, `CREDITS.md`, 3 Shorts distintos e `0` `.mp4`), sincroniza versões/docs em `AGENTS.md`/`README.md`/wrappers `.bat` de `vf-broll`/`vf-audio`/`vf-captions`/`vf-shorts`/`vf-motion` e executa a suíte completa de todos os 7 pacotes.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
|---|---|---|
| LER | `recipes/{teste_completo,youtube,shorts,decupar}.md` | Conferir instruções atuais |
| LER | `instalar_vf_studio.bat`, `preparar_pasta_vf_studio.bat`, `README.md` | Conferir cabeçalhos de versão e instruções |
| LER | `vf-core/tests/test_studio_setup.py` | Conferir contrato da receita `/teste-completo` |
| LER | `vf-cut/tests/test_v42_windows_ctc_and_editorial_fixes.py` | Conferir guardas contratuais sobre `instalar_vf_studio.bat` |
| EDITAR | `recipes/teste_completo.md` e `recipes/youtube.md` | Atualizar para: (1) `<stem>_final.kdenlive` único na raiz da saída (etapas intermediárias em `stages/`); (2) `vf-cut` checando `export_blocked == false` e `post_glossary_candidates`; (3) `vf-captions` com `smart_max_moments=0` e `text_corrections` se necessário; (4) `vf-broll` com `>= 1 vídeo + 1 imagem / 45 s`; (5) `vf-audio` com `allow_vocals=False`, `dialogue_mode="auto"`, `>= 3` SFX; (6) `vf-motion` gravando `<stem>_final.kdenlive`; (7) `vf-shorts` gerando `short_01`, `short_02`, `short_03` com legendas 9:16; (8) etapa obrigatória `vf-core validate-project <stem>_final.kdenlive --job-state <job_state>` gerando `final_validation_report.json` e `CREDITS.md` |
| EDITAR | `instalar_vf_studio.bat`, `preparar_pasta_vf_studio.bat`, `README.md` | Atualizar versão para `vf-studio v2.1.0` preservando todas as linhas exigidas por `test_v42_windows_ctc_and_editorial_fixes.py` |
| EDITAR | `vf-broll/{AGENTS.md,README.md,instalar_vf_broll.bat,preparar_pasta_vf_broll.bat}`, `vf-audio/{AGENTS.md,README.md,instalar_vf_audio.bat,preparar_pasta_vf_audio.bat}`, `vf-captions/{AGENTS.md,README.md}`, `vf-shorts/{AGENTS.md,README.md}`, `vf-motion/{AGENTS.md,README.md}` | Sincronizar versões (`1.2.0` / `1.1.0`), novos parâmetros (`allow_vocals`, `dialogue_mode`, `text_corrections`, `motion_capture_web_scroll`) mantendo todo `AGENTS.md <= 60` linhas |
| EDITAR | `vf-core/tests/test_studio_setup.py` | Atualizar asserções de contrato de `recipes/teste_completo.md` exigindo `_final.kdenlive`, `validate-project`, `CREDITS.md`, `allow_vocals`, `45`, `short_01`, `short_02`, `short_03` e todos os 6 MCPs |
| NÃO TOCAR | `vf-cut/src/*`, `vf-cut/AGENTS.md`, `vf-cut/*.bat` | Protegidos pelos testes contratuais do `vf-cut` |

**Contratos e Invariantes:**

- Todo `AGENTS.md` de pacote permanece `<= 60` linhas e cita apenas tools efetivamente registradas no respectivo servidor FastMCP.
- `recipes/teste_completo.md` exige explicitamente: `cut_health(probe_aligner=True)`, `export_blocked == false`, `smart_max_moments=0`, `density_sec=45.0` (`1 vídeo + 1 imagem / 45 s`), `allow_vocals=False`, `dialogue_mode="auto"`, `<stem>_final.kdenlive`, `short_01`/`short_02`/`short_03`, `vf-core validate-project` e `CREDITS.md`, com `0` `.mp4` automático.

**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Editar `recipes/teste_completo.md`, `recipes/youtube.md`, `instalar_vf_studio.bat`, `preparar_pasta_vf_studio.bat` e `README.md`.
3. Sincronizar docs/wrappers dos pacotes irmãos (mantendo `AGENTS.md <= 60` linhas).
4. Atualizar `vf-core/tests/test_studio_setup.py`.
5. Executar a validação global nos 7 pacotes.

**Edge Cases e Erros Previstos:**

- `test_wrappers_agents_and_readme_contract` nos pacotes `vf-captions`/`vf-broll`/`vf-audio`/`vf-shorts`/`vf-motion` -> verificar que todo texto obrigatório exigido por esses testes continua presente ao atualizar versões nos `README.md`/`AGENTS.md`/`.bat`.
- `instalar_vf_studio.bat` -> manter `chcp 65001`, `PYTHONUTF8=1`, `PYTHONIOENCODING=utf-8` e `taskkill` de todos os 6 `*-mcp.exe`.

**Validação (PASS/FAIL):**

- **Comando:**
  ```bash
  (cd vf-core && uv run ruff check src tests && uv run pytest -q && uv run vf-core health) && (cd vf-cut && uv run ruff check src tests && uv run pytest -q && uv run vf-cut health) && (cd vf-captions && uv run ruff check src tests && uv run pytest -q && uv run vf-captions health) && (cd vf-broll && uv run ruff check src tests && uv run pytest -q && uv run vf-broll health) && (cd vf-audio && uv run ruff check src tests && uv run pytest -q && uv run vf-audio health) && (cd vf-shorts && uv run ruff check src tests && uv run pytest -q && uv run vf-shorts health) && (cd vf-motion && uv run ruff check src tests && uv run pytest -q && uv run vf-motion health) 
