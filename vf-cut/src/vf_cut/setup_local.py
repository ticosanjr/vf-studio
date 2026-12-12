"""Register vf-cut in a local OpenCode workspace, never in the global config."""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from pathlib import Path
from typing import Any

from vf_core.setup_local import default_global_config_dirs
from vf_core.workspace import write_text_atomic

from . import __version__
from .mcp_server import run_self_check


class SetupError(RuntimeError):
    """Raised when local workspace registration cannot proceed safely."""


def _global_config_dir() -> Path:
    return (Path.home() / ".config" / "opencode").resolve()


def _project_root() -> Path | None:
    """Return the source checkout root when vf-cut runs from a project."""
    for parent in Path(__file__).resolve().parents:
        pyproject = parent / "pyproject.toml"
        if not pyproject.is_file():
            continue
        try:
            text = pyproject.read_text(encoding="utf-8")
        except OSError:
            continue
        if re.search(r'^name\s*=\s*"vf-cut"', text, re.MULTILINE):
            return parent
    return None


def _uv_available() -> bool:
    return shutil.which("uv") is not None


def _mcp_command() -> list[str]:
    project_root = _project_root()
    if project_root is not None and _uv_available():
        return [
            "uv",
            "run",
            "--extra",
            "align",
            "--project",
            str(project_root),
            "vf-cut-mcp",
        ]
    return [
        str(Path(sys.executable).resolve()),
        "-m",
        "vf_cut.mcp_server",
    ]


def _guide_source() -> Path:
    repository_guide = Path(__file__).resolve().parents[2] / "AGENTS.md"
    if repository_guide.is_file():
        return repository_guide
    packaged_guide = Path(__file__).resolve().parent / "AGENTS.md"
    if packaged_guide.is_file():
        return packaged_guide
    raise SetupError("AGENTS.md not found; reinstall vf-cut with its package data")


def _read_config(path: Path) -> dict[str, Any]:
    try:
        text = path.read_text(encoding="utf-8-sig")
    except OSError as exc:
        raise SetupError(f"cannot read {path}: {exc}") from exc
    try:
        payload = json.loads(text)
    except json.JSONDecodeError as exc:
        raise SetupError(f"invalid JSON in {path}: {exc}") from exc
    if not isinstance(payload, dict):
        raise SetupError(f"{path} must contain a JSON object")
    return payload


def _write_config(path: Path, payload: dict[str, Any]) -> None:
    write_text_atomic(
        path,
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
    )


def run(
    target_dir: str | Path,
    *,
    create: bool = False,
    self_check: bool = True,
) -> dict[str, Any]:
    """Register the vf-cut MCP server in ``target_dir/opencode.json``."""
    target = Path(target_dir).expanduser().resolve()
    for global_dir in default_global_config_dirs():
        if target == global_dir or global_dir in target.parents:
            raise SetupError(
                "refusing to modify the global OpenCode config; "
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

    config_path = target / "opencode.json"
    backup_path = target / "opencode.json.bak"
    warnings: list[str] = []
    backup: str | None = None

    if config_path.is_file():
        payload = _read_config(config_path)
        mcp_config = payload.get("mcp")
        if mcp_config is None:
            mcp_config = {}
            payload["mcp"] = mcp_config
        if not isinstance(mcp_config, dict):
            raise SetupError(f"mcp in {config_path} must be a JSON object")
        shutil.copy2(config_path, backup_path)
        backup = str(backup_path.resolve())
    else:
        payload = {
            "$schema": "https://opencode.ai/config.json",
            "mcp": {},
        }
        mcp_config = payload["mcp"]

    existing_vf_cut = mcp_config.get("vf-cut")
    vf_cut_entry: dict[str, Any] = (
        dict(existing_vf_cut)
        if isinstance(existing_vf_cut, dict)
        else {}
    )
    environment = vf_cut_entry.get("environment")
    if isinstance(environment, dict):
        environment = dict(environment)
    else:
        environment = {}
    environment["PYTHONUTF8"] = "1"
    environment["PYTHONIOENCODING"] = "utf-8"
    vf_cut_entry.update(
        {
            "type": "local",
            "command": _mcp_command(),
            "enabled": True,
            "environment": environment,
        }
    )
    mcp_config["vf-cut"] = vf_cut_entry
    _write_config(config_path, payload)

    guide_source = _guide_source()
    agents_path = target / "AGENTS.md"
    guide_path = target / "VF_CUT_GUIDE.md"
    agents_created: str | None = None
    guide_created: str | None = None
    if not agents_path.exists():
        shutil.copyfile(guide_source, agents_path)
        agents_created = str(agents_path.resolve())
    else:
        shutil.copyfile(guide_source, guide_path)
        guide_created = str(guide_path.resolve())
        warnings.append(
            "AGENTS.md already exists; wrote VF_CUT_GUIDE.md instead "
            "(the existing AGENTS.md was not modified)."
        )

    check = run_self_check() if self_check else None
    return {
        "ok": True,
        "version": __version__,
        "target_dir": str(target),
        "opencode_json": str(config_path.resolve()),
        "backup": backup,
        "agents_md": agents_created,
        "vf_cut_guide": guide_created,
        "mcp": {"vf-cut": mcp_config["vf-cut"]},
        "warnings": warnings,
        "self_check": check,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="vf-cut-setup-local")
    parser.add_argument("target_dir", help="local OpenCode project directory")
    parser.add_argument(
        "--create",
        action="store_true",
        help="create the target directory if it does not exist",
    )
    parser.add_argument(
        "--no-self-check",
        action="store_true",
        help="skip FFmpeg/CUDA/NVENC self-check",
    )
    args = parser.parse_args(argv)

    try:
        summary = run(
            args.target_dir,
            create=args.create,
            self_check=not args.no_self_check,
        )
    except Exception as exc:
        print(f"vf-cut setup failed: {exc}", file=sys.stderr)
        return 1

    print(json.dumps(summary, ensure_ascii=False, indent=2))
    for warning in summary["warnings"]:
        print(f"WARNING: {warning}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
