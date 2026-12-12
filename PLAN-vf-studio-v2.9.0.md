## TL;DR

* **Objetivo:** Corrigir todos os defeitos visuais, editoriais e operacionais detectados no teste real de 6 vídeos + 18 Shorts e evoluir o `vf-studio` para `v2.9.0`: zerar `attributions_complete=false` em `captions_ass` e `PermissionError` em `progress.json` no Windows; persistir chaves de API em `~/.vf-studio/.env` entre atualizações; eliminar legendas travadas e caixas sobrepostas no `.ass`; tornar WebMs legíveis (fontes grandes + tempo mínimo de leitura + sincronia por `anchor_text` + sem dupla renderização) e sem sobreposição indevida com B-roll ou legendas; restringir `camera_fx` a ênfases semânticas reais e SFX aos 4 efeitos básicos curtos (`<= 3.5 s`) alinhados a mudanças de tela; adicionar recorte de rosto sem corte de borda e o layout `screen_speaker_split` nos Shorts (cabeça em cima, tela embaixo); e corrigir os erros operacionais do `vf-cut` e a ordem do pipeline nas receitas.
* **Plano:** 7 fases em ordem sequencial (`Fase 1` -> `Fase 7`).
* **Critério global de pronto:** `ruff check src tests` e `pytest -q` com exit code `0` e `0 failed` nos 7 pacotes (`vf-core`, `vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`, `vf-shorts`, `vf-motion`) + `tools/{configure_apis,vf_studio_setup}.py`, todos os `health` retornando `"ok": true`, `PLAN-vf-studio-v2.{7,8}.0.md` removidos e provas reais via `melt.exe`.

## Protocolo de Execução (OpenCode | DeepSeek V4.1 Flash 1017)

* Execute 1 fase por sessão limpa, respeitando estritamente a ordem numérica (`Fase 1` -> `Fase 7`).
* Leia SOMENTE os arquivos listados em `LER` e `EDITAR` da fase atual antes de editar.
* **Proibido:** tocar arquivos fora da lista; criar/estender exportadores DaVinci Resolve, Premiere ou Recut; importar `vf_cut` em `vf-core` ou `vf-captions`; alterar `vf-cut/__init__.py`, `vf-cut/pyproject.toml`, `vf-cut/AGENTS.md`, `vf-cut/*.bat` ou `vf-cut/src/vf_cut/recut.py`; truncar código (`...`, `TODO`, `pass`, placeholders); silenciar exceções; desativar, pular ou enfraquecer testes/linters; adicionar dependências não listadas; implementar síntese procedural de áudio/SFX/música ou mídia fake em `src/`; mockar `ffmpeg`/`ffprobe`/`melt` nos testes de mídia (HTTP em testes unitários usa `httpx.MockTransport`); gerar `.mp4` automaticamente fora das tools `*_render`; escrever a flag NVENC proibida com underscore sob `src/`; tocar no `opencode.json` global (`~/.config/opencode/` ou `%APPDATA%\opencode`).
* **Qualidade obrigatória no escopo tocado:** funções curtas e coesas, *early returns*, DRY, tipagem estrita, remoção de código morto e imports não usados.
* **Circuit Breaker:** Execute a validação exata ao final da fase. Em falha, faça no máximo 2 tentativas de correção focada. Persistindo o erro, PARE imediatamente e retorne: arquivo, linha, causa provável e output bruto do erro.

## Fase 1: `vf-core` v1.7 + `configure_apis.py` — Retry Windows (`WinError 5`), `.env` Persistente (`~/.vf-studio/.env`), Validador `captions_ass` + `--summary` e Anticolisão `V2 × V3` no Envelope [P0]

### TL;DR

