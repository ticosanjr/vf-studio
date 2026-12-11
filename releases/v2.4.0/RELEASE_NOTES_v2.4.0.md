# vf-studio v2.4.0 — Coverr/Unsplash, 10 movimentos, 12 templates, 9 `camera_fx`, BrandTheme e configuração trivial de APIs — 2026-12-11

Release de consolidação: implementa integralmente o
`PLAN-vf-studio-v2.4.md` (7 fases) sobre a v2.3.0, com foco em
qualidade visual, organização e facilidade de configuração:
provedores Coverr (vídeo + música) e Unsplash (fotos) com cache de
busca de 24 h, 10 movimentos `qtblend` no B-roll, 9 efeitos
`camera_fx` na `V1`, 6 novos templates HTML (total 12) com sistema
global de `BrandTheme` herdado por motion e captions, sessão
Playwright reutilizada, organização da raiz e da saída
(`dashboard.html` + `clean-cache`) e configuração de APIs em um
clique (`configurar_apis.bat`) — sem nenhum `.mp4` automático nos
fluxos normais.

## Fase 1 — `vf-core` 1.4.0 (fundação)

- `themes.py`: `BrandTheme` frozen com presets `default`,
  `bernardes_ai` e `canal_principal`; `load_brand_theme()` com
  precedência `theme_path` → `brand_theme.json` local →
  `themes/<name>.json` da raiz → builtin; `hex_to_ass_color()`
  para a ordem BGR do ASS.
- `env.py`: `mask_secret()`, `resolve_workspace_env_path()` e
  `upsert_env_key()` atômico preservando comentários e ordem.
- `workspace.py`: `SearchCache` JSON com TTL de 24 h (corrompido/
  expirado → miss silencioso), `build_project_dashboard_html()`
  (painel 100% offline com links relativos) e
  `clean_project_cache()` fail-closed sem manifestos.
- CLI: `themes`, `dashboard`, `clean-cache`.

## Fase 2 — Configuração trivial de APIs

- `configurar_apis.bat` + `tools/configure_apis.py`: catálogo das
  6 APIs (Pixabay, Coverr, Unsplash, Pexels, Freesound, Jamendo)
  com menu interativo e CLI (`--status`, `--set`, `--unset`,
  `--test`, `--open`, `--env-file`); chaves **nunca** impressas em
  texto claro (só máscaras), teste de autenticação injetável
  (`401/403 → chave_invalida`, `429 → rate_limit`, rede →
  `erro_rede`).
- `docs/APIS_E_CHAVES.md` (tabela, passo a passo, licenças para
  YouTube monetizado e exemplo de `.env`), `docs/THEMES.md`,
  perfis `themes/bernardes_ai.json`/`canal_principal.json`,
  `.env.example` com as 6 chaves documentadas e `.env` real fora
  do git.

## Fase 3 — `vf-broll` 1.5.0

- **Unsplash**: fotos com `Client-ID`, tracking
  `download_location` fail-soft (timeout 5 s) e atribuição
  (`license="Unsplash"`).
- **Coverr**: vídeos com filtro `allow_ai_generated=False` por
  padrão (warning `coverr_filtered_ai_videos`), tetos de
  40 MB/180 s mantidos.
- `SearchCache` 24 h nas buscas + `httpx.Client` reutilizado;
  hit só vale se os arquivos cacheados ainda existirem.
- **10 movimentos `qtblend`**: `tilt_up`, `tilt_down`,
  `diagonal_kb`, `slide_in_right`, `slide_in_bottom` além dos 5
  existentes — cobertura full-frame garantida e entrada suave de
  0,30 s nos slides.

## Fase 4 — `vf-audio` 1.5.0

- **Coverr Music** na cascata (`freesound → jamendo → coverr →
  openverse → wikimedia → archive → local`), só para música,
  filtrando vocais por título/tags/descrição com
  `allow_vocals=False`; 401/403 viram `coverr_auth_error` sem
  abortar a cascata e SFX+coverr retorna
  `coverr_supports_music_only`.
- `SearchCache` 24 h + cliente HTTP reutilizado; README corrigido
  para `MCP (6 tools)` incluindo `audio_cleanup_unused`.

## Fase 5 — `vf-motion` 1.4.0

- **12 templates HTML** offline: novos `line_chart`,
  `donut_chart`, `comparison_table`, `timeline_steps`,
  `quote_card` e `bullet_checklist`, com relógio determinístico,
  escape total de texto de usuário e `.portrait` 9:16;
  `list_templates()` como fonte única (MCP lista os 12).
- **BrandTheme nativo**: variáveis CSS `--vf-*` injetadas a partir
  do tema (`theme`/`theme_path` em `MotionPlacement`, render
  gráfico e CLI), com `accent_color` explícito tendo prioridade.
- **9 efeitos `camera_fx`**: `jump_punch_in` (corte seco 1,15×),
  `snap_zoom_in`/`snap_zoom_out` (rampas rápidas em fps do perfil)
  e `micro_drift` (1,04×, ±12 px, rotação ±0,3°) validados no melt;
  sugestões remapeadas (gancho → snap-in, pergunta/métrica →
  jump, virada → snap-out, fala longa → micro-drift).
- **`MotionBrowserSession`**: uma única instância de
  Chromium/Edge reutilizada entre os gráficos do apply (fechada
  sempre no `finally`), com `browser=None` retrocompatível.

## Fase 6 — `vf-captions` 1.5.0

- `theme`/`theme_path` opcionais em `captions_generate`/CLI:
  `apply_theme_to_preset()` troca a cor ativa para
  `hex_to_ass_color(theme.caption_active_hex)` (ex.: `#38BDF8` →
  `&H00F8BD38`) e coloca `caption_font` à frente dos fallbacks,
  em todos os estilos (inclusive rotação), preservando o restante
  das métricas. Sem tema, o `.ass` sai byte a byte idêntico.

## Fase 7 — Consolidação

- Receitas `/teste-completo`, `/youtube` e `/shorts` para o fluxo
  v2.4.0 (temas, novos movimentos/efeitos/templates,
  `vf-core dashboard` e `clean-cache`).
- Instaladores/bats em `vf-studio v2.4.0` mencionando
  `configurar_apis.bat`, `docs/APIS_E_CHAVES.md`, `docs/THEMES.md`
  e `themes/`, sem quebrar as guardas do `vf-cut`.
- Guardas estendidas em `vf-core/tests/test_studio_setup.py`
  (artefatos da raiz + termos da receita) e versões sincronizadas:
  `vf-core` 1.4.0, `vf-cut` 4.4.1, `vf-captions` 1.5.0,
  `vf-broll` 1.5.0, `vf-audio` 1.5.0, `vf-shorts` 1.3.0,
  `vf-motion` 1.4.0.
- Removido `PLAN-vf-studio-v2.3.md` (histórico).

## Validação

Gate global dos 7 pacotes verde (com melt real): ruff limpo em
todos (**incluindo `tools/configure_apis.py`**), `0 failed`
(vf-core 113+1 skipped, vf-cut 641, vf-captions 72+1 skipped,
vf-broll 59, vf-audio 49, vf-shorts 28, vf-motion 47) e todos os
`health` com `"ok": true` — incluindo `matte_ok ==
matte_health.ok` no `vf-motion` e o `--status` do
`configure_apis.py` offline.
