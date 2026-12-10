# vf-studio v1.0.0 — vf-cut 4.4.1 + vf-core 1.0.0 — 2026-12-10

Release inicial do **vf-studio**, criado a partir do snapshot
[`vf-cut@f02a7e0`](https://github.com/ticosanjr/vf-cut/commit/f02a7e0)
(vf-cut 4.4.1 + vf-core 1.0.0). O histórico, as tags e os releases antigos
do `vf-cut` não foram transportados; veja
[MIGRATION.md](../MIGRATION.md).

---

Release **Core e Cut Separados + Ponte de Transcrição Editada**.
Adiciona instaladores independentes para o `vf-core`, mantém o `vf-cut`
isolado, e publica os dois pacotes com seus próprios assets.

## Instaladores separados

### vf-core

- `instalar_vf_core.bat`
  - instala/valida `uv`;
  - executa `uv sync --extra asr`;
  - verifica FFmpeg/ffprobe;
  - roda `vf-core health`.
- `preparar_pasta_vf_core.bat`
  - cria `work/`, `output/`, `vf_core.json` e `VF_CORE_GUIDE.md`;
  - valida o workspace com `vf-core health --work-dir .../work`;
  - **não** registra MCP e **não** altera `~/.config/opencode/`.

### vf-cut

- `instalar_vf_cut.bat` continua instalando o motor de decupagem com
  `uv sync --extra align`, FFmpeg e MCP local.
- `preparar_pasta_vf_cut.bat` continua preparando a pasta de edição e o
  `opencode.json` local.

Os dois fluxos são independentes: core e cut não compartilham instalador,
pasta de trabalho nem configuração global.

## vf-core v1.0.0

- Contratos Pydantic: `EditedTranscript`, `EditedSentence`, `EditedWord`,
  `AssetEntry`, `StageManifest`, `JobState` e `ReviewItem`.
- FFmpeg/ffprobe seguros com timeout, kill de árvore e `CoreMediaError`.
- `probe_media`, NVENC, fontes isoladas, loudness 2-pass e leitura WAV
  16/24/32-bit.
- Transcrição dual `2C`:
  - lê `edited_transcript.json`;
  - fallback ASR lazy via `vf-core[asr]`;
  - falhas explícitas para schema inválido, áudio ausente e dependência ASR.
- `review.html` estático para curadoria de assets.
- `transcript_check.html` com player clicável para conferir sincronia.
- CLI:
  - `vf-core health`
  - `vf-core check-transcript <video> [--transcript] [--out] [--fallback-asr]`

## Ponte vf-cut → vf-core

- `cut_plan` grava `edited_transcript.json` atomicamente.
- `_plan_impl` expõe `edited_transcript_path`.
- `cut_export` grava:
  - `<mp4_stem>_edited_transcript.json`;
  - `<mp4_stem>_job_state.json`;
  - `work/job_state.json`.
- Mapeamento usa `audio_source_*` e `audio_timeline_*` em 48 kHz, com
  monotonicidade e limite em `edited_duration_sec`.
- Clipes divididos por `excise_ranges` geram sentenças separadas apenas com
  palavras sobreviventes.
- Exports concorrentes no mesmo `output_dir` mantêm artefatos separados por
  stem.

## Compatibilidade

- `vf_cut.__version__ = "4.4.1"`.
- `vf_core.__version__ = "1.0.0"`.
- `CutPlan.version = "4.0"`.
- `ALIGNER_CACHE_VERSION = "4.2"`.
- Exatamente 5 tools MCP no `vf-cut`.
- Nenhuma dependência nova além do `vf-core` local e do extra `asr` do core.

## Validação

- `vf-core`: **17 passed**, `ruff` limpo, `vf-core health` com `ok: true`.
- `vf-cut`: **607 passed** em `474.01s`, `ruff` limpo.
- `vf-cut health`: `ok: true`, `package_version: "4.4.1"`,
  `aligner.probe.ok: true`.
- Windows dry-run do `vf-cut` com `--extra align`: exit `0`.

## Checklist rápido no Windows

> Extraia os dois zips no **mesmo diretório pai**. O `vf-cut` usa a dependência
> local `../vf-core`, então a pasta `vf-core/` precisa ficar ao lado de
> `vf-cut-4.4.1/`.

### Core

1. Extraia `vf-core-1.0.0-windows.zip`.
2. Rode `instalar_vf_core.bat`.
3. Rode `preparar_pasta_vf_core.bat "C:\Edicao\ProjetoCore"`.
4. Confirme `vf_core.json`, `VF_CORE_GUIDE.md`, `work/` e `output/`.

### Cut

1. Extraia `vf-cut-4.4.1-windows.zip`.
2. Rode `instalar_vf_cut.bat`.
3. Rode `preparar_pasta_vf_cut.bat "C:\Edicao\ProjetoCut"`.
4. Rode `cut_export` e confira os arquivos `*_edited_transcript.json` e
   `*_job_state.json` no diretório de exportação.

## Assets

- `vf-cut-4.4.1-windows.zip`
- `vf_cut-4.4.1-py3-none-any.whl`
- `vf_cut-4.4.1.tar.gz`
- `vf-core-1.0.0-windows.zip`
- `vf_core-1.0.0-py3-none-any.whl`
- `vf_core-1.0.0.tar.gz`
- `SHA256SUMS-v4.4.1.txt`
- `repomix-vf-cut-v4.4.1.md`
- `repomix-vf-studio-v1.0.0.md`

## Limitações conhecidas

- A validação manual em Windows 11, Recut, Resolve, Premiere e Kdenlive
  continua necessária para um vídeo real.
- O primeiro uso do alinhador baixa o modelo wav2vec2 (~1,2 GB).
- O primeiro `cut_analyze` baixa o modelo Whisper escolhido.
- O fallback ASR do `vf-core` exige o extra `asr` e o modelo Whisper.
- Ao atualizar, rode os instaladores novamente para atualizar dependências e
  comandos locais.
