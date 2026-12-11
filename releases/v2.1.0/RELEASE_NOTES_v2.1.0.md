# vf-studio v2.1.0 — Auditoria fechada: sincronia `2b`, atribuição completa e validação final — 2026-12-11

Release de consolidação: implementa integralmente o
`PLAN-vf-studio-v2.1.md` (6 fases) sobre a v2.0.0, corrigindo na raiz os
4 bugs reais de sincronia em modo `2b` e fechando todas as pendências
da auditoria nos 7 pacotes, sem nenhum `.mp4` automático nos fluxos
normais.

## Fase 1 — `vf-core` 1.1.0 + setup resiliente

- `configure_clean_cli()` (stderr limpo: UTF-8/`errors="replace"`, sem
  `DeprecationWarning` de terceiros, inclusive o `simplefilter` do authlib).
- Atribuição completa nos contratos: `creator`/`license_version` em
  `AssetEntry`/`ReviewItem` e `source_url` validada (sem truncamento).
- `map_edited_window_to_source()` frame-accurate sobre a V1 (base do
  hotfix 2b das Fases 5), helpers `stages/` + `<stem>_final.kdenlive`.
- `validator.py`: `vf-core validate-project` verificando estrutura,
  0 filtros de usuário com `internal_added="237"`, arquivos existentes,
  `0` `.mp4`, resumo de áudio e atribuições — gera
  `final_validation_report.json` + `CREDITS.md`.
- Setup aceita pastas versionadas (`vf-cut-4.4.1`, maior versão) com
  erro fail-closed e validação pós-gravação de MCPs/guias.

## Fase 2 — `vf-cut` (versão 4.4.1 preservada)

- Health fail-closed (`aligner.ok`/`probe.ok`/`vad_ok` → `blocking_failures`).
- Paridade total de CLI: `transcript`, `plan --trim-clips/@arquivo.json`
  (UTF-8-SIG), `--require-full-read`, `--cleanup-analysis-wav`, exit code por `ok`.
- `_upsert_clip_trims` aditivo por campo (falha em excisões sobrepostas),
  `_validate_suggested_action` (zero `trim_word_mismatch` de sugestão),
  `export_blocked`/`blocking_reasons` vs `advisory_warnings`,
  sondagem garantida de `long_silent_gaps`, glossário em 5 âncoras +
  `post_glossary_candidates` e export em `stages/` + `<stem>_final.kdenlive`.

## Fase 3 — `vf-captions` 1.2.0

- Reuso de `work/aligned_words.json` do `vf-cut` (match texto+proximidade
  ≤0,5 s, sem invocar o CTC nas sentenças reaproveitadas;
  `reused_cut_alignments`).
- Smart sem frase truncada (guarda anti-conector com extensão ≤2,5 s ou
  recuo) e `smart_max_moments=0` auto-escalando 12–22% em vídeos longos.
- `range_presets` por trecho e `text_corrections` (multi-palavra mescla o span).

## Fase 4 — `vf-broll` 1.2.0 + `vf-audio` 1.2.0

- Retry/backoff em `429/5xx`/timeout nos dois provedores.
- B-roll: over-fetch `4x`, relevância query×título (`low_relevance_match`),
  queries PT→EN determinísticas, `creator`/`license_version` completos e
  warning `broll_image_upscaled` para imagem menor que o canvas.
- Áudio: anti-vocal (`allow_vocals=False` + query `instrumental`), SFX
  15–45 s recortados ao 1º burst RMS (≤2,5 s, silêncio puro rejeitado),
  loudness auditável (`true_peak_dbtp`/`effective_lufs`/`target_reached`
  + warning `dialogue_lufs_target_not_reached`) e batching do
  `dialogue_a1_norm.wav` em lotes de 16 clipes.

## Fase 5 — Hotfix `2b` em `vf-shorts` 1.1.0 e `vf-motion` 1.1.0

- Shorts: face tracking pelos segmentos-fonte reais do `BaseTimeline`
  (remapeado ao tempo editado), loop/tiling do `bottom_media_path`
  curto no split-screen (zero tela preta; <0,2 s rejeitado), ganchos sem
  conector suspenso e `min_duration` adaptativo para vídeos curtos.
- Motion: `text_behind` extraído por segmentos-fonte (sincronia exata
  através de cortes), tool `motion_capture_web_scroll` (6ª do MCP) e
  templates responsivos 16:9/9:16 sem corte horizontal.

## Fase 6 — Consolidação v2.1.0

