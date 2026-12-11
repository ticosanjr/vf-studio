# Teste completo de todos os MCPs — `/teste-completo`

Receita canônica ativável no OpenCode: digite `/teste-completo` ou peça
*"faça um teste completo usando o vídeo na pasta raiz"*.

Objetivo: exercitar **todos os 6 MCPs instalados** (`vf-cut`,
`vf-captions`, `vf-broll`, `vf-audio`, `vf-motion`, `vf-shorts`) sobre um
único vídeo, gerando **1 `.kdenlive` longo final unificado**
(`<stem>_final.kdenlive`, com decupagem + >= 1 vídeo e 1 imagem de
B-roll a cada 45 s + áudio nivelado/ducked/SFX + motion + legendas smart
alinhadas; etapas intermediárias em `stages/`) **e 3 projetos
`.kdenlive` de 3 Shorts diferentes** (`short_01`, `short_02`,
`short_03`), sem nenhum `.mp4` automático.
Ao adicionar um MCP futuro ao `mcp_registry.json`, some a etapa dele aqui.

## Passo 0 — Descoberta do vídeo raiz

1. Liste arquivos de vídeo (`*.mp4`, `*.mkv`, `*.mov`) diretamente na pasta
   raiz do projeto. Ignore subpastas (`work/`, `teste_completo_out/`,
   `exports/`).
2. Se houver `0` vídeos: pare e avise o usuário.
3. Se houver `> 1`: liste-os e peça ao usuário escolher exatamente 1 antes de
   começar (única pergunta permitida nesta receita).
4. Se houver exatamente `1`: siga de forma autônoma até o final, sem novas
   perguntas.
5. Crie a subpasta `teste_completo_out/` e use-a como saída de todas as
   etapas. Guarde `<stem>` = nome do vídeo sem extensão.

## Etapa 1 — `vf-cut` (decupagem modo `2b`, sem MP4)

`cut_health(probe_aligner=True)` → `cut_analyze` (com auto-glossário
`sample_only=True` se o usuário não passou glossário; confira
`post_glossary_candidates` e, havendo termos novos, repita com
`glossary=[...]`) → `cut_transcript` (ler 100%) → `cut_plan`
(resolver gates + `verify_audio=True` até `verify_passed == true` e
`export_blocked == false`) → `cut_export(targets=["kdenlive"],
output_dir="teste_completo_out")` (grava o cumulativo em
`stages/<stem>_cut.kdenlive` e `<stem>_final.kdenlive`).

Confira a criação de `*_job_state.json`, `*_base_timeline.json` e
`*_edited_transcript.json`, e `0` arquivos `.mp4` gerados nesta etapa.
Guarde o `job_state_path` retornado: ele alimenta todas as etapas seguintes.

## Etapa 2 — `vf-captions` (smart captions v1.2)

`captions_health` → `captions_presets` → `captions_suggest_smart` →
`captions_generate` usando `job_state_path` da Etapa 1,
`caption_mode="smart"`, `smart_max_moments=0` (auto-escala 12–22% em
vídeos longos), `smart_hook_preset="opus_punch"`,
`preset="editorial_gold"`, `highlight_mode="active_word"`,
`tail_linger_sec=0.22`, `min_last_word_sec=0.22`, `align_words="auto"`
(reusa `aligned_words.json` do `vf-cut` quando presente) e
`text_corrections` se necessário (ex.: `{"team minis": "Gemini"}`).

Confira `selected_moments` (gancho `is_hook` nos primeiros 30 s, nenhum
terminando em conector suspenso), `range_presets`, o status do
alinhamento (`alignment_applied`/`alignment_reason`/
`reused_cut_alignments`) e ausência de `.mp4`. Sem `project_name`, grava
`stages/<stem>_captions.kdenlive` + `<stem>_final.kdenlive`.

## Etapa 3 — `vf-broll` (B-roll denso + Ken Burns + `review.html`)

`broll_health` → `broll_suggest_slots(max_slots=0, density_sec=45.0, pair_video_and_image=True)`
→ `broll_search` buscando em cascata pelo menos o suficiente para aplicar
**pelo menos 1 vídeo e 1 imagem para cada 45 segundos** do vídeo editado
(queries em inglês, relevância por título e variedade de `zoom_in`,
`zoom_out`, `pan_left`, `pan_right` com cover-crop full-frame) →
`broll_apply` com o `job_state_path` atualizado,
`fade_in_sec=0.20`, `fade_out_sec=0.20` e `generate_review_html=True`.

Confira o `review.html`, a contagem vídeo+imagem por janela de 45 s
(meta `1+1 / 45 s`), avisos `broll_image_upscaled` quando houver, e
`0` `.mp4` gerados.

## Etapa 4 — `vf-audio` (A1 `-16 LUFS` + A2 ducking + A3 SFX)

