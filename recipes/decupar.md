# Decupar — `/decupar`

Receita enxuta de decupagem (somente `vf-cut`), em modo `2b` Kdenlive-first
e sem MP4 automático.

## Ativação

Digite `/decupar` ou peça *"decupa o vídeo na pasta raiz"*.

## Fluxo

1. Localize o vídeo na pasta raiz (se houver mais de um, pergunte qual —
   única pergunta desta receita) e crie `decupar_out/`.
2. `cut_health` → `cut_analyze` (auto-glossário `sample_only=True` se o
   usuário não passou glossário — já devolve `post_glossary_candidates`;
   **no máximo 2 passadas de ASR**) → `cut_transcript` (ler 100%) →
   `cut_plan` (resolver gates + `verify_audio=True` até
   `verify_passed == true`; com `align_scope="all_kept"` no plano
   final; `update_mode="replace"` para lista
   completa, `"merge"` apenas com `add_*` / `verify_audio=True`) →
   `cut_export(targets=["kdenlive"], output_dir="decupar_out")`.
   Passe `channel_profile` 1 vez no analyze/export (herdado via
   `JobState`) e use `cut_locate_phrase` para trims cirúrgicos.
3. Confira `*_job_state.json`, `*_base_timeline.json`,
   `*_edited_transcript.json` e `0` `.mp4` gerados. Opcionalmente,
   rode `vf-core scene-map <job_state>` 1 vez para alimentar as
   etapas seguintes com o mapa de cena.

## Entrega

Mostre o `job_state_path`, os caminhos dos arquivos da Etapa 2 e pergunte
somente no final se o usuário quer render opt-in via `cut_export`/render
do MCP. As etapas seguintes (`/youtube`, `/shorts`, `/teste-completo`)
continuam a partir deste job.
