# Short Demo — `/short-demo`

Short técnico com apresentador em cima e tela embaixo, cards de
código/prompt e legendas na faixa segura.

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
5. **Legendas (`vf-captions`)**: `mode="full"` na faixa central
   segura, zero piscar, reuso CTC do Short;
   `caption_size="media"`, `caption_position="lower_third"`.

## Entrega

Mostre o `short_XX.kdenlive`, a contact sheet e o
`SHORTS_UPLOAD.md`; render só sob pedido.
