## TL;DR

* **Objetivo:** Corrigir defeitos residuais reais da `v2.9.0` (pumping de ducking em `tight_adaptive`, guias fantasmas de B-rolls suprimidos, precedência/limpeza de `--unset` no `configure_apis.py`, `SearchCache` multi-processo, `hook_selector` sem sugerir `screen_speaker_split`, escritas não-atômicas no `vf-cut`/`ffmpeg.py`/`vf_studio_setup.py`, `probe_webm_has_alpha` sem guards Windows), otimizar velocidade com cache compartilhado de downloads + cache de WebMs por hash + `cut_transcript(only_flagged=True)` e eliminar duplicação DRY dos 5 `setup_local.py`, consolidando o `vf-studio` na `v2.10.0`.
* **Plano:** 6 fases em ordem sequencial (`Fase 1` -> `Fase 6`).
* **Critério global de pronto:** `ruff check src tests` e `pytest -q` com exit code `0` e `0 failed` nos 7 pacotes (`vf-core`, `vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`, `vf-shorts`, `vf-motion`) + `tools/{configure_apis,vf_studio_setup}.py`, todos os `health` retornando `"ok": true` e `PLAN-vf-studio-v2.9.0.md` removido.

## Protocolo de Execução (OpenCode | DeepSeek V4.1 Flash 1017)

* Execute 1 fase por sessão limpa, respeitando estritamente a ordem numérica (`Fase 1` -> `Fase 6`).
* Leia SOMENTE os arquivos listados em `LER` e `EDITAR` da fase atual antes de editar.
* **Proibido:** tocar arquivos fora da lista; importar `vf_cut` em `vf-core` ou `vf-captions`; importar `vf_core` em `tools/vf_studio_setup.py`; alterar `vf-cut/src/vf_cut/{__init__,recut}.py`, `vf-cut/pyproject.toml`, `vf-cut/AGENTS.md` ou `vf-cut/*.bat`; colocar `@lru_cache` em `find_ffmpeg`, `find_ffprobe`, `find_melt` ou `find_windows_browser`; truncar código (`...`, `TODO`, `pass`, placeholders); silenciar exceções; desativar, pular ou enfraquecer testes/linters; adicionar dependências não listadas; implementar síntese procedural de áudio/SFX/música ou mídia fake em `src/`; mockar `ffmpeg`/`ffprobe`/`melt` nos testes de mídia (HTTP em testes unitários usa `httpx.MockTransport`); gerar `.mp4` automaticamente fora das tools `*_render`; escrever a flag NVENC proibida com underscore sob `src/`; tocar no `opencode.json` global (`~/.config/opencode/` ou `%APPDATA%\opencode`).
* **Qualidade obrigatória no escopo tocado:** funções curtas e coesas, *early returns*, DRY, tipagem estrita, remoção de código morto e imports não usados.
* **Circuit Breaker:** Execute a validação exata ao final da fase. Em falha, faça no máximo 2 tentativas de correção focada. Persistindo o erro, PARE imediatamente e retorne: arquivo, linha, causa provável e output bruto do erro.

## Fase 1: `vf-core` v1.8 + `tools/` — Blindagem Windows (`ffmpeg`/`melt`/`setup`), Precedência `.env`, `SearchCache` Multi-Processo, Guias Pós-Supressão e Helpers DRY de `setup_local` [P0]

### TL;DR

