"""vf-core: shared media, transcript and review primitives."""

from .env import configure_clean_cli, load_workspace_env
from .envelope import (
    BaseTimeline,
    base_timeline_from_video,
    canonical_final_kdenlive_path,
    compile_envelope_kdenlive,
    map_edited_window_to_source,
    stage_kdenlive_path,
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
from .validator import validate_final_project

__version__ = "1.1.0"

__all__ = [
    "__version__",
    "BaseTimeline",
    "KdenliveCornersSpec",
    "KdenliveCropSpec",
    "base_timeline_from_video",
    "build_review_html",
    "build_transcript_check_html",
    "canonical_final_kdenlive_path",
    "compile_envelope_kdenlive",
    "compile_kdenlive_project",
    "configure_clean_cli",
    "load_workspace_env",
    "map_edited_window_to_source",
    "render_kdenlive_mp4",
    "resolve_transcript",
    "stage_kdenlive_path",
    "upsert_stage_manifest",
    "validate_final_project",
    "validate_kdenlive_file",
]
