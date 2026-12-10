"""Prepare a local vf-core workspace without touching global config."""

from __future__ import annotations

import argparse
import json
import sys
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from . import __version__
from .contracts import write_json_atomic


class SetupError(RuntimeError):
    """Raised when the local vf-core workspace cannot be prepared."""


def _global_config_dir() -> Path:
    return (Path.home() / ".config" / "opencode").resolve()


def _guide_text() -> str:
    return """# vf-core — guia local

Esta pasta foi preparada para usar o `vf-core` de forma isolada.

## Estrutura

- `work/` — arquivos de trabalho e transcrições geradas
- `output/` — revisões e HTMLs de conferência
- `vf_core.json` — metadados desta pasta
- `VF_CORE_GUIDE.md` — este guia

## Comandos

```bash
vf-core health
vf-core check-transcript video.mp4 --transcript caminho/edited_transcript.json
```

O `vf-core` não registra MCP global e não altera `~/.config/opencode/`.
"""


def run(target_dir: str | Path, *, create: bool = False) -> dict[str, Any]:
    target = Path(target_dir).expanduser().resolve()
    global_dir = _global_config_dir()
    if target == global_dir or global_dir in target.parents:
        raise SetupError(
            "refusing to prepare the global OpenCode config directory; "
            "choose a local project directory instead"
        )
    if target.exists() and not target.is_dir():
        raise SetupError(f"target is not a directory: {target}")
    if not target.exists():
        if not create:
            raise SetupError(
                f"target directory does not exist: {target}; "
                "create it first or pass --create"
            )
        target.mkdir(parents=True, exist_ok=True)

    work_dir = target / "work"
    output_dir = target / "output"
    work_dir.mkdir(exist_ok=True)
    output_dir.mkdir(exist_ok=True)
    config_path = target / "vf_core.json"
    payload = {
        "schema_version": 1,
        "tool": "vf-core",
        "version": __version__,
        "project_dir": str(target),
        "work_dir": str(work_dir),
        "output_dir": str(output_dir),
        "created_at_utc": datetime.now(UTC).isoformat(),
    }
    write_json_atomic(config_path, payload)
    guide_path = target / "VF_CORE_GUIDE.md"
    if not guide_path.exists():
        guide_path.write_text(_guide_text(), encoding="utf-8")
    return {
        "ok": True,
        "version": __version__,
        "target_dir": str(target),
        "config": str(config_path.resolve()),
        "work_dir": str(work_dir.resolve()),
        "output_dir": str(output_dir.resolve()),
        "guide": str(guide_path.resolve()),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="vf-core-setup-local")
    parser.add_argument("target_dir", help="local vf-core workspace directory")
    parser.add_argument(
        "--create",
        action="store_true",
        help="create the target directory if it does not exist",
    )
    args = parser.parse_args(argv)
    try:
        summary = run(args.target_dir, create=args.create)
    except Exception as exc:
        print(f"vf-core setup failed: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
