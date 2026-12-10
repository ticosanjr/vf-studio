# vf-studio v1.5.1 — Snapshot do código v1.5.0 + Plano v2.0 — 2026-12-10

Release snapshot patch: **nenhuma mudança funcional de código** em relação
ao `v1.5.0`. O conteúdo de código é idêntico ao commit do `v1.5.0`
(`a2b3ef9`); esta tag apenas versiona o repositório com o novo plano
`PLAN-vf-studio-v2.md` (hotfixes + `vf-shorts` + `vf-motion` + v2.0.0),
um repomix novo e os assets reconstruídos.

A Fase 1 do plano v2.0 (hotfix `vf-core`) ainda **não** foi implementada
neste snapshot.

## Conteúdo

- Código-fonte idêntico ao `v1.5.0`: `vf-core` 1.0.0, `vf-cut` 4.4.1,
  `vf-captions` 1.1.0, `vf-broll` 1.0.0, `vf-audio` 1.0.0.
- Novo: `PLAN-vf-studio-v2.md` (9 fases: hotfixes de `vf-core`,
  `vf-audio` 1.1, `vf-broll` 1.1 e `vf-captions` 1.1.1; novos pacotes
  `vf-shorts` e `vf-motion`; integração `vf-studio` v2.0.0).
- Repomix novo: `repomix-vf-studio-v1.5.1.md`.
- Wheels/sdists e bundle Windows reconstruídos a partir deste snapshot.
  O título interno dos instaladores permanece `vf-studio v1.5.0`.
- Política de releases mantida: no máximo 3 versões em `releases/`
  (v1.4.0, v1.5.0 e v1.5.1); a pasta `v1.3.0` sai do índice.

## Validação herdada do v1.5.0

- `vf-core`: **55 passed**; `vf-cut`: **613 passed**;
  `vf-captions`: **40 passed**; `vf-broll`: **29 passed**;
  `vf-audio`: **27 passed**; `ruff` limpo nos 5 pacotes e health
  `ok: true` em `vf-captions`, `vf-broll` e `vf-audio`.

## Instalação

Mesma do `v1.5.0`: extraia `vf-studio-v1.5.1-windows.zip` e execute
`instalar_vf_studio.bat` uma única vez (ou instale os wheels abaixo).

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

## Checksums

```bash
cd releases/v1.5.1
sha256sum -c SHA256SUMS-v1.5.1.txt
```

## Assets

- `vf-studio-v1.5.1-windows.zip`
- `vf_core-1.0.0-py3-none-any.whl` / `vf_core-1.0.0.tar.gz`
- `vf_cut-4.4.1-py3-none-any.whl` / `vf_cut-4.4.1.tar.gz`
- `vf_captions-1.1.0-py3-none-any.whl` / `vf_captions-1.1.0.tar.gz`
- `vf_broll-1.0.0-py3-none-any.whl` / `vf_broll-1.0.0.tar.gz`
- `vf_audio-1.0.0-py3-none-any.whl` / `vf_audio-1.0.0.tar.gz`
- `SHA256SUMS-v1.5.1.txt`
- `repomix-vf-studio-v1.5.1.md`
