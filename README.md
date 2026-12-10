# VF Studio

Workspace único das ferramentas de edição VF:

| Componente | Versão | Papel |
| --- | --- | --- |
| [`vf-core`](vf-core/README.md) | 1.0.0 | Primitivas compartilhadas de mídia, contratos de transcrição e revisão |
| [`vf-cut`](vf-cut/README.md) | 4.4.1 | Motor standalone de decupagem com MCP, planner e export NLE/Recut |
| [`vf-captions`](vf-captions/README.md) | 1.1.0 | Legendas karaoke seletivas `.ass`/`.srt` nativas do Kdenlive |
| [`vf-broll`](vf-broll/README.md) | 1.0.0 | B-roll free com fallback keyless, Ken Burns e compilação Kdenlive-first |

## Origem

Este repositório é um snapshot de
[`ticosanjr/vf-cut`](https://github.com/ticosanjr/vf-cut) no commit
[`f02a7e0`](https://github.com/ticosanjr/vf-cut/commit/f02a7e0)
(`docs: clarify v4.4.1 core extraction layout`), que corresponde a
**vf-cut 4.4.1 + vf-core 1.0.0**.

O histórico Git anterior, as tags e os releases antigos do `vf-cut` **não**
foram transportados. Veja [MIGRATION.md](MIGRATION.md).

## Estrutura

```text
vf-studio/
├── instalar_vf_studio.bat          # instalador único
├── preparar_pasta_vf_studio.bat    # preparador único
├── mcp_registry.json               # pacotes + MCPs disponíveis
├── tools/vf_studio_setup.py        # motor compartilhado
├── TesteRapido/                    # criado pelo instalador
├── vf-core/                        # biblioteca compartilhada
├── vf-cut/                         # motor de decupagem
├── vf-captions/                    # legendas karaoke Kdenlive-first
├── vf-broll/                       # B-roll free + Ken Burns Kdenlive-first
└── releases/                       # uma pasta por versão, no máximo 3
```

## Novidades v1.4.0

- `vf-captions` 1.1.0: correção da última palavra/flicker, alinhador CTC
  opcional, 5 estilos elegantes auto-adaptáveis e modos `full`, `first_30s`,
  `smart` e `ranges`.
- `vf-broll` 1.0.0: busca free em cascata (`Pexels`/`Pixabay` opcionais →
  `Openverse`/`Wikimedia` keyless → pasta local), Ken Burns `qtblend`,
  `review.html`, 5 tools MCP e compilação cumulativa em V2/V3.
- `vf-core`: `kdenlive:id` em todos os `<entry>` e `asset_duration_frames`
  para B-roll com `source_in_frame > 0`.
- Instalador unificado v1.4.0 com os 4 pacotes e 3 MCPs.

## Instalação

O fluxo oficial é único para todo o workspace. Os `.bat` dentro dos pacotes
são apenas wrappers de compatibilidade.

### Windows

1. Baixe o bundle único `vf-studio-v1.4.0-windows.zip` em
   [`releases/v1.4.0/`](releases/v1.4.0/) e extraia.
2. Execute **`instalar_vf_studio.bat`** uma única vez.
   Ele instala `vf-core[asr]`, `vf-cut[align]`, `vf-captions[asr]` e
   `vf-broll`, valida FFmpeg/ffprobe e registra os 3 MCPs.
3. O instalador cria `TesteRapido/` já com `opencode.json`, guias e todos os
   MCPs para teste imediato.
4. Para outra pasta, execute:
   ```bat
   preparar_pasta_vf_studio.bat "C:\Caminho\Da\Sua\Pasta"
   ```
   Ele registra **todos** os MCPs do `mcp_registry.json` naquela pasta.

### Python wheels

```bash
uv pip install vf_core-1.0.0-py3-none-any.whl
uv pip install vf_cut-4.4.1-py3-none-any.whl
uv pip install vf_captions-1.1.0-py3-none-any.whl
uv pip install vf_broll-1.0.0-py3-none-any.whl
vf-core health
vf-cut health
vf-captions health
vf-broll health
```

Consulte [`vf-core/README.md`](vf-core/README.md),
[`vf-cut/README.md`](vf-cut/README.md),
[`vf-captions/README.md`](vf-captions/README.md) e
[`vf-broll/README.md`](vf-broll/README.md) para requisitos, comandos e
fluxo de edição.

## Release

O release atual é [`v1.4.0`](https://github.com/ticosanjr/vf-studio/releases/tag/v1.4.0):
**vf-studio v1.4.0 — vf-captions 1.1.0 + vf-broll 1.0.0**, com `vf-core`
1.0.0, `vf-cut` 4.4.1, `vf-captions` 1.1.0 e `vf-broll` 1.0.0. Assets e
checksums em [`releases/v1.4.0/`](releases/v1.4.0/); o histórico fica nas
pastas por versão em [`releases/`](releases/).

Cada release exige um repomix novo e mantém no máximo 3 versões em
`releases/`.
