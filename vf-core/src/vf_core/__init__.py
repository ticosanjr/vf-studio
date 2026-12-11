"""vf-core: shared media, transcript and review primitives."""

from .env import configure_clean_cli, load_workspace_env
from .envelope import (
    BaseTimeline,
    base_timeline_from_video,
    canonical_final_kdenlive_path,
    compile_envelope_kdenlive,
    map_edited_window_to_source,
    stage_kdenlive_path,
    strip_final_suffix,
    upsert_stage_manifest,
)
from .ffmpeg import probe_webm_has_alpha
from .kdenlive import (
    KdenliveCornersSpec,
    KdenliveCropSpec,
    compile_kdenlive_project,
    validate_kdenlive_file,
)
from .melt import render_kdenlive_mp4
from .progress import TaskProgress, compute_task_timeout
from .qa_sheet import generate_qa_contact_sheet
from .review import build_review_html, build_transcript_check_html
from .transcript import resolve_transcript
from .validator import validate_final_project

__version__ = "1.3.0"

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
    "compute_task_timeout",
    "configure_clean_cli",
    "generate_qa_contact_sheet",
    "load_workspace_env",
    "probe_webm_has_alpha",
    "map_edited_window_to_source",
    "render_kdenlive_mp4",
    "resolve_transcript",
    "stage_kdenlive_path",
    "strip_final_suffix",
    "TaskProgress",
    "upsert_stage_manifest",
    "validate_final_project",
    "validate_kdenlive_file",
]
