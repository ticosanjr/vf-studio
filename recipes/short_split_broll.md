# Short Split B-roll — `/short-split-broll`

Short dividido: apresentador em cima e B-roll rotativo embaixo,
trocando a cada 4–6 segundos durante todo o Short.

Reuso global (antes de decupar): rode `vf-core cache-status <video>`
(ou `cut_reuse_or_status`) — havendo decupagem verificada no
`_vf_cache/` do vídeo, clone direto via `vf-core clone-base-job`
(**zero re-execução de Whisper**; um Whisper só por vídeo entre
todos os projetos); só rode o `vf-cut` completo sem cache ou
para ajuste pedido na decupagem.

## Ativação

Digite `/short-split-broll` ou peça *"corta um short split com
B-rolls do vídeo na pasta raiz"*.

## Fluxo

1. **Ganchos**: `shorts_suggest_hooks(max_hooks=5)`.
2. **B-roll (`vf-broll`)**: selecione 4–8 mídias verticais (ou
   cortáveis em `cover`) coerentes com o tema e confira o
   `broll_candidates.html`; queries visuais de 2–4 palavras.
3. **Short (`vf-shorts`)**:
   `shorts_create(layout="split_screen",
   bottom_media_paths=[...])` — a metade inferior roda as mídias
   em sequência a cada 4–6 s cobrindo o Short inteiro.
4. **Áudio (`vf-audio`)**: música ducked + SFX sutis nas trocas
   de B-roll.
5. **Legendas (`vf-captions`)**: `mode="full"` respeitando a
   divisória (split), zero piscar; `caption_size="grande"`,
   `caption_position="lower_third"`, com vários B-rolls distintos
   em `bottom_media_paths` (sem loop excessivo).

## Entrega

Mostre o `short_XX.kdenlive`, a contact sheet e o
`SHORTS_UPLOAD.md`; pergunte pelo render opt-in no fim.

## Organização final

Rode `vf-core organize-output <pasta-do-projeto>`: a raiz mantém
apenas `.kdenlive` (e `.mp4` opt-in) finais — todo o restante
vive em `_dados/`. Inspecione visualmente o `_dados/relatorios/qa_contact_sheet.png` (confirme apresentador centralizado sem duplo-crop).
