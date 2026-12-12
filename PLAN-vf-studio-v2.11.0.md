## TL;DR

* **Objetivo:** Evoluir o `vf-studio` para a `v2.11.0` corrigindo 100% dos defeitos reais encontrados no teste completo da `v2.10.0` (WebMs sem alfa `yuva420p`, `quote_card` sobreposto/cabeçalho vazado, `text_behind` fallback sobre o rosto, gráficos `V3/V4` sobrepostos entre si, `screen_speaker_split` com `V2` dessincronizada dos cortes da `V1` + tracking por segmento, filtro anti-violência/NSFW em B-roll, pré-filtro de duração + dedup cross-query, trim de SFX longos resgatando `whoosh`, 6 bugs do `vf-cut` + `align_scope="all_kept"`, higienização de legendas e reuso CTC nos Shorts) e implementando as bibliotecas de **mídia aprovada** (`sfx`, `music`, `broll`) + guias Kdenlive de B-roll no formato `[provedor] "busca"` + validação editorial automática.
* **Plano:** 7 fases em ordem sequencial (`Fase 1` -> `Fase 7`).
* **Critério global de pronto:** `ruff check src tests` e `pytest -q` com exit code `0` e `0 failed` nos 7 pacotes (`vf-core`, `vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`, `vf-shorts`, `vf-motion`) + `tools/{configure_apis,vf_studio_setup}.py`, todos os `health` retornando `"ok": true`, `PLAN-vf-studio-v2.10.0.md` removido e provas reais via `melt.exe`.

## Protocolo de Execução (OpenCode | DeepSeek V4.1 Flash 1017)

* Execute 1 fase por sessão limpa, respeitando estritamente a ordem numérica (`Fase 1` -> `Fase 7`).
* Leia SOMENTE os arquivos listados em `LER` e `EDITAR` da fase atual antes de editar.
* **Proibido:** tocar arquivos fora da lista; importar `vf_cut` em `vf-core` ou `vf-captions`; importar `vf_core` em `tools/vf_studio_setup.py`; alterar `vf-cut/src/vf_cut/{__init__,recut}.py`, `vf-cut/pyproject.toml`, `vf-cut/AGENTS.md` ou `vf-cut/*.bat`; colocar `@lru_cache` em `find_ffmpeg`, `find_ffprobe`, `find_melt` ou `find_windows_browser`; truncar código (`...`, `TODO`, `pass`, placeholders); silenciar exceções; desativar, pular ou enfraquecer testes/linters; adicionar dependências não listadas; implementar síntese procedural de áudio/SFX/música ou mídia fake em `src/`; mockar `ffmpeg`/`ffprobe`/`melt` nos testes de mídia (HTTP em testes unitários usa `httpx.MockTransport`); gerar `.mp4` automaticamente fora das tools `*_render`; escrever a flag NVENC proibida com underscore sob `src/`; tocar no `opencode.json` global (`~/.config/opencode/` ou `%APPDATA%\opencode`).
* **Qualidade obrigatória no escopo tocado:** funções curtas e coesas, *early returns*, DRY, tipagem estrita, remoção de código morto e imports não usados.
* **Circuit Breaker:** Execute a validação exata ao final da fase. Em falha, faça no máximo 2 tentativas de correção focada. Persistindo o erro, PARE imediatamente e retorne: arquivo, linha, causa provável e output bruto do erro.

## Fase 1: `vf-core` v1.9 — Bibliotecas de Mídia Aprovada (`approved/`), Guias B-roll `[provedor] "busca"`, Validação Editorial (`editorial_checks`) e QA Sheet Dedicado [P0]

### TL;DR

