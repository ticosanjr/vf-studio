# vf-studio v2.0.0 — Hotfixes + `vf-shorts` + `vf-motion` + Perfis de MCP — 2026-12-10

Release principal: corrige na raiz os problemas observados na v1.5.x,
adiciona os pacotes `vf-shorts` e `vf-motion`, perfis de MCP e receitas
oficiais, e finaliza o `/teste-completo` gerando 1 `.kdenlive` longo
unificado + 3 Shorts, sem nenhum `.mp4` automático.

## Hotfixes

### vf-core

- XML nativo Kdenlive 26.08.2: `internal_added="237"` removido de todos os
  filtros editáveis (permitido só em mixer/master desabilitados, transições
  e `avfilter.subtitles`); `qtblend` sem `in`/`out` com propriedades
  nativas; `volume`/`fadein`/`fadeout` alinhados (`max_gain=20dB`).
- `KdenliveCropSpec` e `KdenliveCornersSpec` (`frei0r.c0rners` 2.5D) em
  `KdenliveClipItem`, emitidos antes do `qtblend` (crop vazio suprimido).
- Envelope: deduplicação de bin assets por `(kind, path)` (loops viram 1
  item no Project Bin), `dialogue_wav_path` substituindo só a A1 mantendo
  a V1 multi-corte, propagação de `crop`/`corners` e ordenação `z_hint`
  determinística (V2 B-roll, V3 motion, V4 apresentador).
- `load_workspace_env()` (`.env` em cascata, sem vazar valores) e setup
  fail-closed garantindo `vf-cut` e todos os MCPs do perfil no
  `opencode.json` (`missing_registered_mcp`).

### vf-audio 1.1.0

- Diálogo `-16 LUFS` sem clipping: modo `normalized_wav` automático gera
  `dialogue_a1_norm.wav` (costura da A1 em sincronia de frames +
  loudnorm 2-pass) quando o ganho linear é limitado pelo true peak.
- Ducking real: música pré-atenuada no disco para `-16 + base_gain_db`
  (`-34 LUFS` default) e keyframes relativos (`0/-12 dB`), com merge de
  pausas de `0.40 s` e rampas `0.18/0.45 s`.
- Wikimedia sem 403 (User-Agent conforme + `Api-User-Agent`), provedor
  keyless Internet Archive, fallback de token curto para SFX e `.env`.

### vf-broll 1.1.0

- Cover-crop full-frame (`ImageOps.fit` 1.20× Lanczos, EXIF corrigido) em
  toda imagem; densidade pareada garantida de **1 vídeo + 1 imagem a cada
  45 s** (`density_sec=45.0`, `pair_video_and_image=True`, motions
  alternados).
- Vídeos keyless sem 403: Internet Archive (MP4 ≤ 60 MB) e NASA Images,
  Wikimedia via `imageinfo`, `.env` e fallback de query curta.

### vf-captions 1.1.1

- CTC vetorizado em NumPy (sem loop Python), pad `0.15 s`, normalização
  PT-BR de números/acentos, delimitador `|`, cache em disco e fallback
  CPU em OOM; `Wav2Vec2Processor` montado manualmente.
- `pytorch-cu128` configurado e extras `["asr", "align"]` ativos no
  registry (alinhamento real na GPU do alvo); `alignment_reason` no
  resultado/health e tails reduzidos quando alinhado
  (`max_sentence_tail_expand_sec=0.12`, linger efetivo `<= 0.14`).

## Novos pacotes

### vf-shorts 1.0.0

- Ganchos virais de 25–55 s com score transparente e layout recomendado.
- Face tracking OpenCV (Haar, 2 fps) com deadzone 9% + EMA 0.25 e
  ≤25 keyframes `qtblend` de cover.
- `full_face` e `split_screen` 9:16 em envelope próprio fatiado
  (timeline + transcript, tempos de fonte preservados), `.ass` opcional
  embutido e zero MP4 automático. 4 tools MCP + CLI + setup local.

### vf-motion 1.0.0

- 6 templates Web Animation offline (`kpi_counter`, `bar_chart`,
  `lower_third`, `news_card`, `kinetic_title`, `callout_box`) com relógio
  determinístico `__vfSetTime`, renderizados frame a frame via
  Edge/Chrome local (Playwright, sem baixar Chromium) para WebM VP9 com
  alfa real.
- Captura web com scroll, presets 2.5D `tilt_left`/`tilt_right`
  (`frei0r.c0rners`) e Texto Atrás do Apresentador (matte ≤ 8 s via
  extra `[matte]`, plugável em testes). Pipeline cumulativo V3/V4 com
  `review_motion.html`, 5 tools MCP + CLI + setup local.

## Integração v2.0.0

- 7 pacotes e 6 MCPs no `mcp_registry.json`; perfis `all` (padrão),
  `youtube`, `shorts` e `minimal` (todos com `vf-cut`) via
  `--profile` em `preparar_pasta_vf_studio.bat` e `tools/vf_studio_setup.py`
  (perfil inválido falha fechado com `unknown_profile`).
- Receitas oficiais `/decupar`, `/youtube`, `/shorts` e `/teste-completo`
  instaladas automaticamente (`MCP_GUIDES/` + `.opencode/commands/`).
