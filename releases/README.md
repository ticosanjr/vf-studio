# Releases — vf-studio

## v1.0.0 — vf-cut 4.4.1 + vf-core 1.0.0 (atual)

Release inicial do `vf-studio`, gerado a partir do snapshot
`vf-cut@f02a7e0`. Notas completas em
[`RELEASE_NOTES_v1.0.0.md`](RELEASE_NOTES_v1.0.0.md).

Pacote de contexto do workspace completo:
[`repomix-vf-studio-v1.0.0.md`](repomix-vf-studio-v1.0.0.md).

### Windows

1. Baixe `vf-core-1.0.0-windows.zip` e `vf-cut-4.4.1-windows.zip`.
2. Extraia os dois no mesmo diretório pai, deixando `vf-core/` ao lado de
   `vf-cut-4.4.1/` (o `vf-cut` usa a dependência local `../vf-core`).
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

### Source distributions

```bash
tar -xzf vf_core-1.0.0.tar.gz
tar -xzf vf_cut-4.4.1.tar.gz
```

### Checksums

```bash
sha256sum -c SHA256SUMS-v4.4.1.txt
```

## Histórico

- v1.0.0 — snapshot `vf-cut@f02a7e0` (vf-cut 4.4.1 + vf-core 1.0.0).
