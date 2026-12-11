from __future__ import annotations

import json
import subprocess
import time
from pathlib import Path

import pytest
from pydantic import ValidationError

import vf_core
from vf_core.env import (
    mask_secret,
    resolve_workspace_env_path,
    upsert_env_key,
)
from vf_core.themes import (
    BrandTheme,
    hex_to_ass_color,
    list_brand_themes,
    load_brand_theme,
)
from vf_core.workspace import (
    SearchCache,
    build_project_dashboard_html,
    clean_project_cache,
)

ROOT = Path(__file__).resolve().parents[1]


def test_brand_theme_presets_and_validation() -> None:
    names = {theme.name for theme in list_brand_themes()}
    assert names == {"default", "bernardes_ai", "canal_principal"}
    default = load_brand_theme()
    assert default.accent_color == "#38BDF8"
    assert default.caption_active_hex == "#FACC15"
    bernardes = load_brand_theme("bernardes_ai")
    assert bernardes.accent_color == "#38BDF8"
    assert bernardes.caption_active_hex == "#22D3EE"
    canal = load_brand_theme("canal_principal")
    assert canal.accent_color == "#F59E0B"
    assert canal.caption_active_hex == "#EC4899"
    with pytest.raises(ValueError, match="unknown_brand_theme"):
        load_brand_theme("nao_existe")
    with pytest.raises(ValidationError):
        BrandTheme(
            name="bad",
            accent_color="red",
            secondary_color="#FFFFFF",
        )


def test_hex_to_ass_color_bgr_and_invalid() -> None:
    assert hex_to_ass_color("#112233") == "&H00332211"
    assert hex_to_ass_color("#38BDF8") == "&H00F8BD38"
    with pytest.raises(ValueError, match="invalid_hex_color"):
        hex_to_ass_color("#ZZZZZZ")
    with pytest.raises(ValueError, match="invalid_hex_color"):
        hex_to_ass_color("112233")


def test_load_brand_theme_precedence(tmp_path: Path) -> None:
    custom = tmp_path / "custom.json"
    custom.write_text(
        json.dumps(
            {
                "name": "custom",
                "accent_color": "#112233",
                "secondary_color": "#445566",
                "caption_active_hex": "#AABBCC",
            }
        ),
        encoding="utf-8",
    )
    theme = load_brand_theme(theme_path=custom)
    assert theme.name == "custom"
    assert theme.accent_color == "#112233"

    local_dir = tmp_path / "project"
    local_dir.mkdir()
    (local_dir / "brand_theme.json").write_text(
        json.dumps(
            {
                "name": "local",
                "accent_color": "#000000",
                "secondary_color": "#111111",
            }
        ),
        encoding="utf-8",
    )
    local = load_brand_theme("bernardes_ai", search_from=local_dir)
    assert local.name == "local"
    # Explicit path beats the local brand_theme.json.
    explicit = load_brand_theme(
        "bernardes_ai", theme_path=custom, search_from=local_dir
    )
    assert explicit.name == "custom"


def test_mask_secret_shapes() -> None:
    assert mask_secret("") == ""
    assert mask_secret("short") == "****"
    assert mask_secret("12345678") == "****"
    assert mask_secret("abcdefghij") == "abcd...ghij"


def test_upsert_env_key_preserves_comments_and_order(
    tmp_path: Path,
) -> None:
    env_path = tmp_path / ".env"
    env_path.write_text(
        "# segredos\nKEY_ONE=old\n\nKEY_TWO=keep-me\n",
        encoding="utf-8",
    )
    upsert_env_key(env_path, "KEY_ONE", "new-value")
    text = env_path.read_text(encoding="utf-8")
    assert "# segredos" in text
    assert "KEY_ONE=new-value" in text
    assert "KEY_TWO=keep-me" in text
    assert text.index("KEY_ONE") < text.index("KEY_TWO")

    upsert_env_key(env_path, "KEY_THREE", "appended")
    text = env_path.read_text(encoding="utf-8")
    assert "KEY_THREE=appended" in text

    upsert_env_key(env_path, "KEY_TWO", "")
    text = env_path.read_text(encoding="utf-8")
    assert "KEY_TWO=\n" in text

    with pytest.raises(ValueError, match="invalid_env_value"):
        upsert_env_key(env_path, "KEY_ONE", "bad\nvalue")
    with pytest.raises(ValueError, match="invalid_env_key"):
        upsert_env_key(env_path, "BAD-KEY", "value")


