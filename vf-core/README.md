# vf-core v1.2.0

Biblioteca compartilhada de primitivas de mídia, contratos de transcrição e
revisão para as ferramentas VF.

## Instalação e preparação

O fluxo oficial é o instalador unificado da raiz
(`instalar_vf_studio.bat`), que sincroniza `vf-core[asr]`, `vf-cut[align]` e
`vf-captions[asr]`, valida os três e cria `TesteRapido/` com todos os MCPs.
Os bats deste pacote são wrappers de compatibilidade.

O `vf-core` é instalado e preparado separadamente do `vf-cut`.

1. **Instalar o core (uma única vez):**
   dê duplo clique em `instalar_vf_core.bat`.
   O script instala/valida `uv`, roda `uv sync --extra asr`, verifica
   FFmpeg/ffprobe e executa `vf-core health`.

2. **Preparar uma pasta de trabalho:**
   ```bat
   preparar_pasta_vf_core.bat "C:\Edicao\MeuProjetoCore"
   ```
   A pasta recebe `work/`, `output/`, `vf_core.json` e
   `VF_CORE_GUIDE.md`. O script não registra MCP e não altera
   `~/.config/opencode/`.

## Escopo

- Contratos Pydantic universais (`EditedTranscript`, `StageManifest`, `JobState`)
- FFmpeg/ffprobe seguros, NVENC, fontes isoladas, loudness e leitura WAV
- Transcrição dual `2C`, `review.html` e verificador visual de sincronia
- CLI `vf-core`

## Comandos

```bash
vf-core health
vf-core check-transcript video.mp4 --transcript edited_transcript.json
```

## Desenvolvimento

```bash
uv sync --group dev
uv run ruff check src tests
uv run pytest -q
```
