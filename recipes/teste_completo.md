# Teste completo de todos os MCPs — `/teste-completo`

Receita canônica ativável no OpenCode: digite `/teste-completo` ou peça
*"faça um teste completo usando o vídeo na pasta raiz"*.

Objetivo: exercitar **todos os MCPs instalados** (`vf-cut`, `vf-captions`,
`vf-broll`, `vf-audio`) sobre um único vídeo, em modo `2b` Kdenlive-first,
sem gerar MP4 automático em nenhuma etapa. Ao adicionar um MCP futuro ao
`mcp_registry.json`, adicione também a etapa correspondente aqui.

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
   etapas.

## Etapa 1 — `vf-cut` (decupagem modo `2b`, sem MP4)

`cut_health` → `cut_analyze` (com auto-glossário `sample_only=True` se o
usuário não passou glossário) → `cut_transcript` (ler 100%) → `cut_plan`
(resolver gates + `verify_audio=True` até `verify_passed == true`) →
`cut_export(targets=["kdenlive"], output_dir="teste_completo_out")`.

Confira a criação de `*_job_state.json`, `*_base_timeline.json` e
`*_edited_transcript.json`, e `0` arquivos `.mp4` gerados nesta etapa.
Guarde o `job_state_path` retornado: ele alimenta todas as etapas seguintes.

## Etapa 2 — `vf-captions` (smart captions v1.1)

`captions_health` → `captions_presets` → `captions_suggest_smart` →
`captions_generate` com o `job_state_path` da Etapa 1,
`caption_mode="smart"`, `smart_hook_preset="opus_punch"`,
`preset="editorial_gold"`, `highlight_mode="active_word"`,
`tail_linger_sec=0.22`, `min_last_word_sec=0.22` e `align_words="auto"`.

Confira `selected_moments` (gancho `is_hook` nos primeiros 30 s), o `.ass`
gerado e ausência de `.mp4`.

## Etapa 3 — `vf-broll` (Ken Burns + B-roll em V2/V3 + `review.html`)

`broll_health` → `broll_suggest_slots(max_slots=4)` → `broll_search` buscando
pelo menos `2` imagens (para aplicar `motion="zoom_in"` e
`motion="pan_left"`) e `1` vídeo B-roll, usando a cascata automática
free API (`Pexels`/`Pixabay` opcionais) → keyless (`Openverse`/`Wikimedia`)
→ pasta local se o usuário tiver fornecido `local_media_dir` →
`broll_apply` com o `job_state_path` atualizado, `fade_in_sec=0.20`,
`fade_out_sec=0.20` e `generate_review_html=True`.

Confira o `review.html`, o `.kdenlive` cumulativo com B-roll preservando
V1 e o `.ass`, e `0` `.mp4` gerados.

## Etapa 4 — `vf-audio` (A1 `-16 LUFS` + A2 ducking + A3 SFX)

`audio_health` → `audio_suggest_cues(max_sfx=4)` → `audio_search` buscando
`1` trilha `kind="music"` e `2–3` efeitos `kind="sfx"` (cascata
free/keyless/local, zero síntese procedural) → `audio_apply` com o
`job_state_path` atualizado, `normalize_dialogue=True`,
`dialogue_target_lufs=-16.0`, `loop=True`, `base_gain_db=-18.0`,
`duck_gain_db=-30.0` e `generate_review_html=True`.

Confira o `review_audio.html`, `dialogue_gain_db` aplicado na A1, música
duckada na A2, SFX na A3 e `0` `.mp4` gerados.

## Etapa 5 — Relatório de validação (zero MP4 automático)

Entregue um resumo estruturado contendo:

- caminho do `.kdenlive` final cumulativo para abrir no Kdenlive 26.08.2,
  contendo V1/A1 (cortes), V2/V3 (B-roll + imagens Ken Burns), `.ass` smart
  karaoke, A1 com ganho `-16 LUFS`, A2 com música/ducking e A3 com SFX;
- caminhos de `review.html` e `review_audio.html`;
- tabela de licenças/créditos de todos os assets usados (proveniência de
  `vf-broll` e `vf-audio`);
- pergunta única final, oferecendo renderização opt-in via
  `audio_render` (`melt.exe`) apenas se o usuário pedir.

## Resiliência controlada

Se, em ambiente sem internet, `broll_search` ou `audio_search` retornar `0`
resultados online e não houver pasta local, reporte explicitamente qual
etapa ficou sem mídia externa, registre os `warnings` retornados e continue
as demais etapas sem inventar mídia procedural.
