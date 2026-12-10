# vf-studio v1.1.0 — Kdenlive 26.08.2 + Ponte vf-cut → vf-core — 2026-12-10

Primeiro release do `vf-studio` com a pipeline Kdenlive nativa e a ponte
`edited_transcript.json` + `job_state.json` completas. Os pacotes mantêm suas
versões (`vf-core` 1.0.0 e `vf-cut` 4.4.1); o tag `v1.1.0` versiona o snapshot
do workspace.

## vf-core 1.0.0 (build v1.1.0)

- `MediaProbe` completo: streams, codecs, bitrates, `pix_fmt`, tamanho,
  índices de vídeo/áudio e suporte a mídia só-áudio.
- Contratos com `kdenlive_path` em `StageManifest` e `JobState`.
- Compilador `.kdenlive` nativo Kdenlive 26.08.2 / MLT 7.43.0:
  - `docversion 1.1`, `kdenlive:producer_type 17`, `projectTractor`;
  - trilhas A1/V1, clones por trilha, `AVSplit`, `qtblend`, fades e
    legendas `.ass` (`subtitlesList` + `avfilter.subtitles`);
  - keyframes em tempo de fonte e `out` inclusivo.
- Runner `melt`: localização automática, NVENC (`h264_nvenc`, presets
  `p1`/`p4`, `cq` 28/19), fallback `libx264`, timeout com kill de árvore,
  validação de duração e escrita atômica.
- Transcrição dual `2C` (`edited_transcript.json` ou fallback ASR lazy),
  `review.html`, `transcript_check.html` e CLI:
  - `vf-core health`
  - `vf-core check-transcript`
  - `vf-core render-kdenlive`
- `vf-core health` agora reporta `melt_path` e `melt_ok`.

## vf-cut 4.4.1 (build v1.1.0)

- `write_kdenlive()` compila via `vf_core.kdenlive` no schema v1.1, com
  offsets J/L, fades e ajuste de arredondamento de 1 frame na trilha A1.
- `_validate_kdenlive()` valida o schema v1.1 e detecta offsets A1 × V1.
- Ponte de exportação:
  - `cut_plan` grava `edited_transcript.json`;
  - `cut_export` grava `<stem>_edited_transcript.json` e
    `<stem>_job_state.json`;
  - `JobState` registra `edited_video`, `base_video`, `edited_transcript_path`
    e `kdenlive_path`;
  - export apenas com `recut`/`kdenlive` (sem MP4) grava `work/job_state.json`
    com `base_video=""`.
- Exports concorrentes no mesmo `output_dir` mantêm artefatos separados por
  stem.

## Compatibilidade

- `vf_cut.__version__ = "4.4.1"`.
- `vf_core.__version__ = "1.0.0"`.
- `CutPlan.version = "4.0"`.
- Exatamente 5 tools MCP no `vf-cut`.
- Nenhuma dependência nova: o runner usa os binários do Kdenlive/FFmpeg.

## Validação

- `vf-core`: **45 passed** com `melt` real; **44 passed + 1 skipped** sem
  `melt`, `ruff` limpo e `vf-core health` com `"ok": true`,
  `"melt_ok": true`.
- `vf-cut`: **614 passed** em `460.55s`, `ruff` limpo.
- Render real do `.kdenlive` v1.1 validado com `melt` (MLT 7.x), incluindo
  imagem, legenda `.ass`, duração e detecção de offsets J/L.
- NVENC não estava disponível no host de validação (Linux); o caminho
  `libx264` foi exercitado e o caminho NVENC está implementado para Windows.

## Instalação Windows

1. Baixe `vf-core-1.0.0-windows.zip` e `vf-cut-4.4.1-windows.zip`.
2. Extraia os dois no mesmo diretório pai, deixando `vf-core/` ao lado de
   `vf-cut-4.4.1/`.
3. Execute `instalar_vf_core.bat` e depois `instalar_vf_cut.bat`.
4. Prepare as pastas com `preparar_pasta_vf_core.bat` e
   `preparar_pasta_vf_cut.bat`.
5. Para renderizar um `.kdenlive`:
   ```bat
   vf-core render-kdenlive projeto.kdenlive saida.mp4 --mode final
   ```
   Use `--cpu` para forçar `libx264`.

## Python wheels

```bash
uv pip install vf_core-1.0.0-py3-none-any.whl
uv pip install vf_cut-4.4.1-py3-none-any.whl
vf-core health
vf-cut health
```

## Source distributions

```bash
tar -xzf vf_core-1.0.0.tar.gz
tar -xzf vf_cut-4.4.1.tar.gz
```

## Checksums

```bash
sha256sum -c SHA256SUMS-v1.1.0.txt
```

## Assets

- `vf-core-1.0.0-windows.zip`
- `vf-cut-4.4.1-windows.zip`
- `vf_core-1.0.0-py3-none-any.whl`
- `vf_core-1.0.0.tar.gz`
- `vf_cut-4.4.1-py3-none-any.whl`
- `vf_cut-4.4.1.tar.gz`
- `SHA256SUMS-v1.1.0.txt`
- `repomix-vf-studio-v1.1.0.md`

## Limitações conhecidas

- A validação manual em Windows 11, Recut, Resolve, Premiere e Kdenlive
  continua necessária para um vídeo real.
- O primeiro uso do alinhador baixa o modelo wav2vec2 (~1,2 GB).
- O primeiro `cut_analyze` baixa o modelo Whisper escolhido.
- O fallback ASR do `vf-core` exige o extra `asr` e o modelo Whisper.
- O render NVENC depende de driver NVIDIA/CUDA e do `melt` do Kdenlive.
