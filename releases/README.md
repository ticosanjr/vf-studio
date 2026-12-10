# Releases — vf-studio

Política: cada release exige um repomix novo antes da publicação, mantém
instaladores e assets completos em `releases/<tag>/` e preserva no máximo
**3 versões**.

## v1.5.1 — Snapshot do código v1.5.0 + Plano v2.0 (atual)

- Notas completas: [`v1.5.1/RELEASE_NOTES_v1.5.1.md`](v1.5.1/RELEASE_NOTES_v1.5.1.md)
- Assets: [`v1.5.1/`](v1.5.1/)
- Repomix: [`v1.5.1/repomix-vf-studio-v1.5.1.md`](v1.5.1/repomix-vf-studio-v1.5.1.md)
- Bundle Windows único: `vf-studio-v1.5.1-windows.zip`
- Sem mudanças funcionais em relação ao `v1.5.0` (código idêntico a
  `a2b3ef9`); apenas `PLAN-vf-studio-v2.md`, repomix e assets reconstruídos.
- Pacotes: `vf-core` 1.0.0 + `vf-cut` 4.4.1 + `vf-captions` 1.1.0 +
  `vf-broll` 1.0.0 + `vf-audio` 1.0.0.

### Windows

1. Extraia `vf-studio-v1.5.1-windows.zip`.
2. Execute `instalar_vf_studio.bat` uma única vez.
3. O instalador cria `TesteRapido/` já com os 4 MCPs e `/teste-completo`.
4. Para outra pasta:
   ```bat
   preparar_pasta_vf_studio.bat "C:\Caminho\Da\Pasta"
   ```

### Python wheels

```bash
uv pip install vf_core-1.0.0-py3-none-any.whl
uv pip install vf_cut-4.4.1-py3-none-any.whl
uv pip install vf_captions-1.1.0-py3-none-any.whl
uv pip install vf_broll-1.0.0-py3-none-any.whl
uv pip install vf_audio-1.0.0-py3-none-any.whl
vf-core health
vf-cut health
vf-captions health
vf-broll health
vf-audio health
```

### Checksums

```bash
cd releases/v1.5.1
sha256sum -c SHA256SUMS-v1.5.1.txt
```

## v1.5.0 — vf-audio 1.0.0 + receita `/teste-completo`

- Notas completas: [`v1.5.0/RELEASE_NOTES_v1.5.0.md`](v1.5.0/RELEASE_NOTES_v1.5.0.md)
- Assets: [`v1.5.0/`](v1.5.0/)
- Repomix: [`v1.5.0/repomix-vf-studio-v1.5.0.md`](v1.5.0/repomix-vf-studio-v1.5.0.md)
- Bundle Windows único: `vf-studio-v1.5.0-windows.zip`
- Pacotes: `vf-core` 1.0.0 + `vf-cut` 4.4.1 + `vf-captions` 1.1.0 +
  `vf-broll` 1.0.0 + `vf-audio` 1.0.0.

## v1.4.0 — vf-captions 1.1.0 + vf-broll 1.0.0

- Notas completas: [`v1.4.0/RELEASE_NOTES_v1.4.0.md`](v1.4.0/RELEASE_NOTES_v1.4.0.md)
- Assets: [`v1.4.0/`](v1.4.0/)
- Repomix: [`v1.4.0/repomix-vf-studio-v1.4.0.md`](v1.4.0/repomix-vf-studio-v1.4.0.md)
- Bundle Windows único: `vf-studio-v1.4.0-windows.zip`
- Pacotes: `vf-core` 1.0.0 + `vf-cut` 4.4.1 + `vf-captions` 1.1.0 +
  `vf-broll` 1.0.0.
