This file is a merged representation of a subset of the codebase, containing specifically included files and files not matching ignore patterns, combined into a single document by Repomix.
The content has been processed where content has been compressed (code blocks are separated by ⋮---- delimiter).

# File Summary

## Purpose
This file contains a packed representation of a subset of the repository's contents that is considered the most important context.
It is designed to be easily consumable by AI systems for analysis, code review,
or other automated processes.

## File Format
The content is organized as follows:
1. This summary section
2. Repository information
3. Directory structure
4. Repository files (if enabled)
5. Multiple file entries, each consisting of:
  a. A header with the file path (## File: path/to/file)
  b. The full contents of the file in a code block

## Usage Guidelines
- This file should be treated as read-only. Any changes should be made to the
  original repository files, not this packed version.
- When processing this file, use the file path to distinguish
  between different files in the repository.
- Be aware that this file may contain sensitive information. Handle it with
  the same level of security as you would the original repository.
- Pay special attention to the Repository Description. These contain important context and guidelines specific to this project.

## Notes
- Some files may have been excluded based on .gitignore rules and Repomix's configuration
- Binary files are not included in this packed representation. Please refer to the Repository Structure section for a complete list of file paths, including binary files
- Only files matching these patterns are included: vf-captions/src/**/*.py, vf-broll/src/**/*.py, vf-audio/src/**/*.py, vf-shorts/src/**/*.py, vf-motion/src/**/*.py, recipes/*.md, channels/*.json, themes/*.json, docs/*.md, vf-captions/AGENTS.md, vf-broll/AGENTS.md, vf-audio/AGENTS.md, vf-shorts/AGENTS.md, vf-motion/AGENTS.md
- Files matching these patterns are excluded: **/tests/**, releases/**, TesteRapido/**, .venv/**
- Files matching patterns in .gitignore are excluded
- Files matching default ignore patterns are excluded
- Content has been compressed - code blocks are separated by ⋮---- delimiter
- Files are sorted by Git change count (files with more changes are at the bottom)

# User Provided Header
# vf-studio — repomix src media (codigo-fonte completo, sem testes)

# Directory Structure
````
channels/
  aula_limpa.json
  bernardes_ai.json
  canal_principal.json
  dark_channel.json
  news_rapido.json
  paula_full.json
  paula_simples.json
  tech_demo.json
docs/
  APIS_E_CHAVES.md
  CHANNELS.md
  MIDIA_APROVADA.md
  THEMES.md
recipes/
  aula_limpa.md
  dark_channel.md
  decupar.md
  news_rapido.md
  paula_full.md
  paula_simples.md
  short_dark.md
  short_demo.md
  short_split_broll.md
  short_viral.md
  shorts.md
  tech_demo.md
  teste_completo.md
  youtube.md
themes/
  bernardes_ai.json
  canal_principal.json
vf-audio/
  src/
    vf_audio/
      __init__.py
      cli.py
      cues.py
      dialogue.py
      ducking.py
      mcp_server.py
      models.py
      pipeline.py
      providers.py
      setup_local.py
  AGENTS.md
vf-broll/
  src/
    vf_broll/
      __init__.py
      cli.py
      mcp_server.py
      models.py
      motion.py
      pipeline.py
      providers.py
      setup_local.py
      slot_selector.py
  AGENTS.md
vf-captions/
  src/
    vf_captions/
      __init__.py
      aligner.py
      ass_writer.py
      chunker.py
      cli.py
      mcp_server.py
      models.py
      pipeline.py
      presets.py
      setup_local.py
      smart_selector.py
  AGENTS.md
vf-motion/
  src/
    vf_motion/
      __init__.py
      camera_fx.py
      cli.py
      mcp_server.py
      models.py
      pipeline.py
      renderer.py
      setup_local.py
      subject_matte.py
      templates.py
  AGENTS.md
vf-shorts/
  src/
    vf_shorts/
      __init__.py
      cli.py
      face_tracker.py
      hook_selector.py
      mcp_server.py
      models.py
      pipeline.py
      setup_local.py
  AGENTS.md
````

# Files

## File: docs/THEMES.md
````markdown
# Temas de marca (`BrandTheme`)

Os temas são a identidade visual compartilhada do VF Studio,
consumida pelo `vf-motion` (templates HTML) e pelo `vf-captions`
(cor ativa e fonte das legendas). O modelo vive em
`vf_core.themes.BrandTheme` e é imutável (`frozen=True`).

## Presets built-in

| Tema | Acento principal | Cor ativa da legenda | Uso |
| --- | --- | --- | --- |
| `default` | `#38BDF8` | `#FACC15` | Padrão neutro do VF Studio |
| `bernardes_ai` | `#38BDF8` | `#22D3EE` | Técnico escuro (Bernardes AI) |
| `canal_principal` | `#F59E0B` | `#EC4899` | Editorial vibrante do canal |

Listar via CLI/tool: `vf-core themes`.

## Campos do `BrandTheme`

| Campo | Default | Significado |
| --- | --- | --- |
| `name` | — | Identificador do tema |
| `description` | `""` | Texto livre |
| `accent_color` | — (`#RRGGBB`) | Cor principal (gráficos, destaques) |
| `secondary_color` | — (`#RRGGBB`) | Segunda cor de apoio (séries, fatias) |
| `bg_rgba` | `rgba(15, 23, 42, 0.90)` | Fundo translúcido dos cards |
| `border_rgba` | `rgba(148, 163, 184, 0.25)` | Borda translúcida |
| `text_color` | `#F8FAFC` | Texto principal |
| `muted_color` | `#94A3B8` | Texto secundário/kickers |
| `font_family` | `Segoe UI, Arial, sans-serif` | Fonte dos templates HTML |
| `caption_font` | `Montserrat` | Fonte preferencial das legendas |
| `caption_active_hex` | `#FACC15` (`#RRGGBB`) | Cor da palavra ativa na legenda |

## Como um tema é resolvido

`load_brand_theme(name, theme_path=None, search_from=None)` aplica
esta precedência:

1. `theme_path` explícito (arquivo JSON);
2. `<search_from>/brand_theme.json` (tema local do projeto);
3. `<raiz do repositório>/themes/<name>.json`;
4. preset built-in com esse nome.

Nome desconhecido levanta `ValueError("unknown_brand_theme")`;
JSON inválido levanta `ValueError("invalid_brand_theme: …")`.

## Perfis prontos

- `themes/bernardes_ai.json` — perfil `bernardes_ai` completo.
- `themes/canal_principal.json` — perfil `canal_principal` completo.

Copie um deles para a pasta do projeto como `brand_theme.json` para
torná-lo o tema local, ou passe o caminho direto
(`theme_path=".../meu-tema.json"`).

## Uso nas ferramentas

- **Motion**: `motion_apply`/`motion_render_graphic` aceitam
  `theme`/`theme_path`; as variáveis CSS `--vf-accent`,
  `--vf-accent-2`, `--vf-bg`, `--vf-border`, `--vf-text`,
  `--vf-muted` e `--vf-font` são injetadas nos templates. Um
  `accent_color` explícito em `params` tem prioridade sobre o tema.
- **Captions**: `captions_generate` aceita `theme`/`theme_path`;
  a cor ativa vira `hex_to_ass_color(theme.caption_active_hex)`
  (ordem BGR do ASS, ex.: `#38BDF8` → `&H00F8BD38`) e
  `theme.caption_font` lidera a lista de fontes do preset, só
  quando um tema é informado (sem tema, comportamento inalterado).

## Exemplo de tema customizado

```json
{
  "name": "meu_canal",
  "description": "Tema do meu canal",
  "accent_color": "#F59E0B",
  "secondary_color": "#EC4899",
  "caption_active_hex": "#FACC15"
}
```

Campos omitidos usam os defaults do modelo.
````

## File: themes/bernardes_ai.json
````json
{
  "name": "bernardes_ai",
  "description": "Técnico escuro (Bernardes AI)",
  "accent_color": "#38BDF8",
  "secondary_color": "#FACC15",
  "bg_rgba": "rgba(15, 23, 42, 0.90)",
  "border_rgba": "rgba(148, 163, 184, 0.25)",
  "text_color": "#F8FAFC",
  "muted_color": "#94A3B8",
  "font_family": "Segoe UI, Arial, sans-serif",
  "caption_font": "Montserrat",
  "caption_active_hex": "#22D3EE"
}
````

## File: themes/canal_principal.json
````json
{
  "name": "canal_principal",
  "description": "Editorial vibrante do canal principal",
  "accent_color": "#F59E0B",
  "secondary_color": "#38BDF8",
  "bg_rgba": "rgba(15, 23, 42, 0.90)",
  "border_rgba": "rgba(148, 163, 184, 0.25)",
  "text_color": "#F8FAFC",
  "muted_color": "#94A3B8",
  "font_family": "Segoe UI, Arial, sans-serif",
  "caption_font": "Montserrat",
  "caption_active_hex": "#EC4899"
}
````

## File: docs/APIS_E_CHAVES.md
````markdown
# APIs e chaves — VF Studio

Guia prático para configurar as chaves gratuitas dos provedores de
mídia. O jeito mais rápido é rodar o assistente:

```bat
configurar_apis.bat
```

Ele mostra as 6 APIs com status mascarado (`[OK abcd...wxyz]` ou
`[VAZIA]`), abre a página de cada API se você quiser, salva a chave
em **`~/.vf-studio/.env`** (persistente entre atualizações e novas
pastas de versão do `vf-studio`; espelha no `.env` local do workspace
se ele já existir) e pode testar a autenticação na hora — **nunca**
imprime o valor completo de nenhuma chave. Pela linha de comando:

```bash
uv run --project <raiz>/vf-core python tools/configure_apis.py --status
uv run --project <raiz>/vf-core python tools/configure_apis.py --set PIXABAY_API_KEY=sua-chave
uv run --project <raiz>/vf-core python tools/configure_apis.py --test pixabay
uv run --project <raiz>/vf-core python tools/configure_apis.py --unset PIXABAY_API_KEY
```

Sem nenhuma chave configurada, tudo continua funcionando com os
provedores keyless (Openverse, Wikimedia, Archive, NASA) e pastas
locais curadas.

## Onde as chaves ficam (`~/.vf-studio/.env`)

- `configurar_apis.bat` (sem `--env-file`) **grava em
  `~/.vf-studio/.env`** e lê workspace + esse arquivo; as chaves
  sobrevivem a novas pastas/versões do bundle.
- Precedência de leitura: variável já definida no ambiente >
  `.env` local do workspace/projeto > `~/.vf-studio/.env` (o local
  vence; chaves ausentes são preenchidas do persistente).
- Com `--env-file <caminho>` explícito, o assistente usa
  **estritamente** esse arquivo (isolado, para testes/scripts),
  sem ler nem gravar o persistente.
- Nunca commite valores reais; o `.env` real está no `.gitignore`.

## Tabela das 6 APIs

| API | Variável | Uso | Licença | Limite grátis | Onde obter |
| --- | --- | --- | --- | --- | --- |
| Pixabay | `PIXABAY_API_KEY` | Fotos + vídeos | Pixabay Content License (sem atribuição) | 100 req/min | https://pixabay.com/api/docs/ |
| Coverr | `COVERR_API_KEY` | Vídeos + música | Coverr (atribuição recomendada) | 50 req/h | https://coverr.co/developers |
| Unsplash | `UNSPLASH_ACCESS_KEY` | Fotos | Unsplash (atribuir ao fotógrafo) | 50 req/h Demo (1.000/h Prod) | https://unsplash.com/developers |
| Pexels | `PEXELS_API_KEY` | Fotos + vídeos | Pexels License (sem atribuição) | 200 req/h | https://www.pexels.com/api/ |
| Freesound | `FREESOUND_API_KEY` | SFX + música | CC0/CC-BY conforme a faixa | Tier gratuito com chave | https://freesound.org/apiv2/apply/ |
| Jamendo | `JAMENDO_CLIENT_ID` | Música instrumental | Jamendo (atribuição quando CC-BY) | Tier gratuito com client_id | https://devportal.jamendo.com/ |

## Passo a passo por API

### Pixabay (`PIXABAY_API_KEY`)

1. Crie a conta em https://pixabay.com
2. Abra https://pixabay.com/api/docs/ e copie sua chave de API
3. Cole no assistente ou no `.env` como `PIXABAY_API_KEY=...`

### Coverr (`COVERR_API_KEY`)

1. Crie a conta em https://coverr.co
2. Abra https://coverr.co/developers e gere sua chave
3. Cole no assistente ou no `.env` como `COVERR_API_KEY=...`

No `vf-broll`, vídeos do Coverr com `is_ai=True` são descartados por
padrão (`allow_ai_generated=False`); na música do `vf-audio`, faixas
vocais são filtradas com `allow_vocals=False` (padrão).

### Unsplash (`UNSPLASH_ACCESS_KEY`)

1. Crie um app em https://unsplash.com/developers
2. Copie a **Access Key** na seção *Keys* do app
3. Cole no assistente ou no `.env` como `UNSPLASH_ACCESS_KEY=...`

O cadastro usa apenas o tier Demo (50 req/h); o download dispara o
tracking oficial `download_location` do Unsplash.

### Pexels (`PEXELS_API_KEY`)

1. A emissão de novas chaves pode estar pausada — se você já possui
   uma chave, ela continua valendo
2. Copie a chave gerada no painel em https://www.pexels.com/api/
3. Cole no assistente ou no `.env` como `PEXELS_API_KEY=...`

### Freesound (`FREESOUND_API_KEY`)

1. Crie a conta em https://freesound.org
2. Solicite a chave da API v2 em https://freesound.org/apiv2/apply/
3. Cole no assistente ou no `.env` como `FREESOUND_API_KEY=...`

Confira a licença de cada som na página de origem: CC0 não exige
crédito; CC-BY exige atribuição (o `CREDITS.md` do
`vf-core validate-project` monta a tabela para você).

### Jamendo (`JAMENDO_CLIENT_ID`)

1. Crie a conta em https://devportal.jamendo.com
2. Registre um aplicativo e copie o **Client Id**
3. Cole no assistente ou no `.env` como `JAMENDO_CLIENT_ID=...`

## Licenças e crédito no YouTube monetizado

- **CC0 / Public Domain / PDM**: uso livre, sem atribuição obrigatória.
- **CC-BY (e BY-SA)**: atribuição obrigatória — por isso as buscas só
  as aceitam com `allow_attribution=True`, e o `CREDITS.md` gerado na
  validação final lista criador, licença/versão e fonte de cada asset.
  Cole essa tabela na descrição do vídeo.
- **NC/ND**: rejeitadas automaticamente pelos provedores.
- **Unsplash**: atribuir ao fotógrafo (`user.name` + link da foto) é a
  prática recomendada pela licença; o bot do `vf-broll` já preenche
  criador e fonte no catálogo.
- **Coverr**: vídeos/músicas podem pedir atribuição conforme a página
  do item; o catálogo guarda criador e URL de origem para o crédito.
- Em caso de dúvida sobre um item específico, siga a licença da
  **página de origem** do asset (guardada em `source_url`).

## Exemplo pronto de `.env`

Copie `.env.example` para `.env` na raiz do workspace (ou rode o
`configurar_apis.bat`, que grava no persistente
`~/.vf-studio/.env`) e preencha só o que tiver:

```ini
# Pixabay — fotos e vídeos (100 req/min grátis)
PIXABAY_API_KEY=

# Coverr — vídeos e música (50 req/h grátis)
COVERR_API_KEY=

# Unsplash — fotos (50 req/h Demo)
UNSPLASH_ACCESS_KEY=

# Pexels — fotos e vídeos (se já possuir chave)
PEXELS_API_KEY=

# Freesound — SFX e música CC0/CC-BY
FREESOUND_API_KEY=

# Jamendo — música instrumental (client_id)
JAMENDO_CLIENT_ID=
```

O `.env` real está no `.gitignore` — nunca commite valores reais.
````

## File: vf-broll/src/vf_broll/motion.py
````python
"""Deterministic Ken Burns keyframes for the MLT qtblend filter."""
⋮----
"""Return qtblend ``rect`` keyframes covering the whole canvas."""
⋮----
scaled_width = int(round(canvas_width * zoom_factor))
scaled_height = int(round(canvas_height * zoom_factor))
dx = scaled_width - canvas_width
dy = scaled_height - canvas_height
end_offset = max(1, duration_frames - 1)
center_x = -dx // 2
center_y = -dy // 2
⋮----
tilt_scale = max(float(zoom_factor), 1.12)
tilt_w = int(round(canvas_width * tilt_scale))
tilt_h = int(round(canvas_height * tilt_scale))
tilt_dx = tilt_w - canvas_width
tilt_dy = tilt_h - canvas_height
tilt_x = -tilt_dx // 2
⋮----
start_scale = 1.04
end_scale = min(float(zoom_factor) + 0.04, 1.18)
start_w = int(round(canvas_width * start_scale))
start_h = int(round(canvas_height * start_scale))
end_w = int(round(canvas_width * end_scale))
end_h = int(round(canvas_height * end_scale))
⋮----
safe_fps = max(1, int(fps))
frame_enter = min(
⋮----
start = keyframe(
⋮----
entered = keyframe(
frames = [start, entered]
````

## File: channels/aula_limpa.json
````json
{
  "name": "aula_limpa",
  "description": "Aula Limpa — aulas diretas só com voz, sem distração visual",
  "theme": "bernardes_ai",
  "caption_preset": "editorial_gold",
  "caption_size": "media",
  "caption_position": "bottom",
  "caption_mode": "smart",
  "voice_polish": "broadcast",
  "ducking_mode": "tight_adaptive",
  "music_min_duration_sec": 60.0,
  "broll_min_duration_sec": 2.5,
  "broll_max_duration_sec": 5.5,
  "speaker_x_hint": null,
  "local_music_dir": "",
  "local_sfx_dir": "",
  "local_broll_dir": "",
  "default_glossary": [
    "IA",
    "OpenAI",
    "Anthropic",
    "Claude",
    "ChatGPT",
    "Gemini",
    "DeepSeek",
    "n8n",
    "MCP",
    "GitHub",
    "API",
    "LLM"
  ],
  "smart_captions_per_min": 1.5,
  "smart_captions_window_sec": 60.0,
  "captions_allow_over_broll": false,
  "camera_fx_enabled": true,
  "camera_fx_mode": "semantic",
  "camera_fx_styles": [],
  "broll_coverage_mode": "off",
  "broll_slots_per_45s": 2,
  "motion_graphics_enabled": true,
  "music_enabled": false,
  "sfx_enabled": false,
  "hide_v1": false
}
````

## File: channels/dark_channel.json
````json
{
  "name": "dark_channel",
  "description": "Dark Channel — narração sem apresentador, B-roll em tela cheia",
  "theme": "bernardes_ai",
  "caption_preset": "editorial_gold",
  "caption_size": "grande",
  "caption_position": "lower_third",
  "caption_mode": "smart",
  "voice_polish": "broadcast",
  "ducking_mode": "tight_adaptive",
  "music_min_duration_sec": 60.0,
  "broll_min_duration_sec": 4.0,
  "broll_max_duration_sec": 8.0,
  "speaker_x_hint": null,
  "local_music_dir": "",
  "local_sfx_dir": "",
  "local_broll_dir": "",
  "default_glossary": [
    "IA",
    "OpenAI",
    "Anthropic",
    "Claude",
    "ChatGPT",
    "Gemini",
    "DeepSeek",
    "n8n",
    "MCP",
    "GitHub",
    "API",
    "LLM"
  ],
  "smart_captions_per_min": 4.0,
  "smart_captions_window_sec": 45.0,
  "captions_allow_over_broll": true,
  "camera_fx_enabled": false,
  "camera_fx_mode": "semantic",
  "camera_fx_styles": [],
  "broll_coverage_mode": "full_cover",
  "broll_slots_per_45s": 2,
  "motion_graphics_enabled": false,
  "music_enabled": true,
  "sfx_enabled": true,
  "hide_v1": true
}
````

## File: channels/news_rapido.json
````json
{
  "name": "news_rapido",
  "description": "News Rápido — notícias curtas em ritmo acelerado",
  "theme": "canal_principal",
  "caption_preset": "opus_punch",
  "caption_size": "grande",
  "caption_position": "bottom",
  "caption_mode": "smart",
  "voice_polish": "clean",
  "ducking_mode": "tight_adaptive",
  "music_min_duration_sec": 60.0,
  "broll_min_duration_sec": 2.5,
  "broll_max_duration_sec": 5.5,
  "speaker_x_hint": null,
  "local_music_dir": "",
  "local_sfx_dir": "",
  "local_broll_dir": "",
  "default_glossary": [
    "IA",
    "OpenAI",
    "Anthropic",
    "Claude",
    "ChatGPT",
    "Gemini",
    "DeepSeek",
    "n8n",
    "MCP",
    "GitHub",
    "API",
    "LLM"
  ],
  "smart_captions_per_min": 3.5,
  "smart_captions_window_sec": 60.0,
  "captions_allow_over_broll": true,
  "camera_fx_enabled": true,
  "camera_fx_mode": "hybrid",
  "camera_fx_styles": [
    "zoom_in",
    "zoom_out",
    "drop_in",
    "drop_out",
    "drop_in_slow_zoom_out",
    "slow_zoom_in_drop_out"
  ],
  "broll_coverage_mode": "sparse",
  "broll_slots_per_45s": 2,
  "motion_graphics_enabled": true,
  "music_enabled": true,
  "sfx_enabled": true,
  "hide_v1": false
}
````

## File: channels/paula_full.json
````json
{
  "name": "paula_full",
  "description": "Paula Full — vídeos completos com B-roll denso, música e legendas frequentes",
  "theme": "canal_principal",
  "caption_preset": "opus_punch",
  "caption_size": "media",
  "caption_position": "bottom",
  "caption_mode": "smart",
  "voice_polish": "clean",
  "ducking_mode": "tight_adaptive",
  "music_min_duration_sec": 60.0,
  "broll_min_duration_sec": 4.0,
  "broll_max_duration_sec": 8.0,
  "speaker_x_hint": null,
  "local_music_dir": "",
  "local_sfx_dir": "",
  "local_broll_dir": "",
  "default_glossary": [
    "IA",
    "OpenAI",
    "Anthropic",
    "Claude",
    "ChatGPT",
    "Gemini",
    "DeepSeek",
    "n8n",
    "MCP",
    "GitHub",
    "API",
    "LLM"
  ],
  "smart_captions_per_min": 4.0,
  "smart_captions_window_sec": 60.0,
  "captions_allow_over_broll": true,
  "camera_fx_enabled": true,
  "camera_fx_mode": "hybrid",
  "camera_fx_styles": [
    "zoom_in",
    "zoom_out",
    "drop_in",
    "drop_out",
    "drop_in_slow_zoom_out",
    "slow_zoom_in_drop_out"
  ],
  "broll_coverage_mode": "dense",
  "broll_slots_per_45s": 3,
  "motion_graphics_enabled": false,
  "music_enabled": true,
  "sfx_enabled": true,
  "hide_v1": false
}
````

## File: channels/paula_simples.json
````json
{
  "name": "paula_simples",
  "description": "Paula Simples — vídeos limpos só com voz e legendas contidas",
  "theme": "canal_principal",
  "caption_preset": "opus_punch",
  "caption_size": "media",
  "caption_position": "bottom",
  "caption_mode": "smart",
  "voice_polish": "clean",
  "ducking_mode": "tight_adaptive",
  "music_min_duration_sec": 60.0,
  "broll_min_duration_sec": 2.5,
  "broll_max_duration_sec": 5.5,
  "speaker_x_hint": null,
  "local_music_dir": "",
  "local_sfx_dir": "",
  "local_broll_dir": "",
  "default_glossary": [
    "IA",
    "OpenAI",
    "Anthropic",
    "Claude",
    "ChatGPT",
    "Gemini",
    "DeepSeek",
    "n8n",
    "MCP",
    "GitHub",
    "API",
    "LLM"
  ],
  "smart_captions_per_min": 2.5,
  "smart_captions_window_sec": 60.0,
  "captions_allow_over_broll": false,
  "camera_fx_enabled": true,
  "camera_fx_mode": "hybrid",
  "camera_fx_styles": [
    "zoom_in",
    "zoom_out",
    "drop_in",
    "drop_out",
    "drop_in_slow_zoom_out",
    "slow_zoom_in_drop_out"
  ],
  "broll_coverage_mode": "off",
  "broll_slots_per_45s": 2,
  "motion_graphics_enabled": false,
  "music_enabled": false,
  "sfx_enabled": false,
  "hide_v1": false
}
````

## File: channels/tech_demo.json
````json
{
  "name": "tech_demo",
  "description": "Tech Demo — demonstrações técnicas com gráficos de tela",
  "theme": "bernardes_ai",
  "caption_preset": "editorial_gold",
  "caption_size": "media",
  "caption_position": "bottom",
  "caption_mode": "smart",
  "voice_polish": "broadcast",
  "ducking_mode": "tight_adaptive",
  "music_min_duration_sec": 60.0,
  "broll_min_duration_sec": 2.5,
  "broll_max_duration_sec": 5.5,
  "speaker_x_hint": null,
  "local_music_dir": "",
  "local_sfx_dir": "",
  "local_broll_dir": "",
  "default_glossary": [
    "IA",
    "OpenAI",
    "Anthropic",
    "Claude",
    "ChatGPT",
    "Gemini",
    "DeepSeek",
    "n8n",
    "MCP",
    "GitHub",
    "API",
    "LLM"
  ],
  "smart_captions_per_min": 2.5,
  "smart_captions_window_sec": 60.0,
  "captions_allow_over_broll": false,
  "camera_fx_enabled": true,
  "camera_fx_mode": "semantic",
  "camera_fx_styles": [],
  "broll_coverage_mode": "sparse",
  "broll_slots_per_45s": 2,
  "motion_graphics_enabled": true,
  "music_enabled": true,
  "sfx_enabled": true,
  "hide_v1": false
}
````

## File: docs/MIDIA_APROVADA.md
````markdown
# Mídia aprovada local (`~/.vf-studio/approved/`)

Bibliotecas locais curadas pelo editor: mídia já revisada que os
`vf-broll` e `vf-audio` preferem (ou usam exclusivamente) em vez de
baixar da internet a cada projeto.

## Estrutura e resolução

```text
~/.vf-studio/approved/
├── sfx/      # efeitos curtos (.wav/.mp3/.ogg/.flac/.m4a/.opus)
├── music/    # trilhas (.wav/.mp3/.ogg/.flac/.m4a/.opus)
└── broll/    # vídeos (.mp4/.mkv/.webm/.mov) e imagens (.png/.jpg/.jpeg/.webp)
```

A pasta de cada kind é resolvida nesta precedência
(`vf_core.approved_media.resolve_approved_dir`):

1. `approved_dir` explícito (parâmetro das buscas/MCPs);
2. `$VF_STUDIO_APPROVED_DIR/<kind>` (variável de ambiente);
3. `<pasta do projeto>/approved/<kind>` (se existir);
4. `~/.vf-studio/approved/<kind>` (default persistente por usuário).

No `vf-broll`, o perfil do canal pode apontar uma pasta própria via
`ChannelProfile.local_broll_dir` (alta precedência sobre o default).

A listagem é determinística (ordenada) e ignora arquivos ocultos,
restos `.tmp` e arquivos de 0 byte.

## `source_mode` e regras default

Toda busca aceita `source_mode`:

- `"auto"` (default): usa os aprovados e só vai à rede quando
  necessário — com regras diferentes por pacote (abaixo);
- `"approved_only"`: somente a pasta local, zero HTTP (pasta vazia
  devolve `[]` + warning `approved_*_dir_empty`);
- `"online_only"`: ignora a pasta local por completo.

### `vf-audio` (SFX e música) — estrito

Pasta de aprovados **não-vazia ⇒ somente aprovados** (zero HTTP,
inclusive sem leitura do cache de busca online), ranqueados por
match de nome/subpasta com a query, `provider="approved"`,
`license="local_curated"`. Vazia ⇒ busca online normal. SFX online
de 3,5–12 s entram como candidatos adiados (`needs_peak_trim`): só
são baixados se faltarem candidatos curtos e são cortados na janela
do pico ao aplicar.

### `vf-broll` — aprovados primeiro, completa online

Todos os aprovados da pasta entram como candidatos (completando o
lote); no modo `auto`, o que faltar para atingir o `limit` é
completado online. Cada candidato carrega `provider`/`query` que
sobrevivem até os guias Kdenlive (`B-roll [provider] "query"`).

## Operação

- Coloque arquivos já revisados nas pastas acima (subpastas são
  bem-vindas e contam no match por nome).
- Nada é baixado implicitamente para essas pastas: downloads novos
  continuam indo para os pools compartilhados de cada pacote.
- Estruture as pastas e baixe o modelo do matte (opt-in, nunca
  automático) com `baixar_assets.bat` na raiz do bundle ou
  `uv run --project vf-core python tools/fetch_assets.py`:
  `--init-approved` cria as três pastas com `LEIA-ME.txt`,
  `--status` mostra contagens + cache do `u2net_human_seg.onnx` e
  `--fetch-matte` baixa o modelo explicitamente. Sem argumentos,
  o `baixar_assets.bat` cria as pastas e já abre a pasta de
  aprovados no Explorer (`--no-open` suprime a abertura).
````

## File: vf-audio/src/vf_audio/setup_local.py
````python
"""Register vf-audio in a local OpenCode workspace, never globally."""
⋮----
__all__ = [
⋮----
_SERVER_NAME = "vf-audio"
_GUIDE_FILENAME = "VF_AUDIO_GUIDE.md"
⋮----
def _global_config_dirs() -> list[Path]
⋮----
def _project_root() -> Path | None
⋮----
def _mcp_command() -> list[str]
⋮----
def _guide_source() -> Path
⋮----
"""Register the vf-audio MCP server in ``target_dir/opencode.json``."""
⋮----
def main(argv: list[str] | None = None) -> int
````

## File: vf-broll/src/vf_broll/setup_local.py
````python
"""Register vf-broll in a local OpenCode workspace, never globally."""
⋮----
__all__ = [
⋮----
_SERVER_NAME = "vf-broll"
_GUIDE_FILENAME = "VF_BROLL_GUIDE.md"
⋮----
def _global_config_dirs() -> list[Path]
⋮----
def _project_root() -> Path | None
⋮----
def _mcp_command() -> list[str]
⋮----
def _guide_source() -> Path
⋮----
"""Register the vf-broll MCP server in ``target_dir/opencode.json``."""
⋮----
def main(argv: list[str] | None = None) -> int
````

## File: vf-captions/src/vf_captions/setup_local.py
````python
"""Register vf-captions in a local OpenCode workspace, never globally."""
⋮----
__all__ = [
⋮----
_SERVER_NAME = "vf-captions"
_GUIDE_FILENAME = "VF_CAPTIONS_GUIDE.md"
⋮----
def _global_config_dirs() -> list[Path]
⋮----
def _project_root() -> Path | None
⋮----
def _mcp_command() -> list[str]
⋮----
def _guide_source() -> Path
⋮----
"""Register the vf-captions MCP server in ``target_dir/opencode.json``."""
⋮----
def main(argv: list[str] | None = None) -> int
````

## File: vf-motion/src/vf_motion/setup_local.py
````python
"""Register vf-motion in a local OpenCode workspace, never globally."""
⋮----
__all__ = [
⋮----
_SERVER_NAME = "vf-motion"
_GUIDE_FILENAME = "VF_MOTION_GUIDE.md"
⋮----
def _global_config_dirs() -> list[Path]
⋮----
def _project_root() -> Path | None
⋮----
def _mcp_command() -> list[str]
⋮----
def _guide_source() -> Path
⋮----
"""Register the vf-motion MCP server in ``target_dir/opencode.json``."""
⋮----
def main(argv: list[str] | None = None) -> int
````

## File: vf-shorts/src/vf_shorts/setup_local.py
````python
"""Register vf-shorts in a local OpenCode workspace, never globally."""
⋮----
__all__ = [
⋮----
_SERVER_NAME = "vf-shorts"
_GUIDE_FILENAME = "VF_SHORTS_GUIDE.md"
⋮----
def _global_config_dirs() -> list[Path]
⋮----
def _project_root() -> Path | None
⋮----
def _mcp_command() -> list[str]
⋮----
def _guide_source() -> Path
⋮----
"""Register the vf-shorts MCP server in ``target_dir/opencode.json``."""
⋮----
def main(argv: list[str] | None = None) -> int
````

## File: channels/bernardes_ai.json
````json
{
  "name": "bernardes_ai",
  "description": "Bernardes AI — tecnologia e manutenção com acabamento de canal",
  "theme": "bernardes_ai",
  "caption_preset": "editorial_gold",
  "caption_mode": "smart",
  "voice_polish": "broadcast",
  "ducking_mode": "tight_adaptive",
  "music_min_duration_sec": 60.0,
  "broll_min_duration_sec": 2.5,
  "broll_max_duration_sec": 5.5,
  "speaker_x_hint": null,
  "local_music_dir": "",
  "local_sfx_dir": "",
  "local_broll_dir": "",
  "default_glossary": [
    "IA",
    "OpenAI",
    "Anthropic",
    "Claude",
    "ChatGPT",
    "Gemini",
    "DeepSeek",
    "n8n",
    "MCP",
    "GitHub",
    "API",
    "LLM"
  ],
  "caption_size": "pequena",
  "caption_position": "bottom"
}
````

## File: channels/canal_principal.json
````json
{
  "name": "canal_principal",
  "description": "Canal principal — vídeos longos de YouTube",
  "theme": "canal_principal",
  "caption_preset": "opus_punch",
  "caption_mode": "smart",
  "voice_polish": "clean",
  "ducking_mode": "tight_adaptive",
  "music_min_duration_sec": 60.0,
  "broll_min_duration_sec": 2.5,
  "broll_max_duration_sec": 5.5,
  "speaker_x_hint": null,
  "local_music_dir": "",
  "local_sfx_dir": "",
  "local_broll_dir": "",
  "default_glossary": [
    "Bernardes AI",
    "IA",
    "OpenAI",
    "Anthropic",
    "Claude",
    "ChatGPT",
    "Gemini",
    "DeepSeek",
    "n8n",
    "MCP",
    "GitHub",
    "API",
    "LLM"
  ],
  "caption_size": "pequena",
  "caption_position": "bottom"
}
````

## File: recipes/aula_limpa.md
````markdown
# Aula Limpa — `/aula-limpa`

Aula direta sobre a filmagem: cortes suaves, voz broadcast,
legendas esparsas e capítulos prontos para publicar.

Reuso global (antes de decupar): rode `vf-core cache-status <video>`
(ou `cut_reuse_or_status`) — havendo decupagem verificada no
`_vf_cache/` do vídeo, clone direto via `vf-core clone-base-job`
(**zero re-execução de Whisper**; um Whisper só por vídeo entre
todos os projetos); só rode o `vf-cut` completo sem cache ou
para ajuste pedido na decupagem.

## Ativação

Digite `/aula-limpa` ou peça *"monta a aula limpa a partir do
vídeo na pasta raiz"*.

## Fluxo

1. **Decupagem (`vf-cut`)**: `channel_profile="aula_limpa"`,
   `aggressiveness="relaxed"`, `align_scope="all_kept"`;
   `vf-core script` para o roteiro limpo.
2. **Áudio (`vf-audio`)**: somente voz `broadcast` normalizada a
   `-16 LUFS` — o perfil desliga música e SFX
   (`music_enabled=False`, `sfx_enabled=False`); não busque cama
   nem efeitos.
3. **Motion (`vf-motion`)**: `camera_fx` semântico na V1 (`motion_apply(..., background=True)` + polling `motion_status`; só
   ênfases reais) + `lower_third`/`bullet_checklist` nos tópicos,
   ancorados por frase.
4. **Legendas (`vf-captions`)**: `smart` a 1–2/min, zero piscar,
   `caption_size="media"`, `caption_position="bottom"`.
5. **Validação (`vf-core`)**: `validate-project --summary`,
   `qa-sheet`, `youtube-pack` (capítulos no `YOUTUBE_UPLOAD.md`)
   e `dashboard`.

## Entrega

Mostre o `.kdenlive` final e o `YOUTUBE_UPLOAD.md` com capítulos;
render só sob pedido explícito.

## Organização final

Rode `vf-core organize-output <pasta-do-projeto>`: a raiz mantém
apenas `.kdenlive` (e `.mp4` opt-in) finais e, ao lado de cada
`.kdenlive`, o sidecar `<projeto>.kdenlive.ass` de legendas
(nunca movê-lo para `_dados/`); todo o restante vive em `_dados/`. Inspecione visualmente o `qa_contact_sheet.png` (confirme
enquadramento, B-roll, gráficos e legibilidade das legendas) antes do relatório.

## Cache compartilhado

`vf-core clone-base-job <video> <out> --channel-profile ...` sem
`--aggressiveness`/`--cut-mode` auto-seleciona a base verificada mais
recente do `_vf_cache/` e herda `scene_map.json` e `text_corrections`
do cache; `vf-core clean-cache <pasta>` funciona direto na raiz com
`_dados/`; `vf-core melt-path` mostra o melt ativo.
````

## File: recipes/dark_channel.md
````markdown
# DarkChannel — `/dark-channel`

Formato faceless: a filmagem principal nunca aparece (`hide_v1`) e
B-roll cobre 100% da timeline. Aceita `.mp4` **ou áudio puro**
(`.wav`, `.mp3`, `.m4a`, `.flac`, `.ogg`) na pasta raiz — áudio puro
vira canvas preto no `vf-cut`, sem gerar MP4.

Reuso global (antes de decupar): rode `vf-core cache-status <video>`
(ou `cut_reuse_or_status`) — havendo decupagem verificada no
`_vf_cache/` do vídeo, clone direto via `vf-core clone-base-job`
(**zero re-execução de Whisper**; um Whisper só por vídeo entre
todos os projetos); só rode o `vf-cut` completo sem cache ou
para ajuste pedido na decupagem.

## Ativação

Digite `/dark-channel` ou peça *"monta o vídeo DarkChannel a
partir do arquivo na pasta raiz"*.

## Fluxo

1. **Decupagem (`vf-cut`)**: `channel_profile="dark_channel"`
   (`hide_v1=True` gravado no `JobState`), `align_scope="all_kept"`;
   `cut_locate_phrase` para trims e `vf-core script` para leitura.
2. **B-roll (`vf-broll`)**: modo `full_cover` — blocos contínuos de
   4–8 s de `0.0` até o fim (gap 0, `transition="cut"` entre
   blocos, sem flash preto), misto vídeo+imagem trocando a cada
   bloco, `source_mode="auto"`, queries visuais de 2–4 palavras;
   confira o `_dados/revisao/broll_candidates.html` e exija
   `dark_channel_black_gaps == 0` e
   `dark_channel_coverage_pct >= 99.0` na validação.
3. **Áudio (`vf-audio`)**: voz `broadcast` normalizada, música
   ducked contínua e SFX sutis nas trocas de B-roll.
4. **Legendas (`vf-captions`)**: `smart` a 3 por 45 s
   (`smart_captions_per_min=4.0`, janela 45 s), `editorial_gold`,
   `allow_over_broll=True` e zero piscar; `caption_size="grande"`,
   `caption_position="lower_third"`.
5. **Validação (`vf-core`)**: `validate-project --summary`,
   `qa-sheet` e `dashboard` (a V1 fica vazia de propósito: fundo
   preto sob o B-roll, com a A1 decupada intacta).

## Entrega

Mostre o `.kdenlive` final único e confirme que nenhuma filmagem
principal aparece; pergunte pelo render opt-in só no fim.

## Organização final

Rode `vf-core organize-output <pasta-do-projeto>`: a raiz mantém
apenas `.kdenlive` (e `.mp4` opt-in) finais e, ao lado de cada
`.kdenlive`, o sidecar `<projeto>.kdenlive.ass` de legendas
(nunca movê-lo para `_dados/`); todo o restante vive em `_dados/`. Inspecione visualmente o `qa_contact_sheet.png` (confirme
zero frames pretos e B-roll 100% preenchido) antes do relatório.
 Validação bloqueante: `vf-core validate-project --summary` retorna `ok=false` se `dark_channel_black_gaps > 0` ou a cobertura ficar abaixo de 99% — corrija os gaps antes de entregar. No modo `smart`, `smart_captions_per_min=4.0` do perfil persegue o alvo de ~3 momentos por 45 s (densidade real, não teto).

## Cache compartilhado

`vf-core clone-base-job <video> <out> --channel-profile ...` sem
`--aggressiveness`/`--cut-mode` auto-seleciona a base verificada mais
recente do `_vf_cache/` e herda `scene_map.json` e `text_corrections`
do cache; `vf-core clean-cache <pasta>` funciona direto na raiz com
`_dados/`; `vf-core melt-path` mostra o melt ativo.
````

## File: recipes/news_rapido.md
````markdown
# News Rápido — `/news-rapido`

Vídeo de notícias ágil: cortes secos, câmera híbrida constante,
identidade de notícia e legendas frequentes.

Reuso global (antes de decupar): rode `vf-core cache-status <video>`
(ou `cut_reuse_or_status`) — havendo decupagem verificada no
`_vf_cache/` do vídeo, clone direto via `vf-core clone-base-job`
(**zero re-execução de Whisper**; um Whisper só por vídeo entre
todos os projetos); só rode o `vf-cut` completo sem cache ou
para ajuste pedido na decupagem.

## Ativação

Digite `/news-rapido` ou peça *"monta o vídeo de notícias rápido
a partir do vídeo na pasta raiz"*.

## Fluxo

1. **Decupagem (`vf-cut`)**: `channel_profile="news_rapido"`,
   `align_scope="all_kept"`; `vf-core script` para o roteiro e
   `cut_locate_phrase` para cortes exatos. Depois do export,
   `vf-core scene-map <job_state>` uma vez.
2. **B-roll (`vf-broll`)**: modo `sparse`, 1–2 slots a cada 45 s
   nas viradas de tema, `source_mode="auto"`, queries visuais de
   2–4 palavras (confira o `_dados/revisao/broll_candidates.html`).
3. **Motion (`vf-motion`)**: os 6 `camera_fx` em modo `hybrid` (`motion_apply(..., background=True)` + polling `motion_status`)
   (`zoom_in`, `zoom_out`, `drop_in`, `drop_out`,
   `drop_in_slow_zoom_out`, `slow_zoom_in_drop_out`) + cards de
   identidade (`lower_third`, `quote_card`, `kpi_counter`).
4. **Áudio (`vf-audio`)**: voz normalizada, cama curta ducked e
   SFX de transição nas viradas.
5. **Legendas (`vf-captions`)**: `smart` a 3–4/min,
   `allow_over_broll=True`, zero piscar; `caption_size="grande"`,
   `caption_position="bottom"`.
6. **Validação (`vf-core`)**: `validate-project --summary`,
   `qa-sheet` e `dashboard`.

## Entrega

Mostre o `.kdenlive` final único e o relatório de validação;
render opt-in só se pedirem.

## Organização final

Rode `vf-core organize-output <pasta-do-projeto>`: a raiz mantém
apenas `.kdenlive` (e `.mp4` opt-in) finais e, ao lado de cada
`.kdenlive`, o sidecar `<projeto>.kdenlive.ass` de legendas
(nunca movê-lo para `_dados/`); todo o restante vive em `_dados/`. Inspecione visualmente o `qa_contact_sheet.png` (confirme
enquadramento, B-roll, gráficos e legibilidade das legendas) antes do relatório.

## Cache compartilhado

`vf-core clone-base-job <video> <out> --channel-profile ...` sem
`--aggressiveness`/`--cut-mode` auto-seleciona a base verificada mais
recente do `_vf_cache/` e herda `scene_map.json` e `text_corrections`
do cache; `vf-core clean-cache <pasta>` funciona direto na raiz com
`_dados/`; `vf-core melt-path` mostra o melt ativo.
````

## File: recipes/paula_full.md
````markdown
# Paula Full — `/paula-full`

Vídeo longo completo com presença, B-roll denso, câmera híbrida,
música/SFX sutis e legendas frequentes, em um único `.kdenlive`,
sem MP4 automático.

Reuso global (antes de decupar): rode `vf-core cache-status <video>`
(ou `cut_reuse_or_status`) — havendo decupagem verificada no
`_vf_cache/` do vídeo, clone direto via `vf-core clone-base-job`
(**zero re-execução de Whisper**; um Whisper só por vídeo entre
todos os projetos); só rode o `vf-cut` completo sem cache ou
para ajuste pedido na decupagem.

## Ativação

Digite `/paula-full` ou peça *"monta o vídeo completo no formato
Paula Full a partir do vídeo na pasta raiz"*.

## Fluxo

1. **Decupagem (`vf-cut`)**: `channel_profile="paula_full"` uma
   única vez; `align_scope="all_kept"` no plano final,
   `cut_locate_phrase` para trims e `vf-core script` para o
   roteiro limpo. Após o export, rode
   `vf-core scene-map <job_state>` uma vez.
2. **B-roll (`vf-broll`)**: modo `dense` do perfil — 2–3 slots de
   4–8 s a cada 45 s, misto vídeo+imagem, `source_mode="auto"`,
   queries visuais de 2–4 palavras em inglês sem termos genéricos
   (confira o `_dados/revisao/broll_candidates.html`); posicione por frase com
   `anchor_phrase` quando ajudar.
3. **Motion (`vf-motion`)**: somente os 6 `camera_fx` na `V1` em
   `mode="hybrid"` (gatilhos semânticos + cadência nos trechos
   livres); zero cards HTML.
4. **Áudio (`vf-audio`)**: voz `clean` normalizada, cama ducked
   (`tight_adaptive`) e SFX sutis nas mudanças de tela.
5. **Legendas (`vf-captions`)**: `smart` a 4/min, com
   `allow_over_broll=True` do perfil e zero piscar;
   `caption_size="media"`, `caption_position="bottom"`.
6. **Validação (`vf-core`)**: `validate-project --summary`,
   `qa-sheet`, `extract-thumbnails` (antes do dashboard) e
   `dashboard`.

## Entrega

Mostre o `.kdenlive` final, `final_validation_report.json`,
`CREDITS.md` e as thumbnails; pergunte pelo render opt-in só no fim.

## Organização final

Rode `vf-core organize-output <pasta-do-projeto>`: a raiz mantém
apenas `.kdenlive` (e `.mp4` opt-in) finais e, ao lado de cada
`.kdenlive`, o sidecar `<projeto>.kdenlive.ass` de legendas
(nunca movê-lo para `_dados/`); todo o restante vive em `_dados/`. Inspecione visualmente o `qa_contact_sheet.png` (confirme
enquadramento, B-roll, gráficos e legibilidade das legendas) antes do relatório.

## Cache compartilhado

`vf-core clone-base-job <video> <out> --channel-profile ...` sem
`--aggressiveness`/`--cut-mode` auto-seleciona a base verificada mais
recente do `_vf_cache/` e herda `scene_map.json` e `text_corrections`
do cache; `vf-core clean-cache <pasta>` funciona direto na raiz com
`_dados/`; `vf-core melt-path` mostra o melt ativo.
````

## File: recipes/paula_simples.md
````markdown
# Paula Simples — `/paula-simples`

Vídeo longo limpo, só voz e presença: decupagem enxuta, câmera com
movimento híbrido e legendas smart contidas, em um único
`.kdenlive`, sem MP4 automático.

Reuso global (antes de decupar): rode `vf-core cache-status <video>`
(ou `cut_reuse_or_status`) — havendo decupagem verificada no
`_vf_cache/` do vídeo, clone direto via `vf-core clone-base-job`
(**zero re-execução de Whisper**; um Whisper só por vídeo entre
todos os projetos); só rode o `vf-cut` completo sem cache ou
para ajuste pedido na decupagem.

## Ativação

Digite `/paula-simples` ou peça *"monta o vídeo no formato Paula
Simples a partir do vídeo na pasta raiz"*.

## Fluxo

1. **Decupagem (`vf-cut`)**: `channel_profile="paula_simples"` no
   `cut_analyze`/`cut_export`, `aggressiveness="tight"` e
   `align_scope="all_kept"` no `cut_plan` final; use
   `cut_locate_phrase` para trims cirúrgicos e
   `vf-core script <job_state>` para ler o roteiro limpo sem
   despejar o transcript inteiro no contexto.
2. **Áudio (`vf-audio`)**: só voz tratada — `audio_apply` com
   `normalize_dialogue=True` (`-16 LUFS`, polimento `clean`);
   o perfil desliga música e SFX (`music_enabled=False`,
   `sfx_enabled=False`), então não busque cama nem efeitos.
3. **Motion (`vf-motion`)**: somente `camera_fx` na `V1` em modo
   `hybrid` com os 6 estilos do perfil (`zoom_in`, `zoom_out`,
   `drop_in`, `drop_out`, `drop_in_slow_zoom_out`,
   `slow_zoom_in_drop_out`) via `motion_suggest_camera_fx` +
   `motion_apply`; zero cards HTML (`motion_graphics_enabled=False`).
4. **Legendas (`vf-captions`)**: `caption_mode="smart"` com a
   densidade do perfil (2,5/min), `preset="opus_punch"`, zero
   piscar (transições contínuas sem fade) e sem legenda sobre
   B-roll (`captions_allow_over_broll=False`); `caption_size="media"`
   e `caption_position="bottom"` (default do perfil).
5. **Validação (`vf-core`)**: `validate-project --summary`
   (confira `ok`, `attributions_complete` e `editorial_checks`),
   `qa-sheet`, `dashboard` e `clean-cache`.

## Entrega

Mostre o `.kdenlive` final único, os caminhos de
`final_validation_report.json`/`CREDITS.md` e só então pergunte se
quer o render opt-in via `motion_render`.

## Organização final

Rode `vf-core organize-output <pasta-do-projeto>`: a raiz mantém
apenas `.kdenlive` (e `.mp4` opt-in) finais e, ao lado de cada
`.kdenlive`, o sidecar `<projeto>.kdenlive.ass` de legendas
(nunca movê-lo para `_dados/`); todo o restante vive em `_dados/`. Inspecione visualmente o `qa_contact_sheet.png` (confirme
enquadramento, B-roll, gráficos e legibilidade das legendas) antes do relatório.

## Cache compartilhado

`vf-core clone-base-job <video> <out> --channel-profile ...` sem
`--aggressiveness`/`--cut-mode` auto-seleciona a base verificada mais
recente do `_vf_cache/` e herda `scene_map.json` e `text_corrections`
do cache; `vf-core clean-cache <pasta>` funciona direto na raiz com
`_dados/`; `vf-core melt-path` mostra o melt ativo.
````

## File: recipes/short_dark.md
````markdown
# Short Dark — `/short-dark`

Short faceless: nenhuma filmagem principal em tela — B-roll
vertical cobre 100% do Short sobre a narração decupada.

Reuso global (antes de decupar): rode `vf-core cache-status <video>`
(ou `cut_reuse_or_status`) — havendo decupagem verificada no
`_vf_cache/` do vídeo, clone direto via `vf-core clone-base-job`
(**zero re-execução de Whisper**; um Whisper só por vídeo entre
todos os projetos); só rode o `vf-cut` completo sem cache ou
para ajuste pedido na decupagem.

## Ativação

Digite `/short-dark` ou peça *"corta um short dark faceless do
vídeo ou do job DarkChannel"*.

## Fluxo

1. **Ganchos**: `shorts_suggest_hooks(max_hooks=5)` sobre o job
   (aceita job DarkChannel com `hide_v1=True`).
2. **B-roll (`vf-broll`)**: selecione mídias de 3–5 s para
   cobrir 100% do Short (queries visuais de 2–4 palavras;
   confira o `_dados/revisao/broll_candidates.html`).
3. **Short (`vf-shorts`)**:
   `shorts_create(layout="faceless_broll",
   bottom_media_paths=[...])` — V1 sem clips, V2 1080×1920 em
   `cover` trocando a cada 3–5 s, A1 preservada.
4. **Áudio (`vf-audio`)**: música ducked contínua + SFX nas
   trocas de B-roll.
5. **Legendas (`vf-captions`)**: `mode="full"` em `lower_third`,
   zero piscar, reuso CTC propagado pelo Short;
   `caption_size="grande"`, `caption_position="lower_third"`, com
   vários B-rolls distintos (sem loop excessivo).

6. **QA pós-legenda**: rode `vf-core qa-sheet
   <pasta-do-short>/short_XX.kdenlive --output-dir
   <pasta-do-short> --job-state <job_state_path>` (grid multi-frame
   9:16 com legendas e enquadramento em
   `_dados/relatorios/qa_contact_sheet.png`) e inspecione
   visualmente antes do relatório.

## Entrega

Mostre o `short_XX.kdenlive` (V1 vazia de propósito), a contact
sheet e o `SHORTS_UPLOAD.md`.

## Organização final

Rode `vf-core organize-output <pasta-do-projeto>`: a raiz mantém
apenas `.kdenlive` (e `.mp4` opt-in) finais e, ao lado de cada
`.kdenlive`, o sidecar `<projeto>.kdenlive.ass` de legendas
(nunca movê-lo para `_dados/`); todo o restante vive em `_dados/`. Inspecione visualmente o `_dados/relatorios/qa_contact_sheet.png` (confirme B-roll 100% preenchido e zero frames pretos).

`audio_apply`, `broll_apply`, `motion_apply` e `captions_generate` herdam automaticamente o `short_XX.kdenlive` do `JobState` do Short (sem exigir `project_name`).

## Cache compartilhado

`vf-core clone-base-job <video> <out> --channel-profile ...` sem
`--aggressiveness`/`--cut-mode` auto-seleciona a base verificada mais
recente do `_vf_cache/` e herda `scene_map.json` e `text_corrections`
do cache; `vf-core clean-cache <pasta>` funciona direto na raiz com
`_dados/`; `vf-core melt-path` mostra o melt ativo.
````

## File: recipes/short_demo.md
````markdown
# Short Demo — `/short-demo`

Short técnico com apresentador em cima e tela embaixo, cards de
código/prompt e legendas na faixa segura.

Reuso global (antes de decupar): rode `vf-core cache-status <video>`
(ou `cut_reuse_or_status`) — havendo decupagem verificada no
`_vf_cache/` do vídeo, clone direto via `vf-core clone-base-job`
(**zero re-execução de Whisper**; um Whisper só por vídeo entre
todos os projetos); só rode o `vf-cut` completo sem cache ou
para ajuste pedido na decupagem.

## Ativação

Digite `/short-demo` ou peça *"corta um short de demo técnica do
vídeo na pasta raiz"*.

## Fluxo

1. **Ganchos**: `shorts_suggest_hooks(max_hooks=5)`; escolha um
   trecho que mostre tela/código.
2. **Short (`vf-shorts`)**:
   `shorts_create(layout="screen_speaker_split")` com
   `generate_qa_sheet=True` (a V2 espelha cada segmento decupado).
3. **Motion (`vf-motion`)**: 1–2 cards técnicos (`prompt_card` ou
   `terminal_command`) ancorados por frase via
   `motion_locate_phrase`.
4. **Áudio (`vf-audio`)**: voz `broadcast` + música baixa ducked.
5. **Legendas (`vf-captions`)**: `mode="full"` em `lower_third` (faixa segura), zero piscar, reuso CTC do Short;
   `caption_size="media"`, `caption_position="lower_third"`.

6. **QA pós-legenda**: rode `vf-core qa-sheet
   <pasta-do-short>/short_XX.kdenlive --output-dir
   <pasta-do-short> --job-state <job_state_path>` (grid multi-frame
   9:16 com legendas e enquadramento em
   `_dados/relatorios/qa_contact_sheet.png`) e inspecione
   visualmente antes do relatório.

## Entrega

Mostre o `short_XX.kdenlive`, a contact sheet e o
`SHORTS_UPLOAD.md`; render só sob pedido.

## Organização final

Rode `vf-core organize-output <pasta-do-projeto>`: a raiz mantém
apenas `.kdenlive` (e `.mp4` opt-in) finais e, ao lado de cada
`.kdenlive`, o sidecar `<projeto>.kdenlive.ass` de legendas
(nunca movê-lo para `_dados/`); todo o restante vive em `_dados/`. Inspecione visualmente o `_dados/relatorios/qa_contact_sheet.png` (confirme apresentador centralizado sem duplo-crop).

`audio_apply`, `broll_apply`, `motion_apply` e `captions_generate` herdam automaticamente o `short_XX.kdenlive` do `JobState` do Short (sem exigir `project_name`).

## Cache compartilhado

`vf-core clone-base-job <video> <out> --channel-profile ...` sem
`--aggressiveness`/`--cut-mode` auto-seleciona a base verificada mais
recente do `_vf_cache/` e herda `scene_map.json` e `text_corrections`
do cache; `vf-core clean-cache <pasta>` funciona direto na raiz com
`_dados/`; `vf-core melt-path` mostra o melt ativo.
````

## File: recipes/short_split_broll.md
````markdown
# Short Split B-roll — `/short-split-broll`

Short dividido: apresentador em cima e B-roll rotativo embaixo,
trocando a cada 4–6 segundos durante todo o Short.

Reuso global (antes de decupar): rode `vf-core cache-status <video>`
(ou `cut_reuse_or_status`) — havendo decupagem verificada no
`_vf_cache/` do vídeo, clone direto via `vf-core clone-base-job`
(**zero re-execução de Whisper**; um Whisper só por vídeo entre
todos os projetos); só rode o `vf-cut` completo sem cache ou
para ajuste pedido na decupagem.

## Ativação

Digite `/short-split-broll` ou peça *"corta um short split com
B-rolls do vídeo na pasta raiz"*.

## Fluxo

1. **Ganchos**: `shorts_suggest_hooks(max_hooks=5)`.
2. **B-roll (`vf-broll`)**: selecione 4–8 mídias verticais (ou
   cortáveis em `cover`) coerentes com o tema e confira o
   `_dados/revisao/broll_candidates.html`; queries visuais de 2–4 palavras.
3. **Short (`vf-shorts`)**:
   `shorts_create(layout="split_screen",
   bottom_media_paths=[...])` — a metade inferior roda as mídias
   em sequência a cada 4–6 s cobrindo o Short inteiro.
4. **Áudio (`vf-audio`)**: música ducked + SFX sutis nas trocas
   de B-roll.
5. **Legendas (`vf-captions`)**: `mode="full"` respeitando a
   divisória (split), zero piscar; `caption_size="grande"`,
   `caption_position="lower_third"`, com vários B-rolls distintos
   em `bottom_media_paths` (sem loop excessivo).

6. **QA pós-legenda**: rode `vf-core qa-sheet
   <pasta-do-short>/short_XX.kdenlive --output-dir
   <pasta-do-short> --job-state <job_state_path>` (grid multi-frame
   9:16 com legendas e enquadramento em
   `_dados/relatorios/qa_contact_sheet.png`) e inspecione
   visualmente antes do relatório.

## Entrega

Mostre o `short_XX.kdenlive`, a contact sheet e o
`SHORTS_UPLOAD.md`; pergunte pelo render opt-in no fim.

## Organização final

Rode `vf-core organize-output <pasta-do-projeto>`: a raiz mantém
apenas `.kdenlive` (e `.mp4` opt-in) finais e, ao lado de cada
`.kdenlive`, o sidecar `<projeto>.kdenlive.ass` de legendas
(nunca movê-lo para `_dados/`); todo o restante vive em `_dados/`. Inspecione visualmente o `_dados/relatorios/qa_contact_sheet.png` (confirme apresentador centralizado sem duplo-crop).

`audio_apply`, `broll_apply`, `motion_apply` e `captions_generate` herdam automaticamente o `short_XX.kdenlive` do `JobState` do Short (sem exigir `project_name`). A rotação de `bottom_media_paths` é proporcional automática (janela de 4–6 s; cada mídia é preparada uma vez e reutilizada nos loops; mídia não exibida gera o warning `short_bottom_media_unused`).

## Cache compartilhado

`vf-core clone-base-job <video> <out> --channel-profile ...` sem
`--aggressiveness`/`--cut-mode` auto-seleciona a base verificada mais
recente do `_vf_cache/` e herda `scene_map.json` e `text_corrections`
do cache; `vf-core clean-cache <pasta>` funciona direto na raiz com
`_dados/`; `vf-core melt-path` mostra o melt ativo.
````

## File: recipes/tech_demo.md
````markdown
# Tech Demo — `/tech-demo`

Vídeo técnico com gráficos de código/terminal e câmera semântica:
denso em informação visual, sem tapar gravações de tela.

Reuso global (antes de decupar): rode `vf-core cache-status <video>`
(ou `cut_reuse_or_status`) — havendo decupagem verificada no
`_vf_cache/` do vídeo, clone direto via `vf-core clone-base-job`
(**zero re-execução de Whisper**; um Whisper só por vídeo entre
todos os projetos); só rode o `vf-cut` completo sem cache ou
para ajuste pedido na decupagem.

## Ativação

Digite `/tech-demo` ou peça *"monta a demo técnica a partir do
vídeo na pasta raiz"*.

## Fluxo

1. **Decupagem (`vf-cut`)**: `channel_profile="tech_demo"`,
   `align_scope="all_kept"`; `vf-core script` para o roteiro e
   `cut_locate_phrase` para cortes exatos. Depois do export,
   `vf-core scene-map <job_state>` uma vez.
2. **B-roll (`vf-broll`)**: modo `sparse` com
   `avoid_screen_recording=True` (nunca cobre a tela do demo),
   `source_mode="auto"` e queries visuais específicas.
3. **Motion (`vf-motion`)**: 4–6 gráficos técnicos
   (`code_block`, `terminal_command`, `architecture_flow`,
   `prompt_card`) ancorados por frase (`anchor_text` via
   `motion_locate_phrase`) + `camera_fx` semântico na V1; `motion_apply(..., background=True)` + polling `motion_status`.
4. **Áudio (`vf-audio`)**: voz `broadcast`, cama ducked e SFX
   sutis nos gráficos.
5. **Legendas (`vf-captions`)**: `smart` a 2–3/min, zero piscar,
   `caption_size="media"`, `caption_position="bottom"`.
6. **Validação (`vf-core`)**: `validate-project --summary`,
   `qa-sheet`, `extract-thumbnails` e `dashboard`.

## Entrega

Mostre o `.kdenlive` final, as thumbnails e o relatório de
validação; render só se o usuário pedir.

## Organização final

Rode `vf-core organize-output <pasta-do-projeto>`: a raiz mantém
apenas `.kdenlive` (e `.mp4` opt-in) finais e, ao lado de cada
`.kdenlive`, o sidecar `<projeto>.kdenlive.ass` de legendas
(nunca movê-lo para `_dados/`); todo o restante vive em `_dados/`. Inspecione visualmente o `qa_contact_sheet.png` (confirme
enquadramento, B-roll, gráficos e legibilidade das legendas) antes do relatório.

## Cache compartilhado

`vf-core clone-base-job <video> <out> --channel-profile ...` sem
`--aggressiveness`/`--cut-mode` auto-seleciona a base verificada mais
recente do `_vf_cache/` e herda `scene_map.json` e `text_corrections`
do cache; `vf-core clean-cache <pasta>` funciona direto na raiz com
`_dados/`; `vf-core melt-path` mostra o melt ativo.
````

## File: recipes/short_viral.md
````markdown
# Short Viral — `/short-viral`

Short 9:16 de apresentador em tela cheia, com câmera ativa,
B-rolls rápidos e legendas cheias sem piscar.

Reuso global (antes de decupar): rode `vf-core cache-status <video>`
(ou `cut_reuse_or_status`) — havendo decupagem verificada no
`_vf_cache/` do vídeo, clone direto via `vf-core clone-base-job`
(**zero re-execução de Whisper**; um Whisper só por vídeo entre
todos os projetos); só rode o `vf-cut` completo sem cache ou
para ajuste pedido na decupagem.

## Ativação

Digite `/short-viral` ou peça *"corta um short viral do vídeo na
pasta raiz"*.

## Fluxo

1. **Ganchos**: `shorts_suggest_hooks(max_hooks=5)` e escolha o
   melhor gancho completo (sem terminar em conector suspenso).
2. **Short (`vf-shorts`)**: `shorts_create(layout="full_face")`;
   o tracking reutiliza o `scene_map.json` quando o job o trouxer.
3. **B-roll (`vf-broll`)**: 2–3 inserções rápidas de 2–3 s
   posicionadas por `anchor_phrase`, como cutaway tela cheia de 2–3 s
   (antes do Motion, para o envelope filtrar `camera_fx` sob B-roll).
4. **Motion (`vf-motion`)**: `camera_fx` a cada 6–8 s nos
   trechos de ênfase do Short (confirme as frases com
   `motion_locate_phrase`).
5. **Áudio (`vf-audio`)**: música ducked + SFX sutis nas trocas.
6. **Legendas (`vf-captions`)**: `mode="full"`, preset
   `opus_punch`, zero piscar, reaproveitando o CTC embutido;
   `caption_size="grande"`, `caption_position="lower_third"`.
7. **QA pós-legenda**: rode `vf-core qa-sheet
   <pasta-do-short>/short_XX.kdenlive --output-dir
   <pasta-do-short> --job-state <job_state_path>` (grid multi-frame
   9:16 com legendas e enquadramento em
   `_dados/relatorios/qa_contact_sheet.png`) e inspecione
   visualmente antes do relatório.

## Entrega

Mostre o `short_XX.kdenlive`, o `qa_contact_sheet.png` e o
`SHORTS_UPLOAD.md`; render opt-in via `shorts_render` só se pedirem.

## Organização final

Rode `vf-core organize-output <pasta-do-projeto>`: a raiz mantém
apenas `.kdenlive` (e `.mp4` opt-in) finais e, ao lado de cada
`.kdenlive`, o sidecar `<projeto>.kdenlive.ass` de legendas
(nunca movê-lo para `_dados/`); todo o restante vive em `_dados/`. Inspecione visualmente o `_dados/relatorios/qa_contact_sheet.png` (apresentador
centralizado nos Shorts) antes do relatório.

## Cache compartilhado

`vf-core clone-base-job <video> <out> --channel-profile ...` sem
`--aggressiveness`/`--cut-mode` auto-seleciona a base verificada mais
recente do `_vf_cache/` e herda `scene_map.json` e `text_corrections`
do cache; `vf-core clean-cache <pasta>` funciona direto na raiz com
`_dados/`; `vf-core melt-path` mostra o melt ativo.
````

## File: vf-shorts/src/vf_shorts/hook_selector.py
````python
"""Deterministic viral-hook window suggestion for Shorts."""
⋮----
_NUMBER_RE = re.compile(r"\d")
⋮----
_UPPER_RE = re.compile(r"\b[A-Z]{2,}\b")
_EDITORIAL_TERMS = {
_SCREEN_TERMS = {
_CTA_PATTERNS = (
_CTA_PENALTY = 2.5
⋮----
_DANGLING_END_TOKENS = frozenset(
⋮----
_PREPOSITIONAL_STARTERS = frozenset(
_CONTINUATION_STARTERS = frozenset(
⋮----
def _fold_token(token: str) -> str
⋮----
def _is_prepositional_fragment(text: str) -> bool
⋮----
tokens = [tok for tok in map(_fold_token, text.split()) if tok]
⋮----
def _starts_with_continuation(text: str) -> bool
⋮----
tokens = text.split()
⋮----
def _ends_with_dangling_token(text: str) -> bool
⋮----
def _sentence_text(sentence: EditedSentence) -> str
⋮----
score = 1.0
signals: list[str] = []
⋮----
tokens = {
⋮----
screen = bool(tokens.intersection(_SCREEN_TERMS))
⋮----
folded_text = fold_text(text).casefold()
⋮----
"""Overlap-weighted (face, PiP-corner, screen) ratios."""
total = max(0.0, end_sec - start_sec)
⋮----
face = pip = screen = 0.0
⋮----
overlap = max(
⋮----
layout: ShortLayout = (
ratios: tuple[float, float, float] | None = None
framing_warning = ""
⋮----
ratios = _scene_ratios(scene_map, start_sec, end_sec)
⋮----
framing_warning = (
⋮----
layout = "screen_speaker_split"
⋮----
"""Suggest non-overlapping viral hook windows of whole sentences."""
⋮----
duration = float(transcript.edited_duration_sec)
effective_min = float(min_duration_sec)
⋮----
effective_min = min(
sentences = sorted(
⋮----
kept = list(sentences)
⋮----
text = " ".join(_sentence_text(item) for item in kept)
⋮----
candidates: list[ShortHookCandidate] = []
seen: set[tuple[float, float]] = set()
⋮----
group: list[EditedSentence] = []
⋮----
candidate_duration = (
⋮----
start_sec = float(group[0].edited_start_sec)
end_sec = float(group[-1].edited_end_sec)
⋮----
text = " ".join(_sentence_text(item) for item in group)
⋮----
key = (start_sec, end_sec)
⋮----
ranked = sorted(
⋮----
# Separation is only enforced on long videos; short ones cannot
# spare the timeline. Fall back to plain non-overlap only when
# spaced candidates cannot fill ``max_hooks``.
effective_separation = (
selected: list[ShortHookCandidate] = []
⋮----
selected_ids = {id(item) for item in selected}
````

## File: docs/CHANNELS.md
````markdown
# Perfis de canal (`ChannelProfile`)

Um `ChannelProfile` reúne os defaults editoriais de um canal:
tema visual, preset/modo de legendas, polimento de voz, ducking,
durações mínimas de música/B-roll, hint de posição do apresentador,
pastas locais de mídia e glossário padrão.

## Uso

```python
from vf_core import load_channel_profile

profile = load_channel_profile("bernardes_ai")
# profile.theme -> "bernardes_ai"
# profile.caption_preset -> "editorial_gold"
# profile.voice_polish -> "broadcast"
```

```bash
uv run vf-core profiles   # lista os perfis embutidos
```

## Precedência de carregamento

`load_channel_profile(name, profile_path=None, search_from=None)`:

1. `profile_path` explícito;
2. `<search_from>/channel_profile.json` (perfil do projeto);
3. `<raiz>/channels/<name>.json` (desta pasta);
4. preset embutido (`default`, `bernardes_ai`, `canal_principal`,
   `paula_simples`, `paula_full`, `dark_channel`, `tech_demo`,
   `news_rapido`, `aula_limpa`).

Nome desconhecido levanta `ValueError("unknown_channel_profile")`.
`broll_min_duration_sec > broll_max_duration_sec` levanta
`ValueError("invalid_broll_duration_bounds")`.

## Campos

| Campo | Default | Significado |
| --- | --- | --- |
| `theme` | `"default"` | `BrandTheme` do canal |
| `caption_preset` | `"yt_bold_karaoke"` | preset base de legendas |
| `caption_mode` | `"smart"` | modo de legendas |
| `caption_size` | `"pequena"` | tamanho da legenda (`pequena`/`media`/`grande`) |
| `caption_position` | `"bottom"` | posição vertical (`bottom`/`lower_third`/`center`) |
| `voice_polish` | `"clean"` | `"off"`, `"clean"` ou `"broadcast"` |
| `ducking_mode` | `"tight_adaptive"` | `"standard"` ou `"tight_adaptive"` |
| `music_min_duration_sec` | `60.0` | duração mínima preferida da cama |
| `broll_min/max_duration_sec` | `2.5` / `5.5` | pacing do B-roll |
| `speaker_x_hint` | `None` | posição inicial do apresentador (Shorts) |
| `local_music_dir` / `local_sfx_dir` | `""` | pastas locais curadas |
| `local_broll_dir` | `""` | pasta local de B-roll aprovado do canal |
| `smart_captions_per_min` / `_window_sec` | `None` / `60.0` | densidade smart de legendas |
| `captions_allow_over_broll` | `False` | legendas podem ficar sobre o B-roll |
| `camera_fx_enabled` / `_mode` / `_styles` | `True` / `"semantic"` / `[]` | câmera V1 do canal |
| `broll_coverage_mode` / `broll_slots_per_45s` | `"sparse"` / `2` | cobertura e ritmo do B-roll |
| `motion_graphics_enabled` | `True` | cards HTML de motion |
| `music_enabled` / `sfx_enabled` | `True` | cama musical e SFX |
| `hide_v1` | `False` | oculta a filmagem principal (DarkChannel) |
| `default_glossary` | `[]` | glossário padrão do `vf-cut` |

## Perfis prontos

- `channels/bernardes_ai.json` — tema `bernardes_ai`, preset
  `editorial_gold`, voz `broadcast`.
- `channels/canal_principal.json` — tema `canal_principal`,
  preset `opus_punch`, voz `clean`, glossário inicial.
- `channels/paula_simples.json` — voz limpa, sem música/SFX,
  câmera híbrida e legendas contidas.
- `channels/paula_full.json` — B-roll denso, câmera híbrida,
  música/SFX e legendas frequentes sobre B-roll.
- `channels/dark_channel.json` — `hide_v1`, B-roll `full_cover`,
  sem câmera/gráficos, legendas a cada 45 s.
- `channels/tech_demo.json` — gráficos técnicos e câmera semântica.
- `channels/news_rapido.json` — ritmo rápido, câmera híbrida e
  cards de identidade.
- `channels/aula_limpa.json` — só voz `broadcast`, sem música/SFX.

Os JSONs são espelhos dos presets embutidos em
`vf_core.profiles` (paridade verificada por teste) e podem ser
copiados para `channel_profile.json` na pasta do projeto.

## Herança via `JobState` (barramento)

Passe `channel_profile` uma única vez (`cut_analyze`/`cut_export`);
ele é gravado em `JobState.channel_profile` e herdado pelos MCPs
seguintes sem repetição: `vf-broll` (durações de slot e
`local_broll_dir`), `vf-audio` (`voice_polish`/`ducking_mode`),
`vf-motion` (tema), `vf-captions` (preset/tema e
`caption_size`/`caption_position` quando não informados) e
`vf-shorts` (`speaker_x_hint`). Valor
explícito na chamada sempre vence o perfil; job antigo sem o
campo mantém os defaults. Após revisão de B-roll,
`broll_apply_review(..., refresh_downstream=True)` recalcula
áudio/legendas via `vf_core.refresh_downstream_stages`
(`vf-core refresh-downstream <job_state>`), sem imports entre
pacotes irmãos.
````

## File: recipes/decupar.md
````markdown
# Decupar — `/decupar`

Receita enxuta de decupagem (somente `vf-cut`), em modo `2b` Kdenlive-first
e sem MP4 automático.

Reuso global (antes de decupar): rode `vf-core cache-status <video>`
(ou `cut_reuse_or_status`) — havendo decupagem verificada no
`_vf_cache/` do vídeo, clone direto via `vf-core clone-base-job`
(**zero re-execução de Whisper**; um Whisper só por vídeo entre
todos os projetos); só rode o `vf-cut` completo sem cache ou
para ajuste pedido na decupagem.

Depois do export, gere o roteiro com `vf-core script <job_state>`.

## Ativação

Digite `/decupar` ou peça *"decupa o vídeo na pasta raiz"*.

## Fluxo

1. Localize o vídeo na pasta raiz (se houver mais de um, pergunte qual —
   única pergunta desta receita) e crie `decupar_out/`.
2. `cut_health` → `cut_analyze` (auto-glossário `sample_only=True` se o
   usuário não passou glossário — já devolve `post_glossary_candidates`;
   **no máximo 2 passadas de ASR**) → `cut_transcript` (ler 100%) →
   `cut_plan(..., auto_apply_safe_actions=True)` (resolver gates +
   `verify_audio=True` até
   `verify_passed == true`; com `align_scope="all_kept"` no plano
   final; `update_mode="replace"` para lista
   completa, `"merge"` apenas com `add_*` / `verify_audio=True`) →
   `cut_export(targets=["kdenlive"], output_dir="decupar_out")`.
   Passe `channel_profile` 1 vez no analyze/export (herdado via
   `JobState`) e use `cut_locate_phrase` para trims cirúrgicos.
3. Confira `*_job_state.json`, `*_base_timeline.json`,
   `*_edited_transcript.json` e `0` `.mp4` gerados. Opcionalmente,
   rode `vf-core scene-map <job_state>` 1 vez para alimentar as
   etapas seguintes com o mapa de cena.

## Entrega

Mostre o `job_state_path`, os caminhos dos arquivos da Etapa 2 e pergunte
somente no final se o usuário quer render opt-in via `cut_export`/render
do MCP. As etapas seguintes (`/youtube`, `/shorts`, `/teste-completo`)
continuam a partir deste job.

## Organização final

Rode `vf-core organize-output <pasta-do-projeto>`: a raiz mantém
apenas `.kdenlive` (e `.mp4` opt-in) finais e, ao lado de cada
`.kdenlive`, o sidecar `<projeto>.kdenlive.ass` de legendas
(nunca movê-lo para `_dados/`); todo o restante vive em `_dados/`. Inspecione visualmente o `_dados/relatorios/qa_contact_sheet.png`
antes do relatório. Para o cache compartilhado, `vf-cut reuse-or-status <video>`
e `vf-core cache-status <video>` mostram o reuso sem rodar Whisper de novo;
rode `vf-core cache-prune <dir-do-cache>` para expirar entradas
antigas/excedentes do `_vf_cache/`.

## Cache compartilhado

`vf-core clone-base-job <video> <out> --channel-profile ...` sem
`--aggressiveness`/`--cut-mode` auto-seleciona a base verificada mais
recente do `_vf_cache/` e herda `scene_map.json` e `text_corrections`
do cache; `vf-core clean-cache <pasta>` funciona direto na raiz com
`_dados/`; `vf-core melt-path` mostra o melt ativo.
````

## File: vf-captions/src/vf_captions/presets.py
````python
"""Caption style presets for 16:9 and 9:16 Kdenlive projects."""
⋮----
ASS_COLOR_PATTERN = r"^&H[0-9A-Fa-f]{8}$"
⋮----
class CaptionStylePreset(BaseModel)
⋮----
model_config = ConfigDict(extra="forbid", frozen=True)
⋮----
name: str = Field(min_length=1)
orientation: Literal["16:9", "9:16"]
width: int = Field(gt=0)
height: int = Field(gt=0)
font_name: str = Field(min_length=1)
font_size: int = Field(gt=0)
bold: bool = False
uppercase: bool = False
primary_ass_color: str = Field(pattern=ASS_COLOR_PATTERN)
active_ass_color: str = Field(pattern=ASS_COLOR_PATTERN)
outline_ass_color: str = Field(
back_ass_color: str = Field(
active_scale_pct: int = Field(default=108, ge=100, le=120)
animate_pop: bool = True
description: str = ""
font_fallbacks: tuple[str, ...] = ()
border_style: int = Field(default=1, ge=1, le=3)
outline: float = Field(default=2.0, ge=0.0)
shadow: float = Field(default=1.0, ge=0.0)
alignment: int = Field(default=2, ge=1, le=9)
margin_v: int = Field(default=76, ge=0)
margin_l: int = Field(default=140, ge=0)
margin_r: int = Field(default=140, ge=0)
max_words_per_line: int = Field(default=6, gt=0)
max_lines: int = Field(default=2, gt=0)
max_chars_per_line: int = Field(default=42, gt=0)
⋮----
PRESETS: dict[str, CaptionStylePreset] = {
⋮----
portrait = orientation == "9:16"
⋮----
max_lines = 1
outline = min(float(outline), 6.0)
active_scale = 100
⋮----
active_scale = min(int(active_scale), 106)
⋮----
ELEGANT_PRESETS: dict[
⋮----
CAPTION_SIZE_SCALES: dict[CaptionSize, float] = {
⋮----
"""Scale a preset for a caption size and vertical position.

    ``pequena``/``bottom`` returns the preset untouched (name
    included, 100% compatible); other combinations scale font,
    outline and line budgets proportionally and suffix the ASS
    style name deterministically as ``{name}_{size}_{position}``.
    """
⋮----
portrait = preset.orientation == "9:16"
update: dict[str, object] = {
⋮----
"""Recolor the active word and prefer the theme caption font."""
fallbacks = [theme.caption_font] + [
⋮----
orientation: Literal["16:9", "9:16"] = (
⋮----
preset_name = (
elegant = ELEGANT_PRESETS.get(preset_name)
⋮----
presets: list[CaptionStylePreset] = []
⋮----
_FONT_ALIASES = {
⋮----
def _font_roots() -> list[Path]
⋮----
home = Path.home()
⋮----
@lru_cache(maxsize=1)
def _installed_font_keys() -> frozenset[str]
⋮----
keys: set[str] = set()
⋮----
def _font_available(name: str, installed: Collection[str]) -> bool
⋮----
key = name.casefold().replace(" ", "").replace("-", "")
aliases = _FONT_ALIASES.get(key, (key,))
⋮----
installed = _installed_font_keys()
⋮----
def preset_fonts_status() -> dict[str, bool]
⋮----
names = {
````

## File: vf-motion/src/vf_motion/subject_matte.py
````python
"""Presenter foreground alpha extraction for text-behind effects."""
⋮----
_MODEL_FILENAME = "u2net_human_seg.onnx"
⋮----
def _model_cache_path() -> Path
⋮----
env_home = os.environ.get("U2NET_HOME")
⋮----
SegmentFrameFn = Callable[[np.ndarray], Any]
⋮----
def _rembg_available() -> bool
⋮----
extra_paths = [
⋮----
def matte_model_cached() -> bool
⋮----
"""True when the u2net_human_seg weights are already on disk."""
⋮----
def _create_session() -> Any
⋮----
executor = ThreadPoolExecutor(max_workers=1)
⋮----
session = executor.submit(_create_session).result(
⋮----
def segment(frame_rgb: np.ndarray) -> np.ndarray
⋮----
result = rembg.remove(
⋮----
def _result_to_alpha(result: Any) -> np.ndarray
⋮----
array = np.asarray(image.convert("RGBA"))
⋮----
array = np.asarray(result.convert("RGBA"))
⋮----
array = np.asarray(result)
⋮----
seg_height = max(
⋮----
original_shape = (rgb.shape[0], rgb.shape[1])
⋮----
alpha = np.asarray(
⋮----
alpha_image = Image.fromarray(alpha).filter(
alpha = np.asarray(alpha_image)
⋮----
def _write_worker_status(status_path: Path, payload: dict[str, Any]) -> None
⋮----
"""Estimate the face vertical band ``(top, bottom)`` fractions.

    Samples a few frames in ``[start_sec, end_sec]``; uses Haar
    faces when OpenCV is installed, otherwise a skin-tone row
    heuristic over ffmpeg-extracted frames. Returns ``(0.0, 0.0)``
    when no face/skin band is found (caller falls back safely).
    """
source = Path(video_path).expanduser()
⋮----
sample_times = [
⋮----
cv2 = None  # type: ignore[assignment]
⋮----
cascade = cv2.CascadeClassifier(
capture = cv2.VideoCapture(str(source))
top_frac = 1.0
bottom_frac = 0.0
found = False
⋮----
height = frame.shape[0]
gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
faces = cascade.detectMultiScale(
⋮----
top_frac = min(top_frac, float(y) / height)
bottom_frac = max(
found = True
⋮----
except Exception:  # noqa: BLE001 - detection is best-effort
⋮----
# Fallback: skin-tone row density over extracted frames.
⋮----
except Exception:  # noqa: BLE001
⋮----
frames_dir = Path(raw)
⋮----
frame_path = frames_dir / f"f{idx}.png"
⋮----
except Exception:  # noqa: BLE001 - best-effort sampling
⋮----
ycbcr = np.asarray(
⋮----
cb = ycbcr[:, :, 1]
cr = ycbcr[:, :, 2]
skin = (
row_frac = skin.mean(axis=1)
rows = [
⋮----
top_frac = min(top_frac, rows[0] / height)
⋮----
def _matte_worker_main(argv: list[str]) -> int
⋮----
"""Subprocess worker: segment frames with rembg, one alpha PNG each."""
parser = argparse.ArgumentParser(prog="vf_motion.subject_matte")
⋮----
args = parser.parse_args(argv)
frames_dir = Path(args.frames_dir)
alphas_dir = Path(args.alphas_dir)
status_path = Path(args.status_file)
⋮----
frame_files = sorted(frames_dir.glob("frame*.png"))
⋮----
session = rembg.new_session("u2net_human_seg")
⋮----
rgb = np.asarray(image.convert("RGB"))
seg_rgb = _downscale_rgb(rgb, int(args.max_width))
⋮----
alpha = _normalize_alpha(
⋮----
"""Report matte availability/cache without ever downloading weights."""
rembg_ok = importlib.util.find_spec("rembg") is not None
onnx_ok = importlib.util.find_spec("onnxruntime") is not None
model_path = _model_cache_path()
model_cached = model_path.is_file()
deps_ok = bool(rembg_ok and onnx_ok)
payload: dict[str, Any] = {
⋮----
def _smoke() -> np.ndarray
⋮----
segment = _default_segment_fn()
frame = np.zeros((64, 64, 3), dtype=np.uint8)
⋮----
alpha = executor.submit(_smoke).result(timeout=float(timeout_sec))
⋮----
except Exception as exc:  # noqa: BLE001 - reported, not raised
⋮----
def _normalize_alpha(raw: Any, shape: tuple[int, int]) -> np.ndarray
⋮----
array = np.asarray(raw)
⋮----
array = array[:, :, 3]
⋮----
array = array[:, :, 0]
⋮----
image = Image.fromarray(array.astype(np.uint8))
image = image.resize(
array = np.asarray(image)
⋮----
scaled = np.clip(array.astype(np.float64), 0.0, 1.0)
array = (scaled * 255).astype(np.uint8)
⋮----
work_root = rgba_dir.parent / "matte_worker"
frames_dir = work_root / "frames"
alphas_dir = work_root / "alphas"
⋮----
status_path = work_root / "status.json"
command = [
⋮----
popen_kwargs: dict[str, Any] = {
⋮----
process = subprocess.Popen(command, **popen_kwargs)
started = time.monotonic()
⋮----
now = time.monotonic()
⋮----
stage = ""
current = 0
⋮----
status = json.loads(
⋮----
stage = str(status.get("stage") or "")
current = int(status.get("current") or 0)
⋮----
stderr_text = ""
⋮----
stderr_text = (stderr_bytes or b"").decode(
⋮----
alpha_path = alphas_dir / f"frame{index:06d}.png"
⋮----
alpha = np.asarray(alpha_image.convert("L"))
rgba = _compose_rgba(rgb, alpha, feather_px)
⋮----
seg_rgb = _downscale_rgb(rgb, matte_max_width)
⋮----
probe = probe_media(temporary)
⋮----
"""Render only [start, start+duration] of the presenter with alpha."""
⋮----
source = Path(source_video).expanduser()
⋮----
effective_fps = min(int(fps), 30)
expected_frames = max(1, int(round(duration_sec * effective_fps)))
budget = (
deadline = time.monotonic() + budget
⋮----
segment = segment_frame_fn
dest = Path(output_webm).expanduser()
⋮----
dest = dest.with_suffix(".webm")
⋮----
progress = TaskProgress(
⋮----
def _remaining() -> float
⋮----
remaining = deadline - time.monotonic()
⋮----
temporary = dest.with_name(
⋮----
ffmpeg = find_ffmpeg()
⋮----
work_dir = Path(raw_dir)
frames_dir = work_dir / "frames"
rgba_dir = work_dir / "rgba"
⋮----
frame_files = _extract_frames(
⋮----
def _segment_bounds(segment: Any) -> tuple[float, float] | None
⋮----
getter = segment.get
⋮----
getter = lambda key: getattr(segment, key, None)  # noqa: E731
⋮----
start = float(getter("source_start_sec"))
end = float(getter("source_end_sec"))
⋮----
"""Matte the presenter by stitching real BaseTimeline source segments.

    ``source_segments`` comes from
    ``vf_core.envelope.map_edited_window_to_source``; frames are
    extracted per segment in order, so the alpha track stays frame
    synchronized with the edited (mode ``2b``) timeline across cuts.
    """
⋮----
bounds = [
total_duration = sum(end - start for start, end in bounds)
⋮----
expected_frames = max(
⋮----
frame_files: list[Path] = []
````

## File: vf-shorts/src/vf_shorts/models.py
````python
"""Pydantic contracts for vf-shorts."""
⋮----
ShortLayout = Literal[
⋮----
class ShortHookCandidate(BaseModel)
⋮----
model_config = ConfigDict(extra="forbid")
⋮----
start_sec: float = Field(ge=0.0)
end_sec: float = Field(gt=0.0)
duration_sec: float = Field(gt=0.0)
score: float = 0.0
text: str = ""
recommended_layout: ShortLayout = "full_face"
signals: list[str] = Field(default_factory=list)
has_face_ratio: float | None = Field(
pip_corner_ratio: float | None = Field(
screen_recording_ratio: float | None = Field(
framing_warning: str = ""
⋮----
@model_validator(mode="after")
    def _check_bounds(self) -> ShortHookCandidate
⋮----
class FaceTrackPoint(BaseModel)
⋮----
time_sec: float = Field(ge=0.0)
cx: float = Field(ge=0.0, le=1.0)
cy: float = Field(ge=0.0, le=1.0)
bw: float = Field(default=0.0, ge=0.0, le=1.0)
bh: float = Field(default=0.0, ge=0.0, le=1.0)
in_corner: bool = False
detected: bool = True
⋮----
class ShortCreateResult(BaseModel)
⋮----
short_name: str = ""
output_dir: str = ""
kdenlive_path: str = ""
job_state_path: str = ""
base_timeline_path: str = ""
edited_transcript_path: str = ""
layout: ShortLayout = "full_face"
start_sec: float = Field(default=0.0, ge=0.0)
end_sec: float = Field(default=0.0, ge=0.0)
duration_sec: float = Field(default=0.0, ge=0.0)
width: int = Field(default=1080, gt=0)
height: int = Field(default=1920, gt=0)
face_points: int = Field(default=0, ge=0)
subtitle_ass_path: str = ""
tracking_method: str = ""
speaker_cx_median: float = Field(default=0.5, ge=0.0, le=1.0)
qa_sheet_path: str = ""
upload_md_path: str = ""
segment_tracking: list[dict[str, Any]] = Field(
recommended_caption_size: str = "grande"
recommended_caption_position: str = "lower_third"
bottom_media_repeat_factor: float = Field(default=0.0, ge=0.0)
warnings: list[str] = Field(default_factory=list)
````

## File: vf-audio/src/vf_audio/cues.py
````python
"""Deterministic music-bed and SFX cue suggestion from timeline signals."""
⋮----
_NUMBER_RE = re.compile(r"\d")
_EDITORIAL_TERMS = {
⋮----
BASIC_SFX_CATEGORIES: tuple[SfxCategory, ...] = (
⋮----
SFX_TAXONOMY: dict[SfxCategory, dict[str, Any]] = {
⋮----
"""SFX anchors on real screen changes from the motion manifest."""
⋮----
anchors: list[tuple[float, float, SfxCategory, str, list[str]]] = []
last_end: float | None = None
⋮----
meta = asset.meta or {}
start = float(asset.start_sec)
template = str(meta.get("template") or "")
⋮----
category: SfxCategory = "whoosh" if basic_only else "shutter"
reason = "motion_perspective"
⋮----
category = "hit"
reason = "motion_kpi"
⋮----
category = "pop"
reason = "motion_graphic"
⋮----
category = "click"
⋮----
end_sec = float(asset.end_sec)
last_end = end_sec if last_end is None else max(last_end, end_sec)
fx_items = (motion_manifest.meta or {}).get("v1_camera_fx")
⋮----
effect = str(item.get("effect") or "")
⋮----
def _sentence_text(sentence: EditedSentence) -> str
⋮----
payload = json.loads(
⋮----
moments = payload.get("selected_moments")
⋮----
start = float(moment.get("start_sec", -1.0))
⋮----
chunks = payload.get("chunks")
⋮----
first = chunks[0]
⋮----
start = float(first.get("start_sec", -1.0))
⋮----
start = -1.0
⋮----
"""Approved V3 (z 15..25) windows that suppress B-roll."""
⋮----
windows: list[tuple[float, float]] = []
⋮----
"""Start of the largest free segment >= 2.0 s, or None."""
segments: list[tuple[float, float]] = [(start, end)]
⋮----
remaining: list[tuple[float, float]] = []
⋮----
segments = remaining
⋮----
kept = [seg for seg in segments if seg[1] - seg[0] >= 2.0]
⋮----
"""Suggest one music bed plus spaced SFX cues from timeline signals.

    With ``basic_only=True`` (default) SFX use only whoosh/click/pop/
    hit. When B-roll/motion manifests contain approved events, cues
    land exclusively on real visual-change anchors (never invented
    midpoints) and events before 0.5 s are ignored unless a V2/V3
    overlay actually starts there.
    """
⋮----
duration = float(transcript.edited_duration_sec)
⋮----
music = AudioCueSuggestion(
effective_max_sfx = max_sfx
last_broll_end: float | None = None
⋮----
proportional = max(4, min(16, int(duration // 45)))
effective_max_sfx = (
⋮----
ends = [
last_broll_end = max(ends) if ends else None
⋮----
sentences = sorted(
⋮----
text = _sentence_text(sentence)
start = float(sentence.edited_start_sec)
⋮----
tokens = {
⋮----
v3_windows = occupancy.intervals(tracks=("V3",))
⋮----
allowed_windows = [
⋮----
v3_windows = subtract_windows(v3_windows, allowed_windows)
⋮----
v3_windows = _v3_suppression_windows(motion_manifest)
⋮----
anchor_start = _free_segment_start(
⋮----
video_track = next(
⋮----
fps_num = base_timeline.profile.fps_num
fps_den = base_timeline.profile.fps_den
⋮----
moment = clip.timeline_in_frame * fps_den / fps_num
⋮----
# Uniform distribution: one cue per equal bucket across the whole
# timeline, so late buckets are never starved by dense early anchors.
# With visual manifests present, buckets without a real anchor
# stay empty: SFX only where the screen actually changes.
visual_starts: set[float] = set()
has_visual_events = False
⋮----
has_visual_events = True
⋮----
_visual_reasons = {
valid_anchors = [
accepted: list[tuple[float, float, SfxCategory, str, list[str]]] = []
fallback_categories: tuple[SfxCategory, ...] = (
⋮----
bucket_start = duration * bucket / effective_max_sfx
bucket_end = duration * (bucket + 1) / effective_max_sfx
in_bucket = [
def _bucket_rank(item: tuple) -> int
⋮----
reason = str(item[3])
⋮----
chosen: tuple[float, float, SfxCategory, str, list[str]] | None = None
⋮----
chosen = anchor
⋮----
midpoint = (bucket_start + bucket_end) / 2.0
⋮----
midpoint = max(
⋮----
chosen = (
⋮----
sfx_cues = [
````

## File: vf-audio/src/vf_audio/dialogue.py
````python
"""Dialogue loudness measurement for mode 2b without rendering video."""
⋮----
def _skipped_result() -> dict[str, Any]
⋮----
list_path = work_dir / "concat.txt"
lines = [
⋮----
"""Extract up to 16 A1 clips (with internal silences) in one spawn."""
inputs: list[str] = [ffmpeg, "-y", "-i", str(source)]
segments: list[tuple[int, float | None, float]] = []
cursor_frame = batch[0].timeline_in_frame
gap_input = 1
⋮----
gap_frames = clip.timeline_in_frame - cursor_frame
⋮----
gap_sec = gap_frames * fps_den / fps_num
silence_path = work_dir / f"batchgap{gap_position}.wav"
⋮----
start_sec = clip.source_in_frame * fps_den / fps_num
end_sec = start_sec + clip.duration_frames * fps_den / fps_num
⋮----
cursor_frame = clip.timeline_in_frame + clip.duration_frames
graph_parts: list[str] = []
⋮----
command = [
⋮----
"""Extract up to 16 (start, duration) slices in one ffmpeg spawn."""
⋮----
"""Measure A1 dialogue loudness and return a safe clamped gain."""
audio_track = next(
⋮----
source = Path(base_timeline.source_video).expanduser()
⋮----
source = (Path.cwd() / source).resolve()
⋮----
probe = probe_media(source)
⋮----
profile = base_timeline.profile
segments: list[tuple[float, float]] = []
remaining = float(max_sample_sec)
⋮----
take_frames = min(
take_sec = take_frames * profile.fps_den / profile.fps_num
start_sec = (
⋮----
ffmpeg = find_ffmpeg()
⋮----
work_dir = Path(raw_dir)
parts: list[Path] = []
⋮----
group = segments[group_start : group_start + 16]
part = work_dir / f"group{group_start // 16}.wav"
⋮----
combined = _concat_segments(
⋮----
raw_gain = target_lufs - measured_lufs
peak_headroom = true_peak_cap_dbtp - true_peak_dbtp
applied_gain_db = round(
⋮----
def _write_silence(dest: Path, *, duration_sec: float) -> None
⋮----
total_samples = max(0, int(round(duration_sec * 48000)))
chunk_seconds = 1.0
chunk = b"\x00\x00" * int(48000 * chunk_seconds * 2)
⋮----
remaining = total_samples
⋮----
take = min(remaining, 48000)
frames_to_write = chunk if take == 48000 else b"\x00\x00" * take * 2
⋮----
"""Stitch the full A1 audio in frame sync and normalize it.

    Every A1 clip is extracted (audio only, stereo 48 kHz) at its exact
    source position, gaps become exact silence, the parts are
    concatenated and normalized with the two-pass loudnorm to
    ``target_lufs`` / ``true_peak_dbtp`` written atomically to dest.
    """
⋮----
source_probe = probe_media(source)
⋮----
clips = sorted(
expected_frames = max(
expected_duration = (
dest = Path(dest_wav_path).expanduser()
⋮----
dest = dest.with_suffix(".wav")
⋮----
_cache_path: Path | None = None
⋮----
_fingerprint = compute_video_fingerprint(source)
_timeline_key = hashlib.sha256(
_cache_path = audio_cache_path(
except Exception:  # noqa: BLE001 - cache is best-effort
_cache_path = None
⋮----
_cached_probe = probe_media(_cache_path)
⋮----
_cached_probe = None
⋮----
_sidecar = _cache_path.with_suffix(".json")
_measured: float | None = None
_measured_tp: float | None = None
⋮----
_meta = json.loads(
_measured = _meta.get("measured_lufs")
_measured_tp = _meta.get("true_peak_dbtp")
⋮----
_measured = None
⋮----
_final_probe = probe_media(dest)
⋮----
total_timeout = (
deadline = time.monotonic() + total_timeout
progress = TaskProgress(
⋮----
def _remaining() -> float
⋮----
remaining = deadline - time.monotonic()
⋮----
temporary = dest.with_name(
⋮----
cursor_frame = 0
batch_start = 0
⋮----
batch = clips[batch_start : batch_start + 16]
gap_frames = batch[0].timeline_in_frame - cursor_frame
⋮----
silence = work_dir / f"silence{batch_start}.wav"
⋮----
clip = batch[0]
part = work_dir / f"part{batch_start}.wav"
⋮----
part = _extract_batch(
⋮----
cursor_frame = (
⋮----
stitched = _concat_segments(
⋮----
polish_graphs = {
polish_graph = ""
⋮----
polish_graph = polish_graphs[voice_polish]
# Fused polish+loudnorm via the shared core implementation:
# the polish graph runs inside both loudnorm passes as
# pre_filter (no intermediate polished.wav round-trip and
# no manual loudnorm stderr JSON parsing here).
⋮----
probe = probe_media(temporary)
⋮----
final_probe = probe_media(dest)
````

## File: vf-motion/src/vf_motion/camera_fx.py
````python
"""Camera effects on the main ``V1`` track, synced to spoken content."""
⋮----
PUNCH_IN_INTENSITY = 1.14
ZOOM_IN_END_SCALE = 1.12
DRIFT_PAN_SCALE = 1.06
⋮----
_PIVOT_PHRASES = (
_CLOSING_MARKERS = (
_METRIC_UNIT_RE = re.compile(
_MIN_SEMANTIC_SCORE = 2.5
⋮----
rect_w = max(2, int(round(width * scale)))
rect_h = max(2, int(round(height * scale)))
⋮----
def _dedupe_sorted(keyframes: list[dict[str, Any]]) -> list[dict[str, Any]]
⋮----
by_offset: dict[int, dict[str, Any]] = {}
⋮----
"""Build scale keyframes (offsets relative to the fx window start)."""
duration = max(1, int(duration_frames))
last = duration - 1
⋮----
def sample(scale_at: Any, count: int = 9) -> list[dict[str, Any]]
⋮----
points: list[dict[str, Any]] = []
steps = max(2, min(count, duration))
⋮----
offset = (
frac = offset / last if last > 0 else 1.0
⋮----
points = [
steps = max(2, min(9, last))
⋮----
offset = 1 + int(round(step * (last - 1) / (steps - 1))) if steps > 1 else last
frac = (offset - 1) / max(1, last - 1)
⋮----
points = []
⋮----
offset = int(round(step * (last - 1) / (steps - 1))) if steps > 1 else last - 1
frac = offset / max(1, last - 1)
⋮----
ramp = max(1, min(duration // 3, int(round(duration * 0.12)) or 1))
⋮----
rect_w = max(2, int(round(width * DRIFT_PAN_SCALE)))
slack = max(0, rect_w - width)
⋮----
steps = max(2, min(9, duration))
⋮----
ramp = max(
⋮----
steps = max(2, min(7, duration))
⋮----
_fold = fold_text
⋮----
def _sentence_text(sentence: EditedSentence) -> str
⋮----
windows: list[tuple[float, float]] = []
⋮----
"""Snap fx edges to nearest V1 cut within 0.25 s.

    Each edge snap is rejected individually when it would make
    the interval intersect ``blocked_windows``, exceed
    ``duration_sec``, or shrink below 1.0 s; the original edge
    is kept in that case.
    """
profile = getattr(base_timeline, "profile", None)
fps_num = int(getattr(profile, "fps_num", 0) or 0)
fps_den = int(getattr(profile, "fps_den", 0) or 1)
⋮----
fps = fps_num / fps_den
boundaries: set[float] = {0.0}
⋮----
start = clip.timeline_in_frame / fps
⋮----
def snap(value: float) -> float
⋮----
nearest = min(boundaries, key=lambda b: abs(b - value))
⋮----
def _snap_ok(start: float, end: float) -> bool
⋮----
snapped: list[CameraFxSuggestion] = []
⋮----
orig_start = float(suggestion.start_sec)
orig_end = float(suggestion.end_sec)
cand_start = snap(orig_start)
new_start = (
cand_end = snap(orig_end)
new_end = (
⋮----
def _word_count(folded: str) -> int
⋮----
"""Suggest V1 camera effects on semantic emphasis (default).

    Triggers (score >= 2.5): hook opening (< 15 s, snap_zoom_in
    3.5), explicit contrast pivot (jump_punch_in 3.2), metric with
    a real unit (jump_punch_in 3.0), direct question with >= 4 words
    (punch_in 2.8) and final closing/CTA (zoom_out 3.0). Generic
    speech and isolated numbers never trigger. Hybrid/cadence modes
    add periodic fills (~18 s) in free stretches. Windows covered by
    approved B-roll (V2) or motion graphics (V3) are avoided.
    """
duration = float(transcript.edited_duration_sec)
⋮----
quota = max(3, min(10, int(duration // 75)))
⋮----
quota = int(max_effects)
⋮----
sentences = sorted(
⋮----
blocked_windows = _manifest_windows(broll_manifest) + _manifest_windows(
⋮----
blocked_windows = blocked_windows + occupancy.intervals(
except Exception:  # noqa: BLE001 - occupancy is best-effort
⋮----
fill_effects: tuple[CameraFxKind, ...] = (
⋮----
def usable(start: float, end: float) -> bool
⋮----
end = min(end, duration)
⋮----
candidates: list[
⋮----
last_index = len(sentences) - 1
⋮----
text = _sentence_text(sentence)
folded = _fold(text)
start = float(sentence.edited_start_sec)
end = float(sentence.edited_end_sec)
pivot = next(
⋮----
is_closing = index == last_index or any(
⋮----
# Chronological greedy pass: earlier (then higher-score) candidates
# win; min_gap and V2/V3 coverage prune the rest.
⋮----
suggestions: list[CameraFxSuggestion] = []
last_start: float | None = None
⋮----
last_start = float(start)
⋮----
selected = suggestions[:quota]
⋮----
selected = _cadence_fill(
⋮----
selected = _snap_to_v1_boundaries(
⋮----
"""Fill free stretches every ~18 s without repeating effects."""
⋮----
occupied = sorted(
free: list[tuple[float, float]] = []
cursor = 0.0
⋮----
cursor = max(cursor, win_end)
⋮----
result = list(selected)
last_effect = result[-1].effect if result else None
⋮----
at = free_start + 18.0
⋮----
effect = next(
⋮----
last_effect = effect
⋮----
# Enforce zero consecutive repeats after sorting (semantic picks
# may sit between fills): reassign fill effects when colliding.
⋮----
replacement = next(
````

## File: vf-motion/src/vf_motion/templates.py
````python
"""Deterministic offline HTML/CSS/JS templates with a virtual clock."""
⋮----
_COLOR_RE = re.compile(r"^#[0-9A-Fa-f]{6}$")
⋮----
_BASE_CSS = """
⋮----
_COMMON_JS = """
⋮----
def _esc(value: Any) -> str
⋮----
def _safe_color(value: Any) -> str
⋮----
text = str(value or "")
⋮----
_RGBA_RE = re.compile(
_FONT_RE = re.compile(r"^[A-Za-z0-9 ,\-']+$")
⋮----
def _accent_for(params: dict[str, Any], theme: BrandTheme | None) -> str
⋮----
raw = params.get("accent_color")
⋮----
def _theme_css(theme: BrandTheme) -> str
⋮----
bg = theme.bg_rgba if _RGBA_RE.match(theme.bg_rgba) else "rgba(15, 23, 42, 0.94)"
_alpha_match = re.search(r",\s*([0-9.]+)\s*\)$", bg)
⋮----
bg = "rgba(15, 23, 42, 0.94)"
border = (
font = (
⋮----
def _number(value: Any, default: float = 0.0) -> float
⋮----
parsed = float(value)
⋮----
_PORTRAIT_CSS = """
⋮----
_DOCK_CLASSES = {
⋮----
portrait = height > width
stage_class = "stage portrait" if portrait else "stage"
dock_class = _DOCK_CLASSES.get(str(dock or "auto").casefold())
⋮----
stage_class = f"{stage_class} {dock_class}"
extra_css = _PORTRAIT_CSS if portrait else ""
⋮----
def _kpi_counter(params: dict[str, Any], theme: BrandTheme | None = None) -> tuple[str, str]
⋮----
value_from = _number(params.get("value_from"), 0.0)
value_to = _number(params.get("value_to"), 0.0)
accent = _accent_for(params, theme)
decimals = 0 if float(value_to).is_integer() else 2
body = (
script = (
⋮----
def _bar_chart(params: dict[str, Any], theme: BrandTheme | None = None) -> tuple[str, str]
⋮----
bars = params.get("bars")
⋮----
cleaned: list[dict[str, Any]] = []
maximum = 0.0
⋮----
value = _number(bar.get("value"), 0.0)
maximum = max(maximum, abs(value))
⋮----
rows = ""
⋮----
pct = (abs(bar["value"]) / maximum * 100.0) if maximum > 0 else 0.0
⋮----
def _news_card(params: dict[str, Any], theme: BrandTheme | None = None) -> tuple[str, str]
⋮----
source_text = str(params.get("source", "") or "")
⋮----
def _kinetic_title(params: dict[str, Any], theme: BrandTheme | None = None) -> tuple[str, str]
⋮----
position = str(params.get("position") or "")
⋮----
position = ""
⋮----
def _callout_box(params: dict[str, Any], theme: BrandTheme | None = None) -> tuple[str, str]
⋮----
position = str(params.get("position") or "top_right")
⋮----
position = "top_right"
badge_text = str(params.get("badge", "") or "")
⋮----
points = params.get("points")
⋮----
secondary = theme.secondary_color if theme else "#22D3EE"
cleaned: list[tuple[str, float]] = []
⋮----
values = [value for _label, value in cleaned]
⋮----
span = (high - low) or 1.0
⋮----
coords: list[tuple[float, float]] = []
⋮----
x = pad + index * (width_vb - 2 * pad) / (len(cleaned) - 1)
y = height_vb - pad - ((value - low) / span) * (height_vb - 2 * pad)
⋮----
polyline_points = " ".join(f"{x:.1f},{y:.1f}" for x, y in coords)
elements = ""
⋮----
slices = params.get("slices")
⋮----
total = 0.0
⋮----
value = max(0.0, _number(item.get("value")))
⋮----
palette = [accent, secondary, "#FACC15", "#EC4899", "#A3E635"]
⋮----
circumference = 2 * _math.pi * 130
arcs = ""
legend = ""
start_frac = 0.0
⋮----
frac = item["value"] / total if total else 0.0
raw_color = item["color"]
color = (
dash = max(0.0, frac * circumference - 6)
offset = circumference * 0.25 - start_frac * circumference
⋮----
winner = str(params.get("winner") or "right")
⋮----
winner = "none"
rows_data = params.get("rows")
⋮----
left_cls = ' class="win"' if winner == "left" else ""
right_cls = ' class="win"' if winner == "right" else ""
⋮----
steps = params.get("steps")
⋮----
blocks = ""
⋮----
alt = " alt" if index % 2 else ""
⋮----
quote_raw = str(params.get("quote", "") or "")
⋮----
cut = quote_raw[:220]
boundary = cut.rfind(" ")
quote_text = (cut[:boundary] if boundary > 0 else cut) + "\u2026"
⋮----
quote_text = quote_raw
⋮----
quote_px = 44
⋮----
quote_px = 38
⋮----
quote_px = 34
parts = ['<div class="quote-wrap" id="quoteCard">']
kicker = str(params.get("kicker") or params.get("source") or "")
⋮----
author = str(params.get("author") or "")
⋮----
role = str(params.get("role") or "")
⋮----
body = "".join(parts)
⋮----
items = params.get("items")
⋮----
position = str(params.get("position") or "right")
⋮----
position = "right"
⋮----
def _code_lines(params: dict[str, Any]) -> list[str]
⋮----
lines = params.get("lines")
⋮----
code = str(params.get("code") or "")
⋮----
lines = _code_lines(params)
⋮----
highlight = {
⋮----
highlight = set()
⋮----
cls = "code-line hl" if (index + 1) in highlight else "code-line"
⋮----
title = str(params.get("title") or "")
language = str(params.get("language") or "")
head = ""
⋮----
head = (
⋮----
def _output_lines(params: dict[str, Any]) -> list[str]
⋮----
output = params.get("output")
⋮----
command = str(params.get("command") or "")
⋮----
lines = _output_lines(params)
⋮----
cls = "term-out first" if index == 0 else "term-out"
⋮----
nodes = params.get("nodes")
⋮----
total = len(nodes) * box_w + (len(nodes) - 1) * gap
start_x = max(20.0, (width_vb - total) / 2.0)
y = 60.0
parts = [
⋮----
x = start_x + index * (box_w + gap)
⋮----
sub = str(node.get("sub") or node.get("subtitle") or "")
⋮----
arrow_x1 = x + box_w
arrow_x2 = arrow_x1 + gap
mid_y = y + box_h / 2.0
⋮----
prompt = str(params.get("prompt") or params.get("text") or "")
⋮----
label = str(params.get("label") or "PROMPT")
badge = str(params.get("model") or params.get("badge") or "")
⋮----
_MIN_READABLE_FLOOR_SEC: dict[str, float] = {
_SKIP_WORD_KEYS = {"accent_color", "color"}
⋮----
def _count_param_words(value: Any) -> int
⋮----
"""Minimum on-screen time so the graphic text can be read."""
floor = _MIN_READABLE_FLOOR_SEC.get(str(template), 4.5)
words = _count_param_words(params or {})
by_words = min(12.0, round(words / 2.5 + 1.8, 1))
⋮----
TEMPLATE_SCREEN_ZONES: dict[str, str] = {
⋮----
def resolve_screen_zone(template: str, params: dict[str, Any] | None = None) -> str
⋮----
"""Effective screen zone for a template + params."""
values = params or {}
position = str(values.get("position") or "").casefold()
⋮----
"""Render one deterministic offline HTML template document."""
values: dict[str, Any] = dict(params or {})
brand_theme = load_brand_theme(
⋮----
render_template_html = render_template
⋮----
def list_templates() -> list[dict[str, Any]]
⋮----
"""List the 16 templates with required params and examples."""
````

## File: vf-shorts/src/vf_shorts/cli.py
````python
"""Command line interface for vf-shorts."""
⋮----
from .mcp_server import (  # noqa: E402
⋮----
def _print(payload: dict[str, Any]) -> int
⋮----
def main(argv: list[str] | None = None) -> int
⋮----
parser = argparse.ArgumentParser(prog="vf-shorts")
subparsers = parser.add_subparsers(dest="command", required=True)
⋮----
hooks_parser = subparsers.add_parser("suggest-hooks")
⋮----
create_parser = subparsers.add_parser("create")
⋮----
locate_parser = subparsers.add_parser("locate-phrase")
⋮----
render_parser = subparsers.add_parser("render")
⋮----
args = parser.parse_args(argv)
````

## File: vf-shorts/src/vf_shorts/mcp_server.py
````python
"""FastMCP server for 9:16 Shorts projects."""
⋮----
mcp = FastMCP("vf-shorts", version=__version__)
⋮----
_FIX_HINTS = {
⋮----
def _error_code(exc: Exception) -> str
⋮----
message = str(exc)
⋮----
def _tool_error(fn: Callable[..., Any], exc: Exception) -> dict[str, Any]
⋮----
code = _error_code(exc)
⋮----
def tool_guard(fn: Callable[..., Any]) -> Callable[..., Any]
⋮----
"""Guard delegating to ``vf_core.mcp_common.make_tool_guard``.

    Core formats ``{error_code, error}``; this thin wrapper enriches
    failures back to the shorts payload shape (``message`` +
    ``fix_hint`` from ``_FIX_HINTS``), preserving signatures.
    """
signature = inspect.signature(fn)
substring_codes = {
core_guarded = make_tool_guard(error_codes=substring_codes)(fn)
⋮----
@wraps(fn)
    def guarded(*args: Any, **kwargs: Any) -> dict[str, Any]
⋮----
result = core_guarded(*args, **kwargs)
⋮----
code = str(result.get("error_code") or "media_error")
⋮----
code = "media_error"
⋮----
return result  # type: ignore[return-value]
⋮----
guarded.__signature__ = signature  # type: ignore[attr-defined]
⋮----
def _health_payload() -> dict[str, Any]
⋮----
ffmpeg: str | None = None
ffprobe: str | None = None
nvenc_payload: dict[str, object] | None = None
⋮----
ffmpeg = find_ffmpeg()
⋮----
ffprobe = find_ffprobe()
⋮----
nvenc_payload = asdict(probe_nvenc())
⋮----
melt = find_melt()
opencv_version: str | None = None
⋮----
opencv_version = str(cv2.__version__)
⋮----
opencv_version = None
⋮----
def run_self_check() -> dict[str, Any]
⋮----
"""Return the health payload used by installers and setup_local."""
⋮----
loaded = load_job_transcript(job_state_path)
⋮----
job_path = Path(job_state_path).expanduser()
job = read_json_model(job_path, JobState)
raw = transcript_path or job.edited_transcript_path
⋮----
path = Path(raw).expanduser()
⋮----
path = job_path.parent / path
⋮----
video = Path(video_path).expanduser().resolve()
⋮----
@tool_guard
def shorts_health_impl(work_dir: str = "") -> dict[str, Any]
⋮----
"""Report FFmpeg, melt, NVENC, OpenCV and package versions."""
⋮----
@mcp.tool
def shorts_health(work_dir: str = "") -> dict[str, Any]
⋮----
"""Suggest viral hook windows for Shorts from the transcript."""
transcript = _load_transcript(
scene_map = None
⋮----
_job = read_json_model(
scene_map = load_scene_map(_job)
except Exception:  # noqa: BLE001 - scene_map is best-effort
⋮----
hooks = suggest_short_hooks(
⋮----
"""Create a 9:16 Short Kdenlive project without generating MP4."""
result = create_short_project(
⋮----
"""Locate a word/phrase in the job transcript exactly."""
⋮----
matches = locate_phrase(
⋮----
"""Render a Short .kdenlive to MP4 explicitly via melt."""
result = render_short_kdenlive(
⋮----
def main(argv: list[str] | None = None) -> int
⋮----
parser = argparse.ArgumentParser(prog="vf-shorts-mcp")
⋮----
args = parser.parse_args(argv)
⋮----
payload = run_self_check()
````

## File: vf-audio/src/vf_audio/models.py
````python
"""Pydantic contracts for vf-audio."""
⋮----
AudioKind = Literal["music", "sfx"]
VoicePolishPreset = Literal["off", "clean", "broadcast"]
DuckingMode = Literal["standard", "tight_adaptive"]
SfxCategory = Literal[
AudioProvider = Literal[
DialogueNormMode = Literal["auto", "track_gain", "normalized_wav"]
⋮----
class AudioCandidate(BaseModel)
⋮----
model_config = ConfigDict(extra="forbid")
⋮----
candidate_id: str = Field(min_length=1)
kind: AudioKind
provider: AudioProvider
title: str = ""
creator: str = ""
license: str = "unknown"
license_version: str = ""
license_safe: bool
attribution_required: bool = False
source_url: str = ""
download_url: str = ""
local_path: str = ""
duration_sec: float = Field(default=0.0, ge=0.0)
sample_rate: int = Field(default=0, ge=0)
channels: int = Field(default=0, ge=0)
query: str = ""
⋮----
class MusicPlacement(BaseModel)
⋮----
asset_id: str = Field(
candidate_id: str = ""
⋮----
start_sec: float = Field(default=0.0, ge=0.0)
end_sec: float = Field(default=0.0, ge=0.0)
loop: bool = True
base_gain_db: float = Field(default=-18.0, ge=-48.0, le=0.0)
duck_gain_db: float = Field(default=-30.0, ge=-54.0, le=-6.0)
fade_in_sec: float = Field(default=1.0, ge=0.0, le=5.0)
fade_out_sec: float = Field(default=1.5, ge=0.0, le=8.0)
approved: bool = True
⋮----
provider: str = "local"
⋮----
license: str = "local_curated"
⋮----
@model_validator(mode="after")
    def _check_bounds(self) -> MusicPlacement
⋮----
class SfxPlacement(BaseModel)
⋮----
asset_id: str = Field(pattern=r"^[a-zA-Z0-9_-]{1,64}$")
⋮----
at_sec: float = Field(ge=0.0)
⋮----
@model_validator(mode="before")
@classmethod
    def _apply_aliases(cls, data: Any) -> Any
⋮----
merged = dict(data)
⋮----
@model_validator(mode="after")
    def _check_path(self) -> SfxPlacement
max_duration_sec: float = Field(default=2.5, gt=0.05, le=15.0)
category: SfxCategory = "whoosh"
align_peak: bool = True
gain_db: float = Field(default=-18.0, ge=-48.0, le=6.0)
fade_in_sec: float = Field(default=0.01, ge=0.0, le=0.5)
fade_out_sec: float = Field(default=0.08, ge=0.0, le=1.0)
⋮----
reason: str = ""
⋮----
class AudioCueSuggestion(BaseModel)
⋮----
start_sec: float = Field(ge=0.0)
end_sec: float = Field(gt=0.0)
⋮----
suggested_queries: list[str] = Field(
⋮----
score: float = 0.0
signals: list[str] = Field(default_factory=list)
⋮----
gain_db: float = -18.0
⋮----
@model_validator(mode="after")
    def _check_bounds(self) -> AudioCueSuggestion
⋮----
class AudioApplyResult(BaseModel)
⋮----
output_dir: str = ""
kdenlive_path: str = ""
manifest_path: str = ""
review_html_path: str = ""
job_state_path: str = ""
music_count: int = Field(default=0, ge=0)
sfx_count: int = Field(default=0, ge=0)
approved_count: int = Field(default=0, ge=0)
dialogue_gain_db: float | None = None
measured_lufs: float | None = None
true_peak_dbtp: float | None = None
effective_lufs: float | None = None
target_reached: bool = True
dialogue_mode_used: str = ""
dialogue_wav_path: str = ""
warnings: list[str] = Field(default_factory=list)
voice_polish: VoicePolishPreset = "clean"
ducking_mode: DuckingMode = "tight_adaptive"
````

## File: vf-captions/src/vf_captions/smart_selector.py
````python
"""Deterministic first-seconds and smart caption range selection."""
⋮----
_EDITORIAL_TERMS = {
_TECH_TERMS = {
_NUMBER_RE = re.compile(r"\d")
_UPPER_RE = re.compile(r"\b[A-Z]{2,}\b")
⋮----
_DANGLING_END_TOKENS = frozenset(
⋮----
_DANGLING_EXTENSION_SEC = 3.5
⋮----
_CONTINUATION_TOKENS = frozenset(
_DEFAULT_EXCLUDE_TERMS = ("porra", "caralho")
⋮----
def _fold_token(token: str) -> str
⋮----
def _ends_with_dangling_token(text: str) -> bool
⋮----
tokens = text.split()
⋮----
def _ends_with_blocked_token(text: str) -> bool
⋮----
last = tokens[-1].rstrip()
⋮----
def _ends_complete_sentence(text: str) -> bool
⋮----
"""True when ``text`` ends a complete sentence.

    Requires terminal punctuation (``.``/``!``/``?``/``…``, optionally
    followed by a closing quote/bracket) and rejects dangling final
    tokens, so truncated fragments like ``"vai a público"`` (no
    punctuation) are never considered complete.
    """
stripped = text.strip()
⋮----
stripped = stripped.rstrip("\"'\u201d\u2019)]\u00bb")
⋮----
"""Extend (\u22643.5 s) or retreat one sentence past a blocked ending."""
⋮----
original_end = group[-1].edited_end_sec
extended = list(group)
⋮----
retreated = list(group[:-1])
⋮----
def _sentence_text(sentence: EditedSentence) -> str
⋮----
"""True when sentence ``index`` continues the previous fragment."""
⋮----
previous_text = _sentence_text(sentences[index - 1]).rstrip()
⋮----
text = _sentence_text(sentences[index]).lstrip()
⋮----
# A bare lowercase start is unreliable in ASR segmentation (many
# legitimate sentences start lowercase); a leading continuation
# connector after an unterminated sentence is the reliable signal.
first_token = _fold_token(text.split()[0])
⋮----
score = 0.0
signals: list[str] = []
⋮----
tokens = {
⋮----
selected = [
⋮----
last_end = max(sentence.edited_end_sec for sentence in selected)
duration = transcript.edited_duration_sec
⋮----
end = min(last_end, duration)
⋮----
end = min(first_seconds, duration)
⋮----
sentences = transcript.sentences
candidates: list[SmartCaptionMoment] = []
seen: set[tuple[float, float]] = set()
⋮----
group: list[EditedSentence] = []
⋮----
candidate_duration = (
⋮----
# Retreat one sentence so the moment starts complete.
# If that sentence is itself a continuation start, skip
# this start index entirely (advance to the next
# complete phrase); overflow likewise skips.
⋮----
group = [sentences[start_index - 1], *group]
⋮----
duration = (
⋮----
fixed_group = _fix_dangling_group(
⋮----
fixed_duration = (
⋮----
start = fixed_group[0].edited_start_sec
end = fixed_group[-1].edited_end_sec
key = (start, end)
⋮----
text = " ".join(_sentence_text(item) for item in fixed_group)
folded_text = _fold_token(text)
⋮----
is_hook = start < hook_window_sec
⋮----
def _distance(first: SmartCaptionMoment, second: SmartCaptionMoment) -> float
⋮----
rotation = [str(name) for name in style_rotation if str(name).strip()]
⋮----
known_presets = (
⋮----
effective_max_moments = max(
⋮----
effective_max_moments = max_moments
target_moments: int | None = None
effective_min_gap_sec = float(min_gap_sec)
effective_coverage_ratio = float(max_coverage_ratio)
⋮----
# Density target from the channel profile: a real target
# the selection strives for (e.g. 4.0/min ~ 3 per 45 s),
# not a hard cap -- auto budgets grow to reach it and the
# gap relaxes so the cadence is physically reachable.
target_moments = max(
⋮----
effective_min_gap_sec = min(
⋮----
effective_coverage_ratio = max(
resolved_exclude_terms: tuple[str, ...] = (
candidates = _candidate_windows(
⋮----
rigid_free = [
preferred = [
candidates = preferred if preferred else rigid_free
complete_pool = [
selected: list[SmartCaptionMoment] = []
⋮----
hook_candidates = [
complete_hook_pool = [
# Completeness veto for hooks: an incomplete hook is rejected
# only when a complete-sentence candidate overlaps the same
# coverage window; distant incomplete hooks stay eligible
# (and punctuation-free transcripts keep working).
hooks = sorted(
hook_cap = min(2, effective_max_moments)
⋮----
already_covers = any(
⋮----
body_complete_pool = [
body = sorted(
⋮----
body_index = 0
⋮----
# A complete-sentence candidate exists in this coverage
# window: never fall back to the truncated fragment.
⋮----
projected = (
⋮----
selected_preset = (
⋮----
fill_pool = body_complete_pool or [
fill_sorted = sorted(
selected_starts = {
````

## File: vf-motion/src/vf_motion/renderer.py
````python
"""Frame-by-frame alpha WebM rendering via the local system browser."""
⋮----
class MotionRenderError(RuntimeError)
⋮----
"""Render failure with a stable machine-readable code."""
⋮----
def __init__(self, code: str, message: str = "") -> None
⋮----
"""Return fixed 2.5D corner presets (tilt_left / tilt_right)."""
⋮----
def _webm_has_alpha(path: Path) -> bool
⋮----
"""Compatibility wrapper over ``vf_core.probe_webm_has_alpha``."""
⋮----
_kill_process_tree = kill_process_tree
⋮----
class _PersistentBrowserAdapter
⋮----
"""Adapt a persistent context to the browser calls renderers use.

    ``BrowserContext.new_page`` rejects the ``viewport`` kwarg that
    ``Browser.new_page`` accepts, so the viewport is applied with
    ``set_viewport_size`` right after page creation instead.
    """
⋮----
def __init__(self, context: Any) -> None
⋮----
def new_page(self, *, viewport: Any = None) -> Any
⋮----
page = self._context.new_page()
⋮----
def close(self) -> None
⋮----
chromium = playwright.chromium  # type: ignore[attr-defined]
args = ["--no-sandbox", "--disable-gpu"]
⋮----
# Playwright rejects --user-data-dir on launch(); a dedicated
# temp profile must go through launch_persistent_context.
context = chromium.launch_persistent_context(
⋮----
def _has_running_loop() -> bool
⋮----
class MotionBrowserSession
⋮----
"""One Playwright browser reused across multiple graphic renders.

    When entered from a thread with a running asyncio event loop
    (e.g. a FastMCP coroutine), launch, renders and close all run
    on a single dedicated worker thread -- the Playwright Sync API
    is not safe to drive from an event-loop thread. Without a
    running loop everything runs on the calling thread directly.
    """
⋮----
def __init__(self, *, browser_path: Path | None = None) -> None
⋮----
def _enter_sync(self) -> MotionBrowserSession
⋮----
executable = self._browser_path or find_windows_browser()
⋮----
playwright = self._playwright_cm.__enter__()
⋮----
def _exit_sync(self) -> None
⋮----
def _close_browser_and_profile(self) -> None
⋮----
def _call_on_session_thread(self, func: Any, *args: Any, **kwargs: Any) -> Any
⋮----
def __enter__(self) -> MotionBrowserSession
⋮----
def __exit__(self, *_exc: Any) -> bool
⋮----
executor = self._executor
⋮----
"""Render via worker thread when called inside an event loop."""
⋮----
# A shared session browser must stay on its creating thread.
⋮----
"""Render HTML frames to an atomic VP9 yuva420p WebM with real alpha."""
browser_path: Path | None = None
⋮----
browser_path = find_windows_browser()
⋮----
effective_fps = min(int(fps), 30)
dest = Path(output_webm).expanduser()
⋮----
dest = dest.with_suffix(".webm")
⋮----
temporary = dest.with_name(
total_frames = max(1, int(round(duration_sec * effective_fps)))
budget = _render_budget(total_frames, timeout_sec)
deadline = time.monotonic() + budget
progress = TaskProgress(
⋮----
def _check_deadline() -> None
⋮----
ffmpeg = find_ffmpeg()
page: Any = None
process: subprocess.Popen[bytes] | None = None
profile_dir: Path | None = None
stderr_file: Any = None
stderr_path: Path | None = None
⋮----
owns_browser = browser is None
playwright_cm = (
⋮----
profile_dir = Path(
browser = _launch_browser(
⋮----
page = browser.new_page(
⋮----
stderr_file = tempfile.NamedTemporaryFile(
stderr_path = Path(stderr_file.name)
process = subprocess.Popen(
⋮----
progress_step = min(
last_progress_at = time.monotonic()
⋮----
now = time.monotonic()
⋮----
last_progress_at = now
⋮----
png = page.screenshot(
⋮----
remaining = deadline - time.monotonic()
⋮----
return_code = process.wait(timeout=remaining)
⋮----
stderr_tail = b""
⋮----
stderr_tail = stderr_path.read_bytes()[-500:]
⋮----
probe = probe_media(temporary)
⋮----
@dataclass
class HtmlBatchRenderJob
⋮----
"""One HTML graphic in a persistent-browser batch render."""
⋮----
html_content: str
output_webm: Path
asset_id: str = ""
width: int = 1920
height: int = 1080
fps: int = 30
duration_sec: float = 3.0
⋮----
def _emit_batch_progress(callback: Any, event: dict[str, Any]) -> None
⋮----
except Exception:  # noqa: BLE001 - progress is best-effort
⋮----
probes: dict[str, MediaProbe] = {}
errors: dict[str, BaseException] = {}
session: MotionBrowserSession | None = None
browser = shared_browser
⋮----
session = MotionBrowserSession()
⋮----
browser = session.browser
⋮----
key = job.asset_id or str(index)
⋮----
started = time.monotonic()
⋮----
probe = _render_html_alpha_webm_sync(
⋮----
except BaseException as exc:  # noqa: BLE001 - per-item isolation
⋮----
"""Render a batch reusing ONE Chromium for the whole lote.

    Returns ``(probes, errors)`` keyed by ``asset_id`` (or index).
    Honors ``per_item_timeout_sec`` and ``cancel_event`` per item;
    the shared browser must stay on its creating thread (pass a
    ``MotionBrowserSession`` to reuse an already-open browser).
    """
⋮----
"""Capture scrolling via worker thread inside event loops."""
⋮----
"""Capture a scrolling web page screenshot sequence to MP4."""
⋮----
dest = Path(output_mp4).expanduser()
⋮----
dest = dest.with_suffix(".mp4")
⋮----
total_frames = max(1, int(round(duration_sec * fps)))
⋮----
profile_dir = Path(tempfile.mkdtemp(prefix="vf-motion-profile-"))
⋮----
moment = frame / float(fps)
⋮----
png = page.screenshot(type="png")
⋮----
def _worker_main(argv: list[str]) -> int
⋮----
"""Render one graphic in an isolated subprocess (``--worker``)."""
⋮----
spec = json.loads(Path(argv[1]).read_text(encoding="utf-8"))
⋮----
"""Render via a killable subprocess worker with a hard deadline.

    The worker owns its browser and FFmpeg child processes; on
    timeout the whole tree is killed via ``kill_process_tree`` so
    no Chromium/FFmpeg orphan survives.
    """
⋮----
total_frames = max(1, int(round(float(duration_sec) * effective_fps)))
budget = (
⋮----
spec_path = Path(raw) / "job.json"
stderr_path = Path(raw) / "worker.stderr.log"
⋮----
return_code = process.wait(timeout=budget)
⋮----
tail = stderr_path.read_bytes()[-2000:].decode(
````

## File: vf-shorts/src/vf_shorts/face_tracker.py
````python
"""OpenCV multi-stage speaker tracking and smoothed cover-crop keyframes."""
⋮----
DEADZONE_FRAC = 0.09
EMA_ALPHA = 0.25
MAX_KEYFRAMES = 25
TRACKING_FACE = "haar_face"
TRACKING_CORNER = "corner_facecam"
TRACKING_UPPERBODY = "haar_upperbody"
TRACKING_MOTION = "motion_centroid"
TRACKING_MANUAL = "manual_hint"
TRACKING_SKIN = "skin_region"
TRACKING_CENTERED = "centered_fallback"
⋮----
_CASCADE_FILES = {
⋮----
@lru_cache(maxsize=8)
def _load_cascade_cached(filename: str, classifier: Any) -> Any
⋮----
cascade = classifier(
except Exception:  # noqa: BLE001 - missing XML caches as None
⋮----
except Exception:  # noqa: BLE001 - fakes without empty()
⋮----
def _load_cascade(filename: str) -> Any | None
⋮----
"""Cached Haar cascade (one instance per file/classifier)."""
⋮----
_load_cascade.cache_clear = _load_cascade_cached.cache_clear  # type: ignore[attr-defined]
⋮----
def _load_detector() -> tuple[Any, str] | None
⋮----
cascade = _load_cascade("haarcascade_frontalface_default.xml")
⋮----
ffmpeg = find_ffmpeg()
⋮----
def _load_detectors() -> tuple[dict[str, Any], str] | None
⋮----
detectors = {
⋮----
def _validate_hint(speaker_x_hint: float | None) -> float | None
⋮----
hint = float(speaker_x_hint)
⋮----
duration = max(0.0, source_end_sec - source_start_sec)
count = max(1, int(round(duration * sample_fps)))
⋮----
def _largest_rect(faces: Any) -> tuple[int, int, int, int] | None
⋮----
def _detect_largest(cascade: Any, gray: Any) -> tuple[int, int, int, int] | None
⋮----
faces = cascade.detectMultiScale(
⋮----
"""True when a small face (bw < 0.22) sits in a frame corner."""
⋮----
horizontal = cx < 0.36 or cx > 0.64
vertical = cy < 0.42 or cy > 0.58
⋮----
"""Detect a small facecam in a frame corner (PIP overlay).

    Inspects 36% x 42% corner quadrants (upscaled 1.5x) in the order
    top_right, bottom_right, top_left, bottom_left and returns the
    face center plus normalized ``(bw, bh)``, or ``None``.
    """
⋮----
quad_w = max(1, int(round(width * 0.36)))
quad_h = max(1, int(round(height * 0.42)))
corners = [
clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
⋮----
crop = gray[
⋮----
enhanced = clahe.apply(crop)
upscaled = cv2.resize(
⋮----
rect = _detect_largest(detectors.get(stage_name), upscaled)
⋮----
center_x = origin_x + (rect_x + rect_w / 2.0) / 1.5
center_y = origin_y + (rect_y + rect_h / 2.0) / 1.5
⋮----
"""Centroid of inter-frame motion in the upper 65% band."""
⋮----
region_h = max(1, int(height * 0.65))
diff = cv2.absdiff(gray[:region_h], previous_gray[:region_h])
⋮----
changed = cv2.countNonZero(mask)
minimum = max(50, int(region_h * width * 0.0005))
⋮----
moments = cv2.moments(mask)
total = float(moments.get("m00", 0.0) or 0.0)
⋮----
cx = float(moments["m10"]) / total / width
cy = float(moments["m01"]) / total / height
⋮----
def _detect_skin_region(image: Any) -> tuple[float, float] | None
⋮----
"""Largest skin-tone cluster centroid in the upper 70% band.

    YCrCb skin range (Cr 133-173, Cb 77-127); requires the largest
    blob to cover at least 1% of the searched region.
    """
⋮----
region_h = max(1, int(height * 0.7))
region = image[:region_h]
converted = cv2.cvtColor(region, cv2.COLOR_BGR2YCrCb)
mask = cv2.inRange(
kernel = cv2.getStructuringElement(
mask = cv2.morphologyEx(
⋮----
largest = max(contours, key=cv2.contourArea)
⋮----
moments = cv2.moments(largest)
⋮----
"""Extract a whole segment of raw BGR frames in one spawn."""
frames: list[tuple[int, Any]] = []
⋮----
probe = probe_media(source)
⋮----
expected_frames = 1
scaled_w = 960
scaled_h = max(2, int(round(orig_h * scaled_w / orig_w / 2)) * 2)
frame_bytes = scaled_w * scaled_h * 3
duration_sec = expected_frames / float(sample_fps)
command = [
⋮----
completed = subprocess.run(
⋮----
raw = completed.stdout or b""
count = min(expected_frames, len(raw) // frame_bytes)
⋮----
chunk = raw[index * frame_bytes : (index + 1) * frame_bytes]
image = np.frombuffer(
⋮----
"""Sample frames in RAM via one ``cv2.VideoCapture`` (no PNGs on disk).

    Seeks to ``source_start_sec`` and advances sequentially to each
    sampled frame (``>= 3`` frames wanted by the caller), resized to
    960 px wide like the historical extraction did. Returns ``[]``
    when the capture cannot open
    or read, so the caller falls back to the raw-pipe extractor.
    """
⋮----
duration_sec = max(0.0, float(source_end_sec) - float(source_start_sec))
expected = max(1, int(round(duration_sec * float(sample_fps))))
capture = cv2.VideoCapture(str(source))
⋮----
fps = float(capture.get(cv2.CAP_PROP_FPS) or 0.0)
⋮----
fps = float(sample_fps)
start_frame = max(
⋮----
positioned = int(capture.get(cv2.CAP_PROP_POS_FRAMES) or 0)
current = positioned if positioned >= 0 else start_frame
⋮----
target = start_frame + int(
⋮----
scaled_h = max(
frame = cv2.resize(
⋮----
except Exception:  # noqa: BLE001 - caller falls back to ffmpeg pipe
⋮----
def _segment_reason(method: str, stats: dict[str, Any]) -> str
⋮----
points: list[FaceTrackPoint] = []
counts = {
stats: dict[str, Any] = {
range_duration = max(
⋮----
# At least 3 sampled frames per segment (20/50/80% alike):
# short segments get a denser effective sampling rate.
sample_fps = max(
budget = (
deadline = time.monotonic() + budget
expected_frames = max(1, int(round(range_duration * sample_fps)))
⋮----
progress = TaskProgress(
⋮----
# Frames are decoded straight into RAM via VideoCapture; the
# temporary directory only hosts the progress heartbeat when
# no progress_dir was given (no frame PNGs are written).
frames = _read_frames_cv2(
⋮----
frames = _extract_frames_fallback(
previous_gray: Any = None
luma_total = 0.0
⋮----
previous_gray = None
⋮----
raw_gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
⋮----
gray = clahe.apply(raw_gray)
rect = _detect_largest(detectors.get("alt2"), gray)
stage = TRACKING_FACE
⋮----
rect = _detect_largest(detectors.get("default"), gray)
⋮----
rect = _detect_largest(
⋮----
rect = (
corner_center: tuple[float, float, float, float] | None = None
⋮----
corner_center = _detect_corner_facecam(gray, detectors)
⋮----
stage = TRACKING_CORNER
⋮----
rect = _detect_largest(detectors.get("upperbody"), gray)
stage = TRACKING_UPPERBODY
point: FaceTrackPoint | None = None
⋮----
point = FaceTrackPoint(
⋮----
point_cx = min(
point_cy = min(
point_bw = min(1.0, rect_w / width)
⋮----
# Tiny false positive: skip rect/point and let
# motion/skin fallbacks below take over.
point = None
⋮----
centroid = _motion_centroid(previous_gray, gray)
⋮----
skin_center = _detect_skin_region(image)
⋮----
previous_gray = gray
⋮----
def _method_from_counts(counts: dict[str, int]) -> str
⋮----
"""Track the speaker over ``[start, end)``; return points + method."""
hint = _validate_hint(speaker_x_hint)
⋮----
source = Path(video_path).expanduser()
⋮----
loaded = _load_detectors()
⋮----
"""Detect the largest speaker anchor per sampled frame (2 fps)."""
⋮----
getter = segment.get
⋮----
getter = lambda key: getattr(segment, key, None)  # noqa: E731
⋮----
start = float(getter("source_start_sec"))
end = float(getter("source_end_sec"))
raw_edited = getter("edited_start_sec")
edited = float(raw_edited) if raw_edited is not None else None
raw_duration = getter("duration_sec")
duration = (
⋮----
"""Per-segment tracking with a ``segment_tracking`` breakdown.

    Segment order of preference is haar_face -> corner_facecam ->
    haar_upperbody -> motion_centroid -> centered_fallback, applied
    independently per BaseTimeline segment so framing can change
    between full-screen and PIP sources within one Short.
    """
⋮----
segments = [
⋮----
hint_points: list[FaceTrackPoint] = []
segment_tracking: list[dict[str, Any]] = []
edited_cursor = 0.0
⋮----
edited_start = (
seg_points = _hint_points(
⋮----
edited_cursor = edited_start + seg_duration
⋮----
total_counts = {
segment_tracking = []
⋮----
edited_start = edited_cursor if seg_edited is None else seg_edited
⋮----
seg_method = _method_from_counts(seg_counts)
⋮----
# Fallback segments inherit the Short-wide robust face median
# instead of jumping to the 0.5 center.
face_points = [
⋮----
global_cx = float(
global_cy = float(
⋮----
seg_start_t = float(entry.get("start_sec") or 0.0)
seg_end_t = float(entry.get("end_sec") or 0.0)
replaced = False
⋮----
replaced = True
_ = replaced
⋮----
"""Track speakers over real source segments, in edited (Short) time.

    Each segment (as returned by
    ``vf_core.envelope.map_edited_window_to_source``) is sampled at its
    *source* interval and points are remapped to
    ``[edited_start, edited_start + duration]``, so mode ``2b`` cuts
    stay frame-synchronized with the sliced Short timeline.
    Returns ``(points, tracking_method)``.
    """
⋮----
"""Track faces over real source segments, in edited (Short) time."""
⋮----
"""Crop ``(w, h, x, y)`` keeping 100% of the face box inside.

    The crop has the target aspect and at least ``1.8x`` the face
    width (``2.4x`` with ``tight_head``) of head/shoulder margin;
    the window is shifted (never shrunk below the face) so the
    whole face bbox stays strictly inside, even at frame edges.
    Unknown sizes (bw/bh == 0) fall back to a 20% x 25% estimate.
    """
⋮----
aspect = target_width / target_height
center_x = min(1.0, max(0.0, float(cx)))
center_y = min(1.0, max(0.0, float(cy)))
⋮----
face_w = float(bw) * source_width
⋮----
face_w = 0.20 * source_width
⋮----
face_h = float(bh) * source_height
⋮----
face_h = face_w
⋮----
face_h = 0.25 * source_height
factor = 2.4 if tight_head else 1.8
needed_w = max(face_w * factor, face_h * factor * aspect)
crop_w = min(float(source_width), needed_w)
crop_h = crop_w / aspect
⋮----
crop_h = float(source_height)
crop_w = crop_h * aspect
crop_w_i = max(1, int(round(crop_w)))
crop_h_i = max(1, int(round(crop_h)))
⋮----
crop_w_i = int(source_width)
crop_h_i = max(1, int(round(crop_w_i / aspect)))
⋮----
crop_h_i = int(source_height)
crop_w_i = max(1, int(round(crop_h_i * aspect)))
face_left = center_x * source_width - face_w / 2.0
face_right = face_left + face_w
face_top = center_y * source_height - face_h / 2.0
face_bottom = face_top + face_h
⋮----
max_pos = max(0, int(limit) - int(size))
low = max(0.0, low_contain)
high = min(float(max_pos), high_contain)
⋮----
crop_x = _place(
crop_y = _place(
crop_x = min(crop_x, max(0, int(source_width) - crop_w_i))
crop_y = min(crop_y, max(0, int(source_height) - crop_h_i))
⋮----
scale = max(
rect_w = int(round(source_width * scale))
rect_h = int(round(source_height * scale))
desired_x = int(round(target_width / 2.0 - anchor_cx * rect_w))
desired_y = int(round(target_height / 2.0 - anchor_cy * rect_h))
x = max(target_width - rect_w, min(0, desired_x))
y = max(target_height - rect_h, min(0, desired_y))
⋮----
face_left = (anchor_cx - bw / 2.0) * rect_w
face_right = (anchor_cx + bw / 2.0) * rect_w
low = max(target_width - rect_w, -face_left)
high = min(0, target_width - face_right)
⋮----
x = min(high, max(low, desired_x))
⋮----
face_top = (anchor_cy - bh / 2.0) * rect_h
face_bottom = (anchor_cy + bh / 2.0) * rect_h
low = max(target_height - rect_h, -face_top)
high = min(0, target_height - face_bottom)
⋮----
y = min(high, max(low, desired_y))
⋮----
"""Smooth face centers (deadzone + EMA) into cover qtblend rects."""
⋮----
duration_frames = max(
cap = max(1, int(max_keyframes))
⋮----
def centered() -> dict[str, Any]
⋮----
rect = centered()
⋮----
anchor_cx = float(points[0].cx)
anchor_cy = float(points[0].cy)
smoothed: list[tuple[float, dict[str, Any]]] = []
⋮----
indices = {
smoothed = [
⋮----
keyframes: list[dict[str, Any]] = []
⋮----
frame_offset = min(
entry = {"frame_offset": frame_offset, **rect}
⋮----
first = dict(keyframes[0])
````

## File: vf-audio/src/vf_audio/cli.py
````python
"""Command line interface for vf-audio."""
⋮----
from .mcp_server import (  # noqa: E402
⋮----
from .pipeline import replay_audio_project  # noqa: E402
⋮----
def _print(payload: dict[str, Any]) -> int
⋮----
def _read_items(raw: str) -> list[dict[str, Any]]
⋮----
path = Path(raw).expanduser()
⋮----
payload = json.loads(path.read_text(encoding="utf-8-sig"))
⋮----
payload = json.loads(raw)
⋮----
def main(argv: list[str] | None = None) -> int
⋮----
parser = argparse.ArgumentParser(prog="vf-audio")
subparsers = parser.add_subparsers(dest="command", required=True)
⋮----
cues_parser = subparsers.add_parser("suggest-cues")
⋮----
search_parser = subparsers.add_parser("search")
⋮----
apply_parser = subparsers.add_parser("apply")
⋮----
replay_parser = subparsers.add_parser("replay")
⋮----
cleanup_parser = subparsers.add_parser("cleanup-unused")
⋮----
render_parser = subparsers.add_parser("render")
⋮----
args = parser.parse_args(argv)
⋮----
providers = [
⋮----
music = _read_items(args.music)
music_tracks = (
sfx = _read_items(args.sfx)
⋮----
replayed = replay_audio_project(Path(args.job_state))
````

## File: vf-audio/src/vf_audio/ducking.py
````python
"""Speech intervals, smooth ducking keyframes and music loop segments."""
⋮----
"""Merge sentence bounds separated by pauses below the threshold.

    With a non-empty ``audio_envelope``, speech spans come from the
    edited RMS bins (real pauses at/below noise floor + 6 dB);
    the transcript is only the fallback when the envelope is absent.
    """
⋮----
derived = _speech_intervals_from_envelope(
⋮----
sentences = sorted(
intervals: list[tuple[float, float]] = []
⋮----
start = float(sentence.edited_start_sec)
end = float(sentence.edited_end_sec)
⋮----
merged: list[tuple[float, float]] = []
⋮----
clipped_start = max(0.0, start)
clipped_end = min(clip_duration_sec, end)
⋮----
def analyze_sfx_envelope(wav_path: Path) -> tuple[float, float]
⋮----
"""Return (leading_silence_sec, peak_offset_after_trim_sec).

    RMS 10 ms bins over the mono signal; silence floor is the 10th
    percentile + 8 dB. Silent input (peak <= -70 dBFS) returns
    ``(0.0, 0.0)``. Peak offset is measured from the trim point
    ``max(0, leading - 0.015)``.
    """
⋮----
except Exception:  # noqa: BLE001 - envelope is best-effort
⋮----
audio = np.asarray(audio, dtype=np.float64).reshape(-1)
⋮----
bin_len = max(1, int(round(sample_rate * 0.010)))
usable = (audio.size // bin_len) * bin_len
⋮----
frames = audio[:usable].reshape(-1, bin_len)
rms = np.sqrt(np.mean(frames * frames, axis=1))
db = np.maximum(20.0 * np.log10(np.maximum(rms, 1e-9)), -120.0)
⋮----
floor_db = float(np.percentile(db, 10))
threshold_db = floor_db + 8.0
bin_sec = bin_len / float(sample_rate)
active = [i for i, value in enumerate(db) if value > threshold_db]
⋮----
leading = active[0] * bin_sec
peak_bin = int(np.argmax(db))
trim_start = max(0.0, leading - 0.015)
peak_offset = max(0.0, peak_bin * bin_sec - trim_start)
⋮----
"""Speech spans from edited RMS bins above the noise floor."""
hop_sec = max(1, int(envelope.hop_ms)) / 1000.0
# Real pauses: bins at/below noise floor + 6 dB for >= 0.55 s
# split speech (shorter blips are merged back below).
threshold = float(envelope.noise_floor_db) + 6.0
raw: list[tuple[float, float]] = []
start: float | None = None
prev_end = 0.0
⋮----
bin_start = index * hop_sec
bin_end = bin_start + hop_sec
⋮----
start = bin_start
prev_end = bin_end
⋮----
start = None
⋮----
seg_start = max(seg_start, clip_start_sec)
seg_end = min(seg_end, clip_end_sec)
⋮----
# Pauses shorter than 0.90 s stay ducked (no pumping):
# base gain only returns after a real >= 0.90 s pause.
⋮----
# No rise into base gain in the last 0.50 s (fadeout zone).
⋮----
"""Build strictly increasing MLT volume keyframes for one clip."""
⋮----
duration_frames = max(
effective_intervals = speech_intervals
⋮----
envelope_intervals = _speech_intervals_from_envelope(
⋮----
effective_intervals = envelope_intervals
relative = [
intervals = _merge_relative_intervals(
# Unified anti-pumping (envelope and sentence paths alike):
# pauses shorter than 0.90 s stay ducked, so the bed only
# returns to base gain after a real >= 0.90 s pause (leaving a
# >= 0.25 s plateau after the ramps).
merged_unified: list[tuple[float, float]] = []
⋮----
intervals = merged_unified
⋮----
# Never rise inside the final 0.50 s (fadeout zone).
⋮----
points: list[tuple[float, float]] = []
⋮----
envelope_lo = min(float(base_gain_db), float(duck_gain_db))
envelope_hi = max(float(base_gain_db), float(duck_gain_db))
⋮----
def add(moment: float, db: float) -> None
⋮----
clamped = max(0.0, min(clip_duration_sec, moment))
bounded_db = max(envelope_lo, min(envelope_hi, float(db)))
⋮----
initial_db = (
⋮----
up_end = end + ramp_up_sec
⋮----
up_end = min(
up_end = min(up_end, clip_duration_sec)
⋮----
elevated = min(float(base_gain_db), float(duck_gain_db) + 4.5)
boundaries = [
⋮----
rel = float(breath) - clip_timeline_start_sec
⋮----
# No breath envelope near a pause transition: the
# natural ramp already handles those edges smoothly.
⋮----
# Symmetric smooth envelope: ramp in 0.35 s, plateau
# 0.40 s at the elevated level, ramp out 0.35 s.
⋮----
keyframes: list[dict[str, object]] = []
⋮----
frame_offset = min(
entry: dict[str, object] = {
⋮----
"""Split a music bed into consecutive non-overlapping segments.

    With an fps given, the usable loop length is floored to whole
    frames (``floor(duration * fps) / fps``) so segment durations
    rounded to frames never exceed the prepared asset.
    """
⋮----
total = end_sec - start_sec
fade = max(0.0, loop_fade_sec)
effective_duration = track_duration_sec
⋮----
fps = fps_num / fps_den
usable_frames = math.floor(track_duration_sec * fps)
effective_duration = max(0.2, usable_frames / fps)
⋮----
segments: list[tuple[float, float, float, float]] = []
cursor = start_sec
index = 0
⋮----
segment_end = min(end_sec, cursor + effective_duration)
segment_duration = segment_end - cursor
effective_fade = min(fade, segment_duration)
fade_in = effective_fade if index > 0 else 0.0
fade_out = (
⋮----
cursor = segment_end
⋮----
"""Alternate >=2 tracks across a window with crossfade joints.

    Returns ``(track_index, seg_start, seg_end, fade_in, fade_out)``
    tuples: strictly sequential, non-overlapping; the joint between
    tracks gets ``crossfade_sec / 2`` fade-out + fade-in. Within a
    track span the audio loops at its (frame-floored) duration.
    """
durations = [max(0.21, float(d)) for d in track_durations_sec]
⋮----
total = total_end_sec - total_start_sec
span = total / len(durations)
half_fade = max(0.0, float(crossfade_sec)) / 2.0
segments: list[tuple[int, float, float, float, float]] = []
⋮----
span_start = total_start_sec + track_index * span
span_end = total_end_sec if track_index == len(durations) - 1 else span_start + span
effective = duration
⋮----
effective = max(0.2, math.floor(duration * fps) / fps)
cursor = span_start
⋮----
seg_end = min(span_end, cursor + effective)
fade_in = half_fade if (
fade_out = half_fade if (
⋮----
cursor = seg_end
````

## File: vf-captions/src/vf_captions/aligner.py
````python
"""Optional CTC word alignment for selected caption ranges."""
⋮----
MODEL_ID = "lgris/wav2vec2-large-xlsr-open-brazilian-portuguese-v2"
ALIGNER_PAD_SEC = 0.15
DELIMITER = "|"
CACHE_FILENAME = "aligned_captions_cache.json"
AlignMode = Literal["off", "auto", "ctc"]
⋮----
_PT_DIGITS = (
_PT_TENS = {
⋮----
def _dependencies_available() -> bool
⋮----
def aligner_status() -> dict[str, Any]
⋮----
"""Report optional CTC aligner availability without loading a model."""
torch_ok = importlib.util.find_spec("torch") is not None
transformers_ok = (
cuda = False
torch_version = ""
⋮----
cuda = bool(torch.cuda.is_available())
torch_version = str(getattr(torch, "__version__", ""))
⋮----
torch_ok = False
⋮----
ok = torch_ok and transformers_ok
result: dict[str, Any] = {
⋮----
def _fold_text(text: str) -> str
⋮----
normalized = unicodedata.normalize("NFKD", text.casefold())
⋮----
def _number_to_pt(value: int) -> str
⋮----
prefix = _PT_TENS[tens]
⋮----
def _normalize_word_for_ctc(text: str) -> str
⋮----
"""Keep letters and accents, spelling digits in Portuguese."""
parts: list[str] = []
⋮----
chunk = match.group()
⋮----
candidates = (
seen: set[str] = set()
⋮----
token_id = vocab.get(candidate)
⋮----
token_ids: list[int] = []
word_specs: list[tuple[int, int]] = []
delimiter_raw = vocab.get(DELIMITER)
delimiter_id = (
⋮----
normalized = _normalize_word_for_ctc(word)
word_ids: list[int] = []
⋮----
token_id = _ctc_char_id(character, vocab, blank_id)
⋮----
"""Vectorized NumPy Viterbi; one frame span per CTC token."""
probs = np.asarray(log_probs, dtype=np.float64)
tokens = list(token_ids)
⋮----
states = [blank_id]
⋮----
state_count = len(states)
⋮----
score = np.full((frames, state_count), -np.inf, dtype=np.float64)
back = np.full((frames, state_count), -1, dtype=np.int16)
⋮----
states_arr = np.asarray(states, dtype=np.int64)
state_indices = np.arange(state_count, dtype=np.int64)
skip_mask = np.zeros(state_count, dtype=bool)
⋮----
valid_states = (states_arr >= 0) & (states_arr < vocab_size)
clipped_states = np.clip(states_arr, 0, vocab_size - 1)
⋮----
previous_scores = score[frame - 1]
stay = previous_scores
step1 = np.full(state_count, -np.inf, dtype=np.float64)
⋮----
step2 = np.full(state_count, -np.inf, dtype=np.float64)
⋮----
candidates = np.stack((stay, step1, step2), axis=0)
best_index = np.argmax(candidates, axis=0)
best = np.take_along_axis(
previous = state_indices - best_index
valid = np.isfinite(best) & valid_states
⋮----
end_candidates = [state_count - 1]
⋮----
end_state = max(
⋮----
path = [0] * frames
⋮----
previous = int(back[frame, path[frame]])
⋮----
path_arr = np.asarray(path, dtype=np.int64)
spans: list[tuple[int, int]] = []
⋮----
token_state = 2 * token_index + 1
token_frames = np.flatnonzero(path_arr == token_state)
⋮----
"""Map token spans to relative word spans, interpolating empties."""
⋮----
frame_spans: list[tuple[int, int] | None] = []
⋮----
indices = [
⋮----
known_starts = [
result: list[tuple[float, float]] = []
previous_end = 0
⋮----
previous_end = span[1]
⋮----
next_start = total_frames
⋮----
next_start = later
⋮----
end_frame = max(previous_end, next_start)
⋮----
previous_end = end_frame
⋮----
def _even_spans(word_count: int) -> list[tuple[float, float]]
⋮----
def _resolve_device(device: str) -> str
⋮----
def _move_inputs_to_device(inputs: Any, device: Any) -> Any
⋮----
move = getattr(inputs, "to", None)
⋮----
class _CtcWordAligner
⋮----
def __init__(self, model_id: str, *, device: str = "auto") -> None
⋮----
feature_extractor = Wav2Vec2FeatureExtractor.from_pretrained(
tokenizer = Wav2Vec2CTCTokenizer.from_pretrained(model_id)
⋮----
def _sync_device_used(self) -> None
⋮----
parameters = getattr(self.model, "parameters", None)
⋮----
first = next(iter(parameters()), None)
⋮----
actual = getattr(first, "device", None)
⋮----
def _infer_log_probs(self, audio: np.ndarray, sample_rate: int) -> Any
⋮----
torch = self.torch
inputs = self.processor(
inputs = _move_inputs_to_device(inputs, self.device)
⋮----
logits = self.model(**inputs).logits[0]
⋮----
duration = len(audio) / sample_rate if sample_rate > 0 else 0.0
⋮----
tokenizer = self.processor.tokenizer
vocab = tokenizer.get_vocab()
blank_raw = getattr(tokenizer, "pad_token_id", None)
blank_id = (
⋮----
log_probs = self._infer_log_probs(audio, sample_rate)
⋮----
token_spans = _viterbi_align_tokens(
shape_frames = int(np.asarray(log_probs).shape[0])
total_frames = (
⋮----
relative = _even_spans(len(words))
⋮----
relative = _aggregate_word_spans(
⋮----
ffmpeg = find_ffmpeg()
⋮----
offset = sentence.edited_start_sec - sentence.source_start_sec
words: list[EditedWord] = []
previous_end = 0.0
⋮----
span_start = min(max(0.0, span_start), window_duration)
span_end = min(max(span_start, span_end), window_duration)
source_start = window_start + span_start
source_end = window_start + span_end
⋮----
source_end = min(
source_start = min(source_start, source_end)
source_end = max(source_end, source_start)
edited_start = max(
edited_end = min(
⋮----
previous_end = edited_end
⋮----
text = " ".join(word.word for word in sentence.words)
payload = json.dumps(
⋮----
def _load_cache(path: Path) -> dict[str, Any]
⋮----
payload = json.loads(path.read_text(encoding="utf-8"))
⋮----
def _write_cache(path: Path, payload: dict[str, Any]) -> None
⋮----
temporary = path.with_name(
⋮----
def _default_cache_dir() -> Path
⋮----
CUT_MATCH_TOLERANCE_SEC = 1.0
CUT_SAMPLE_RATE = 48000
⋮----
def _cut_word_key(text: str) -> str
⋮----
folded = _fold_text(text.strip())
⋮----
"""Load vf-cut ``aligned_words.json`` entries as (key, start, end).

    Returns ``(pool, status)`` where status is a reuse_reason for the
    empty-pool cases (not found / invalid JSON); tolerant by contract:
    normal CTC alignment proceeds untouched on an empty pool.
    """
⋮----
candidate = Path(path).expanduser()
⋮----
payload = json.loads(candidate.read_text(encoding="utf-8-sig"))
⋮----
entries = payload.get("entries")
⋮----
entries = payload
pool: list[tuple[str, float, float]] = []
⋮----
value = value["entries"]
⋮----
text = item.get("text")
⋮----
start = item.get("start_sample")
end = item.get("end_sample")
⋮----
start_sec = float(start) / CUT_SAMPLE_RATE
end_sec = float(end) / CUT_SAMPLE_RATE
⋮----
# Short-relative format written by vf-shorts:
# edited_start_sec/edited_end_sec in seconds.
es = item.get("edited_start_sec")
ee = item.get("edited_end_sec")
⋮----
start_sec = float(es)
end_sec = float(ee)
⋮----
"""Spans (relative to ``window_start``) when every word matches."""
spans: list[tuple[float, float]] = []
chosen: list[int] = []
taken: set[int] = set()
⋮----
key = _cut_word_key(word.word)
best_index: int | None = None
best_cost = CUT_MATCH_TOLERANCE_SEC * 2 + 1.0
⋮----
start_diff = abs(start - word.source_start_sec)
end_diff = abs(end - word.source_end_sec)
⋮----
cost = start_diff + end_diff
⋮----
best_cost = cost
best_index = pool_index
⋮----
"""Sentence-level reuse by normalized token sequence.

    Covers cache entries whose source clock no longer matches the
    sentence (trim/excision/shorts): an exact contiguous run is
    preferred (closest in time wins); otherwise a fuzzy run
    (``SequenceMatcher >= 0.85`` within +/-15 s, or any position
    when the sentence has >= 4 words and its run is unique in the
    pool) is accepted. Spans are delta-shifted onto the sentence
    source clock so the caller maps them to edited time.
    """
keys = [_cut_word_key(word.word) for word in sentence.words]
count = len(keys)
⋮----
pool_keys = [entry[0] for entry in pool]
⋮----
def is_free(start: int) -> bool
⋮----
by_window = index_cache.get(count)
⋮----
by_window = {}
⋮----
window = tuple(pool_keys[start : start + count])
⋮----
exact_runs = [
⋮----
chosen: int | None = None
⋮----
chosen = min(
⋮----
occurrences = sum(
unique_long = count >= 4 and occurrences == 1
best_ratio = 0.0
best_distance = 0.0
⋮----
distance = abs(pool[start][1] - sentence.source_start_sec)
⋮----
ratio = SequenceMatcher(
⋮----
best_ratio = ratio
best_distance = distance
chosen = start
⋮----
shift = sentence.words[0].source_start_sec - pool[chosen][1]
spans = [
⋮----
"""Recede word ends that live in trailing silence (RMS 10 ms bins).

    Targets the sentence-final word and any word longer than 0.9 s:
    when the tail of the word span is continuous silence
    (``>= 120 ms`` at or below ``floor + 8 dB``), the end moves back
    to the last active bin plus ``release_sec`` (never more than
    0.15 s past the acoustic end). Silent/missing audio keeps the
    original timings untouched.
    """
result = list(words)
⋮----
audio = np.asarray(audio_16k, dtype=np.float64).reshape(-1)
⋮----
bin_len = max(1, int(round(sample_rate * 0.010)))
usable = (audio.size // bin_len) * bin_len
⋮----
frames = audio[:usable].reshape(-1, bin_len)
rms = np.sqrt(np.mean(frames * frames, axis=1))
db = np.maximum(20.0 * np.log10(np.maximum(rms, 1e-9)), -120.0)
floor_db = float(np.percentile(db, 10))
threshold_db = floor_db + 8.0
bin_sec = bin_len / float(sample_rate)
targets = {len(result) - 1}
⋮----
word = result[index]
start_rel = word.source_start_sec - window_start_sec
end_rel = word.source_end_sec - window_start_sec
⋮----
first_bin = max(0, int(math.floor(start_rel / bin_sec)))
end_bin = min(
⋮----
tail_bins = 0
cursor = end_bin - 1
⋮----
last_active = cursor
⋮----
active_end_rel = (last_active + 1) * bin_sec
new_end_rel = min(
new_source_end = window_start_sec + new_end_rel
new_source_end = max(
⋮----
delta = word.source_end_sec - new_source_end
new_edited_end = max(
⋮----
"""Pull chunk words out of trailing silence (edited clock).

    Covers the last word of every chunk (linger-capped) and any
    internal word longer than 0.75 s (receded to last active bin
    + 0.10 s). Returns ``(chunks, clamped_chunk_count)``. Uniform
    audio (silence or steady tone) leaves timings untouched.
    """
result = list(chunks)
⋮----
db = np.asarray(envelope_db, dtype=np.float64).reshape(-1)
⋮----
bin_sec = 0.010
⋮----
audio = np.asarray(
⋮----
db = np.maximum(
⋮----
linger = min(float(tail_linger_sec), 0.14)
clamped_chunks = 0
⋮----
chunk_clamped = False
⋮----
is_last = index == len(chunk.words) - 1
duration = word.end_sec - word.start_sec
⋮----
first_bin = max(
⋮----
last_active_end = (cursor + 1) * bin_sec
release = linger if is_last else 0.10
new_end = min(
⋮----
chunk_clamped = True
⋮----
"""Optionally align selected sentences against the source video with CTC.

    A custom ``model_loader`` must return an object exposing
    ``align_words(audio, sample_rate, words)`` returning spans in seconds
    relative to the extracted audio window. When
    ``cut_aligned_words_path`` points at a vf-cut
    ``aligned_words.json``, sentences whose words all match cached
    48 kHz timings (normalized text, ±0.5 s) are reused directly and
    skip the CTC forward pass; ``reused_cut_alignments`` counts them.
    """
⋮----
windows = list(ranges) or [(0.0, transcript.edited_duration_sec)]
sentences = [
⋮----
pool_reuse_reason = pool_status or (
reused_spans: dict[int, list[tuple[float, float]]] = {}
pool_index_cache: dict[int, dict[tuple[str, ...], list[int]]] = {}
used_pool: set[int] = set()
intersecting: list[int] = []
embedded_ctc: set[int] = set()
⋮----
window_start = max(
spans = _cut_reuse_spans(
⋮----
def _apply_reused() -> EditedTranscript
⋮----
original = transcript.sentences[reused_index]
reused_window_start = max(
aligned_reused = _aligned_sentence(
⋮----
total_reused = len(reused_spans) + len(embedded_ctc)
⋮----
# Cache only covers part of the requested sentences (trimmed
# clips): CTC/cache will complete the rest below.
pool_reuse_reason = "cut_cache_only_covers_trimmed_clips"
⋮----
clamped = _clamp_words_to_speech_end(
⋮----
wav_path = Path(handle.name)
⋮----
except Exception:  # noqa: BLE001 - clamp is best-effort
⋮----
source = Path(source_video).expanduser()
⋮----
aligner = (
⋮----
device_used = str(getattr(aligner, "device_used", "cpu"))
⋮----
resolved_cache_dir = (
cache_path = resolved_cache_dir / CACHE_FILENAME
cache = _load_cache(cache_path)
cache_dirty = False
⋮----
progress_dir = (
task_progress = TaskProgress(
align_deadline = time.monotonic() + (
processed = 0
aligned = 0
reused_applied = 0
⋮----
window_end = sentence.source_end_sec + ALIGNER_PAD_SEC
duration = window_end - window_start
⋮----
reused = reused_spans.get(index)
⋮----
key = _cache_key(MODEL_ID, sentence)
cached = cache.get(key)
spans: list[tuple[float, float]] | None = None
⋮----
raw_spans = cached.get("spans")
⋮----
spans = None
fresh_audio: tuple[Any, int] | None = None
⋮----
fresh_audio = (audio, sample_rate)
spans = aligner.align_words(
⋮----
cache_dirty = True
⋮----
updated = transcript.model_copy(update={"sentences": sentences})
````

## File: vf-captions/src/vf_captions/ass_writer.py
````python
"""Kdenlive 26.08.2-native ASS writer and SRT sidecar."""
⋮----
HighlightMode = Literal["active_word", "karaoke_fill"]
⋮----
def escape_ass_text(text: str) -> str
⋮----
"""Escape ASS control characters and literal line breaks."""
escaped = (
⋮----
def format_ass_time(seconds: float) -> str
⋮----
total_cs = int(round(max(0.0, seconds) * 100.0))
⋮----
def format_srt_time(seconds: float) -> str
⋮----
total_ms = int(round(max(0.0, seconds) * 1000.0))
⋮----
text = word.text.upper() if chunk.preset.uppercase else word.text
⋮----
groups: dict[int, list[CaptionWordTiming]] = {}
⋮----
"""Snap event edges to whole centiseconds, strictly monotonic.

    Guarantees ``start_cs >= prev_end_cs`` and
    ``end_cs >= start_cs + 1`` for every consecutive pair, so no
    zero-length or overlapping Dialogue survives float rounding.
    """
quantized: list[tuple[float, float, str, str]] = []
prev_end_cs = 0
⋮----
start_cs = max(int(round(start * 100)), prev_end_cs)
end_cs = max(int(round(end * 100)), start_cs + 1)
⋮----
prev_end_cs = end_cs
⋮----
"""Extend previous chunk tails across small gaps (zero blink)."""
⋮----
gap = events_cs[next_first][0] - events_cs[prev_last][1]
⋮----
"""Word events with exact centisecond contiguity inside chunks.

    ``end_cs[i] == start_cs[i+1]`` for every intra-chunk pair, and
    ``\fad`` is emitted only on the first event of an isolated
    block (silence > bridge gap before it) — never on continuous
    transitions, which pulse opacity and made captions blink.
    """
bridge_gap_cs = max(0, int(round(float(bridge_gap_sec) * 100)))
events_cs: list[list] = []
ranges: list[tuple[int, int]] = []
last_end_cs = 0
prev_chunk_end_cs = 0
⋮----
lines = _line_groups(chunk)
starts_cs: list[int] = []
⋮----
raw_start = (
cs = max(int(round(raw_start * 100)), last_end_cs)
⋮----
cs = max(cs, starts_cs[-1] + 1)
⋮----
gap_before = (
isolated = gap_before is None or gap_before > bridge_gap_cs
first_event = len(events_cs)
⋮----
start_cs = starts_cs[index]
⋮----
end_cs = starts_cs[index + 1]
⋮----
raw_end = min(
end_cs = max(
rendered_lines: list[str] = []
⋮----
parts: list[str] = []
⋮----
text = _rendered_word(word, chunk)
⋮----
color = chunk.preset.active_ass_color
scale = chunk.preset.active_scale_pct
⋮----
pop = min(scale + 2, 108)
⋮----
color = chunk.preset.primary_ass_color
⋮----
event_text = "\\N".join(rendered_lines)
⋮----
event_text = "{\\fad(50,30)}" + event_text
⋮----
event_text = "{\\an8}" + event_text
⋮----
last_end_cs = end_cs
⋮----
prev_chunk_end_cs = events_cs[-1][1]
⋮----
events = [
⋮----
lines: list[str] = []
⋮----
centis = max(
⋮----
event_text = "\\N".join(lines)
start_cs = max(
⋮----
raw_end = max(
end_cs = max(int(round(raw_end * 100)), start_cs + 1)
index = len(events_cs)
⋮----
prev_chunk_end_cs = end_cs
⋮----
preset = chunk.preset
⋮----
primary = preset.active_ass_color
secondary = preset.primary_ass_color
⋮----
primary = preset.primary_ass_color
⋮----
bold = "-1" if preset.bold else "0"
font_name = resolve_installed_font(preset)
⋮----
events = _karaoke_events(
⋮----
events = _active_word_events(
⋮----
presets: list[CaptionChunk] = []
seen: set[str] = set()
⋮----
canvas = chunks[0].preset
style_lines = [
# Kdenlive 26.08.2 SubtitleModel requires a native ``Default``
# style; clone the first preset when none is named Default.
⋮----
styles = "\n".join(style_lines)
default_styles = ",".join(chunk.preset.name for chunk in presets)
dialogues = "\n".join(
⋮----
def render_srt(chunks: Sequence[CaptionChunk]) -> str
⋮----
blocks: list[str] = []
⋮----
lines = [
⋮----
def _atomic_write(path: Path, text: str) -> None
⋮----
ass_text = render_ass(chunks, highlight_mode, animate=animate)
srt_text = render_srt(chunks)
⋮----
def validate_ass_file(path: Path) -> bool
⋮----
text = Path(path).read_text(encoding="utf-8-sig")
⋮----
required = (
````

## File: vf-captions/src/vf_captions/cli.py
````python
"""Command line interface for vf-captions."""
⋮----
from .mcp_server import (  # noqa: E402
⋮----
from .pipeline import replay_captions_project  # noqa: E402
⋮----
def _parse_range(raw: str) -> dict[str, Any]
⋮----
parts = raw.split(":")
⋮----
payload: dict[str, Any] = {
⋮----
def _print(payload: dict[str, Any]) -> int
⋮----
def _parse_text_corrections(raw: str) -> dict[str, str]
⋮----
text = raw
⋮----
text = Path(raw[1:]).read_text(encoding="utf-8-sig")
payload = json.loads(text)
⋮----
def main(argv: list[str] | None = None) -> int
⋮----
parser = argparse.ArgumentParser(prog="vf-captions")
subparsers = parser.add_subparsers(dest="command", required=True)
⋮----
presets_parser = subparsers.add_parser("presets")
⋮----
suggest_parser = subparsers.add_parser("suggest-smart")
⋮----
generate_parser = subparsers.add_parser("generate")
⋮----
replay_parser = subparsers.add_parser("replay")
⋮----
render_parser = subparsers.add_parser("render")
⋮----
args = parser.parse_args(argv)
⋮----
ranges = [
⋮----
glossary = [
⋮----
text_corrections = (
⋮----
replayed = replay_captions_project(Path(args.job_state))
````

## File: vf-captions/src/vf_captions/models.py
````python
"""Pydantic contracts for selective caption generation."""
⋮----
CaptionMode = Literal["full", "first_30s", "smart", "ranges"]
⋮----
class SmartCaptionMoment(BaseModel)
⋮----
model_config = ConfigDict(extra="forbid")
⋮----
start_sec: float = Field(ge=0.0)
end_sec: float = Field(gt=0.0)
score: float
is_hook: bool = False
preset: str = ""
text: str = ""
signals: list[str] = Field(default_factory=list)
caption_size: CaptionSize | None = None
caption_position: CaptionPosition | None = None
⋮----
@model_validator(mode="after")
    def _check_bounds(self) -> SmartCaptionMoment
⋮----
class CaptionRange(BaseModel)
⋮----
@model_validator(mode="after")
    def _check_bounds(self) -> CaptionRange
⋮----
class CaptionWordTiming(BaseModel)
⋮----
text: str = Field(
⋮----
end_sec: float = Field(ge=0.0)
line_index: int = Field(default=0, ge=0)
⋮----
@model_validator(mode="after")
    def _check_bounds(self) -> CaptionWordTiming
⋮----
class CaptionChunk(BaseModel)
⋮----
words: list[CaptionWordTiming] = Field(min_length=1)
⋮----
preset: CaptionStylePreset
avoid_bottom_overlap: bool = False
⋮----
@model_validator(mode="after")
    def _check_bounds(self) -> CaptionChunk
⋮----
class CaptionPlan(BaseModel)
⋮----
schema_version: Literal[1] = 1
source_video: str = ""
width: int = Field(gt=0)
height: int = Field(gt=0)
fps_num: int = Field(default=30, gt=0)
fps_den: int = Field(default=1, gt=0)
preset: str = "auto"
caption_size: CaptionSize = "pequena"
caption_position: CaptionPosition = "bottom"
sizes_used: list[str] = Field(default_factory=list)
caption_mode: CaptionMode = "full"
highlight_mode: Literal["active_word", "karaoke_fill"] = "active_word"
tail_linger_sec: float = Field(default=0.22, ge=0.0)
timing_offset_ms: int = 0
selected_moments: list[SmartCaptionMoment] = Field(
range_presets: list[dict[str, Any]] = Field(default_factory=list)
reused_cut_alignments: int = Field(default=0, ge=0)
reused_cut_alignments_unit: str = "sentences"
reused_cut_words_count: int = Field(default=0, ge=0)
selection_diff: list[dict[str, Any]] = Field(default_factory=list)
collision_shifts: int = Field(default=0, ge=0)
clamped_chunks_count: int = Field(default=0, ge=0)
chunks: list[CaptionChunk] = Field(default_factory=list)
dialogue_count: int = Field(default=0, ge=0)
⋮----
class CaptionGenerateResult(BaseModel)
⋮----
kdenlive_path: str = ""
ass_path: str = ""
srt_path: str = ""
manifest_path: str = ""
job_state_path: str = ""
caption_plan_path: str = ""
preset_used: str = ""
chunk_count: int = Field(default=0, ge=0)
⋮----
transcript_origin: str = ""
alignment_applied: bool = False
aligned_sentences: int = Field(default=0, ge=0)
⋮----
reuse_reason: str = ""
effective_tail_linger_sec: float = Field(default=0.0, ge=0.0)
tail_linger_note: str = ""
warnings: list[str] = Field(default_factory=list)
⋮----
alignment_reason: str = ""
````

## File: vf-motion/src/vf_motion/cli.py
````python
"""Command line interface for vf-motion."""
⋮----
from .mcp_server import (  # noqa: E402
⋮----
def _print(payload: dict[str, Any]) -> int
⋮----
def _read_json(raw: str) -> Any
⋮----
path = Path(raw).expanduser()
⋮----
def main(argv: list[str] | None = None) -> int
⋮----
parser = argparse.ArgumentParser(prog="vf-motion")
subparsers = parser.add_subparsers(dest="command", required=True)
⋮----
health_parser = subparsers.add_parser("health")
⋮----
locate_parser = subparsers.add_parser("locate-phrase")
⋮----
camera_fx_parser = subparsers.add_parser("suggest-camera-fx")
⋮----
graphic_parser = subparsers.add_parser("render-graphic")
⋮----
scroll_parser = subparsers.add_parser("capture-web-scroll")
⋮----
apply_parser = subparsers.add_parser("apply")
⋮----
review_parser = subparsers.add_parser("apply-review")
⋮----
status_parser = subparsers.add_parser("status")
⋮----
cancel_parser = subparsers.add_parser("cancel")
⋮----
render_parser = subparsers.add_parser("render")
⋮----
args = parser.parse_args(argv)
⋮----
params = _read_json(args.params)
⋮----
items = _read_json(args.items)
````

## File: vf-broll/src/vf_broll/models.py
````python
"""Pydantic contracts for vf-broll."""
⋮----
FitMode = Literal["auto", "cover", "blur_bg", "custom_bg"]
KenBurnsMotion = Literal[
BrollKind = Literal["video", "image"]
BrollProvider = Literal[
⋮----
class BrollCandidate(BaseModel)
⋮----
model_config = ConfigDict(extra="forbid")
⋮----
candidate_id: str = Field(min_length=1)
kind: BrollKind
provider: BrollProvider
title: str = ""
creator: str = ""
license: str = "unknown"
license_version: str = ""
relevance_score: float = Field(default=0.0, ge=0.0, le=1.0)
attribution_required: bool = False
download_location: str = ""
source_url: str = ""
download_url: str = ""
local_path: str = ""
width: int = Field(default=0, ge=0)
height: int = Field(default=0, ge=0)
duration_sec: float = Field(default=0.0, ge=0.0)
query: str = ""
⋮----
class BrollSlotSuggestion(BaseModel)
⋮----
start_sec: float = Field(ge=0.0)
end_sec: float = Field(gt=0.0)
spoken_context: str = ""
suggested_queries: list[str] = Field(
recommended_kind: BrollKind = "video"
suggested_motion: KenBurnsMotion = "zoom_in"
score: float = 0.0
signals: list[str] = Field(default_factory=list)
anchor_word: str = ""
anchor_word_sec: float = 0.0
covered_text: str = ""
transition: Literal["auto", "fade", "cut"] = "auto"
⋮----
@model_validator(mode="after")
    def _check_bounds(self) -> BrollSlotSuggestion
⋮----
class BrollPlacement(BaseModel)
⋮----
asset_id: str = Field(
candidate_id: str = ""
⋮----
kind: BrollKind = "video"
start_sec: float = Field(default=0.0, ge=0.0)
end_sec: float = Field(default=0.0, ge=0.0)
source_in_sec: float = Field(default=0.0, ge=0.0)
motion: KenBurnsMotion = "zoom_in"
zoom_factor: float = Field(default=1.06, ge=1.0, le=1.18)
fade_in_sec: float = Field(default=0.20, ge=0.0, le=1.0)
fade_out_sec: float = Field(default=0.20, ge=0.0, le=1.0)
⋮----
z_hint: int = Field(default=10, ge=1, le=35)
approved: bool = True
⋮----
provider: str = "local"
⋮----
fit_mode: FitMode = "auto"
background_image_path: str = ""
⋮----
anchor_word_sec: float | None = None
⋮----
anchor_phrase: str = ""
duration_sec: float | None = Field(default=None, gt=0.0)
alternatives: list[dict[str, Any]] = Field(default_factory=list)
⋮----
@model_validator(mode="after")
    def _check_bounds(self) -> BrollPlacement
⋮----
# Bounds are resolved at apply time via locate_phrase;
# explicit bounds, when given, must still be valid.
⋮----
class BrollApplyResult(BaseModel)
⋮----
output_dir: str = ""
kdenlive_path: str = ""
manifest_path: str = ""
review_html_path: str = ""
job_state_path: str = ""
placement_count: int = Field(default=0, ge=0)
approved_count: int = Field(default=0, ge=0)
warnings: list[str] = Field(default_factory=list)
duplicate_sources: list[str] = Field(default_factory=list)
````

## File: vf-captions/src/vf_captions/chunker.py
````python
"""Selective word-range chunking for karaoke captions."""
⋮----
MIN_WORD_SEC = 0.06
MIN_WORD_CS_SEC = 0.01
MAX_LAST_WORD_EXTENSION_SEC = 0.45
CHUNK_TAIL_EPS_SEC = 0.02
RANGE_TAIL_EPS_SEC = 0.35
⋮----
parsed = [
ordered = sorted(parsed, key=lambda item: item.start_sec)
⋮----
update: dict[str, object] = {}
⋮----
text = sentence.text.strip()
⋮----
tokens = text.split()
total_chars = sum(len(token) for token in tokens) or 1
start = sentence.edited_start_sec
end = sentence.edited_end_sec
duration = max(0.0, end - start)
result: list[tuple[str, float, float]] = []
elapsed = 0.0
⋮----
share = len(token) / total_chars * duration
word_start = start + elapsed
⋮----
"""Merge ASR-split hyphenated tokens, preserving the joined span."""
merged: list[tuple[str, float, float]] = []
index = 0
items = list(words)
⋮----
words = _merge_hyphen_tokens(_sentence_words(sentence))
⋮----
delta = timing_offset_ms / 1000.0
shifted = [
upper_cap = edited_duration_sec
⋮----
upper_cap = max(
⋮----
sentence_end = sentence.edited_end_sec + delta
⋮----
extended = min(
⋮----
last_end = extended
⋮----
extended = min(last_start + min_last_word_sec, upper_cap)
⋮----
stretched_cap = last_start + max(
⋮----
last_end = max(last_start + MIN_WORD_SEC, stretched_cap)
⋮----
repaired: list[tuple[str, float, float]] = []
previous_end = 0.0
⋮----
start = max(start, previous_end)
start = min(start, edited_duration_sec)
end = max(end, start + MIN_WORD_SEC)
⋮----
next_start = shifted[index + 1][1]
end = min(end, max(start + MIN_WORD_CS_SEC, next_start))
end = min(end, edited_duration_sec)
⋮----
end = min(edited_duration_sec, start + MIN_WORD_CS_SEC)
⋮----
previous_end = end
⋮----
def _correction_token(token: str) -> str
⋮----
"""Replace ASR phrases case-insensitively, preserving word spans.

    A multi-word source (``"team minis"``) merges into the replacement
    span ``[first.start, last.end]``; a multi-word replacement splits
    that span evenly across its tokens, keeping monotonic timings.
    """
⋮----
patterns: list[tuple[list[str], str]] = []
⋮----
source_tokens = [
⋮----
corrected: list[tuple[str, float, float]] = []
⋮----
matched = False
⋮----
width = len(source_tokens)
window = words[index : index + width]
⋮----
span_start = window[0][1]
span_end = window[-1][2]
⋮----
replacement_words = replacement.split()
share = (span_end - span_start) / len(replacement_words)
⋮----
matched = True
⋮----
selected: list[
⋮----
next_sentence_start = (
repaired = _repair_sentence_words(
repaired = _apply_text_corrections(repaired, text_corrections)
⋮----
midpoint = (start + end) / 2.0
chosen = _chosen_range(midpoint, ranges)
⋮----
style = resolve_preset(
effective_size: CaptionSize = (
effective_position: CaptionPosition = (
sized = apply_size_and_position(
overridden = _apply_overrides(
⋮----
overridden = apply_theme_to_preset(overridden, theme)
⋮----
normalised: list[
⋮----
next_start = selected[index + 1][1]
⋮----
end = start + MIN_WORD_CS_SEC
⋮----
"""Extend chunk tails; return ``(clamped, reason)`` when limited."""
⋮----
clamped = False
clamp_reason = ""
⋮----
next_limit = (
limit = min(next_limit, edited_duration_sec)
⋮----
active = _active_tail_range(chunk, ranges)
⋮----
limit = min(limit, active.end_sec + RANGE_TAIL_EPS_SEC)
desired = chunk.end_sec + tail_linger_sec
target = min(limit, desired)
⋮----
clamped = True
⋮----
clamp_reason = "range_end"
⋮----
clamp_reason = "edited_duration"
⋮----
clamp_reason = "next_chunk_gap"
⋮----
def _apply_last_word_ceiling(chunks: list[CaptionChunk]) -> None
⋮----
"""Cap word durations at the physical anti-stuck ceiling.

    Applies to every word followed by silence (>= 0.40 s gap) or
    ending a chunk: ``max(0.45, min(1.25, len*0.11 + 0.22))`` s.
    Also guarantees ``chunk.end_sec <= last_word.end_sec + 0.12``.
    """
⋮----
is_last = index == len(chunk.words) - 1
gap_after = (
⋮----
cap = max(
⋮----
last = chunk.words[-1]
⋮----
_PUNCT_ONLY = {",", ".", ";", ":", "!", "?"}
⋮----
def _capitalize_first_token(text: str) -> str
⋮----
"""Capitalize a lowercase first token, preserving brands.

    Tokens with digits (``n8n``) or a camelCase second character
    (``iPhone``) and all-caps acronyms are left untouched.
    """
⋮----
def _hygiene_chunk(chunk: CaptionChunk) -> CaptionChunk
⋮----
"""Collapse spaces, glue loose punctuation, capitalize start."""
texts: list[str] = []
⋮----
cleaned = " ".join(word.text.split())
cleaned = re.sub(r"\s+([,.;:!?])", r"\1", cleaned)
⋮----
kept_words = chunk.words[: len(texts)]
new_words = [
⋮----
"""Filter transcript words by ranges and group them into caption chunks."""
project_width = width or transcript.width
project_height = height or transcript.height
explicit_ranges = bool(ranges)
parsed_ranges = _normalise_ranges(ranges)
⋮----
parsed_ranges = [
selected = _selected_words(
requested_tail_linger_sec = float(tail_linger_sec)
effective_tail_linger_sec = min(
normalised = _normalise_words(selected)
⋮----
chunks: list[CaptionChunk] = []
current_words: list[CaptionWordTiming] = []
current_style: CaptionStylePreset | None = None
current_size: CaptionSize = "pequena"
current_position: CaptionPosition = "bottom"
line_index = 0
line_words = 0
line_chars = 0
⋮----
def flush() -> None
⋮----
current_words = []
current_style = None
⋮----
current_style = style
current_size = size
current_position = position
separator = 1 if line_words > 0 else 0
line_too_long = (
⋮----
covers_all = (
⋮----
chunks = [_hygiene_chunk(chunk) for chunk in chunks]
capped_by_max = (
⋮----
reason = "max_0.25" if capped_by_max and not gap_clamped else gap_reason
````

## File: vf-motion/src/vf_motion/models.py
````python
"""Pydantic contracts for vf-motion."""
⋮----
MotionTemplateKind = Literal[
TemplateKind = MotionTemplateKind
MotionDockKind = Literal[
ScreenZone = Literal[
MotionPlacementKind = Literal[
CameraFxKind = Literal[
⋮----
CameraFxMode = Literal["semantic", "hybrid", "cadence"]
⋮----
HYBRID_CAMERA_FX_STYLES: tuple[CameraFxKind, ...] = (
PerspectivePreset = Literal["tilt_left", "tilt_right", "custom"]
⋮----
def _require_param(params: dict[str, Any], key: str, template: str) -> Any
⋮----
value = params.get(key)
⋮----
value_to = _require_param(params, "value_to", template)
⋮----
bars = _require_param(params, "bars", template)
⋮----
value = bar.get("value")
⋮----
points = params.get("points")
⋮----
slices = params.get("slices")
⋮----
total = 0.0
⋮----
rows = _require_param(params, "rows", template)
⋮----
steps = params.get("steps")
⋮----
items = _require_param(params, "items", template)
⋮----
lines = params.get("lines")
code = params.get("code")
has_lines = (
has_code = isinstance(code, str) and bool(code.strip())
⋮----
nodes = params.get("nodes")
⋮----
class MotionGraphicSpec(BaseModel)
⋮----
model_config = ConfigDict(extra="forbid")
⋮----
template: MotionTemplateKind
params: dict[str, Any] = Field(default_factory=dict)
duration_sec: float = Field(default=3.5, gt=0.0, le=60.0)
width: int = Field(default=1920, gt=0)
height: int = Field(default=1080, gt=0)
fps: int = Field(default=30, gt=0)
⋮----
@model_validator(mode="after")
    def _check_params(self) -> MotionGraphicSpec
⋮----
class WebScrollSpec(BaseModel)
⋮----
url: str = Field(min_length=1)
width: int = Field(default=1280, gt=0)
height: int = Field(default=720, gt=0)
⋮----
duration_sec: float = Field(default=5.0, gt=0.0, le=120.0)
scroll_speed_px_s: float = Field(default=120.0, ge=0.0)
⋮----
@model_validator(mode="after")
    def _check_url(self) -> WebScrollSpec
⋮----
class TextBehindSpec(BaseModel)
⋮----
start_sec: float = Field(ge=0.0)
end_sec: float = Field(gt=0.0)
text: str = Field(min_length=1)
subtitle: str = ""
accent_color: str = "#FFD60A"
⋮----
@model_validator(mode="after")
    def _check_bounds(self) -> TextBehindSpec
⋮----
class Perspective25DSpec(BaseModel)
⋮----
preset: PerspectivePreset = "tilt_left"
corners: KdenliveCornersSpec | None = None
feather: float = Field(default=0.1, ge=0.0, le=1.0)
⋮----
@model_validator(mode="after")
    def _check_preset(self) -> Perspective25DSpec
⋮----
class CameraFxSuggestion(BaseModel)
⋮----
effect: CameraFxKind
reason: str = ""
score: float = 0.0
signals: list[str] = Field(default_factory=list)
spoken_text: str = ""
trigger_reason: str = ""
⋮----
@model_validator(mode="after")
    def _check_bounds(self) -> CameraFxSuggestion
⋮----
class MotionPlacement(BaseModel)
⋮----
asset_id: str = Field(
kind: MotionPlacementKind
start_sec: float = Field(default=0.0, ge=0.0)
end_sec: float = Field(default=0.0, ge=0.0)
local_path: str = ""
anchor_text: str = ""
enforce_reading_time: bool = True
allow_broll_overlap: bool = False
template: MotionTemplateKind | None = None
⋮----
duration_sec: float | None = Field(default=None, gt=0.0)
preset: str = ""
⋮----
text: str = ""
⋮----
source_start_sec: float = Field(default=0.0, ge=0.0)
url: str = ""
⋮----
effect: CameraFxKind | None = None
theme: str = "default"
theme_path: str = ""
fallback_on_matte_error: bool = False
allow_matte_download: bool = False
screen_zone: ScreenZone | None = None
dock: MotionDockKind = "auto"
polish: bool = True
approved: bool = True
title: str = ""
provider: str = "local"
creator: str = ""
license: str = "local_curated"
license_version: str = ""
source_url: str = ""
⋮----
@model_validator(mode="after")
    def _check_placement(self) -> MotionPlacement
⋮----
anchor_derived = (
⋮----
is_webm = self.local_path.casefold().endswith(".webm")
⋮----
class MotionApplyResult(BaseModel)
⋮----
output_dir: str = ""
kdenlive_path: str = ""
manifest_path: str = ""
review_html_path: str = ""
job_state_path: str = ""
placement_count: int = Field(default=0, ge=0)
approved_count: int = Field(default=0, ge=0)
result_json_path: str = ""
warnings: list[str] = Field(default_factory=list)
status: Literal["running", "completed", "partial", "failed"] = (
items_status: list[dict[str, Any]] = Field(default_factory=list)
items_total: int = Field(default=0, ge=0)
items_completed: int = Field(default=0, ge=0)
eta_sec: float | None = None
caption_collisions_avoided: int = 0
````

## File: vf-captions/src/vf_captions/mcp_server.py
````python
"""FastMCP server for selective Kdenlive captions."""
⋮----
mcp = FastMCP("vf-captions", version=__version__)
⋮----
_FIX_HINTS = {
⋮----
def _error_code(exc: Exception) -> str
⋮----
message = str(exc)
⋮----
def _tool_error(fn: Callable[..., Any], exc: Exception) -> dict[str, Any]
⋮----
code = _error_code(exc)
⋮----
def tool_guard(fn: Callable[..., Any]) -> Callable[..., Any]
⋮----
signature = inspect.signature(fn)
⋮----
@wraps(fn)
    def guarded(*args: Any, **kwargs: Any) -> dict[str, Any]
⋮----
guarded.__signature__ = signature  # type: ignore[attr-defined]
⋮----
def _health_payload() -> dict[str, Any]
⋮----
ffmpeg: str | None = None
ffprobe: str | None = None
nvenc_payload: dict[str, object] | None = None
⋮----
ffmpeg = find_ffmpeg()
⋮----
ffprobe = find_ffprobe()
⋮----
nvenc_payload = asdict(probe_nvenc())
⋮----
melt = find_melt()
⋮----
def run_self_check() -> dict[str, Any]
⋮----
"""Return the health payload used by installers and setup_local."""
⋮----
def _read_transcript(path: Path) -> EditedTranscript
⋮----
loaded = load_job_transcript(job_state_path)
⋮----
job_path = Path(job_state_path).expanduser()
job = read_json_model(job_path, JobState)
raw = transcript_path or job.edited_transcript_path
⋮----
path = Path(raw).expanduser()
⋮----
path = job_path.parent / path
⋮----
video = Path(video_path).expanduser().resolve()
⋮----
@tool_guard
def captions_health_impl(work_dir: str = "") -> dict[str, Any]
⋮----
"""Report FFmpeg, melt, NVENC, fonts, ASR and package versions."""
⋮----
@mcp.tool
def captions_health(work_dir: str = "") -> dict[str, Any]
⋮----
"""List the five elegant caption presets by orientation."""
presets = list_presets(
⋮----
"""Generate a Kdenlive-first caption project without intermediate MP4."""
result = generate_captions_project(
⋮----
"""Suggest smart caption moments without writing project files."""
transcript = _suggest_transcript(
suggest_kwargs: dict[str, Any] = {}
⋮----
_job_path = Path(job_state_path).expanduser()
⋮----
_job = read_json_model(_job_path, JobState)
except Exception:  # noqa: BLE001 - windows are best-effort
_job = None
⋮----
_profile = None
_profile_name = str(
⋮----
_profile = load_channel_profile(
except Exception:  # noqa: BLE001 - unknown profile: defaults
⋮----
_allow_over = bool(
⋮----
moments = select_smart_caption_ranges(
total = sum(
duration = transcript.edited_duration_sec
⋮----
"""Render a caption .kdenlive to MP4 explicitly via melt."""
result = render_captions_kdenlive(
⋮----
def main(argv: list[str] | None = None) -> int
⋮----
parser = argparse.ArgumentParser(prog="vf-captions-mcp")
⋮----
args = parser.parse_args(argv)
⋮----
payload = run_self_check()
````

## File: vf-motion/src/vf_motion/mcp_server.py
````python
"""FastMCP server for Web Animation motion graphics."""
⋮----
mcp = FastMCP("vf-motion", version=__version__)
⋮----
_TEMPLATE_KINDS: tuple[MotionTemplateKind, ...] = tuple(
⋮----
)  # type: ignore[assignment]
⋮----
_FIX_HINTS = {
⋮----
def _error_code(exc: Exception) -> str
⋮----
message = str(exc)
⋮----
def _tool_error(fn: Callable[..., Any], exc: Exception) -> dict[str, Any]
⋮----
code = _error_code(exc)
⋮----
def tool_guard(fn: Callable[..., Any]) -> Callable[..., Any]
⋮----
signature = inspect.signature(fn)
⋮----
@wraps(fn)
    def guarded(*args: Any, **kwargs: Any) -> dict[str, Any]
⋮----
guarded.__signature__ = signature  # type: ignore[attr-defined]
⋮----
def _frei0r_corners_ok(melt: Path | None) -> bool
⋮----
completed = subprocess.run(
⋮----
def _health_payload(smoke_matte: bool = False) -> dict[str, Any]
⋮----
ffmpeg: str | None = None
ffprobe: str | None = None
nvenc_payload: dict[str, object] | None = None
⋮----
ffmpeg = find_ffmpeg()
⋮----
ffprobe = find_ffprobe()
⋮----
nvenc_payload = asdict(probe_nvenc())
⋮----
melt = find_melt()
browser = find_windows_browser()
matte_report = matte_health_check(smoke_test=smoke_matte)
⋮----
def run_self_check() -> dict[str, Any]
⋮----
"""Return the health payload used by installers and setup_local."""
⋮----
"""Report FFmpeg, melt, NVENC, browser, Playwright and matte."""
⋮----
@tool_guard
def motion_templates_impl() -> dict[str, Any]
⋮----
"""List the sixteen Web Animation templates and example parameters."""
templates = list_templates()
⋮----
@mcp.tool
def motion_templates() -> dict[str, Any]
⋮----
"""Locate a word/phrase in the job transcript exactly."""
transcript = load_job_transcript(job_state_path)
⋮----
matches = locate_phrase(
⋮----
"""Render one transparent WebM graphic asset."""
⋮----
spec = MotionGraphicSpec(
⋮----
template=template,  # type: ignore[arg-type]
⋮----
safe_name = (
output = Path(output_dir)
⋮----
dest = output / f"{safe_name}.webm"
html_content = render_template(
probe = render_html_alpha_webm(
⋮----
"""Capture a scrolling web page to MP4 via local Edge/Chrome."""
spec = WebScrollSpec(
⋮----
dest = output / f"{safe_name}.mp4"
probe = capture_web_scroll_mp4(
⋮----
def _resolve_from(base: Path, raw: str) -> Path
⋮----
path = Path(raw).expanduser()
⋮----
broll_manifest: StageManifest | None = None
motion_manifest: StageManifest | None = None
⋮----
job_path = Path(job_state_path).expanduser()
job = read_json_model(job_path, JobState)
raw = transcript_path or job.edited_transcript_path
⋮----
path = _resolve_from(job_path.parent, raw)
⋮----
transcript = read_json_model(path, EditedTranscript)
⋮----
broll_raw = job.manifests.get("broll")
⋮----
broll_path = _resolve_from(job_path.parent, broll_raw)
⋮----
broll_manifest = read_json_model(
⋮----
broll_manifest = None
motion_raw = job.manifests.get("motion")
⋮----
motion_path = _resolve_from(job_path.parent, motion_raw)
⋮----
motion_manifest = read_json_model(
⋮----
motion_manifest = None
⋮----
video = Path(video_path).expanduser().resolve()
⋮----
"""Suggest semantic V1 camera effects, avoiding B-roll and WebMs."""
⋮----
base_timeline = None
⋮----
_job = read_json_model(
base_timeline = _load_base(
except Exception:  # noqa: BLE001 - snap is best-effort here
⋮----
_profile = resolve_job_profile(job_state_path or None)
⋮----
effective_mode = mode or _profile.camera_fx_mode or "semantic"
effective_allowed = allowed_effects
⋮----
effective_allowed = list(_profile.camera_fx_styles)
_occupancy = None
⋮----
_occupancy = load_timeline_occupancy(
except Exception:  # noqa: BLE001 - occupancy is best-effort
⋮----
suggestions = suggest_camera_fx(
⋮----
allowed_effects=effective_allowed,  # type: ignore[arg-type]
⋮----
"""Suggest semantic V1 camera effects, avoiding B-roll and WebMs.

    ``max_effects=0`` usa a cota proporcional automática; gatilhos
    somente em ênfases semânticas reais (hook, pivô, métrica com
    unidade, pergunta direta, fechamento). ``mode`` aceita
    ``semantic`` (default do perfil), ``hybrid`` ou ``cadence``;
    ``allowed_effects`` restringe os efeitos emitidos.
    """
⋮----
"""Apply motion items to a cumulative Kdenlive project."""
result = apply_motion_project(
⋮----
"""Apply motion items to a cumulative Kdenlive project.

    Cada item tem ``kind`` (graphic, perspective_25d, text_behind,
    web_scroll, camera_fx), ``start_sec``/``end_sec`` e ``asset_id``
    opcional (auto g01/persp01/tb01). ``graphic`` aceita ``template``
    com ``params`` (ex.: kpi_counter com ``value_to`` float) ou
    ``local_path`` de WebM pré-renderizado com alfa; ``anchor_text``
    sincroniza o início à palavra falada e
    ``enforce_reading_time`` garante o tempo mínimo de leitura.
    ``perspective_25d`` usa ``preset`` tilt_left/tilt_right (ou
    ``corners`` custom) com ``local_path``.
    """
⋮----
@tool_guard
def motion_status_impl(output_dir: str) -> dict[str, Any]
⋮----
"""Report a motion apply job (running or persisted result)."""
⋮----
@mcp.tool
def motion_status(output_dir: str) -> dict[str, Any]
⋮----
@tool_guard
def motion_cancel_impl(output_dir: str) -> dict[str, Any]
⋮----
"""Cancel a running motion apply job in this output directory."""
⋮----
"""Reapply reviewed motion placements and refresh downstream."""
⋮----
@mcp.tool
def motion_cancel(output_dir: str) -> dict[str, Any]
⋮----
"""Render a motion .kdenlive to MP4 explicitly via melt."""
result = render_motion_kdenlive(
⋮----
def main(argv: list[str] | None = None) -> int
⋮----
parser = argparse.ArgumentParser(prog="vf-motion-mcp")
⋮----
args = parser.parse_args(argv)
⋮----
payload = run_self_check()
````

## File: recipes/shorts.md
````markdown
# Shorts — `/shorts`

Três Shorts 9:16 distintos a partir do vídeo longo, sem MP4 automático.

Reuso global (antes de decupar): rode `vf-core cache-status <video>`
(ou `cut_reuse_or_status`) — havendo decupagem verificada no
`_vf_cache/` do vídeo, clone direto via `vf-core clone-base-job`
(**zero re-execução de Whisper**; um Whisper só por vídeo entre
todos os projetos); só rode o `vf-cut` completo sem cache ou
para ajuste pedido na decupagem.

## Ativação

Digite `/shorts` ou peça *"corta 3 shorts do vídeo na pasta raiz"*.

## Fluxo

1. Se ainda não houver job do vídeo longo, rode `/decupar` (receita
   `vf-cut`) para obter `job_state_path`, `BaseTimeline` e
   `EditedTranscript`. No plano final do vídeo longo, use
   `align_scope="all_kept"` para o `aligned_words.json` propagado
   aos Shorts cobrir todos os clipes mantidos. Com
   `scene_map.json` no job (de `vf-core scene-map`), o tracking
   reutiliza as medições de rosto/tela sem re-rodar OpenCV.
2. `shorts_health` → `shorts_suggest_hooks(max_hooks=5)` e escolha
   **3 ganchos distintos** (se o vídeo for curto demais para 3 janelas sem
   sobreposição, avise explicitamente e gere quantas couberem). Com
   `scene_map.json` no job, os hooks expõem `has_face_ratio`,
   `pip_corner_ratio` e `screen_recording_ratio`: evite hooks com
   `pip_corner_risk_avoid_full_face_or_split` (PiP de canto) —
   prefira apresentador centralizado (`full_face`) ou trecho de
   tela (`screen_speaker_split`).
3. Crie os três projetos com `shorts_create` usando
   `generate_qa_sheet=True` (cada Short gera seu
   `qa_contact_sheet.png` vertical 9:16):
   - `short_01/short_01.kdenlive` com `layout="full_face"`;
   - `short_02/short_02.kdenlive` com `layout="split_screen"` usando um
     B-roll da etapa de vídeo longo em `bottom_media_path` (`.mp4` ou
     `.mkv`; `bottom_fit_mode="cover"`, metade inferior 100% preenchida);
   - `short_03/short_03.kdenlive` com `layout="screen_speaker_split"`
     (cabeça/ombros na metade superior com crop seguro `tight_head` —
     rosto inteiro, nunca cortado na borda — e a tela apresentada na
     inferior: mesma fonte recortada longe da facecam de canto ou
     `bottom_media_path`; `bottom_fit_mode="blur_bg"` compõe fundo
     desfocado quando a mídia inferior não for 16:9). Sem
   `bottom_media_path` e sem `scene_map`, a V2 espelha **cada
   segmento decupado** da V1; com `scene_map`, só segmentos de
   tela (`screen_frac >= 0.35`) são espelhados e os segmentos de
   apresentador full viram `full_face` em tela cheia na V1 (sem
   duplicar a apresentadora em cima e embaixo). O crop do
   apresentador é por segmento.
   Os três layouts (`full_face`, `split_screen`,
   `screen_speaker_split`) usam `compute_safe_face_crop`: 100% da
   caixa facial (`bw`/`bh`) dentro do crop, sem corte na borda.
   Confira `tracking_method`/`speaker_cx_median`/`warnings` de cada um
   (`face_tracking_fallback_centered` quando centrado; `speaker_x_hint`
   força `manual_hint`) e o diagnóstico `segment_tracking`
   (`reason`, `mean_luma`, `frames_decoded`, `suggested_speaker_x_hint`).
4. Para cada Short, rode `captions_generate(..., caption_mode="full",
   preset="opus_punch", align_words="auto"` e, opcionalmente,
   `theme="bernardes_ai"` ou `channel_profile="bernardes_ai"`) sobre o
   `job_state_path`
   daquele Short (reusa o alinhamento CTC propagado pelo
   `vf-shorts` — confira `reused_cut_alignments >= 1`), atualizando
   cada `short_0X.kdenlive` **no lugar** (in-place) com legendas 9:16.

5. **QA pós-legenda**: rode `vf-core qa-sheet
   <pasta-do-short>/short_XX.kdenlive --output-dir
   <pasta-do-short> --job-state <job_state_path>` (grid multi-frame
   9:16 com legendas e enquadramento em
   `_dados/relatorios/qa_contact_sheet.png`) e inspecione
   visualmente antes do relatório, conferindo 6+ quadros cobrindo
   início, meio e fim do Short (não só os primeiros segundos).

## Entrega

Mostre os 3 caminhos `.kdenlive` (`short_01`, `short_02`, `short_03`),
seus `SHORTS_UPLOAD.md` (título/descrição/hashtags prontos)
e os `qa_contact_sheet.png` de cada um (**inspecione visualmente**
cada contact sheet antes do relatório),
layout e janela de cada um, e só então pergunte se quer render opt-in via
`shorts_render`. Nenhum `.mp4` é gerado automaticamente.

## Organização final

Rode `vf-core organize-output <pasta-do-projeto>`: a raiz mantém
apenas `.kdenlive` (e `.mp4` opt-in) finais e, ao lado de cada
`.kdenlive`, o sidecar `<projeto>.kdenlive.ass` de legendas
(nunca movê-lo para `_dados/`); todo o restante vive em `_dados/`. Inspecione visualmente o `_dados/relatorios/qa_contact_sheet.png` (apresentador
centralizado nos Shorts) antes do relatório. Para o cache compartilhado,
`vf-cut reuse-or-status <video>` e `vf-core cache-status <video>` mostram o
reuso sem rodar Whisper de novo; rode `vf-core cache-prune <dir-do-cache>`
para expirar entradas antigas/excedentes do `_vf_cache/`.

`audio_apply`, `broll_apply`, `motion_apply` e `captions_generate` herdam automaticamente o `short_XX.kdenlive` do `JobState` do Short (sem exigir `project_name`). A rotação de `bottom_media_paths` é proporcional automática (janela de 4–6 s; cada mídia é preparada uma vez e reutilizada nos loops; mídia não exibida gera o warning `short_bottom_media_unused`).

## Cache compartilhado

`vf-core clone-base-job <video> <out> --channel-profile ...` sem
`--aggressiveness`/`--cut-mode` auto-seleciona a base verificada mais
recente do `_vf_cache/` e herda `scene_map.json` e `text_corrections`
do cache; `vf-core clean-cache <pasta>` funciona direto na raiz com
`_dados/`; `vf-core melt-path` mostra o melt ativo.
````

## File: vf-audio/src/vf_audio/providers.py
````python
"""Free music/SFX provider cascade with keyless fallbacks and WAV prep."""
⋮----
USER_AGENT = (
HTTP_TIMEOUT_SEC = 20.0
MAX_SFX_DURATION_SEC = 45.0
SFX_MAX_SOURCE_DURATION_SEC = 3.5
SFX_TRIM_FALLBACK_MAX_SEC = 12.0
_SFX_REJECT_TERMS = (
SFX_TRIM_MAX_SEC = 2.5
MIN_MUSIC_DURATION_SEC = 10.0
RETRY_STATUS_CODES = frozenset({429, 500, 502, 503, 504})
RETRY_DELAYS = (0.4, 1.2)
_VOCAL_BLOCKLIST = frozenset(
_SFX_WEATHER_BLOCKLIST = ("wind", "snow", "rain", "storm", "sonification")
_WHOOSH_SYNONYMS = {
_SFX_SPEECH_BLOCKLIST = (
AUDIO_EXTENSIONS = {".mp3", ".ogg", ".wav", ".flac", ".m4a"}
OPENVERSE_AUDIO_API = "https://api.openverse.org/v1/audio/"
WIKIMEDIA_API = "https://commons.wikimedia.org/w/api.php"
⋮----
def providers_status() -> dict[str, Any]
⋮----
"""Report optional API keys and keyless/local provider availability."""
⋮----
text = " ".join(str(raw or "").upper().split())
⋮----
label = "Public Domain" if "PUBLIC DOMAIN" in text else "CC0"
⋮----
slug_match = re.search(r"/LICENSES/([A-Z0-9-]+)", text)
⋮----
slug = slug_match.group(1)
⋮----
def _duration_acceptable(kind: AudioKind, duration_sec: float) -> bool
⋮----
folded = " ".join(str(field or "") for field in fields).casefold()
⋮----
def _is_rejected_sfx(*fields: str) -> bool
⋮----
classified = _classify_license(
⋮----
delays = list(RETRY_DELAYS if retry_delays is None else retry_delays)
⋮----
request_kwargs: dict[str, Any] = {
⋮----
response = client.get(url, **request_kwargs)
⋮----
response = _request_with_retry(
⋮----
def _clean_source_url(value: object) -> str
⋮----
text = str(value or "").strip()
⋮----
def _license_version_from_text(raw: object) -> str
⋮----
match = re.search(r"(\d+\.\d+)", str(raw or ""))
⋮----
def _clean_creator(raw: object) -> str
⋮----
raw = ", ".join(str(item) for item in raw if str(item).strip())
text = re.sub(r"<[^>]+>", " ", str(raw or ""))
text = " ".join(html.unescape(text).split())
⋮----
def _is_vocal_title(title: str) -> bool
⋮----
folded = unicodedata.normalize("NFKD", title.casefold())
folded = "".join(
tokens = set(re.findall(r"[a-z0-9]+", folded))
⋮----
def _safe_stem(value: str) -> str
⋮----
stem = re.sub(r"[^a-zA-Z0-9_-]+", "-", value).strip("-_")
⋮----
key = os.environ.get("FREESOUND_API_KEY", "")
⋮----
payload = _get_json(
candidates: list[AudioCandidate] = []
⋮----
previews = item.get("previews") or {}
download_url = previews.get("preview-hq-mp3")
⋮----
candidate = _online_candidate(
⋮----
client_id = os.environ.get("JAMENDO_CLIENT_ID", "")
⋮----
allowed = item.get("audiodownload_allowed")
⋮----
download_url = str(item["audiodownload"])
⋮----
download_url = str(item.get("audio") or "")
⋮----
raw_license = (
⋮----
download_url = item.get("url")
⋮----
pages = (payload.get("query") or {}).get("pages") or {}
⋮----
infos = page.get("imageinfo") or []
⋮----
info = infos[0]
mime = str(info.get("mime") or "")
download_url = info.get("url")
⋮----
metadata = info.get("extmetadata") or {}
⋮----
def _parse_ia_duration(raw: object) -> float
⋮----
text = str(raw).strip()
⋮----
total = 0.0
⋮----
total = total * 60.0 + float(part)
⋮----
docs = ((payload.get("response") or {}).get("docs") or [])[:limit]
⋮----
identifier = str(doc.get("identifier") or "")
⋮----
metadata_payload = _get_json(
metadata = metadata_payload.get("metadata") or {}
files = metadata_payload.get("files") or []
audio_files = [
⋮----
def _size(entry: dict[str, Any]) -> int
⋮----
mp3_files = [
pool = mp3_files or audio_files
chosen = max(pool, key=_size)
filename = str(chosen.get("name") or "")
⋮----
download_url = (
⋮----
duration_sec = _parse_ia_duration(
⋮----
root = Path(local_audio_dir).expanduser()
⋮----
collected: list[AudioCandidate] = []
⋮----
parent_name = path.parent.name.casefold()
⋮----
probe = probe_media(path)
⋮----
tokens = [
matching = [
pool = matching if matching else collected
⋮----
ffmpeg = find_ffmpeg()
⋮----
"""First 10 ms frame ≥ noise floor (10th pct) + 12 dB, in seconds."""
⋮----
frame = max(1, int(round(sample_rate * 0.010)))
usable = (audio.size // frame) * frame
⋮----
frames = audio[:usable].astype(np.float64).reshape(-1, frame)
rms = np.sqrt(np.mean(frames * frames, axis=1))
db = np.maximum(20.0 * np.log10(np.maximum(rms, 1e-9)), -80.0)
floor_db = float(np.percentile(db, 10))
hits = np.flatnonzero(db >= floor_db + 12.0)
⋮----
"""Cut the first burst ([onset−0,05, onset+trim]) with 0,08 s fade-out."""
⋮----
onset = _first_burst_onset_sec(audio, sample_rate)
⋮----
start_sec = max(0.0, onset - 0.05)
end_sec = onset + float(trim_sfx_max_sec)
duration_sec = max(0.05, end_sec - start_sec)
fade_start = max(0.0, duration_sec - 0.08)
⋮----
"""Convert valid audio to atomic PCM16 48 kHz stereo WAV.

    Long SFX (15–45 s) with ``kind="sfx"`` are trimmed to the first
    RMS burst (≤ ``trim_sfx_max_sec``); pure-silence SFX are rejected.
    """
source = Path(source_path).expanduser()
⋮----
dest = Path(dest_wav_path).expanduser()
⋮----
dest = dest.with_suffix(".wav")
⋮----
source_duration = float(probe_media(source).duration_sec)
⋮----
source_duration = 60.0
timeout_sec = compute_task_timeout(
temporary = dest.with_name(
⋮----
intermediate = dest.with_name(
⋮----
probe = probe_media(temporary)
⋮----
trimmed = dest.with_name(
⋮----
def _audio_suffix(url: str) -> str
⋮----
suffix = Path(url.split("?", 1)[0]).suffix.lower()
⋮----
"""Shared downloads dir when a shared cache is active."""
⋮----
"""First non-empty cached download for ``safe_id``, if any."""
⋮----
dest = downloads_dir / f"{safe_id}.wav"
temporary = downloads_dir / f".{safe_id}.{uuid4().hex}.tmp"
⋮----
pool_dir = Path(output_dir) / "audio_pool"
⋮----
stem = _safe_stem(candidate.candidate_id)
dest = pool_dir / f"{stem}.wav"
cached = _cached_download(downloads_dir, stem)
⋮----
probe = probe_media(dest)
⋮----
raw_temp = pool_dir / (
download_timeout = compute_task_timeout(
⋮----
validated = candidate.model_copy(
⋮----
_VOCAL_TERMS = _VOCAL_BLOCKLIST
⋮----
_COVERR_MUSIC_UNAVAILABLE = False
⋮----
def _set_coverr_music_unavailable() -> None
⋮----
_COVERR_MUSIC_UNAVAILABLE = True
⋮----
key = os.environ.get("COVERR_API_KEY", "")
⋮----
items = payload
⋮----
items = (
⋮----
items = []
⋮----
title = str(item.get("title") or item.get("name") or query)
tags = item.get("tags") or []
tag_text = (
description = str(item.get("description") or "")
⋮----
download_url = ""
⋮----
value = item.get(field)
⋮----
download_url = value
⋮----
creator_raw = (
raw_license = item.get("license") or "CC0"
⋮----
default = [
⋮----
default = ["local", *default]
⋮----
ordered: list[str] = []
⋮----
catalog_path = Path(output_dir) / "audio_catalog.json"
catalog: dict[str, Any] = {}
⋮----
existing = json.loads(
⋮----
existing = None
⋮----
catalog = existing
⋮----
temporary = catalog_path.with_name(
⋮----
def _norm(value: str) -> str
⋮----
def cleanup_unused_audio_pool(output_dir: Path) -> dict[str, Any]
⋮----
"""Delete ``audio_pool/`` files not referenced by the audio manifest.

    Fails closed when ``manifests/audio.json`` is missing. The pool
    catalog JSON is never removed.
    """
output = Path(output_dir)
manifest_path = next(
⋮----
payload = json.loads(manifest_path.read_text(encoding="utf-8-sig"))
referenced_paths: set[str] = set()
referenced_names: set[str] = set()
⋮----
def _add_reference(raw: object) -> None
⋮----
resolved = Path(raw).expanduser()
⋮----
resolved = output / resolved
⋮----
assets = payload.get("assets") if isinstance(payload, dict) else None
⋮----
meta = payload.get("meta") if isinstance(payload, dict) else None
⋮----
pool_dir = output / "audio_pool"
removed: list[str] = []
_pool_dirs = [pool_dir, output / "_dados" / "assets" / "audio"]
⋮----
"""Ranked candidates from the approved-media folder."""
files = list_approved_media(
⋮----
def _score(path: Path) -> int
⋮----
haystack = f"{path.parent.name} {path.stem}".casefold()
⋮----
ranked = sorted(files, key=lambda p: (-_score(p), str(p)))
⋮----
suffix_hash = hashlib.sha1(
⋮----
"""Cascade free providers, download valid audio and return warnings."""
⋮----
query = query.strip()
⋮----
resolved_min_duration = (
sfx_max_duration = (
order = _provider_order(
⋮----
results: list[AudioCandidate] = []
warnings: list[str] = []
⋮----
_approved = _approved_audio_candidates(
⋮----
results = _approved[:limit]
⋮----
cache = (
sfx_long_filtered = {"value": False}
deferred_sfx: list[tuple[str, AudioCandidate, str]] = []
cache_key = "|".join(
⋮----
cached_items = cache.get("audio", cache_key)
⋮----
restored: list[AudioCandidate] = []
cache_valid = True
⋮----
restored_candidate = (
except Exception:  # noqa: BLE001 - stale cache refetches
cache_valid = False
⋮----
def collect(effective_query: str, client: httpx.Client) -> None
⋮----
provider_query = effective_query
⋮----
provider_query = f"{effective_query} instrumental"
⋮----
remaining = limit - len(results)
⋮----
candidates = _local_candidates(
⋮----
candidates = _freesound_candidates(
⋮----
candidates = []
⋮----
candidates = _coverr_music_candidates(
⋮----
status = (
⋮----
candidates = _jamendo_candidates(
⋮----
candidates = _openverse_candidates(
⋮----
candidates = _archive_candidates(
⋮----
candidates = _wikimedia_candidates(
⋮----
validated = _download_prepared(
⋮----
validated = validated.model_copy(
⋮----
known = {
fallback_tokens = list(known) or tokens[:1]
family_token = next(
⋮----
before = len(results)
⋮----
folded_query = query.casefold()
matched: list[str] = []
⋮----
terms = [category, *spec["queries"]]
⋮----
_trim_warned = False
⋮----
_trim_warned = True
⋮----
_validated = _download_prepared(
⋮----
_validated = _validated.model_copy(
⋮----
long_tracks = [
⋮----
results = long_tracks
⋮----
results = sorted(
````

## File: vf-shorts/src/vf_shorts/pipeline.py
````python
"""9:16 Shorts pipeline: slicing, face-tracked cover and split-screen."""
⋮----
_IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp"}
_VIDEO_EXTENSIONS = {".mp4", ".mkv", ".webm", ".mov", ".m4v"}
⋮----
def _resolve_path(base: Path, raw: str) -> Path
⋮----
path = Path(raw).expanduser()
⋮----
raw = (
⋮----
path = _resolve_path(job_path.parent, raw)
⋮----
def _load_base_timeline(job: JobState, job_path: Path) -> BaseTimeline
⋮----
source = _resolve_path(
⋮----
def _frame_at(seconds: float, profile: KdenliveProfile) -> int
⋮----
"""Slice every track to [start, end), reindexed from frame 0."""
⋮----
profile = base.profile
start_frame = _frame_at(start_sec, profile)
end_frame = _frame_at(end_sec, profile)
⋮----
sliced_tracks: list[KdenliveTrackSpec] = []
⋮----
clips: list[KdenliveClipItem] = []
⋮----
overlap_start = max(clip.timeline_in_frame, start_frame)
overlap_end = min(
⋮----
target_profile = profile.model_copy(
⋮----
"""Shift edited times by -start, preserving source times."""
⋮----
fps_num = transcript.fps_num
fps_den = transcript.fps_den
start_frame = int(round(start_sec * fps_num / fps_den))
end_frame = int(round(end_sec * fps_num / fps_den))
⋮----
start_exact = start_frame * fps_den / fps_num
duration = (end_frame - start_frame) * fps_den / fps_num
sentences = []
⋮----
words_out: list[EditedWord] = []
⋮----
edited_start = max(
edited_end = min(
⋮----
edited_end = edited_start
⋮----
sent_start = words_out[0].edited_start_sec
sent_end = words_out[-1].edited_end_sec
⋮----
text = sentence.text.strip()
⋮----
win_start = max(sentence.edited_start_sec, start_exact)
win_end = min(sentence.edited_end_sec, end_sec)
⋮----
tokens = text.split()
share = (win_end - win_start) / len(tokens)
words_out = [
⋮----
"""Full-frame cover rect inside an area, for use with ``avfilter.crop``.

    ``qtblend`` scales/positions the *uncropped* producer frame into
    this rect; the crop then cuts the source region, so together they
    fill the area exactly (cover) with no black bars.
    """
⋮----
scale = max(
rect_w = int(round(source_width * scale))
rect_h = int(round(source_height * scale))
desired_x = int(
desired_y = int(
x = max(
y = max(
⋮----
"""Scale a cover rect by ``zoom`` keeping the face point fixed."""
base_w = int(rect["width"])
base_h = int(rect["height"])
new_w = max(1, int(round(base_w * float(zoom))))
new_h = max(1, int(round(base_h * float(zoom))))
face_x = float(rect["x"]) + float(center_x_frac) * base_w
face_y = float(rect["y"]) + float(center_y_frac) * base_h
new_x = int(round(face_x - float(center_x_frac) * new_w))
new_y = int(round(face_y - float(center_y_frac) * new_h))
new_x = max(int(area_width) - new_w, min(0, new_x))
new_y = max(int(area_height) - new_h, min(0, new_y))
⋮----
clip_end = clip.timeline_in_frame + clip.duration_frames
prevailing = global_keyframes[0]
⋮----
prevailing = keyframe
points: list[dict[str, Any]] = [
⋮----
offset = int(keyframe["frame_offset"])
⋮----
source_aspect = source_width / source_height
⋮----
crop_w = max(1, int(round(source_height * aspect)))
crop_h = source_height
⋮----
crop_w = source_width
crop_h = max(1, int(round(source_width / aspect)))
center_x = center_x_frac * source_width
center_y = center_y_frac * source_height
left = max(
top = max(
⋮----
"""(cx, cy, bw, bh, in_corner) medians; in_corner if any point is."""
⋮----
"""Safe face crop from median point (None when no size known)."""
⋮----
"""Cover-aspect screen region, shifted away from a corner facecam."""
base = _cover_crop_spec(
⋮----
cx = _median_point_values(points)[0]
crop_w = int(source_width) - int(base.left) - int(base.right)
margin = int(0.04 * source_width)
⋮----
desired_left = int((cx + bw / 2.0) * source_width) + margin
left = min(
⋮----
desired_right = int((cx - bw / 2.0) * source_width) - margin
⋮----
"""Single exact cover crop (full source height), centered at cx."""
crop_w = int(round(source_height * aspect_w / max(1, aspect_h)))
⋮----
crop_w = max(2, min(int(source_width), crop_w))
cx = min(1.0, max(0.0, float(cx_frac)))
left = int(round(cx * source_width - crop_w / 2.0))
left = max(0, min(int(source_width) - crop_w, left))
⋮----
"""Slice the parent job's AudioEnvelope to the Short window."""
⋮----
candidates: list[Path] = []
⋮----
source_path = next(
⋮----
envelope = read_json_model(source_path, AudioEnvelope)
except Exception:  # noqa: BLE001 - envelope is optional media
⋮----
hop_ms = int(envelope.hop_ms or 10)
start_bin = int(round(float(start_sec) * 1000.0 / hop_ms))
end_bin = int(round(float(end_sec) * 1000.0 / hop_ms))
sliced = envelope.model_copy(
dest = state_dir / "edited_audio_envelope.json"
⋮----
_ALIGNED_SAMPLE_RATE = 48000
⋮----
"""Copy vf-cut aligned_words entries overlapping the Short window.

    Discovery mirrors vf-captions: the original job's
    ``cut_aligned_words_path``, then ``aligned_words.json`` under the
    project/job dirs (and their ``work/`` subdirs). Entry timestamps
    are source-clock samples, preserved verbatim so the Short's
    captions stage can reuse CTC timings (source times are kept by
    the sliced transcript).
    """
⋮----
project_dir = _resolve_path(original_job_dir, original_job.project_dir)
⋮----
payload = json.loads(
⋮----
def _keep(item: object) -> bool
⋮----
start_sample = item.get("start_sample")
end_sample = item.get("end_sample")
⋮----
item_start = float(start_sample) / _ALIGNED_SAMPLE_RATE
item_end = float(end_sample) / _ALIGNED_SAMPLE_RATE
⋮----
def _with_relative_times(item: object) -> object
⋮----
def _filter_value(value: object) -> Any
⋮----
kept = [
⋮----
entries = payload.get("entries")
⋮----
filtered_entries = {
out_payload: dict[str, Any] = {
has_items = any(
⋮----
out_payload = filtered_entries
⋮----
out_payload = {
⋮----
dest = short_dir / "aligned_words.json"
⋮----
temporary = dest.with_name(
⋮----
fitted = ImageOps.fit(
⋮----
rgb = ImageOps.exif_transpose(image).convert("RGB")
target_size = (int(width), int(height))
background = ImageOps.fit(
background = background.filter(
background = ImageEnhance.Brightness(background).enhance(0.65)
foreground = ImageOps.contain(
canvas = background.copy()
⋮----
graph = (
args: list[str] = [find_ffmpeg(), "-y"]
⋮----
def _sanitize_name(raw: str) -> str
⋮----
cleaned = re.sub(r"[^A-Za-z0-9_-]+", "-", raw).strip("-_")
⋮----
"""Face points reusing scene-map measurements (no OpenCV pass)."""
points: list[FaceTrackPoint] = []
tracking: list[dict[str, Any]] = []
⋮----
overlap_start = max(float(segment.start_sec), float(start_sec))
overlap_end = min(float(segment.end_sec), float(end_sec))
⋮----
midpoint = (overlap_start + overlap_end) / 2.0
⋮----
"""Write publication-ready upload notes for one Short."""
sentences = [
title = (sentences[0][:80] if sentences else short_name).strip()
description = " ".join(sentences)[:300].strip()
words: dict[str, int] = {}
⋮----
token = word.word.strip(".,;:!?").casefold()
⋮----
hashtags = ["#shorts"]
⋮----
tag = "#" + token
⋮----
body = (
target = short_dir / "SHORTS_UPLOAD.md"
⋮----
"""Rotate bottom media items every ``window_sec`` (cover/blur).

    ``window_sec=None`` picks a proportional window
    (``min(6, max(4, duration / len(paths)))``). Each path is
    prepared at most once and reused across loops; paths never
    shown are returned as ``unused_paths``.
    """
fps = profile.fps_num / max(1, profile.fps_den)
⋮----
duration_sec = short_frames / max(1.0, fps)
window_sec = min(
window_frames = max(1, int(round(float(window_sec) * fps)))
assets: list[Any] = []
prepared: dict[int, Any] = {}
rect = _cover_area_rect(
⋮----
cursor = 0
window_index = 0
⋮----
take_window = min(window_frames, short_frames - cursor)
path_idx = window_index % len(paths)
path = paths[path_idx]
⋮----
entry = prepared[path_idx]
asset_id = entry["asset_id"]
⋮----
usable = entry["usable_frames"]
source_in = entry["source_in_frame"]
remaining = take_window
position = cursor
⋮----
take = min(usable, remaining)
⋮----
final_assets = [item["asset"] for item in prepared.values()]
unused_paths = [
⋮----
"""Fraction of ``[start, end]`` covered by screen recording."""
⋮----
covered = 0.0
⋮----
"""Re-encode a rotated bottom video upright, cover-cropped."""
⋮----
width = int(target_width)
height = int(bottom_h)
⋮----
"""Prepare one rotating bottom item (image or video)."""
⋮----
asset_id = f"{clean_name}_bottom{index}"
suffix = path.suffix.casefold()
⋮----
preparer = (
prepared = preparer(
asset = KdenliveAsset(
⋮----
probe = _probe_media(path)
except Exception as exc:  # noqa: BLE001 - reported as invalid media
⋮----
_original_name = path.name
path = _normalize_rotated_bottom(
⋮----
crop = _cover_crop_spec(
⋮----
prepared = _prepare_bottom_video_blurbg(
prepared_probe = _probe_media(prepared)
asset_path = prepared
frames = int(
fps_num = prepared_probe.fps_num or profile.fps_num
fps_den = prepared_probe.fps_den or profile.fps_den
⋮----
asset_path = path
⋮----
fps_num = probe.fps_num or profile.fps_num
fps_den = probe.fps_den or profile.fps_den
⋮----
"""Create a 9:16 Short envelope project without generating MP4."""
_create_started = time.perf_counter()
⋮----
output = Path(output_dir)
_raw_bottoms = list(bottom_media_paths or [])
⋮----
_raw_bottoms = [bottom_media_path]
bottom_paths: list[Path] = []
⋮----
_candidate = Path(str(_raw)).expanduser()
⋮----
_candidate = Path.cwd() / _candidate
⋮----
bottom_path: Path | None = bottom_paths[0] if bottom_paths else None
⋮----
subtitle_path: Path | None = None
⋮----
subtitle_path = Path(subtitle_ass_path).expanduser()
⋮----
subtitle_path = Path.cwd() / subtitle_path
⋮----
subtitle_path = subtitle_path.resolve()
⋮----
_candidate = Path(job_state_path).expanduser()
⋮----
_cloned: dict[str, Any] = {}
⋮----
_cloned = clone_cached_base_job(
except Exception:  # noqa: BLE001 - cache is best-effort
_cloned = {}
⋮----
job_state_path = Path(
⋮----
video_path = str(_candidate)
job_state_path = None
transcript: EditedTranscript
base: BaseTimeline
source_video: Path
original_job: JobState | None = None
original_job_dir: Path | None = None
⋮----
original_job_path = Path(job_state_path).expanduser()
original_job_dir = original_job_path.resolve().parent
original_job = read_json_model(original_job_path, JobState)
base = _load_base_timeline(original_job, original_job_path)
transcript = _load_transcript(
source_video = _resolve_path(
⋮----
video = Path(str(video_path)).expanduser().resolve()
base = base_timeline_from_video(video)
⋮----
source_video = video
⋮----
scene_map_obj: SceneMap | None = None
⋮----
_job_profile = resolve_job_profile(original_job)
⋮----
speaker_x_hint = float(_job_profile.speaker_x_hint)
scene_map_obj = load_scene_map(original_job)
edited_duration = float(base.edited_duration_sec)
⋮----
edited_duration = float(transcript.edited_duration_sec)
⋮----
end_sec = min(float(end_sec), edited_duration)
⋮----
original_profile = base.profile
source_asset = next(
source_width = int(
source_height = int(
⋮----
source_width = original_profile.width
⋮----
source_height = original_profile.height
⋮----
sliced_base = slice_base_timeline(
sliced_transcript = slice_edited_transcript(
short_duration = float(sliced_base.edited_duration_sec)
short_frames = max(
⋮----
clean_name_early = _sanitize_name(short_name)
⋮----
tracking_method = "centered_fallback"
segment_tracking: list[dict[str, Any]] = []
short_warnings: list[str] = []
bottom_media_repeat_factor = 0.0
⋮----
_unique_bottom_duration = 0.0
⋮----
bottom_media_repeat_factor = round(
⋮----
source_segments = map_edited_window_to_source(
⋮----
scene_points: list[FaceTrackPoint] = []
scene_tracking: list[dict[str, Any]] = []
⋮----
points = scene_points
tracking_method = "scene_map"
segment_tracking = scene_tracking
⋮----
speaker_cx_median = float(
⋮----
speaker_cx_median = float(speaker_x_hint)
⋮----
speaker_cx_median = 0.5
⋮----
video_tracks = [
⋮----
_tracks = []
⋮----
sliced_base = sliced_base.model_copy(
⋮----
# Cover-fill qtblend per clip (no avfilter.crop): the
# uncropped producer is scaled to cover the whole
# 1080x1920 canvas (never letterboxed by MLT's crop
# normalizer) and camera_fx composes cleanly on top via
# the envelope's base-transform composition.
_fps_ff = sliced_base.profile.fps_num / max(
_corner_warned = False
new_tracks: list[KdenliveTrackSpec] = []
⋮----
clips = []
⋮----
_clip_start = clip.timeline_in_frame / _fps_ff
_clip_end = (
_seg_points = [
_cx = (
_cy = (
_bw = (
_rect = _cover_area_rect(
⋮----
_corner_warned = True
_rect = _zoom_cover_rect(
⋮----
is_speaker_split = layout == "screen_speaker_split"
⋮----
top_h = int(target_height) // 2
⋮----
top_h = int(round(int(target_height) * float(split_ratio)))
⋮----
top_h = max(2, min(int(target_height) - 2, top_h))
bottom_h = int(target_height) - top_h
⋮----
center_x = float(statistics.median(p.cx for p in points))
center_y = float(statistics.median(p.cy for p in points))
⋮----
center_x = 0.5
center_y = 0.5
⋮----
presenter_crop = _safe_face_crop_spec(
⋮----
# Cover rect (not a static rect): MLT's avfilter.crop does
# not propagate cropped geometry to a following qtblend, so
# the rect must frame the uncropped producer to cover the
# top area in every MLT build (Kdenlive included).
top_rect = _cover_area_rect(
⋮----
_median_bw = float(
⋮----
top_rect = _zoom_cover_rect(
bottom_rect = _static_rect(
new_tracks = []
_fps = (
_seg_is_screen: dict[tuple[int, int], bool] = {}
_seg_full_face: set[tuple[int, int]] = set()
⋮----
_abs_start = float(start_sec) + (
_abs_end = _abs_start + (
_key = (
⋮----
_clip_start = clip.timeline_in_frame / _fps
⋮----
_seg_crop = _safe_face_crop_spec(
⋮----
_seg_cx = float(
_seg_cy = float(
⋮----
_seg_rect = _cover_area_rect(
_seg_key = (
⋮----
# Full-presenter segment: cover the whole
# 9:16 frame instead of duplicating the
# presenter mirrored in the bottom half.
_seg_crop = None
⋮----
_seg_crop = presenter_crop
_seg_rect = top_rect
⋮----
clean_name = _sanitize_name(short_name)
⋮----
bottom_preparer = (
prepared_bottom = bottom_preparer(
bottom_asset = KdenliveAsset(
bottom_source_in = 0
⋮----
probe = probe_media(bottom_path)
⋮----
_original_name = bottom_path.name
bottom_path = _normalize_rotated_bottom(
⋮----
available_frames = int(
bottom_source_in = _frame_at(
usable_frames = available_frames - bottom_source_in
⋮----
bottom_clips: list[KdenliveClipItem] = []
⋮----
prepared_bottom_video = _prepare_bottom_video_blurbg(
prepared_probe = probe_media(prepared_bottom_video)
⋮----
bottom_clips = [
⋮----
bottom_crop = _cover_crop_spec(
bottom_cover_rect = _cover_area_rect(
timeline_cursor = 0
⋮----
take = min(
⋮----
first_clip = video_tracks[0].clips[0] if (
bottom_source_in = (
⋮----
bottom_crop_fallback = _screen_area_crop_spec(
bottom_fallback_rect = _cover_area_rect(
⋮----
bottom_crop_fallback = _cover_crop_spec(
⋮----
# Mirror decupated V1 segments exactly (same
# timeline/source frames) so screen and presenter
# stay in sync across cuts. With a scene_map, only
# screen segments are mirrored; full-presenter
# segments already cover the full frame in V1.
_mirror_clips = list(video_tracks[0].clips)
⋮----
_mirror_clips = [
⋮----
short_dir = output / clean_name
⋮----
layout_dados = ensure_project_layout(short_dir)
base_path = layout_dados.state_dir / f"{clean_name}_base_timeline.json"
transcript_out = (
job_path_out = layout_dados.state_dir / f"{clean_name}_job_state.json"
kdenlive_path = short_dir / f"{clean_name}.kdenlive"
⋮----
manifests: dict[str, str] = {}
completed = ["shorts"]
⋮----
captions_manifest = StageManifest(
captions_path = layout_dados.manifests_dir / "captions.json"
⋮----
aligned_words_path = _propagate_aligned_words(
envelope_path = _slice_audio_envelope(
⋮----
_video_fingerprint = compute_video_fingerprint(source_video)
except Exception:  # noqa: BLE001 - fingerprint is best-effort
_video_fingerprint = ""
job = JobState(
⋮----
upload_md_path = _write_shorts_upload_md(
⋮----
qa_sheet_path_str = ""
⋮----
qa_timestamps: list[float] | None = [
qa_payload = generate_qa_contact_sheet(
⋮----
qa_sheet_path_str = str(qa_payload.get("qa_sheet_path") or "")
⋮----
except Exception as exc:  # noqa: BLE001 - reported in warnings
⋮----
"""Render a Short .kdenlive to MP4 explicitly through melt."""
project = Path(kdenlive_path)
output = (
````

## File: recipes/youtube.md
````markdown
# YouTube — `/youtube`

Vídeo longo completo em um único `.kdenlive` cumulativo, sem MP4
automático: decupagem + B-roll denso + motion + áudio
nivelado/ducked + legendas smart, com validação final
(`validate-project --summary`) e QA visual (`qa-sheet`).

Reuso global (antes de decupar): rode `vf-core cache-status <video>`
(ou `cut_reuse_or_status`) — havendo decupagem verificada no
`_vf_cache/` do vídeo, clone direto via `vf-core clone-base-job`
(**zero re-execução de Whisper**; um Whisper só por vídeo entre
todos os projetos); só rode o `vf-cut` completo sem cache ou
para ajuste pedido na decupagem.

## Ativação

Digite `/youtube` ou peça *"monta o vídeo longo completo do vídeo na
pasta raiz"*.

## Fluxo

1. **Decupagem (`vf-cut`)**: siga a receita `/decupar` com
   `cut_health(probe_aligner=True)` (confira `post_glossary_candidates`
   — já devolvidos por `sample_only=True`; **no máximo 2 passadas de
   ASR**: se `== []`, não repita o ASR), `cut_transcript` paginado
   até `read_progress.complete == true`, plan com gates/`verify_audio=True`
   até `export_blocked == false` (cache de verify por assinatura
   na 2ª passada; `auto_apply_safe_actions=True` opcional) (semântica unificada:
   `update_mode="replace"` para lista completa, `update_mode="merge"`
   apenas com `add_*` / `verify_audio=True`;
   `confirm_verify_clip_ids`/`confirm_keep_clip_ids` também são
   aceitos em merge, unidos aos `add_*`) com `align_scope="all_kept"`
    no plano final (popula o `aligned_words.json` completo para
    `vf-captions`/`vf-shorts`); passe `channel_profile` 1 vez no
    analyze/export (herdado via `JobState`) e use `cut_locate_phrase`
    para trims cirúrgicos sem paginar o JSON gigante →
    `vf-core scene-map <job_state>` uma única vez após o export
    (alimenta broll/motion/shorts) →
   export `targets=["kdenlive"]` (grava `stages/<stem>_cut.kdenlive` +
   `<stem>_final.kdenlive`). Guarde o `job_state_path`.
2. **B-roll (`vf-broll`)**: `broll_health` →
   `broll_suggest_slots(max_slots=0, density_sec=45.0, pair_video_and_image=True, pre_roll_sec=0.15, variable_pacing=True)`
   (alinhado à `anchor_word`, nunca antes da sentença) +
   `broll_search_batch` em lote (`shared_cache_dir` persistente +
    `source_mode="auto"`: aprovados de `~/.vf-studio/approved/broll`
    primeiro, completa online só o necessário; guias preservam
    `query`/`provider`; confira o `_dados/revisao/broll_candidates.html` do lote
    e posicione por frase com `anchor_phrase` + `duration_sec`
    quando preferir não calcular tempos) →
   busque/aplique pelo menos 1 vídeo e 1 imagem para cada 45 segundos
   (variedade `zoom_in`/`zoom_out`/`pan_left`/`pan_right`/`tilt_up`/
   `diagonal_kb`/`slide_in_right`, cover-crop
   full-frame; mídia não-16:9 com `fit_mode="blur_bg"` dentro do item;
   atenção a avisos `broll_image_upscaled`) → `broll_apply` por
   `candidate_id` puro (só `candidate_id` + `start_sec` + `end_sec`;
   créditos do catálogo), com os fades dentro de cada item e
   `generate_review_html=True` (downloads em `broll_pool/`; o
   `review.html` destaca a `anchor_word` e traz seletor de alternativas;
   trocas pós-review via `broll_apply_review` em 1 passo;
   `broll_cleanup_unused` só no fim, após a validação).
3. **Motion (`vf-motion`)**: `motion_health` (confira `matte_ok`,
   sem download implícito de pesos do matte) →
   `motion_suggest_camera_fx` (só ênfases semânticas reais, desviando
   de B-roll e WebMs) → `motion_apply` direto, de preferência `background=True` +
   `motion_status` a cada 10–15 s (~1–2 min com browser persistente;
   ETA em `motion_apply_result.json`) (pelo menos 3 animações
   HTML distintas, ex.: `kpi_counter`, `line_chart`, `comparison_table`,
   opcionalmente com `theme="bernardes_ai"` (16 templates, incluindo
    os técnicos `code_block`, `terminal_command`,
    `architecture_flow` e `prompt_card`); placements com
   `anchor_text` exato da fala e `enforce_reading_time=True`, sem
   `motion_render_graphic` duplicado separadamente — `local_path` de
   `.webm` pré-renderizado com alfa é reusado sem re-renderizar) sem
   `project_name` (default `<stem>_final.kdenlive` + `stages/`) com
   itens `camera_fx` na V1, >= 1 gráfico em V3, 1 `perspective_25d` e,
   se `[matte]` estiver disponível, 1 `text_behind` com
   `fallback_on_matte_error=True`; todo `.webm` exige
   `has_alpha == true` (alfa VP9a verificado fail-closed) e é
   **proibido** `allow_broll_overlap=true` como contorno; confira também o
   `motion_apply_result.json` persistido na saída.
4. **Áudio (`vf-audio`)**: `audio_health` → `audio_suggest_cues`
   (lê manifestos `broll` + `motion`; SFX **básicos** — `whoosh`,
   `click`, `pop`, `hit` — só em mudanças reais na tela, zero cue em
   midpoint, `gain_db` de `-20` a `-14 dB`, `align_peak=True`) →
   `audio_search` com `source_mode="auto"`, `allow_vocals=False`,
    `allow_attribution=True`
    (música/SFX CC-BY com crédito; aprovados exclusivos se existirem
    em `~/.vf-studio/approved/{sfx,music}`, senão online com trim de
    pico para `whoosh` de 3,5–12 s) e `min_duration_sec=60` para música
   (SFX usa fonte ≤ 3,5 s; 1 música instrumental, ou playlist
   `music_tracks` com crossfade, + >= 3 SFX básicos distribuídos) →
   `audio_apply` por `candidate_id` (`MusicPlacement.asset_id`
   opcional) com schema SFX `at_sec`/`max_duration_sec`/`category`/`gain_db`,
   `voice_polish="clean"` e `ducking_mode="tight_adaptive"`,
   `dialogue_mode="auto"`, `normalize_dialogue=True` e
   `dialogue_target_lufs=-16.0` (downloads em `audio_pool/`; ganhos/loop
   da cama dentro do item de música; `audio_cleanup_unused` só no fim);
   confira `target_reached` (warning
   `dialogue_lufs_target_not_reached` se `-16 LUFS` não for atingido).
5. **Legendas (`vf-captions`)**: `captions_health` →
   `captions_suggest_smart` → `captions_generate` com
   `caption_mode="smart"` (lê o `dialogue_a1_norm.wav` da etapa de
   áudio + manifestos `broll`/`motion`: zero legenda sobre WebM ou
   B-roll, zero legenda travada), `smart_max_moments=0`,
   `smart_hook_preset="opus_punch"`,
   `style_rotation=["editorial_gold", "cyber_neon", "cinema_pill", "mono_terminal", "opus_punch"]`,
   `highlight_mode="active_word"`, `align_words="auto"`,
   opcionalmente `channel_profile="bernardes_ai"` e
   `text_corrections` se necessário e, opcionalmente,
   `theme="bernardes_ai"` (BrandTheme). Sem `project_name`, grava
   `stages/<stem>_captions.kdenlive` + `<stem>_final.kdenlive`.
6. **Validação (`vf-core`)**: via
   `uv run --project <raiz>/vf-core vf-core validate-project
   <saida>/<stem>_final.kdenlive --job-state <job_state_path>
   --summary` →
   confira `ok == true`, `attributions_complete == true`,
    `editorial_checks.motion_alpha_ok == true`,
    `editorial_checks.v3_v4_graphic_overlaps == []` e
    `editorial_checks.cross_stage_duplicate_sources == []`,
   `final_validation_report.json` e `CREDITS.md`; rode os cleanups
   (`broll_cleanup_unused`/`audio_cleanup_unused`) só agora, no fim;
   em seguida `uv run --project <raiz>/vf-core vf-core qa-sheet
   <saida>/<stem>_final.kdenlive --output-dir <saida>
   --job-state <job_state_path> --timeout 0` para a contact
   sheet de QA visual (**inspecione visualmente** o
   `qa_contact_sheet.png` antes da entrega); depois
   `uv run --project <raiz>/vf-core vf-core youtube-pack <saida>
   --job-state <job_state_path>` (`YOUTUBE_UPLOAD.md`) e
   `uv run --project <raiz>/vf-core vf-core extract-thumbnails
   <saida>/<stem>_final.kdenlive <saida> --job-state <job_state_path>`
   (thumbnails ranqueadas, linkadas no dashboard); depois
   `uv run --project <raiz>/vf-core
   vf-core dashboard <saida> --job-state <job_state_path>` (painel
   `dashboard.html`) e `uv run --project <raiz>/vf-core vf-core
   clean-cache <saida>` (limpa caches não referenciados).

## Entrega

Mostre o `.kdenlive` final único (`<stem>_final.kdenlive`) com V1 com
`camera_fx`/A1, V2/V3/V4, A2/A3 e `.ass`; os intermediários em
`stages/`; os `review.html`/`review_audio.html`/`review_motion.html`;
o `final_validation_report.json` e o `CREDITS.md`; a tabela de
licenças; e só então pergunte se quer render opt-in via `motion_render`.

## Organização final

Rode `vf-core organize-output <pasta-do-projeto>`: a raiz mantém
apenas `.kdenlive` (e `.mp4` opt-in) finais e, ao lado de cada
`.kdenlive`, o sidecar `<projeto>.kdenlive.ass` de legendas
(nunca movê-lo para `_dados/`); todo o restante vive em `_dados/`. Inspecione visualmente o `_dados/relatorios/qa_contact_sheet.png` (apresentador
centralizado nos Shorts) antes do relatório. Para o cache compartilhado,
`vf-cut reuse-or-status <video>` e `vf-core cache-status <video>` mostram o
reuso sem rodar Whisper de novo; rode `vf-core cache-prune <dir-do-cache>`
para expirar entradas antigas/excedentes do `_vf_cache/`.

## Cache compartilhado

`vf-core clone-base-job <video> <out> --channel-profile ...` sem
`--aggressiveness`/`--cut-mode` auto-seleciona a base verificada mais
recente do `_vf_cache/` e herda `scene_map.json` e `text_corrections`
do cache; `vf-core clean-cache <pasta>` funciona direto na raiz com
`_dados/`; `vf-core melt-path` mostra o melt ativo.
````

## File: vf-audio/src/vf_audio/mcp_server.py
````python
"""FastMCP server for free music/SFX and Kdenlive audio projects."""
⋮----
mcp = FastMCP("vf-audio", version=__version__)
⋮----
_FIX_HINTS = {
⋮----
def _error_code(exc: Exception) -> str
⋮----
message = str(exc)
⋮----
def _tool_error(fn: Callable[..., Any], exc: Exception) -> dict[str, Any]
⋮----
code = _error_code(exc)
⋮----
def tool_guard(fn: Callable[..., Any]) -> Callable[..., Any]
⋮----
signature = inspect.signature(fn)
⋮----
@wraps(fn)
    def guarded(*args: Any, **kwargs: Any) -> dict[str, Any]
⋮----
guarded.__signature__ = signature  # type: ignore[attr-defined]
⋮----
def _approved_media_health() -> dict[str, Any]
⋮----
def _health_payload() -> dict[str, Any]
⋮----
ffmpeg: str | None = None
ffprobe: str | None = None
nvenc_payload: dict[str, object] | None = None
⋮----
ffmpeg = find_ffmpeg()
⋮----
ffprobe = find_ffprobe()
⋮----
nvenc_payload = asdict(probe_nvenc())
⋮----
melt = find_melt()
provider_status = providers_status()
keyed = [
keyless = [
capability_summary = {
⋮----
def run_self_check() -> dict[str, Any]
⋮----
"""Return the health payload used by installers and setup_local."""
⋮----
def _resolve_from(base: Path, raw: str) -> Path
⋮----
path = Path(raw).expanduser()
⋮----
job_path = Path(job_state_path).expanduser()
job = read_json_model(job_path, JobState)
raw = transcript_path or job.edited_transcript_path
⋮----
path = _resolve_from(job_path.parent, raw)
⋮----
transcript = read_json_model(path, EditedTranscript)
⋮----
video = Path(video_path).expanduser().resolve()
⋮----
source = _resolve_from(
⋮----
raw = job.manifests.get(stage)
⋮----
candidates = [
captions_raw = job.manifests.get("captions")
⋮----
manifest_path = _resolve_from(job_path.parent, captions_raw)
⋮----
@tool_guard
def audio_health_impl(work_dir: str = "") -> dict[str, Any]
⋮----
"""Report FFmpeg, melt, NVENC, providers and package versions."""
⋮----
@mcp.tool
def audio_health(work_dir: str = "") -> dict[str, Any]
⋮----
"""Suggest one music bed plus spaced SFX cues from the timeline."""
⋮----
_profile = resolve_job_profile(
occupancy = (
cues = suggest_audio_cues(
⋮----
cues = [cue for cue in cues if cue.kind != "music"]
⋮----
cues = [cue for cue in cues if cue.kind != "sfx"]
⋮----
"""Search free providers in cascade and download valid audio."""
effective_min = min_duration_sec
effective_local = local_audio_dir
⋮----
_profile = resolve_job_profile(job_state_path)
⋮----
effective_min = _profile.music_min_duration_sec
⋮----
effective_local = (
⋮----
"""Apply dialogue gain, ducked music and SFX without generating MP4."""
result = apply_audio_project(
⋮----
voice_polish=voice_polish,  # type: ignore[arg-type]
ducking_mode=ducking_mode,  # type: ignore[arg-type]
⋮----
"""Apply dialogue gain, ducked music and SFX without generating MP4.

    ``music``/``music_tracks`` são ``MusicPlacement`` (``asset_id``
    opcional: derivado de ``candidate_id``, do stem de ``local_path``
    ou ``music_XX``) e ``sfx`` são ``SfxPlacement``
    (``at_sec``/``max_duration_sec``/``category``); ``candidate_id``
    puro resolve ``local_path`` e créditos via ``audio_catalog.json``.
    """
⋮----
@tool_guard
def audio_cleanup_unused_impl(output_dir: str) -> dict[str, Any]
⋮----
"""Remove unreferenced downloads from ``audio_pool/``."""
⋮----
@mcp.tool
def audio_cleanup_unused(output_dir: str) -> dict[str, Any]
⋮----
"""Render an audio .kdenlive to MP4 explicitly via melt."""
result = render_audio_kdenlive(
⋮----
def main(argv: list[str] | None = None) -> int
⋮----
parser = argparse.ArgumentParser(prog="vf-audio-mcp")
⋮----
args = parser.parse_args(argv)
⋮----
payload = run_self_check()
````

## File: vf-broll/src/vf_broll/cli.py
````python
"""Command line interface for vf-broll."""
⋮----
from .mcp_server import (  # noqa: E402
⋮----
def _print(payload: dict[str, Any]) -> int
⋮----
def _read_items(raw: str) -> list[dict[str, Any]]
⋮----
path = Path(raw).expanduser()
⋮----
payload = json.loads(path.read_text(encoding="utf-8-sig"))
⋮----
payload = json.loads(raw)
⋮----
def main(argv: list[str] | None = None) -> int
⋮----
parser = argparse.ArgumentParser(prog="vf-broll")
subparsers = parser.add_subparsers(dest="command", required=True)
⋮----
slots_parser = subparsers.add_parser("suggest-slots")
⋮----
search_parser = subparsers.add_parser("search")
⋮----
batch_parser = subparsers.add_parser("search-batch")
⋮----
apply_parser = subparsers.add_parser("apply")
⋮----
locate_parser = subparsers.add_parser("locate-phrase")
⋮----
review_parser = subparsers.add_parser("apply-review")
⋮----
cleanup_parser = subparsers.add_parser("cleanup-unused")
⋮----
render_parser = subparsers.add_parser("render")
⋮----
args = parser.parse_args(argv)
⋮----
providers = [
⋮----
queries = json.loads(
⋮----
items = _read_items(args.items)
````

## File: vf-broll/src/vf_broll/slot_selector.py
````python
"""Deterministic B-roll slot suggestion from an edited transcript."""
⋮----
_TOKEN_RE = re.compile(r"[A-Za-zÀ-ÿ0-9]+")
_UPPER_ENTITY_RE = re.compile(r"\b[A-Z]{2,}\b")
⋮----
_STOPWORDS = {
⋮----
_VISUAL_TERMS = {
⋮----
def _sentence_text(sentence: EditedSentence) -> str
⋮----
def _content_terms(text: str) -> list[str]
⋮----
terms: list[str] = []
⋮----
normalized = raw.casefold()
⋮----
text = _sentence_text(sentence)
terms = _content_terms(text)
signals: list[str] = []
score = 1.0
⋮----
visual = [term for term in terms if term in _VISUAL_TERMS]
⋮----
_fold = fold_text
⋮----
_STOPWORDS_FOLDED = {_fold(term) for term in _STOPWORDS} | {
_VISUAL_FOLDED = {_fold(term) for term in _VISUAL_TERMS}
⋮----
def _clean_token(word: str) -> str
⋮----
_TECH_ACRONYMS = {"ia", "ai", "api", "gpu", "llm", "sql", "svg", "cli"}
⋮----
def _is_valid_anchor_word(word: str) -> bool
⋮----
"""True for alphabetic anchors (len >= 3) or known tech acronyms.

    Rejects punctuation/digit artefacts such as ".5", ".168" or "3,"
    (cleaned to pure digits) and one-letter tokens.
    """
folded = _fold(_clean_token(word))
⋮----
letters = sum(1 for character in folded if character.isalpha())
⋮----
"""Best visual/entity anchor word (never a stopword), or None.

    With ``window=(start, end)`` only words overlapping the window
    are considered, so the anchor always belongs to the slot's
    covered text.
    """
best: EditedWord | None = None
best_key: tuple[int, int, int, int] | None = None
⋮----
cleaned = _clean_token(word.word)
⋮----
folded = _fold(cleaned)
⋮----
visual = 1 if folded in _VISUAL_FOLDED else 0
entity = 1 if (
key = (visual, entity, len(folded), index)
⋮----
best_key = key
best = word
⋮----
words: list[str] = []
⋮----
covered = _covered_text(transcript, start, end)
anchor = _pick_anchor_word(sentence, window=(start, end))
⋮----
# No content word inside the window: fall back to the first
# valid token of the covered text itself (never a word from
# outside [start, end]).
⋮----
_PT_EN_TERMS: dict[str, str] = {
⋮----
_CONCEPT_QUERIES: tuple[tuple[str, str], ...] = (
⋮----
_BLOCKED_QUERIES = frozenset(
_FALLBACK_QUERY = "daily life scene"
⋮----
_GENERIC_BANNED_QUERIES = frozenset(
⋮----
_GENERIC_BANNED_FOLDED = frozenset(
⋮----
_SCENE_RULES: tuple[tuple[tuple[str, ...], str], ...] = (
⋮----
def _scene_for_folded(folded_text: str) -> str | None
⋮----
"""Concrete 2-4 word EN scene for folded text, by keyword."""
padded = f" {_fold(folded_text)} "
⋮----
"""Guarantee >= 2 concrete words and zero banned single terms."""
out: list[str] = []
⋮----
folded = _fold(query)
words = query.split()
⋮----
scene = _scene_for_folded(folded_text) or _scene_for_folded(
⋮----
scene = _scene_for_folded(folded) or _scene_for_folded(
expanded = scene or f"{query} closeup view"
⋮----
scene = _scene_for_folded(folded_text)
⋮----
"""Derive 1-3 short English visual-noun queries (never generics)."""
queries: list[str] = []
folded_text = _fold(f"{text} {covered_text}")
⋮----
nouns: list[str] = []
⋮----
def _add_noun(raw: str, *, allow_untranslated: bool = False) -> None
⋮----
folded = _fold(_clean_token(raw))
⋮----
english = _PT_EN_TERMS.get(folded)
noun = english or (
⋮----
covered_terms = _content_terms(covered_text)
⋮----
# No EN dictionary coverage for these terms: fall back to the
# original nominal terms so the slot still gets a real query.
⋮----
cleaned: list[str] = []
⋮----
_MOTIONS: tuple[KenBurnsMotion, ...] = (
⋮----
latest = half_end - slot_duration_sec
⋮----
anchor_word_sec = min(max(anchor_word_sec, start), end)
⋮----
"""Sentence-arc duration clamped to the pacing bounds."""
⋮----
raw = anchor.edited_end_sec + 1.4 - start
⋮----
allow_start = max(half_start, min(skip_initial_sec, half_end))
best: tuple[float, EditedSentence, list[str], list[str]] | None = None
fallback: tuple[float, EditedSentence, list[str], list[str]] | None = None
⋮----
candidate_key = (score, -sentence.edited_start_sec)
entry = (score, sentence, terms, signals)
is_avoided = (
target = fallback if is_avoided else best
current = target
⋮----
fallback = entry
⋮----
best = entry
⋮----
best = fallback
⋮----
anchor = _pick_anchor_word(sentence)
sentence_floor = float(sentence.edited_start_sec)
wanted = (
lower_bound = max(allow_start, sentence_floor)
start = _clamp_start(
effective = _effective_slot_duration(
end = max(start + effective, start)
⋮----
end = max(end, anchor.edited_end_sec + 1.0)
end = min(end, half_end)
⋮----
center = (half_start + half_end) / 2.0
overlapping = [
sentence = overlapping[0] if overlapping else None
anchor = _pick_anchor_word(sentence) if sentence else None
sentence_floor = (
⋮----
end = start + effective
⋮----
text = _sentence_text(sentence) if sentence else ""
⋮----
videos = [s for s in slots if s.recommended_kind == "video"]
images = [s for s in slots if s.recommended_kind == "image"]
result: list[BrollSlotSuggestion] = []
video_index = 0
image_index = 0
⋮----
prefer_video = len(result) % 2 == 0
⋮----
"""Sub-intervals of ``[start, end]`` not covered by ``blocked``."""
gaps: list[tuple[float, float]] = []
cursor = start
⋮----
block_start = max(block_start, start)
block_end = min(block_end, end)
⋮----
cursor = max(cursor, block_end)
⋮----
full_windows = int(math.floor(duration / density_sec))
tail_sec = duration - full_windows * density_sec
window_count = max(
⋮----
window_count = 1
paired: list[BrollSlotSuggestion] = []
screen_windows = (
⋮----
window_start = window * density_sec
window_end = min((window + 1) * density_sec, duration)
⋮----
midpoint = (window_start + window_end) / 2.0
halves: list[tuple[BrollKind, float, float, KenBurnsMotion]] = [
_avoid_start: float | None = None
⋮----
slot = _best_slot_in_half(
⋮----
slot = _anchor_slot(
⋮----
# Shift inside the same density window: search the
# free (non-screen, unoccupied) sub-intervals before
# giving up on this half's slot.
occupied = [
replacement: BrollSlotSuggestion | None = None
⋮----
replacement = _best_slot_in_half(
⋮----
replacement = _anchor_slot(
⋮----
replacement = None
slot = replacement
⋮----
_warning = "broll_skipped_screen_recording_windows"
⋮----
_anchor_sentence = _sentence_at(
⋮----
_avoid_start = float(
⋮----
previous = paired[-1]
distance = _interval_distance(
⋮----
shifted_start = previous.end_sec + min_gap_sec
shifted_end = shifted_start + (
⋮----
slot = slot.model_copy(
⋮----
duration = transcript.edited_duration_sec
candidates: list[BrollSlotSuggestion] = []
⋮----
start = max(sentence_floor, min(wanted, duration))
⋮----
end = min(end, duration)
⋮----
kind = (
⋮----
cap = max_slots if max_slots > 0 else len(candidates)
selected: list[BrollSlotSuggestion] = []
⋮----
ordered = sorted(selected, key=lambda item: item.start_sec)
⋮----
windows = _screen_windows(scene_map)
⋮----
kept = [
⋮----
"""Drop slots overlapping ``v1_camera_fx`` occupancy windows."""
⋮----
windows = occupancy.intervals(tracks=["v1_camera_fx"])
except Exception:  # noqa: BLE001 - occupancy is best-effort
⋮----
"""Suggest deterministic B-roll windows from edited sentences.

    With ``pair_video_and_image=True`` (default) every ``density_sec``
    window yields one ``video`` slot in its first half and one ``image``
    slot in its second half, guaranteeing at least that density.
    ``max_slots=0`` means unlimited (density-based); a positive value
    truncates keeping video/image balance.
    """
⋮----
pre_roll_sec = max(0.0, min(0.35, float(pre_roll_sec)))
⋮----
duration = float(transcript.edited_duration_sec)
⋮----
dense_slots = _dense_slots(
dense_slots = _drop_screen_slots(
dense_slots = _drop_occupancy_slots(dense_slots, occupancy)
⋮----
slots = _paired_slots(
slots = _drop_screen_slots(
slots = _drop_occupancy_slots(slots, occupancy)
⋮----
legacy = _legacy_slots(
legacy = _drop_screen_slots(
⋮----
"""2-3 slots of min..max seconds per density window."""
⋮----
parts_n = max(1, min(4, int(slots_per_45s)))
mid_duration = (min_slot_duration_sec + max_slot_duration_sec) / 2.0
slots: list[BrollSlotSuggestion] = []
window_start = 0.0
window_index = 0
⋮----
window_end = min(duration, window_start + density_sec)
window_len = window_end - window_start
effective_parts = max(
part_len = window_len / effective_parts
⋮----
part_start = window_start + part * part_len
part_end = window_start + (part + 1) * part_len
kind: BrollKind = (
motion = _MOTIONS[
⋮----
new_start = max(
new_end = min(
⋮----
window_start = window_end
⋮----
"""Contiguous 100% coverage in min..max blocks (zero gaps)."""
⋮----
target = min(
boundaries = [0.0]
cursor = 0.0
sentence_starts = sorted(
⋮----
remaining = duration - cursor
⋮----
end = duration
⋮----
end = cursor + target
snapped = [
⋮----
end = min(
⋮----
end = max(end, cursor + min_slot_duration_sec)
end = min(end, cursor + max_slot_duration_sec)
⋮----
cursor = float(end)
⋮----
block_start = boundaries[index]
block_end = boundaries[index + 1]
⋮----
kind: BrollKind = "video" if index % 2 == 0 else "image"
motion = _MOTIONS[index % len(_MOTIONS)]
midpoint = (block_start + block_end) / 2.0
sentence = _sentence_at(transcript, midpoint)
⋮----
text = _covered_text(transcript, block_start, block_end)
⋮----
slot = _make_slot(
````

## File: vf-broll/src/vf_broll/providers.py
````python
"""Free B-roll provider cascade with keyless fallbacks and safe downloads."""
⋮----
USER_AGENT = (
MAX_VIDEO_BYTES = 40 * 1024 * 1024
MAX_VIDEO_DURATION_SEC = 180.0
_UNSAFE_CONTENT_TERMS = (
ARCHIVE_MAX_VIDEO_BYTES = MAX_VIDEO_BYTES
HTTP_TIMEOUT_SEC = 20.0
MIN_LONG_SIDE = 640
MIN_VIDEO_LONG_SIDE = 960
_SPACE_QUERY_TERMS = (
SearchKind = Literal["any", "video", "image"]
Orientation = Literal["landscape", "portrait", "any"]
⋮----
VIDEO_EXTENSIONS = {".mp4", ".webm", ".mov", ".m4v"}
IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp"}
_OPENVERSE_LICENSES = ("cc0", "pdm", "by", "by-sa")
_WIKIMEDIA_API = "https://commons.wikimedia.org/w/api.php"
RETRY_STATUS_CODES = frozenset({429, 500, 502, 503, 504})
RETRY_DELAYS = (0.4, 1.2)
_RATE_LIMIT_THRESHOLD = 3
_MAX_BATCH_WARNINGS = 25
⋮----
class _RateLimitBreaker
⋮----
"""Per-batch circuit breaker: opens after 3 HTTP 429 per provider."""
⋮----
def __init__(self) -> None
⋮----
def is_open(self, provider: str) -> bool
⋮----
def record_rate_limit(self, provider: str) -> bool
⋮----
"""Count one 429 failure; True only on the transition to open."""
⋮----
def _is_rate_limit_error(exc: BaseException) -> bool
⋮----
response = getattr(exc, "response", None)
⋮----
def _cap_batch_warnings(warnings: Sequence[str]) -> list[str]
⋮----
"""Deduplicate (order-preserving) and cap batch warnings at 25."""
unique = list(dict.fromkeys(warnings))
⋮----
def providers_status() -> dict[str, Any]
⋮----
"""Report optional API keys and the always-available keyless providers."""
⋮----
delays = list(RETRY_DELAYS if retry_delays is None else retry_delays)
⋮----
request_kwargs: dict[str, Any] = {
⋮----
response = client.get(url, **request_kwargs)
⋮----
response = _request_with_retry(
⋮----
def _safe_stem(value: str) -> str
⋮----
stem = re.sub(r"[^a-zA-Z0-9_-]+", "-", value).strip("-_")
⋮----
def _clean_source_url(value: object) -> str
⋮----
"""Drop truncated/malformed source URLs instead of propagating them."""
text = str(value or "").strip()
⋮----
def _fold_tokens(text: str) -> list[str]
⋮----
folded = unicodedata.normalize("NFKD", text.casefold())
folded = "".join(
⋮----
def _relevance_score(query: str, title: str) -> float
⋮----
query_tokens = set(_fold_tokens(query))
⋮----
title_tokens = set(_fold_tokens(title))
matched = len(query_tokens & title_tokens)
⋮----
def _resolution_bonus(width: int) -> float
⋮----
"""Deterministic image-resolution ranking bonus (tie-break)."""
⋮----
def _license_version_from_text(raw: object) -> str
⋮----
match = re.search(r"(\d+\.\d+)", str(raw or ""))
⋮----
def _split_license_version(label: str) -> tuple[str, str]
⋮----
match = re.match(r"^(.*?)\s+(\d+\.\d+(?:\.\d+)?)$", label.strip())
⋮----
def _clean_creator(raw: object) -> str
⋮----
raw = ", ".join(str(item) for item in raw if str(item).strip())
text = re.sub(r"<[^>]+>", " ", str(raw or ""))
text = " ".join(html.unescape(text).split())
⋮----
key = os.environ.get("PEXELS_API_KEY", "")
⋮----
headers = {"Authorization": key}
params: dict[str, Any] = {"query": query, "per_page": max(1, limit)}
⋮----
payload = _get_json(
candidates: list[BrollCandidate] = []
⋮----
files = [
⋮----
chosen = max(
user = item.get("user") or {}
⋮----
candidates = []
⋮----
source = item.get("src") or {}
url = (
⋮----
key = os.environ.get("PIXABAY_API_KEY", "")
⋮----
per_page = max(1, min(limit, 200))
⋮----
videos = item.get("videos") or {}
chosen: dict[str, Any] | None = None
⋮----
entry = videos.get(name) or {}
⋮----
chosen = entry
⋮----
params: dict[str, Any] = {
⋮----
license_name = str(item.get("license") or "").lower()
url = item.get("url")
⋮----
filetype = "video" if kind == "video" else "bitmap"
params = {
info_key = "imageinfo"
mime_prefix = "video/" if kind == "video" else "image/"
payload = _get_json(client, _WIKIMEDIA_API, params=params)
pages = (payload.get("query") or {}).get("pages") or {}
⋮----
infos = page.get(info_key) or []
⋮----
info = infos[0]
mime = str(info.get("mime") or "")
url = info.get("url")
⋮----
metadata = info.get("extmetadata") or {}
⋮----
def _parse_ia_duration(raw: object) -> float
⋮----
text = str(raw).strip()
⋮----
total = 0.0
⋮----
total = total * 60.0 + float(part)
⋮----
def _archive_license_label(raw: object) -> str | None
⋮----
text = " ".join(str(raw or "").upper().split())
⋮----
docs = ((payload.get("response") or {}).get("docs") or [])[:limit]
⋮----
identifier = str(doc.get("identifier") or "")
⋮----
metadata_payload = _get_json(
metadata = metadata_payload.get("metadata") or {}
license_label = _archive_license_label(
⋮----
files = metadata_payload.get("files") or []
⋮----
def _mp4_size(entry: dict[str, Any]) -> int
⋮----
mp4_files = [
⋮----
chosen = max(mp4_files, key=_mp4_size)
filename = str(chosen.get("name") or "")
⋮----
items = ((payload.get("collection") or {}).get("items") or [])[:limit]
⋮----
data_list = item.get("data") or []
⋮----
data = data_list[0]
⋮----
nasa_id = str(data.get("nasa_id") or "")
collection_url = str(item.get("href") or "")
download_url = ""
⋮----
download_url = collection_url
⋮----
listing = _get_json(client, collection_url)
urls = (
mp4_urls = [
preferred = [
chosen_pool = preferred or mp4_urls
⋮----
download_url = chosen_pool[0]
⋮----
root = Path(local_media_dir).expanduser()
⋮----
extensions = VIDEO_EXTENSIONS if kind == "video" else IMAGE_EXTENSIONS
⋮----
rotation = 0
⋮----
probe = probe_media(path)
⋮----
rotation = int(getattr(probe, "rotation", 0) or 0)
duration = probe.duration_sec
⋮----
duration = 0.0
⋮----
_warning = (
⋮----
def _display_dims(probe: Any) -> tuple[int, int]
⋮----
"""Physical display dimensions (post-rotation metadata)."""
⋮----
def _video_suffix(url: str) -> str
⋮----
suffix = Path(url.split("?", 1)[0]).suffix.lower()
⋮----
def _candidate_filename(candidate: BrollCandidate) -> str
⋮----
stem = _safe_stem(candidate.candidate_id)
⋮----
head = client.head(url, timeout=60.0)
⋮----
head = None
⋮----
length_header = head.headers.get("content-length")
⋮----
declared = int(length_header)
⋮----
declared = 0
⋮----
total = 0
⋮----
"""Shared downloads dir when a shared cache is active."""
⋮----
candidate = downloads_dir / filename
⋮----
dest = downloads_dir / filename
temporary = downloads_dir / f".{filename}.{uuid4().hex}.tmp"
⋮----
local = Path(candidate.local_path or candidate.download_url)
⋮----
duration = candidate.duration_sec
⋮----
destination = destination_dir / _candidate_filename(candidate)
temporary = destination.with_name(
⋮----
cached = _cached_download_file(
⋮----
converted = destination.with_name(
⋮----
validated = candidate.model_copy(
⋮----
"""Download and validate one candidate into ``destination_dir``."""
dest_dir = Path(destination_dir)
⋮----
def _is_space_query(query: str) -> bool
⋮----
folded = unicodedata.normalize("NFKD", (query or "").casefold())
⋮----
key = os.environ.get("UNSPLASH_ACCESS_KEY", "")
⋮----
urls = item.get("urls") or {}
download_url = (
⋮----
links = item.get("links") or {}
⋮----
key = os.environ.get("COVERR_API_KEY", "")
⋮----
items = payload
⋮----
items = (
⋮----
items = []
⋮----
filtered_ai = 0
⋮----
is_ai = item.get("is_ai") is True or (
⋮----
value = item.get(field)
⋮----
download_url = value
⋮----
creator_raw = (
⋮----
default = ["pexels", "pixabay"]
⋮----
# Explicit allowlist always wins; without one, NASA only
# serves space-themed queries.
⋮----
default = [name for name in default if name != "nasa"]
⋮----
allowed = set(default)
⋮----
def _is_unsafe_content(candidate: BrollCandidate) -> bool
⋮----
"""True when title/creator/URLs match unsafe-content terms."""
folded = unicodedata.normalize(
⋮----
"""Atomically claim ``candidate_id``; True when newly claimed."""
⋮----
"""Ranked approved-folder candidates (provider="approved")."""
media_filter = kind if kind in {"video", "image"} else "all"
files = list_approved_media(
⋮----
media_filter=media_filter,  # type: ignore[arg-type]
⋮----
suffix = path.suffix.lower()
is_video = suffix in VIDEO_EXTENSIONS
⋮----
duration = float(probe.duration_sec)
cand_kind: Literal["video", "image"] = "video"
⋮----
cand_kind = "image"
⋮----
suffix_hash = hashlib.sha1(
scoring_text = f"{path.parent.name} {path.stem}"
⋮----
catalog_path = Path(output_dir) / "broll_catalog.json"
catalog: dict[str, Any] = {}
⋮----
existing = json.loads(
⋮----
existing = None
⋮----
catalog = existing
⋮----
_existing = catalog.get(candidate.candidate_id)
_queries: list[str] = []
⋮----
_prev = _existing.get("queries")
⋮----
_queries = [str(q) for q in _prev]
⋮----
_queries = [str(_existing["query"])]
⋮----
_entry = catalog.get(_cid)
⋮----
_merged = [str(q) for q in (_entry.get("queries") or [])]
⋮----
temporary = catalog_path.with_name(
⋮----
_AI_GENERATED_MARKERS = (
⋮----
def is_ai_generated_candidate(candidate: BrollCandidate) -> bool
⋮----
"""True for unambiguously AI-generated media (never approved).

    Approved local media is always trusted; detection requires
    explicit phrases/markers, never the bare token ``ai``.
    """
⋮----
haystack = " ".join(
haystack = haystack.replace("_", " ").replace("-", " ")
⋮----
_AI_GENERATED_BOOL_KEYS = (
_AI_GENERATED_TEXT_RE = re.compile(
⋮----
"""Structural AI-generated check on raw provider payloads.

    True when boolean AI flags are set, ``content_type == "ai"``,
    or title/tags text carries explicit AI-generation markers.
    """
payload = raw_payload if isinstance(raw_payload, dict) else {}
⋮----
tags_text = " ".join(str(tag) for tag in tags)
⋮----
tags_text = str(tags or "")
⋮----
_GENERIC_SCENE_FALLBACKS: dict[str, str] = {
⋮----
"""Expand single generic terms into concrete visual scenes.

    Returns ``(query, expanded)``; only 1-token queries in the
    banned set are rewritten (context keywords win, then the
    per-term fallback scene).
    """
tokens = _fold_tokens(query)
⋮----
scene = _scene_for_folded(f"{query} {context_text}")
⋮----
scene = _GENERIC_SCENE_FALLBACKS.get(tokens[0])
⋮----
"""Cascade free providers, download valid media and return warnings."""
⋮----
query = query.strip()
⋮----
kinds: list[Literal["video", "image"]] = (
output = Path(output_dir)
excluded_ids = set(exclude_candidate_ids or [])
excluded_queries: dict[str, list[str]] = {}
_warned_excluded: set[str] = set()
results: list[BrollCandidate] = []
warnings: list[str] = []
⋮----
cache = (
cache_namespace = "broll"
cache_key = "|".join(
⋮----
cached_items = cache.get(cache_namespace, cache_key)
⋮----
restored: list[BrollCandidate] = []
cache_valid = True
⋮----
restored_candidate = BrollCandidate.model_validate(
except Exception:  # noqa: BLE001 - stale cache refetches
cache_valid = False
⋮----
order = _provider_order(
⋮----
remaining = limit - len(results)
fetch_limit = min(50, max(remaining * 6, 12))
⋮----
candidates = _local_candidates(
⋮----
candidates = _pexels_candidates(
⋮----
candidates = _pixabay_candidates(
⋮----
candidates = _openverse_candidates(
⋮----
candidates = _archive_video_candidates(
⋮----
candidates = _unsplash_candidates(
⋮----
candidates = _nasa_video_candidates(
⋮----
candidates = _wikimedia_candidates(
⋮----
kept_videos: list[BrollCandidate] = []
⋮----
candidates = kept_videos
⋮----
candidates = [
relevant = [
⋮----
candidates = sorted(
_specific_tokens = [
⋮----
folded_title = _fold(candidate.title or "")
⋮----
kept = [
⋮----
candidates = kept
⋮----
_claim_key = (
⋮----
validated = _validated_candidate(
⋮----
client_ctx = (
⋮----
tokens = [
⋮----
before = len(results)
⋮----
"""Write an offline top-3-per-query candidate curation page."""
⋮----
sections: list[str] = []
⋮----
items = list(entry.get("items") or [])[:3]
⋮----
query = _html.escape(str(entry.get("query") or ""))
cards: list[str] = []
⋮----
local = str(getattr(item, "local_path", "") or "")
local_path = Path(local).expanduser() if local else None
preview = ""
⋮----
uri = local_path.resolve().as_uri()
⋮----
uri = ""
⋮----
preview = (
⋮----
width = int(getattr(item, "width", 0) or 0)
height = int(getattr(item, "height", 0) or 0)
resolution = (
duration = float(getattr(item, "duration_sec", 0.0) or 0.0)
duration_label = (
candidate_id = str(
title_html = _html.escape(
provider_html = _html.escape(
license_html = _html.escape(
⋮----
document = (
target = output / "broll_candidates.html"
⋮----
temporary = target.with_name(f".{target.name}.{uuid4().hex}.tmp")
⋮----
"""Run N searches sharing one HTTP client and one catalog write.

    Identical queries (normalized query/kind/orientation/limit) are
    deduplicated to a single execution within the batch; unique
    queries run with at most 2 concurrent workers. The catalog is
    persisted exactly once at the end. Output order and count match
    the input list exactly, duplicates included.
    """
⋮----
parsed: list[dict[str, Any]] = []
⋮----
def dedup_key(item: dict[str, Any]) -> tuple[str, str, str, int]
⋮----
normalized_query = " ".join(item["query"].casefold().split())
⋮----
unique: dict[tuple[str, str, str, int], dict[str, Any]] = {}
⋮----
def run_one(item: dict[str, Any]) -> tuple[list[BrollCandidate], list[str]]
⋮----
results_by_key: dict[tuple[str, str, str, int], tuple[list[BrollCandidate], list[str]]] = {}
breaker = _RateLimitBreaker()
used_ids: set[str] = set()
used_lock = threading.Lock()
⋮----
futures = {
⋮----
all_candidates = [
⋮----
results_by_query: list[dict[str, Any]] = []
all_warnings: list[str] = []
⋮----
capped = _cap_batch_warnings(all_warnings)
⋮----
log_path = output / "cache" / "broll_warnings.json"
⋮----
temporary = log_path.with_name(
````

## File: vf-motion/src/vf_motion/__init__.py
````python
"""Web Animation alpha graphics and Kdenlive motion projects."""
⋮----
__version__ = "1.15.0"
````

## File: vf-motion/AGENTS.md
````markdown
# vf-motion v1.15.0 — Web Animation Kdenlive-first

Você opera o `vf-motion` via MCP. Trabalhe sobre `job_state.json` +
`edited_transcript.json` (modo `2b`) e **não gere MP4** no fluxo normal.

## Pergunta única no início

Confirme: pasta do projeto (`job_state.json`) ou vídeo avulso, quais
gráficos/efeitos entram (template, 2.5D, texto atrás), janelas e mídia
local para perspectiva.

## Fluxo obrigatório

1. `motion_health` (`smoke_matte=True` opcional, sem baixar pesos):
   confira FFmpeg/ffprobe, `melt_ok`, NVENC, browser local, Playwright,
   extra `[matte]`, cache do modelo e `frei0r.c0rners`.
2. `motion_templates`: escolha entre os 16 templates (`kpi_counter`,
   `bar_chart`, `lower_third`, `news_card`, `kinetic_title`, `callout_box`,
   `line_chart`, `donut_chart`, `comparison_table`, `timeline_steps`,
   `quote_card`, `bullet_checklist`, `code_block`, `terminal_command`,
   `architecture_flow`, `prompt_card`), com `theme`/`theme_path` de
   `BrandTheme` (`bernardes_ai`, `canal_principal`, `default`); perfil herdado do `JobState.channel_profile` e `motion_locate_phrase`.
3. `motion_render_graphic` (opcional): gere só o asset WebM VP9 com alfa
   real a partir de template + params (deadline proporcional, sem travar).
   `motion_capture_web_scroll`: capture uma página rolando para MP4.
   `motion_suggest_camera_fx`: sugira efeitos de câmera na V1 só em
   ênfases semânticas reais (hook, pivô, métrica com unidade, pergunta,
   fechamento), desviando de B-roll, WebMs, gráficos V3/V4 e tela (ocupação total).
4. `motion_apply` (`background=True` + polling `motion_status`/`motion_cancel` para lotes longos; progresso por item no `motion_apply_result.json`): aplique os itens ao envelope cumulativo:
   - `kind="graphic"`: Web Animation transparente (`z_hint=20`, sobre V1;
     `screen_zone` + anticolisão com legendas via `--vf-bottom-safe`; renders idênticos reusam cache por hash SHA-256 (`assets/motion/.<id>.hash`, `meta["cached"]`) sem re-renderizar;
     `asset_id` é opcional (auto `g01`/`persp01`/`tb01`), `anchor_text`
     sincroniza o início à palavra falada, `enforce_reading_time=True`
     garante o tempo mínimo de leitura e `local_path` de `.webm` com alfa
     é reusado sem re-renderizar; `allow_broll_overlap` vai para a meta;
   - `kind="perspective_25d"`: mídia com `corners` 2.5D (`z_hint=15`),
     polida por padrão (`polish=True`: PNG emoldurado + `qtblend` suave);
   - `kind="web_scroll"`: captura rolando (`url`, `z_hint=20`);
   - `kind="text_behind"`: letreiro (`z_hint=20`) + apresentador recortado
     com alfa (`z_hint=30`) — janela de no máximo 8 s, exige `[matte]`;
     `fallback_on_matte_error=True` mantém só o letreiro com warning;
   - `kind="camera_fx"`: movimento de câmera na V1 (`effect` = `zoom_in`,
     `zoom_out`, `punch_in`, `punch_out`, `drift_pan`, `jump_punch_in`,
     `snap_zoom_in`, `snap_zoom_out`, `micro_drift`, `drop_in`, `drop_out`, `drop_in_slow_zoom_out`, `slow_zoom_in_drop_out`) via
     `meta["v1_camera_fx"]`, sem asset próprio (`dock` face-safe: `auto` nunca cobre o rosto; `center` só explícito).
5. Confira `kdenlive_path`, `manifest_path`, `review_motion.html`,
   `job_state_path` e as contagens no retorno.
6. Só gere MP4 se o usuário pedir: `motion_render` (`preview`/`final`).

## Regras

- **Nunca** chame `motion_render` no fluxo normal; `2b` não cria `.mp4`.
- `motion_apply` preserva `cut`/`captions`/`broll`/`audio` no
  `job_state.json` e valida itens dentro do `BaseTimeline`.
- Templates são 100% offline (zero CDN) e renderizam frame a frame pelo
  relógio `__vfSetTime` no Edge/Chrome local — sem baixar Chromium extra.
- Preserve `opencode.json` local; nunca altere o config global.
- Em erro, use `error_code`/`fix_hint`; não apague artefatos.
- Ao terminar, mostre paths gerados, itens aplicados e se o render foi
  opt-in.
````

## File: recipes/teste_completo.md
````markdown
# Teste completo de todos os MCPs — `/teste-completo`

Receita canônica ativável no OpenCode: digite `/teste-completo` ou peça
*"faça um teste completo usando o vídeo na pasta raiz"*.

Objetivo: exercitar **todos os 6 MCPs instalados** (`vf-cut`,
`vf-captions`, `vf-broll`, `vf-audio`, `vf-motion`, `vf-shorts`) sobre um
único vídeo, gerando **1 `.kdenlive` longo final unificado**
(`<stem>_final.kdenlive`, com decupagem + >= 1 vídeo e 1 imagem de
B-roll a cada 45 s + áudio nivelado/ducked/SFX + motion + legendas smart
alinhadas; etapas intermediárias em `stages/`) **e 3 projetos
`.kdenlive` de 3 Shorts diferentes** (`short_01`, `short_02`,
`short_03`), sem nenhum `.mp4` automático.
Ao adicionar um MCP futuro ao `mcp_registry.json`, some a etapa dele aqui.

> **Pré-requisito `matte_ok`**: confira `matte_ok` no `motion_health`
> (`u2net_human_seg.onnx` **não** baixa implicitamente; se `false`,
> todo `text_behind` entra em modo letreiro fallback
> `matte_model_not_cached_sign_only_fallback`, sem baixar nada).

Reuso global (antes de decupar): rode `vf-core cache-status <video>`
(ou `cut_reuse_or_status`) — havendo decupagem verificada no
`_vf_cache/` do vídeo, clone direto via `vf-core clone-base-job`
(**zero re-execução de Whisper**; um Whisper só por vídeo entre
todos os projetos); só rode o `vf-cut` completo sem cache ou
para ajuste pedido na decupagem.

## Passo 0 — Descoberta do vídeo raiz

1. Liste arquivos de vídeo (`*.mp4`, `*.mkv`, `*.mov`) diretamente na pasta
   raiz do projeto. Ignore subpastas (`work/`, `teste_completo_out/`,
   `exports/`).
2. Se houver `0` vídeos: pare e avise o usuário.
3. Se houver `> 1`: liste-os e peça ao usuário escolher exatamente 1 antes de
   começar (única pergunta permitida nesta receita).
4. Se houver exatamente `1`: siga de forma autônoma até o final, sem novas
   perguntas.
5. Crie a subpasta `teste_completo_out/` e use-a como saída de todas as
   etapas. Guarde `<stem>` = nome do vídeo sem extensão.

## Etapa 1 — `vf-cut` (decupagem modo `2b`, sem MP4)


`cut_health(probe_aligner=True)` → `cut_analyze` (com auto-glossário
`sample_only=True` se o usuário não passou glossário; confira
`post_glossary_candidates` — já devolvidos pela amostra — e, havendo
termos novos, repita com `glossary=[...]`; **no máximo 2 passadas de ASR** no total: se `post_glossary_candidates == []`, **não repita o
ASR** e pare após a 1ª passada com glossário) → `cut_transcript`
paginado: repita com `offset=next_offset` até
`read_progress.complete == true` → `cut_plan` (resolver gates +
`verify_audio=True` até `verify_passed == true` e
`export_blocked == false` (1ª passada ~45–60 s; repetições
instantâneas via cache por `plan_signature` — `force_verify=True`
invalida; `auto_apply_safe_actions=True` aplica ações seguras
com rollback); com `align_scope="all_kept"` no
plano final, alinhando todos os clipes mantidos e populando o
`aligned_words.json` completo para `vf-captions` e `vf-shorts`; semântica unificada:
`update_mode="replace"` para a lista completa e
`update_mode="merge"` apenas com `add_*` (`add_trim_clips=[...]`,
`add_discard_clip_ids=[...]`) / `verify_audio=True` — merge sem
`add_*` falha fechado) → `cut_export(targets=["kdenlive"],
output_dir="teste_completo_out")` (grava o cumulativo em
`stages/<stem>_cut.kdenlive` e `<stem>_final.kdenlive`).
Passe `channel_profile` uma única vez no `cut_analyze`/`cut_export`
(gravado no `JobState` e herdado por todos os MCPs seguintes) e use
`cut_locate_phrase` para achar `clip_id`/`word_index` exatos em trims
cirúrgicos, sem paginar o JSON gigante.

Confira a criação de `*_job_state.json`, `*_base_timeline.json` e
`*_edited_transcript.json`, e `0` arquivos `.mp4` gerados nesta etapa.
Guarde o `job_state_path` retornado: ele alimenta todas as etapas seguintes.
Logo após o export, rode o mapa de cena uma única vez:

```bash
uv run --project <raiz>/vf-core vf-core scene-map <job_state_path>
```

Ele grava `scene_map.json` no barramento (rostos/tela por segmento),
alimentando `vf-broll`, `vf-motion` e `vf-shorts` sem re-varrer o vídeo.

## Etapa 2 — `vf-broll` (B-roll denso + Ken Burns + `review.html`)


`broll_health` → `broll_suggest_slots(max_slots=0, density_sec=45.0, pair_video_and_image=True, pre_roll_sec=0.15)`
(alinhado à `anchor_word`: o B-roll entra 0,15 s **antes** da
palavra-chave — nunca antes do início da sentença — e sai depois
dela, com `covered_text` na janela; `variable_pacing=True` dá
durações de 2.5–5.5 s pelo arco da frase)
→ `broll_search_batch` em lote (1 cliente/catálogo, até 2 por slot;
`shared_cache_dir` compartilhado — default persistente entre
vídeos) e `source_mode="auto"` (todos os aprovados de
`~/.vf-studio/approved/broll` primeiro, completando online só o
necessário; ver `docs/MIDIA_APROVADA.md`) e `broll_search` buscando
em cascata pelo menos o suficiente para aplicar
**pelo menos 1 vídeo e 1 imagem para cada 45 segundos** do vídeo editado
(variedade de `zoom_in`,
`zoom_out`, `pan_left`, `pan_right`, `tilt_up`, `tilt_down`,
`diagonal_kb`, `slide_in_right`, `slide_in_bottom` com cover-crop
full-frame; mídia que
não preenche 16:9 usa `fit_mode="blur_bg"` no item — ou
`default_fit_mode` no apply — em vez de distorcer) → `broll_apply` com o
`job_state_path` atualizado e `generate_review_html=True`, enviando cada
item por `candidate_id` puro (só `candidate_id` + `start_sec` +
`end_sec` são obrigatórios — ou posicione por frase com
`anchor_phrase` + `duration_sec`, resolvido via `locate_phrase`:
escolha as palavras no texto limpo e confirme os tempos com
`broll_locate_phrase`, sem matemática manual; título, licença e créditos são herdados
do `broll_catalog.json` da busca; os guias Kdenlive preservam
`query`/`provider` de cada item) e com
`fade_in_sec`/`fade_out_sec` **dentro de cada item**, nunca como
argumentos do apply. Limites duros da busca: vídeo `<= 40 MB` e
`<= 180 s` (pré-corte `.mkv` na aplicação); downloads novos ficam
em `broll_pool/` (nada de mídia solta na raiz da saída).

**Não** rode `broll_cleanup_unused` ainda: a limpeza dos downloads
não referenciados só acontece no fim (Etapa 7, após os Shorts), para
não apagar originais que o `review.html` pode querer trocar.

Confira o `_dados/revisao/broll_candidates.html` do lote (top-3 por query com
preview, resolução e licença) para curadoria visual rápida, e o
`review.html` (com a `anchor_word` destacada, as
palavras cobertas e o seletor de mídia alternativa por card; clipes
`slide_in_*` sem fade duplo), a
contagem vídeo+imagem por janela de 45 s
(meta `1+1 / 45 s`), avisos `broll_image_upscaled` quando houver, e
`0` `.mp4` gerados. Se o usuário rearranjar a revisão interativa
(Drag & Drop), reaplique com `broll_apply_review` (1 passo:
recompila, valida, atualiza `CREDITS.md` e o dashboard) ou passando
`overrides_path` = `review_overrides.json` exportado no apply.

## Etapa 3 — `vf-motion` (compilação final unificada do vídeo longo)


`motion_health` (confira `matte_ok` — sempre igual a
`matte_health.ok`, **sem download implícito** de pesos; baixe o modelo
só com `allow_matte_download=True` explícito se quiser `text_behind`
real; com `matte_ok=false` e `text_behind` no projeto, rode
`baixar_assets.bat --fetch-matte` antes) →
`motion_suggest_camera_fx(mode="hybrid")` (só ênfases semânticas reais — hook,
pivô, métrica com unidade, pergunta, fechamento — desviando de
B-roll/WebMs e com snap às bordas reais da `V1`) →
`motion_apply` direto, de preferência `background=True` +
polling `motion_status(output_dir)` a cada 10–15 s (~12–15 s/gráfico,
~3–5 min no lote completo com browser persistente; progresso/ETA incremental em
`motion_apply_result.json`) (**pelo menos 5 animações HTML distintas**
distribuídas ao longo do vídeo inteiro — `lower_third`,
`kpi_counter`, `line_chart` ou `bar_chart`, `comparison_table`,
`timeline_steps` ou `bullet_checklist` ou `quote_card` —
opcionalmente com `theme="bernardes_ai"`; **sem**
`motion_render_graphic` duplicado separadamente: cada placement
traz `anchor_text` exato da fala sincronizada,
`enforce_reading_time=True`, `asset_id` opcional e pode reusar
`local_path` de `.webm` pré-renderizado com alfa sem
re-renderizar) sem
`project_name` (default) e `generate_review_html=True`, incluindo
`camera_fx` na V1 (efeitos `zoom_in`, `zoom_out`, `punch_in`,
`punch_out`, `drift_pan`, `jump_punch_in`, `snap_zoom_in`,
`snap_zoom_out`, `micro_drift` combinados a partir das sugestões),
`>= 1` gráfico Web Animation em `V3`, `1` efeito `perspective_25d`
polido (PNG emoldurado + `qtblend` suave, `polish=True`) e
(se `[matte]` disponível) `1` efeito `text_behind` sincronizado pelos
segmentos-fonte da decupagem, com `fallback_on_matte_error=True` para
o letreiro nunca travar o fluxo.

**Pré-voo `scene_map` (obrigatório)**: antes de escolher a janela
do `text_behind`, confira o `scene_map.json` do job e só use
janelas com `has_face && !is_screen_recording && !in_corner`
(nunca sobre gravação de tela nem PiP de canto — o pipeline emite
`text_behind_segment_not_presenter_face` e força o letreiro para
baixo/canto nesses casos). Os gráficos dockam face-safe
(`dock="auto"` nunca cobre o rosto; `center` só explícito).

Isto atualiza **1 único arquivo `.kdenlive` final**
(`teste_completo_out/<stem>_final.kdenlive`, estágios em
`stages/<stem>_motion.kdenlive`) contendo tudo junto no mesmo projeto,
com o retorno persistido em `motion_apply_result.json` (`status`/
`items_status` incrementais, warnings, contagens e caminhos — mesmo
se a sessão cair no meio — e `has_alpha == true` obrigatório em
todo `.webm` (alfa real VP9a verificado fail-closed:
`motion_webm_missing_alpha` reprova; **proibido**
`allow_broll_overlap=true` como contorno — sobreposição se corrige
cortando, movendo ou descartando, nunca autorizando manualmente):
decupagem (`V1`/`A1`), B-rolls vídeo+imagem (`V2`), motion (`V3`/`V4`),
áudio nivelado/ducked/SFX (`A1`/`A2`/`A3`) e legendas smart alinhadas
(`.ass`). Confira o `review_motion.html` e `0` `.mp4` gerados.

## Etapa 4 — `vf-audio` (A1 `-16 LUFS` + A2 ducking + A3 SFX)


`audio_health` → `audio_suggest_cues(max_sfx=4)` (lê os manifestos
`broll` + `motion` do job; SFX **básicos** — `whoosh`, `click`,
`pop`, `hit` — só em mudanças reais na tela, com `gain_db` sutil
de `-20` a `-14 dB`; com manifestos visuais, zero cue em midpoint) → `audio_search` com `source_mode="auto"` buscando `1` trilha
`kind="music"` com `allow_vocals=False` e `allow_attribution=True`
(aprovados exclusivos se `~/.vf-studio/approved/{sfx,music}` tiver
arquivos — zero HTTP; senão online, com trim de pico para `whoosh`
de 3,5–12 s)
(música/SFX CC-BY entram com crédito; `shared_cache_dir` opcional) e `min_duration_sec=60`
(sem voz; playlist `music_tracks` com 2 trilhas + `crossfade_sec`
se disponíveis) e `>= 3` efeitos
`kind="sfx"` sem voz falada (bloqueio anti-pronúncia da cascata
free/keyless/local, zero síntese procedural) → `audio_apply` com o
`job_state_path` atualizado, `dialogue_mode="auto"`,
`normalize_dialogue=True`, `dialogue_target_lufs=-16.0`,
`voice_polish="clean"`, `ducking_mode="tight_adaptive"` e
`generate_review_html=True`, referenciando música e SFX por
`candidate_id` do `audio_catalog.json` (downloads em `audio_pool/`;
itens SFX com schema `at_sec`/`max_duration_sec`/`category`/`gain_db`
e `align_peak=True` (pico alinhado ao corte); varie os arquivos
de SFX por categoria — nunca repita o mesmo clique 3× seguidos
(o apply emite `audio_sfx_repeated_same_file`);
a limpeza `audio_cleanup_unused` só roda no fim, na Etapa 7).
Os ganhos e o loop da cama vão
**dentro do item de música** (`loop`, `base_gain_db` e `duck_gain_db`
de cada item), nunca como argumentos do apply.

Confira o `review_audio.html`, o `dialogue_mode_used` (track_gain ou
normalized_wav com `dialogue_a1_norm.wav`), `true_peak_dbtp`/
`effective_lufs`/`target_reached` (atenção ao warning
`dialogue_lufs_target_not_reached`) e `0` `.mp4` gerados.

## Etapa 5 — `vf-captions` (smart captions + anticolisão V2/V3)


`captions_health` → `captions_presets` → `captions_suggest_smart` →
`captions_generate` usando `job_state_path` da Etapa 1
(o modo `smart` lê o `dialogue_a1_norm.wav` da Etapa 4 e os
manifestos `broll` (Etapa 2) + `motion` (Etapa 3) do job como
janelas bloqueadas/suaves: zero legenda sobre WebM/B-roll e
zero legenda travada; `captions_ass` sai com
`provider/license="generated"`),
(opcionalmente `channel_profile="bernardes_ai"` ou
`"canal_principal"` no início para herdar tema/preset do canal),
`caption_mode="smart"`, `smart_max_moments=0` (auto-escala 12–22% em
vídeos longos), `smart_hook_preset="opus_punch"`,
`style_rotation=["editorial_gold", "cyber_neon", "cinema_pill", "mono_terminal", "opus_punch"]`
(os 5 estilos alternam ciclicamente nos momentos do corpo; o gancho
mantém o preset do hook), `preset="editorial_gold"` (base),
`highlight_mode="active_word"`,
`size_rotation=["pequena", "media", "grande"]` (1º terço
`pequena`, 2º `media`, 3º `grande`), `tail_linger_sec=0.22`,
`min_last_word_sec=0.22`, `align_words="auto"`
(reusa `aligned_words.json` do `vf-cut` quando presente) e
`text_corrections` se necessário (ex.: `{"team minis": "Gemini"}`) e,
opcionalmente, `theme="bernardes_ai"` (ou `"canal_principal"`) para
herdar cor ativa e fonte do `BrandTheme` em todos os estilos.

Confira `selected_moments` (gancho `is_hook` nos primeiros 30 s, nenhum
terminando em conector suspenso), `range_presets`, o status do
alinhamento (`alignment_applied`/`alignment_reason`/
`reused_cut_alignments`/`reuse_reason`; confira
`reused_cut_alignments > 0` quando o `vf-cut` já alinhou) e ausência
de `.mp4`. As legendas passam pelo clamp acústico anti-travamento
sobre o áudio editado (nenhuma palavra fica presa após o fim da fala). Sem
`project_name`, grava `stages/<stem>_captions.kdenlive` +
`<stem>_final.kdenlive`.

## Etapa 6 — `vf-shorts` (3 projetos de Shorts diferentes)


`shorts_health` → `shorts_suggest_hooks(max_hooks=5)` → escolha **3
ganchos distintos** (sem terminar em conector suspenso) e chame
`shorts_create` 3 vezes com `generate_qa_sheet=True` (cada Short ganha
seu `qa_contact_sheet.png` vertical 9:16 para conferência visual):

- `short_01/short_01.kdenlive` com `layout="full_face"`
  (legendas `caption_size="pequena"`);
- `short_02/short_02.kdenlive` com `layout="split_screen"` usando
  vários B-rolls distintos da Etapa 2 em `bottom_media_paths`
  (evitando `short_bottom_media_excessive_loop`; legendas
  `caption_size="media"`) (`.mp4` ou `.mkv` pré-cortado
  são aceitos; `bottom_fit_mode="cover"`, metade inferior 100%
  preenchida com `avfilter.crop`);
- `short_03/short_03.kdenlive` com `layout="screen_speaker_split"`
  (cabeça/ombros do apresentador na metade superior via crop seguro
  `tight_head` — rosto inteiro, nunca cortado na borda — e a tela
  apresentada na metade inferior: mesma fonte recortada longe da
  facecam de canto, ou `bottom_media_path` se informado;
  `bottom_fit_mode="blur_bg"` compõe fundo desfocado quando a mídia
  inferior não for 16:9). Legendas com `caption_size="grande"`.

Confira `tracking_method`/`warnings` de cada Short
(`face_tracking_fallback_centered` quando o rastreio cai no centro;
`speaker_x_hint` força `manual_hint`) e o diagnóstico
`segment_tracking` de cada segmento (`reason`, `mean_luma`,
`frames_decoded`, `suggested_speaker_x_hint`).

Para cada Short, rode `captions_generate(..., caption_mode="full",
preset="opus_punch", align_words="auto", caption_position="lower_third")`
sobre o `job_state_path` daquele Short (`short_01` com
`caption_size="pequena"`, `short_02` com `caption_size="media"` e
`short_03` com `caption_size="grande"`), atualizando cada
`short_0X.kdenlive` **no lugar**
(in-place, sem criar `<stem>_final.kdenlive` novo) com legendas 9:16.

Se o vídeo for curto demais (< 90 s) para 3 janelas sem sobreposição,
gere quantas couberem e avise explicitamente quais faltaram.

## Etapa 7 — Validação final (`vf-core validate-project` + QA visual)


Se houve `broll_apply_review(..., refresh_downstream=True)` (ou
`vf-core refresh-downstream <job_state>`), áudio e legendas já
foram recalculados em cascata — confira `stale_stages` vazio no
`JobState`. Só agora, após os Shorts, rode `broll_cleanup_unused` e
`audio_cleanup_unused` (se ainda não rodaram) e a limpeza de cache
(`clean-cache`) abaixo.

Via CLI do `vf-core`, sem depender do binário no `PATH`:

```bash
uv run --project <raiz>/vf-core vf-core validate-project teste_completo_out/<stem>_final.kdenlive --job-state <job_state_path> --summary
uv run --project <raiz>/vf-core vf-core qa-sheet teste_completo_out/<stem>_final.kdenlive --output-dir teste_completo_out --job-state <job_state_path> --timeout 0
uv run --project <raiz>/vf-core vf-core youtube-pack teste_completo_out --job-state <job_state_path>
uv run --project <raiz>/vf-core vf-core extract-thumbnails teste_completo_out/<stem>_final.kdenlive teste_completo_out --job-state <job_state_path>
uv run --project <raiz>/vf-core vf-core dashboard teste_completo_out --job-state <job_state_path>
uv run --project <raiz>/vf-core vf-core clean-cache teste_completo_out
```

Confira `ok == true` e `attributions_complete == true` no relatório
(o `--summary` imprime só o resumo: contagens, atribuições e áudio),
mais `editorial_checks.motion_alpha_ok == true`,
`editorial_checks.v3_v4_graphic_overlaps == []` e
`editorial_checks.cross_stage_duplicate_sources == []`
de validação, a geração de
`final_validation_report.json` e **`CREDITS.md`** (tabela de
atribuições pronta para a descrição), além das imagens da contact
sheet de QA visual. Inspecione visualmente
`_dados/relatorios/thumbnails/thumbnails_sheet.png` e leia
`_dados/relatorios/YOUTUBE_UPLOAD.md` antes do relatório final.

## Etapa 8 — Relatório final (zero `.mp4` automático)


Entregue um resumo estruturado contendo:

- caminho do `.kdenlive` longo unificado (`<stem>_final.kdenlive`),
  contendo V1 com `camera_fx`/A1 (cortes), V2/V3/V4 (B-roll + motion),
  `.ass` smart alinhado, A1/A2/A3 de áudio, e os intermediários em
  `stages/`;
- caminhos dos 3 projetos de Shorts (`short_01`, `short_02`, `short_03`);
- caminhos de `review.html`, `review_audio.html` e `review_motion.html`;
- caminhos de `final_validation_report.json` e `CREDITS.md`;
- caminho de `motion_apply_result.json` e os `qa_contact_sheet.png`
  dos Shorts (`short_01`/`short_02`/`short_03`) — **inspecione
  visualmente** os `qa_contact_sheet.png` (longo e Shorts, que
  amostram legendas) conferindo a legibilidade dos 3 tamanhos
  (`pequena`/`media`/`grande`) antes de fechar este relatório;
- tabela de licenças/atribuições de todos os assets usados;
- estatísticas: vídeos/imagens de B-roll aplicados vs. meta `1+1 / 45 s`,
  status do alinhamento CTC (`alignment_applied`/`alignment_reason`/
  `reused_cut_alignments`), modo de normalização da A1
  (`dialogue_mode_used`/`target_reached`), efeitos `camera_fx` na V1 e
  `tracking_method` de cada Short;
- pergunta única final oferecendo renderização opt-in via
  `motion_render` (`melt.exe`) apenas se o usuário pedir.

## Resiliência controlada

Se, em ambiente sem internet, `broll_search` ou `audio_search` retornar `0`
resultados online e não houver pasta local, reporte explicitamente qual
etapa ficou sem mídia externa, registre os `warnings` retornados e continue
as demais etapas sem inventar mídia procedural. Se o browser local ou o
extra `[matte]` estiverem ausentes, reporte as etapas de `vf-motion`
afetadas e siga com o restante.

## Organização final

Rode `vf-core organize-output <pasta-do-projeto>`: a raiz mantém
apenas `.kdenlive` (e `.mp4` opt-in) finais e, ao lado de cada
`.kdenlive`, o sidecar `<projeto>.kdenlive.ass` de legendas
(nunca movê-lo para `_dados/`); todo o restante vive em `_dados/`. Inspecione visualmente o `_dados/relatorios/qa_contact_sheet.png` (apresentador
centralizado nos Shorts) antes do relatório. Para o cache compartilhado,
`vf-cut reuse-or-status <video>` e `vf-core cache-status <video>` mostram o
reuso sem rodar Whisper de novo; rode `vf-core cache-prune <dir-do-cache>`
para expirar entradas antigas/excedentes do `_vf_cache/`.

## Cache compartilhado

`vf-core clone-base-job <video> <out> --channel-profile ...` sem
`--aggressiveness`/`--cut-mode` auto-seleciona a base verificada mais
recente do `_vf_cache/` e herda `scene_map.json` e `text_corrections`
do cache; `vf-core clean-cache <pasta>` funciona direto na raiz com
`_dados/`; `vf-core melt-path` mostra o melt ativo.
````

## File: vf-audio/src/vf_audio/pipeline.py
````python
"""Kdenlive-first audio pipeline: dialogue gain, ducking and SFX."""
⋮----
def _clean_source_url(value: str) -> str
⋮----
def _resolve_path(base: Path, raw: str) -> Path
⋮----
path = Path(raw).expanduser()
⋮----
def _frames(seconds: float, profile: KdenliveProfile) -> int
⋮----
def _asset_frames(duration_sec: float, profile: KdenliveProfile) -> int
⋮----
def _unique_id(raw: str, used: set[str]) -> str
⋮----
candidate = raw
index = 2
⋮----
candidate = f"{raw}_{index}"
⋮----
def _segment_id(asset_id: str, index: int, total: int) -> str
⋮----
def _prepare_job_copy(job_path: Path, output_dir: Path) -> Path
⋮----
raw = (
⋮----
path = _resolve_path(job_path.parent, raw)
⋮----
def _load_base_timeline(job: JobState, job_path: Path) -> BaseTimeline
⋮----
source = _resolve_path(
⋮----
base = base_timeline_from_video(video_path)
base_path = output_dir / "base_timeline.json"
⋮----
job = JobState(
job_path = output_dir / "job_state.json"
⋮----
def _resolve_local(placement_path: str, output: Path) -> Path
⋮----
local = Path(placement_path).expanduser()
⋮----
local = output / local
⋮----
# The bed is normalized to the dialogue target; placement gains
# live exclusively in the volume keyframes (absolute dB), so the
# XML envelope reads base_gain_db/duck_gain_db directly.
⋮----
merged: dict[str, dict[str, Any]] = {}
⋮----
catalog_path = Path(base) / "audio_catalog.json"
⋮----
payload = json.loads(
⋮----
entry = catalog.get(candidate_id)
⋮----
target = str(_resolve_local(local_path, output).resolve())
⋮----
raw = str(entry.get("local_path") or "")
⋮----
candidate = Path(raw)
⋮----
candidate = output / candidate
⋮----
update: dict[str, Any] = {}
⋮----
value = entry.get(field)
⋮----
entry_license = str(entry.get("license") or "")
⋮----
entry = _catalog_entry_for(
⋮----
"""Auto-fill empty music asset_id (candidate, stem, or music_XX)."""
⋮----
raw = placement.candidate_id or (
sanitized = re.sub(r"[^A-Za-z0-9_-]", "-", raw).strip("-_")[:64]
derived = sanitized or f"music_{index + 1:02d}"
⋮----
"""Apply dialogue gain, ducked music and SFX to a Kdenlive envelope."""
_apply_started = time.perf_counter()
⋮----
parsed_music = [
⋮----
parsed_sfx = [
_pre_profile = (
_voice_only = (
⋮----
output = Path(output_dir)
⋮----
transcript: EditedTranscript
original_job_dir: Path | None = None
⋮----
original_job_dir = Path(job_state_path).expanduser().parent
job_path = _prepare_job_copy(Path(job_state_path), output)
job = read_json_model(job_path, JobState)
transcript = _load_transcript(
⋮----
video = Path(str(video_path)).expanduser().resolve()
⋮----
channel_profile = resolve_job_profile(job)
⋮----
voice_polish = channel_profile.voice_polish
⋮----
ducking_mode = channel_profile.ducking_mode
_voice_only_profile = (
audio_envelope = load_audio_envelope(job)
catalog_bases = [output, job_path.parent]
⋮----
catalog = _load_audio_catalogs(catalog_bases)
⋮----
resolved_music = [
resolved_sfx = [
base = _load_base_timeline(job, job_path)
profile = base.profile
edited_duration = float(transcript.edited_duration_sec)
⋮----
edited_duration = float(base.edited_duration_sec)
⋮----
measured_lufs: float | None = None
true_peak_dbtp: float | None = None
⋮----
dialogue_gain_db = float(dialogue_gain_db_override)
⋮----
info = measure_dialogue_gain_db(
dialogue_gain_db = float(info.get("dialogue_gain_db") or 0.0)
raw_measured = info.get("measured_lufs")
measured_lufs = (
raw_peak = info.get("true_peak_dbtp")
true_peak_dbtp = (
⋮----
dialogue_gain_db = 0.0
⋮----
use_normalized_wav = False
⋮----
use_normalized_wav = True
⋮----
projected = measured_lufs + dialogue_gain_db
⋮----
dialogue_mode_used = "normalized_wav"
⋮----
dialogue_mode_used = "track_gain"
⋮----
dialogue_mode_used = "off"
⋮----
speech_intervals = build_speech_intervals(
breath_points_sec: list[float] = []
⋮----
breath_points_sec = [0.0, max(0.0, edited_duration - 0.8)]
grid = 90.0
⋮----
_layout2_audio = int(getattr(job, "layout_version", 1) or 1) >= 2
_layout_audio = (
assets_dir = (
⋮----
dialogue_wav_path_str = ""
⋮----
dialogue_dest = assets_dir / "dialogue_a1_norm.wav"
built = build_normalized_dialogue_wav(
dialogue_wav_path_str = str(dialogue_dest.resolve())
raw_measured = built.get("measured_lufs")
⋮----
measured_lufs = float(raw_measured)
raw_peak = built.get("true_peak_dbtp")
⋮----
true_peak_dbtp = float(raw_peak)
⋮----
effective_lufs = measured_lufs
⋮----
effective_lufs = round(measured_lufs + dialogue_gain_db, 2)
⋮----
effective_lufs = None
⋮----
target_reached = True
⋮----
target_reached = (
warnings: list[str] = []
⋮----
_sfx_file_counts: dict[str, int] = {}
_sfx_file_labels: dict[str, str] = {}
⋮----
_key = os.path.normcase(str(_local.resolve()))
⋮----
entries: list[AssetEntry] = []
review_items: list[ReviewItem] = []
used_ids: set[str] = set()
⋮----
playlist_spans: dict[int, list[tuple[int, float, float, float, float]]] = {}
⋮----
_durations = [
_total_start = min(
_total_end = max(
_total_end = min(_total_end, edited_duration)
⋮----
uid = _unique_id(placement.asset_id, used_ids)
⋮----
start_sec = float(placement.start_sec)
end_sec = (
end_sec = min(end_sec, edited_duration)
⋮----
raw_segments = playlist_spans[music_index]
segments = [
⋮----
segments = build_looped_music_segments(
⋮----
is_first = index == 0
is_last = index == len(segments) - 1
fade_in_sec = placement.fade_in_sec if is_first else seg_fade_in
fade_out_sec = (
keyframes = build_ducking_keyframes(
⋮----
sfx_uids = [
sfx_jobs: dict[tuple[str, float], tuple[Path, Path]] = {}
sfx_keys: list[tuple[str, float]] = []
⋮----
key = (
⋮----
sfx_cancel = threading.Event()
⋮----
max_duration = float(_key[1])
⋮----
trim_start = 0.0
⋮----
trim_start = max(0.0, leading_silence - 0.015)
source_duration = float(_probe.duration_sec)
⋮----
# Long SFX fallback: extract the peak-centered window
# (peak - 0.35s .. +max_duration) with short fades.
peak_sec = trim_start + float(peak_offset)
win_start = max(0.0, peak_sec - 0.35)
win_end = min(
fade_out_start = max(win_start, win_end - 0.06)
trimmed = dest_path.with_name(
⋮----
sfx_prepared: dict[tuple[str, float], tuple[Path, Any, float, float]] = {}
⋮----
sfx_errors: dict[tuple[str, float], BaseException] = {}
⋮----
futures = {
⋮----
job_key = futures[fut]
⋮----
except BaseException as exc:  # noqa: BLE001
⋮----
first_key = next(
⋮----
timeline_at = float(placement.at_sec)
⋮----
timeline_at = max(
room = edited_duration - timeline_at
duration_sec = max(
end_sec = timeline_at + duration_sec
⋮----
stage_path = None
manifest = StageManifest(
manifest_path = (
⋮----
review_path: Path | None = None
⋮----
review_path = build_review_html(
approved_count = sum(
⋮----
except Exception as exc:  # noqa: BLE001 - reported in warnings
⋮----
raw = (job.manifests or {}).get(stage)
⋮----
manifest_path = _resolve_path(job_path.parent, raw)
⋮----
def _sfx_file_key(placement: SfxPlacement) -> str
⋮----
"""Remap replay SFX onto fresh cues, rotating files per category.

    The same-category candidate whose file differs from the last
    file used in that category is preferred, so the same sound is
    never repeated consecutively when an alternative exists.
    """
unused = list(spec_sfx)
remapped: list[SfxPlacement] = []
last_file_by_category: dict[str, str] = {}
⋮----
same_category = [
candidates = same_category or unused
⋮----
last_file = last_file_by_category.get(cue.category)
pick = next(
⋮----
"""Re-run audio apply from the stored ``replay_spec``.

    SFX placements are remapped onto fresh ``suggest_audio_cues``
    anchors computed from the *current* broll/motion manifests
    (same downloaded files, same category preferred, ``max_sfx``
    respected); music and voice parameters are replayed as-is.
    Raises ``ValueError("audio_replay_spec_missing")`` fail-closed
    when the audio manifest carries no spec.
    """
job_path = Path(job_state_path).expanduser().resolve()
⋮----
manifest = _load_stage_manifest(job, job_path, "audio")
spec = (manifest.meta or {}).get("replay_spec") if manifest else None
⋮----
spec = dict(spec)
output_dir = Path(str(spec.pop("output_dir", job_path.parent)))
music_spec = spec.pop("music", [])
sfx_spec = spec.pop("sfx", [])
max_sfx = int(spec.pop("max_sfx", len(sfx_spec)) or 0)
spec_sfx = [
replay_sfx: list[SfxPlacement] = spec_sfx
⋮----
transcript = _load_transcript(job, job_path, None)
cues = suggest_audio_cues(
fresh = [cue for cue in cues if cue.kind == "sfx"]
⋮----
replay_sfx = _remap_replay_sfx(spec_sfx, fresh)
⋮----
"""Render an audio .kdenlive to MP4 explicitly through melt."""
project = Path(kdenlive_path)
output = (
````

## File: vf-broll/src/vf_broll/mcp_server.py
````python
"""FastMCP server for free B-roll search and Kdenlive projects."""
⋮----
mcp = FastMCP("vf-broll", version=__version__)
⋮----
_FIX_HINTS = {
⋮----
def _error_code(exc: Exception) -> str
⋮----
message = str(exc)
⋮----
def _tool_error(fn: Callable[..., Any], exc: Exception) -> dict[str, Any]
⋮----
code = _error_code(exc)
⋮----
def tool_guard(fn: Callable[..., Any]) -> Callable[..., Any]
⋮----
signature = inspect.signature(fn)
⋮----
@wraps(fn)
    def guarded(*args: Any, **kwargs: Any) -> dict[str, Any]
⋮----
guarded.__signature__ = signature  # type: ignore[attr-defined]
⋮----
def _approved_media_health() -> dict[str, Any]
⋮----
directory = resolve_approved_dir("broll")
⋮----
def _health_payload() -> dict[str, Any]
⋮----
ffmpeg: str | None = None
ffprobe: str | None = None
nvenc_payload: dict[str, object] | None = None
⋮----
ffmpeg = find_ffmpeg()
⋮----
ffprobe = find_ffprobe()
⋮----
nvenc_payload = asdict(probe_nvenc())
⋮----
melt = find_melt()
provider_status = providers_status()
video_keyed = [
image_keyed = [
video_degraded = not video_keyed
capability_summary = {
⋮----
def run_self_check() -> dict[str, Any]
⋮----
"""Return the health payload used by installers and setup_local."""
⋮----
job_path = Path(job_state_path).expanduser()
job = read_json_model(job_path, JobState)
raw = transcript_path or job.edited_transcript_path
⋮----
path = Path(raw).expanduser()
⋮----
path = job_path.parent / path
⋮----
video = Path(video_path).expanduser().resolve()
⋮----
@tool_guard
def broll_health_impl(work_dir: str = "") -> dict[str, Any]
⋮----
"""Report FFmpeg, melt, NVENC, providers and package versions."""
⋮----
@mcp.tool
def broll_health(work_dir: str = "") -> dict[str, Any]
⋮----
"""Suggest B-roll slots from the edited transcript."""
transcript = _load_transcript(
profile = resolve_job_profile(job_state_path or None)
effective_min = (
effective_max = (
scene_map = None
occupancy = None
job: JobState | None = None
⋮----
job = read_json_model(
except Exception:  # noqa: BLE001 - transcript load already raised
job = None
⋮----
scene_map = load_scene_map(job)
⋮----
occupancy = load_timeline_occupancy(
except Exception:  # noqa: BLE001 - occupancy is best-effort
⋮----
_slot_warnings: list[str] = []
slots = suggest_broll_slots(
warnings: list[str] = list(_slot_warnings)
⋮----
"""Locate a word/phrase in the job transcript exactly."""
transcript = load_job_transcript(job_state_path)
⋮----
matches = locate_phrase(
⋮----
"""Search free providers in cascade and download valid media."""
effective_approved = approved_dir
⋮----
effective_approved = resolve_job_profile(
⋮----
"""Search several queries in batch sharing one HTTP client.

    ``queries`` aceita strings ou dicts
    ``{"query": str, "kind": "any"|"video"|"image",
    "limit": int, "orientation": str}``; circuit-breaker 429 por
    provedor e warnings do lote deduplicados (máx. 25).
    """
⋮----
_warnings_log = Path(output_dir) / "cache" / "broll_warnings.json"
⋮----
"""Search several queries in batch sharing one HTTP client."""
⋮----
"""Apply approved B-roll placements to a cumulative Kdenlive project."""
result = apply_broll_project(
⋮----
"""Reapply review overrides, recompile, validate and dashboard."""
⋮----
"""Render a B-roll .kdenlive to MP4 explicitly via melt."""
result = render_broll_kdenlive(
⋮----
@tool_guard
def broll_cleanup_unused_impl(output_dir: str) -> dict[str, Any]
⋮----
"""Remove unreferenced downloads from ``broll_pool/``."""
⋮----
@mcp.tool
def broll_cleanup_unused(output_dir: str) -> dict[str, Any]
⋮----
def main(argv: list[str] | None = None) -> int
⋮----
parser = argparse.ArgumentParser(prog="vf-broll-mcp")
⋮----
args = parser.parse_args(argv)
⋮----
payload = run_self_check()
````

## File: vf-broll/AGENTS.md
````markdown
# vf-broll v1.17.0 — B-roll free Kdenlive-first

Você opera o `vf-broll` via MCP. O padrão é **modo `2b`**: trabalhe sobre
`job_state.json` + `edited_transcript.json` e **não gere MP4**.

## Pergunta única no início

Confirme: pasta do projeto (`job_state.json`) ou vídeo avulso, tema/cena,
quantidade de inserções e se aceita o fallback keyless sem chaves de API.

## Fluxo obrigatório

1. `broll_health`: confira FFmpeg/ffprobe, `melt_ok`, NVENC e provedores.
2. `broll_suggest_slots`/`broll_locate_phrase`: slots do transcript com `spoken_context` (slots pulam gravações de tela do `scene_map`; perfil do canal herdado do `JobState.channel_profile`),
   `suggested_queries`, `anchor_word` (pré-roll `pre_roll_sec=0.15`),
   `covered_text` e pacing variável (`variable_pacing`, 2.5–5.5 s).
3. `broll_search`: busque mídia free em cascata e baixe só o que for validado.
   - `PEXELS_API_KEY`/`PIXABAY_API_KEY`/`UNSPLASH_ACCESS_KEY`/
     `COVERR_API_KEY` são opcionais (Unsplash fotos, Coverr vídeo;
     cache de busca de 24 h em `cache/search_cache.json`);
   - sem chaves, usa `openverse`/`wikimedia` (keyless) e `local_media_dir`;
   - busca com retry/backoff (429/5xx), queries em inglês e relevância
     por título; downloads vão para `broll_pool/` (nada solto na raiz);
     imagem menor que o canvas gera `broll_image_upscaled`;
   - nunca invente mídia procedural; se nada for válido, retorne `warnings`.
   - `broll_search_batch`: lote de queries com 1 cliente/catálogo (`limit=2` por slot), circuit-breaker 429 por provedor (3× abre) e warnings deduplicados (máx. 25, log completo em `cache/broll_warnings.json`); `shared_cache_dir` compartilha cache de busca **e** downloads (`<shared>/downloads/`, sem re-baixar a mesma mídia; ranking de imagens prefere ≥1920px) e `broll_health.capability_summary` avisa vídeo keyless degradado.
   - Mídia aprovada: `source_mode="auto"` (default) usa todos os aprovados de `~/.vf-studio/approved/broll` primeiro e só completa online o que faltar (zero HTTP se bastarem); `"approved_only"`/`"online_only"` forçam o lado; candidatos online com termos de violência/NSFW (`_UNSAFE_CONTENT_TERMS`) ou vídeo > 180 s nos metadados nunca são baixados; guias Kdenlive mostram `B-roll [provedor] "busca"`; queries genéricas de 1 palavra viram cenas visuais (`broll_generic_query_expanded`), candidatos online abaixo da relevância mínima caem (`broll_low_relevance_filtered`) e os modos `dense`/`full_cover` vêm de `broll_coverage_mode` do perfil (`full_cover`: blocos contíguos gap 0 até o fim do vídeo com `transition="cut"`; `sparse`/`dense` fora das janelas `v1_camera_fx`).
4. `broll_apply`: envie os `items` aprovados por `local_path` ou
   `candidate_id` puro (ou `anchor_phrase`+`duration_sec` resolvidos via `locate_phrase`; créditos do catálogo `broll_catalog.json`), janelas aprovadas sem sobreposição em V2 (apara/empurra/descarta), com `start_sec`,
   `end_sec`, `kind`, `motion` (10 movimentos: `zoom_in`, `zoom_out`,
   `pan_left`, `pan_right`, `tilt_up`, `tilt_down`, `diagonal_kb`,
   `slide_in_right`, `slide_in_bottom` ou `static`), `transition` (`auto`/`fade`/`cut`) e fades **dentro de cada item**. Mídia que
   não preenche o frame usa `fit_mode` (`cover`, `blur_bg` com fundo
   desfocado ou `custom_bg` com `background_image_path`); imagens usam
   Ken Burns no `qtblend` e vídeos são pré-cortados em `.mkv` (limites
   40 MB/180 s na busca; `slide_in_*` sem fade duplo). Após revisar,
   reaplique com `broll_apply_review` (1 passo; recalcula áudio/legendas via `refresh_downstream=True`) ou `overrides_path`.
5. Confira `kdenlive_path`, `manifest_path`, `review_html_path`,
   `job_state_path`, `placement_count` e `approved_count`.
6. Só gere MP4 se o usuário pedir: `broll_render` (`preview`/`final`).

## Regras

- **Nunca** chame `broll_render` no fluxo normal; `2b` não cria `.mp4`.
- `broll_apply` valida `100%` dos `local_path` antes de gravar e preserva
  `cut`/`captions`/outros manifestos no `job_state.json`.
- `review.html` lista contexto/licença/provedor, destaca a `anchor_word` e
  as palavras cobertas e troca a mídia por alternativas no card;
  `approved=False` aparece na revisão mas não entra no `.kdenlive`.
- Imagem: quadrado/padrão deve cobrir o canvas; use `zoom_factor` 1.06–1.18.
- Vídeo B-roll: `source_in_sec` é clampado; vídeo inteiro < 0,2 s falha com
  `broll_video_too_short`.
- `broll_cleanup_unused` remove downloads do `broll_pool/` não referenciados (exige `broll_apply` prévio; retorna `freed_bytes`/`kept_referenced_count`, preserva referências de qualquer `.kdenlive` incl. `short_*`; vídeo 90°/270° rejeitado em `landscape` e imagem <1600px avisada).
- Preserve `opencode.json` local; nunca altere o config global nem grave
  chaves de API em texto.
- Em erro, use `error_code`/`fix_hint`; não apague artefatos.
- Ao terminar, mostre paths gerados, slots, licenças, provedores e se o
  render foi opt-in.
````

## File: vf-captions/AGENTS.md
````markdown
# vf-captions v1.17.0 — Legendas karaoke Kdenlive-first

Você opera o `vf-captions` via MCP. O padrão é **modo `2b`**: trabalhe sobre
`job_state.json` + `edited_transcript.json` e **não gere MP4**.

## Pergunta única no início

Confirme: pasta do projeto (`job_state.json`) ou vídeo avulso; modo de legenda
(`full`, `first_30s`, `smart` ou `ranges`); orientação 16:9/9:16; preset ou
`auto`; `active_word` (padrão) ou `karaoke_fill`.

## Fluxo obrigatório

1. `captions_health`: confira FFmpeg/ffprobe, `melt_ok`, fontes e ASR.
2. `captions_presets`: 5 estilos elegantes (`editorial_gold`, `opus_punch`,
   `cyber_neon`, `cinema_pill`, `mono_terminal`). `auto` = `editorial_gold`
   16:9 e `opus_punch` 9:16; legados `yt_*`/`short_*` via
   `include_legacy=True`.
3. `captions_suggest_smart` (somente leitura): peça momentos-chave antes de
   gerar; retorna `moments`, `suggested_ranges`, `hook_count` e cobertura.
4. `captions_generate`:
   - modo `2b`: `job_state_path`; avulso: `video_path` (+ `transcript_path`);
   - `caption_mode="full"|"first_30s"|"smart"|"ranges"` (vazio infere);
   - `smart_*` ajusta gancho/corpo (`smart_max_moments=0` auto-escala);
     `ranges` seletivos com `range_presets` por trecho;
   - `style_rotation` alterna os 5 estilos nos momentos do corpo
     (gancho preserva o preset); animação pop/quique via preset;
   - `theme`/`theme_path` (BrandTheme) recolorem a palavra ativa e
     priorizam a fonte do tema; `channel_profile` (`bernardes_ai`/
     `canal_principal`) preenche tema/preset quando vazios; vazio = padrão;
   - anticolisão reversa: gráficos `screen_zone="bottom"` no manifesto
     de motion sobem as legendas sobrepostas para `\an8` (`collision_shifts`);
   - zero piscar: eventos contíguos em centissegundos (bridge ≤0,40 s
     sem `\fad` nas emendas; densidade `smart_captions_per_min` do perfil);
   - `text_corrections` corrige erros ASR; `aligned_words.json` do
     `vf-cut` é reusado antes do CTC (`reused_cut_alignments`,
     `reuse_reason`); Shorts (`short_XX`) atualizam in-place.
   - `tail_linger_sec`/`min_last_word_sec`/`timing_offset_ms` controlam sync;
   - `selection_diff` explica remoções `collision_v2`/`collision_v3` do
     `smart`; reuso CTC é em sentenças (`reused_cut_words_count` em palavras);
   - `caption_size` (`pequena`/`media`/`grande`), `caption_position`
     (`bottom`/`lower_third`/`center`) e `size_rotation` por momento;
     `vf-captions replay <job_state>` recalcula via `replay_spec`.
   - `align_words="off"|"auto"|"ctc"` (CTC exige `vf-captions[align]`);
   - `preset`, `max_words_per_line`, `max_lines` e `uppercase` opcionais.
5. Confira `kdenlive_path`, `ass_path`, `srt_path`, `caption_mode`,
   `selected_moments`, `alignment_applied`, `chunk_count` e `dialogue_count`.
6. Só gere MP4 se o usuário pedir: `captions_render` (`preview`/`final`).

## Regras

- **Nunca** chame `captions_render` no fluxo normal; `2b` não cria `.mp4`.
- `full` cobre toda a fala; `first_30s` corta após 30 s (+ grace de frase);
  `smart` prioriza ganchos dos primeiros 30 s e respeita gap/cobertura.
- Preserve `opencode.json` local; nunca altere o config global.
- `captions_generate` atualiza `job_state.json` adicionando `captions` sem
  remover `cut`/`broll`/outros manifestos.
- Em erro, use `error_code`/`fix_hint`; não apague artefatos.
- Ao terminar, mostre paths, preset, modo, ranges, chunks e diálogos.
````

## File: vf-motion/src/vf_motion/pipeline.py
````python
"""Kdenlive-first motion pipeline: graphics, 2.5D and text-behind."""
⋮----
_IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp"}
_VIDEO_EXTENSIONS = {".mp4", ".webm", ".mov", ".m4v"}
⋮----
def _clean_source_url(value: str) -> str
⋮----
def _resolve_path(base: Path, raw: str) -> Path
⋮----
path = Path(raw).expanduser()
⋮----
def _frame_at(seconds: float, profile: KdenliveProfile) -> int
⋮----
def _unique_id(raw: str, used: set[str]) -> str
⋮----
candidate = raw
index = 2
⋮----
candidate = f"{raw}_{index}"
⋮----
def _prepare_job_copy(job_path: Path, output_dir: Path) -> Path
⋮----
raw = (
⋮----
path = _resolve_path(job_path.parent, raw)
⋮----
def _load_base_timeline(job: JobState, job_path: Path) -> BaseTimeline
⋮----
source = _resolve_path(
⋮----
base = base_timeline_from_video(video_path)
base_path = output_dir / "base_timeline.json"
⋮----
job = JobState(
job_path = output_dir / "job_state.json"
⋮----
def _resolve_local(raw: str, output: Path) -> Path
⋮----
local = Path(raw).expanduser()
⋮----
local = output / local
⋮----
def _image_size(path: Path) -> tuple[int, int]
⋮----
spec = MotionGraphicSpec(
⋮----
template=template,  # type: ignore[arg-type]
⋮----
html_content = render_template(
⋮----
def _effective_screen_zone(placement: MotionPlacement) -> str
⋮----
"""Active caption windows from captions_plan.json (best-effort)."""
candidates = [
⋮----
payload = json.loads(
⋮----
windows: list[tuple[float, float]] = []
⋮----
items = payload.get(key)
⋮----
start = float(item.get("start_sec") or 0.0)
end = float(item.get("end_sec") or 0.0)
⋮----
"""Soft 0.25 s fade-in/out opacity ramp for polished clips."""
fps = profile.fps_num / max(1, profile.fps_den)
total = max(1, int(duration_frames))
fade = min(
⋮----
def kf(offset: int, opacity: float) -> dict[str, Any]
⋮----
by_offset: dict[int, dict[str, Any]] = {}
⋮----
"""Rounded-corner framed card with soft shadow on transparency."""
⋮----
rgba = image.convert("RGBA")
⋮----
radius = max(8, int(min(width, height) * 0.04))
mask = Image.new("L", (width, height), 0)
draw = ImageDraw.Draw(mask)
⋮----
rounded = Image.new("RGBA", (width, height), (0, 0, 0, 0))
⋮----
accent = (
border_w = max(3, int(min(width, height) * 0.008))
border_draw = ImageDraw.Draw(rounded)
⋮----
pad = max(12, int(min(width, height) * 0.03))
shadow_alpha = mask.point(lambda value: int(value * 0.45))
shadow = Image.new("RGBA", (width, height), (0, 0, 0, 0))
⋮----
shadow = shadow.filter(ImageFilter.GaussianBlur(8))
canvas = Image.new(
⋮----
"""Short SHA-256 digest of everything determining the render."""
theme = load_brand_theme(
payload = {
raw = json.dumps(
⋮----
dest = assets_dir / f"{uid}.webm"
hash_path = assets_dir / f".{uid}.hash"
⋮----
"""Independent HTML renders (graphic + text_behind signs)."""
jobs: list[dict[str, Any]] = []
⋮----
window = float(placement.end_sec - placement.start_sec)
⋮----
frames = probe.total_frames or max(
⋮----
src_ar = source_width / source_height
canvas_ar = profile.width / profile.height
⋮----
target_size = (int(profile.width), int(profile.height))
⋮----
temporary = dest.with_name(f"{dest.stem}.tmp.{uuid4().hex}.png")
⋮----
rgb = ImageOps.exif_transpose(image).convert("RGB")
background = ImageOps.fit(
background = background.filter(ImageFilter.GaussianBlur(24))
background = ImageEnhance.Brightness(background).enhance(0.65)
foreground = ImageOps.contain(
canvas = background.copy()
offset = (
⋮----
temporary = dest.with_name(f"{dest.stem}.tmp.{uuid4().hex}{dest.suffix}")
width = int(profile.width)
height = int(profile.height)
graph = (
args: list[str] = [find_ffmpeg(), "-y"]
⋮----
"""Index ``broll_catalog.json`` entries by resolved local path."""
by_path: dict[str, dict[str, Any]] = {}
loaded_any = False
seen: set[str] = set()
⋮----
base_path = Path(base)
⋮----
catalog_path = base_path / "broll_catalog.json"
⋮----
loaded_any = True
⋮----
local = str(entry.get("local_path") or "")
⋮----
local_path = Path(local).expanduser()
⋮----
local_path = base_path / local_path
⋮----
_ASSET_ID_PREFIXES: dict[str, str] = {
_V3_KINDS = {"graphic", "perspective_25d", "web_scroll", "text_behind"}
⋮----
_OVERLAY_KINDS = {"graphic", "perspective_25d", "text_behind"}
⋮----
"""Guarantee zero overlap (+0.30 s gap) between motion overlays.

    Approved graphic/perspective/text_behind placements are
    processed in applied-start order: on collision the previous
    end is trimmed when its readable minimum still fits,
    otherwise the current start shifts past it (dropped when
    nothing fits before the video end).
    """
warnings: list[str] = []
dropped: list[int] = []
approved_overlays = sorted(
kept: list[tuple[int, MotionPlacement]] = []
⋮----
trimmed_end = float(placement.start_sec) - 0.30
⋮----
min_required = compute_min_readable_duration(
⋮----
min_required = 1.0
⋮----
update: dict[str, Any] = {
⋮----
shifted_start = float(prev.end_sec) + 0.30
⋮----
new_end = min(float(placement.end_sec), float(edited_duration))
⋮----
paired: list[tuple[int, MotionPlacement]] = []
kept_by_index = dict(kept)
⋮----
_FOOTER_TEMPLATES = {
⋮----
_POSITION_DOCKS = {
⋮----
"""Resolve the on-screen dock that never covers the presenter's face.

    Explicit ``dock``/``params.position`` win; footer templates dock
    at the bottom; screen recordings dock top-right with a warning;
    face segments dock on the side opposite the face (alternating
    sides for a centralized presenter). ``center`` is only ever
    returned when explicitly requested.
    """
explicit = str(getattr(placement, "dock", "auto") or "auto")
⋮----
position = str((placement.params or {}).get("position") or "").casefold()
⋮----
segment = _scene_segment_at(scene_map, float(placement.start_sec))
horizontal = placement.template in _FOOTER_TEMPLATES
⋮----
cx = float(segment.cx)
⋮----
# No scene_map (or no segment at start): assume a
# centralized presenter — the safe default.
cx = 0.5
⋮----
"""Derive ids, align ``anchor_text`` and enforce reading time."""
⋮----
counters: dict[str, int] = {}
staged: list[MotionPlacement] = []
⋮----
update: dict[str, Any] = {}
⋮----
prefix = _ASSET_ID_PREFIXES.get(placement.kind, "m")
⋮----
matches = locate_phrase(
⋮----
aligned = float(matches[0].start_sec)
duration = float(
⋮----
duration = float(placement.duration_sec or 0.0)
⋮----
duration = compute_min_readable_duration(
⋮----
duration = 3.5
new_end = min(edited_duration, aligned + duration)
⋮----
start_for_side = float(
segment = _scene_segment_at(scene_map, start_for_side)
⋮----
side = "right"
⋮----
side = "left"
⋮----
side = ""
⋮----
params = dict(placement.params or {})
⋮----
v3_starts = sorted(
normalized: list[MotionPlacement] = []
⋮----
minimum = compute_min_readable_duration(
current = float(placement.end_sec - placement.start_sec)
⋮----
limit = float(edited_duration)
following = [
⋮----
limit = min(limit, following[0] - 0.15)
new_end = min(
⋮----
new_duration = new_end - float(placement.start_sec)
ext: dict[str, Any] = {
⋮----
placement = placement.model_copy(update=ext)
⋮----
def _motion_result_path(output: Path) -> Path
⋮----
"""Result JSON path honoring the clean ``_dados/`` layout."""
state_candidate = (
legacy_candidate = Path(output) / "motion_apply_result.json"
⋮----
"""Apply motion graphics to a cumulative Kdenlive envelope."""
⋮----
parsed = [
⋮----
output = Path(output_dir)
resolved: list[tuple[MotionPlacement, Path | None]] = []
⋮----
local: Path | None = None
⋮----
local = _resolve_local(placement.local_path, output)
⋮----
_job_id = start_motion_apply_job(
⋮----
transcript: EditedTranscript
⋮----
job_path = _prepare_job_copy(Path(job_state_path), output)
job = read_json_model(job_path, JobState)
transcript = _load_transcript(
source_video = _resolve_path(job_path.parent, job.source_video)
⋮----
video = Path(str(video_path)).expanduser().resolve()
⋮----
source_video = video
_ = transcript
base = _load_base_timeline(job, job_path)
profile = base.profile
edited_duration = float(base.edited_duration_sec)
⋮----
edited_duration = float(transcript.edited_duration_sec)
_profile = resolve_job_profile(job)
_scene_map = load_scene_map(job)
⋮----
before = len(parsed)
parsed = [item for item in parsed if item.kind != "graphic"]
⋮----
_planned_starts = [float(p.start_sec) for p in parsed]
⋮----
_dropped_placements = [
parsed = [placement for _idx, placement in _paired_overlays]
_planned_by_position = [
resolved = []
⋮----
local = None
⋮----
_layout2_motion = int(getattr(job, "layout_version", 1) or 1) >= 2
_layout_motion = (
assets_dir = (
⋮----
entries: list[AssetEntry] = []
review_items: list[ReviewItem] = []
used_ids: set[str] = set()
warnings: list[str] = [
camera_fx_items: list[dict[str, Any]] = []
⋮----
progress = TaskProgress(output, "motion_apply", len(parsed))
⋮----
uids = [
result_path = _motion_result_path(output)
items_status: list[dict[str, Any]] = []
⋮----
snapshot_lock = threading.Lock()
current_uid = ""
current_kind = ""
_apply_job_id = uuid4().hex
_apply_started = time.monotonic()
_batch_progress: dict[str, Any] = {"done": 0, "active": False}
_batch_items_status: dict[str, dict[str, Any]] = {}
_batch_done_ids: set[str] = set()
_batch_item_durations: list[float] = []
_batch_last_done_at = time.monotonic()
⋮----
def _write_result_snapshot(status: str) -> None
⋮----
def _write_result_snapshot_locked(status: str) -> None
⋮----
total = len(parsed)
_done_ids = {
completed = min(total, len(_done_ids))
elapsed = max(0.0, time.monotonic() - _apply_started)
eta: float | None = None
⋮----
eta = (
⋮----
eta = elapsed / completed * (total - completed)
⋮----
eta = 0.0
_known_ids = {
_snapshot_items = list(items_status) + [
⋮----
browser_session: MotionBrowserSession | None = None
shared_browser = None
⋮----
cancel_event = threading.Event()
rendered_probes: dict[int, Any] = {}
render_errors: dict[int, BaseException] = {}
⋮----
caption_windows = _caption_windows(job, job_path, output)
bottom_safe_by_index: dict[int, int] = {}
caption_collisions_avoided = 0
⋮----
_dock_by_index: dict[int, str] = {}
⋮----
webm_digests: dict[int, str] = {}
cached_indices: set[int] = set()
⋮----
_window = float(_placement.end_sec - _placement.start_sec)
_render_duration = (
_digest = _webm_cache_digest(
⋮----
html_jobs = _html_render_jobs(
⋮----
browser_session = MotionBrowserSession()
⋮----
shared_browser = browser_session.browser
batch_jobs: list[HtmlBatchRenderJob] = []
⋮----
_spec = MotionGraphicSpec(
_html = render_template(
⋮----
def _on_batch_event(event: dict[str, Any]) -> None
⋮----
current_uid = uids[int(event["asset_id"])]
⋮----
current_uid = str(event.get("asset_id") or "")
⋮----
_uid = uids[int(event["asset_id"])]
⋮----
_uid = str(event.get("asset_id") or "")
⋮----
_now = time.monotonic()
⋮----
_batch_last_done_at = _now
⋮----
current_kind = placement.kind
uid = uids[item_index]
current_uid = uid
item_has_alpha = False
duration = float(placement.end_sec - placement.start_sec)
⋮----
pre_rendered = local is not None
pre_rendered_alpha = False
⋮----
pre_rendered_alpha = True
⋮----
probe = probe_media(dest)
⋮----
render_duration = (
⋮----
probe = rendered_probes[item_index]
⋮----
probe = _render_graphic(
_digest = webm_digests.get(item_index)
⋮----
item_has_alpha = bool(
⋮----
corners = (
catalog_entry = catalog_by_path.get(str(local.resolve()))
eff_creator = placement.creator
eff_license = placement.license
eff_license_version = placement.license_version
eff_provider = placement.provider
eff_source_url = placement.source_url
⋮----
eff_creator = eff_creator or str(
⋮----
eff_license = str(
eff_license_version = eff_license_version or str(
⋮----
eff_provider = str(
eff_source_url = eff_source_url or str(
suffix = local.suffix.lower()
asset_path = local
blur_bg = False
⋮----
asset_path = _prepare_blur_bg_image(
⋮----
blur_bg = True
kind: Literal["image", "video"] = "image"
⋮----
_accent = load_brand_theme(
asset_path = _polish_perspective_image(
⋮----
meta: dict[str, Any] = {
review_kind: Literal["video", "image"] = "image"
item_has_alpha = bool(placement.polish)
⋮----
kind = "video"
review_kind = "video"
⋮----
probe = probe_media(local)
⋮----
source_in_frame = _frame_at(
⋮----
asset_path = _prepare_blur_bg_video(
probe = probe_media(asset_path)
source_in_frame = 0
⋮----
meta = {
⋮----
scroll_dest = assets_dir / f"{uid}.mp4"
scroll_probe = capture_web_scroll_mp4(
⋮----
effect = placement.effect or "zoom_in"
⋮----
duration_frames = max(
⋮----
else:  # text_behind
sign_dest = assets_dir / f"{uid}_sign.webm"
_tb_segment = _scene_segment_at(
_tb_forced_dock = ""
⋮----
_tb_forced_dock = (
⋮----
sign_probe = rendered_probes[item_index]
⋮----
sign_probe = _render_graphic(
presenter_dest = assets_dir / f"{uid}_presenter.webm"
source_segments = map_edited_window_to_source(
⋮----
presenter_probe = None
fallback_band = ""
matte_error: Exception | None = None
matte_code = ""
effective_allow_download = bool(
⋮----
matte_error = FileNotFoundError(
matte_code = "matte_model_not_cached"
⋮----
presenter_probe = (
⋮----
matte_error = exc
⋮----
matte_code = "matte_timeout"
⋮----
matte_code = "matte_dependency_missing"
⋮----
_seg0 = source_segments[0]
_scene_seg = _scene_segment_at(
⋮----
_band_top = float(
_band_bottom = float(
⋮----
_band_center = (_band_top + _band_bottom) / 2.0
_sign_position = (
fallback_band = _sign_position
⋮----
_sign_position = "bottom"
fallback_band = "bottom_default"
⋮----
item_has_alpha = probe_webm_has_alpha(sign_dest)
⋮----
except BaseException as exc:  # noqa: BLE001 - persisted, re-raised
⋮----
stage_path = None
manifest = StageManifest(
manifest_path = (
⋮----
except Exception as exc:  # noqa: BLE001 - reported in warnings
⋮----
review_path: Path | None = None
⋮----
review_path = build_review_html(
⋮----
_final_completed = min(
result = MotionApplyResult(
⋮----
_ACTIVE_MOTION_JOBS: dict[str, dict[str, Any]] = {}
_ACTIVE_MOTION_LOCK = threading.Lock()
⋮----
def _motion_job_key(output_dir: Path) -> str
⋮----
"""Validate placements synchronously, then run apply on a thread.

    Returns the new ``job_id``. Raises ``ValueError`` with
    ``motion_job_already_running: <job_id>`` when a job is already
    active for the same output directory.
    """
⋮----
key = _motion_job_key(Path(output_dir))
job_id = uuid4().hex
⋮----
existing = _ACTIVE_MOTION_JOBS.get(key)
⋮----
def _run() -> None
⋮----
except BaseException:  # noqa: BLE001 - persisted to result file
⋮----
thread = threading.Thread(
⋮----
def _read_motion_result(output: Path) -> dict[str, Any] | None
⋮----
def get_motion_job_status(output_dir: Path) -> dict[str, Any]
⋮----
"""Live registry status, falling back to the result file."""
output = Path(output_dir).expanduser().resolve()
key = _motion_job_key(output)
⋮----
entry = _ACTIVE_MOTION_JOBS.get(key)
payload = _read_motion_result(output)
⋮----
status: dict[str, Any] = dict(payload or {})
⋮----
_started = entry.get("started_monotonic")
⋮----
def cancel_motion_job(output_dir: Path) -> dict[str, Any]
⋮----
"""Signal cancellation and wait briefly for clean shutdown."""
⋮----
payload = _read_motion_result(output) or {
⋮----
"""Reapply motion placements from a review overrides file.

    The overrides file is a JSON list of full ``MotionPlacement``
    dicts (or ``{"items": [...]}``). After reaplication, audio and
    captions stages present in the job are marked stale and,
    when ``refresh_downstream`` is true, replayed through
    ``vf_core.refresh_downstream_stages`` (no sibling imports).
    """
⋮----
items = payload.get("items") if isinstance(payload, dict) else payload
⋮----
result = apply_motion_project(
downstream_refresh: dict[str, Any] | None = None
result_job_path = Path(result.job_state_path)
⋮----
updated_job = read_json_model(result_job_path, JobState)
except Exception:  # noqa: BLE001 - stale marking is best-effort
updated_job = None
⋮----
newly_stale = [
merged_stale = list(
⋮----
downstream_refresh = refresh_downstream_stages(result_job_path)
⋮----
"""Render a motion .kdenlive to MP4 explicitly through melt."""
project = Path(kdenlive_path)
output = (
````

## File: vf-shorts/src/vf_shorts/__init__.py
````python
"""9:16 Shorts projects with face tracking and split-screen."""
⋮----
__version__ = "1.15.0"
````

## File: vf-shorts/AGENTS.md
````markdown
# vf-shorts v1.15.0 — Shorts 9:16 Kdenlive-first

Você opera o `vf-shorts` via MCP. Trabalhe sobre `job_state.json` +
`edited_transcript.json` (modo `2b`) e **não gere MP4** no fluxo normal.

## Pergunta única no início

Confirme: pasta do projeto (`job_state.json`) ou vídeo avulso, janela do
Short (`start_sec`/`end_sec`) ou gancho sugerido, layout (`full_face`,
`split_screen` ou `screen_speaker_split`) e mídia inferior/`bottom_media_path` quando aplicável.

## Fluxo obrigatório

1. `shorts_health`: confira FFmpeg/ffprobe, `melt_ok`, NVENC e OpenCV.
2. `shorts_suggest_hooks`/`shorts_locate_phrase`: peça 3–5 ganchos virais (25–55 s, frases
   completas, não sobrepostos; CTA no meio penaliza −2,5 e vídeos
   ≥180 s exigem 15 s entre hooks) com `recommended_layout` e score
   (`screen_speaker_split` quando o trecho menciona tela/código;
   `scene_map` expõe `has_face/pip_corner/screen_recording_ratio`,
   PiP de canto penaliza com `pip_corner_risk_...`).
3. `shorts_create`: crie o projeto 9:16 do Short na própria pasta-envelope (internos em `_dados/`, só `short_XX.kdenlive` na raiz; cover-fill `qtblend` sem `avfilter.crop` no `full_face`):
   - fatia `BaseTimeline` + `EditedTranscript` (tempos de fonte preservados);
   - `layout="full_face"`: apresentador em tela cheia com face tracking
     multi-estágio (CLAHE `alt2`/`default`/`profile`/`upperbody` →
     `motion_centroid` → centrado) por segmentos-fonte, deadzone + EMA,
     ≤25 keyframes `qtblend`; retornos trazem `tracking_method`,
     `speaker_cx_median` e `warnings` (`face_tracking_fallback_centered`
     quando centrado); `speaker_x_hint` força `manual_hint`;
   - `layout="split_screen"` (loop de bottom em vídeo >3x avisa; `max_loop_repeats` trava): apresentador recortado na metade superior e
     `bottom_media_path` (imagem cover-cropped ou vídeo em loop com
     `avfilter.crop` cobrindo 100% da metade inferior, sem tela preta;
     `bottom_fit_mode="blur_bg"` compõe fundo desfocado em proxy);
   - `layout="screen_speaker_split"`: cabeça/ombros do apresentador na
     metade superior (crop seguro `tight_head`, rosto inteiro) e a tela
     apresentada na inferior (mesma fonte recortada longe da facecam de
     canto, ou `bottom_media_path`); todos os layouts usam
     `compute_safe_face_crop` (100% da caixa facial dentro do crop);
   - `aligned_words.json` do `vf-cut` é fatiado para a pasta do Short e
     apontado em `JobState.cut_aligned_words_path` (reuso CTC nas legendas);
   - `scene_map.json` do job é reutilizado no tracking (sem re-rodar
     OpenCV) e cada Short ganha `SHORTS_UPLOAD.md` pronto para publicar;
   - `subtitle_ass_path` opcional embute o `.ass` 9:16 no envelope.
   - `faceless_broll` (Dark): sem V1, B-rolls cobrindo 100% a cada 3–5 s;
     `split_screen` aceita `bottom_media_paths` rotativos a cada 4–6 s.
4. Confira `kdenlive_path`, `job_state_path`, layout, janela e
   `face_points` no retorno.
5. Só gere MP4 se o usuário pedir: `shorts_render` (`preview`/`final`).

## Regras

- **Nunca** chame `shorts_render` no fluxo normal; `2b` não cria `.mp4`.
- Cada Short vive em `output_dir/<short_name>/` com base/transcript/job
  próprios fatiados — não altere o job original do vídeo longo.
- Rosto ausente mantém o último centro âncora (sem saltos); sem detecção,
  o cover fica centrado.
- Preserve `opencode.json` local; nunca altere o config global.
- Em erro, use `error_code`/`fix_hint`; não apague artefatos.
- Ao terminar, mostre o `.kdenlive` do Short, layout, janela fatiada e se
  o render foi opt-in.
````

## File: vf-audio/AGENTS.md
````markdown
# vf-audio v1.18.0 — Áudio free Kdenlive-first

Você opera o `vf-audio` via MCP. O padrão é **modo `2b`**: trabalhe sobre
`job_state.json` + `edited_transcript.json` e **não gere MP4**.

## Pergunta única no início

Confirme: pasta do projeto (`job_state.json`) ou vídeo avulso, se quer cama
musical e/ou SFX, pasta local curada (se houver) e se aceita crédito
(`allow_attribution`) em faixas CC-BY.

## Fluxo obrigatório

1. `audio_health`: confira FFmpeg/ffprobe, `melt_ok`, NVENC e provedores.
2. `audio_suggest_cues`: 1 cama musical + SFX básicos sutis (`whoosh`,
   `click`, `pop`, `hit`) só em mudanças reais na tela (B-roll →
   `whoosh`, gráfico/card/tabela → `click`, callout/bullet/quote →
   `pop`, KPI → `hit`); com manifestos visuais, zero cue em midpoint.
3. `audio_search`: busque música/SFX free em cascata e baixe só o validado.
   - `FREESOUND_API_KEY`/`JAMENDO_CLIENT_ID`/`COVERR_API_KEY` são opcionais;
   - sem chaves, usa `openverse`/`wikimedia` (keyless) e `local_audio_dir`;
   - zero síntese procedural; se nada for válido, retorne `warnings`.
   - licença: sem atribuição só `CC0`/`PDM`/`Public Domain`/`local_curated`;
     `CC-BY` exige `allow_attribution=True`; `NC`/`ND` são rejeitadas;
   - música: `allow_vocals=False` (default) rejeita faixas com voz/letra.
   - SFX/música aprovados: `source_mode="auto"` usa **só** os arquivos de `~/.vf-studio/approved/{sfx,music}` se existirem (zero HTTP); vazia ⇒ online com resgate por trim de pico (≤12 s; compilações seguem bloqueadas); `min_duration_sec=None` resolve 60 s/0 s; `shared_cache_dir` compartilha cache de buscas e downloads;
   - resultados persistem `audio_catalog.json` (`candidate_id` reutilizável no apply).
4. `audio_apply` (respeita `music_enabled`/`sfx_enabled` do perfil: `False` = só voz tratada): envie `music`/`sfx` aprovados por `local_path` ou `candidate_id`
   do catálogo (ou só `normalize_dialogue`); `MusicPlacement.asset_id` é
   opcional (deriva de `candidate_id`/stem/`music_XX`).
   - A1: ganho de diálogo para `-16 LUFS` (com teto de true peak);
     confira `true_peak_dbtp`/`effective_lufs`/`target_reached`;
     `voice_polish` (`clean`/`broadcast`) limpa a voz antes do loudnorm;
   - A2: música em loop preparada em WAV 48 kHz, normalizada e com
     ducking (`base_gain_db`/`duck_gain_db`, rampas suaves sob a fala);
     `music_tracks` alterna trilhas com crossfade e
     `ducking_mode="tight_adaptive"` faz a cama respirar nos cortes
     (sem pumping unificado (envelope ou sentenças): só sobe à base após pausa ≥ 0,90 s e nunca nos últimos 0,50 s; breaths com
     envelope suave de 1,1 s);
   - A3: SFX com schema `at_sec`/`max_duration_sec`/`category`/`gain_db`
     sutil (`-20` a `-14 dB`; aliases `start_sec`/`duration_sec` aceitos);
     `align_peak` apara o silêncio inicial e alinha o pico ao corte; reutilizar o mesmo arquivo ≥3× emite `audio_sfx_repeated_same_file`.
5. Confira `kdenlive_path`, `manifest_path`, `review_html_path`,
   `job_state_path`, `music_count`, `sfx_count` e `dialogue_gain_db` (`vf-audio replay <job_state>` recalcula SFX pelo `replay_spec`).
6. `audio_cleanup_unused` (opcional): remove downloads não usados do
   `audio_pool/` após o apply (exige `manifests/audio.json`).
7. Só gere MP4 se o usuário pedir: `audio_render` (`preview`/`final`).

## Regras

- **Nunca** chame `audio_render` no fluxo normal; `2b` não cria `.mp4`.
- `audio_apply` valida `100%` dos `local_path` antes de gravar e preserva
  `cut`/`captions`/`broll`/outros manifestos no `job_state.json`.
- `review_audio.html` lista contexto, licença e provedor; `approved=False`
  aparece na revisão mas não entra no `.kdenlive`.
- preserve créditos de faixas com atribuição no relatório final.
- Preserve `opencode.json` local; nunca altere o config global nem grave
  chaves de API em texto ou logs.
- Em erro, use `error_code`/`fix_hint`; não apague artefatos.
- Ao terminar, mostre paths gerados, contagens, ganho aplicado e licenças.
````

## File: vf-broll/src/vf_broll/__init__.py
````python
"""Free B-roll search and Ken Burns Kdenlive projects."""
⋮----
__version__ = "1.17.0"
````

## File: vf-captions/src/vf_captions/__init__.py
````python
"""vf-captions: selective Kdenlive karaoke captions."""
⋮----
__version__ = "1.17.0"
⋮----
__all__ = ["__version__", "apply_size_and_position"]
````

## File: vf-captions/src/vf_captions/pipeline.py
````python
"""Kdenlive-first caption pipeline with opt-in MP4 rendering."""
⋮----
HighlightMode = Literal["active_word", "karaoke_fill"]
⋮----
def _resolve_path(base: Path, raw: str) -> Path
⋮----
path = Path(raw).expanduser()
⋮----
raw = (
⋮----
path = _resolve_path(job_path.parent, raw)
⋮----
transcript = read_json_model(path, EditedTranscript)
⋮----
base_path = _resolve_path(
base = read_json_model(base_path, BaseTimeline)
⋮----
name = project_name
⋮----
name = name[: -len(".kdenlive")]
⋮----
base = base_timeline_from_video(video_path)
base_path = output_dir / "base_timeline.json"
⋮----
job = JobState(
job_path = output_dir / "job_state.json"
⋮----
"""Locate vf-cut's ``aligned_words.json`` near the job state."""
candidates: list[Path] = []
⋮----
seen: set[Path] = set()
⋮----
resolved = candidate.resolve()
⋮----
"""Explain suggested moments dropped or substituted by collisions.

    ``suggested`` is the unconstrained smart selection; anything not
    present in the final ``selected`` list is reported with a
    ``collision_v3`` (motion V3/V4), ``collision_v2`` (B-roll V2) or
    ``substituted`` reason, plus the overlapping replacement when one
    exists.
    """
selected_keys = {
diff: list[dict[str, Any]] = []
⋮----
key = (round(moment.start_sec, 3), round(moment.end_sec, 3))
⋮----
reason = "collision_v3"
⋮----
reason = "collision_v2"
⋮----
reason = "substituted"
entry: dict[str, Any] = {
replacement = next(
⋮----
"""Words whose timing was reused from the vf-cut alignments.

    ``reused_cut_alignments`` counts sentences; when every
    intersecting sentence was reused, all of its words count. In
    mixed alignments only embedded-CTC words are attributable.
    """
reused = int(alignment.get("reused_cut_alignments", 0) or 0)
⋮----
intersecting = [
⋮----
names: list[str] = []
⋮----
name = chunk.preset.name
⋮----
candidates = [
audio_manifest = (job.manifests or {}).get("audio")
⋮----
payload = json.loads(
⋮----
payload = {}
assets = payload.get("assets") if isinstance(payload, dict) else None
⋮----
raw = str(asset.get("path") or "")
⋮----
"""Edited-timeline mono 16 kHz audio, best-effort (or ``None``).

    Prefers ``dialogue_a1_norm.wav``; otherwise rebuilds the edited
    track by concatenating the BaseTimeline audio clip slices from
    the source video. Any failure leaves caption timing untouched.
    """
⋮----
source = _resolve_path(
⋮----
fps = base.profile.fps_num / max(1, base.profile.fps_den)
clips = [
⋮----
total_frames = max(
⋮----
cap_frames = int(needed_until_sec * fps) + 1
total_frames = min(total_frames, cap_frames)
⋮----
buffer = np.zeros(
⋮----
src_start = clip.source_in_frame / fps
src_end = src_start + clip.duration_frames / fps
⋮----
wav_path = Path(handle.name)
⋮----
offset = int(clip.timeline_in_frame / fps * 16000)
segment = np.asarray(segment, dtype=np.float64).reshape(-1)
end = min(buffer.size, offset + segment.size)
⋮----
except Exception:  # noqa: BLE001 - acoustic clamp is best-effort
⋮----
"""Windows of motion assets sitting in the bottom screen zone."""
raw = (job.manifests or {}).get("motion")
⋮----
manifest_path = _resolve_path(job_path.parent, raw)
⋮----
manifest = read_json_model(manifest_path, StageManifest)
⋮----
"""Occupied windows from the shared bus, manifest fallback."""
⋮----
occupancy = load_timeline_occupancy(job_path)
except Exception:  # noqa: BLE001 - best-effort bus read
occupancy = None
⋮----
return occupancy.intervals(tracks=tracks)  # type: ignore[arg-type]
⋮----
"""Approved asset windows of one stage manifest (best-effort)."""
raw = (job.manifests or {}).get(stage)
⋮----
_gen_started = time.perf_counter()
⋮----
output = Path(output_dir)
⋮----
job_path = _prepare_job_copy(
job = read_json_model(job_path, JobState)
⋮----
video = Path(str(video_path)).expanduser().resolve()
⋮----
effective_text_corrections: dict[str, str] = {
explicit_ranges = [
effective_mode: CaptionMode = (
selected_moments: list[SmartCaptionMoment] = []
selection_diff: list[dict[str, Any]] = []
computed_ranges = explicit_ranges
_job_profile = None
_effective_profile_name = channel_profile or str(
⋮----
_job_profile = load_channel_profile(
effective_allow_over_broll = (
effective_caption_size: CaptionSize = (
_portrait = transcript.height > transcript.width
effective_caption_position: CaptionPosition = (
rotation_sizes = [item for item in size_rotation if item]
⋮----
computed_ranges = []
⋮----
computed_ranges = select_first_seconds_range(
⋮----
blocked_windows = _occupancy_windows(
soft_windows = (
smart_kwargs: dict[str, Any] = {
selected_moments = select_smart_caption_ranges(
suggested_moments = select_smart_caption_ranges(
selection_diff = _selection_diff(
⋮----
# Contiguous chronological bands: moment i of N takes
# rotation band i * len(rotation) // N (1st third
# pequena, 2nd media, 3rd grande for the 3-size list).
selected_moments = [
computed_ranges = [
⋮----
effective_channel_profile = channel_profile or str(
⋮----
_profile = load_channel_profile(
⋮----
theme = _profile.theme
⋮----
preset = _profile.caption_preset
source_video = _resolve_path(job_path.parent, job.source_video)
range_windows = [
⋮----
find_dirs: list[Path] = []
⋮----
cut_aligned_words_path = _find_cut_aligned_words(
⋮----
reused_cut_alignments = int(
reused_cut_words_count = _reused_cut_words_count(
⋮----
alignment_applied = bool(alignment.get("applied"))
effective_tail_linger_sec = min(float(tail_linger_sec), 0.25)
chunk_warnings: list[str] = []
tail_linger_notes: list[str] = []
max_sentence_tail_expand_sec = (
brand_theme = (
chunks = build_caption_chunks(
sizes_used: list[str] = []
⋮----
chunk_size = chunk.caption_size or effective_caption_size
⋮----
clamped_chunks_count = 0
has_dialogue_wav = any(
edited_audio = None
⋮----
edited_audio = _load_edited_audio_16k(
⋮----
envelope = load_audio_envelope(job)
⋮----
collision_shifts = 0
⋮----
# Centered captions already sit outside the bottom
# band; forcing \an8 would move them to the top.
⋮----
chunk_warnings = [
range_presets = _range_presets(computed_ranges, selected_moments)
source_stem = Path(job.source_video).stem
stage_path: Path | None = None
job_stem = (
short_stem = (
⋮----
stem = _project_stem(job, project_name)
⋮----
stem = f"{short_stem}_captions"
⋮----
stem = f"{source_stem}_captions"
⋮----
stage_path = None
_use_dados = int(getattr(job, "layout_version", 1) or 1) >= 2 or (
_layout = ensure_project_layout(output) if _use_dados else None
ass_path = (
srt_path = (
⋮----
total_dialogues = dialogue_count(chunks, highlight_mode)
first_start = chunks[0].start_sec
last_end = chunks[-1].end_sec
caption_plan = CaptionPlan(
plan_path = (
⋮----
replay_spec: dict[str, Any] = {
manifest = StageManifest(
manifest_path = (
⋮----
sidecar_ass = kdenlive_path.with_name(
⋮----
except Exception as exc:  # noqa: BLE001 - reported in warnings
⋮----
"""Re-run caption generation from the stored ``replay_spec``.

    The spec lives in ``manifests/captions.json -> meta`` and keeps
    only serializable generation parameters, so downstream refresh
    (e.g. after a B-roll review) recomputes occupancy/anticollision
    against the current manifests without sibling imports.
    """
job_path = Path(job_state_path).expanduser().resolve()
⋮----
raw = (job.manifests or {}).get("captions")
spec: Any = None
⋮----
manifest = read_json_model(
⋮----
manifest = None
⋮----
spec = (manifest.meta or {}).get("replay_spec")
⋮----
spec = dict(spec)
output_dir = Path(str(spec.pop("output_dir", job_path.parent)))
⋮----
project = Path(kdenlive_path)
output = (
````

## File: vf-audio/src/vf_audio/__init__.py
````python
"""Free music/SFX search, dialogue gain and ducking for VF Studio."""
⋮----
__version__ = "1.18.0"
````

## File: vf-broll/src/vf_broll/pipeline.py
````python
"""Kdenlive-first B-roll pipeline with opt-in melt rendering."""
⋮----
def _clean_source_url(value: str) -> str
⋮----
def _resolve_path(base: Path, raw: str) -> Path
⋮----
path = Path(raw).expanduser()
⋮----
source = _resolve_path(
⋮----
base = base_timeline_from_video(video_path)
base_path = output_dir / "base_timeline.json"
⋮----
job = JobState(
job_path = output_dir / "job_state.json"
⋮----
def _unique_id(raw: str, used: set[str]) -> str
⋮----
candidate = raw
index = 2
⋮----
candidate = f"{raw}_{index}"
⋮----
def _even_dimension(value: float) -> int
⋮----
rounded = int(round(value))
⋮----
target_size = (
temporary = dest.with_name(
⋮----
fitted = ImageOps.fit(
⋮----
def _image_size(path: Path) -> tuple[int, int]
⋮----
def _save_png_atomic(image: Image.Image, dest: Path) -> Path
⋮----
rgb = ImageOps.exif_transpose(image).convert("RGB")
background = ImageOps.fit(rgb, target_size, method=Image.LANCZOS)
background = background.filter(ImageFilter.GaussianBlur(24))
background = ImageEnhance.Brightness(background).enhance(0.65)
foreground = ImageOps.contain(rgb, target_size, method=Image.LANCZOS)
canvas = background.convert("RGBA")
offset = (
⋮----
rgba = ImageOps.exif_transpose(image).convert("RGBA")
foreground = ImageOps.contain(
canvas = Image.new("RGBA", target_size, (0, 0, 0, 0))
⋮----
"""Cut one placement window, normalized to the exact canvas frame.

    The prepared ``.mkv`` already carries the cover crop (scale +
    center crop to canvas size), so envelope clips must never add a
    second ``avfilter.crop`` on top of it. The output duration is
    the exact slot duration (looped when the source window is short).
    """
⋮----
width = int(profile.width)
height = int(profile.height)
fps_value = max(
graph = (
available_sec = float(probe.duration_sec) - float(source_in_sec)
prepare_sec = float(duration_sec) + 0.12
args: list[str] = [find_ffmpeg(), "-y"]
⋮----
fps_value = max(1, int(round(profile.fps_num / max(1, profile.fps_den))))
⋮----
args: list[str] = [
⋮----
"""``probe_media`` memoized by resolved path for one apply call."""
⋮----
key = str(Path(path).resolve())
⋮----
hit = cache.get(key)
⋮----
probed = probe_media(path)
⋮----
duration_frames = max(
fade_in_frames = (
fade_out_frames = _frame_at(
meta: dict[str, object] = {
⋮----
bg_entry: AssetEntry | None = None
⋮----
prepared = _prepare_blur_bg_image(
⋮----
bg_prepared = _prepare_cover_image(
bg_entry = _background_asset_entry(
prepared = _prepare_contain_rgba(
⋮----
prepared = _prepare_cover_image(
⋮----
asset_path = prepared
kind: Literal["image", "video"] = "image"
⋮----
probe = _probe_cached(local, probe_cache, probe_lock)
⋮----
clip_seconds = placement.end_sec - placement.start_sec
source_in_sec = min(
⋮----
prepared = _prepare_custom_fg_video(
⋮----
prepared = _prepare_blur_bg_video(
⋮----
prepared = _prepare_video_clip(
prepared_probe = _probe_cached(
⋮----
kind = "video"
entry = AssetEntry(
⋮----
"""Prepare one placement in isolation (safe for worker threads).

    Returns ``(entry, bg_entry, upscaled_warning)``; the caller
    consolidates results by original index so assets, review items
    and warnings keep the exact sequential order.
    """
⋮----
warning: str | None = None
⋮----
warning = (
fit_mode = _resolve_fit_mode(
bg_path = (
⋮----
resolved = _resolve_path(job_path.parent, job.edited_transcript_path)
⋮----
merged: dict[str, dict[str, Any]] = {}
⋮----
catalog_path = base / "broll_catalog.json"
⋮----
payload = json.loads(
⋮----
"""Merge catalog credits onto a placement (catalog wins).

    With a ``candidate_id`` present, non-empty catalog fields
    (creator/license/version/source_url/provider) replace stale or
    placeholder placement values so prepared assets never carry
    ``unknown`` credits for catalogued media. Unknown ids fail
    closed unless an explicit ``local_path`` is also given.
    """
⋮----
entry = catalog.get(placement.candidate_id)
⋮----
def _pick(field: str, current: str) -> str
⋮----
value = entry.get(field)
⋮----
"""Other catalog candidates from the same query/kind (max 4)."""
⋮----
own = catalog.get(placement.candidate_id) or {}
own_query = str(own.get("query") or "")
⋮----
alternatives: list[dict[str, Any]] = []
⋮----
items = payload.get("items") if isinstance(payload, dict) else payload
⋮----
by_asset = {placement.asset_id: placement for placement in placements}
⋮----
def slot_key(pair: tuple[int, object]) -> tuple[int, int]
⋮----
raw_slot = item.get("slot_index") if isinstance(item, dict) else None
slot = (
⋮----
result: list[BrollPlacement] = []
⋮----
base_placement = by_asset.get(str(item.get("asset_id") or ""))
⋮----
update: dict[str, Any] = {}
⋮----
update["start_sec"] = float(item["start_sec"])  # type: ignore[arg-type]
⋮----
update["end_sec"] = float(item["end_sec"])  # type: ignore[arg-type]
⋮----
mode = placement.fit_mode
⋮----
mode = default_fit_mode
⋮----
probed = _probe_cached(local, probe_cache, probe_lock)
⋮----
src_ar = src_w / src_h
canvas_ar = profile.width / profile.height
⋮----
raw = placement.background_image_path or default_background
⋮----
resolved = Path(raw).expanduser()
⋮----
resolved = output / resolved
⋮----
def cleanup_unused_broll_pool(output_dir: Path) -> dict[str, Any]
⋮----
"""Delete ``broll_pool/`` downloads not referenced by the manifest.

    Fails closed when ``manifests/broll.json`` is missing. The pool
    catalog JSON is never removed.
    """
output = Path(output_dir)
manifest_path = next(
⋮----
referenced_paths: set[str] = set()
referenced_names: set[str] = set()
assets = payload.get("assets") if isinstance(payload, dict) else None
⋮----
raw = str(asset.get("path") or "")
⋮----
pool_dir = output / "broll_pool"
removed: list[str] = []
freed_bytes = 0
kept_referenced_count = 0
pool_dirs = [pool_dir, output / "_dados" / "assets" / "broll"]
⋮----
"""Guarantee strict non-overlap of approved placements in V2.

    Approved placements are processed in start order: when the next
    starts before ``prev.end + 0.10``, the previous end is trimmed if
    it keeps >= 1.8 s; otherwise the next start is pushed to
    ``prev.end + 0.10`` if it keeps >= 1.5 s, else it is dropped with
    a ``broll_overlap_dropped`` warning. Unapproved placements keep
    their windows (review-only). Output is chronological.
    """
warnings: list[str] = []
approved = sorted(
kept_approved: list[BrollPlacement] = []
⋮----
previous = kept_approved[-1]
⋮----
trimmed_end = float(placement.start_sec) - min_gap_sec
⋮----
pushed_start = float(previous.end_sec) + min_gap_sec
⋮----
# Unapproved placements keep their windows; output chronological.
normalized = [
⋮----
"""Resolve ``anchor_phrase`` placements via ``locate_phrase``."""
resolved: list[BrollPlacement] = []
⋮----
matches = locate_phrase(
explicit_ok = placement.end_sec > placement.start_sec > 0
⋮----
match = matches[0]
sentence = next(
floor = (
start = max(floor, float(match.start_sec) - 0.15)
duration = float(placement.duration_sec or 3.2)
update: dict[str, Any] = {
⋮----
"""Close micro-gaps (< 0.5 s) for continuous full coverage."""
⋮----
ordered = sorted(placements, key=lambda item: item.start_sec)
closed: list[BrollPlacement] = []
⋮----
start = float(placement.start_sec)
end = float(placement.end_sec)
⋮----
start = 0.0
⋮----
next_start = float(ordered[index + 1].start_sec)
⋮----
end = next_start
⋮----
end = float(duration_sec)
⋮----
"""Compile B-roll placements into a cumulative Kdenlive project."""
_apply_started = time.perf_counter()
⋮----
parsed = [
⋮----
candidate_local = Path(placement.local_path).expanduser()
⋮----
candidate_local = output / candidate_local
⋮----
transcript: EditedTranscript | None
⋮----
job_path = _prepare_job_copy(Path(job_state_path), output)
job = read_json_model(job_path, JobState)
transcript = _load_transcript_for_broll(
⋮----
video = Path(str(video_path)).expanduser().resolve()
⋮----
channel_profile = resolve_job_profile(job)
⋮----
parsed = _resolve_anchor_phrases(parsed, transcript)
is_full_cover = bool(
⋮----
parsed = _apply_review_overrides(parsed, Path(overrides_path))
⋮----
parsed = _close_full_cover_gaps(
⋮----
scene_map = load_scene_map(job)
⋮----
base = _load_base_timeline(job, job_path)
profile = base.profile
catalog = _load_broll_catalogs(output, job_path)
resolved: list[tuple[BrollPlacement, Path]] = []
⋮----
placement = _resolve_candidate(placement, catalog)
⋮----
raw_id = placement.candidate_id or (
sanitized = re.sub(
placement = placement.model_copy(
⋮----
_probe = BrollCandidate(
⋮----
provider=placement.provider,  # type: ignore[arg-type]
⋮----
local = Path(placement.local_path).expanduser()
⋮----
local = output / local
⋮----
fallback = (
⋮----
local = fallback
⋮----
_layout2 = int(getattr(job, "layout_version", 1) or 1) >= 2
_layout = ensure_project_layout(output) if _layout2 else None
prepared_dir = (
⋮----
assets: list[AssetEntry] = []
review_items: list[ReviewItem] = []
warnings: list[str] = list(_overlap_warnings)
_seen_sources: set[str] = set()
duplicate_sources: list[str] = []
⋮----
_dup = _key.split(":", 1)[1]
⋮----
used_ids: set[str] = set()
tasks: list[tuple[BrollPlacement, Path, str]] = [
progress = TaskProgress(output, "broll_apply", len(tasks))
⋮----
cancel_event = threading.Event()
prepared: dict[
⋮----
probe_cache: dict[str, Any] = {}
probe_lock = threading.Lock()
⋮----
errors: dict[int, BaseException] = {}
⋮----
futures = {
⋮----
task_index = futures[future]
⋮----
except BaseException as exc:  # noqa: BLE001 - re-raised below
⋮----
anchor_word = placement.anchor_word
anchor_word_sec = placement.anchor_word_sec
⋮----
picked = _pick_anchor_word(sentence)
⋮----
anchor_word = picked.word
anchor_word_sec = picked.edited_start_sec
⋮----
covered_text = placement.covered_text
⋮----
covered_text = " ".join(
alternatives = placement.alternatives or _catalog_alternatives(
⋮----
stage_path = None
manifest = StageManifest(
manifest_path = (
⋮----
except Exception as exc:  # noqa: BLE001 - reported in warnings
⋮----
review_path: Path | None = None
⋮----
review_path = build_review_html(
⋮----
"""Rebuild placements from persisted broll manifest assets."""
fps = profile.fps_num / max(1, profile.fps_den)
by_local: dict[str, str] = {}
by_source: dict[str, str] = {}
⋮----
local = str(entry.get("local_path") or "")
⋮----
source_url = str(entry.get("source_url") or "")
⋮----
asset_ids = {asset.asset_id for asset in manifest.assets}
placements: list[BrollPlacement] = []
⋮----
meta = asset.meta or {}
motion = str(meta.get("motion") or "zoom_in")
⋮----
motion = "zoom_in"
transition = str(meta.get("transition") or "auto")
⋮----
transition = "auto"
candidate_id = (
⋮----
motion=motion,  # type: ignore[arg-type]
⋮----
transition=transition,  # type: ignore[arg-type]
⋮----
"""Reapply review overrides in one step (compile+validate+dash).

    Reads the persisted ``manifests/broll.json`` items, applies the
    ``review_overrides.json`` diff (candidate/local swap, approved,
    motion, window), re-runs the apply, validates the final project
    (refreshing ``CREDITS.md``) and regenerates the dashboard.
    """
_ = theme
_ = compile_kdenlive
job_path = Path(job_state_path).expanduser().resolve()
⋮----
raw_manifest = (job.manifests or {}).get("broll")
⋮----
manifest_path = _resolve_path(job_path.parent, raw_manifest)
⋮----
manifest = read_json_model(manifest_path, StageManifest)
⋮----
placements = _placements_from_manifest(
overridden = _apply_review_overrides(
result = apply_broll_project(
downstream_refresh: dict[str, Any] | None = None
result_job_path = Path(result.job_state_path)
⋮----
updated_job = read_json_model(result_job_path, JobState)
except Exception:  # noqa: BLE001 - stale marking is best-effort
updated_job = None
⋮----
newly_stale = [
merged_stale = list(
⋮----
downstream_refresh = refresh_downstream_stages(
validation = validate_final_project(
dashboard = build_project_dashboard_html(
⋮----
"""Render a B-roll .kdenlive to MP4 explicitly through melt."""
project = Path(kdenlive_path)
output = (
````
