"""vf-core: shared media, transcript and review primitives."""

from .kdenlive import (
    compile_kdenlive_project,
    validate_kdenlive_file,
)
from .melt import render_kdenlive_mp4
from .review import build_review_html, build_transcript_check_html
from .transcript import resolve_transcript

__version__ = "1.0.0"

__all__ = [
    "__version__",
    "build_review_html",
    "build_transcript_check_html",
    "compile_kdenlive_project",
    "render_kdenlive_mp4",
    "resolve_transcript",
    "validate_kdenlive_file",
]
