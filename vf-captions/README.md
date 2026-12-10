# vf-captions v1.0

Legendas karaoke seletivas, nativas do Kdenlive 26.08.2, para projetos
Kdenlive-first (`2b`, sem MP4 intermediário) ou vídeos avulsos (`2C`).

## Instalação

1. Instale o `vf-core` e o `vf-cut` conforme o workspace.
2. No Windows, execute `instalar_vf_captions.bat`.
3. Para preparar uma pasta de edição:
   ```bat
   preparar_pasta_vf_captions.bat "C:\Edicao\MeuProjeto"
   ```

O instalador roda `uv sync`, valida FFmpeg/ffprobe e executa
`vf-captions health`.

## CLI

```bash
vf-captions health
vf-captions presets --orientation 9:16
vf-captions generate --output-dir ./captions \
  --job-state ./work/job_state.json \
  --range 1.0:3.0 --highlight-mode active_word
vf-captions render ./captions/projeto.kdenlive ./captions/preview.mp4 --mode preview
```

`generate` **não** gera MP4. `render` é sempre opt-in e usa `melt`.

## MCP (4 tools)

- `captions_health` — FFmpeg, melt, NVENC, fontes, ASR e versões.
- `captions_presets` — 6 presets 16:9/9:16.
- `captions_generate` — gera `.ass`/`.srt`, manifesto e `.kdenlive`.
- `captions_render` — render opt-in via `melt`.

## Presets

- 16:9: `yt_clean`, `yt_bold_karaoke`, `yt_minimal_box`.
- 9:16: `short_opus_yellow`, `short_opus_green`, `short_clean_white`.
- `auto`: vertical → `short_opus_yellow`; horizontal → `yt_bold_karaoke`.

## Desenvolvimento

```bash
uv sync --group dev
uv run ruff check src tests
uv run pytest -q
```
