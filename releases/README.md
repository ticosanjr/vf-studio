# Releases — vf-studio

Política: cada release exige um repomix novo antes da publicação, mantém
instaladores e assets completos em `releases/<tag>/` e preserva no máximo
**3 versões**.

## v2.1.0 — Auditoria fechada: sincronia `2b`, atribuição completa e validação final (atual)

- Notas completas: [`v2.1.0/RELEASE_NOTES_v2.1.0.md`](v2.1.0/RELEASE_NOTES_v2.1.0.md)
- Assets: [`v2.1.0/`](v2.1.0/)
- Repomix: [`v2.1.0/repomix-vf-studio-v2.1.0.md`](v2.1.0/repomix-vf-studio-v2.1.0.md)
- Bundle Windows único: `vf-studio-v2.1.0-windows.zip`
- Pacotes: `vf-core` 1.1.0 + `vf-cut` 4.4.1 + `vf-captions` 1.2.0 +
  `vf-broll` 1.2.0 + `vf-audio` 1.2.0 + `vf-shorts` 1.1.0 + `vf-motion` 1.1.0.

### Windows

1. Extraia `vf-studio-v2.1.0-windows.zip`.
2. Execute `instalar_vf_studio.bat` uma única vez.
3. O instalador cria `TesteRapido/` já com os 6 MCPs e as 4 receitas.
4. Para outra pasta (perfil opcional):
   ```bat
   preparar_pasta_vf_studio.bat "C:\Caminho\Da\Pasta"
   preparar_pasta_vf_studio.bat "C:\Caminho\Da\Pasta" --profile youtube
   ```

### Python wheels

```bash
uv pip install vf_core-1.1.0-py3-none-any.whl
uv pip install vf_cut-4.4.1-py3-none-any.whl
uv pip install vf_captions-1.2.0-py3-none-any.whl
uv pip install vf_broll-1.2.0-py3-none-any.whl
uv pip install vf_audio-1.2.0-py3-none-any.whl
uv pip install vf_shorts-1.1.0-py3-none-any.whl
uv pip install vf_motion-1.1.0-py3-none-any.whl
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
cd releases/v2.1.0
sha256sum -c SHA256SUMS-v2.1.0.txt
```

## v2.0.0 — Hotfixes + `vf-shorts` + `vf-motion` + Perfis de MCP

- Notas completas: [`v2.0.0/RELEASE_NOTES_v2.0.0.md`](v2.0.0/RELEASE_NOTES_v2.0.0.md)
- Assets: [`v2.0.0/`](v2.0.0/)
- Repomix: [`v2.0.0/repomix-vf-studio-v2.0.0.md`](v2.0.0/repomix-vf-studio-v2.0.0.md)
- Bundle Windows único: `vf-studio-v2.0.0-windows.zip`
- Pacotes: `vf-core` 1.0.0 + `vf-cut` 4.4.1 + `vf-captions` 1.1.1 +
  `vf-broll` 1.1.0 + `vf-audio` 1.1.0 + `vf-shorts` 1.0.0 + `vf-motion` 1.0.0.

### Windows

1. Extraia `vf-studio-v2.0.0-windows.zip`.
2. Execute `instalar_vf_studio.bat` uma única vez.
3. O instalador cria `TesteRapido/` já com os 6 MCPs e as 4 receitas.
4. Para outra pasta (perfil opcional):
   ```bat
   preparar_pasta_vf_studio.bat "C:\Caminho\Da\Pasta"
   preparar_pasta_vf_studio.bat "C:\Caminho\Da\Pasta" --profile youtube
   ```

### Python wheels

```bash
uv pip install vf_core-1.0.0-py3-none-any.whl
uv pip install vf_cut-4.4.1-py3-none-any.whl
uv pip install vf_captions-1.1.1-py3-none-any.whl
uv pip install vf_broll-1.1.0-py3-none-any.whl
uv pip install vf_audio-1.1.0-py3-none-any.whl
uv pip install vf_shorts-1.0.0-py3-none-any.whl
uv pip install vf_motion-1.0.0-py3-none-any.whl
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
cd releases/v2.0.0
sha256sum -c SHA256SUMS-v2.0.0.txt
```

## v1.5.1 — Snapshot do código v1.5.0 + Plano v2.0

- Notas completas: [`v1.5.1/RELEASE_NOTES_v1.5.1.md`](v1.5.1/RELEASE_NOTES_v1.5.1.md)
- Assets: [`v1.5.1/`](v1.5.1/)
- Repomix: [`v1.5.1/repomix-vf-studio-v1.5.1.md`](v1.5.1/repomix-vf-studio-v1.5.1.md)
- Bundle Windows único: `vf-studio-v1.5.1-windows.zip`
- Sem mudanças funcionais em relação ao `v1.5.0` (código idêntico a
  `a2b3ef9`); apenas `PLAN-vf-studio-v2.md`, repomix e assets reconstruídos.
- Pacotes: `vf-core` 1.0.0 + `vf-cut` 4.4.1 + `vf-captions` 1.1.0 +
  `vf-broll` 1.0.0 + `vf-audio` 1.0.0.
