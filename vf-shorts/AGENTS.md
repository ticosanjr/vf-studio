# vf-shorts v1.15.0 — Shorts 9:16 Kdenlive-first

Você opera o `vf-shorts` via MCP. Trabalhe sobre `job_state.json` +
`edited_transcript.json` (modo `2b`) e **não gere MP4** no fluxo normal.

## Pergunta única no início

Confirme: pasta do projeto (`job_state.json`) ou vídeo avulso, janela do
Short (`start_sec`/`end_sec`) ou gancho sugerido, layout (`full_face`,
`split_screen` ou `screen_speaker_split`) e mídia inferior/`bottom_media_path` quando aplicável.

## Fluxo obrigatório

1. `shorts_health`: confira FFmpeg/ffprobe, `melt_ok`, NVENC e OpenCV.
2. `shorts_suggest_hooks`/`shorts_locate_phrase`: peça 3–5 ganchos virais (25–55 s, frases
   completas, não sobrepostos; CTA no meio penaliza −2,5 e vídeos
   ≥180 s exigem 15 s entre hooks) com `recommended_layout` e score
   (`screen_speaker_split` quando o trecho menciona tela/código;
   `scene_map` expõe `has_face/pip_corner/screen_recording_ratio`,
   PiP de canto penaliza com `pip_corner_risk_...`).
3. `shorts_create`: crie o projeto 9:16 do Short na própria pasta-envelope (internos em `_dados/`, só `short_XX.kdenlive` na raiz; cover-fill `qtblend` sem `avfilter.crop` no `full_face`):
   - fatia `BaseTimeline` + `EditedTranscript` (tempos de fonte preservados);
   - `layout="full_face"`: apresentador em tela cheia com face tracking
     multi-estágio (CLAHE `alt2`/`default`/`profile`/`upperbody` →
     `motion_centroid` → centrado) por segmentos-fonte, deadzone + EMA,
     ≤25 keyframes `qtblend`; retornos trazem `tracking_method`,
     `speaker_cx_median` e `warnings` (`face_tracking_fallback_centered`
     quando centrado); `speaker_x_hint` força `manual_hint`;
   - `layout="split_screen"` (loop de bottom em vídeo >3x avisa; `max_loop_repeats` trava): apresentador recortado na metade superior e
     `bottom_media_path` (imagem cover-cropped ou vídeo em loop com
     `avfilter.crop` cobrindo 100% da metade inferior, sem tela preta;
     `bottom_fit_mode="blur_bg"` compõe fundo desfocado em proxy);
   - `layout="screen_speaker_split"`: cabeça/ombros do apresentador na
     metade superior (crop seguro `tight_head`, rosto inteiro) e a tela
     apresentada na inferior (mesma fonte recortada longe da facecam de
     canto, ou `bottom_media_path`); todos os layouts usam
     `compute_safe_face_crop` (100% da caixa facial dentro do crop);
   - `aligned_words.json` do `vf-cut` é fatiado para a pasta do Short e
     apontado em `JobState.cut_aligned_words_path` (reuso CTC nas legendas);
   - `scene_map.json` do job é reutilizado no tracking (sem re-rodar
     OpenCV) e cada Short ganha `SHORTS_UPLOAD.md` pronto para publicar;
   - `subtitle_ass_path` opcional embute o `.ass` 9:16 no envelope.
   - `faceless_broll` (Dark): sem V1, B-rolls cobrindo 100% a cada 3–5 s;
     `split_screen` aceita `bottom_media_paths` rotativos a cada 4–6 s.
4. Confira `kdenlive_path`, `job_state_path`, layout, janela e
   `face_points` no retorno.
5. Só gere MP4 se o usuário pedir: `shorts_render` (`preview`/`final`).

## Regras

- **Nunca** chame `shorts_render` no fluxo normal; `2b` não cria `.mp4`.
- Cada Short vive em `output_dir/<short_name>/` com base/transcript/job
  próprios fatiados — não altere o job original do vídeo longo.
- Rosto ausente mantém o último centro âncora (sem saltos); sem detecção,
  o cover fica centrado.
- Preserve `opencode.json` local; nunca altere o config global.
- Em erro, use `error_code`/`fix_hint`; não apague artefatos.
- Ao terminar, mostre o `.kdenlive` do Short, layout, janela fatiada e se
  o render foi opt-in.
