## TL;DR

* **Objetivo:** Evoluir o `vf-studio` para a `v2.4.0` com foco em qualidade visual, organização e facilidade de configuração: integrar **Coverr** (vídeo + música) e **Unsplash** (fotos) com cache HTTP 24 h e connection pooling; expandir para **10 movimentos `qtblend**` no `vf-broll` e **9 efeitos `camera_fx**` na `V1`; adicionar os **6 novos templates HTML** (`line_chart`, `donut_chart`, `comparison_table`, `timeline_steps`, `quote_card`, `bullet_checklist` — total 12) com **sistema global de `BrandTheme**` (`bernardes_ai`, `canal_principal`, `default`) herdado por `vf-motion` e `vf-captions` e sessão Playwright reutilizada; organizar a raiz do repositório e a saída de execução (`dashboard.html` + `clean-cache`); e tornar trivial configurar/testar APIs via `configurar_apis.bat`, `tools/configure_apis.py` e `docs/APIS_E_CHAVES.md`.
* **Plano:** 7 fases em ordem sequencial (`Fase 1` -> `Fase 7`).
* **Critério global de pronto:** `ruff check src tests` e `pytest -q` com exit code `0` e `0 failed` nos 7 pacotes (`vf-core`, `vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`, `vf-shorts`, `vf-motion`), todos os comandos `health` retornando `"ok": true`, `configurar_apis.bat` + `tools/configure_apis.py` validados offline e provas reais via `melt.exe` dos novos movimentos, templates com `has_alpha=True` e `dashboard.html`.

## Protocolo de Execução (OpenCode | DeepSeek V4.1 Flash 1017)

* Execute 1 fase por sessão limpa, respeitando estritamente a ordem numérica (`Fase 1` -> `Fase 7`).
* Leia SOMENTE os arquivos listados em `LER` e `EDITAR` da fase atual antes de editar.
* **Proibido:** tocar arquivos fora da lista; truncar código (`...`, `TODO`, `pass`, placeholders); silenciar exceções; desativar, pular ou enfraquecer testes/linters; adicionar dependências não listadas; implementar síntese procedural de áudio/SFX/música ou mídia fake em `src/`; mockar `ffmpeg`/`ffprobe`/`melt` nos testes de mídia (rede HTTP em testes unitários usa `httpx.MockTransport` ou `http_get_fn` injetado); gerar `.mp4` automaticamente fora das tools `*_render`; escrever a flag NVENC proibida com underscore sob `src/`; tocar no `opencode.json` global (`~/.config/opencode/` ou `%APPDATA%\opencode`); imprimir ou gravar chaves de API em logs/JSON de saída; tocar em `vf-cut/*` (exceto leitura de testes de guarda na Fase 7).
* **Qualidade obrigatória no escopo tocado:** funções curtas e coesas, *early returns*, DRY, tipagem estrita, remoção de código morto e imports não usados.
* **Circuit Breaker:** Execute a validação exata ao final da fase. Em falha, faça no máximo 2 tentativas de correção focada. Persistindo o erro, PARE imediatamente e retorne: arquivo, linha, causa provável e output bruto do erro.

## Fase 1: `vf-core` v1.4 — `BrandTheme`, Helpers `.env`, `SearchCache` 24 h e `workspace.py` (`dashboard.html` + `clean-cache`) [P0]

### TL;DR

