"""Project workspace helpers: search cache, dashboard and cache cleanup."""

from __future__ import annotations

import html
import json
import time
from pathlib import Path
from typing import Any
from uuid import uuid4


def _write_text_atomic(path: Path, content: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(f".{path.name}.{uuid4().hex}.tmp")
    try:
        temporary.write_text(content, encoding="utf-8")
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)
    return path


class SearchCache:
    """Tiny JSON cache with per-entry TTL (default 24 h)."""

    def __init__(
        self,
        cache_dir: Path,
        *,
        ttl_sec: float = 86400.0,
        filename: str = "search_cache.json",
    ) -> None:
        self.cache_dir = Path(cache_dir)
        self.cache_path = self.cache_dir / filename
        self.ttl_sec = float(ttl_sec)

    def _load(self) -> dict[str, Any]:
        if not self.cache_path.is_file():
            return {}
        try:
            payload = json.loads(
                self.cache_path.read_text(encoding="utf-8-sig")
            )
        except (OSError, ValueError, json.JSONDecodeError):
            return {}
        return payload if isinstance(payload, dict) else {}

    def get(
        self,
        namespace: str,
        key: str,
    ) -> list[dict[str, Any]] | None:
        entries = self._load().get("entries")
        if not isinstance(entries, dict):
            return None
        entry = entries.get(f"{namespace}:{key}")
        if not isinstance(entry, dict):
            return None
        try:
            saved_at = float(entry.get("saved_at", 0.0))
        except (TypeError, ValueError):
            return None
        if time.time() - saved_at > self.ttl_sec:
            return None
        items = entry.get("items")
        if not isinstance(items, list):
            return None
        return [item for item in items if isinstance(item, dict)]

    def set(
        self,
        namespace: str,
        key: str,
        items: list[dict[str, Any]],
    ) -> None:
        payload = self._load()
        entries = payload.get("entries")
        if not isinstance(entries, dict):
            entries = {}
        entries[f"{namespace}:{key}"] = {
            "saved_at": time.time(),
            "items": list(items),
        }
        payload["entries"] = entries
        _write_text_atomic(
            self.cache_path,
            json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        )


def _relative_link(output_dir: Path, path: Path) -> str:
    try:
        return path.relative_to(output_dir).as_posix()
    except ValueError:
        return path.name


def build_project_dashboard_html(
    output_dir: Path,
    *,
    job_state_path: Path | None = None,
) -> Path:
    """Write an offline ``dashboard.html`` linking the project artifacts."""
    output = Path(output_dir).expanduser()
    output.mkdir(parents=True, exist_ok=True)
    job_info: dict[str, Any] = {}
    if job_state_path is not None:
        try:
            payload = json.loads(
                Path(job_state_path).read_text(encoding="utf-8-sig")
            )
            if isinstance(payload, dict):
                job_info = payload
        except (OSError, ValueError, json.JSONDecodeError):
            job_info = {}

    def links_for(patterns: list[str]) -> list[Path]:
        found: list[Path] = []
        for pattern in patterns:
            found.extend(sorted(output.glob(pattern)))
        seen: set[str] = set()
        unique: list[Path] = []
        for path in found:
            if path.is_file() and str(path) not in seen:
                seen.add(str(path))
                unique.append(path)
        return unique

    finals = links_for(["*_final.kdenlive"])
    kdenlives = links_for(["*.kdenlive"])
    ordered_kdenlives = finals + [
        path for path in kdenlives if path not in finals
    ]
    qa_sheets = links_for(["qa_contact_sheet.png", "*/qa_contact_sheet.png"])
    reviews = links_for(["review*.html"])
    shorts_dirs = sorted(
        path
        for path in output.iterdir()
        if path.is_dir() and path.name.startswith("short_")
    ) if output.is_dir() else []

    def link_list(paths: list[Path]) -> str:
        if not paths:
            return "<li>—</li>"
        items = []
        for path in paths:
            href = html.escape(
                _relative_link(output, path), quote=True
            )
            items.append(
                f'<li><a href="{href}">'
                f"{html.escape(path.name)}</a></li>"
            )
        return "\n".join(items)

    def shorts_list() -> str:
        if not shorts_dirs:
            return "<li>—</li>"
        items = []
        for directory in shorts_dirs:
            clips = sorted(directory.glob("*.kdenlive"))
            sheets = sorted(directory.glob("qa_contact_sheet.png"))
            label = html.escape(directory.name)
            if clips:
                href = html.escape(
                    _relative_link(output, clips[0]), quote=True
                )
                label = f'<a href="{href}">{label}</a>'
            suffix = ""
            if sheets:
                sheet_href = html.escape(
                    _relative_link(output, sheets[0]), quote=True
                )
                suffix = (
                    f' — <a href="{sheet_href}">qa_contact_sheet.png</a>'
                )
            items.append(f"<li>{label}{suffix}</li>")
        return "\n".join(items)

    optional_files = [
        ("CREDITS.md", output / "CREDITS.md"),
        (
            "final_validation_report.json",
            output / "final_validation_report.json",
        ),
        (
            "motion_apply_result.json",
            output / "motion_apply_result.json",
        ),
    ]
    optional_items = []
    for label, path in optional_files:
        if path.is_file():
            href = html.escape(_relative_link(output, path), quote=True)
            optional_items.append(
                f'<li><a href="{href}">{html.escape(label)}</a></li>'
            )
        else:
            optional_items.append(f"<li>{html.escape(label)} —</li>")

    source_video = html.escape(str(job_info.get("source_video") or "—"))
    stages = html.escape(
        ", ".join(
            str(item) for item in job_info.get("completed_stages") or []
        )
        or "—"
    )
    document = f"""<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8">
<title>VF Studio — Dashboard</title>
<style>
body {{ font-family: sans-serif; background: #0f172a; color: #f8fafc; margin: 2rem; }}
a {{ color: #38bdf8; }}
section {{ margin-bottom: 1.5rem; }}
</style></head><body>
<h1>VF Studio — Dashboard do projeto</h1>
<p>Fonte: {source_video}<br>Etapas concluídas: {stages}</p>
<section><h2>Projeto final (.kdenlive)</h2><ul>
{link_list(ordered_kdenlives)}
</ul></section>
<section><h2>Validação e motion</h2><ul>
{chr(10).join(optional_items)}
</ul></section>
<section><h2>Revisão</h2><ul>
{link_list(reviews)}
</ul></section>
<section><h2>QA visual</h2><ul>
{link_list(qa_sheets)}
</ul></section>
<section><h2>Shorts</h2><ul>
{shorts_list()}
</ul></section>
</body></html>
"""
    return _write_text_atomic(output / "dashboard.html", document)


