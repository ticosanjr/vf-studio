# VF Studio

Workspace único das ferramentas de edição VF:

| Componente | Versão | Papel |
| --- | --- | --- |
| [`vf-core`](vf-core/README.md) | 1.0.0 | Primitivas compartilhadas de mídia, contratos de transcrição e revisão |
| [`vf-cut`](vf-cut/README.md) | 4.4.1 | Motor standalone de decupagem com MCP, planner e export NLE/Recut |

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
└── releases/     # uma pasta por versão, com no máximo 3 versões
```

## Instalação

Cada componente tem seu próprio instalador e pasta de trabalho.

### Windows

1. Baixe `vf-core-1.0.0-windows.zip` e `vf-cut-4.4.1-windows.zip` em
   [`releases/v1.1.0/`](releases/v1.1.0/).
2. Extraia os dois no mesmo diretório pai, deixando `vf-core/` ao lado de
   `vf-cut-4.4.1/`.
3. Execute `instalar_vf_core.bat` e depois `instalar_vf_cut.bat`.
4. Prepare as pastas de trabalho com `preparar_pasta_vf_core.bat` e
   `preparar_pasta_vf_cut.bat`.

### Python wheels

```bash
uv pip install vf_core-1.0.0-py3-none-any.whl
uv pip install vf_cut-4.4.1-py3-none-any.whl
vf-core health
vf-cut health
```

Consulte [`vf-core/README.md`](vf-core/README.md) e
[`vf-cut/README.md`](vf-cut/README.md) para requisitos, comandos e fluxo de
edição.

## Release

O release atual é [`v1.1.0`](https://github.com/ticosanjr/vf-studio/releases/tag/v1.1.0):
**vf-studio v1.1.0 — Kdenlive 26.08.2 + ponte vf-cut → vf-core**, com
`vf-core` 1.0.0 e `vf-cut` 4.4.1. Assets e checksums em
[`releases/v1.1.0/`](releases/v1.1.0/); o histórico fica nas pastas por
versão em [`releases/`](releases/).

Cada release exige um repomix novo e mantém no máximo 3 versões em
`releases/`.
