"""Register vf-captions in a local OpenCode workspace, never globally."""

from __future__ import annotations

import os
import re
import shutil
import sys
from pathlib import Path
from typing import Any

from vf_core.setup_local import (
    SetupError,
    mcp_setup_cli,
    register_mcp_package,
)

from . import __version__
from .mcp_server import run_self_check

__all__ = [
    "SetupError",
    "main",
    "run",
    "run_self_check",
]

_SERVER_NAME = "vf-captions"
_GUIDE_FILENAME = "VF_CAPTIONS_GUIDE.md"


def _global_config_dirs() -> list[Path]:
    roots = [(Path.home() / ".config" / "opencode").resolve()]
    appdata = os.environ.get("APPDATA")
    if appdata:
        roots.append((Path(appdata) / "opencode").resolve())
    return roots


def _project_root() -> Path | None:
    for parent in Path(__file__).resolve().parents:
        pyproject = parent / "pyproject.toml"
        if not pyproject.is_file():
            continue
        try:
            text = pyproject.read_text(encoding="utf-8")
        except OSError:
            continue
        if re.search(r'^name\s*=\s*"vf-captions"', text, re.MULTILINE):
            return parent
    return None


def _mcp_command() -> list[str]:
    root = _project_root()
    if root is not None and shutil.which("uv") is not None:
        return [
            "uv",
            "run",
            "--project",
            str(root),
            "vf-captions-mcp",
        ]
    return [
        str(Path(sys.executable).resolve()),
        "-m",
        "vf_captions.mcp_server",
    ]


def _guide_source() -> Path:
    repository_guide = Path(__file__).resolve().parents[2] / "AGENTS.md"
    if repository_guide.is_file():
        return repository_guide
    packaged_guide = Path(__file__).resolve().parent / "AGENTS.md"
    if packaged_guide.is_file():
        return packaged_guide
    raise SetupError(
        "AGENTS.md not found; reinstall vf-captions with its package "
        "data"
    )


def run(
    target_dir: str | Path,
    *,
    create: bool = False,
    self_check: bool = True,
) -> dict[str, Any]:
    """Register the vf-captions MCP server in ``target_dir/opencode.json``."""
    return register_mcp_package(
        target_dir,
        create=create,
        self_check=self_check,
        server_name=_SERVER_NAME,
        version=__version__,
        global_config_dirs_fn=_global_config_dirs,
        mcp_command_fn=_mcp_command,
        guide_source_fn=_guide_source,
        run_self_check_fn=run_self_check,
        guide_filename=_GUIDE_FILENAME,
        preserve_bom=False,
    )


def main(argv: list[str] | None = None) -> int:
    return mcp_setup_cli(
        argv,
        prog=f"{_SERVER_NAME}-setup-local",
        register_fn=run,
    )


if __name__ == "__main__":
    raise SystemExit(main())