Corrige vazamentos/corridas reais no núcleo (`replace_file_atomic` e `vf_studio_setup._write_config` com retry `PermissionError`, `probe_webm_has_alpha` com guards Windows, `SearchCache.set` com read-fresh-merge, precedência/unset sincronizados no `configure_apis.py`, guias gerados após supressão `V2 × V3`, capítulos sem corte no meio da palavra) e extrai os helpers DRY de `setup_local` para os 5 pacotes irmãos.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-core/src/vf_core/{ffmpeg,melt,workspace,envelope,env,setup_local,profiles,__init__}.py` e `tools/{configure_apis,vf_studio_setup}.py` | Inspecionar implementações completas antes de editar |
| LER | `vf-core/tests/{test_core_phase1_media,test_core_phase2_kdenlive_and_melt,test_core_phase4_envelope,test_core_phase6_themes_env_workspace,test_configure_apis,test_setup_local,test_studio_setup}.py` | Conferir contratos e testes existentes |
| EDITAR | `vf-core/pyproject.toml` e `vf-core/src/vf_core/__init__.py` | Atualizar versão para `"1.8.0"` e reexportar `find_package_project_root`, `build_mcp_uv_command`, `find_package_guide`, `default_global_config_dirs` |
| EDITAR | `vf-core/src/vf_core/ffmpeg.py` e `vf-core/src/vf_core/melt.py` | (1) Em `ffmpeg.py:probe_webm_has_alpha`, passar `-nostdin`, `stdin=subprocess.DEVNULL`, `timeout=15.0` e `creationflags=subprocess.CREATE_NO_WINDOW` no Windows; (2) em `ffmpeg.py:replace_file_atomic`, aplicar retry com backoff `(0.02, 0.05, 0.10, 0.20, 0.40 s)` em `PermissionError` antes do fallback de nome único; (3) em `melt.py`, garantir `stderr_file.close()` antes de ler/deletar `stderr_path` em `finally` e usar `replace_file_atomic` para o MP4 final |
| EDITAR | `vf-core/src/vf_core/workspace.py` | (1) Em `SearchCache.set`, recarregar sempre o arquivo do disco (`_load_locked(force_reload=True)`) e mesclar a nova entrada antes de `write_text_atomic` para evitar perda de chaves quando dois MCPs compartilham `shared_cache_dir`; (2) em `clean_project_cache`, limpar também arquivos `.tmp` soltos em `assets/` e `cache/` (além dos pools não referenciados) e retornar `"freed_bytes": int` e `"remaining_bytes": int`; (3) em `_build_youtube_chapters` / `build_youtube_upload_md`, cortar títulos de capítulo em limite de palavra (`<= 60` chars, removendo pontuação/preposição final solta) |
| EDITAR | `vf-core/src/vf_core/envelope.py` | Gerar `guides` (`kdenlive:sequenceproperties.guides`) **após** a filtragem de supressão `V2 × V3`, garantindo que B-rolls suprimidos por sobreposição a WebMs nunca gerem guias fantasmas no `.kdenlive` |
| EDITAR | `vf-core/src/vf_core/env.py`, `vf-core/src/vf_core/profiles.py`, `tools/configure_apis.py` e `tools/vf_studio_setup.py` | (1) Em `env.py:load_workspace_env`, garantir que chaves ausentes/vazias sejam sempre preenchidas de `user_env_path()` mesmo quando `.env` local existir (nunca sobrescrevendo valor já definido); (2) em `profiles.py:load_channel_profile`, resolver `profile_path` relativo contra `search_from` (paridade com `themes.py`); (3) em `tools/configure_apis.py`, alinhar precedência de `_configured_values` ao runtime (`local_env` vence sobre `user_env_path()` quando ambos existirem) e em `--unset` / `LIMPAR` limpar também no `mirror_path` (`local_env`) se a chave existir lá; (4) em `tools/vf_studio_setup.py:_write_config` (100% stdlib, sem importar `vf_core`), adicionar retry de 5 tentativas com backoff em `PermissionError` no `os.replace` |
| EDITAR | `vf-core/src/vf_core/setup_local.py` | Expor helpers públicos reutilizáveis: `default_global_config_dirs() -> list[Path]`, `find_package_project_root(module_file: str \| Path, package_name: str) -> Path \| None`, `build_mcp_uv_command(project_root: Path \| None, entry_point: str, *, extras: Sequence[str] = ()) -> list[str]` e `find_package_guide(module_file: str \| Path) -> Path` |
| EDITAR | `vf-core/tests/{test_core_phase1_media,test_core_phase4_envelope,test_core_phase6_themes_env_workspace,test_configure_apis,test_setup_local,test_studio_setup}.py` | Testar: `replace_file_atomic` e `vf_studio_setup._write_config` recuperando de 2 `PermissionError`; `SearchCache` preservando entradas gravadas por outra instância no mesmo arquivo; `clean_project_cache` reportando `freed_bytes`/`remaining_bytes` e limpando `.tmp` em `assets/`; `envelope.py` não emitindo guia para B-roll suprimido por `V3`; `load_workspace_env` combinando `.env` local + `user_env_path()`; `configure_apis --unset` limpando chave tanto no `user_env_path()` quanto no `.env` local espelhado; capítulos de `YOUTUBE_UPLOAD.md` sem palavra cortada ao meio; helpers DRY de `vf_core.setup_local` |
| NÃO TOCAR | `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-audio/*`, `vf-shorts/*`, `vf-motion/*` | Pacotes irmãos tratados nas fases seguintes |

**Contratos e Invariantes:**

* **Precedência única de `.env` (runtime e `configure_apis.py`):** `os.environ` > `.env` do workspace > `~/.vf-studio/.env`. Ao rodar `configure_apis.py --unset KEY` sem `--env-file`, limpa em `~/.vf-studio/.env` e também no `.env` local se ele existir e contiver `KEY`.
* **Guias coerentes no `.kdenlive`:** nenhum guia `"B-roll <id>"` existe em `kdenlive:sequenceproperties.guides` se o clipe correspondente foi suprimido da faixa `V2` por colisão com `V3`.
* **`SearchCache` multi-instância:** `cache_a.set("broll", "q1", [...])` seguido de `cache_b.set("audio", "q2", [...])` no mesmo arquivo preserva ambas as chaves `"broll:q1"` e `"audio:q2"`.

**Passos (ordem estrita):**

1. Ler todos os arquivos listados em `LER`.
2. Editar `pyproject.toml`, `__init__.py`, `ffmpeg.py`, `melt.py`, `workspace.py`, `envelope.py`, `env.py`, `profiles.py`, `setup_local.py`, `tools/configure_apis.py` e `tools/vf_studio_setup.py`.
3. Atualizar os arquivos de teste listados.

**Edge Cases e Erros Previstos:**

* `load_workspace_env()` com `PIXABAY_API_KEY=local` no `.env` do workspace e `PIXABAY_API_KEY=user` + `FREESOUND_API_KEY=fs` em `~/.vf-studio/.env` -> carrega `PIXABAY_API_KEY=local` e `FREESOUND_API_KEY=fs`.
* `SearchCache.set` sobre arquivo corrompido (JSON truncado) -> trata fail-safe recriando dict limpo apenas para escrita de cache sem crashar o pipeline.
* Capítulo com frase de 120 caracteres -> título truncado no último espaço `<= 60` chars, sem terminar em vírgula/preposição solta (`"de"`, `"da"`, `"do"`, `"e"`, `"em"`, `"para"`, `"com"`, `"que"`).

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-core && uv run ruff check src tests ../tools/configure_apis.py ../tools/vf_studio_setup.py && uv run pytest -q && uv run vf-core health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-core health` com `"ok": true`.

## Fase 2: `vf-audio` v1.9 — Fim do Pumping no `tight_adaptive`, Cues Sem Órfãos de B-roll Suprimido, Cache Compartilhado de Downloads e DRY em `setup_local` [P0]

### TL;DR

Elimina os picos de pumping de 50 ms detectados no `.kdenlive` real com `ducking_mode="tight_adaptive"`, evita sugerir SFX sobre B-rolls que serão suprimidos por WebMs `V3`, adiciona reuso local de arquivos baixados em `<shared_cache_dir>/downloads/` (evitando baixar 6× as mesmas trilhas/SFX) e remove duplicação de `setup_local.py`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-audio/src/vf_audio/{ducking,cues,providers,pipeline,setup_local,__init__}.py`, `vf-audio/pyproject.toml` e `vf-audio/{AGENTS,README}.md` | Inspecionar `build_ducking_keyframes`, `suggest_audio_cues`, download de mídia e `setup_local.py` |
| LER | `vf-audio/tests/test_audio_phase{1_providers,2_ducking_and_cues,3_kdenlive_e2e,4_mcp_cli_setup}.py` | Conferir asserções existentes de ducking, cues, providers e setup |
| EDITAR | `vf-audio/pyproject.toml` e `vf-audio/src/vf_audio/__init__.py` | Atualizar versão para `"1.9.0"` |
| EDITAR | `vf-audio/src/vf_audio/ducking.py` | Corrigir pumping em `build_ducking_keyframes(..., ducking_mode="tight_adaptive")`: (1) exigir pausa real mínima `merge_pause_sec = 0.55` (em vez de `0.22 s`) para subir até `base_gain_db`, impedindo picos de `50 ms` a cada respiração curta entre frases; (2) nos `breath_points_sec`, aplicar envelope suave simétrico (`ramp_in = 0.35 s`, platô `0.40 s`, `ramp_out = 0.35 s`) elevado em `+4.5 dB` (`min(base_gain_db, duck_gain_db + 4.5)`) somente quando não houver transição de pausa dentro de `±1.5 s` (sem saltos abruptos de `1` frame) |
| EDITAR | `vf-audio/src/vf_audio/cues.py` | Em `suggest_audio_cues`: (1) quando `motion_manifest` for fornecido, coletar janelas `[start_sec, end_sec]` de `V3` sem `meta.get("allow_broll_overlap") is True` e descartar âncoras de `broll_manifest` cujo intervalo seja suprimido por `V3` (evitando SFX órfão em B-roll removido pelo `envelope.py`); (2) dentro de cada bucket, dar prioridade a âncoras de `motion_manifest` sobre `broll_manifest` quando os scores empatarem |
| EDITAR | `vf-audio/src/vf_audio/providers.py` | Em `search_audio` / download de candidatos: quando `shared_cache_dir` estiver ativo (via argumento ou `VF_STUDIO_CACHE_DIR`), manter subpasta `<shared_cache_dir>/downloads/`; antes de disparar download HTTP para `<candidate_id>`, verificar se já existe arquivo não-vazio `<shared_cache_dir>/downloads/<safe_id>.*`, copiando-o para `audio_pool/` sem chamada de rede; após download HTTP bem-sucedido, gravar cópia atômica em `<shared_cache_dir>/downloads/` |
| EDITAR | `vf-audio/src/vf_audio/setup_local.py`, `vf-audio/AGENTS.md` e `vf-audio/README.md` | Refatorar `setup_local.py` delegando `_global_config_dirs`, `_project_root`, `_mcp_command` e `_guide_source` aos helpers de `vf_core.setup_local` (preservando os nomes e assinaturas); atualizar docs para `v1.9.0` (mantendo `AGENTS.md <= 60` linhas) |
| EDITAR | `vf-audio/tests/test_audio_phase{1_providers,2_ducking_and_cues,3_kdenlive_e2e}.py` | Testar: `build_ducking_keyframes(..., ducking_mode="tight_adaptive")` com pausas curtas de `0.25 s` NÃO gerando picos de `50 ms` até `base_gain_db`, enquanto `breath_points_sec` gera subida suave (`>= 0.30 s` de rampa) acima de `duck_gain_db`; `suggest_audio_cues` descartando âncora de B-roll sobreposto a WebM `V3`; `search_audio` com `shared_cache_dir` em dois `output_dir` distintos fazendo apenas `1` download HTTP via `httpx.MockTransport` e reutilizando o arquivo local no segundo |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-shorts/*`, `vf-motion/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **Zero pumping em `tight_adaptive`:** para toda subida `duck_gain_db -> > duck_gain_db` nos keyframes gerados por `build_ducking_keyframes(..., ducking_mode="tight_adaptive")`, a duração entre o início da subida e o retorno a `duck_gain_db` é `>= 0.45 s` (nunca picos de `50–200 ms`).
* **SFX coerentes com a timeline final:** nenhum cue sugerido aponta para um B-roll `V2` cujo intervalo intersecta um WebM `V3` sem `allow_broll_overlap=True`.
* **Retrocompatibilidade:** `build_speech_intervals(transcript)` mantém `merge_pause_sec=0.40` e `build_ducking_keyframes(..., ducking_mode="standard")` mantém o comportamento original.

**Passos (ordem estrita):**

1. Ler todos os arquivos listados em `LER`.
2. Editar `pyproject.toml`, `__init__.py`, `ducking.py`, `cues.py`, `providers.py`, `setup_local.py`, `AGENTS.md` e `README.md`.
3. Atualizar os 3 arquivos de teste listados.

**Edge Cases e Erros Previstos:**

* Arquivo corrompido (0 bytes) em `<shared_cache_dir>/downloads/` -> ignorado e re-baixado via HTTP substituindo atomicamente a entrada corrompida.
* `breath_point` no primeiro ou último `0.3 s` do clipe -> timestamps clampados em `[0.0, clip_duration_sec]` mantendo keyframes estritamente crescentes em frames.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-audio && uv run ruff check src tests && uv run pytest -q && uv run vf-audio health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-audio health` com `"ok": true`.

## Fase 3: `vf-broll` v1.9 — Cache Compartilhado de Downloads, Preferência por Resolução `>= 1920px` e DRY em `setup_local` [P0]

### TL;DR

Reaproveita mídia já baixada em `<shared_cache_dir>/downloads/` entre múltiplos vídeos (cortando banda e taxa de `429` da Wikimedia), prioriza imagens de alta resolução (`>= 1920px` > `>= 1280px`) para reduzir `broll_image_upscaled` e remove código duplicado de `setup_local.py`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-broll/src/vf_broll/{providers,setup_local,__init__}.py`, `vf-broll/pyproject.toml` e `vf-broll/{AGENTS,README}.md` | Inspecionar ranking de candidatos, rotina de download e `setup_local.py` |
| LER | `vf-broll/tests/test_broll_phase{1_providers_and_motion,3_mcp_cli_setup}.py` | Conferir asserções de busca, ranking, downloads e setup |
| EDITAR | `vf-broll/pyproject.toml` e `vf-broll/src/vf_broll/__init__.py` | Atualizar versão para `"1.9.0"` |
| EDITAR | `vf-broll/src/vf_broll/providers.py` | (1) Quando `shared_cache_dir` estiver ativo (via parâmetro ou `VF_STUDIO_CACHE_DIR`), manter `<shared_cache_dir>/downloads/`: antes de baixar um candidato via HTTP, reusar cópia local não-vazia se existir; após download HTTP bem-sucedido, salvar cópia atômica no cache compartilhado (preservando tracking obrigatório do Unsplash quando aplicável); (2) no ordenamento/ranking de candidatos de imagem, aplicar desempate/bônus determinístico por resolução (`width >= 1920` recebe `+0.15`, `width >= 1280` recebe `+0.07`, `width < 900` recebe `-0.10`) preservando relevância textual como critério primário |
| EDITAR | `vf-broll/src/vf_broll/setup_local.py`, `vf-broll/AGENTS.md` e `vf-broll/README.md` | Refatorar `setup_local.py` delegando para `vf_core.setup_local`; atualizar docs para `v1.9.0` (mantendo `AGENTS.md <= 60` linhas) |
| EDITAR | `vf-broll/tests/test_broll_phase1_providers_and_motion.py` | Testar: `search_broll` em dois `output_dir` diferentes com mesmo `shared_cache_dir` fazendo download HTTP da mídia apenas `1` vez via `httpx.MockTransport` e reutilizando o arquivo no segundo; ranking de imagens com mesma relevância escolhendo candidato `1920x1080` antes de `1024x576` |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-audio/*`, `vf-shorts/*`, `vf-motion/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **Relevância acima de resolução:** bônus de resolução (`<= +0.15`) serve para desempatar e elevar nitidez sem promover imagem irrelevante acima de uma imagem com match textual forte.
* **Cache compartilhado seguro:** `broll_pool/` do envelope continua recebendo sua cópia local (para `clean_project_cache` e portabilidade do envelope); o cache compartilhado em `<shared_cache_dir>/downloads/` nunca é apagado por `clean_project_cache`.

**Passos (ordem estrita):**

1. Ler todos os arquivos listados em `LER`.
2. Editar `pyproject.toml`, `__init__.py`, `providers.py`, `setup_local.py`, `AGENTS.md` e `README.md`.
3. Atualizar `test_broll_phase1_providers_and_motion.py`.

**Edge Cases e Erros Previstos:**

* Dois downloads concorrentes do mesmo `candidate_id` dentro de `search_broll_batch` -> escrita atômica via arquivo temporário com UUID + `replace_file_atomic` no `<shared_cache_dir>/downloads/` sem corromper o arquivo.
* Candidato sem `width` informado (`width=0`) -> recebe ajuste `0.0` (neutro, sem penalidade falsa).

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-broll && uv run ruff check src tests && uv run pytest -q && uv run vf-broll health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-broll health` com `"ok": true`.

## Fase 4: `vf-motion` v1.8 — Blindagem do Snap `V1` (`camera_fx`), Cache de WebMs por Hash de Conteúdo e DRY em `setup_local` [P0]

### TL;DR

Garante que `_snap_to_v1_boundaries` nunca gere efeito curto demais (`< 1.0 s`) nem invada janelas de `V2`/`V3`, adiciona cache determinístico por SHA-256 nos gráficos HTML em `assets/motion/` (evitando re-renderizar Playwright/VP9 em re-execuções idênticas) e remove duplicação de `setup_local.py`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-motion/src/vf_motion/{camera_fx,pipeline,setup_local,__init__}.py`, `vf-motion/pyproject.toml` e `vf-motion/{AGENTS,README}.md` | Inspecionar `_snap_to_v1_boundaries`, renderização de placements HTML em `pipeline.py` e `setup_local.py` |
| LER | `vf-motion/tests/test_motion_phase{1_templates_and_render,2_kdenlive_and_mcp}.py` | Conferir asserções de `camera_fx`, reuso de `.webm` e setup |
| EDITAR | `vf-motion/pyproject.toml` e `vf-motion/src/vf_motion/__init__.py` | Atualizar versão para `"1.8.0"` |
| EDITAR | `vf-motion/src/vf_motion/camera_fx.py` | Em `_snap_to_v1_boundaries`: receber `blocked_windows` e `duration_sec`; rejeitar snap individual de `new_start` ou `new_end` se ele fizer `[new_start, new_end]` intersectar `blocked_windows`, ultrapassar `duration_sec` ou encolher para `< 1.0 s` (mantendo a borda original segura nesse caso) |
| EDITAR | `vf-motion/src/vf_motion/pipeline.py` | Em `apply_motion_project`, antes de disparar `render_html_alpha_webm_isolated` para um placement HTML (`kind="graphic"` sem `local_path`), calcular digest SHA-256 curto (16 hex) de `(template, params_sorted_json, round(duration_sec, 3), theme.model_dump(), bottom_safe_px, width, height, fps_num, fps_den)` e verificar `assets_dir / f".{asset_id}.hash"` + existência de `output_webm` com `probe_webm_has_alpha(output_webm) is True`: em cache hit, pular o render Playwright/VP9, marcar `meta["cached"] = True` e seguir normalmente; em cache miss, renderizar e gravar `.hash` via `write_text_atomic` |
| EDITAR | `vf-motion/src/vf_motion/setup_local.py`, `vf-motion/AGENTS.md` e `vf-motion/README.md` | Refatorar `setup_local.py` delegando para `vf_core.setup_local`; atualizar docs para `v1.8.0` (mantendo `AGENTS.md <= 60` linhas) |
| EDITAR | `vf-motion/tests/test_motion_phase{1_templates_and_render,2_kdenlive_and_mcp}.py` | Testar: `_snap_to_v1_boundaries` recusando snap que invadiria janela `V2`/`V3` ou deixaria duração `< 1.0 s`; duas chamadas seguidas de `apply_motion_project` com mesmos parâmetros chamando `render_html_alpha_webm_isolated` apenas na 1ª vez (`calls == 1`) e reusando na 2ª (`cached == True`), e re-renderizando se `params` ou `theme` mudar |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-audio/*`, `vf-shorts/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **Invalidação exata do cache de WebM:** qualquer mudança em `template`, `params`, `duration_sec`, `theme`, `bottom_safe_px` ou dimensões/fps altera o hash e dispara novo render; nunca serve WebM obsoleto nem opaco (`probe_webm_has_alpha` obrigatório no hit).
* **Segurança do snap `V1`:** toda sugestão retornada por `suggest_camera_fx` mantém `end_sec - start_sec >= 1.0` e `0` sobreposição com `broll_manifest` e `motion_manifest`.

**Passos (ordem estrita):**

1. Ler todos os arquivos listados em `LER`.
2. Editar `pyproject.toml`, `__init__.py`, `camera_fx.py`, `pipeline.py`, `setup_local.py`, `AGENTS.md` e `README.md`.
3. Atualizar os 2 arquivos de teste de `vf-motion`.

**Edge Cases e Erros Previstos:**

* Usuário substitui manualmente `assets/motion/g01.webm` por arquivo inválido/corrompido mantendo `.g01.hash` -> `probe_webm_has_alpha` retorna `False` e força re-render limpo.
* `clean_project_cache` no `vf-core` -> arquivos `assets/motion/*.hash` não têm extensão `.tmp`, logo não são apagados indevidamente.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-motion && uv run ruff check src tests && uv run pytest -q && uv run vf-motion health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-motion health` com `"ok": true`.

## Fase 5: `vf-shorts` v1.6 + `vf-captions` v1.9 — `hook_selector` Sugerindo `screen_speaker_split`, Prova E2E de Reuso CTC em Shorts, Monotonicidade ASS Inter-Chunk e DRY em `setup_local` [P0]

### TL;DR

Alinha `hook_selector.py` ao layout `screen_speaker_split` quando o trecho menciona demonstração de tela, garante e testa E2E que `aligned_words.json` propagado para o envelope do Short realmente é reutilizado pelo `vf-captions` (`reused > 0`), garante monotonicidade de centissegundos também entre chunks consecutivos do `.ass` e remove duplicação de `setup_local.py` nos dois pacotes.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-shorts/src/vf_shorts/{hook_selector,pipeline,setup_local,__init__}.py`, `vf-shorts/pyproject.toml` e `vf-shorts/{AGENTS,README}.md` | Inspecionar `recommended_layout`, propagação de `aligned_words.json` e `setup_local.py` |
| LER | `vf-captions/src/vf_captions/{aligner,ass_writer,setup_local,__init__}.py`, `vf-captions/pyproject.toml` e `vf-captions/{AGENTS,README}.md` | Inspecionar lookup de `aligned_words.json`, monotonicidade inter-chunk no `.ass` e `setup_local.py` |
| LER | `vf-shorts/tests/test_shorts_phase{1_hooks_and_tracker,2_kdenlive_e2e,3_mcp_cli_setup}.py` e `vf-captions/tests/{test_captions_phase1_ass,test_captions_sync_fix,test_captions_phase3_mcp_cli_setup}.py` | Conferir asserções existentes antes de editar |
| EDITAR | `vf-shorts/pyproject.toml`, `vf-shorts/src/vf_shorts/__init__.py`, `vf-captions/pyproject.toml` e `vf-captions/src/vf_captions/__init__.py` | Atualizar versões para `vf-shorts "1.6.0"` e `vf-captions "1.9.0"` |
| EDITAR | `vf-shorts/src/vf_shorts/hook_selector.py` | Quando `screen` for `True` (match em `_SCREEN_TERMS` no trecho), definir `recommended_layout = "screen_speaker_split"` (em vez de `"split_screen"`), mantendo `"full_face"` quando `screen=False` |
| EDITAR | `vf-shorts/src/vf_shorts/pipeline.py` e `vf-captions/src/vf_captions/aligner.py` | (1) Verificar/ajustar o formato e localização do `aligned_words.json` propagado em `vf-shorts/pipeline.py` e a leitura em `vf-captions/aligner.py` para garantir que `generate_captions_project(job_state_path=short_job_state)` encontre e reutilize as entradas alinhadas do Short com `reused > 0` e timestamps exatos dentro de `[0, short.duration_sec]` (sem depender de `vf_cut` importado em `vf-captions`!) |
| EDITAR | `vf-captions/src/vf_captions/ass_writer.py` | Rastrear `last_end_cs: int = 0` ao longo de **todos** os chunks em `render_ass()` (passando/atualizando entre chamadas a `_active_word_events` e `_karaoke_events`), garantindo que o primeiro evento do chunk `k+1` tenha sempre `start_cs >= last_end_cs` (eliminando qualquer sobreposição de `0.01 s` na fronteira entre dois chunks) |
| EDITAR | `vf-shorts/src/vf_shorts/setup_local.py`, `vf-captions/src/vf_captions/setup_local.py`, `{vf-shorts,vf-captions}/{AGENTS,README}.md` | Refatorar ambos os `setup_local.py` para delegar aos helpers de `vf_core.setup_local`; atualizar docs para `vf-shorts 1.6.0` e `vf-captions 1.9.0` (mantendo `AGENTS.md <= 60` linhas) |
| EDITAR | `vf-shorts/tests/test_shorts_phase{1_hooks_and_tracker,2_kdenlive_e2e}.py` e `vf-captions/tests/{test_captions_phase1_ass,test_captions_sync_fix}.py` | Testar: `suggest_short_hooks` retornando `recommended_layout == "screen_speaker_split"` em frase com termo de tela (`"olha aqui na tela o código"`); teste E2E de `create_short_project` com `aligned_words.json` presente no job longo seguido de lookup do `vf-captions` comprovando `reused >= 1` no Short; `render_ass` com dois chunks colados (`1.004 s` / `1.005 s`) mantendo `start_cs[i] >= end_cs[i-1]` globalmente; isolamento AST (`0` imports de `vf_cut` em `vf-captions`) mantido |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-broll/*`, `vf-audio/*`, `vf-motion/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **Monotonicidade global ASS:** para TODAS as linhas `Dialogue:` do `.ass` gerado (inclusive através de fronteiras de chunk), `start_cs[i] >= end_cs[i-1]` e `end_cs[i] >= start_cs[i] + 1`.
* **Reuso CTC em Shorts:** quando o `work_dir` do `vf-cut` contém `aligned_words.json` cobrindo palavras dentro da janela do Short, `vf-captions` rodando sobre o `job_state.json` do Short reporta `reused >= 1`.
* **Isolamento AST mantido:** `vf-captions/src/vf_captions/` continua com `0` imports de `vf_cut`.

**Passos (ordem estrita):**

1. Ler todos os arquivos listados em `LER`.
2. Editar `vf-shorts` (`pyproject.toml`, `__init__.py`, `hook_selector.py`, `pipeline.py`, `setup_local.py`, `AGENTS.md`, `README.md`).
3. Editar `vf-captions` (`pyproject.toml`, `__init__.py`, `aligner.py`, `ass_writer.py`, `setup_local.py`, `AGENTS.md`, `README.md`).
4. Atualizar os arquivos de teste listados.

**Edge Cases e Erros Previstos:**

* `aligned_words.json` ausente no envelope longo -> `create_short_project` continua normalmente sem erro nem warning falso.
* Dois chunks em `render_ass` onde o chunk 2 começa `0.004 s` antes do fim arredondado do chunk 1 -> `start_cs` do chunk 2 é avançado para `last_end_cs`, preservando duração `>= 0.01 s`.

**Validação (PASS/FAIL):**

* **Comando:** `(cd vf-shorts && uv run ruff check src tests && uv run pytest -q && uv run vf-shorts health) && (cd vf-captions && uv run ruff check src tests && uv run pytest -q && uv run vf-captions health)`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` em `vf-shorts` e `vf-captions` e ambos os `health` com `"ok": true`.

## Fase 6: `vf-cut` (Escritas Atômicas Windows + `cut_transcript(only_flagged=True)`) + Consolidação `vf-studio` v2.10.0, Limpeza `PLAN-vf-studio-v2.9.0.md` e Validação Global [P1]

### TL;DR

Elimina riscos de `PermissionError` e arquivos truncados no `vf-cut` delegando escritas atômicas para `vf_core.write_text_atomic` e usando UUID + `finally` nos WAVs temporários, adiciona `only_flagged=True` em `cut_transcript` para reduzir custo de contexto durante revisões (sem enfraquecer o gate `require_full_read`), remove `PLAN-vf-studio-v2.9.0.md`, sincroniza versões para `v2.10.0` e valida os 7 pacotes.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-cut/src/vf_cut/{media,aligner,nle,planner_reports,verify,mcp_server}.py` | Inspecionar escritas em disco, WAVs temporários e `_transcript_impl` / `cut_transcript` |
| LER | `README.md`, `instalar_vf_studio.bat`, `preparar_pasta_vf_studio.bat`, `vf-core/tests/test_studio_setup.py`, `vf-cut/tests/{test_v45_cli_parity_health_and_gates,test_v42_windows_ctc_and_editorial_fixes,test_v34_gate_guards_caches_and_bats}.py` | Conferir guardas contratuais e strings de versão |
| EDITAR | `vf-cut/src/vf_cut/{media,aligner,nle,planner_reports,verify}.py` | (1) Delegar `_write_json_atomic` (`media.py`), `_write_cache` (`aligner.py`), `_write_xml` (`nle.py`) e escritas de `cut_plan.json`/`cut_audit.md`/`review_script.md`/`dropped_clips_diff.md`/`verify_report.json`/`verify_script.md` para `vf_core.write_text_atomic` (UUID + retry `PermissionError` no Windows); (2) em `media.py` (`extract_analysis_wav`, `normalize_analysis_wav_linear`, `normalize_loudness_2pass`), usar sufixo `uuid4().hex` nos WAVs temporários com limpeza garantida em `finally` |
| EDITAR | `vf-cut/src/vf_cut/mcp_server.py` | Adicionar parâmetro opcional `only_flagged: bool = False` em `_transcript_impl` e `cut_transcript`: quando `only_flagged=True`, filtrar a lista retornada para apenas clipes com `flags` não-vazio (com `numbered_words` incluído), retornar `"filtered_only_flagged": True` e **não** alterar/completar `read_state` (preservando integralmente o gate `require_full_read=True`) |
| EDITAR | `vf-cut/tests/test_v45_cli_parity_health_and_gates.py` | Testar: `cut_transcript(..., only_flagged=True)` retornando somente clipes flagados sem marcar `read_progress.complete = True` e mantendo `require_full_read` funcionando após leitura normal; `_write_json_atomic` recuperando de `PermissionError` via `vf_core.write_text_atomic` |
| EDITAR | `README.md`, `instalar_vf_studio.bat`, `preparar_pasta_vf_studio.bat`, `vf-core/{README.md,instalar_vf_core.bat,preparar_pasta_vf_core.bat}`, `vf-captions/{instalar_vf_captions.bat,preparar_pasta_vf_captions.bat}`, `vf-broll/{instalar_vf_broll.bat,preparar_pasta_vf_broll.bat}`, `vf-audio/{instalar_vf_audio.bat,preparar_pasta_vf_audio.bat}`, `vf-shorts/{instalar_vf_shorts.bat,preparar_pasta_vf_shorts.bat}`, `vf-motion/{instalar_vf_motion.bat,preparar_pasta_vf_motion.bat}` | Sincronizar versões para `vf-studio v2.10.0` (`vf-core 1.8.0`, `vf-cut 4.4.1`, `vf-captions 1.9.0`, `vf-broll 1.9.0`, `vf-audio 1.9.0`, `vf-shorts 1.6.0`, `vf-motion 1.8.0`), preservando 100% das guardas exigidas pelos testes do `vf-cut` |
| EDITAR | `vf-core/tests/test_studio_setup.py` | Verificar ausência de `PLAN-vf-studio-v2.9.0.md` na raiz |
| REMOVER | `PLAN-vf-studio-v2.9.0.md` | Limpeza da raiz após confirmar ausência de referências em `*/tests/` |
| NÃO TOCAR | `vf-cut/src/vf_cut/{__init__,recut}.py`, `vf-cut/pyproject.toml`, `vf-cut/AGENTS.md`, `vf-cut/*.bat` | Fronteiras congeladas do `vf-cut` |

**Contratos e Invariantes:**

* **`vf-cut` compatibilidade estrita:** `vf_cut.__version__ == "4.4.1"`, `recut.py` continua 100% isolado (zero import de `vf_core`), `AGENTS.md` e `*.bat` do `vf-cut` intactos, e 100% dos testes v1.1–v4.5 passando.
* **Gate `require_full_read` intacto:** chamar `cut_transcript(..., only_flagged=True)` nunca pode marcar `read_progress.complete = True` nem liberar `cut_plan(require_full_read=True)`.

**Passos (ordem estrita):**

1. Ler todos os arquivos listados em `LER`.
2. Editar `vf-cut/src/vf_cut/{media,aligner,nle,planner_reports,verify,mcp_server}.py` e `vf-cut/tests/test_v45_cli_parity_health_and_gates.py`.
3. Verificar via busca que nenhum teste referencia `PLAN-vf-studio-v2.9.0.md`; remover `PLAN-vf-studio-v2.9.0.md`.
4. Atualizar versões em `README.md`, instaladores/wrappers `.bat` fora de `vf-cut` e `vf-core/tests/test_studio_setup.py`.
5. Executar a validação global nos 7 pacotes + `tools/`.

**Edge Cases e Erros Previstos:**

* `cut_transcript(..., only_flagged=True)` em vídeo sem nenhum clipe flagado -> retorna `"clips": []`, `"total_flagged": 0`, `"next_offset": None`, sem alterar `read_state`.
* `media.py:extract_analysis_wav` falhando no meio do FFmpeg -> bloco `finally` remove o WAV temporário com UUID sem deixar lixo em `work/`.

**Validação (PASS/FAIL):**

* **Comando:**
```bash
(cd vf-core && uv run ruff check src tests ../tools/configure_apis.py ../tools/vf_studio_setup.py && uv run pytest -q && uv run vf-core health) && (cd vf-cut && uv run ruff check src tests && uv run pytest -q && uv run vf-cut health) && (cd vf-captions && uv run ruff check src tests && uv run pytest -q && uv run vf-captions health) && (cd vf-broll && uv run ruff check src tests && uv run pytest -q && uv run vf-broll health) && (cd vf-audio && uv run ruff check src tests && uv run pytest -q && uv run vf-audio health) && (cd vf-shorts && uv run ruff check src tests && uv run pytest -q && uv run vf-shorts health) && (cd vf-motion && uv run ruff check src tests && uv run pytest -q && uv run vf-motion health)

```


* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` nos 7 pacotes (`vf-core`, `vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`, `vf-shorts`, `vf-motion`) e todos os `health` retornando `"ok": true`.
