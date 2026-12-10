# Shorts — `/shorts`

Três Shorts 9:16 distintos a partir do vídeo longo, sem MP4 automático.

## Ativação

Digite `/shorts` ou peça *"corta 3 shorts do vídeo na pasta raiz"*.

## Fluxo

1. Se ainda não houver job do vídeo longo, rode `/decupar` (receita
   `vf-cut`) para obter `job_state_path`, `BaseTimeline` e
   `EditedTranscript`.
2. `shorts_health` → `shorts_suggest_hooks(max_hooks=5)` e escolha
   **3 ganchos distintos** (se o vídeo for curto demais para 3 janelas sem
   sobreposição, avise explicitamente e gere quantas couberem).
3. Crie os três projetos com `shorts_create`:
   - `short_01/short_01.kdenlive` com `layout="full_face"`;
   - `short_02/short_02.kdenlive` com `layout="split_screen"` usando um
     B-roll da etapa de vídeo longo em `bottom_media_path`;
   - `short_03/short_03.kdenlive` com `layout="split_screen"` ou
     `"full_face"`.
4. Para cada Short, rode `captions_generate(..., caption_mode="full",
   preset="opus_punch", align_words="auto")` sobre o `job_state_path`
   daquele Short, atualizando o `.kdenlive` com legendas 9:16.

## Entrega

Mostre os 3 caminhos `.kdenlive` (`short_01`, `short_02`, `short_03`),
layout e janela de cada um, e só então pergunte se quer render opt-in via
`shorts_render`. Nenhum `.mp4` é gerado automaticamente.
