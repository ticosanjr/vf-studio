# VF Studio

Workspace único das ferramentas de edição VF:

| Componente | Versão | Papel |
| --- | --- | --- |
| [`vf-core`](vf-core/README.md) | 1.0.0 | Primitivas compartilhadas de mídia, contratos de transcrição e revisão |
| [`vf-cut`](vf-cut/README.md) | 4.4.1 | Motor standalone de decupagem com MCP, planner e export NLE/Recut |
| [`vf-captions`](vf-captions/README.md) | 1.1.1 | Legendas karaoke seletivas `.ass`/`.srt` nativas do Kdenlive |
| [`vf-broll`](vf-broll/README.md) | 1.1.0 | B-roll free com fallback keyless, Ken Burns e compilação Kdenlive-first |
| [`vf-audio`](vf-audio/README.md) | 1.1.0 | Música/SFX free, ganho `-16 LUFS`, ducking e compilação Kdenlive-first |
| [`vf-shorts`](vf-shorts/README.md) | 1.0.0 | Shorts 9:16 com face tracking, full-face e split-screen |
| [`vf-motion`](vf-motion/README.md) | 1.0.0 | Web Animation com alfa real, 2.5D e texto atrás do apresentador |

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
├── vf-audio/                       # música/SFX free + ducking Kdenlive-first
├── vf-shorts/                      # Shorts 9:16 (face tracking + split)
├── vf-motion/                      # Web Animation alfa + 2.5D + texto atrás
├── recipes/                        # /teste-completo, /decupar, /youtube, /shorts
├── .env.example                    # modelo de chaves gratuitas opcionais
└── releases/                       # uma pasta por versão, no máximo 3
```

## Novidades v2.0.0

- Hotfixes da v1.5.x: XML nativo Kdenlive 26.08.2 sem `internal_added` em
  filtros editáveis, registro fail-closed de todos os MCPs (incl. `vf-cut`),
  `dialogue_wav` normalizado na A1 do `vf-audio` 1.1.0 (ducking real 0.40 s,
  Archive keyless + UA Wikimedia), cover-crop e densidade
  `1 vídeo + 1 imagem / 45 s` no `vf-broll` 1.1.0 (Archive/NASA keyless) e
  CTC vetorizado GPU no `vf-captions` 1.1.1 (`extras: asr+align` ativos).
- `vf-shorts` 1.0.0: ganchos virais, face tracking OpenCV suavizado,
  projetos `full_face` e `split_screen` 9:16 em envelope próprio.
- `vf-motion` 1.0.0: 6 templates Web Animation com alfa real (VP9
  `yuva420p` via Edge/Chrome local), captura web, 2.5D `frei0r.c0rners`
  e Texto Atrás do Apresentador com matte ≤8 s.
- Perfis de MCP (`all`, `youtube`, `shorts`, `minimal`) no instalador e
  receitas oficiais `/decupar`, `/youtube`, `/shorts`, `/teste-completo`.
- `/teste-completo` gera 1 `.kdenlive` longo unificado
  (`<stem>_completo.kdenlive`) + 3 projetos de Shorts distintos.

## Novidades v1.5.0

- `vf-audio` 1.0.0: busca free em cascata (`Freesound`/`Jamendo` opcionais →
  `Openverse`/`Wikimedia` keyless → pasta local curada), ganho de diálogo
  `-16 LUFS` na A1, música com ducking na A2, SFX na A3, `review_audio.html`,
  5 tools MCP e compilação cumulativa sem MP4 automático.
- `vf-core`: ganho de trilha/clipe (`gain_db`), `StageManifest.meta` e
  roteamento determinístico `A1` (diálogo), `A2` (música) e `A3` (SFX).
- Receita ativável `/teste-completo`: exercita `vf-cut`, `vf-captions`,
  `vf-broll` e `vf-audio` sobre o vídeo da pasta raiz em um único comando,
  instalada automaticamente em toda pasta preparada.
- Instalador unificado v1.5.0 com os 5 pacotes e 4 MCPs.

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

1. Baixe o bundle único `vf-studio-v2.0.0-windows.zip` em
   [`releases/v2.0.0/`](releases/v2.0.0/) e extraia.
2. Execute **`instalar_vf_studio.bat`** uma única vez.
   Ele instala `vf-core[asr]`, `vf-cut[align]`, `vf-captions[asr,align]`,
   `vf-broll`, `vf-audio`, `vf-shorts` e `vf-motion[matte]`, valida
   FFmpeg/ffprobe e registra os 6 MCPs.
3. O instalador cria `TesteRapido/` já com `opencode.json`, guias, as
   receitas oficiais e todos os MCPs para teste imediato.
4. Para outra pasta, execute:
   ```bat
   preparar_pasta_vf_studio.bat "C:\Caminho\Da\Sua\Pasta"
   preparar_pasta_vf_studio.bat "C:\Caminho\Da\Sua\Pasta" --profile youtube
   ```
   Perfis: `all` (padrão, 6 MCPs), `youtube` (sem shorts), `shorts`
   (sem motion) e `minimal` (`vf-cut` + `vf-captions`). Todos incluem
   `vf-cut`; perfil inválido falha fechado.

### Teste completo (`/teste-completo`)

Coloque um vídeo (`.mp4`/`.mkv`/`.mov`) na raiz da pasta preparada, abra o
OpenCode nela e digite `/teste-completo` (ou peça *"faça um teste completo
usando o vídeo na pasta raiz"*). A receita encadeia `vf-cut` →
`vf-captions` (smart alinhado) → `vf-broll` (1+1 a cada 45 s) →
`vf-audio` → `vf-motion` → `vf-shorts` em modo `2b`, sem MP4 automático,
e entrega o `.kdenlive` longo unificado (`<stem>_completo.kdenlive`) mais
3 Shorts (`short_01`–`short_03`) em `teste_completo_out/`. O setup grava
as receitas em `MCP_GUIDES/` e `.opencode/commands/`. Chaves opcionais de
API ficam no modelo `.env.example` (nunca commite valores reais).

### Python wheels

```bash
uv pip install vf_core-1.0.0-py3-none-any.whl
uv pip install vf_cut-4.4.1-py3-none-any.whl
uv pip install vf_captions-1.1.1-py3-none-any.whl
uv pip install vf_broll-1.1.0-py3-none-any.whl
uv pip install vf_audio-1.1.0-py3-none-any.whl
uv pip install vf_shorts-1.0.0-py3-none-any.whl
uv pip install vf_motion-1.0.0-py3-none-any.whl
vf-core health
vf-cut health
vf-captions health
vf-broll health
vf-audio health
vf-shorts health
vf-motion health
```

Consulte [`vf-core/README.md`](vf-core/README.md),
[`vf-cut/README.md`](vf-cut/README.md),
[`vf-captions/README.md`](vf-captions/README.md),
[`vf-broll/README.md`](vf-broll/README.md),
[`vf-audio/README.md`](vf-audio/README.md),
[`vf-shorts/README.md`](vf-shorts/README.md) e
[`vf-motion/README.md`](vf-motion/README.md) para requisitos, comandos e
fluxo de edição.

## Release

O release atual é [`v2.0.0`](https://github.com/ticosanjr/vf-studio/releases/tag/v2.0.0):
**vf-studio v2.0.0 — hotfixes v1.5.x + `vf-shorts` + `vf-motion` + perfis**,
com `vf-core` 1.0.0, `vf-cut` 4.4.1, `vf-captions` 1.1.1, `vf-broll` 1.1.0,
`vf-audio` 1.1.0, `vf-shorts` 1.0.0 e `vf-motion` 1.0.0. Assets e checksums
em [`releases/v2.0.0/`](releases/v2.0.0/); o histórico fica nas pastas por
versão em [`releases/`](releases/). O `v1.5.1` foi um snapshot do código
`v1.5.0` com o plano v2.0.

Cada release exige um repomix novo e mantém no máximo 3 versões em
`releases/`.