- Receitas `/teste-completo` e `/youtube` no contrato final único
  (`<stem>_final.kdenlive` + `stages/`, `validate-project` + `CREDITS.md`,
  3 Shorts, `0` `.mp4`).
- Versões/docs/wrappers sincronizados nos 5 pacotes irmãos; instalador
  unificado `vf-studio v2.1.0`. Política mantida: repomix antes do
  release e no máximo 3 versões em `releases/` (v1.5.1, v2.0.0, v2.1.0).

## Validação

- `vf-core`: **77 passed, 1 skipped** (`frei0r.c0rners` ausente neste
  melt; XML validado); health `ok` versão 1.1.0.
- `vf-cut`: **630 passed**; health `ok` package_version 4.4.1.
- `vf-captions`: **51 passed, 1 skipped**; health `ok` versão 1.2.0
  (`aligner.ok=true`).
- `vf-broll`: **41 passed**; health `ok` versão 1.2.0.
- `vf-audio`: **37 passed**; health `ok` versão 1.2.0.
- `vf-shorts`: **20 passed**; health `ok` versão 1.1.0.
- `vf-motion`: **21 passed**; health `ok` versão 1.1.0.
- Ruff limpo nos 7 pacotes; provas reais de melt/Chrome cobertas pelas
  suítes (loop split-screen, `text_behind` 2b azul, templates 1080×1920).
- Neste ambiente (Linux sem GPU): `cuda=false` no alinhador e
  `frei0r_corners_ok=false` no melt local; a execução real dos `.bat`
  continua dependente de Windows.

## Instalação Windows

1. Baixe `vf-studio-v2.1.0-windows.zip`.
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
uv pip install vf_core-1.1.0-py3-none-any.whl
uv pip install vf_cut-4.4.1-py3-none-any.whl
uv pip install vf_captions-1.2.0-py3-none-any.whl
uv pip install vf_broll-1.2.0-py3-none-any.whl
uv pip install vf_audio-1.2.0-py3-none-any.whl
uv pip install vf_shorts-1.1.0-py3-none-any.whl
uv pip install vf_motion-1.1.0-py3-none-any.whl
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
tar -xzf vf_core-1.1.0.tar.gz
tar -xzf vf_cut-4.4.1.tar.gz
tar -xzf vf_captions-1.2.0.tar.gz
tar -xzf vf_broll-1.2.0.tar.gz
tar -xzf vf_audio-1.2.0.tar.gz
tar -xzf vf_shorts-1.1.0.tar.gz
tar -xzf vf_motion-1.1.0.tar.gz
```

## Checksums

```bash
cd releases/v2.1.0
sha256sum -c SHA256SUMS-v2.1.0.txt
```

## Assets

- `vf-studio-v2.1.0-windows.zip`
- `vf_core-1.1.0-py3-none-any.whl` / `vf_core-1.1.0.tar.gz`
- `vf_cut-4.4.1-py3-none-any.whl` / `vf_cut-4.4.1.tar.gz`
- `vf_captions-1.2.0-py3-none-any.whl` / `vf_captions-1.2.0.tar.gz`
- `vf_broll-1.2.0-py3-none-any.whl` / `vf_broll-1.2.0.tar.gz`
- `vf_audio-1.2.0-py3-none-any.whl` / `vf_audio-1.2.0.tar.gz`
- `vf_shorts-1.1.0-py3-none-any.whl` / `vf_shorts-1.1.0.tar.gz`
- `vf_motion-1.1.0-py3-none-any.whl` / `vf_motion-1.1.0.tar.gz`
- `SHA256SUMS-v2.1.0.txt`
- `repomix-vf-studio-v2.1.0.md`

## Limitações conhecidas

- Validação manual em Windows 11, Kdenlive 26.08.2 (GUI), Recut, Resolve e
  Premiere continua necessária para um vídeo real.
- O primeiro uso do alinhador CTC baixa o modelo wav2vec2 (~1,2 GB) e o
  extra `align` usa o índice `pytorch-cu128`; quando o
  `aligned_words.json` do `vf-cut` está presente, ele é reusado antes
  de qualquer inferência.
- O primeiro `cut_analyze` baixa o modelo Whisper escolhido.
- O render NVENC depende de driver NVIDIA/CUDA e do `melt` do Kdenlive.
- `vf-motion` precisa de Edge/Chrome local para templates/web_scroll e
  do extra `[matte]` (modelo rembg) para o texto atrás com matte real.
- Provedores com chave/fallback dependem de cotas e termos das APIs; sem
  internet e sem pasta local, as etapas de mídia externa são reportadas
  explicitamente sem mídia procedural inventada.