`audio_health` → `audio_suggest_cues(max_sfx=4)` → `audio_search`
buscando `1` trilha `kind="music"` com `allow_vocals=False` (sem voz) e
`>= 3` efeitos `kind="sfx"` (cascata free/keyless/local, zero síntese
procedural) → `audio_apply` com o `job_state_path` atualizado,
`dialogue_mode="auto"`, `normalize_dialogue=True`,
`dialogue_target_lufs=-16.0`, `loop=True`, `base_gain_db=-18.0`,
`duck_gain_db=-30.0` e `generate_review_html=True`.

Confira o `review_audio.html`, o `dialogue_mode_used` (track_gain ou
normalized_wav com `dialogue_a1_norm.wav`), `true_peak_dbtp`/
`effective_lufs`/`target_reached` (atenção ao warning
`dialogue_lufs_target_not_reached`) e `0` `.mp4` gerados.

## Etapa 5 — `vf-motion` (compilação final unificada do vídeo longo)

`motion_health` → `motion_render_graphic` (pelo menos 1 gráfico
`kpi_counter` ou `bar_chart` + 1 `lower_third`) → `motion_apply` sem
`project_name` (default) e `generate_review_html=True`, incluindo
`>= 1` gráfico Web Animation em `V3`, `1` efeito `perspective_25d` e (se
`[matte]` disponível) `1` efeito `text_behind` sincronizado pelos
segmentos-fonte da decupagem.

Isto atualiza **1 único arquivo `.kdenlive` final**
(`teste_completo_out/<stem>_final.kdenlive`, estágios em
`stages/<stem>_motion.kdenlive`) contendo tudo junto no mesmo projeto:
decupagem (`V1`/`A1`), B-rolls vídeo+imagem (`V2`), motion (`V3`/`V4`),
áudio nivelado/ducked/SFX (`A1`/`A2`/`A3`) e legendas smart alinhadas
(`.ass`). Confira o `review_motion.html` e `0` `.mp4` gerados.

## Etapa 6 — `vf-shorts` (3 projetos de Shorts diferentes)

`shorts_health` → `shorts_suggest_hooks(max_hooks=5)` → escolha **3
ganchos distintos** (sem terminar em conector suspenso) e chame
`shorts_create` 3 vezes gerando:

- `short_01/short_01.kdenlive` com `layout="full_face"`;
- `short_02/short_02.kdenlive` com `layout="split_screen"` usando um
  B-roll da Etapa 3 em `bottom_media_path`;
- `short_03/short_03.kdenlive` com `layout="split_screen"` ou
  `layout="full_face"`.

Para cada Short, rode `captions_generate(..., caption_mode="full",
preset="opus_punch", align_words="auto")` sobre o `job_state_path` daquele
Short, atualizando cada `short_0X.kdenlive` com legendas 9:16.

Se o vídeo for curto demais (< 90 s) para 3 janelas sem sobreposição,
gere quantas couberem e avise explicitamente quais faltaram.

## Etapa 7 — Validação final (`vf-core validate-project`)

`vf-core validate-project teste_completo_out/<stem>_final.kdenlive
--job-state <job_state_path_updated>` (obrigatória) → confira
`ok == true` no relatório e a geração de
`final_validation_report.json` e **`CREDITS.md`** (tabela de
atribuições pronta para a descrição) na saída.

## Etapa 8 — Relatório final (zero `.mp4` automático)

Entregue um resumo estruturado contendo:

- caminho do `.kdenlive` longo unificado (`<stem>_final.kdenlive`),
  contendo V1/A1 (cortes), V2/V3/V4 (B-roll + motion), `.ass` smart
  alinhado, A1/A2/A3 de áudio, e os intermediários em `stages/`;
- caminhos dos 3 projetos de Shorts (`short_01`, `short_02`, `short_03`);
- caminhos de `review.html`, `review_audio.html` e `review_motion.html`;
- caminhos de `final_validation_report.json` e `CREDITS.md`;
- tabela de licenças/atribuições de todos os assets usados;
- estatísticas: vídeos/imagens de B-roll aplicados vs. meta `1+1 / 45 s`,
  status do alinhamento CTC (`alignment_applied`/`alignment_reason`/
  `reused_cut_alignments`), modo de normalização da A1
  (`dialogue_mode_used`/`target_reached`);
- pergunta única final oferecendo renderização opt-in via
  `motion_render` (`melt.exe`) apenas se o usuário pedir.

## Resiliência controlada

Se, em ambiente sem internet, `broll_search` ou `audio_search` retornar `0`
resultados online e não houver pasta local, reporte explicitamente qual
etapa ficou sem mídia externa, registre os `warnings` retornados e continue
as demais etapas sem inventar mídia procedural. Se o browser local ou o
extra `[matte]` estiverem ausentes, reporte as etapas de `vf-motion`
afetadas e siga com o restante.
