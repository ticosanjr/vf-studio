"""Validate a .recutproj before and after opening it in Recut.

This is the Phase 6 manual-validation helper. It never edits the project; it
only reads SQLite/JSON and prints a report that can be attached to the release
checklist.

Examples:
    uv run python tests/manual/recut_validation_report.py \
        --project "C:\\Videos\\decupado_recut.recutproj" \
        --plan "C:\\Videos\\vf-cut\\work\\cut_plan.json"

    uv run python tests/manual/recut_validation_report.py \
        --project "C:\\Videos\\recut-saved.recutproj" \
        --baseline "C:\\Videos\\decupado_recut.recutproj" \
        --plan "C:\\Videos\\vf-cut\\work\\cut_plan.json"
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from vf_cut import recut
from vf_cut.models import CutPlan


def _expected_removed(plan_path: Path) -> tuple[int, Path]:
    plan = CutPlan.model_validate_json(
        plan_path.read_text(encoding="utf-8-sig")
    )
    return (
        len(recut._source_removed_ranges(plan)),
        Path(plan.source_path).expanduser().resolve(),
    )


def _load_report(
    project: Path,
    expected_removed: int | None,
) -> dict[str, Any]:
    return recut.validate_recut_file(
        project, expected_removed_count=expected_removed
    )


def _compare(
    current: dict[str, Any],
    baseline: dict[str, Any],
) -> list[str]:
    problems: list[str] = []
    for key in (
        "user_version",
        "asset",
        "asset_id",
        "video_stream_id",
        "audio_stream_id",
    ):
        if current.get(key) != baseline.get(key):
            problems.append(
                f"{key}: {current.get(key)!r} != baseline "
                f"{baseline.get(key)!r}"
            )
    if current.get("manual_silence") != baseline.get("manual_silence"):
        problems.append(
            "manualSilence changed after opening/saving in Recut"
        )
    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="recut_validation_report",
        description="Read-only report for the Phase 6 Recut gate.",
    )
    parser.add_argument("--project", required=True)
    parser.add_argument("--plan", default="")
    parser.add_argument("--baseline", default="")
    parser.add_argument("--expected-video", default="")
    parser.add_argument("--expected-removed", type=int, default=None)
    parser.add_argument("--json", default="")
    args = parser.parse_args(argv)

    project = Path(args.project).expanduser().resolve()
    expected_removed = args.expected_removed
    expected_video = (
        Path(args.expected_video).expanduser().resolve()
        if args.expected_video
        else None
    )
    if args.plan:
        plan_removed, plan_video = _expected_removed(
            Path(args.plan).expanduser().resolve()
        )
        if expected_removed is None:
            expected_removed = plan_removed
        expected_video = expected_video or plan_video

    report = _load_report(project, expected_removed)
    if isinstance(report.get("asset"), str):
        report["asset_label"] = Path(report["asset"]).name
    baseline = (
        _load_report(
            Path(args.baseline).expanduser().resolve(),
            expected_removed,
        )
        if args.baseline
        else None
    )

    problems: list[str] = []
    if not report.get("ok"):
        problems.append(
            f"validation failed: {report.get('error_code')} "
            f"{report.get('error')}"
        )
    if expected_video is not None:
        actual_asset = report.get("asset")
        if (
            not isinstance(actual_asset, str)
            or Path(actual_asset).expanduser().resolve() != expected_video
        ):
            problems.append(
                f"asset mismatch: {actual_asset!r} != {expected_video}"
            )
    if baseline is not None and baseline.get("ok"):
        problems.extend(_compare(report, baseline))

    payload = {
        "project": str(project),
        "ok": report.get("ok"),
        "problems": problems,
        "report": report,
        "baseline": baseline,
    }
    if args.json:
        output = Path(args.json).expanduser()
        output.write_text(
            json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )

    print(f"project: {project}")
    print(f"ok: {report.get('ok')}")
    if not report.get("ok"):
        print(f"error_code: {report.get('error_code')}")
        print(f"error: {report.get('error')}")
    for key in (
        "user_version",
        "asset",
        "asset_label",
        "asset_exists",
        "same_folder",
        "asset_id",
        "video_stream_id",
        "audio_stream_id",
        "hash",
        "manual_silence_pairs",
        "duration_frames",
        "kept_frames",
    ):
        if key in report:
            print(f"{key}: {report.get(key)}")
    if problems:
        print("PROBLEMS:")
        for problem in problems:
            print(f"- {problem}")
        return 1
    print("RESULT: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
