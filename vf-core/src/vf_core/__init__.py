"""vf-core: shared media, transcript and review primitives."""

from .review import build_review_html, build_transcript_check_html
from .transcript import resolve_transcript

__version__ = "1.0.0"

__all__ = [
    "__version__",
    "build_review_html",
    "build_transcript_check_html",
    "resolve_transcript",
]