def test_resolve_workspace_env_path_prefers_existing(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.chdir(tmp_path)
    (tmp_path / ".env").write_text("A=1\n", encoding="utf-8")
    assert resolve_workspace_env_path() == (tmp_path / ".env").resolve()


def test_search_cache_hit_expiry_and_corruption(
    tmp_path: Path,
) -> None:
    cache = SearchCache(tmp_path / "cache", ttl_sec=60.0)
    assert cache.get("broll", "ocean") is None
    cache.set("broll", "ocean", [{"candidate_id": "x"}])
    assert cache.get("broll", "ocean") == [{"candidate_id": "x"}]

    payload = json.loads(cache.cache_path.read_text(encoding="utf-8"))
    payload["entries"]["broll:ocean"]["saved_at"] = (
        time.time() - 7200
    )
    cache.cache_path.write_text(
        json.dumps(payload), encoding="utf-8"
    )
    assert cache.get("broll", "ocean") is None

    cache.cache_path.write_text("not json", encoding="utf-8")
    assert cache.get("broll", "ocean") is None
    fresh = SearchCache(tmp_path / "cache", ttl_sec=60.0)
    fresh.set("broll", "city", [{"candidate_id": "y"}])
    assert fresh.get("broll", "city") == [{"candidate_id": "y"}]


def test_dashboard_html_lists_artifacts(tmp_path: Path) -> None:
    out = tmp_path / "out"
    out.mkdir()
    (out / "video_final.kdenlive").write_text("<x/>", encoding="utf-8")
    (out / "CREDITS.md").write_text("# creditos", encoding="utf-8")
    (out / "review.html").write_text("<html/>", encoding="utf-8")
    (out / "final_validation_report.json").write_text(
        "{}", encoding="utf-8"
    )
    (out / "motion_apply_result.json").write_text(
        "{}", encoding="utf-8"
    )
    short = out / "short_01"
    short.mkdir()
    (short / "short_01.kdenlive").write_text("<x/>", encoding="utf-8")
    (short / "qa_contact_sheet.png").write_bytes(b"png")
    (out / "qa_contact_sheet.png").write_bytes(b"png")
    job_path = tmp_path / "job_state.json"
    job_path.write_text(
        json.dumps(
            {
                "source_video": "/tmp/source<script>.mp4",
                "completed_stages": ["cut", "broll"],
                "manifests": {},
            }
        ),
        encoding="utf-8",
    )

    path = build_project_dashboard_html(out, job_state_path=job_path)

    assert path == out / "dashboard.html"
    html_text = path.read_text(encoding="utf-8")
    assert "video_final.kdenlive" in html_text
    assert "CREDITS.md" in html_text
    assert "review.html" in html_text
    assert "short_01" in html_text
    assert "qa_contact_sheet.png" in html_text
    assert "<script>" not in html_text
    assert "http://" not in html_text and "https://" not in html_text


def test_clean_project_cache_dry_run_and_real(tmp_path: Path) -> None:
    out = tmp_path / "out"
    manifests = out / "manifests"
    manifests.mkdir(parents=True)
    pool = out / "broll_pool"
    pool.mkdir()
    (pool / "used.mp4").write_bytes(b"used")
    (pool / "unused.mp4").write_bytes(b"unused")
    (pool / "broll_catalog.json").write_text("{}", encoding="utf-8")
    (out / ".leftover.tmp").write_bytes(b"tmp")
    (manifests / "broll.json").write_text(
        json.dumps(
            {
                "assets": [
                    {"path": str((pool / "used.mp4").resolve())}
                ]
            }
        ),
        encoding="utf-8",
    )

    dry = clean_project_cache(out, dry_run=True)
    assert dry["dry_run"] is True
    assert (pool / "unused.mp4").is_file()
    assert "broll_pool/unused.mp4" in dry["removed"]

    clean_project_cache(out)
    assert not (pool / "unused.mp4").exists()
    assert not (out / ".leftover.tmp").exists()
    assert (pool / "used.mp4").is_file()
    assert (pool / "broll_catalog.json").is_file()

    with pytest.raises(FileNotFoundError, match="manifests_not_found"):
        clean_project_cache(tmp_path / "no manifests")


def test_cli_themes_dashboard_clean_cache(tmp_path: Path) -> None:
    out = tmp_path / "cli out"
    out.mkdir()
    themes = subprocess.run(
        ["uv", "run", "vf-core", "themes"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )
    assert themes.returncode == 0, themes.stderr
    payload = json.loads(themes.stdout)
    assert payload["ok"] is True
    assert payload["count"] == 3

    dashboard = subprocess.run(
        ["uv", "run", "vf-core", "dashboard", str(out)],
        cwd=ROOT,
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )
    assert dashboard.returncode == 0, dashboard.stderr
    assert (out / "dashboard.html").is_file()

    clean = subprocess.run(
        ["uv", "run", "vf-core", "clean-cache", str(out)],
        cwd=ROOT,
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )
    assert clean.returncode == 1
    clean_payload = json.loads(clean.stdout)
    assert clean_payload["ok"] is False
    assert clean_payload["error_code"] == "manifests_not_found"
    assert vf_core.__version__ == "1.4.0"
