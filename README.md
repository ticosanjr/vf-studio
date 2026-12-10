# VF Studio

Workspace único das ferramentas de edição VF:

| Componente | Versão | Papel |
| --- | --- | --- |
| [`vf-core`](vf-core/README.md) | 1.0.0 | Primitivas compartilhadas de mídia, contratos de transcrição e revisão |
| [`vf-cut`](vf-cut/README.md) | 4.4.1 | Motor standalone de decupagem com MCP, planner e export NLE/Recut |
| [`vf-captions`](vf-captions/README.md) | 1.0.0 | Legendas karaoke seletivas `.ass`/`.srt` nativas do Kdenlive |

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
├── vf-core/      # biblioteca compartilhada (CLI vf-core)
├── vf-cut/       # motor de decupagem (CLI vf-cut, MCP e instaladores)
├── vf-captions/  # legendas karaoke Kdenlive-first (CLI, MCP e instaladores)
└── releases/     # uma pasta por versão, com no máximo 3 versões
```

## Instalação

Cada componente tem seu próprio instalador e pasta de trabalho.

### Windows

1. Baixe `vf-core-1.0.0-windows.zip`, `vf-cut-4.4.1-windows.zip` e
   `vf-captions-1.0.0-windows.zip` em
   [`releases/v1.2.0/`](releases/v1.2.0/).
2. Extraia os três no mesmo diretório pai, deixando `vf-core/` ao lado de
   `vf-cut-4.4.1/` e `vf-captions/`.
3. Execute `instalar_vf_core.bat`, `instalar_vf_cut.bat` e
   `instalar_vf_captions.bat`.
4. Prepare as pastas com `preparar_pasta_vf_core.bat`,
   `preparar_pasta_vf_cut.bat` e `preparar_pasta_vf_captions.bat`.

### Python wheels

```bash
uv pip install vf_core-1.0.0-py3-none-any.whl
uv pip install vf_cut-4.4.1-py3-none-any.whl
uv pip install vf_captions-1.0.0-py3-none-any.whl
vf-core health
vf-cut health
vf-captions health
```

Consulte [`vf-core/README.md`](vf-core/README.md),
[`vf-cut/README.md`](vf-cut/README.md) e
[`vf-captions/README.md`](vf-captions/README.md) para requisitos, comandos e
fluxo de edição.

## Release

O release atual é [`v1.2.0`](https://github.com/ticosanjr/vf-studio/releases/tag/v1.2.0):
**vf-studio v1.2.0 — Kdenlive-first `2b` + vf-captions 1.0.0**, com
`vf-core` 1.0.0, `vf-cut` 4.4.1 e `vf-captions` 1.0.0. Assets e checksums em
[`releases/v1.2.0/`](releases/v1.2.0/); o histórico fica nas pastas por
versão em [`releases/`](releases/).

Cada release exige um repomix novo e mantém no máximo 3 versões em
`releases/`.
