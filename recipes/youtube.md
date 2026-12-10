# YouTube — `/youtube`

Vídeo longo completo em um único `.kdenlive` cumulativo, sem MP4
automático: decupagem + legendas smart + B-roll denso + áudio
nivelado/ducked + motion.

## Ativação

Digite `/youtube` ou peça *"monta o vídeo longo completo do vídeo na
pasta raiz"*.

## Fluxo

1. **Decupagem (`vf-cut`)**: siga a receita `/decupar` (health → analyze →
   transcript 100% → plan com gates/`verify_audio=True` →
   export `targets=["kdenlive"]`). Guarde o `job_state_path`.
2. **Legendas (`vf-captions`)**: `captions_health` →
   `captions_suggest_smart` → `captions_generate` com
   `caption_mode="smart"`, `smart_hook_preset="opus_punch"`,
   `preset="editorial_gold"`, `highlight_mode="active_word"`,
   `align_words="auto"`.
3. **B-roll (`vf-broll`)**: `broll_health` →
   `broll_suggest_slots(max_slots=0, density_sec=45.0, pair_video_and_image=True)`
   → busque/aplique pelo menos 1 vídeo e 1 imagem para cada 45 segundos
   (variedade `zoom_in`/`zoom_out`/`pan_left`/`pan_right`, cover-crop
   full-frame) → `broll_apply(..., generate_review_html=True)`.
4. **Áudio (`vf-audio`)**: `audio_health` → `audio_suggest_cues` →
   `audio_search` (1 música + >= 3 SFX) →
   `audio_apply(..., dialogue_mode="auto", normalize_dialogue=True,
   dialogue_target_lufs=-16.0, base_gain_db=-18.0, duck_gain_db=-30.0,
   generate_review_html=True)`.
5. **Motion (`vf-motion`)**: `motion_health` → `motion_render_graphic`
   (pelo menos 1 `kpi_counter`/`bar_chart` + 1 `lower_third`) →
   `motion_apply(..., project_name="<stem>_completo",
   generate_review_html=True)` com >= 1 gráfico em V3, 1 `perspective_25d`
   e, se `[matte]` estiver disponível, 1 `text_behind`.

## Entrega

Mostre o `.kdenlive` final único (`<stem>_completo.kdenlive`) com V1/A1,
V2/V3/V4, A2/A3 e `.ass`; os `review.html`/`review_audio.html`/
`review_motion.html`; a tabela de licenças; e só então pergunte se quer
render opt-in via `motion_render`.
