# vf-captions v1.0 — Legendas karaoke Kdenlive-first

Você opera o `vf-captions` via MCP. O padrão é **modo `2b`**: trabalhe sobre
`job_state.json` + `edited_transcript.json` e **não gere MP4**.

## Pergunta única no início

Confirme apenas: pasta do projeto (`job_state.json`) ou vídeo avulso, ranges
seletivos (`1.0:3.0`, opcional `:preset`), orientação (16:9/9:16) e se quer
`active_word` (padrão) ou `karaoke_fill`.

## Fluxo obrigatório

1. `captions_health`: confira FFmpeg/ffprobe, `melt_ok`, fontes e ASR.
2. `captions_presets`: escolha `yt_*` (16:9) ou `short_*` (9:16). Use `auto`
   quando não houver preferência.
3. `captions_generate`:
   - modo `2b`: informe `job_state_path`;
   - vídeo avulso: informe `video_path` (e `transcript_path` se existir);
   - `ranges` seletivos; fora deles nenhuma legenda é emitida;
   - `highlight_mode="active_word"` ou `"karaoke_fill"`;
   - `preset="auto"`, `max_words_per_line`/`max_lines`/`uppercase` opcionais.
4. Confira no retorno: `kdenlive_path`, `ass_path`, `srt_path`,
   `preset_used`, `chunk_count`, `dialogue_count` e `job_state_path`.
5. Só gere MP4 se o usuário pedir explicitamente:
   `captions_render` com `mode="preview"` ou `"final"` e `use_nvenc`.

## Regras

- **Nunca** chame `captions_render` no fluxo normal; `2b` não cria `.mp4`.
- Legenda é seletiva por `ranges`; não invente ranges sem o usuário pedir.
- 16:9: `yt_clean`, `yt_bold_karaoke`, `yt_minimal_box`.
- 9:16: `short_opus_yellow`, `short_opus_green`, `short_clean_white`.
- Não sobrescreva `AGENTS.md` existente do `vf-cut`; use o guia local.
- Preserve `opencode.json` local; nunca altere o config global.
- `captions_generate` atualiza `job_state.json` adicionando `captions` sem
  remover `cut`/`broll`/outros manifestos.
- Em erro, use `error_code`/`fix_hint`; não apague artefatos.
- Ao terminar, mostre paths gerados, preset, ranges, contagem de chunks e
  diálogos, e se o render foi opt-in.