Cria o gerenciador unificado de pastas de mídia aprovada (`~/.vf-studio/approved/{sfx,music,broll}` + overrides de canal/projeto), muda os guias de B-roll no `.kdenlive` para exibir provedor + busca feita (em vez do nome do arquivo), adiciona checagens editoriais reais em `validator.py` (alfa de WebMs, duplicidade B-roll, cobertura `45 s`, sobreposição `V3/V4`), garante amostragem de todos os itens de motion no `qa_sheet.py` e documenta `retention_reason` no `clean_project_cache`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-core/src/vf_core/{profiles,envelope,validator,qa_sheet,workspace,cli,__init__}.py` e `vf-core/pyproject.toml` | Inspecionar implementações atuais antes de editar |
| LER | `vf-core/tests/{test_core_phase4_envelope,test_core_phase5_validator_and_mapping,test_core_phase6_themes_env_workspace}.py` | Conferir contratos e testes existentes |
| CRIAR | `vf-core/src/vf_core/approved_media.py` | Resolução de pastas de mídia aprovada (`sfx`, `music`, `broll`), listagem determinística por extensão e políticas de uso (`auto`, `approved_only`, `online_only`) |
| EDITAR | `vf-core/pyproject.toml` e `vf-core/src/vf_core/__init__.py` | Atualizar versão para `"1.9.0"` e reexportar `ApprovedSourceMode`, `default_approved_root`, `resolve_approved_dir`, `list_approved_media` |
| EDITAR | `vf-core/src/vf_core/profiles.py` e `channels/{bernardes_ai,canal_principal}.json` | Adicionar campo opcional `local_broll_dir: str = ""` em `ChannelProfile` (ao lado de `local_music_dir` e `local_sfx_dir` já existentes) |
| EDITAR | `vf-core/src/vf_core/envelope.py` | Alterar o texto dos guias de B-roll (`type=1`) em `kdenlive:sequenceproperties.guides`: usar `provider = str(asset.meta.get("provider") or asset.provider or "local")` e `query = str(asset.meta.get("query") or asset.meta.get("search_query") or asset.meta.get("anchor_word") or "").strip()`, emitindo `f'B-roll [{provider}] "{query}"'` (truncado a `<= 60` chars no total) quando `query` existir ou `f'B-roll [{provider}]'` se vazia — **nunca** imprimir `asset.asset_id` / nome de arquivo no guia de B-roll |
| EDITAR | `vf-core/src/vf_core/validator.py` e `vf-core/src/vf_core/cli.py` | (1) Adicionar bloco `editorial_checks` em `validate_final_project`: `motion_alpha_ok: bool`, `motion_missing_alpha: list[str]` (verificando `probe_webm_has_alpha` em todo `.webm` de `manifests/motion.json`), `broll_duplicate_sources: list[str]`, `broll_windows_total: int`, `broll_windows_with_video: int`, `broll_windows_with_image: int`, `v3_v4_graphic_overlaps: list[dict[str, Any]]`; (2) quando `motion_missing_alpha` for não-vazio, adicionar `"motion_webm_missing_alpha"` em `warnings` (e falhar se `strict_editorial=True`); (3) incluir `editorial_checks` resumido no `vf-core validate-project --summary` |
| EDITAR | `vf-core/src/vf_core/qa_sheet.py` | Em `_directed_samples`: priorizar e incluir **100% dos assets de `manifests/motion.json**` (amostrando cada gráfico HTML / `perspective_25d` / `text_behind` em `start + min(1.8, max(0.3, span * 0.45))` — meio do estado estático legível — com rótulo `f"{asset_id} @{ts:.1f}s"`) antes de distribuir as vagas restantes entre B-rolls e `camera_fx` (aumentando `max_frames` padrão quando necessário para comportar todos os motion + amostras de B-roll até `24` frames) |
| EDITAR | `vf-core/src/vf_core/workspace.py` | Em `clean_project_cache`, incluir `"retention_reason": "retained_referenced_or_processed_assets"` e `"pool_vs_assets_note": "originais nao referenciados no pool sao removidos; copias processadas em assets/ sao mantidas"` no dict de retorno |
| EDITAR | `vf-core/tests/{test_core_phase4_envelope,test_core_phase5_validator_and_mapping,test_core_phase6_themes_env_workspace}.py` | Testar: `resolve_approved_dir`/`list_approved_media` para `sfx`, `music`, `broll` (precedência: argumento explícito -> env `VF_STUDIO_APPROVED_DIR/<kind>` -> `<workspace>/approved/<kind>` -> `~/.vf-studio/approved/<kind>`); guia de B-roll exibindo `'B-roll [wikimedia] "typing keyboard"'` sem o filename; `validate_final_project` populando `editorial_checks` e detectando WebM opaco, B-roll duplicado e sobreposição `V3/V4`; `_directed_samples` incluindo todos os 7 itens de motion; `clean_project_cache` expondo `retention_reason` |
| NÃO TOCAR | `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-audio/*`, `vf-shorts/*`, `vf-motion/*` | Pacotes irmãos tratados nas fases seguintes |

**Contratos e Invariantes:**

* **`vf-core/src/vf_core/approved_media.py`:**
* `ApprovedSourceMode = Literal["auto", "approved_only", "online_only"]`.
* `ApprovedKind = Literal["sfx", "music", "broll"]`.
* `default_approved_root() -> Path`: `Path.home() / ".vf-studio" / "approved"`.
* `resolve_approved_dir(kind: ApprovedKind, *, explicit_dir: str | Path | None = None, search_from: str | Path | None = None) -> Path`: precedência `explicit_dir` (se não vazio) -> `os.environ["VF_STUDIO_APPROVED_DIR"] / kind` (se definido) -> `<search_from>/approved/<kind>` (se existir) -> `default_approved_root() / kind`.
* `list_approved_media(kind: ApprovedKind, *, explicit_dir: str | Path | None = None, search_from: str | Path | None = None, media_filter: Literal["all", "video", "image", "audio"] = "all") -> list[Path]`: retorna arquivos válidos ordenados deterministicamente (ignorando ocultos/`.tmp`/0 bytes; extensões: áudio `{.wav,.mp3,.ogg,.flac,.m4a,.opus}`, vídeo `{.mp4,.mkv,.webm,.mov}`, imagem `{.png,.jpg,.jpeg,.webp}`).


* **Guia de B-roll no Kdenlive:** formato `'B-roll [<provider>] "<query>"'` (ou `'B-roll [<provider>]'` sem query); nunca exibe UUID ou nome bruto do arquivo.

**Passos (ordem estrita):**

1. Ler todos os arquivos listados em `LER`.
2. Criar `vf-core/src/vf_core/approved_media.py`.
3. Editar `pyproject.toml`, `__init__.py`, `profiles.py`, `channels/*.json`, `envelope.py`, `validator.py`, `cli.py`, `qa_sheet.py` e `workspace.py`.
4. Atualizar os 3 arquivos de teste de `vf-core`.

**Edge Cases e Erros Previstos:**

* `resolve_approved_dir("sfx")` quando a pasta ainda não existe -> retorna o `Path` sem erro e `list_approved_media` retorna `[]`.
* `manifests/broll.json` legado sem `meta["query"]` -> guia cai limpo em `meta["anchor_word"]` ou `'B-roll [<provider>]'` sem crash.
* `validate_final_project` em projeto sem `manifests/motion.json` -> `editorial_checks["motion_alpha_ok"] = True`, `motion_missing_alpha = []`.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-core && uv run ruff check src tests ../tools/configure_apis.py ../tools/vf_studio_setup.py && uv run pytest -q && uv run vf-core health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-core health` com `"ok": true`.

## Fase 2: `vf-motion` v1.9 — Alfa Real VP9a (`yuva420p` Obrigatório), Fix `quote_card`, `text_behind` Fallback Seguro Longe do Rosto e Zero Sobreposição `V3/V4` [P0]

### TL;DR

Corrige os 4 defeitos visuais P0 do `vf-motion` vistos na QA da `v2.10.0`: garante canal alfa real (`yuva420p` + `alpha_mode=1` verificado por `probe_webm_has_alpha`, falhando fail-closed se opaco), corrige o `quote_card` (sem cabeçalhos vazados e sem colisão de texto), reposiciona o fallback do `text_behind` longe do rosto detectado via Haar (ou pula se não houver faixa livre) e impede sobreposição entre WebMs (`V3` vs `V4`) reportando `anchor_shift_sec` e `has_alpha` por item.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-motion/src/vf_motion/{renderer,templates,subject_matte,pipeline,models,mcp_server,__init__}.py` e `vf-motion/pyproject.toml` | Inspecionar encode VP9a, template `quote_card`, fallback `sign_only`, alocação `z_hint`/`V3`/`V4` e `motion_apply_result.json` |
| LER | `vf-motion/tests/test_motion_phase{1_templates_and_render,2_kdenlive_and_mcp}.py` | Conferir asserções de alfa, templates, `text_behind` e `apply_motion_project` |
| EDITAR | `vf-motion/pyproject.toml` e `vf-motion/src/vf_motion/__init__.py` | Atualizar versão para `"1.9.0"` |
| EDITAR | `vf-motion/src/vf_motion/renderer.py` | (1) Auditar e corrigir `render_html_alpha_webm`: capturar frames PNG RGBA transparentes (`omit_background=True` no Playwright + `html, body { background: transparent !important; }`) e encodar com `-c:v libvpx-vp9 -pix_fmt yuva420p -auto-alt-ref 0 -lag-in-frames 0 -b:v 0 -crf 28 -metadata:s:v:0 alpha_mode="1"` (verificando no ffmpeg instalado que o output tem `alpha_mode=1` e `probe_webm_has_alpha(out) == True`); (2) **nunca** aceitar silenciosamente um WebM `yuv420p` opaco — levantar `MotionRenderError("motion_webm_missing_alpha")` se `probe_webm_has_alpha(out)` for `False` |
| EDITAR | `vf-motion/src/vf_motion/templates.py` | (1) Corrigir `_quote_card`: remover qualquer kicker/cabeçalho default hardcoded (só renderizar kicker/source se explicitamente enviado em `params`), separar o glifo de aspas decorativo (`“`) em bloco/margem própria (`display: block; line-height: 0.8; margin-bottom: 12px`, nunca `position: absolute` atrás do texto!), e ajustar dinamicamente `font-size` conforme `len(quote)` (`<= 90` chars -> `44px`, `91..150` -> `38px`, `> 150` -> `34px` com `max_chars=220` truncado com `"…"` em limite de palavra) para **zero** sobreposição de texto; (2) auditar os outros 11 templates removendo qualquer texto placeholder de domínio (ex.: `"FAA"`, `"Aviação"`, etc.) quando o campo opcional não for passado |
| EDITAR | `vf-motion/src/vf_motion/subject_matte.py` | (1) Substituir escrita manual em `_write_worker_status` por `vf_core.write_text_atomic`; (2) adicionar helper `detect_face_band_y(video_path: Path, start_sec: float, end_sec: float) -> tuple[float, float] |
| EDITAR | `vf-motion/src/vf_motion/models.py`, `vf-motion/src/vf_motion/pipeline.py`, `vf-motion/AGENTS.md` e `vf-motion/README.md` | (1) Em `pipeline.py`, ordenar todos os placements de overlay (`graphic`, `perspective_25d`, `text_behind` fallback) por `applied_start_sec` **após** aplicar `anchor_text` e `enforce_reading_time`; garantir **zero sobreposição** entre overlays de motion (`V3`): se `curr.start_sec < prev.end_sec + 0.30`, primeiro encurtar `prev.end_sec` (respeitando `min_readable` se possível) ou deslocar `curr.start_sec = prev.end_sec + 0.30` (clampando/removendo se passar do fim do vídeo) e colocar todos os gráficos HTML na faixa `V3` (`z_hint=20`), reservando `V4` (`z_hint=30`) **exclusivamente** para `presenter_matte` real (`matte_ok=True`); (2) registrar em cada item de `motion_apply_result.json`: `planned_start_sec`, `applied_start_sec`, `anchor_shift_sec`, `has_alpha`, `cached`; (3) manter `allow_broll_overlap=False` por padrão (o `envelope.py` já suprime `V2` colidente automaticamente — sem precisar contorno manual); (4) atualizar docs para `v1.9.0` (`AGENTS.md <= 60` linhas) |
| EDITAR | `vf-motion/tests/test_motion_phase{1_templates_and_render,2_kdenlive_and_mcp}.py` | Testar: render real de `lower_third` e `quote_card` produzindo `.webm` com `probe_webm_has_alpha(out) is True` (prova real via `ffprobe` + `libvpx-vp9`); `quote_card` com citação longa de 200 caracteres sem `position: absolute` colidindo e sem cabeçalho `"FAA"` não solicitado; `text_behind` sem matte com rosto detectado no centro-topo posicionando o letreiro na banda inferior (`fallback_band == "bottom"`); `apply_motion_project` com 2 gráficos cujos `anchor_text` colidiriam garantindo `0` sobreposição entre eles (`item2.applied_start_sec >= item1.end_sec + 0.30`), `0` gráficos jogados em `V4`, e campos `planned_start_sec`/`applied_start_sec`/`anchor_shift_sec`/`has_alpha` presentes em `motion_apply_result.json` |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-audio/*`, `vf-shorts/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **Alfa real obrigatório em todo gráfico HTML:** `render_html_alpha_webm` só retorna sucesso se `probe_webm_has_alpha(output_webm)` for `True`.
* **Zero sobreposição de gráficos:** para todo par consecutivo de gráficos HTML em `manifests/motion.json`, `g[i].start_sec >= g[i-1].end_sec + 0.30` e `z_hint == 20` (`V4`/`z_hint=30` só existe quando `matte_ok=True`).
* **Rosto protegido no `text_behind`:** no fallback `sign_only`, o texto nunca é renderizado no centro vertical (`50%`) sobre o rosto detectado.

**Passos (ordem estrita):**

1. Ler todos os arquivos listados em `LER`.
2. Editar `pyproject.toml`, `__init__.py`, `renderer.py`, `templates.py`, `subject_matte.py`, `models.py`, `pipeline.py`, `AGENTS.md` e `README.md`.
3. Atualizar os 2 arquivos de teste de `vf-motion`.

**Edge Cases e Erros Previstos:**

* `quote_card` sem `author` e sem `kicker` -> renderiza apenas o texto da citação em bloco limpo, sem subtítulo/cabeçalho inventado.
* Vídeo de teste sintético sem rosto detectável no `text_behind` fallback -> posiciona na banda inferior (`bottom: 110px`, `fallback_band="bottom_default"`), nunca no meio da tela.
* `render_html_alpha_webm` em ambiente onde `libvpx-vp9` rejeitar flag -> falha fail-closed com `MotionRenderError("motion_webm_missing_alpha")` expondo a cauda do stderr do FFmpeg.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-motion && uv run ruff check src tests && uv run pytest -q && uv run vf-motion health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-motion health` com `"ok": true`.

## Fase 3: `vf-broll` v1.10 — Pasta de B-rolls Aprovados (Usa Todos + Completa Online), Filtro Anti-Violência/NSFW, Pré-Filtro de Duração, Dedup Cross-Query e Metadados de Busca [P0]

### TL;DR

Implementa a biblioteca de B-rolls aprovados (no default `"auto"`, usa todos os aprovados compatíveis primeiro e completa online só nos slots faltantes; com `"approved_only"`, usa estritamente os aprovados), adiciona filtro rígido de segurança anti-violência/crime/NSFW, filtra vídeos longos via metadados antes do download, elimina duplicação cross-query no batch, preserva `query`/`provider` para os guias do Kdenlive e grava log completo de warnings em arquivo.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-broll/src/vf_broll/{models,providers,pipeline,mcp_server,cli,__init__}.py`, `vf-broll/pyproject.toml` e `vf-broll/{AGENTS,README}.md` | Inspecionar busca online, ranking, catálogo, `apply_broll_project`, `broll_cleanup_unused` e `broll_health` |
| LER | `vf-broll/tests/test_broll_phase{1_providers_and_motion,2_kdenlive_e2e,3_mcp_cli_setup}.py` | Conferir asserções de busca, batch, apply e health |
| EDITAR | `vf-broll/pyproject.toml` e `vf-broll/src/vf_broll/__init__.py` | Atualizar versão para `"1.10.0"` |
| EDITAR | `vf-broll/src/vf_broll/providers.py` | (1) Adicionar `_UNSAFE_CONTENT_TERMS` (bloqueio case-insensitive/word-boundary sobre `title`, `tags`, `description`, `source_url`: `"shooting"`, `"gunman"`, `"murder"`, `"homicide"`, `"assassination"`, `"massacre"`, `"terrorist"`, `"dead body"`, `"corpse"`, `"gore"`, `"bloodshed"`, `"cctv crime"`, `"nsfw"`, `"porn"`, `"xxx"`, `"nude"`, `"naked"`, `"prostitution"`, `"red light district"`, `"strip club"`, `"execution"`, `"suicide"`) rejeitando qualquer candidato que casar antes do download; (2) na Wikimedia/Archive/provedores de vídeo, descartar candidatos cujo `duration_sec` nos metadados da API exceder `max_source_duration_sec` (`180.0 s`) **antes** de baixar o arquivo; (3) no Openverse/Wikimedia, quando houver múltiplas renditions/thumbnails, preferir a de maior largura `>= 1920px`; (4) integrar `vf_core.approved_media`: adicionar `source_mode: ApprovedSourceMode = "auto"` e `approved_dir: str | Path | None = None` em `search_broll` e `search_broll_batch` — em `"auto"`, listar todos os arquivos da pasta de aprovados (`provider="approved"`, `license="local_curated"`), ranqueá-los por match de nome de arquivo/subpasta contra a query (usando primeiro todos os aprovados disponíveis no lote antes de completar com busca online; se os aprovados já fornecerem candidatos únicos suficientes para todos os slots do batch, não fazer chamadas HTTP!); em `"approved_only"`, retornar exclusivamente mídia da pasta de aprovados (zero HTTP); em `"online_only"`, ignorar pasta de aprovados; (5) em `search_broll_batch`: fazer **dedup cross-query** (`used_ids: set[str]`) priorizando o próximo candidato relevante não usado em outro slot do lote; gravar `"queries": list[str]` (acumulando sem sobrescrever) + `"query": last_query` + `"provider"` em `broll_catalog.json`; quando `warnings` exceder `25`, gravar a lista completa em `<output_dir>/cache/broll_warnings.json` e retornar `"warnings_log_path"` |
| EDITAR | `vf-broll/src/vf_broll/models.py` e `vf-broll/src/vf_broll/pipeline.py` | (1) Em `BrollPlacement`, adicionar `query: str = ""` opcional; (2) em `apply_broll_project`, resolver `query` e `provider` do placement ou do `broll_catalog.json` e gravar `meta["query"]` e `meta["provider"]` em cada `AssetEntry` de `manifests/broll.json` (alimentando `B-roll [provider] "query"` no `.kdenlive`); (3) adicionar `allow_duplicates: bool = False` em `apply_broll_project` — quando `False`, emitir warning `"broll_duplicate_source"` e marcar no resultado `"duplicate_sources": list[str]`; (4) em `broll_cleanup_unused`, incluir `"retention_reason": "pool_originals_removed_processed_assets_kept"` |
| EDITAR | `vf-broll/src/vf_broll/{mcp_server,cli}.py`, `vf-broll/AGENTS.md` e `vf-broll/README.md` | Expor `source_mode` e `approved_dir` em `broll_search` / `broll_search_batch` e CLI; exibir `approved_media` (`dir`, `video_count`, `image_count`) no `broll_health`; atualizar docs para `v1.10.0` (`AGENTS.md <= 60` linhas) |
| EDITAR | `vf-broll/tests/test_broll_phase{1_providers_and_motion,2_kdenlive_e2e,3_mcp_cli_setup}.py` | Testar: filtro `_UNSAFE_CONTENT_TERMS` bloqueando candidato com título `"CCTV shooting footage"` antes de baixar; vídeo com `duration=400s` nos metadados da API descartado com `0` downloads HTTP; `search_broll_batch` com `3` arquivos na pasta de aprovados e `3` slots usando apenas os aprovados (`http_calls == 0`), e com `5` slots usando os `3` aprovados + completando `2` online; `source_mode="approved_only"` nunca disparando HTTP; dedup cross-query no batch + preservação de `"queries"` em `broll_catalog.json`; `apply_broll_project` gravando `meta["query"]` e `meta["provider"]` gerando guia `'B-roll [wikimedia] "typing keyboard"'` no `.kdenlive` |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-audio/*`, `vf-shorts/*`, `vf-motion/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **Política default de B-roll (`source_mode="auto"`):** usa todos os B-rolls da pasta de aprovados primeiro; só completa com provedores online se faltarem candidatos para cobrir os slots pedidos; se os aprovados bastarem, `0` requisições HTTP são feitas.
* **Filtro de segurança fail-closed:** qualquer candidato online casando `_UNSAFE_CONTENT_TERMS` é descartado antes do download.
* **Pré-filtro de duração:** vídeos com duração conhecida `> max_source_duration_sec` nunca são baixados.
* **Rastreabilidade por slot:** `manifests/broll.json` grava `meta["provider"]` e `meta["query"]` para cada B-roll aplicado.

**Passos (ordem estrita):**

1. Ler todos os arquivos listados em `LER`.
2. Editar `pyproject.toml`, `__init__.py`, `models.py`, `providers.py`, `pipeline.py`, `mcp_server.py`, `cli.py`, `AGENTS.md` e `README.md`.
3. Atualizar os 3 arquivos de teste de `vf-broll`.

**Edge Cases e Erros Previstos:**

* `source_mode="approved_only"` com pasta de aprovados vazia -> retorna `candidates=[]` com warning `"approved_broll_dir_empty"` sem disparar HTTP.
* Pasta de aprovados com apenas imagens e batch pedindo `kind="video"` em `source_mode="auto"` -> não mistura imagem em slot de vídeo; completa o slot de vídeo via provedores online.
* Mesmo candidato retornado em 2 queries de `search_broll_batch` com 2+ candidatos disponíveis -> a 2ª query promove o 2º candidato distinto para o topo.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-broll && uv run ruff check src tests && uv run pytest -q && uv run vf-broll health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-broll health` com `"ok": true`.

## Fase 4: `vf-audio` v1.10 — Pastas de SFX e Músicas Aprovados (Default Estrito se Existirem), Trim Automático de SFX Longos (`whoosh`) e Filtro de Vocais [P0]

### TL;DR

Implementa as pastas de SFX e músicas aprovados com o default estrito solicitado (se existirem arquivos na pasta de aprovados, usa SOMENTE aqueles sem buscar online), resgata `whoosh`/`pop`/`hit` online trimando arquivos de até `12 s` em torno do pico RMS (em vez de descartá-los), endurece o filtro de vocais na música e expõe `retention_reason` no cleanup.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-audio/src/vf_audio/{models,providers,pipeline,ducking,mcp_server,cli,__init__}.py`, `vf-audio/pyproject.toml` e `vf-audio/{AGENTS,README}.md` | Inspecionar `search_audio`, `SFX_MAX_SOURCE_DURATION_SEC`, preparo de SFX em `pipeline.py` e `audio_health` |
| LER | `vf-audio/tests/test_audio_phase{1_providers,3_kdenlive_e2e}.py` | Conferir asserções de SFX, música, `search_audio` e `apply_audio_project` |
| EDITAR | `vf-audio/pyproject.toml` e `vf-audio/src/vf_audio/__init__.py` | Atualizar versão para `"1.10.0"` |
| EDITAR | `vf-audio/src/vf_audio/providers.py` | (1) Integrar `vf_core.approved_media` em `search_audio` com `source_mode: ApprovedSourceMode = "auto"` e `approved_dir: str | Path | None = None`: no default `"auto"`, verificar `list_approved_media(kind, explicit_dir=approved_dir, search_from=output_dir)` — **se existir `>= 1` arquivo aprovado na pasta, retornar SOMENTE os aprovados** (ranqueados por match do nome/subpasta contra a `query`, `provider="approved"`, `license="local_curated"`, zero chamadas HTTP!); se a pasta estiver vazia e `source_mode == "auto"`, buscar online normalmente; `"approved_only"` retorna exclusivamente aprovados (vazio se pasta vazia); `"online_only"` ignora pasta de aprovados; (2) na busca online de SFX: manter preferência por arquivos `<= 3.5 s`, mas se nenhum candidato atingir `<= 3.5 s`, aceitar candidatos até `SFX_TRIM_FALLBACK_MAX_SEC = 12.0` (continuando a rejeitar `_SFX_REJECT_TERMS` como `"compilation"`, `"pack"`, `"loop"`, `"music"`, `"laser"`, `"scream"`, etc.) com flag `meta["needs_peak_trim"] = True` e warning `"sfx_long_candidate_will_trim_to_peak"`; (3) em `kind == "music"` com `allow_vocals=False`, rejeitar candidatos cujo título/tags/descrição contenha termos vocais (`"vocal"`, `"vocals"`, `"lyrics"`, `"singing"`, `"singer"`, `"choir"`, `"rap"`, `"hip hop vocal"`, `"feat."`, `"ft."`) |
| EDITAR | `vf-audio/src/vf_audio/pipeline.py` | No preparo de SFX em `apply_audio_project`: quando o arquivo fonte do SFX tiver duração `> max_duration_sec` (ex.: candidato de `6 s` baixado como fallback de `whoosh`), localizar o pico RMS via `analyze_sfx_envelope` e extrair a janela centrada no pico `[max(0.0, peak_sec - 0.35), min(source_dur, max(0.0, peak_sec - 0.35) + max_duration_sec)]` com `afade=t=in:d=0.02` and `afade=t=out:d=0.06`, recalculando o `peak_offset` pós-recorte para manter `align_peak` exato; em `audio_cleanup_unused`, adicionar `"retention_reason": "pool_originals_removed_processed_assets_kept"` |
| EDITAR | `vf-audio/src/vf_audio/{mcp_server,cli}.py`, `vf-audio/AGENTS.md` e `vf-audio/README.md` | Expor `source_mode` e `approved_dir` em `audio_search` / CLI; exibir `approved_media` (`sfx_dir`, `sfx_count`, `music_dir`, `music_count`) em `audio_health`; atualizar docs para `v1.10.0` (`AGENTS.md <= 60` linhas) |
| EDITAR | `vf-audio/tests/test_audio_phase{1_providers,3_kdenlive_e2e}.py` | Testar: `search_audio(kind="sfx")` em `source_mode="auto"` com `2` WAVs na pasta `approved/sfx` usando **apenas** os aprovados (`http_calls == 0`), e com pasta vazia recorrendo ao HTTP; `search_audio(kind="music")` em `source_mode="auto"` com `1` MP3 na pasta `approved/music` usando apenas o aprovado (`http_calls == 0`); `search_audio(kind="sfx")` online com candidato único de `6.0 s` (`whoosh`) aceitando com `needs_peak_trim=True` enquanto ainda rejeita `"laser compilation"`; `apply_audio_project` trimando um SFX real de `6.0 s` (com pulso em `3.0 s`) para `<= 1.5 s` centrado no pico mantendo `align_peak` exato; filtro de música rejeitando `"ambient vocals feat. singer"` quando `allow_vocals=False` |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-shorts/*`, `vf-motion/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **Regra default estrita para SFX e Música (`source_mode="auto"`):** pasta de aprovados não-vazia => usa **exclusivamente** os arquivos da pasta de aprovados (`0` HTTP). Pasta vazia => busca online normal.
* **Resgate de SFX curtos:** arquivo SFX de até `12.0 s` com título limpo é aceito como fallback quando nenhum `<= 3.5 s` existe e é recortado deterministicamente ao redor do pico RMS para `<= max_duration_sec` (`1.5 s`).
* **Compilações continuam bloqueadas:** `"pack"`, `"collection"`, `"compilation"`, `"loop"`, `"music"` continuam sempre rejeitados em SFX.

**Passos (ordem estrita):**

1. Ler todos os arquivos listados em `LER`.
2. Editar `pyproject.toml`, `__init__.py`, `providers.py`, `pipeline.py`, `mcp_server.py`, `cli.py`, `AGENTS.md` e `README.md`.
3. Atualizar os 2 arquivos de teste de `vf-audio`.

**Edge Cases e Erros Previstos:**

* Pasta `approved/sfx` contém `whoosh_clean.wav` e `click_soft.wav` e a busca pede `"whoosh"` -> `whoosh_clean.wav` é ranqueado em 1º lugar; se a busca pedir `"pop"` e não houver match no nome, ainda retorna os aprovados ordenados deterministicamente (sem escapar para online).
* SFX de `7.0 s` totalmente silencioso até `6.5 s` com pico em `6.5 s` com pico em `6.8 s` -> janela de recorte clampada em `[5.5, 7.0]` (`1.5 s`) sem exceder duração do arquivo.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-audio && uv run ruff check src tests && uv run pytest -q && uv run vf-audio health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-audio health` com `"ok": true`.

## Fase 5: `vf-shorts` v1.7 + `vf-captions` v1.10 — Fix Sincronia `V2` no `screen_speaker_split`, Tracking por Segmento, Reuso CTC Real em Shorts e Higienização de Legendas [P0]

### TL;DR

Corrige o bug grave detectado no `short_03.kdenlive` (`V2` em `screen_speaker_split` agora espelha exatamente todos os segmentos decupados da `V1`, eliminando dessincronia após cortes!), aplica crop/enquadramento individual por segmento (lidando com troca entre apresentador central e facecam de canto), corrige o reuso real de `aligned_words.json` nos Shorts (`reused > 0`) e higieniza junções/capitalização de momentos `smart` no `vf-captions`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-shorts/src/vf_shorts/{face_tracker,pipeline,__init__}.py`, `vf-shorts/pyproject.toml` e `vf-shorts/{AGENTS,README}.md` | Inspecionar construção de `V1`/`V2` em `screen_speaker_split`, aplicação de `segment_tracking` e fatiamento de `aligned_words.json` |
| LER | `vf-captions/src/vf_captions/{aligner,chunker,pipeline,__init__}.py`, `vf-captions/pyproject.toml` e `vf-captions/{AGENTS,README}.md` | Inspecionar leitura/matching de `aligned_words.json` nos Shorts e formação de chunks `smart` |
| LER | `vf-shorts/tests/test_shorts_phase{1_hooks_and_tracker,2_kdenlive_e2e}.py` e `vf-captions/tests/{test_captions_sync_fix,test_captions_styles_and_smart}.py` | Conferir asserções existentes antes de editar |
| EDITAR | `vf-shorts/pyproject.toml`, `vf-shorts/src/vf_shorts/__init__.py`, `vf-captions/pyproject.toml` e `vf-captions/src/vf_captions/__init__.py` | Atualizar versões para `vf-shorts "1.7.0"` e `vf-captions "1.10.0"` |
| EDITAR | `vf-shorts/src/vf_shorts/pipeline.py` e `vf-shorts/src/vf_shorts/face_tracker.py` | (1) Em `create_short_project` para `layout == "screen_speaker_split"`: construir a faixa inferior `V2` iterando sobre **cada segmento decupado** de `V1` (`source_in_frame..source_out_frame`, `timeline_in_frame..timeline_out_frame`) — nunca 1 único entry contínuo `first_in..first_in+total`! — garantindo 100% de sincronia A/V entre apresentador (`V1`, topo `0..960`) e tela (`V2`, base `960..1920`); (2) aplicar o `avfilter.crop` + `qtblend` **por segmento** usando o `cx/cy/bw/bh/in_corner` medido para aquele segmento específico (se um segmento falhar detecção, herda mediana dos detectados); (3) validar e corrigir o retângulo `qtblend` sobre `avfilter.crop` no `screen_speaker_split` (`V1` ocupando exatamente `0 0 1080 960` e `V2` ocupando `0 960 1080 960` sem corte lateral indevido do rosto, comprovado com frame real via `melt.exe`); (4) corrigir a exportação de `aligned_words.json` no envelope do Short: gravar as entradas alinhadas com `words` em segundos relativos ao Short (`0..duration_sec`) E no formato exato consumido por `vf_captions/aligner.py` (`work_dir` do `JobState` do Short apontando para `short_dir` onde `aligned_words.json` foi gravado) |
| EDITAR | `vf-captions/src/vf_captions/chunker.py`, `vf-captions/src/vf_captions/aligner.py` e `vf-captions/src/vf_captions/pipeline.py` | (1) Em `chunker.py` / `pipeline.py`: quando `caption_mode == "smart"` (ou início de momento isolado), higienizar texto de exibição: remover espaços duplicados, colar pontuação solta (`" ,"` -> `","`, `" ."` -> `"."`) e capitalizar a primeira letra do primeiro token de um momento isolado que começar em minúscula (ex.: `"e numa entrevista..."` -> `"E numa entrevista..."`), preservando siglas (`IA`, `AI`, `OpenAI`, `API`); (2) em `aligner.py`: inspecionar por que `reused` ficou `0` nos Shorts — suportar tanto `aligned_words.json` com timestamps em `start_sample/end_sample` (48 kHz do `vf-cut`) quanto em `edited_start_sec/edited_end_sec` (relativo ao Short fatiado), garantindo `reused >= 1` quando o Short contém sentenças do cache do `vf-cut` (sem importar `vf_cut`!) |
| EDITAR | `vf-shorts/{AGENTS,README}.md` e `vf-captions/{AGENTS,README}.md` | Atualizar docs para `vf-shorts 1.7.0` e `vf-captions 1.10.0` (`AGENTS.md <= 60` linhas) |
| EDITAR | `vf-shorts/tests/test_shorts_phase2_kdenlive_e2e.py` e `vf-captions/tests/{test_captions_sync_fix,test_captions_styles_and_smart}.py` | Testar: `create_short_project(..., layout="screen_speaker_split")` sobre `BaseTimeline` com **3 segmentos separados por cortes** gerando **3 entries em `V1` e 3 entries em `V2` com `in`/`out` de fonte idênticos** (validado no `melt.exe`); 2 segmentos com rostos em posições distintas (`cx=0.25` vs `cx=0.82`) recebendo crops diferentes por segmento; teste E2E completo `create_short_project` -> `generate_captions_project` comprovando `reused_cut_alignments >= 1` no Short; momento `smart` começando com `"e numa entrevista"` capitalizado para `"E numa entrevista"` sem alterar `"OpenAI"`; isolamento AST (`0` imports de `vf_cut` em `vf-captions`) mantido |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-broll/*`, `vf-audio/*`, `vf-motion/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **Paridade de cortes no `screen_speaker_split`:** quando `bottom_media_path` é vazio (usando a própria tela do vídeo-fonte), `len(V2.entries) == len(V1.entries)` e para cada índice `k`, `V2.entries[k].in == V1.entries[k].in` e `V2.entries[k].out == V1.entries[k].out`.
* **Reuso CTC real em Shorts:** quando o `work_dir` longo contém `aligned_words.json` com palavras presentes na janela do Short, `generate_captions_project(job_state_path=short_job_state)` reporta `reused_cut_alignments >= 1`.
* **Isolamento AST mantido:** `0` imports de `vf_cut` em `vf-captions/src/vf_captions/`.

**Passos (ordem estrita):**

1. Ler todos os arquivos listados em `LER`.
2. Editar `vf-shorts` (`pyproject.toml`, `__init__.py`, `face_tracker.py`, `pipeline.py`, `AGENTS.md`, `README.md`).
3. Editar `vf-captions` (`pyproject.toml`, `__init__.py`, `chunker.py`, `aligner.py`, `pipeline.py`, `AGENTS.md`, `README.md`).
4. Atualizar os arquivos de teste listados.

**Edge Cases e Erros Previstos:**

* `screen_speaker_split` com `bottom_media_path` explícito (arquivo de B-roll externo em vez do vídeo-fonte) -> `V2` continua usando o `bottom_media_path` cobrindo toda a duração do Short normalmente.
* Primeiro token de momento `smart` sendo `"iPhone"` ou `"n8n"` (camelCase/sigla) -> não altera capitalização interna nem destrói marca.

**Validação (PASS/FAIL):**

* **Comando:** `(cd vf-shorts && uv run ruff check src tests && uv run pytest -q && uv run vf-shorts health) && (cd vf-captions && uv run ruff check src tests && uv run pytest -q && uv run vf-captions health)`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` em `vf-shorts` e `vf-captions` e ambos os `health` com `"ok": true`.

## Fase 6: `vf-cut` — Correções Cirúrgicas dos 6 Defeitos do Relatório (`clip_id` Obrigatório, Range de `trim_end`, Inversão de Take Coerente, Glossário Limpo, `align_scope="all_kept"` e Escritas Windows) [P0]

### TL;DR

Fecha os 6 defeitos operacionais reportados no `vf-cut` durante o teste real mantendo `4.4.1` e 100% dos testes v1.1–v4.5: elimina `suggested_action: {"force": true}` órfão, rejeita `trim_end_before_word_index >= len(words)` fail-closed, alinha sugestões de drop à regra de inversão de take (nunca sugerindo dropar o take posterior mais completo), filtra stopwords do `post_glossary_candidates`, adiciona `align_scope="all_kept"` para popular `aligned_words.json` completo em 1 único carregamento CTC e blinda `.analysis_16k.raw.wav` + `setup_local.py` no Windows.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-cut/src/vf_cut/{planner_gates,planner_trims,planner,asr,mcp_server,media,setup_local}.py` | Inspecionar geradores de `suggested_action`, `_apply_clip_trims_ex`, `extract_post_transcript_glossary_candidates`, `align_clips_for_trims`, `.analysis_16k.raw.wav` e `_write_config` |
| LER | `vf-cut/tests/test_v45_cli_parity_health_and_gates.py` | Conferir testes existentes da v4.5 antes de editar |
| EDITAR | `vf-cut/src/vf_cut/planner_gates.py` e `vf-cut/src/vf_cut/planner_trims.py` | (1) Em `_validate_suggested_action` (`planner_gates.py`): exigir estritamente `1 <= trim_end_before_word_index < len(clip.words)` e `0 < trim_start_at_word_index < len(clip.words)` (rejeitar índice `>= len(clip.words)`, como `34` em `0..33`!); nunca retornar dict sem `clip_id` nem `drop_clip_ids` (se sobrar apenas `{"force": True}` sem alvo, retornar `None`); (2) em `_apply_clip_trims_ex` (`planner_trims.py`): levantar `PlannerError("trim_index_out_of_range")` se `trim_end_before_word_index >= len(clip.words)` ou `trim_start_at_word_index >= len(clip.words)` (nunca aceitar no-op silencioso!); (3) em `_containment_residuals` / `_clip_gate` (`planner_gates.py`): quando o take anterior for menor/parcial e o posterior for o take final mais completo, sugerir sempre dropar o anterior (nunca sugerir dropar o take posterior que violaria `take_order_inversion`), e resolver conflitos quando o mesmo par recebe `drop` e `trim` simultâneos |
| EDITAR | `vf-cut/src/vf_cut/asr.py` | Em `extract_post_transcript_glossary_candidates`: ampliar exclusão de stopwords/palavras comuns PT-BR (`"deles"`, `"delas"`, `"vão"`, `"pra"`, `"pro"`, `"quem"`, `"então"`, `"agora"`, `"isso"`, `"aqui"`, `"ali"`, `"como"`, `"onde"`, `"quando"`, `"porque"`, `"também"`, `"muito"`, `"tudo"`, `"nada"`, `"gente"`, `"coisa"`, `"coisas"`, `"fazer"`, `"pode"`, `"tem"`, `"ser"`, `"está"`, `"estão"`, `"tipo"`, `"cara"`, `"olha"`, `"vamos"`) para eliminar ruído na lista de candidatos |
| EDITAR | `vf-cut/src/vf_cut/planner.py` e `vf-cut/src/vf_cut/mcp_server.py` | (1) Adicionar `align_scope: Literal["trimmed", "all_kept"] = "trimmed"` em `build_cut_plan` (`planner.py`) e `cut_plan` (`mcp_server.py`): quando `align_scope == "all_kept"` e `dry_run == False`, alinhar todos os clipes mantidos com palavras em 1 único passe CTC (gravando tudo em `aligned_words.json` completo); (2) quando `dry_run == True`, popular `aligned_clip_ids` a partir das entradas já presentes no `aligned_words.json` em cache (em vez de reportar sempre `[]`) |
| EDITAR | `vf-cut/src/vf_cut/media.py` e `vf-cut/src/vf_cut/setup_local.py` | (1) Em `media.py:ensure_analysis_assets`, trocar `work / ".analysis_16k.raw.wav"` por `work / f".analysis_16k.{uuid4().hex}.raw.wav"` com remoção garantida em `finally`; (2) em `setup_local.py`, delegar `_write_config` para `vf_core.write_text_atomic` (UUID + retry `PermissionError` no Windows) e checar ambas as pastas globais (`~/.config/opencode` e `%APPDATA%\opencode`) via `vf_core.default_global_config_dirs` |
| EDITAR | `vf-cut/tests/test_v45_cli_parity_health_and_gates.py` | Testar: `_validate_suggested_action` rejeitando `{"force": True}` sem `clip_id` (retornando `None`) e rejeitando `trim_end_before_word_index == len(words)`; `_apply_clip_trims_ex` levantando `PlannerError` em `trim_end_before_word_index == len(words)`; `extract_post_transcript_glossary_candidates` filtrando `"deles"`, `"vão"`, `"pra"`, `"quem"`; `build_cut_plan(..., align_scope="all_kept")` alinhando clipes mantidos não-trimados e `dry_run=True` reportando `aligned_clip_ids` do cache |
| NÃO TOCAR | `vf-cut/src/vf_cut/{__init__,recut}.py`, `vf-cut/pyproject.toml`, `vf-cut/AGENTS.md`, `vf-cut/*.bat` | Fronteiras congeladas do `vf-cut` |

**Contratos e Invariantes:**

* **`vf-cut` compatibilidade estrita:** `vf_cut.__version__ == "4.4.1"`, `recut.py` continua isolado (zero import de `vf_core`), `AGENTS.md` e `*.bat` intactos, e 100% dos testes v1.1–v4.5 passando.
* **Sugestão sempre acionável ou `None`:** nenhum `ResidualRepetition.suggested_action` retornado pelo planner é `{"force": True}` sem `clip_id`/`drop_clip_ids`, e nenhum índice sugerido está fora de `[1, len(words) - 1]`.

**Passos (ordem estrita):**

1. Ler todos os arquivos listados em `LER`.
2. Editar `planner_gates.py`, `planner_trims.py`, `asr.py`, `planner.py`, `mcp_server.py`, `media.py` e `setup_local.py`.
3. Atualizar `vf-cut/tests/test_v45_cli_parity_health_and_gates.py`.

**Edge Cases e Erros Previstos:**

* `build_cut_plan(..., align_scope="trimmed")` (default) -> comportamento idêntico ao atual (nenhuma regressão nos testes existentes).
* `cut_plan(..., dry_run=True)` sem `aligned_words.json` em disco -> retorna `aligned_clip_ids=[]` sem erro nem carga de modelo CTC.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-cut && uv run ruff check src tests && uv run pytest -q && uv run vf-cut health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-cut health` com `"ok": true`.

## Fase 7: Consolidação `vf-studio` v2.11.0 — Docs de Mídia Aprovada, Receitas Atualizadas, Limpeza `PLAN-vf-studio-v2.10.0.md` e Validação Global [P1]

### TL;DR

Documenta a estrutura de mídia aprovada (`docs/MIDIA_APROVADA.md`), atualiza as receitas para usar `align_scope="all_kept"`, `shared_cache_dir`, pastas de aprovados, zero `allow_broll_overlap=True` manual e checagem de `editorial_checks`, remove `PLAN-vf-studio-v2.10.0.md`, sincroniza versões/wrappers para `v2.11.0` e executa a validação global nos 7 pacotes.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `recipes/{decupar,youtube,shorts,teste_completo}.md`, `README.md`, `instalar_vf_studio.bat`, `preparar_pasta_vf_studio.bat`, `vf-core/tests/test_studio_setup.py`, `vf-cut/tests/{test_v42_windows_ctc_and_editorial_fixes,test_v34_gate_guards_caches_and_bats}.py` | Conferir receitas, guardas contratuais e strings de versão |
| CRIAR | `docs/MIDIA_APROVADA.md` | Guia prático da estrutura `~/.vf-studio/approved/{sfx,music,broll}` (e overrides via `ChannelProfile`/`approved_dir`), explicando as regras default (`sfx`/`music`: só aprovados se existirem; `broll`: todos aprovados + completa online se necessário) e `source_mode` (`auto`, `approved_only`, `online_only`) |
| EDITAR | `recipes/{teste_completo,youtube,shorts}.md` | Atualizar para `v2.11.0`: (1) `vf-cut` usando `align_scope="all_kept"` no `cut_plan` final (populando `aligned_words.json` completo para `vf-captions` e `vf-shorts`); (2) `vf-broll` usando `shared_cache_dir` (default persistente), `source_mode="auto"` (aprovados + completar online se necessário) e preservando `query`/`provider` nos guias Kdenlive; (3) `vf-motion` exigindo `has_alpha == true` em todo WebM e proibindo `allow_broll_overlap=true` como contorno; (4) `vf-audio` usando `source_mode="auto"` (aprovados exclusivos se existirem na pasta, senão busca online com trim de pico para `whoosh`); (5) `vf-core validate-project --summary` verificando `ok == true`, `attributions_complete == true`, `editorial_checks.motion_alpha_ok == true` e `editorial_checks.v3_v4_graphic_overlaps == []` |
| EDITAR | `README.md`, `instalar_vf_studio.bat`, `preparar_pasta_vf_studio.bat`, `vf-core/{README.md,instalar_vf_core.bat,preparar_pasta_vf_core.bat}`, `vf-captions/{instalar_vf_captions.bat,preparar_pasta_vf_captions.bat}`, `vf-broll/{instalar_vf_broll.bat,preparar_pasta_vf_broll.bat}`, `vf-air/{instalar_vf_audio.bat,preparar_pasta_vf_audio.bat}`, `vf-shorts/{instalar_vf_shorts.bat,preparar_pasta_vf_shorts.bat}`, `vf-motion/{instalar_vf_motion.bat,preparar_pasta_vf_motion.bat}` | Sincronizar versões para `vf-studio v2.11.0` (`vf-core 1.9.0`, `vf-cut 4.4.1`, `vf-captions 1.10.0`, `vf-broll 1.10.0`, `vf-audio 1.10.0`, `vf-shorts 1.7.0`, `vf-motion 1.9.0`), referenciar `docs/MIDIA_APROVADA.md` no `README.md`, preservando 100% das guardas exigidas pelos testes do `vf-cut` |
| EDITAR | `vf-core/tests/test_studio_setup.py` | Validar existência de `docs/MIDIA_APROVADA.md`, presença de `align_scope`, `source_mode`, `editorial_checks` em `recipes/teste_completo.md` e ausência de `PLAN-vf-studio-v2.10.0.md` na raiz |
| REMOVER | `PLAN-vf-studio-v2.10.0.md` | Limpeza da raiz após confirmar ausência de referências em `*/tests/` |
| NÃO TOCAR | `vf-cut/*` | Protegido pelos testes contratuais do `vf-cut` |

**Contratos e Invariantes:**

* Todo `AGENTS.md` editado nos pacotes permanece `<= 60` linhas.
* Nenhuma receita em `recipes/*.md` menciona DaVinci Resolve, Premiere ou Recut, nem recomenda `allow_broll_overlap=true` como contorno.
* `instalar_vf_studio.bat` e `preparar_pasta_vf_studio.bat` preservam 100% das strings exigidas por `vf-cut/tests/test_v42_windows_ctc_and_editorial_fixes.py` e `test_v34_gate_guards_caches_and_bats.py`.

**Passos (ordem estrita):**

1. Ler todos os arquivos listados em `LER`.
2. Verificar via busca que nenhum teste referencia `PLAN-vf-studio-v2.10.0.md`; remover `PLAN-vf-studio-v2.10.0.md`.
3. Criar `docs/MIDIA_APROVADA.md` e editar `recipes/`, `README.md`, instaladores/wrappers `.bat` (fora `vf-cut`) e `vf-core/tests/test_studio_setup.py`.
4. Executar a validação global nos 7 pacotes + `tools/`.

**Edge Cases e Erros Previstos:**

* Teste de contrato em pacote irmão checando string antiga em `.bat` ou `recipes/teste_completo.md` -> rodar a suíte completa nos 7 pacotes ao final para confirmar `0` regressões.

**Validação (PASS/FAIL):**

* **Comando:**
```bash
(cd vf-core && uv run ruff check src tests ../tools/configure_apis.py ../tools/vf_studio_setup.py && uv run pytest -q && uv run vf-core health) && (cd vf-cut && uv run ruff check src tests && uv run pytest -q && uv run vf-cut health) && (cd vf-captions && uv run ruff check src tests && uv run pytest -q && uv run vf-captions health) && (cd vf-broll && uv run ruff check src tests && uv run pytest -q && uv run vf-broll health) && (cd vf-audio && uv run ruff check src tests && uv run pytest -q && uv run vf-audio health) && (cd vf-shorts && uv run ruff check src tests && uv run pytest -q && uv run vf-shorts health) && (cd vf-motion && uv run ruff check src tests && uv run pytest -q && uv run vf-motion health)

```


* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` nos 7 pacotes (`vf-core`, `vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`, `vf-shorts`, `vf-motion`) e todos os `health` retornando `"ok": true`.
