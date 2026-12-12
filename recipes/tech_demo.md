# Tech Demo — `/tech-demo`

Vídeo técnico com gráficos de código/terminal e câmera semântica:
denso em informação visual, sem tapar gravações de tela.

## Ativação

Digite `/tech-demo` ou peça *"monta a demo técnica a partir do
vídeo na pasta raiz"*.

## Fluxo

1. **Decupagem (`vf-cut`)**: `channel_profile="tech_demo"`,
   `align_scope="all_kept"`; `vf-core script` para o roteiro e
   `cut_locate_phrase` para cortes exatos. Depois do export,
   `vf-core scene-map <job_state>` uma vez.
2. **B-roll (`vf-broll`)**: modo `sparse` com
   `avoid_screen_recording=True` (nunca cobre a tela do demo),
   `source_mode="auto"` e queries visuais específicas.
3. **Motion (`vf-motion`)**: 4–6 gráficos técnicos
   (`code_block`, `terminal_command`, `architecture_flow`,
   `prompt_card`) ancorados por frase (`anchor_text` via
   `motion_locate_phrase`) + `camera_fx` semântico na V1.
4. **Áudio (`vf-audio`)**: voz `broadcast`, cama ducked e SFX
   sutis nos gráficos.
5. **Legendas (`vf-captions`)**: `smart` a 2–3/min, zero piscar,
   `caption_size="media"`, `caption_position="bottom"`.
6. **Validação (`vf-core`)**: `validate-project --summary`,
   `qa-sheet`, `extract-thumbnails` e `dashboard`.

## Entrega

Mostre o `.kdenlive` final, as thumbnails e o relatório de
validação; render só se o usuário pedir.
