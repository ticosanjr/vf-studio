"""Command line interface for vf-captions."""

from __future__ import annotations

import argparse
import json
from typing import Any

from .mcp_server import (
    captions_generate_impl,
    captions_health_impl,
    captions_presets_impl,
    captions_render_impl,
)


def _parse_range(raw: str) -> dict[str, Any]:
    parts = raw.split(":")
    if len(parts) not in {2, 3}:
        raise ValueError(f"invalid range: {raw!r}; use START:END[:PRESET]")
    payload: dict[str, Any] = {
        "start_sec": float(parts[0]),
        "end_sec": float(parts[1]),
    }
    if len(parts) == 3 and parts[2]:
        payload["preset"] = parts[2]
    return payload


def _print(payload: dict[str, Any]) -> int:
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return 0 if payload.get("ok") else 1


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="vf-captions")
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("health")

    presets_parser = subparsers.add_parser("presets")
    presets_parser.add_argument(
        "--orientation",
        choices=("all", "16:9", "9:16"),
        default="all",
    )

    generate_parser = subparsers.add_parser("generate")
    generate_parser.add_argument("--output-dir", required=True)
    generate_parser.add_argument("--job-state", default="")
    generate_parser.add_argument("--video", default="")
    generate_parser.add_argument("--transcript", default="")
    generate_parser.add_argument("--preset", default="auto")
    generate_parser.add_argument(
        "--range",
        action="append",
        default=[],
        dest="ranges",
        help="START:END[:PRESET]",
    )
    generate_parser.add_argument(
        "--highlight-mode",
        choices=("active_word", "karaoke_fill"),
        default="active_word",
    )
    generate_parser.add_argument("--max-words-per-line", type=int, default=0)
    generate_parser.add_argument("--max-lines", type=int, default=0)
    generate_parser.add_argument(
        "--uppercase",
        action=argparse.BooleanOptionalAction,
        default=None,
    )
    generate_parser.add_argument("--language", default="pt")
    generate_parser.add_argument("--glossary", default="")
    generate_parser.add_argument(
        "--allow-fallback-asr",
        action=argparse.BooleanOptionalAction,
        default=True,
    )
    generate_parser.add_argument("--project-name", default="")

    render_parser = subparsers.add_parser("render")
    render_parser.add_argument("kdenlive_path")
    render_parser.add_argument("output_mp4", nargs="?", default="")
    render_parser.add_argument(
        "--mode",
        choices=("preview", "final"),
        default="final",
    )
    render_parser.add_argument("--cpu", action="store_true")
    render_parser.add_argument(
        "--no-auto-suffix",
        action="store_true",
    )

    args = parser.parse_args(argv)
    if args.command == "health":
        return _print(captions_health_impl(""))
    if args.command == "presets":
        return _print(captions_presets_impl(args.orientation))
    if args.command == "generate":
        try:
            ranges = [
                _parse_range(raw) for raw in args.ranges
            ]
        except ValueError as exc:
            return _print(
                {
                    "ok": False,
                    "error_code": "validation_error",
                    "message": str(exc),
                    "fix_hint": "Use START:END[:PRESET].",
                }
            )
        glossary = [
            item.strip()
            for item in args.glossary.split(",")
            if item.strip()
        ]
        return _print(
            captions_generate_impl(
                output_dir=args.output_dir,
                job_state_path=args.job_state,
                video_path=args.video,
                transcript_path=args.transcript,
                preset=args.preset,
                ranges=ranges,
                highlight_mode=args.highlight_mode,
                max_words_per_line=args.max_words_per_line,
                max_lines=args.max_lines,
                uppercase=args.uppercase,
                language=args.language,
                glossary=glossary,
                allow_fallback_asr=args.allow_fallback_asr,
                project_name=args.project_name,
            )
        )
    if args.command == "render":
        return _print(
            captions_render_impl(
                kdenlive_path=args.kdenlive_path,
                output_mp4_path=args.output_mp4,
                mode=args.mode,
                use_nvenc=not args.cpu,
                auto_suffix_if_locked=not args.no_auto_suffix,
            )
        )
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
