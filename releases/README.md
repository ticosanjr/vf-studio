# Releases — vf-studio

Política: cada release exige um repomix novo antes da publicação, mantém
instaladores e assets completos em `releases/<tag>/` e preserva no máximo
**3 versões**.

## v1.1.0 — Kdenlive 26.08.2 + Ponte vf-cut → vf-core (atual)

- Notas completas: [`v1.1.0/RELEASE_NOTES_v1.1.0.md`](v1.1.0/RELEASE_NOTES_v1.1.0.md)
- Assets: [`v1.1.0/`](v1.1.0/)
- Repomix: [`v1.1.0/repomix-vf-studio-v1.1.0.md`](v1.1.0/repomix-vf-studio-v1.1.0.md)
- Pacotes: `vf-core` 1.0.0 + `vf-cut` 4.4.1.

### Windows

1. Baixe `vf-core-1.0.0-windows.zip` e `vf-cut-4.4.1-windows.zip`.
2. Extraia os dois no mesmo diretório pai.
3. Execute `instalar_vf_core.bat` e depois `instalar_vf_cut.bat`.
4. Prepare as pastas com `preparar_pasta_vf_core.bat` e
   `preparar_pasta_vf_cut.bat`.

### Python wheels

```bash
uv pip install vf_core-1.0.0-py3-none-any.whl
uv pip install vf_cut-4.4.1-py3-none-any.whl
vf-core health
vf-cut health
```

### Checksums

```bash
cd releases/v1.1.0
sha256sum -c SHA256SUMS-v1.1.0.txt
```

## v1.0.0 — snapshot vf-cut@f02a7e0

- Notas: [`v1.0.0/RELEASE_NOTES_v1.0.0.md`](v1.0.0/RELEASE_NOTES_v1.0.0.md)
- Assets: [`v1.0.0/`](v1.0.0/)
- Repomix: [`v1.0.0/repomix-vf-studio-v1.0.0.md`](v1.0.0/repomix-vf-studio-v1.0.0.md)
