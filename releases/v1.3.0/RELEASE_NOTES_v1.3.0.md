# vf-studio v1.3.0 — Instalador único + TesteRapido — 2026-12-10

Release de simplificação da instalação: **um único instalador**, **um único
preparador** e **um único bundle Windows** para todos os pacotes e MCPs do
workspace. Os pacotes mantêm suas versões; o tag `v1.3.0` versiona o snapshot.

## Instalação unificada

- `instalar_vf_studio.bat`:
  - instala/valida `uv` uma única vez;
  - instala/valida FFmpeg/ffprobe uma única vez;
  - sincroniza `vf-core[asr]`, `vf-cut[align]` e `vf-captions[asr]`;
  - executa os três health checks;
  - cria e configura `TesteRapido/` automaticamente.
- `preparar_pasta_vf_studio.bat`:
  - sincroniza os pacotes;
  - registra **todos** os MCPs presentes no `mcp_registry.json` na pasta
    escolhida;
  - preserva `opencode.json` existente (com `.bak`), `vf-cut` e outros MCPs.
- `mcp_registry.json` é a fonte única de pacotes/extras/MCPs. Adicionar um MCP
  futuro não exige outro `.bat`.
- Os `.bat` por pacote (`instalar_vf_*.bat`/`preparar_pasta_vf_*.bat`) agora
  são **wrappers de compatibilidade** do fluxo unificado.

## TesteRapido

O instalador cria:

```text
TesteRapido/
├── opencode.json      # vf-cut + vf-captions (+ futuros)
├── AGENTS.md          # índice gerado
├── LEIA-ME.txt
└── MCP_GUIDES/
    ├── vf-cut-AGENTS.md
    └── vf-captions-AGENTS.md
```

Basta abrir o OpenCode em `TesteRapido/` para testar todos os MCPs.

## Release Windows único

- Um único asset Windows: `vf-studio-v1.3.0-windows.zip`, contendo
  `vf-core/`, `vf-cut-4.4.1/`, `vf-captions/`, os dois bats da raiz,
  `mcp_registry.json`, `tools/` e documentação.
- Wheels e source distributions continuam separados para instalação Python.
- Política mantida: repomix antes do release e no máximo 3 versões em
  `releases/`. O `v1.0.0` saiu do índice para abrir espaço ao `v1.3.0`.

## Pacotes

- `vf-core` 1.0.0 — inalterado nesta release.
- `vf-cut` 4.4.1 — inalterado nesta release.
- `vf-captions` 1.0.0 — inalterado nesta release.

## Validação

- `vf-core`: **46 passed** com `melt` real; `ruff` limpo.
- `vf-cut`: **613 passed** em `451.11s`; `ruff` limpo.
- `vf-captions`: **17 passed** com `melt` real; `ruff` limpo.
- Testes novos do instalador unificado cobrem registry, sync/health com
  runner controlado, registro de todos os MCPs, preservação de `vf-cut`,
  guias, `TesteRapido`, recusa de config global e contrato dos `.bat`.
- Health unificado validado em Linux; execução real dos `.bat` é Windows.

## Instalação Windows

1. Baixe `vf-studio-v1.3.0-windows.zip`.
2. Extraia.
3. Execute `instalar_vf_studio.bat` uma única vez.
4. Abra `TesteRapido/` no OpenCode e teste.
5. Para outra pasta:
   ```bat
   preparar_pasta_vf_studio.bat "C:\Edicao\MeuProjeto"
   ```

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
sha256sum -c SHA256SUMS-v1.3.0.txt
```

## Assets

- `vf-studio-v1.3.0-windows.zip`
- `vf_core-1.0.0-py3-none-any.whl`
- `vf_core-1.0.0.tar.gz`
- `vf_cut-4.4.1-py3-none-any.whl`
- `vf_cut-4.4.1.tar.gz`
- `vf_captions-1.0.0-py3-none-any.whl`
- `vf_captions-1.0.0.tar.gz`
- `SHA256SUMS-v1.3.0.txt`
- `repomix-vf-studio-v1.3.0.md`

## Limitações conhecidas

- Validação manual em Windows 11, Recut, Resolve, Premiere e Kdenlive
  continua necessária para um vídeo real.
- O primeiro uso do alinhador baixa o modelo wav2vec2 (~1,2 GB).
- O primeiro `cut_analyze` baixa o modelo Whisper escolhido.
- O render NVENC depende de driver NVIDIA/CUDA e do `melt` do Kdenlive.
- `vf-captions` não gera MP4 no fluxo normal; `captions_render` é opt-in.