Elimina os bloqueadores globais do teste de 6 vídeos: retry com backoff contra `PermissionError` (`[WinError 5]`) em `write_text_atomic`/`TaskProgress`, chaves de API persistentes em `~/.vf-studio/.env` entre versões, isenção de `captions_ass` gerado no `validator.py` + flag `--summary` no CLI e bloqueio determinístico de sobreposição `V2` (B-roll) × `V3` (motion) em `envelope.py`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-core/src/vf_core/{workspace,progress,env,validator,envelope,cli,__init__}.py` e `tools/configure_apis.py` | Inspecionar escrita atômica, loader `.env`, validador de atribuições, compilador de envelope e CLI |
| LER | `vf-core/tests/{test_core_phase4_envelope,test_core_phase5_validator_and_mapping,test_core_phase6_themes_env_workspace,test_configure_apis}.py` | Conferir asserções existentes antes de editar |
| EDITAR | `vf-core/pyproject.toml` e `vf-core/src/vf_core/__init__.py` | Atualizar versão para `"1.7.0"` e reexportar `user_env_path` e `resolve_shared_cache_dir` |
| EDITAR | `vf-core/src/vf_core/workspace.py` | (1) Em `write_text_atomic`, envolver `os.replace(temporary, target)` em loop de até `5` tentativas com backoff (`0.02, 0.05, 0.10, 0.20, 0.40 s`) quando ocorrer `PermissionError` (Windows Defender/indexer lock), limpando `.tmp` em falha definitiva; (2) adicionar `resolve_shared_cache_dir(output_dir: Path, shared_cache_dir: str | Path | None = None) -> Path` (precedência: argumento explícito -> env `VF_STUDIO_CACHE_DIR` -> `output_dir / "cache"`) |
| EDITAR | `vf-core/src/vf_core/progress.py` | Em `TaskProgress._write_locked`, tolerar `PermissionError` residual apenas na gravação do heartbeat (registrando última falha sem abortar renders longos quando o arquivo estiver temporariamente bloqueado pelo antivírus) |
| EDITAR | `vf-core/src/vf_core/env.py` e `tools/configure_apis.py` | (1) Em `env.py`, adicionar `user_env_path() -> Path` retornando `Path.home() / ".vf-studio" / ".env"`; em `load_workspace_env()`, carregar primeiro `.env` do workspace e depois preencher chaves ausentes/vazias a partir de `user_env_path()` (sobrescrita local vence, mas chaves sobrevivem a novas pastas de versão!); (2) em `tools/configure_apis.py`, quando `--env-file` NÃO for passado explicitamente, ler de workspace + `user_env_path()` e gravar em `user_env_path()` (e também espelhar no `.env` local se já existir), preservando `--env-file` isolado para testes |
| EDITAR | `vf-core/src/vf_core/validator.py` | (1) Em `_collect_attributions`, isentar automaticamente ativos gerados internamente (`kind in {"captions", "subtitle", "subtitles"}` ou `asset_id == "captions_ass"` ou `provider in {"generated", "vf-captions", "vf-motion"}` ou `license in {"generated", "local_curated"}`), eliminando o falso `attributions_complete=false` em `6/6` vídeos; (2) só declarar `V4` (`presenter_matte`) em `video_track_roles` quando existir pelo menos 1 asset realmente colocado em `V4` (`z_hint >= 30`, não em fallback `sign_only` em `V3`) |
| EDITAR | `vf-core/src/vf_core/envelope.py` | Ao compilar `V2` (B-roll) e `V3` (motion graphics), coletar janelas `[start_sec, end_sec]` de todos os assets de `V3` cujo `meta.get("allow_broll_overlap")` não seja `True`; suprimir (ou aparar fora da janela `V3` se sobrar `>= 2.0 s` livre) qualquer clipe de `V2` que intersectar essas janelas de `V3`, garantindo que imagem/vídeo B-roll e WebM não se sobreponham indevidamente |
| EDITAR | `vf-core/src/vf_core/cli.py` | Adicionar flag `--summary` em `validate-project`: imprime JSON compacto UTF-8 (`ok`, `mp4_count`, `missing_files_count`, `attributions_complete`, `incomplete_attributions`, `audio_loudness`, `report_path`, `credits_path`) sem despejar toda a lista de atribuições inline |
| EDITAR | `vf-core/tests/{test_core_phase4_envelope,test_core_phase5_validator_and_mapping,test_core_phase6_themes_env_workspace,test_configure_apis}.py` | Testar: `write_text_atomic` recuperando após 2 `PermissionError` simulados em `os.replace`; `TaskProgress` sobrevivendo a `PermissionError` persistente sem derrubar caller; `load_workspace_env` carregando fallback de `user_env_path()` e respeitando precedência local; `validator.py` retornando `attributions_complete=True` com `captions_ass` (`license="unknown"`) e omitindo `V4` sem asset `z_hint>=30`; `envelope.py` suprimindo B-roll `V2` sobreposto a WebM `V3` (e mantendo quando `allow_broll_overlap=True`); `vf-core validate-project --summary` |
| NÃO TOCAR | `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-audio/*`, `vf-shorts/*`, `vf-motion/*` | Pacotes irmãos tratados nas fases seguintes |

**Contratos e Invariantes:**

* **`write_text_atomic` retry:** tenta `os.replace` até `5` vezes em `PermissionError` (`0.02, 0.05, 0.10, 0.20, 0.40 s`); qualquer outra `OSError` falha imediatamente e remove o `.tmp`.
* **Precedência de `.env`:** `os.environ` já preenchido > `.env` do workspace/projeto > `~/.vf-studio/.env` (nunca sobrescreve variável já definida).
* **Anticolisão `V2 × V3` no envelope:** nenhum clipe de `V2` compartilha frame com clipe de `V3` que não tenha `meta["allow_broll_overlap"] is True`.
* **Atribuição honesta sem falso negativo:** `captions_ass` interno nunca marca `attributions_complete=False`, enquanto mídia externa (`broll`/`audio`) com `license="unknown"` continua marcando `attributions_complete=False`.

**Passos (ordem estrita):**

1. Ler todos os arquivos listados em `LER`.
2. Editar `pyproject.toml`, `__init__.py`, `workspace.py`, `progress.py`, `env.py`, `validator.py`, `envelope.py`, `cli.py` e `tools/configure_apis.py`.
3. Atualizar os 4 arquivos de teste listados.

**Edge Cases e Erros Previstos:**

* `test_configure_apis.py` executando com `--env-file <tmp>` -> usa estritamente `<tmp>` sem ler nem gravar `~/.vf-studio/.env` real do desenvolvedor.
* B-roll `V2` cobrindo `10..15 s` e WebM `V3` cobrindo `11..16 s` -> sobra `< 2.0 s` (`10..11 s`), logo o B-roll `V2` inteiro é suprimido na compilação (zero flash de `1 s`).
* `V3` com `allow_broll_overlap=True` explícito -> ambos `V2` e `V3` permanecem na timeline.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-core && uv run ruff check src tests ../tools/configure_apis.py ../tools/vf_studio_setup.py && uv run pytest -q && uv run vf-core health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-core health` com `"ok": true`.

## Fase 2: `vf-captions` v1.8 — Fim Definitivo da Legenda Travada, Zero Caixas Sobrepostas e Anticolisão `smart` com B-roll + WebM [P0]

### TL;DR

Elimina os dois defeitos visuais remanescentes das legendas: (1) divide chunks em pausas `>= 0.40 s`, impõe teto de duração em **toda** palavra (nunca estendendo evento sobre silêncio) e aplica clamp RMS sobre palavras longas e caudas; (2) elimina caixas/linhas sobrepostas desativando zoom de fonte em estilos `BorderStyle=3` (`max_lines=1`, `outline<=6`) e limitando pop em `BorderStyle=1` (`<= 108%`); (3) evita colocar legendas `smart` sobre janelas de WebMs (`V3`) e B-rolls (`V2`), emitindo `provider="generated"`/`license="generated"` para `captions_ass`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-captions/src/vf_captions/{presets,chunker,ass_writer,aligner,smart_selector,pipeline,mcp_server}.py` | Inspecionar `_active_word_events`, presets `BorderStyle=3`, quebra de chunks, `clamp_chunks_to_edited_audio` e `select_smart_caption_ranges` |
| LER | `vf-captions/tests/{test_captions_phase1_ass,test_captions_styles_and_smart,test_captions_sync_fix,test_captions_v11_e2e_melt}.py` | Conferir contratos de estilo (`_STYLE_CONTRACT`), sincronia e renderização no `melt.exe` |
| EDITAR | `vf-captions/pyproject.toml` e `vf-captions/src/vf_captions/__init__.py` | Atualizar versão para `"1.8.0"` |
| EDITAR | `vf-captions/src/vf_captions/presets.py` | (1) Em todos os presets com `border_style == 3` (`yt_minimal_box` e caixas opacas), garantir `max_lines = 1`, `outline <= 6.0` e `active_scale_pct = 100` (zero crescimento de caixa que invade linha/palavra vizinha); (2) em presets `border_style == 1`, limitar `active_scale_pct <= 106` (evitando sobreposição de glifos entre palavras/linhas) mantendo contraste forte via `active_ass_color` + negrito |
| EDITAR | `vf-captions/src/vf_captions/chunker.py` | (1) Quebrar obrigatoriamente um chunk sempre que o silêncio entre duas palavras consecutivas for `>= 0.40 s` (`next_word.edited_start_sec - prev_word.edited_end_sec >= 0.40`); (2) aplicar teto físico `max_word_sec = max(0.45, min(1.25, len(word.text) * 0.11 + 0.22))` a **toda** palavra (não apenas à última do chunk) quando sua duração medida exceder `max_word_sec` seguida de silêncio ou fim de chunk; (3) garantir `chunk.end_sec <= chunk.words[-1].end_sec + 0.12` |
| EDITAR | `vf-captions/src/vf_captions/ass_writer.py` | (1) Em `_active_word_events`: nunca esticar `end` de uma palavra sobre uma pausa `> 0.15 s` até `next_word.start_sec` (`end = min(word.end_sec + 0.12, next_word.start_sec)` quando houver próxima palavra; para a última palavra `end = min(chunk.end_sec, word.end_sec + 0.12)`); (2) quando `chunk.preset.border_style == 3`, nunca emitir `\fscx`/`\fscy` acima de `100` (apenas cor ativa + `\b1`, eliminando caixas sobrepostas entre palavras!); (3) quando `border_style == 1`, limitar `pop = min(scale + 2, 108)` |
| EDITAR | `vf-captions/src/vf_captions/aligner.py` | Em `clamp_chunks_to_edited_audio`: (1) verificar silêncio RMS 10 ms não só na cauda da última palavra mas também em qualquer palavra interna com duração `> 0.75 s` (encurtando para `last_active_end + 0.10 s` se houver `>= 100 ms` de silêncio ao final da palavra); (2) retornar contador de chunks/palavras clampados em vez de emitir N warnings repetidos `tail_linger_clamped` |
| EDITAR | `vf-captions/src/vf_captions/smart_selector.py` e `vf-captions/src/vf_captions/pipeline.py` | (1) Adicionar `blocked_windows: Sequence[tuple[float, float]] = ()` em `select_smart_caption_ranges()` para pular momentos que sobreponham WebMs `V3` (e B-rolls `V2` quando houver janelas livres suficientes); (2) em `pipeline.py`, carregar automaticamente janelas de `manifests/motion.json` (todos os overlays `V3`) e `manifests/broll.json` (se presentes em `JobState`) e passá-las como `blocked_windows` em `caption_mode="smart"` (além de manter anticolisão `\an8` para `full`/`ranges`); (3) gravar `provider="generated"` e `license="generated"` no `AssetEntry` de `captions_ass` em `manifests/captions.json`; (4) substituir spam de `tail_linger_clamped` por 1 única chave numérica `clamped_chunks_count` no resultado/manifesto |
| EDITAR | `vf-captions/tests/{test_captions_phase1_ass,test_captions_styles_and_smart,test_captions_sync_fix}.py` | Atualizar `_STYLE_CONTRACT` apenas onde o preset mudou para corrigir sobreposição de caixas; testar: (a) pausa interna de `1.8 s` entre duas palavras dividindo o chunk e deixando silêncio limpo sem legenda travada no `.ass`; (b) estilo `BorderStyle=3` gerando `0` tags `\fscx`/`\fscy` > 100 e `max_lines == 1`; (c) `caption_mode="smart"` evitando janelas de `manifests/motion.json` e `manifests/broll.json`; (d) `captions_ass` gravado com `provider="generated"`, `license="generated"` e sem warning repetido `tail_linger_clamped`; (e) isolamento AST (`0` imports de `vf_cut`) mantido |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-broll/*`, `vf-audio/*`, `vf-shorts/*`, `vf-motion/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **Zero legenda travada em pausa:** para qualquer par de palavras consecutivas com silêncio `>= 0.40 s`, o chunk é partido; nenhum evento `Dialogue:` em `_active_word_events` excede `word.end_sec + 0.15 s`.
* **Zero sobreposição de caixas (`BorderStyle=3`):** eventos de presets `border_style == 3` têm `max_lines == 1`, zero `\fscx`/`\fscy` diferente de `100`, e `outline <= 6.0`.
* **Isolamento AST mantido:** `0` imports de `vf_cut` em `vf-captions/src/vf_captions/`.

**Passos (ordem estrita):**

1. Ler todos os arquivos listados em `LER`.
2. Editar `pyproject.toml`, `__init__.py`, `presets.py`, `chunker.py`, `ass_writer.py`, `aligner.py`, `smart_selector.py` e `pipeline.py`.
3. Atualizar os 3 arquivos de teste listados.

**Edge Cases e Erros Previstos:**

* Vídeo onde `manifests/broll.json` cobre quase todo o tempo -> `smart_selector` bloqueia rigidamente `manifests/motion.json` (WebMs `V3`) e só relaxa `V2` se não houver janelas livres suficientes, garantindo nunca retornar `0` legendas sem necessidade.
* Palavra única isolada com timestamp Whisper corrompido `[10.0, 14.5]` -> cortada pelo teto físico (`<= 1.25 s`) e pelo clamp RMS antes de gerar o `.ass`.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-captions && uv run ruff check src tests && uv run pytest -q && uv run vf-captions health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-captions health` com `"ok": true`.

## Fase 3: `vf-motion` v1.7 — WebMs Legíveis (Tipografia Grande + Tempo Mínimo de Leitura + Sync por `anchor_text`), Reuso de WebM Pré-Renderizado e `camera_fx` Semântico [P0]

### TL;DR

Resolve todos os problemas visuais de motion graphics e transforms na `V1`: aumenta as fontes de todos os 12 templates HTML e impõe tempo mínimo de leitura calculado pelo número de palavras (`4.5–12.0 s`), sincroniza o início dos WebMs exatamente à palavra falada (`anchor_text`, nunca aparecendo antes de ser citado), aceita WebM pré-renderizado sem re-renderizar + `asset_id` opcional, e endurece `camera_fx.py` para disparar somente em momentos reais de ênfase editorial evitando `V2` e `V3`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-motion/src/vf_motion/{models,templates,camera_fx,pipeline,mcp_server,cli}.py` | Inspecionar CSS/fontes dos 12 templates, `MotionPlacement`, `suggest_camera_fx`, `apply_motion_project` e assinaturas MCP |
| LER | `vf-motion/tests/test_motion_phase{1_templates_and_render,2_kdenlive_and_mcp}.py` | Conferir asserções de templates, `camera_fx`, `motion_apply` e MCP |
| EDITAR | `vf-motion/pyproject.toml` e `vf-motion/src/vf_motion/__init__.py` | Atualizar versão para `"1.7.0"` |
| EDITAR | `vf-motion/src/vf_motion/models.py` | (1) Em `MotionPlacement`: tornar `asset_id: str = ""` opcional (auto-preenchido `g01`/`persp01`/`tb01`), adicionar `anchor_text: str = ""`, `enforce_reading_time: bool = True`, `allow_broll_overlap: bool = False`, e permitir `kind="graphic"` com `local_path` `.webm` já existente sem exigir `template`/`params`; (2) em `CameraFxSuggestion`, adicionar `spoken_text: str = ""` e `trigger_reason: str = ""` |
| EDITAR | `vf-motion/src/vf_motion/templates.py` | (1) Elevar a escala tipográfica nos 12 templates (`1920x1080`): títulos `50–64 px` (`font-weight: 800`), corpo/células de tabela/bullets/etapas `32–38 px` (piso absoluto `>= 26 px` até para kickers/legendas/eixos), cards mais largos (`max-width: 1580px`), fundo de maior contraste (`rgba(10, 15, 28, 0.94)`), e entrada mais ágil (`0.45 s`) para maximizar o tempo estático legível; (2) adicionar `compute_min_readable_duration(template: str, params: dict[str, Any]) -> float` calculando `max(template_floor, min(12.0, round(words / 2.5 + 1.8, 1)))` com pisos: `lower_third/kpi_counter/kinetic_title=4.5 s`, `callout_box/news_card/quote_card=5.5 s`, `bar_chart/line_chart/donut_chart/bullet_checklist=6.5 s`, `comparison_table/timeline_steps=7.5 s` |
| EDITAR | `vf-motion/src/vf_motion/camera_fx.py` | (1) Aceitar `motion_manifest: StageManifest | None = None` em `suggest_camera_fx()` para excluir janelas de `V3` além de `V2`; (2) restringir triggers a **ênfases semânticas reais** (`score >= 2.5`, sem preencher cota com frases triviais): abertura hook (`< 15 s`, `snap_zoom_in`, `3.5`), pivô de contraste explícito (`"mas na verdade"`, `"o problema"`, `"só que"`, `"a verdade"`, `"o segredo"`, `"porém"`, `"na prática"`, `"cuidado"`, `"atenção"`, `"olha isso"`, `jump_punch_in`/`punch_in`, `3.2`), métrica com unidade real (`\d+` junto de `%`, `x`, `mil`, `milhões`, `bilhões`, `vezes`, `dólares`, `reais`, `horas`, `minutos`, `segundos`, `dias` — ignorando fragmentos numéricos isolados, `3.0`), pergunta direta `>= 4` palavras (`punch_in`, `2.8`) e fechamento/CTA final (`zoom_out`, `3.0`); (3) aumentar `min_gap_sec` default para `35.0` y limitar cota default proporcionalmente (`max(3, min(10, int(duration // 75)))`), populando `spoken_text` e `trigger_reason` |
| EDITAR | `vf-motion/src/vf_motion/pipeline.py` | (1) Em `apply_motion_project`: auto-derivar `asset_id` quando vazio; se `placement.anchor_text` for informado e `transcript` existir, localizar a ocorrência mais próxima no `EditedTranscript` (janela `±25 s` em volta de `start_sec`, ou vídeo inteiro se `start_sec == 0`) e alinhar `start_sec` ao início exato da palavra/cláusula casada (nunca antes de ser citada!), preservando `end_sec - start_sec`; (2) se `enforce_reading_time=True` em `graphic`, garantir `duration >= compute_min_readable_duration(template, params)` estendendo `end_sec` (clampado ao fim do vídeo e sem colidir com o próximo item de `V3`); (3) se `kind="graphic"` trouxer `local_path` de um `.webm` existente com `probe_webm_has_alpha(path) is True`, copiar/reusar diretamente em `assets/motion/` **sem re-renderizar Playwright/VP9**; (4) gravar `meta["allow_broll_overlap"] = bool(placement.allow_broll_overlap)` em cada `AssetEntry` de `V3` |
| EDITAR | `vf-motion/src/vf_motion/{mcp_server,cli}.py`, `vf-motion/AGENTS.md` e `vf-motion/README.md` | Tipar `placements` com schema explícito (`list[MotionPlacement]` ou docs/parâmetros claros incluindo presets `tilt_left`/`tilt_right` de `perspective_25d` e `float` em `kpi_counter`), passar `motion_manifest` em `motion_suggest_camera_fx`, atualizar docs para `v1.7.0` (mantendo `AGENTS.md <= 60` linhas) |
| EDITAR | `vf-motion/tests/test_motion_phase{1_templates_and_render,2_kdenlive_and_mcp}.py` | Testar: `compute_min_readable_duration` (`comparison_table` com 4 linhas >= `7.5 s`, `kpi_counter` >= `4.5 s`); nenhum template emitindo `font-size` `< 24px` no CSS; `anchor_text` alinhando `start_sec` à palavra exata do transcript (sem aparecer antes); `apply_motion_project` reusando `.webm` pré-renderizado sem disparar Playwright (`calls == 0`) e auto-derivando `asset_id`; `suggest_camera_fx` ignorando frase genérica sem pivô/ênfase e evitando janelas de `motion_manifest` |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-audio/*`, `vf-shorts/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **Legibilidade mínima garantida:** todo WebM renderizado por `apply_motion_project` com `enforce_reading_time=True` tem duração `>= compute_min_readable_duration(template, params)` (exceto se o fim do vídeo limitar) e CSS com fontes de corpo `>= 30 px` en `1080p`.
* **Sincronia sem adiantamento:** com `anchor_text` casando no transcript em `t_word`, `start_sec >= t_word - 0.15` e `start_sec >= sentence.edited_start_sec`.
* **Zero re-render duplicado:** `MotionPlacement(kind="graphic", local_path=".../g01.webm", step_sec=..., end_sec=...)` sem `template`/`params` é aceito e reusado diretamente após validação `probe_webm_has_alpha == True`.

**Passos (ordem estrita):**

1. Ler todos os arquivos listados em `LER`.
2. Editar `pyproject.toml`, `__init__.py`, `models.py`, `templates.py`, `camera_fx.py`, `pipeline.py`, `mcp_server.py`, `cli.py`, `AGENTS.md` e `README.md`.
3. Atualizar os 2 arquivos de teste de `vf-motion`.

**Edge Cases e Erros Previstos:**

* `local_path` apontando para `.webm` opaco (`has_alpha=False`) -> falha fail-closed com `ValueError("motion_webm_missing_alpha")`.
* `anchor_text` não encontrado no transcript -> mantém `start_sec` original e registra warning `"motion_anchor_text_not_found"`.
* Dois WebMs consecutivos em `V3` onde estender o 1º encostaria no 2º -> `end_sec` do 1º clampado em `next_start - 0.15` (nunca cria sobreposição em `V3`).

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-motion && uv run ruff check src tests && uv run pytest -q && uv run vf-motion health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-motion health` com `"ok": true`.

## Fase 4: `vf-broll` v1.8 — Sync Preciso na Fala (`pre_roll=0.15 s`), Zero Sobreposição `V2`, Queries Nominais, Circuit-Breaker `429`, Cache Compartilhado e Diagnóstico de Capacidade [P0]

### TL;DR

Impede B-rolls de entrarem cedo demais ou sobrepostos entre si (`pre_roll_sec=0.15`, `start_sec >= sentence.edited_start_sec`, filtragem de `anchor_word` lixo como `.5`/`.168`, não-sobreposição estrita em `V2`), melhora `suggested_queries` para substantivos EN curtos, adiciona `candidate_id` dentro de cada entrada do `broll_catalog.json`, dedupe/cap de warnings + circuit breaker HTTP `429` no batch, suporte a `shared_cache_dir` e aviso explícito de degradação de vídeo keyless no `broll_health`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-broll/src/vf_broll/{models,slot_selector,providers,pipeline,mcp_server,cli}.py` | Inspecionar `anchor_word`, `pre_roll_sec`, `_queries`, `search_broll_batch`, `broll_catalog.json`, `apply_broll_project` e `broll_health` |
| LER | `vf-broll/tests/test_broll_phase{1_providers_and_motion,2_kdenlive_e2e,3_mcp_cli_setup}.py` | Conferir asserções de `pre_roll_sec`, `broll_search_batch`, catálogo e health |
| EDITAR | `vf-broll/pyproject.toml` e `vf-broll/src/vf_broll/__init__.py` | Atualizar versão para `"1.8.0"` |
| EDITAR | `vf-broll/src/vf_broll/slot_selector.py` | (1) Sanitizar seleção de `anchor_word`: remover pontuação nas pontas e rejeitar tokens sem letras (`".5"`, `".168"`, `"3,"`, dígitos puros) exigindo token alfabético `len >= 3` ou sigla técnica (`IA`, `AI`, `API`, `GPU`, `LLM`, `SQL`, `SVG`, `CLI`); (2) alterar `pre_roll_sec` default para `0.15` (clampado `[0.0, 0.35]`) e garantir `start_sec >= sentence.edited_start_sec` (nunca invade a sentença anterior antes do assunto ser citado!); (3) melhorar `_queries()` para derivar `1–3` substantivos visuais em inglês diretamente de `anchor_word` + termos nominais de `covered_text`, banindo genéricos (`"stock footage"`, `"technology innovation"`, `"abstract background"`) |
| EDITAR | `vf-broll/src/vf_broll/providers.py` | (1) Incluir `"candidate_id": cid` dentro de cada valor gravado em `broll_catalog.json` (mantendo o dict chaveado por `cid` para retrocompatibilidade); (2) aceitar `shared_cache_dir: str | Path | None = None` usando `vf_core.resolve_shared_cache_dir(output_dir, shared_cache_dir)` para compartilhar `search_cache.json` entre múltiplos vídeos; (3) em `search_broll_batch`: implementar circuit breaker por provedor (ao acumular `>= 3` respostas HTTP `429` no mesmo lote, pular aquele provedor nas queries restantes emititing 1 único warning `f"{provider}_rate_limited_circuit_open"`); (4) deduplicar e limitar `warnings` retornados no batch a no máximo `25` únicos + `"warnings_truncated_count"` quando exceder |
| EDITAR | `vf-broll/src/vf_broll/pipeline.py` | (1) Garantir não-sobreposição estrita de todos os placements aprovados em `V2` ordenados por `start_sec`: se `next.start_sec < prev.end_sec + 0.10`, aparar `prev.end_sec` (se permanecer `>= 1.8 s`) ou empurrar `next.start_sec = prev.end_sec + 0.10` (ou descartar `next` com warning `"broll_overlap_dropped"` se ficar `< 1.5 s`), garantindo `0` sobreposições imagem × vídeo em `V2`; (2) repassar `shared_cache_dir` se informado |
| EDITAR | `vf-broll/src/vf_broll/{mcp_server,cli}.py`, `vf-broll/AGENTS.md` e `vf-broll/README.md` | (1) Em `broll_health`, adicionar bloco `capability_summary`: `{"video_keyed_providers": list[str], "image_keyed_providers": list[str], "video_degraded_keyless": bool, "hint": str}` avisando antes da busca quando nenhuma chave de vídeo (`PEXELS`/`PIXABAY`/`COVERR`) estiver configurada; (2) expor `shared_cache_dir: str = ""` em `broll_search` / `broll_search_batch` e tipar `items` com schema claro; (3) atualizar docs para `v1.8.0` (mantendo `AGENTS.md <= 60` linhas) |
| EDITAR | `vf-broll/tests/test_broll_phase{1_providers_and_motion,2_kdenlive_e2e,3_mcp_cli_setup}.py` | Testar: `anchor_word` ignorando `".5"`, `".168"`, `"3,"` e `start_sec >= sentence.edited_start_sec` (`pre_roll_sec=0.15`); `apply_broll_project` com 2 B-rolls sobrepostos resolvendo estritamente sem sobreposição em `V2`; `broll_search_batch` abrindo circuit breaker após `3` HTTP `429`, deduplicando/capando warnings em `<= 25` e gravando `"candidate_id"` dentro de cada valor do `broll_catalog.json`; `broll_health` reportando `video_degraded_keyless=True` sem chaves |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-audio/*`, `vf-shorts/*`, `vf-motion/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **Sync sem antecipação indevida:** `slot.start_sec >= max(sentence.edited_start_sec, anchor_word.edited_start_sec - pre_roll_sec)` com `pre_roll_sec` default `0.15` (range `[0.0, 0.35]`).
* **Invariante de não-sobreposição `V2`:** para todo par consecutivo de assets em `manifests/broll.json`, `assets[i].start_sec >= assets[i-1].end_sec`.
* **Circuit breaker `429`:** no máximo `3` requisições `429` por provedor dentro de um mesmo `search_broll_batch`; `len(result["warnings"]) <= 25`.

**Passos (ordem estrita):**

1. Ler todos os arquivos listados em `LER`.
2. Editar `pyproject.toml`, `__init__.py`, `slot_selector.py`, `providers.py`, `pipeline.py`, `mcp_server.py`, `cli.py`, `AGENTS.md` e `README.md`.
3. Atualizar os 3 arquivos de teste de `vf-broll`.

**Edge Cases e Erros Previstos:**

* Sentença só com números/pontuação (`"2.5, 3."`) -> fallback limpo para termo de contexto sem quebrar `suggest_broll_slots`.
* `broll_catalog.json` antigo sem campo interno `"candidate_id"` -> leitura continua compatível preenchendo `entry.setdefault("candidate_id", key)`.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-broll && uv run ruff check src tests && uv run pytest -q && uv run vf-broll health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-broll health` com `"ok": true`.

## Fase 5: `vf-audio` v1.8 — SFX Estritamente Básicos (`<= 3.5 s`, Zero Midpoint Aleatório), Fix `min_duration_sec`, `MusicPlacement.asset_id` Opcional e Cache Compartilhado [P0]

### TL;DR

Garante SFX limpos e coerentes: restringe o catálogo padrão aos 4 efeitos básicos universais (`whoosh`, `click`, `pop`, `hit`), remove cues aleatórios em midpoints quando há manifestos visuais (`broll`/`motion`), bloqueia arquivos SFX longos (`> 3.5 s`) ou com termos bizarros/compilações na busca, corrige `min_duration_sec` default por `kind` (`0.0` para SFX, `60.0` para música), torna `MusicPlacement.asset_id` opcional e adiciona `shared_cache_dir` + `candidate_id` no `audio_catalog.json`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-audio/src/vf_audio/{models,cues,providers,pipeline,mcp_server,cli}.py` | Inspecionar `MusicPlacement`, `suggest_audio_cues`, `search_audio`, `apply_audio_project` e assinaturas MCP |
| LER | `vf-audio/tests/test_audio_phase{1_providers,2_ducking_and_cues,3_kdenlive_e2e}.py` | Conferir asserções de cues, provedores, `min_duration_sec` e `apply_audio_project` |
| EDITAR | `vf-audio/pyproject.toml` e `vf-audio/src/vf_audio/__init__.py` | Atualizar versão para `"1.8.0"` |
| EDITAR | `vf-audio/src/vf_audio/models.py` | Tornar `MusicPlacement.asset_id: str = ""` opcional (auto-preenchido por `candidate_id`, stem de `local_path` ou `music_XX` em `pipeline.py`, eliminando o `validation_error` opaco da 1ª chamada!) |
| EDITAR | `vf-audio/src/vf_audio/cues.py` | (1) Definir `BASIC_SFX_CATEGORIES: tuple[SfxCategory, ...] = ("whoosh", "click", "pop", "hit")` e restringir `suggest_audio_cues(..., basic_only: bool = True)` a esses 4 efeitos básicos (B-roll entrada -> `whoosh`, gráfico/card/tabela -> `click`, `callout`/`bullet`/`quote` -> `pop`, `kpi_counter`/título principal -> `hit`; `perspective_25d` -> `whoosh` ou `click` em `basic_only=True`); (2) **nunca** inserir cues artificiais em midpoints vazios quando `broll_manifest` ou `motion_manifest` forem fornecidos e contiverem eventos (só colocar SFX em timestamps onde realmente há mudança na tela!); (3) ignorar eventos em `t < 0.5 s` exceto quando um overlay `V2`/`V3` realmente começar ali |
| EDITAR | `vf-audio/src/vf_audio/providers.py` | (1) Alterar `min_duration_sec: float | None = None` em `search_audio()`: resolve para `60.0` quando `kind == "music"` e `0.0` quando `kind == "sfx"` (nunca mais mata SFX por default!); (2) adicionar `SFX_MAX_SOURCE_DURATION_SEC = 3.5` e `_SFX_REJECT_TERMS` (`"laser"`, `"alien"`, `"horror"`, `"scream"`, `"monster"`, `"siren"`, `"alarm"`, `"explosion"`, `"gun"`, `"laugh"`, `"voice"`, `"speech"`, `"pack"`, `"collection"`, `"compilation"`, `"loop"`, `"ambience"`, `"music"`, `"song"`, `"melody"`) para descartar arquivos SFX longos/estranhos (como compilações de 7 s); (3) incluir `"candidate_id": cid` dentro de cada entrada de `audio_catalog.json` e aceitar `shared_cache_dir: str | Path | None = None` via `vf_core.resolve_shared_cache_dir` |
| EDITAR | `vf-audio/src/vf_audio/pipeline.py` | Auto-derivar `asset_id` de `MusicPlacement` quando vazio; ao usar `candidate_id` em `MusicPlacement`/`SfxPlacement`, resolver `local_path` automaticamente via `audio_catalog.json` |
| EDITAR | `vf-audio/src/vf_audio/{mcp_server,cli}.py`, `vf-audio/AGENTS.md` e `vf-audio/README.md` | (1) Expor `min_duration_sec: float | None = None` e `shared_cache_dir: str = ""` em `audio_search`; (2) tipar parâmetros de `audio_apply` com schemas explícitos (`MusicPlacement`, `SfxPlacement`); (3) em `audio_health`, incluir `capability_summary` avisando quando `FREESOUND`/`JAMENDO`/`COVERR` estiverem sem chave; (4) atualizar docs para `v1.8.0` (mantendo `AGENTS.md <= 60` linhas) |
| EDITAR | `vf-audio/tests/test_audio_phase{1_providers,2_ducking_and_cues,3_kdenlive_e2e}.py` | Testar: `search_audio(kind="sfx")` sem passar `min_duration_sec` aceitando som curto de `0.8 s` y rejeitando arquivo de `7.0 s` ou título `"laser compilation"`; `suggest_audio_cues` com `broll_manifest` + `motion_manifest` emitindo apenas `{"whoosh", "click", "pop", "hit"}` exatamente nos timestamps visuais (zero midpoint inventado e zero cue em `t=0.0`); `apply_audio_project` aceitando `MusicPlacement` sem `asset_id` (apenas `candidate_id` ou `local_path`) |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-audio/*`, `vf-shorts/*`, `vf-motion/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **SFX limpos e curtos:** `search_audio(kind="sfx")` rejeita candidatos com `duration_sec > 3.5` (a menos que `max_duration_sec` maior seja passado explicitamente) e qualquer item casando `_SFX_REJECT_TERMS`.
* **SFX somente em mudanças visuais:** quando `broll_manifest` ou `motion_manifest` tem ativos, `100%` dos cues sugeridos em `suggest_audio_cues` coincidem com `start_sec` de um evento visual real (`±0.05 s`).
* **`MusicPlacement` ergonômico:** `{"candidate_id": "openverse-123"}` ou `{"local_path": "/caminho/musica.mp3"}` é aceito sem `asset_id`.

**Passos (ordem estrita):**

1. Ler todos os arquivos listados em `LER`.
2. Editar `pyproject.toml`, `__init__.py`, `models.py`, `cues.py`, `providers.py`, `pipeline.py`, `mcp_server.py`, `cli.py`, `AGENTS.md` e `README.md`.
3. Atualizar os 3 arquivos de teste de `vf-audio`.

**Edge Cases e Erros Previstos:**

* `suggest_audio_cues` chamado sem `broll_manifest` e sem `motion_manifest` (testes unitários legados de 900 s) -> preserva distribuição uniforme existente sobre cortes/sentenças com `BASIC_SFX_CATEGORIES`.
* `search_audio(kind="sfx")` onde todos os candidatos têm `> 3.5 s` -> retorna `candidates=[]` com warning `"sfx_candidates_exceeded_max_duration"` em vez de baixar som bizarro de 7 s.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-audio && uv run ruff check src tests && uv run pytest -q && uv run vf-audio health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-audio health` com `"ok": true`.

## Fase 6: `vf-shorts` v1.5 (Rosto Nunca Cortado na Borda + Layout `screen_speaker_split` + Reuso CTC) + `vf-cut` Cirúrgico (`trim=0 -> drop`, `merge` com `confirm_verify`, Enumeração Paralela) [P0]

### TL;DR

Evolui `vf-shorts` para preservar o rosto inteiro sem cortes na borda (usando `face_bbox` completo), adiciona o novo layout `screen_speaker_split` (cabeça do apresentador recortada na metade superior + tela apresentada na metade inferior, sem rosto cortado pela metade), corrige `fallback_used`/`suggested_speaker_x_hint` e propaga `aligned_words.json` do `vf-cut` para o envelope do Short; e aplica 4 correções cirúrgicas no `vf-cut` preservando `4.4.1` e 100% dos testes v1.1–v4.5.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-shorts/src/vf_shorts/{models,face_tracker,pipeline,mcp_server,cli}.py` | Inspecionar `ShortLayout`, detecção `haar_face`, cálculo de `avfilter.crop` + `qtblend`, `segment_tracking` e criação do `JobState` do Short |
| LER | `vf-cut/src/vf_cut/{planner_gates,mcp_server,asr}.py` | Inspecionar emissão de `trim_end_before_word_index=0`, `_is_rhetorical_parallelism`, `update_mode="merge"` e `extract_post_transcript_glossary_candidates` |
| LER | `vf-shorts/tests/test_shorts_phase{1_hooks_and_tracker,2_kdenlive_e2e}.py` e `vf-cut/tests/test_v45_cli_parity_health_and_gates.py` | Conferir testes existentes antes de editar |
| EDITAR | `vf-shorts/pyproject.toml` e `vf-shorts/src/vf_shorts/__init__.py` | Atualizar versão para `"1.5.0"` |
| EDITAR | `vf-shorts/src/vf_shorts/models.py` | Ampliar `ShortLayout = Literal["full_face", "split_screen", "screen_speaker_split"]` e adicionar em `FaceTrackPoint`: `bw: float = Field(default=0.0, ge=0.0, le=1.0)`, `bh: float = Field(default=0.0, ge=0.0, le=1.0)` e `in_corner: bool = False` |
| EDITAR | `vf-shorts/src/vf_shorts/face_tracker.py` | (1) Retornar largura/altura normalizada (`bw`, `bh`) da caixa facial detectada e `in_corner: bool` (quando o rosto pequeno `bw < 0.22` está num dos 4 cantos, típico de gravação de tela com webcam!); (2) corrigir `fallback_used = (tracking_method == "centered_fallback")` (nunca `True` quando `reason == "detected"`) e definir `suggested_speaker_x_hint = round(cx_median, 3)` (mediana real, nunca outlier); (3) adicionar helper `compute_safe_face_crop(src_w, src_h, target_w, target_h, *, cx, cy, bw, bh, tight_head=False) -> tuple[int, int, int, int]` que garante 100% da caixa facial + margem de cabeça/ombros (`>= 1.8×` largura da face em `full_face` / `2.4×` em `tight_head`) estritamente dentro de `[crop_x, crop_x + crop_w]` e `[crop_y, crop_y + crop_h]` sem nunca cortar parte do rosto na borda |
| EDITAR | `vf-shorts/src/vf_shorts/pipeline.py`, `mcp_server.py`, `cli.py`, `AGENTS.md` e `README.md` | (1) Usar `compute_safe_face_crop` em todos os layouts (`full_face`, `split_screen`, `screen_speaker_split`) para impedir rosto cortado pela metade na borda; (2) implementar `layout="screen_speaker_split"`: metade superior (`V1`, `0..960`, `1080x960`) aplica `avfilter.crop` + `qtblend` **somente na cabeça/ombros do apresentador** (`tight_head=True` sobre `face_bbox`); metade inferior (`V2`, `960..1920`, `1080x960`) usa o mesmo vídeo-fonte (ou `bottom_media_path` se explícito) recortando a área principal da tela apresentada (excluindo a faixa lateral/canto onde está a webcam quando `in_corner=True`, ou `fit` centralizado sobre fundo desfocado sem face cortada na borda); (3) ao gerar o `JobState` do Short, se existir `aligned_words.json` na pasta do `vf-cut` (descoberta via `job_state.work_dir` ou `job_state_path.parent`), fatiar/copiar as entradas relevantes para o diretório do Short e apontar no `JobState` para que `vf-captions` no Short reutilize CTC (`reused > 0`); (4) atualizar docs para `v1.5.0` (mantendo `AGENTS.md <= 60` linhas) |
| EDITAR | `vf-shorts/tests/test_shorts_phase{1_hooks_and_tracker,2_kdenlive_e2e}.py` e `vf-cut/tests/test_v45_cli_parity_health_and_gates.py` | Testar: `compute_safe_face_crop` com rosto próximo à borda (`cx=0.88, bw=0.14`) mantendo 100% da caixa facial dentro do crop; `shorts_create(..., layout="screen_speaker_split")` gerando `.kdenlive` 9:16 com `V1` recortando cabeça em `0..960` e `V2` exibindo a tela em `960..1920` validado no `melt.exe`; `fallback_used == False` quando `reason == "detected"`; propagação de `aligned_words.json` para o envelope do Short; `vf-cut` convertendo `trim_end_before_word_index=0` em `drop_clip_ids`, aceitando `confirm_verify_clip_ids` em `update_mode="merge"`, retornando `gate_evaluated=False` em erro, e não bloqueando enumeração `"Não tem MP4, não tem arquivo de áudio, não tem arquivo de legenda"` / `"Outra guarda xícara, outra guarda chá"` |
| NÃO TOCAR | `vf-core/*`, `vf-captions/*`, `vf-broll/*`, `vf-audio/*`, `vf-motion/*`, `vf-cut/src/vf_cut/{__init__,recut}.py`, `vf-cut/pyproject.toml`, `vf-cut/*.bat`, `vf-cut/AGENTS.md` | Fronteiras protegidas |

**Contratos e Invariantes:**

* **`screen_speaker_split` (`vf-shorts`):** `V1` ocupa `y=0..960` (`1080x960`) focado na cabeça/facecam; `V2` ocupa `y=960..1920` (`1080x960`) exibindo a área de tela sem cortar o rosto na borda; `validate_kdenlive_file` passa e renderiza sem erro no `melt.exe`.
* **`vf-cut` compatibilidade:** `vf_cut.__version__ == "4.4.1"`; 100% dos testes existentes v1.1–v4.5 passam intactos.

**Passos (ordem estrita):**

1. Ler todos os arquivos listados em `LER`.
2. Editar `vf-shorts` (`pyproject.toml`, `__init__.py`, `models.py`, `face_tracker.py`, `pipeline.py`, `mcp_server.py`, `cli.py`, `AGENTS.md`, `README.md`) e seus testes.
3. Editar `vf-cut` (`planner_gates.py`, `mcp_server.py`, `asr.py`) e `test_v45_cli_parity_health_and_gates.py`.

**Edge Cases e Erros Previstos:**

* `screen_speaker_split` quando o apresentador está no centro (sem facecam de canto, `in_corner=False`) -> metade superior foca cabeça/ombros via `tight_head=True` e metade inferior usa a área restante ou `bottom_media_path` se informado, sem crash.
* `vf-cut` `update_mode="merge"` passando `discard_clip_ids=[...]` (sem `add_`) -> continua rejeitando `merge_mode_requires_add_params` (preserva `test_merge_mode_rejects_non_add_params`!), liberando apenas `confirm_verify_clip_ids` e `confirm_keep_clip_ids`.

**Validação (PASS/FAIL):**

* **Comando:** `(cd vf-shorts && uv run ruff check src tests && uv run pytest -q && uv run vf-shorts health) && (cd vf-cut && uv run ruff check src tests && uv run pytest -q && uv run vf-cut health)`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` em `vf-shorts` e `vf-cut` e ambos os `health` com `"ok": true`.

## Fase 7: Consolidação `vf-studio` v2.9.0 — Nova Ordem de Pipeline nas Receitas, Documentação de APIs Persistentes, Limpeza de Planos e Validação Global [P1]

### TL;DR

Reordena as receitas para `vf-cut -> vf-broll -> vf-motion -> vf-audio -> vf-captions -> vf-shorts -> validate` (eliminando conflitos de ordem, dupla renderização de WebM e sobreposições), atualiza `recipes/shorts.md` e `teste_completo.md` para usar `screen_speaker_split`, `anchor_text`, `allow_attribution=True` no áudio e `--summary` no validate, documenta `~/.vf-studio/.env` em `docs/APIS_E_CHAVES.md`, remove `PLAN-vf-studio-v2.{7,8}.0.md`, sincroniza versões/wrappers para `v2.9.0` e valida os 7 pacotes.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `recipes/{decupar,youtube,shorts,teste_completo}.md`, `docs/APIS_E_CHAVES.md`, `README.md`, `instalar_vf_studio.bat`, `preparar_pasta_vf_studio.bat` | Conferir estado atual das receitas, docs e instaladores |
| LER | `vf-core/tests/test_studio_setup.py`, `vf-cut/tests/test_v42_windows_ctc_and_editorial_fixes.py` e `vf-cut/tests/test_v34_gate_guards_caches_and_bats.py` | Confirmar todas as asserções contratuais antes de editar |
| EDITAR | `recipes/teste_completo.md` e `recipes/youtube.md` | (1) Ordem canônica: **Etapa 1 `vf-cut**` (`targets=["kdenlive"]`) -> **Etapa 2 `vf-broll**` (`variable_pacing=True` no `broll_suggest_slots`, `pre_roll_sec=0.15`, `broll_search_batch` com `shared_cache_dir`, `candidate_id` puro) -> **Etapa 3 `vf-motion**` (`>= 5` animações HTML no `/teste-completo` / `>= 3` no `/youtube` com `anchor_text` exato da fala, `enforce_reading_time=True`, chamando direto `motion_apply` sem renderizar duplicado em `motion_render_graphic`, + `camera_fx` semântico + `perspective_25d` + `text_behind`) -> **Etapa 4 `vf-audio**` (`audio_suggest_cues` lendo `broll` + `motion`, `audio_search` com `allow_attribution=True` para música/SFX básicos `whoosh/click/pop/hit`, `voice_polish="clean"`, `ducking_mode="tight_adaptive"`) -> **Etapa 5 `vf-captions**` (`caption_mode="smart"` lendo `dialogue_a1_norm.wav` + `broll` + `motion` para zero sobreposição e zero legenda travada!) -> **Etapa 6 `vf-shorts**` (3 Shorts: `full_face`, `split_screen`, `screen_speaker_split` + legendas in-place) -> **Etapa 7 Validação & Entrega** (`vf-core validate-project --summary` exigindo `ok == true` AND `attributions_complete == true`, `qa-sheet`, `youtube-pack`, `dashboard`, `clean-cache`) |
| EDITAR | `recipes/shorts.md` e `docs/APIS_E_CHAVES.md` | (1) Em `recipes/shorts.md`, documentar os 3 layouts (`full_face`, `split_screen` e `screen_speaker_split` para momentos com tela + apresentador); (2) em `docs/APIS_E_CHAVES.md`, documentar que `configurar_apis.bat` grava em `~/.vf-studio/.env` (persistente entre novas versões do `vf-studio`, com override opcional por `.env` local) |
| EDITAR | `README.md`, `instalar_vf_studio.bat`, `preparar_pasta_vf_studio.bat`, `vf-core/{README.md,instalar_vf_core.bat,preparar_pasta_vf_core.bat}`, `vf-captions/{instalar_vf_captions.bat,preparar_pasta_vf_captions.bat}`, `vf-broll/{instalar_vf_broll.bat,preparar_pasta_vf_broll.bat}`, `vf-audio/{instalar_vf_audio.bat,preparar_pasta_vf_audio.bat}`, `vf-shorts/{instalar_vf_shorts.bat,preparar_pasta_vf_shorts.bat}`, `vf-motion/{instalar_vf_motion.bat,preparar_pasta_vf_motion.bat}` | Sincronizar versão para `vf-studio v2.9.0` (`vf-core 1.7.0`, `vf-captions 1.8.0`, `vf-broll 1.8.0`, `vf-audio 1.8.0`, `vf-shorts 1.5.0`, `vf-motion 1.7.0`), preservando 100% das guardas de `instalar_vf_studio.bat` e `preparar_pasta_vf_studio.bat` |
| EDITAR | `vf-core/tests/test_studio_setup.py` | Validar em `recipes/teste_completo.md` a nova ordem (`vf-motion` antes de `vf-audio`, `vf-audio` antes de `vf-captions`), `anchor_text`, `enforce_reading_time`, `screen_speaker_split`, `allow_attribution`, `--summary`, e ausência de `PLAN-vf-studio-v2.7.0.md` e `PLAN-vf-studio-v2.8.0.md` |
| REMOVER | `PLAN-vf-studio-v2.7.0.md` e `PLAN-vf-studio-v2.8.0.md` | Limpeza da raiz após confirmar ausência de referências em `*/tests/` |
| NÃO TOCAR | `vf-cut/*` | Protegido pelos testes contratuais do `vf-cut` |

**Contratos e Invariantes:**

* Todo `AGENTS.md` editado nos pacotes permanece `<= 60` linhas.
* Nenhuma receita em `recipes/*.md` menciona DaVinci Resolve, Premiere ou Recut, nem cita `variable_pacing` em `broll_search`.
* `instalar_vf_studio.bat` e `preparar_pasta_vf_studio.bat` preservam 100% das strings exigidas por `vf-cut/tests/test_v42_windows_ctc_and_editorial_fixes.py` e `test_v34_gate_guards_caches_and_bats.py`.

**Passos (ordem estrita):**

1. Ler todos os arquivos listados em `LER`.
2. Verificar via busca que nenhum arquivo em `*/tests/` referencia `PLAN-vf-studio-v2.7.0.md` ou `PLAN-vf-studio-v2.8.0.md`; remover ambos os arquivos.
3. Editar `recipes/`, `docs/APIS_E_CHAVES.md`, `README.md`, instaladores e wrappers `.bat` (fora `vf-cut`).
4. Atualizar `vf-core/tests/test_studio_setup.py`.
5. Executar a validação global nos 7 pacotes + `tools/`.

**Edge Cases e Erros Previstos:**

* Teste de contrato em pacote irmão checando string antiga em `.bat` ou `recipes/teste_completo.md` -> executar `pytest` completo nos 7 pacotes ao final para comprovar `0` regressões.

**Validação (PASS/FAIL):**

* **Comando:**
```bash
(cd vf-core && uv run ruff check src tests ../tools/configure_apis.py ../tools/vf_studio_setup.py && uv run pytest -q && uv run vf-core health) && (cd vf-cut && uv run ruff check src tests && uv run pytest -q && uv run vf-cut health) && (cd vf-captions && uv run ruff check src tests && uv run pytest -q && uv run vf-captions health) && (cd vf-broll && uv run ruff check src tests && uv run pytest -q && uv run vf-broll health) && (cd vf-audio && uv run ruff check src tests && uv run pytest -q && uv run vf-audio health) && (cd vf-shorts && uv run ruff check src tests && uv run pytest -q && uv run vf-shorts health) && (cd vf-motion && uv run ruff check src tests && uv run pytest -q && uv run vf-motion health)

```


* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` nos 7 pacotes (`vf-core`, `vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`, `vf-shorts`, `vf-motion`) e todos os `health` retornando `"ok": true`. 
