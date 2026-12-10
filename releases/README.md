# Releases — vf-studio

Política: cada release exige um repomix novo antes da publicação, mantém
instaladores e assets completos em `releases/<tag>/` e preserva no máximo
**3 versões**.

## v1.2.0 — Kdenlive-first `2b` + vf-captions 1.0.0 (atual)

- Notas completas: [`v1.2.0/RELEASE_NOTES_v1.2.0.md`](v1.2.0/RELEASE_NOTES_v1.2.0.md)
- Assets: [`v1.2.0/`](v1.2.0/)
- Repomix: [`v1.2.0/repomix-vf-studio-v1.2.0.md`](v1.2.0/repomix-vf-studio-v1.2.0.md)
- Pacotes: `vf-core` 1.0.0 + `vf-cut` 4.4.1 + `vf-captions` 1.0.0.

### Windows

1. Baixe `vf-core-1.0.0-windows.zip`, `vf-cut-4.4.1-windows.zip` e
   `vf-captions-1.0.0-windows.zip`.
2. Extraia os três no mesmo diretório pai.
3. Execute `instalar_vf_core.bat`, `instalar_vf_cut.bat` e
   `instalar_vf_captions.bat`.
4. Prepare as pastas com os três `preparar_pasta_*.bat`.

### Python wheels

```bash
uv pip install vf_core-1.0.0-py3-none-any.whl
uv pip install vf_cut-4.4.1-py3-none-any.whl
uv pip install vf_captions-1.0.0-py3-none-any.whl
vf-core health
vf-cut health
vf-captions health
```

### Checksums

```bash
cd releases/v1.2.0
sha256sum -c SHA256SUMS-v1.2.0.txt
```

## v1.1.0 — Kdenlive 26.08.2 + ponte vf-cut → vf-core

- Notas: [`v1.1.0/RELEASE_NOTES_v1.1.0.md`](v1.1.0/RELEASE_NOTES_v1.1.0.md)
- Assets: [`v1.1.0/`](v1.1.0/)
- Repomix: [`v1.1.0/repomix-vf-studio-v1.1.0.md`](v1.1.0/repomix-vf-studio-v1.1.0.md)

## v1.0.0 — snapshot vf-cut@f02a7e0

- Notas: [`v1.0.0/RELEASE_NOTES_v1.0.0.md`](v1.0.0/RELEASE_NOTES_v1.0.0.md)
- Assets: [`v1.0.0/`](v1.0.0/)
- Repomix: [`v1.0.0/repomix-vf-studio-v1.0.0.md`](v1.0.0/repomix-vf-studio-v1.0.0.md)
