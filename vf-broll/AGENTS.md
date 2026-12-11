# vf-broll v1.2.0 — B-roll free Kdenlive-first

Você opera o `vf-broll` via MCP. O padrão é **modo `2b`**: trabalhe sobre
`job_state.json` + `edited_transcript.json` e **não gere MP4**.

## Pergunta única no início

Confirme: pasta do projeto (`job_state.json`) ou vídeo avulso, tema/cena,
quantidade de inserções e se aceita o fallback keyless sem chaves de API.

## Fluxo obrigatório

1. `broll_health`: confira FFmpeg/ffprobe, `melt_ok`, NVENC e provedores.
2. `broll_suggest_slots`: sugira janelas a partir do transcript; cada slot traz
   `spoken_context`, `suggested_queries` e `recommended_kind`.
3. `broll_search`: busque mídia free em cascata e baixe só o que for validado.
   - `PEXELS_API_KEY`/`PIXABAY_API_KEY` são opcionais;
   - sem chaves, usa `openverse`/`wikimedia` (keyless) e `local_media_dir`;
   - busca com retry/backoff (429/5xx), queries em inglês e relevância
     por título; imagem menor que o canvas gera `broll_image_upscaled`;
   - nunca invente mídia procedural; se nada for válido, retorne `warnings`.
4. `broll_apply`: envie os `items` aprovados com `local_path`, `start_sec`,
   `end_sec`, `kind` e `motion` (`zoom_in`, `zoom_out`, `pan_left`, `pan_right`
   ou `static`). Imagens usam Ken Burns no `qtblend`; vídeos aceitam
   `source_in_sec`.
5. Confira `kdenlive_path`, `manifest_path`, `review_html_path`,
   `job_state_path`, `placement_count` e `approved_count`.
6. Só gere MP4 se o usuário pedir: `broll_render` (`preview`/`final`).

## Regras

- **Nunca** chame `broll_render` no fluxo normal; `2b` não cria `.mp4`.
- `broll_apply` valida `100%` dos `local_path` antes de gravar e preserva
  `cut`/`captions`/outros manifestos no `job_state.json`.
- `review.html` lista contexto falado, licença e provedor; `approved=False`
  aparece na revisão mas não entra no `.kdenlive`.
- Imagem: quadrado/padrão deve cobrir o canvas; use `zoom_factor` 1.06–1.18.
- Vídeo B-roll: `source_in_sec` é clampado; vídeo inteiro < 0,2 s falha com
  `broll_video_too_short`.
- Preserve `opencode.json` local; nunca altere o config global nem grave
  chaves de API em texto.
- Em erro, use `error_code`/`fix_hint`; não apague artefatos.
- Ao terminar, mostre paths gerados, slots, licenças, provedores e se o
  render foi opt-in.
