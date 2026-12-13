# Short Demo — `/short-demo`

Short técnico com apresentador em cima e tela embaixo, cards de
código/prompt e legendas na faixa segura.

Reuso global (antes de decupar): rode `vf-core cache-status <video>`
(ou `cut_reuse_or_status`) — havendo decupagem verificada no
`_vf_cache/` do vídeo, clone direto via `vf-core clone-base-job`
(**zero re-execução de Whisper**; um Whisper só por vídeo entre
todos os projetos); só rode o `vf-cut` completo sem cache ou
para ajuste pedido na decupagem.

## Ativação

Digite `/short-demo` ou peça *"corta um short de demo técnica do
vídeo na pasta raiz"*.

## Fluxo

1. **Ganchos**: `shorts_suggest_hooks(max_hooks=5)`; escolha um
   trecho que mostre tela/código.
2. **Short (`vf-shorts`)**:
   `shorts_create(layout="screen_speaker_split")` com
   `generate_qa_sheet=True` (a V2 espelha cada segmento decupado).
3. **Motion (`vf-motion`)**: 1–2 cards técnicos (`prompt_card` ou
   `terminal_command`) ancorados por frase via
   `motion_locate_phrase`.
4. **Áudio (`vf-audio`)**: voz `broadcast` + música baixa ducked.
5. **Legendas (`vf-captions`)**: `mode="full"` em `lower_third` (faixa segura), zero piscar, reuso CTC do Short;
   `caption_size="media"`, `caption_position="lower_third"`.

## Entrega

Mostre o `short_XX.kdenlive`, a contact sheet e o
`SHORTS_UPLOAD.md`; render só sob pedido.

## Organização final

Rode `vf-core organize-output <pasta-do-projeto>`: a raiz mantém
apenas `.kdenlive` (e `.mp4` opt-in) finais — todo o restante
vive em `_dados/`. Inspecione visualmente o `_dados/relatorios/qa_contact_sheet.png` (confirme apresentador centralizado sem duplo-crop).
