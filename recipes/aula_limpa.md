# Aula Limpa — `/aula-limpa`

Aula direta sobre a filmagem: cortes suaves, voz broadcast,
legendas esparsas e capítulos prontos para publicar.

## Ativação

Digite `/aula-limpa` ou peça *"monta a aula limpa a partir do
vídeo na pasta raiz"*.

## Fluxo

1. **Decupagem (`vf-cut`)**: `channel_profile="aula_limpa"`,
   `aggressiveness="relaxed"`, `align_scope="all_kept"`;
   `vf-core script` para o roteiro limpo.
2. **Áudio (`vf-audio`)**: somente voz `broadcast` normalizada a
   `-16 LUFS` — o perfil desliga música e SFX
   (`music_enabled=False`, `sfx_enabled=False`); não busque cama
   nem efeitos.
3. **Motion (`vf-motion`)**: `camera_fx` semântico na V1 (só
   ênfases reais) + `lower_third`/`bullet_checklist` nos tópicos,
   ancorados por frase.
4. **Legendas (`vf-captions`)**: `smart` a 1–2/min, zero piscar,
   `caption_size="media"`, `caption_position="bottom"`.
5. **Validação (`vf-core`)**: `validate-project --summary`,
   `qa-sheet`, `youtube-pack` (capítulos no `YOUTUBE_UPLOAD.md`)
   e `dashboard`.

## Entrega

Mostre o `.kdenlive` final e o `YOUTUBE_UPLOAD.md` com capítulos;
render só sob pedido explícito.
