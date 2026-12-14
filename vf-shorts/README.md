# vf-shorts v1.15.0

Projetos `.kdenlive` verticais 9:16 (Shorts) a partir do envelope do vídeo
longo, em modo Kdenlive-first (`2b`, sem MP4 intermediário).

## Instalação

O fluxo oficial é o instalador unificado da raiz
(`instalar_vf_studio.bat`), que instala `vf-core`, `vf-cut`, `vf-captions`,
`vf-broll`, `vf-audio` e `vf-shorts`, valida os pacotes e registra os MCPs.

1. No Windows, execute `instalar_vf_studio.bat` na raiz do bundle.
2. Para preparar outra pasta de edição:
   ```bat
   preparar_pasta_vf_studio.bat "C:\Edicao\MeuProjeto"
   ```

## CLI

```bash
vf-shorts health
vf-shorts suggest-hooks --job-state ./work/job_state.json --max-hooks 5
vf-shorts create --output-dir ./shorts \
  --job-state ./work/job_state.json \
  --start 12 --end 52 --layout full_face --short-name short_01
vf-shorts create --output-dir ./shorts \
  --job-state ./work/job_state.json \
  --start 70 --end 110 --layout split_screen \
  --bottom-media ./broll/clipe.mp4 --subtitle ./shorts/short_02.ass \
  --short-name short_02
vf-shorts render ./shorts/short_01/short_01.kdenlive ./short_01.mp4 --mode preview
```

`create` **não** gera MP4. `render` é sempre opt-in e usa `melt`.

## MCP (4 tools)

- `shorts_health` — FFmpeg, melt, NVENC, OpenCV e versões.
- `shorts_suggest_hooks` — ganchos virais com layout recomendado
  (`screen_speaker_split` quando o trecho menciona tela/código);
  trechos com CTA ("deixa o like", "seja membro"…) penalizam −2,5 e
  vídeos ≥180 s mantêm ≥15 s entre hooks selecionados.
- `shorts_create` — fatia timeline/transcript e compila o Short 9:16
  (cover-fill qtblend por segmento sem duplo-crop, envelope de áudio fatiado
  do job pai e internos em `_dados/`, só o `.kdenlive` na raiz)
  (avisa/trava loop excessivo de bottom em vídeo e recomenda
  `caption_size`/`caption_position` por layout).
- `shorts_render` — render opt-in via `melt`.

## Modos

- `full_face`: apresentador em tela cheia 9:16 seguindo o rosto rastreado
  (Haar OpenCV, deadzone + EMA, ≤25 keyframes `qtblend`).
- `split_screen`: apresentador recortado na metade superior; metade
  inferior com `bottom_media_path` (imagem cover-cropped ou vídeo) ou
  segunda instância do vídeo original.
- `screen_speaker_split`: cabeça/ombros do apresentador na metade
  superior (`tight_head`, rosto inteiro via `compute_safe_face_crop`) e
  a tela apresentada na inferior — mesma fonte recortada longe da
  facecam de canto (`in_corner`) ou `bottom_media_path` explícito.
- Rosto nunca cortado na borda: `compute_safe_face_crop` garante 100%
  da caixa facial (`bw`/`bh` do tracker) dentro do crop em todos os
  layouts; `aligned_words.json` do `vf-cut` é propagado ao Short para
  reuso CTC nas legendas.
- Cada Short grava `<nome>_base_timeline.json`,
  `<nome>_edited_transcript.json`, `<nome>_job_state.json` e
  `<nome>.kdenlive` em `output_dir/<nome>/`.

## Desenvolvimento

```bash
uv sync --group dev
uv run ruff check src tests
uv run pytest -q
```