Adiciona a fundação compartilhada da `v2.4.0` no `vf-core` sem novas dependências: temas de marca reutilizáveis (`themes.py`), leitura/escrita atômica e mascaramento de chaves no `.env` (`env.py`), cache JSON com TTL 24 h + painel `dashboard.html` + limpeza unificada `clean_project_cache()` (`workspace.py`) e subcomandos CLI correspondentes.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-core/src/vf_core/{env,cli,validator,__init__}.py` e `vf-core/pyproject.toml` | Inspecionar helpers existentes de `.env`, CLI e exports da v1.3 |
| CRIAR | `vf-core/src/vf_core/themes.py` | Modelo `BrandTheme`, presets built-in (`default`, `bernardes_ai`, `canal_principal`), `load_brand_theme()`, `list_brand_themes()` e `hex_to_ass_color()` |
| CRIAR | `vf-core/src/vf_core/workspace.py` | `SearchCache` (TTL 24 h atômico em `cache/search_cache.json`), `build_project_dashboard_html()` e `clean_project_cache()` |
| CRIAR | `vf-core/tests/test_core_phase6_themes_env_workspace.py` | Testes unitários cobrindo `BrandTheme`, `hex_to_ass_color`, `upsert_env_key`, `mask_secret`, `SearchCache` (hit/expiração/corrompido), `dashboard.html` e `clean_project_cache` |
| EDITAR | `vf-core/pyproject.toml` e `vf-core/src/vf_core/__init__.py` | Atualizar versão para `"1.4.0"` e reexportar `BrandTheme`, `load_brand_theme`, `list_brand_themes`, `hex_to_ass_color`, `upsert_env_key`, `mask_secret`, `resolve_workspace_env_path`, `SearchCache`, `build_project_dashboard_html`, `clean_project_cache` |
| EDITAR | `vf-core/src/vf_core/env.py` | Adicionar `mask_secret(value: str) -> str`, `resolve_workspace_env_path(search_from: Path \| None = None) -> Path` e `upsert_env_key(env_path: Path, key: str, value: str) -> Path` (gravação atômica preservando comentários e ordem das demais chaves) |
| EDITAR | `vf-core/src/vf_core/cli.py` | Adicionar subcomandos `themes`, `dashboard <output_dir> [--job-state PATH]` e `clean-cache <output_dir> [--dry-run]` |
| NÃO TOCAR | `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-audio/*`, `vf-shorts/*`, `vf-motion/*` | Pacotes irmãos tratados nas fases seguintes |

**Contratos e Invariantes:**

* **`vf-core/src/vf_core/themes.py`:**
* `BrandTheme(BaseModel)` com `ConfigDict(extra="forbid", frozen=True)`: `name: str`, `description: str = ""`, `accent_color: str` (`^#[0-9A-Fa-f]{6}$`), `secondary_color: str`, `bg_rgba: str = "rgba(15, 23, 42, 0.90)"`, `border_rgba: str = "rgba(148, 163, 184, 0.25)"`, `text_color: str = "#F8FAFC"`, `muted_color: str = "#94A3B8"`, `font_family: str = "Segoe UI, Arial, sans-serif"`, `caption_font: str = "Montserrat"`, `caption_active_hex: str = "#FACC15"`.
* Presets built-in: `"default"` (`#38BDF8` / `#FACC15`), `"bernardes_ai"` (`#38BDF8` / `#22D3EE`, técnico escuro) e `"canal_principal"` (`#F59E0B` / `#EC4899`, editorial vibrante).
* `load_brand_theme(name: str = "default", *, theme_path: str \| Path \| None = None, search_from: Path \| None = None) -> BrandTheme`: precedência `theme_path` explícito -> `<search_from>/brand_theme.json` -> `<repo_root>/themes/<name>.json` -> preset built-in; nome desconhecido levanta `ValueError("unknown_brand_theme")`.
* `hex_to_ass_color(hex_color: str) -> str`: converte `#RRGGBB` para `&H00BBGGRR` (ordem BGR nativa do ASS); formato inválido levanta `ValueError("invalid_hex_color")`.


* **`vf-core/src/vf_core/env.py`:**
* `mask_secret(value: str) -> str`: retorna `""` para vazio, `"****"` se `len <= 8`, ou `f"{v[:4]}...{v[-4:]}"`.
* `upsert_env_key(env_path: Path, key: str, value: str) -> Path`: valida `key` contra `_KEY_RE`, rejeita `\r`/`\n` em `value`, atualiza linha existente `KEY=...` ou anexa ao final, escreve via `.tmp` + `os.replace`, remove chave quando `value == ""` (gravando `KEY=`).


* **`vf-core/src/vf_core/workspace.py`:**
* `SearchCache(cache_dir: Path, *, ttl_sec: float = 86400.0, filename: str = "search_cache.json")`: `get(namespace, key) -> list[dict] \| None` e `set(namespace, key, items) -> None` com gravação atômica; JSON corrompido é ignorado retornando `None` (nunca derruba busca).
* `build_project_dashboard_html(output_dir: Path, *, job_state_path: Path \| None = None) -> Path`: gera `output_dir / "dashboard.html"` (100% offline, zero CDN, links relativos escapados) listando `.kdenlive` final, `CREDITS.md`, `qa_contact_sheet.png`, `review*.html`, `final_validation_report.json`, `motion_apply_result.json` e pasta de Shorts encontrados.
* `clean_project_cache(output_dir: Path, *, dry_run: bool = False) -> dict[str, Any]`: lê `manifests/*.json` e remove arquivos não referenciados dentro de `broll_pool/`, `audio_pool/` e `.tmp` soltos (preservando `*_catalog.json` e `search_cache.json`); se `manifests/` não existir, falha fail-closed com `FileNotFoundError("manifests_not_found")`.



**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Criar `vf-core/src/vf_core/themes.py` e `vf-core/src/vf_core/workspace.py`; editar `env.py`, `cli.py`, `__init__.py` e `pyproject.toml`.
3. Criar `vf-core/tests/test_core_phase6_themes_env_workspace.py` cobrindo fluxo principal e todos os edge cases.

**Edge Cases e Erros Previstos:**

* `hex_to_ass_color("#112233")` -> `"&H00332211"`; `"#ZZZZZZ"` -> `ValueError("invalid_hex_color")`.
* `upsert_env_key` com valor contendo `\n` -> `ValueError("invalid_env_value")`.
* `SearchCache` com entrada expirada (`now - saved_at > ttl_sec`) -> retorna `None`.
* `clean_project_cache` em pasta sem `manifests/` -> `FileNotFoundError("manifests_not_found")` (nunca apaga arquivos sem manifesto).

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-core && uv run ruff check src tests && uv run pytest -q && uv run vf-core health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-core health` com `"ok": true`.

## Fase 2: Configuração Trivial de APIs + Organização de Docs/Temas (`configurar_apis.bat`, `tools/configure_apis.py`, `docs/`, `themes/`) [P0]

### TL;DR

Cria o assistente interativo + CLI de APIs (`configurar_apis.bat` + `tools/configure_apis.py`) que exibe instruções, links diretos para obter cada chave, salva no `.env` e testa a autenticação sem vazar segredos; cria `docs/APIS_E_CHAVES.md`, `docs/THEMES.md`, perfis JSON em `themes/`, atualiza `.env.example` e protege `.env` no `.gitignore`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `.env.example`, `.gitignore`, `tools/vf_studio_setup.py` | Conferir padrão de scripts em `tools/` e estrutura atual da raiz |
| CRIAR | `tools/configure_apis.py` | Catálogo das 6 APIs (nome, env var, uso, licença, limite free, URL direta, passos, endpoint de teste), menu interativo + modo CLI (`--status`, `--set KEY=VAL`, `--unset KEY`, `--test [PROVIDER]`, `--open PROVIDER`, `--env-file PATH`) |
| CRIAR | `configurar_apis.bat` | Launcher Windows (`chcp 65001`, `PYTHONUTF8=1`, `PYTHONIOENCODING=utf-8`) chamando `uv run --project "%ROOT%\vf-core" python "%ROOT%\tools\configure_apis.py" %*` |
| CRIAR | `docs/APIS_E_CHAVES.md` | Guia prático em PT-BR com tabela, links clicáveis, passo a passo de 3 linhas por API, limites gratuitos, regras de licença/crédito no YouTube monetizado e exemplo pronto de `.env` |
| CRIAR | `docs/THEMES.md`, `themes/bernardes_ai.json` e `themes/canal_principal.json` | Documentação de `BrandTheme` + dois perfis JSON prontos para uso e customização |
| CRIAR | `vf-core/tests/test_configure_apis.py` | Testar `--status`, `--set`/`--unset` preservando comentários, mascaramento de segredos, `--test` com `http_get_fn` injetado (200/401/429/timeout), existência de `configurar_apis.bat`, `docs/APIS_E_CHAVES.md`, `themes/*.json` e regra `.env` no `.gitignore` |
| EDITAR | `.env.example` | Documentar todas as 6 chaves (`PIXABAY_API_KEY`, `COVERR_API_KEY`, `UNSPLASH_ACCESS_KEY`, `PEXELS_API_KEY`, `FREESOUND_API_KEY`, `JAMENDO_CLIENT_ID`) com URL e função comentada acima de cada chave |
| EDITAR | `.gitignore` | Adicionar `.env` e `!.env.example` para impedir commit acidental de chaves reais |
| NÃO TOCAR | `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-audio/*`, `vf-shorts/*`, `vf-motion/*` | Pacotes de mídia intocados nesta fase |

**Contratos e Invariantes:**

* **6 APIs suportadas em `tools/configure_apis.py` (`API_SPECS`):**
1. `pixabay` (`PIXABAY_API_KEY`) — fotos + vídeos, 100 req/min grátis, URL `[https://pixabay.com/api/docs/](https://pixabay.com/api/docs/)`.
2. `coverr` (`COVERR_API_KEY`) — vídeos + música, 50 req/h grátis, URL `[https://coverr.co/developers](https://coverr.co/developers)`.
3. `unsplash` (`UNSPLASH_ACCESS_KEY`) — fotos, 50 req/h Demo (1.000/h Prod), URL `[https://unsplash.com/developers](https://unsplash.com/developers)`.
4. `pexels` (`PEXELS_API_KEY`) — fotos + vídeos (nota explícita: emissão de novas chaves pode estar pausada; útil se já possuir chave), URL `[https://www.pexels.com/api/](https://www.pexels.com/api/)`.
5. `freesound` (`FREESOUND_API_KEY`) — SFX + música CC0/CC-BY, URL `[https://freesound.org/apiv2/apply/](https://freesound.org/apiv2/apply/)`.
6. `jamendo` (`JAMENDO_CLIENT_ID`) — música instrumental, URL `[https://devportal.jamendo.com/](https://devportal.jamendo.com/)`.


* **Segurança obrigatória:** `tools/configure_apis.py` usa apenas stdlib (`urllib.request`, `webbrowser`, `argparse`, `json`) + `vf_core.env` (`upsert_env_key`, `mask_secret`, `_parse_env_file`); **nunca** imprime o valor completo de nenhuma chave em `stdout`/`stderr` (sempre `mask_secret(val)`).
* **`test_provider_key(provider_id, key, *, http_get_fn=None, timeout_sec=10.0) -> dict[str, Any]`:** retorna `{"ok": bool, "provider": str, "status_code": int, "message": str}`, mapeando `401/403` -> `"chave_invalida"`, `429` -> `"rate_limit"`, erro de rede/timeout -> `"erro_rede"`.
* **Menu interativo (`interactive_menu`):** lista `[1..6]` com status `[OK xxxx...yyyy]` ou `[VAZIA]`, `[T] Testar configuradas`, `[G] Abrir guia docs/APIS_E_CHAVES.md`, `[0] Sair`; ao escolher `[1..6]`, mostra detalhes + URL, pergunta se deseja abrir o link no navegador (`s/N`), lê a chave, grava via `upsert_env_key` no `.env` da raiz e oferece testar na hora.

**Passos (ordem estrita):**

1. Ler `.env.example`, `.gitignore` e `tools/vf_studio_setup.py`.
2. Criar `tools/configure_apis.py`, `configurar_apis.bat`, `docs/APIS_E_CHAVES.md`, `docs/THEMES.md`, `themes/bernardes_ai.json` e `themes/canal_principal.json`; editar `.env.example` e `.gitignore`.
3. Criar `vf-core/tests/test_configure_apis.py` e validar com `ruff` e `pytest`.

**Edge Cases e Erros Previstos:**

* Usuário cola chave com aspas externas (`"abc123"`) ou espaços nas pontas -> normaliza removendo espaços e aspas externas antes de salvar.
* Usuário aperta Enter vazio ao configurar uma chave -> mantém valor atual sem apagar acidentalmente (só remove via `--unset` ou digitando `LIMPAR`).
* Chave inválida no `--test` (HTTP 401/403) -> exit code `1` no CLI e mensagem clara sem stacktrace nem vazamento do token.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-core && uv run ruff check src tests ../tools/configure_apis.py && uv run pytest -q && uv run python ../tools/configure_apis.py --status`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` no `pytest` e `--status` exibindo a tabela das 6 APIs sem expor segredos.

## Fase 3: `vf-broll` v1.5 — Provedores `Unsplash` + `Coverr`, `SearchCache` 24 h, Keep-Alive e 10 Movimentos `qtblend` [P0]

### TL;DR

Integra **Unsplash** (fotos com tracking `download_location` e atribuição correta) e **Coverr** (vídeos com filtro `allow_ai_generated=False`) no `vf-broll`, ativa `SearchCache` 24 h + `httpx.Client` compartilhado na cascata, e expande `motion.py` para os **10 movimentos `qtblend**` (`tilt_up`, `tilt_down`, `diagonal_kb`, `slide_in_right`, `slide_in_bottom` além dos 5 existentes).

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-broll/src/vf_broll/{models,motion,providers,pipeline,mcp_server,cli}.py`, `vf-broll/AGENTS.md` e `vf-broll/README.md` | Inspecionar provedores, movimentos e docs atuais da v1.4 |
| LER | `vf-broll/tests/test_broll_phase{1_providers_and_motion,2_kdenlive_e2e,3_mcp_cli_setup}.py` | Conferir asserções de provedores, movimentos e contagem de tools |
| EDITAR | `vf-broll/pyproject.toml` e `vf-broll/src/vf_broll/__init__.py` | Atualizar versão para `"1.5.0"` |
| EDITAR | `vf-broll/src/vf_broll/models.py` | Ampliar `MotionPreset` para os 10 valores: `zoom_in`, `zoom_out`, `pan_left`, `pan_right`, `tilt_up`, `tilt_down`, `diagonal_kb`, `slide_in_right`, `slide_in_bottom`, `static` |
| EDITAR | `vf-broll/src/vf_broll/motion.py` | Implementar geração determinística de keyframes `qtblend` para os 5 novos movimentos (`tilt_up`, `tilt_down`, `diagonal_kb`, `slide_in_right`, `slide_in_bottom`) mantendo cobertura full-frame sem bordas vazias nos movimentos de pan/tilt/zoom e entrada suave de `0.30 s` com opacidade `0.0 -> 1.0` nos `slide_in_*` |
| EDITAR | `vf-broll/src/vf_broll/providers.py` | (1) Integrar `unsplash` (`UNSPLASH_ACCESS_KEY`, `kind="image"`, ping fail-soft em `links.download_location` no download, `license="Unsplash"`, `attribution_required=True`); (2) integrar `coverr` (`COVERR_API_KEY`, `kind="video"`, filtro `allow_ai_generated: bool = False`, `license="Coverr"`, `attribution_required=True`); (3) atualizar ordem da cascata (`image`: `pexels`, `pixabay`, `unsplash`, `openverse`, `wikimedia`, `local`; `video`: `pexels`, `pixabay`, `coverr`, `wikimedia`, `archive`, `nasa`, `local`) e `providers_status()`; (4) usar `SearchCache(output_dir / "cache", ttl_sec=86400.0)` + `httpx.Client` reutilizado por chamada de busca |
| EDITAR | `vf-broll/src/vf_broll/{pipeline,mcp_server,cli}.py` | Expor `allow_ai_generated: bool = False` e `use_cache: bool = True` em `broll_search` / CLI; garantir que `slide_in_*` funcione tanto em imagens quanto em vídeos B-roll |
| EDITAR | `vf-broll/AGENTS.md`, `vf-broll/README.md`, `vf-broll/instalar_vf_broll.bat` e `vf-broll/preparar_pasta_vf_broll.bat` | Atualizar versão para `1.5.0`, documentar `UNSPLASH_ACCESS_KEY`/`COVERR_API_KEY`, os 10 movimentos e corrigir cabeçalho do README para `MCP (6 tools)` (mantendo `AGENTS.md <= 60` linhas) |
| EDITAR | `vf-broll/tests/test_broll_phase{1_providers_and_motion,2_kdenlive_e2e,3_mcp_cli_setup}.py` | Testar: busca `unsplash` (com chamada a `download_location`) e `coverr` (bloqueando `is_ai=True` por padrão e aceitando com `allow_ai_generated=True`) via `httpx.MockTransport`; hit de `SearchCache` sem 2ª chamada HTTP; todos os 10 movimentos em `motion.py` + prova real no `melt.exe` para `diagonal_kb` e `slide_in_right` |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-audio/*`, `vf-shorts/*`, `vf-motion/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **10 movimentos (`vf-broll/motion.py`):**
* `tilt_up` (`1.12x`): `y: 0 -> -dy`, `x: -dx // 2`; `tilt_down` (`1.12x`): `y: -dy -> 0`, `x: -dx // 2`.
* `diagonal_kb`: `t0` em `1.04x` `(0, 0)` -> `t1` em `min(zoom_factor + 0.04, 1.18)` `(-dx, -dy)`.
* `slide_in_right`: `frame 0` em `(canvas_width, 0, canvas_width, canvas_height, opacity=0.0)` -> `frame_enter = min(max(1, int(round(0.30 * fps))), end_offset)` em `(0, 0, canvas_width, canvas_height, opacity=1.0)` -> mantém até `end_offset`.
* `slide_in_bottom`: `frame 0` em `(0, canvas_height, canvas_width, canvas_height, opacity=0.0)` -> `frame_enter` em `(0, 0, canvas_width, canvas_height, opacity=1.0)` -> mantém até `end_offset`.


* **Unsplash (`providers.py`):** header `Authorization: Client-ID {key}` + `Accept-Version: v1`; `creator` preenchido de `user.name`, `source_url` de `links.html`; `download_location` acionado com timeout curto (`5 s`) ao baixar a foto (falha no ping gera warning, nunca quebra download).
* **Coverr (`providers.py`):** header `Authorization: Bearer {key}`; descarta itens com `is_ai == True` (ou `ai_generated == True`) quando `allow_ai_generated=False`; respeita teto `40 MB / 180 s`.

**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Editar `pyproject.toml`, `__init__.py`, `models.py`, `motion.py`, `providers.py`, `pipeline.py`, `mcp_server.py`, `cli.py`, `AGENTS.md`, `README.md` e wrappers `.bat`.
3. Atualizar os 3 arquivos de teste de `vf-broll`.

**Edge Cases e Erros Previstos:**

* `UNSPLASH_ACCESS_KEY` ausente -> `unsplash` marcado `configured: False` em `providers_status()` e pulado sem erro.
* `COVERR_API_KEY` retornando apenas vídeos `is_ai=True` com `allow_ai_generated=False` -> registra warning `"coverr_filtered_ai_videos"` e cai para o próximo provedor da cascata.
* `SearchCache` apontando para arquivo local apagado do `broll_pool/` -> invalida entrada do cache automaticamente e refaz busca/download.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-broll && uv run ruff check src tests && uv run pytest -q && uv run vf-broll health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-broll health` com `"ok": true` listando `unsplash` e `coverr` em `providers`.

## Fase 4: `vf-audio` v1.5 — Provedor `Coverr Music`, `SearchCache` 24 h e Reuso de `httpx.Client` [P1]

### TL;DR

Integra **Coverr Music** (`COVERR_API_KEY`, música instrumental filtrada por `allow_vocals=False`) na cascata de música do `vf-audio`, ativa `SearchCache` 24 h em `cache/search_cache.json` + reutilização de `httpx.Client` e corrige `vf-audio/README.md` (`MCP (6 tools)`).

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-audio/src/vf_audio/{providers,mcp_server,cli}.py`, `vf-audio/AGENTS.md` e `vf-audio/README.md` | Inspecionar cascata de áudio e docs atuais da v1.4 |
| LER | `vf-audio/tests/test_audio_phase{1_providers,4_mcp_cli_setup}.py` | Conferir mocks HTTP e contratos de docs/setup |
| EDITAR | `vf-audio/pyproject.toml` e `vf-audio/src/vf_audio/__init__.py` | Atualizar versão para `"1.5.0"` |
| EDITAR | `vf-audio/src/vf_audio/providers.py` | (1) Integrar `coverr` (`COVERR_API_KEY`) para `kind="music"` (filtrando vocais quando `allow_vocals=False`, `license="Coverr"`, `attribution_required=True`); (2) atualizar `providers_status()` e cascata de música (`freesound`, `jamendo`, `coverr`, `openverse`, `wikimedia`, `local`); (3) ativar `SearchCache(output_dir / "cache", ttl_sec=86400.0)` e reutilizar `httpx.Client` na chamada de busca |
| EDITAR | `vf-audio/src/vf_audio/{mcp_server,cli}.py` | Expor `use_cache: bool = True` em `audio_search` / CLI |
| EDITAR | `vf-audio/AGENTS.md`, `vf-audio/README.md`, `vf-audio/instalar_vf_audio.bat` e `vf-audio/preparar_pasta_vf_audio.bat` | Atualizar versão para `1.5.0`, documentar `COVERR_API_KEY` e corrigir `README.md` para `MCP (6 tools)` incluindo `audio_cleanup_unused` (mantendo `AGENTS.md <= 60` linhas) |
| EDITAR | `vf-audio/tests/test_audio_phase{1_providers,4_mcp_cli_setup}.py` | Testar: busca `coverr` para música (rejeitando faixa vocal quando `allow_vocals=False`) via `httpx.MockTransport`; hit de `SearchCache` sem 2ª chamada HTTP; `providers_status()` listando `coverr` |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-audio/*`, `vf-shorts/*`, `vf-motion/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **Coverr Music (`vf-audio/providers.py`):** usado apenas quando `kind == "music"` e `COVERR_API_KEY` presente (nunca para `sfx`), respeitando `allow_vocals=False` sobre título/tags/descrição (`_VOCAL_TERMS`) e baixando exclusivamente para `output_dir / "audio_pool"`.
* **Validação de cache:** entrada em `SearchCache` cujo `local_path` não existe mais em disco é descartada automaticamente.

**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Editar `pyproject.toml`, `__init__.py`, `providers.py`, `mcp_server.py`, `cli.py`, `AGENTS.md`, `README.md` e wrappers `.bat`.
3. Atualizar os 2 arquivos de teste de `vf-audio`.

**Edge Cases e Erros Previstos:**

* `COVERR_API_KEY` inválida (401/403) -> adiciona warning `"coverr_auth_error"` e continua cascata para `openverse`/`wikimedia` sem abortar.
* `audio_search(kind="sfx", providers=["coverr"])` -> retorna `candidates=[]` e warning `"coverr_supports_music_only"`.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-audio && uv run ruff check src tests && uv run pytest -q && uv run vf-audio health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-audio health` com `"ok": true` listando `coverr` em `providers`.

## Fase 5: `vf-motion` v1.4 — 6 Novos Templates HTML, `BrandTheme`, 9 Efeitos `camera_fx` e Reuso de Browser Playwright [P0]

### TL;DR

Expande `vf-motion/templates.py` de 6 para **12 templates HTML offline** (`line_chart`, `donut_chart`, `comparison_table`, `timeline_steps`, `quote_card`, `bullet_checklist`) com suporte nativo a `BrandTheme` e layout `.portrait` (`9:16`), expande `camera_fx.py` para **9 efeitos `V1**` (incluindo `jump_punch_in`, `snap_zoom_in`, `snap_zoom_out`, `micro_drift` com `±0.3°`) e reutiliza uma única instância de browser Playwright durante `apply_motion_project`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-motion/src/vf_motion/{models,templates,camera_fx,renderer,pipeline,mcp_server,cli}.py`, `vf-motion/AGENTS.md` e `vf-motion/README.md` | Inspecionar templates, `camera_fx`, renderer e contratos atuais da v1.3 |
| LER | `vf-motion/tests/test_motion_phase{1_templates_and_render,2_kdenlive_and_mcp}.py` | Conferir asserções de templates, `camera_fx` e MCP |
| EDITAR | `vf-motion/pyproject.toml` e `vf-motion/src/vf_motion/__init__.py` | Atualizar versão para `"1.4.0"` |
| EDITAR | `vf-motion/src/vf_motion/models.py` | (1) Ampliar `TemplateKind` com os 6 novos nomes (`line_chart`, `donut_chart`, `comparison_table`, `timeline_steps`, `quote_card`, `bullet_checklist`); (2) ampliar `CameraFxKind` com `jump_punch_in`, `snap_zoom_in`, `snap_zoom_out`, `micro_drift`; (3) adicionar `theme: str = "default"` e `theme_path: str = ""` em `MotionPlacement` |
| EDITAR | `vf-motion/src/vf_motion/templates.py` | (1) Injetar variáveis CSS de `BrandTheme` (`--vf-accent`, `--vf-accent-2`, `--vf-bg`, `--vf-border`, `--vf-text`, `--vf-muted`, `--vf-font`) em `render_template_html(..., theme="default", theme_path="")`, mantendo `accent_color` explícito em `params` com prioridade sobre o tema; (2) implementar os 6 novos templates (`_line_chart`, `_donut_chart`, `_comparison_table`, `_timeline_steps`, `_quote_card`, `_bullet_checklist`) com relógio determinístico `window.__vfSetTime(t)`, escape HTML/SVG via `_esc()`, e regras `.portrait` empilhando colunas em `9:16`; (3) atualizar `list_templates()` para listar os 12 templates com seus `params` obrigatórios |
| EDITAR | `vf-motion/src/vf_motion/camera_fx.py` | Implementar `jump_punch_in` (corte seco constante `1.15x`, 2 keyframes sem rampa), `snap_zoom_in` (rampa rápida `0.20 s` ida e volta para `1.14x`), `snap_zoom_out` (`1.18x -> 1.00x` em `0.25 s`) e `micro_drift` (`1.04x`, 5–7 keyframes com `±12 px` e `rotation` entre `-0.3` e `+0.3` graus); atualizar `suggest_camera_fx()` para aproveitar os novos efeitos (perguntas/números -> `jump_punch_in`, ganchos -> `snap_zoom_in`, fala longa `> 20 s` -> `micro_drift`, abertura de bloco -> `snap_zoom_out`) |
| EDITAR | `vf-motion/src/vf_motion/renderer.py` | Extrair `MotionBrowserSession` (context manager que abre 1 Chromium/Edge uma vez e reaproveita `browser.new_page()` para múltiplos gráficos, fechando sempre em `finally`), aceitando `browser=None` opcional em `render_html_alpha_webm` (100% retrocompatível) |
| EDITAR | `vf-motion/src/vf_motion/{pipeline,mcp_server,cli}.py` | Passar `theme`/`theme_path` em `motion_render_graphic`, `motion_apply` e CLI; abrir `MotionBrowserSession` uma única vez quando `apply_motion_project` tiver `>= 2` itens HTML para renderizar |
| EDITAR | `vf-motion/AGENTS.md`, `vf-motion/README.md`, `vf-motion/instalar_vf_motion.bat` e `vf-motion/preparar_pasta_vf_motion.bat` | Atualizar versão para `1.4.0`, documentar os 12 templates, `theme`/`theme_path` e os 9 efeitos `camera_fx` (mantendo `AGENTS.md <= 60` linhas) |
| EDITAR | `vf-motion/tests/test_motion_phase{1_templates_and_render,2_kdenlive_and_mcp}.py` | Testar: geração HTML e `list_templates()` com 12 templates; escape XSS nos 6 novos templates; modo `.portrait` (`1080x1920`); aplicação de `theme="bernardes_ai"` e `theme_path`; render real de pelo menos 2 novos templates (`line_chart`, `comparison_table`) com `probe_webm_has_alpha == True`; `MotionBrowserSession` compartilhada renderizando 2 gráficos com apenas 1 launch; novos efeitos `jump_punch_in`, `snap_zoom_in`, `snap_zoom_out`, `micro_drift` (incluindo `rotation` não-zero) validados no `melt.exe` |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-captions/*`, `vf-broll/*`, `vf-audio/*`, `vf-shorts/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **Schemas de `params` dos 6 novos templates (`vf-motion/templates.py`):**
* `line_chart`: `title`, `kicker=""`, `unit=""`, `points=[{"label": str, "value": float}, ...]` (`>= 2` pontos).
* `donut_chart`: `title`, `center_value=""`, `center_label=""`, `slices=[{"label": str, "value": float, "color": str?}, ...]` (`>= 2` fatias).
* `comparison_table`: `title`, `left_header`, `right_header`, `winner="right"` (`"left" \| "right" \| "none"`), `rows=[{"criterion": str, "left": str, "right": str}, ...]`.
* `timeline_steps`: `heading`, `steps=[{"title": str, "subtitle": str?}, ...]` (`2..5` passos).
* `quote_card`: `quote`, `author`, `role=""`.
* `bullet_checklist`: `title`, `position="right"` (`"right" \| "left"`), `items=[str, ...]`.


* **Segurança HTML/SVG:** zero concatenação crua de texto de usuário em HTML/JS; todo campo textual passa por `_esc()` ou `json.dumps(..., ensure_ascii=False)` seguro.
* **`micro_drift` (`camera_fx.py`):** amplitude de rotação estritamente em `[-0.3, +0.3]` e escala `1.04x` garantindo zero borda preta durante toda a oscilação.

**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Editar `pyproject.toml`, `__init__.py`, `models.py`, `templates.py`, `camera_fx.py`, `renderer.py`, `pipeline.py`, `mcp_server.py`, `cli.py`, `AGENTS.md`, `README.md` e wrappers `.bat`.
3. Atualizar os 2 arquivos de teste de `vf-motion`.

**Edge Cases e Erros Previstos:**

* `line_chart` com `points=[]` ou `< 2` itens -> `ValueError("line_chart_requires_two_points")`.
* `donut_chart` com soma de valores `<= 0` -> `ValueError("donut_chart_positive_values_required")`.
* `comparison_table` com `winner` inválido -> fallback para `"none"` sem erro.
* Erro ao renderizar 1º gráfico dentro de `MotionBrowserSession` -> browser é fechado em `finally` sem processo Chromium órfão.

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-motion && uv run ruff check src tests && uv run pytest -q && uv run vf-motion health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-motion health` com `"ok": true`.

## Fase 6: `vf-captions` v1.5 — Suporte Opcional a `BrandTheme` nas Legendas [P1]

### TL;DR

Permite passar `theme` ou `theme_path` em `captions_generate` / CLI para herdar automaticamente a cor ativa (`hex_to_ass_color`) e a fonte preferencial do `BrandTheme` sobre qualquer preset de legenda, mantendo comportamento 100% inalterado quando `theme=""`.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `vf-captions/src/vf_captions/{presets,pipeline,mcp_server,cli}.py`, `vf-captions/AGENTS.md` e `vf-captions/README.md` | Inspecionar resolução de presets e assinatura de `generate_captions_project` |
| LER | `vf-captions/tests/test_captions_styles_and_smart.py` | Conferir `_STYLE_CONTRACT` e testes de presets |
| EDITAR | `vf-captions/pyproject.toml` e `vf-captions/src/vf_captions/__init__.py` | Atualizar versão para `"1.5.0"` |
| EDITAR | `vf-captions/src/vf_captions/presets.py` | Adicionar `apply_theme_to_preset(preset: CaptionStylePreset, theme: BrandTheme) -> CaptionStylePreset` substituindo `active_ass_color` via `hex_to_ass_color(theme.caption_active_hex)` e colocando `theme.caption_font` na frente de `font_fallbacks` (preservando demais métricas do preset) |
| EDITAR | `vf-captions/src/vf_captions/{pipeline,mcp_server,cli}.py` | Expor parâmetros opcionais `theme: str = ""` e `theme_path: str = ""` em `generate_captions_project()`, `captions_generate` e CLI; aplicar `apply_theme_to_preset` somente quando `theme` ou `theme_path` for informado |
| EDITAR | `vf-captions/AGENTS.md`, `vf-captions/README.md`, `vf-captions/instalar_vf_captions.bat` e `vf-captions/preparar_pasta_vf_captions.bat` | Atualizar versão para `1.5.0` e documentar `theme`/`theme_path` (mantendo `AGENTS.md <= 60` linhas) |
| EDITAR | `vf-captions/tests/test_captions_styles_and_smart.py` | Testar: `theme=""` preserva `_STYLE_CONTRACT` byte-a-byte; `theme="bernardes_ai"` e `theme_path` customizado convertem `#RRGGBB` para `&H00BBGGRR` no `.ass` gerado; `theme` desconhecido retorna `ok=False` / `ValueError("unknown_brand_theme")` |
| NÃO TOCAR | `vf-core/*`, `vf-cut/*`, `vf-broll/*`, `vf-audio/*`, `vf-shorts/*`, `vf-motion/*` | Pacotes irmãos congelados |

**Contratos e Invariantes:**

* **Zero regressão no modo padrão:** quando `theme == ""` e `theme_path == ""`, nenhum campo de `CaptionStylePreset` é modificado.
* **Ordem BGR no ASS:** `theme.caption_active_hex = "#38BDF8"` gera exatamente `&H00F8BD38` no `.ass`.
* **Isolamento AST mantido:** `0` imports de `vf_cut` em `vf-captions/src/vf_captions/`.

**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Editar `pyproject.toml`, `__init__.py`, `presets.py`, `pipeline.py`, `mcp_server.py`, `cli.py`, `AGENTS.md`, `README.md` e wrappers `.bat`.
3. Atualizar `vf-captions/tests/test_captions_styles_and_smart.py`.

**Edge Cases e Erros Previstos:**

* `theme_path` apontando para JSON inválido -> `ValueError` mapeado pelo `tool_guard` em `ok=False`.
* `style_rotation` combinado com `theme="canal_principal"` -> todos os estilos da rotação herdam `active_ass_color` do tema mantendo suas demais diferenças visuais (borda, pill, caixa, fonte).

**Validação (PASS/FAIL):**

* **Comando:** `cd vf-captions && uv run ruff check src tests && uv run pytest -q && uv run vf-captions health`
* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` e `vf-captions health` com `"ok": true`.

## Fase 7: Consolidação `vf-studio` v2.4.0 — Receitas, Instaladores, Organização da Raiz, Limpeza `PLAN-vf-studio-v2.3.md` e Validação Global [P1]

### TL;DR

Atualiza receitas (`teste_completo.md`, `youtube.md`, `shorts.md`) para usar `BrandTheme`, os 12 templates, os 10 movimentos/9 `camera_fx`, `vf-core dashboard` e `vf-core clean-cache`, integra a chamada informativa de `configurar_apis.bat` nos instaladores sem quebrar guardas de `vf-cut`, atualiza `README.md` + `vf-core/tests/test_studio_setup.py`, remove `PLAN-vf-studio-v2.3.md` e executa a validação global nos 7 pacotes.

**Arquivos:**

| Ação | Caminho | Motivo / Delta |
| --- | --- | --- |
| LER | `recipes/{teste_completo,youtube,shorts}.md`, `instalar_vf_studio.bat`, `preparar_pasta_vf_studio.bat`, `README.md` | Conferir instruções atuais e guardas dos `.bat` |
| LER | `vf-core/tests/test_studio_setup.py` e `vf-cut/tests/test_v42_windows_ctc_and_editorial_fixes.py` | Conferir todas as asserções contratuais antes de editar |
| EDITAR | `recipes/{teste_completo,youtube,shorts}.md` | Atualizar fluxo para `v2.4.0`: suporte opcional a `theme="bernardes_ai"`/`"canal_principal"`, uso dos novos movimentos (`diagonal_kb`, `tilt_up`, `slide_in_right`) e `camera_fx` (`jump_punch_in`, `snap_zoom_in`, `micro_drift`), novos templates (`line_chart`, `comparison_table`, `timeline_steps`, `bullet_checklist`), `uv run --project <raiz>/vf-core vf-core dashboard <saida> --job-state <job_state>` e `uv run --project <raiz>/vf-core vf-core clean-cache <saida>` |
| EDITAR | `instalar_vf_studio.bat`, `preparar_pasta_vf_studio.bat` e `README.md` | Atualizar cabeçalhos/versão para `vf-studio v2.4.0`; mencionar `configurar_apis.bat`, `docs/APIS_E_CHAVES.md`, `docs/THEMES.md` e `themes/` na mensagem final dos `.bat` e no `README.md`, preservando `chcp 65001`, `PYTHONUTF8=1`, `PYTHONIOENCODING=utf-8` e `taskkill` dos 6 `*-mcp.exe` |
| EDITAR | `vf-core/{instalar_vf_core,preparar_pasta_vf_core}.bat` e `vf-core/README.md` | Sincronizar versão para `1.4.0` e documentar `themes`, `dashboard` e `clean-cache` |
| EDITAR | `vf-core/tests/test_studio_setup.py` | Validar existência de `configurar_apis.bat`, `tools/configure_apis.py`, `docs/APIS_E_CHAVES.md`, `docs/THEMES.md`, `themes/bernardes_ai.json`, `themes/canal_principal.json`, `.env` no `.gitignore`, e referências em `recipes/teste_completo.md` a `dashboard`, `clean-cache`, `diagonal_kb`, `micro_drift` e `line_chart` |
| REMOVER | `PLAN-vf-studio-v2.3.md` | Limpeza da raiz após confirmar que nenhum teste em `*/tests/` referencia o arquivo |
| NÃO TOCAR | `vf-cut/*` | Protegido pelos testes contratuais do `vf-cut` |

**Contratos e Invariantes:**

* Todo `AGENTS.md` alterado nos pacotes `vf-captions`, `vf-broll`, `vf-audio`, `vf-shorts`, `vf-motion` permanece `<= 60` linhas.
* `instalar_vf_studio.bat` e `preparar_pasta_vf_studio.bat` continuam 100% não-interativos quando chamados com argumentos e preservam todas as strings exigidas por `vf-cut/tests/test_v42_windows_ctc_and_editorial_fixes.py` e `test_v34_gate_guards_caches_and_bats.py`.

**Passos (ordem estrita):**

1. Ler os arquivos listados em `LER`.
2. Verificar via busca se algum arquivo em `*/tests/` referencia `PLAN-vf-studio-v2.3.md`; remover o arquivo se não houver referência.
3. Editar `recipes/{teste_completo,youtube,shorts}.md`, `instalar_vf_studio.bat`, `preparar_pasta_vf_studio.bat`, `README.md`, `vf-core/README.md` e wrappers `.bat` de `vf-core`.
4. Atualizar `vf-core/tests/test_studio_setup.py`.
5. Executar a validação global nos 7 pacotes + `tools/configure_apis.py`.

**Edge Cases e Erros Previstos:**

* Teste em `vf-cut` ou pacote irmão checando string específica em `instalar_vf_studio.bat` ou `README.md` -> rodar `pytest` completo nos 7 pacotes ao final para comprovar `0` regressões.

**Validação (PASS/FAIL):**

* **Comando:**
```bash
(cd vf-core && uv run ruff check src tests ../tools/configure_apis.py && uv run pytest -q && uv run vf-core health) && (cd vf-cut && uv run ruff check src tests && uv run pytest -q && uv run vf-cut health) && (cd vf-captions && uv run ruff check src tests && uv run pytest -q && uv run vf-captions health) && (cd vf-broll && uv run ruff check src tests && uv run pytest -q && uv run vf-broll health) && (cd vf-audio && uv run ruff check src tests && uv run pytest -q && uv run vf-audio health) && (cd vf-shorts && uv run ruff check src tests && uv run pytest -q && uv run vf-shorts health) && (cd vf-motion && uv run ruff check src tests && uv run pytest -q && uv run vf-motion health)

```


* **PASS:** Exit code `0`, `All checks passed!` no `ruff`, `0 failed` nos 7 pacotes (`vf-core`, `vf-cut`, `vf-captions`, `vf-broll`, `vf-audio`, `vf-shorts`, `vf-motion`) e todos os `health` retornando `"ok": true`. 