- `/teste-completo` gera o `.kdenlive` longo unificado
  `<stem>_completo.kdenlive` (decupagem + B-roll 1+1/45 s + áudio
  nivelado/ducked/SFX + motion + legendas smart alinhadas) e 3 Shorts
  (`short_01` full-face, `short_02` split-screen, `short_03`), com
  resiliência explícita sem internet/browser/matte.
- `.env.example` com as chaves gratuitas opcionais; instalador unificado
  v2.0.0 com `taskkill` dos 6 MCPs. Política mantida: repomix antes do
  release e no máximo 3 versões em `releases/` (v1.5.0, v1.5.1, v2.0.0).

## Validação

- `vf-core`: **65 passed, 1 skipped** (`frei0r.c0rners` ausente neste melt;
  XML validado e subteste protegido por `melt -query filters`); ruff limpo.
- `vf-cut`: **613 passed**; ruff limpo.
- `vf-captions`: **44 passed, 1 skipped** (guarda do teste "CTC sem align"
  com o extra instalado); health `ok` com `aligner.ok=true`.
- `vf-broll`: **35 passed**; health `ok`.
- `vf-audio`: **32 passed**; health `ok`.
- `vf-shorts`: **14 passed** (hooks/tracker + E2E melt full-face/split);
  health `ok`.
- `vf-motion`: **15 passed** (templates, alfa real via Chrome, matte
  plugável, pipeline/E2E melt em 3 camadas); health `ok`.
- Provas reais: ganho `-12 dB` via `measure_loudness`, normalized wav
  `-16 LUFS` sem clipping, ducking RMS no melt, cover-crop sem barras,
  split-screen sem vazamento, gráfico transparente sobre V1 e receita
  `/teste-completo` instalada/validadida pelo `test_studio_setup.py`.
- Neste ambiente de validação (Linux sem GPU): `cuda=false` no status do
  alinhador (a GPU é resolvida onde houver) e `frei0r_corners_ok=false`
  no melt local; a execução real dos `.bat` continua dependente de Windows.

## Instalação Windows

1. Baixe `vf-studio-v2.0.0-windows.zip`.
2. Extraia.
3. Execute `instalar_vf_studio.bat` uma única vez.
4. Abra `TesteRapido/` no OpenCode e teste os 6 MCPs.
5. Para outra pasta (perfil opcional):
   ```bat
   preparar_pasta_vf_studio.bat "C:\Edicao\MeuProjeto"
   preparar_pasta_vf_studio.bat "C:\Edicao\MeuProjeto" --profile youtube
   ```
6. Teste completo em um comando: vídeo na raiz da pasta + `/teste-completo`.

## Python wheels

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

## Source distributions

```bash
tar -xzf vf_core-1.0.0.tar.gz
tar -xzf vf_cut-4.4.1.tar.gz
tar -xzf vf_captions-1.1.1.tar.gz
tar -xzf vf_broll-1.1.0.tar.gz
tar -xzf vf_audio-1.1.0.tar.gz
tar -xzf vf_shorts-1.0.0.tar.gz
tar -xzf vf_motion-1.0.0.tar.gz
```

## Checksums

```bash
cd releases/v2.0.0
sha256sum -c SHA256SUMS-v2.0.0.txt
```

## Assets

- `vf-studio-v2.0.0-windows.zip`
- `vf_core-1.0.0-py3-none-any.whl` / `vf_core-1.0.0.tar.gz`
- `vf_cut-4.4.1-py3-none-any.whl` / `vf_cut-4.4.1.tar.gz`
- `vf_captions-1.1.1-py3-none-any.whl` / `vf_captions-1.1.1.tar.gz`
- `vf_broll-1.1.0-py3-none-any.whl` / `vf_broll-1.1.0.tar.gz`
- `vf_audio-1.1.0-py3-none-any.whl` / `vf_audio-1.1.0.tar.gz`
- `vf_shorts-1.0.0-py3-none-any.whl` / `vf_shorts-1.0.0.tar.gz`
- `vf_motion-1.0.0-py3-none-any.whl` / `vf_motion-1.0.0.tar.gz`
- `SHA256SUMS-v2.0.0.txt`
- `repomix-vf-studio-v2.0.0.md`

## Limitações conhecidas

- Validação manual em Windows 11, Kdenlive 26.08.2 (GUI), Recut, Resolve e
  Premiere continua necessária para um vídeo real.
- O primeiro uso do alinhador CTC baixa o modelo wav2vec2 (~1,2 GB) e o
  extra `align` usa o índice `pytorch-cu128`.
- O primeiro `cut_analyze` baixa o modelo Whisper escolhido.
- O render NVENC depende de driver NVIDIA/CUDA e do `melt` do Kdenlive.
- `vf-motion` precisa de Edge/Chrome local para os templates e do extra
  `[matte]` (downloads de modelo rembg) para o texto atrás com matte real.
- Provedores com chave/fallback dependem de cotas e termos das APIs; sem
  internet e sem pasta local, as etapas de mídia externa são reportadas
  explicitamente sem mídia procedural inventada.
