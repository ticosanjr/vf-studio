"""vf-core: shared media, transcript and review primitives."""

from .env import load_workspace_env
from .envelope import (
    BaseTimeline,
    base_timeline_from_video,
    compile_envelope_kdenlive,
    upsert_stage_manifest,
)
from .kdenlive import (
    KdenliveCornersSpec,
    KdenliveCropSpec,
    compile_kdenlive_project,
    validate_kdenlive_file,
)
from .melt import render_kdenlive_mp4
from .review import build_review_html, build_transcript_check_html
from .transcript import resolve_transcript

__version__ = "1.0.0"

__all__ = [
    "__version__",
    "BaseTimeline",
    "KdenliveCornersSpec",
    "KdenliveCropSpec",
    "base_timeline_from_video",
    "build_review_html",
    "build_transcript_check_html",
    "compile_envelope_kdenlive",
    "compile_kdenlive_project",
    "load_workspace_env",
    "render_kdenlive_mp4",
    "resolve_transcript",
    "upsert_stage_manifest",
    "validate_kdenlive_file",
]
