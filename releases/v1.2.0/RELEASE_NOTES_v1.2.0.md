# vf-studio v1.2.0 — Kdenlive-first `2b` + vf-captions 1.0.0 — 2026-12-10

Release do fluxo **Kdenlive-first sem MP4 intermediário** (`2b`) e do novo
pacote irmão **vf-captions 1.0.0** para legendas karaoke seletivas nativas do
Kdenlive 26.08.2. Os pacotes mantêm suas versões; o tag `v1.2.0` versiona o
snapshot do workspace.

## vf-core 1.0.0 (build v1.2.0)

- `AVSplit` do Kdenlive agora é **0-based** (`0..` áudio, `A..` vídeo); as
  transições continuam 1-based.
- `JobState` ganhou `base_timeline_path`.
- Novo `envelope.py`:
  - `BaseTimeline`, `base_timeline_from_video`;
  - `upsert_stage_manifest` preservando estágios/manifestos;
  - `compile_envelope_kdenlive` cumulativo para `captions`, `broll`,
    `motion` e `audio`, com `approved=False`, `manifest_missing`,
    `z_hint`/alocação de trilhas e keyframes/fades.
- Mantém `kdenlive.py` (v1.1/MLT 7.43.0), `melt.py` (NVENC/CPU), `2C`,
  `review.html`, `transcript_check.html` e CLI.
- Remoção de testes duplicados obsoletos.

## vf-cut 4.4.1 (build v1.2.0)

- `nle.build_kdenlive_spec()` e `nle.build_base_timeline()` sem duplicação;
  `write_kdenlive()` delega ao compilador.
- Ponte `2b`:
  - export só `kdenlive`/`recut` grava `base_timeline.json`,
    `edited_transcript.json` e `job_state.json` sem gerar MP4;
  - `job_state` registra `base_timeline_path`, `base_video`, `edited_video`
    e `kdenlive_path`;
  - exports concorrentes mantêm stems separados;
  - `base_timeline.json` recompila o envelope e renderiza no `melt`.
- Teste `2b` E2E com múltiplos cortes e render real.

## vf-captions 1.0.0

- 6 presets 16:9/9:16, `auto`, validação de cores ASS e status de fontes.
- Ranges seletivos com override de preset, fallback de sentença sem words,
  duração mínima e chunks monotônicos.
- `.ass` nativo Kdenlive 26.08.2 (`[Kdenlive Extradata]`), modos
  `active_word` e `karaoke_fill`, `.srt`, escrita atômica e validação.
- Pipeline Kdenlive-first:
  - modo `2b` via `job_state`/`base_timeline`, **zero MP4** por padrão;
  - modo `.mp4` avulso (`2C`) com transcrição dual;
  - manifest `captions`, `captions_plan.json` e `.kdenlive` cumulativo.
- Render opt-in `captions_render` via `melt`.
- MCP com 4 tools: `captions_health`, `captions_presets`,
  `captions_generate`, `captions_render`.
- CLI `vf-captions`, `instalar_vf_captions.bat`,
  `preparar_pasta_vf_captions.bat` e `AGENTS.md` enxuto.

## Compatibilidade

- `vf_cut.__version__ = "4.4.1"`.
- `vf_core.__version__ = "1.0.0"`.
- `vf_captions.__version__ = "1.0.0"`.
- `CutPlan.version = "4.0"`.
- Exatamente 5 tools MCP no `vf-cut` e 4 no `vf-captions`.
- Nenhuma síntese procedural de áudio/SFX/música.

## Validação

- `vf-core`: **40 passed** com `melt` real; `ruff` limpo.
- `vf-cut`: **613 passed** em `457.31s`; `ruff` limpo.
- `vf-captions`: **17 passed** com `melt` real; `ruff` limpo.
- `vf-captions health`: `"ok": true`, `"melt_ok": true`.
- Render real dos envelopes `2b` e 9:16 validado no `melt`, com pixel-diff
  seletivo e troca de destaque karaoke.
- NVENC indisponível no host Linux de validação; caminho CPU exercitado e
  caminho NVENC implementado.

## Instalação Windows

1. Baixe `vf-core-1.0.0-windows.zip`,
   `vf-cut-4.4.1-windows.zip` e `vf-captions-1.0.0-windows.zip`.
2. Extraia os três no mesmo diretório pai, mantendo `vf-core/` ao lado de
   `vf-cut-4.4.1/` e `vf-captions/`.
3. Execute `instalar_vf_core.bat`, depois `instalar_vf_cut.bat` e
   `instalar_vf_captions.bat`.
4. Prepare as pastas com `preparar_pasta_vf_core.bat`,
   `preparar_pasta_vf_cut.bat` e `preparar_pasta_vf_captions.bat`.

## Python wheels

```bash
uv pip install vf_core-1.0.0-py3-none-any.whl
uv pip install vf_cut-4.4.1-py3-none-any.whl
uv pip install vf_captions-1.0.0-py3-none-any.whl
vf-core health
vf-cut health
vf-captions health
```

## Source distributions

```bash
tar -xzf vf_core-1.0.0.tar.gz
tar -xzf vf_cut-4.4.1.tar.gz
tar -xzf vf_captions-1.0.0.tar.gz
```

## Checksums

```bash
sha256sum -c SHA256SUMS-v1.2.0.txt
```

## Assets

- `vf-core-1.0.0-windows.zip`
- `vf-cut-4.4.1-windows.zip`
- `vf-captions-1.0.0-windows.zip`
- `vf_core-1.0.0-py3-none-any.whl`
- `vf_core-1.0.0.tar.gz`
- `vf_cut-4.4.1-py3-none-any.whl`
- `vf_cut-4.4.1.tar.gz`
- `vf_captions-1.0.0-py3-none-any.whl`
- `vf_captions-1.0.0.tar.gz`
- `SHA256SUMS-v1.2.0.txt`
- `repomix-vf-studio-v1.2.0.md`

## Limitações conhecidas

- Validação manual em Windows 11, Recut, Resolve, Premiere e Kdenlive
  continua necessária para um vídeo real.
- O primeiro uso do alinhador baixa o modelo wav2vec2 (~1,2 GB).
- O primeiro `cut_analyze` baixa o modelo Whisper escolhido.
- O fallback ASR do `vf-core` exige o extra `asr`.
- O render NVENC depende de driver NVIDIA/CUDA e do `melt` do Kdenlive.
- `vf-captions` não gera MP4 no fluxo normal; `captions_render` é opt-in.
