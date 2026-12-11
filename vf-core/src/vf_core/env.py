"""Workspace ``.env`` loading without leaking secret values."""

from __future__ import annotations

import os
import re
import sys
import warnings
from pathlib import Path

_KEY_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")

_THIRD_PARTY_WARNING_MODULE = r"^(?!vf_).*"


def configure_clean_cli() -> None:
    """Keep CLI stderr clean: UTF-8/replace streams, no third-party noise.

    Suppresses ``DeprecationWarning`` raised outside ``vf_*`` packages and
    reconfigures stdout/stderr to UTF-8 with ``errors="replace"`` so
    PT-BR output never crashes on legacy consoles. Streams without a
    ``reconfigure`` method (captured/replaced streams) are left alone.
    """
    try:
        # authlib.deprecate registers simplefilter("always") for its
        # DeprecationWarning subclass at import time; importing it
        # first lets the ignore filter below (inserted at the front)
        # win over that later "always" during FastMCP/authlib imports.
        import authlib.deprecate  # noqa: F401
    except ImportError:
        pass
    warnings.filterwarnings(
        "ignore",
        category=DeprecationWarning,
        module=_THIRD_PARTY_WARNING_MODULE,
    )
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if not callable(reconfigure):
            continue
        try:
            reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, OSError, ValueError):
            continue


def _start_dir(search_from: Path | None) -> Path:
    if search_from is None:
        return Path(__file__).resolve().parent
    candidate = Path(search_from).expanduser()
    if candidate.is_dir():
        return candidate.resolve()
    return candidate.resolve().parent


def _candidate_dirs(search_from: Path | None) -> list[Path]:
    dirs: list[Path] = []

    def add(path: Path) -> None:
        resolved = path.resolve()
        if resolved not in dirs:
            dirs.append(resolved)

    add(Path.cwd())
    current = _start_dir(search_from)
    for _level in range(4):
        add(current)
        parent = current.parent
        if parent == current:
            break
        current = parent
    return dirs


def _parse_env_file(path: Path) -> dict[str, str]:
    values: dict[str, str] = {}
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("export "):
            line = line[len("export ") :].lstrip()
        if "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        if not _KEY_RE.match(key):
            continue
        value = value.strip()
        if (
            len(value) >= 2
            and value[0] == value[-1]
            and value[0] in {"'", '"'}
        ):
            value = value[1:-1]
        values[key] = value
    return values


def load_workspace_env(search_from: Path | None = None) -> list[str]:
    """Load the first ``.env`` found, filling only absent/empty values.

    Returns the names of the keys that were actually set (never values).
    """
    for directory in _candidate_dirs(search_from):
        env_path = directory / ".env"
        if not env_path.is_file():
            continue
        loaded: list[str] = []
        for key, value in _parse_env_file(env_path).items():
            if os.environ.get(key):
                continue
            os.environ[key] = value
            loaded.append(key)
        return loaded
    return []