def clean_project_cache(
    output_dir: Path,
    *,
    dry_run: bool = False,
) -> dict[str, Any]:
    """Remove unreferenced pool downloads and loose ``.tmp`` files."""
    output = Path(output_dir).expanduser()
    manifests_dir = output / "manifests"
    if not manifests_dir.is_dir():
        raise FileNotFoundError("manifests_not_found")
    referenced_paths: set[str] = set()
    referenced_names: set[str] = set()
    for manifest_path in sorted(manifests_dir.glob("*.json")):
        try:
            payload = json.loads(
                manifest_path.read_text(encoding="utf-8-sig")
            )
        except (OSError, ValueError, json.JSONDecodeError):
            continue
        if not isinstance(payload, dict):
            continue

        def add_reference(raw: object) -> None:
            if not isinstance(raw, str) or not raw:
                return
            resolved = Path(raw).expanduser()
            if not resolved.is_absolute():
                resolved = output / resolved
            referenced_paths.add(str(resolved.resolve()))
            referenced_names.add(Path(raw).name)

        assets = payload.get("assets")
        if isinstance(assets, list):
            for asset in assets:
                if isinstance(asset, dict):
                    add_reference(asset.get("path"))
        meta = payload.get("meta")
        if isinstance(meta, dict):
            add_reference(meta.get("dialogue_wav_path"))
        add_reference(payload.get("kdenlive_path"))

    preserved_names = {
        "broll_catalog.json",
        "audio_catalog.json",
        "search_cache.json",
    }
    candidates: list[Path] = []
    for pool_name in ("broll_pool", "audio_pool"):
        pool_dir = output / pool_name
        if pool_dir.is_dir():
            candidates.extend(
                path for path in pool_dir.iterdir() if path.is_file()
            )
    if output.is_dir():
        candidates.extend(output.glob("*.tmp"))
        candidates.extend(output.glob(".*.tmp*"))
    removed: list[str] = []
    kept = 0
    for candidate in sorted(set(candidates)):
        if candidate.name in preserved_names:
            kept += 1
            continue
        if str(candidate.resolve()) in referenced_paths:
            kept += 1
            continue
        if candidate.name in referenced_names:
            kept += 1
            continue
        try:
            relative = candidate.relative_to(output).as_posix()
        except ValueError:
            relative = candidate.name
        removed.append(relative)
        if not dry_run:
            candidate.unlink()
    return {
        "ok": True,
        "dry_run": bool(dry_run),
        "removed": removed,
        "removed_count": len(removed),
        "kept_count": kept,
    }
