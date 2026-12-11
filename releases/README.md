# Releases — vf-studio

Política: cada release exige um repomix novo antes da publicação, mantém
instaladores e assets completos em `releases/<tag>/` e preserva no máximo
**3 versões**.

## v2.6.0 — Produção sem travamentos: motion isolado, legendas com clamp acústico, B-roll na palavra-chave, SFX sutis e correções em shorts/cut (atual)

- Notas completas: [`v2.6.0/RELEASE_NOTES_v2.6.0.md`](v2.6.0/RELEASE_NOTES_v2.6.0.md)
- Assets: [`v2.6.0/`](v2.6.0/)
- Repomix: [`v2.6.0/repomix-vf-studio-v2.6.0.md`](v2.6.0/repomix-vf-studio-v2.6.0.md)
- Bundle Windows único: `vf-studio-v2.6.0-windows.zip`
- Pacotes: `vf-core` 1.5.0 + `vf-cut` 4.4.1 + `vf-captions` 1.6.0 +
  `vf-broll` 1.6.0 + `vf-audio` 1.6.0 + `vf-shorts` 1.4.0 + `vf-motion` 1.5.0.

### Windows

1. Extraia `vf-studio-v2.6.0-windows.zip`.
2. Execute `instalar_vf_studio.bat` uma única vez.
3. O instalador cria `TesteRapido/` já com os 6 MCPs e as 4 receitas.
4. Para outra pasta (perfil opcional):
   ```bat
   preparar_pasta_vf_studio.bat "C:\Caminho\Da\Pasta"
   preparar_pasta_vf_studio.bat "C:\Caminho\Da\Pasta" --profile youtube
   ```

### Python wheels

```bash
uv pip install vf_core-1.5.0-py3-none-any.whl
uv pip install vf_cut-4.4.1-py3-none-any.whl
uv pip install vf_captions-1.6.0-py3-none-any.whl
uv pip install vf_broll-1.6.0-py3-none-any.whl
uv pip install vf_audio-1.6.0-py3-none-any.whl
uv pip install vf_shorts-1.4.0-py3-none-any.whl
uv pip install vf_motion-1.5.0-py3-none-any.whl
vf-core health
vf-cut health
vf-captions health
vf-broll health
vf-audio health
vf-shorts health
vf-motion health
```

### Checksums

```bash
cd releases/v2.6.0
sha256sum -c SHA256SUMS-v2.6.0.txt
```

## v2.5.0 — Refatoração técnica: Windows sem bugs silenciosos, paralelismo em qa_sheet/broll e setups MCP unificados

- Notas completas: [`v2.5.0/RELEASE_NOTES_v2.5.0.md`](v2.5.0/RELEASE_NOTES_v2.5.0.md)
- Assets: [`v2.5.0/`](v2.5.0/)
- Repomix: [`v2.5.0/repomix-vf-studio-v2.5.0.md`](v2.5.0/repomix-vf-studio-v2.5.0.md)
- Bundle Windows único: `vf-studio-v2.5.0-windows.zip`
- Pacotes: `vf-core` 1.4.0 + `vf-cut` 4.4.1 + `vf-captions` 1.5.0 +
  `vf-broll` 1.5.0 + `vf-audio` 1.5.0 + `vf-shorts` 1.3.0 + `vf-motion` 1.4.0.

### Windows

1. Extraia `vf-studio-v2.5.0-windows.zip`.
2. Execute `instalar_vf_studio.bat` uma única vez.
3. O instalador cria `TesteRapido/` já com os 6 MCPs e as 4 receitas.
4. Para outra pasta (perfil opcional):
   ```bat
   preparar_pasta_vf_studio.bat "C:\Caminho\Da\Pasta"
   preparar_pasta_vf_studio.bat "C:\Caminho\Da\Pasta" --profile youtube
   ```

### Python wheels

```bash
uv pip install vf_core-1.4.0-py3-none-any.whl
uv pip install vf_cut-4.4.1-py3-none-any.whl
uv pip install vf_captions-1.5.0-py3-none-any.whl
uv pip install vf_broll-1.5.0-py3-none-any.whl
uv pip install vf_audio-1.5.0-py3-none-any.whl
uv pip install vf_shorts-1.3.0-py3-none-any.whl
uv pip install vf_motion-1.4.0-py3-none-any.whl
vf-core health
vf-cut health
vf-captions health
vf-broll health
vf-audio health
vf-shorts health
vf-motion health
```

### Checksums

```bash
cd releases/v2.5.0
sha256sum -c SHA256SUMS-v2.5.0.txt
```

## v2.4.0 — Coverr/Unsplash, 10 movimentos, 12 templates, 9 `camera_fx`, BrandTheme e configuração trivial de APIs

- Notas completas: [`v2.4.0/RELEASE_NOTES_v2.4.0.md`](v2.4.0/RELEASE_NOTES_v2.4.0.md)
- Assets: [`v2.4.0/`](v2.4.0/)
- Repomix: [`v2.4.0/repomix-vf-studio-v2.4.0.md`](v2.4.0/repomix-vf-studio-v2.4.0.md)
- Bundle Windows único: `vf-studio-v2.4.0-windows.zip`
- Pacotes: `vf-core` 1.4.0 + `vf-cut` 4.4.1 + `vf-captions` 1.5.0 +
  `vf-broll` 1.5.0 + `vf-audio` 1.5.0 + `vf-shorts` 1.3.0 + `vf-motion` 1.4.0.

### Windows

1. Extraia `vf-studio-v2.4.0-windows.zip`.
2. Execute `instalar_vf_studio.bat` uma única vez.
3. O instalador cria `TesteRapido/` já com os 6 MCPs e as 4 receitas.
4. Para outra pasta (perfil opcional):
   ```bat
   preparar_pasta_vf_studio.bat "C:\Caminho\Da\Pasta"
   preparar_pasta_vf_studio.bat "C:\Caminho\Da\Pasta" --profile youtube
   ```

### Python wheels

```bash
uv pip install vf_core-1.4.0-py3-none-any.whl
uv pip install vf_cut-4.4.1-py3-none-any.whl
uv pip install vf_captions-1.5.0-py3-none-any.whl
uv pip install vf_broll-1.5.0-py3-none-any.whl
uv pip install vf_audio-1.5.0-py3-none-any.whl
uv pip install vf_shorts-1.3.0-py3-none-any.whl
uv pip install vf_motion-1.4.0-py3-none-any.whl
vf-core health
vf-cut health
vf-captions health
vf-broll health
vf-audio health
vf-shorts health
vf-motion health
```

### Checksums

```bash
cd releases/v2.4.0
sha256sum -c SHA256SUMS-v2.4.0.txt
```
