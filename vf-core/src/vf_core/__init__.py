"""vf-core: shared media, transcript and review primitives."""

__version__ = "1.5.0"

from .env import (
    configure_clean_cli,
    load_workspace_env,
    mask_secret,
    resolve_workspace_env_path,
    upsert_env_key,
)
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
from .ffmpeg import kill_process_tree, probe_webm_has_alpha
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
from .setup_local import mcp_setup_cli, register_mcp_package
from .themes import (
    BrandTheme,
    hex_to_ass_color,
    list_brand_themes,
    load_brand_theme,
)
from .transcript import fold_text, resolve_transcript
from .validator import validate_final_project
from .workspace import (
    SearchCache,
    build_project_dashboard_html,
    clean_project_cache,
    write_text_atomic,
)

__all__ = [
    "__version__",
    "fold_text",
    "write_text_atomic",
    "register_mcp_package",
    "mcp_setup_cli",
    "kill_process_tree",
    "upsert_env_key",
    "resolve_workspace_env_path",
    "mask_secret",
    "load_brand_theme",
    "list_brand_themes",
    "hex_to_ass_color",
    "clean_project_cache",
    "build_project_dashboard_html",
    "SearchCache",
    "BrandTheme",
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
