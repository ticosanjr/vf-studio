"""Caption style presets for 16:9 and 9:16 Kdenlive projects."""

from __future__ import annotations

import os
import sys
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

ASS_COLOR_PATTERN = r"^&H[0-9A-Fa-f]{8}$"


class CaptionStylePreset(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    name: str = Field(min_length=1)
    orientation: Literal["16:9", "9:16"]
    width: int = Field(gt=0)
    height: int = Field(gt=0)
    font_name: str = Field(min_length=1)
    font_size: int = Field(gt=0)
    bold: bool = False
    uppercase: bool = False
    primary_ass_color: str = Field(pattern=ASS_COLOR_PATTERN)
    active_ass_color: str = Field(pattern=ASS_COLOR_PATTERN)
    back_ass_color: str = Field(
        default="&H00000000",
        pattern=ASS_COLOR_PATTERN,
    )
    border_style: int = Field(default=1, ge=1, le=3)
    outline: float = Field(default=2.0, ge=0.0)
    shadow: float = Field(default=1.0, ge=0.0)
    alignment: int = Field(default=2, ge=1, le=9)
    margin_v: int = Field(default=76, ge=0)
    margin_l: int = Field(default=140, ge=0)
    margin_r: int = Field(default=140, ge=0)
    max_words_per_line: int = Field(default=6, gt=0)
    max_lines: int = Field(default=2, gt=0)
    max_chars_per_line: int = Field(default=42, gt=0)


PRESETS: dict[str, CaptionStylePreset] = {
    "yt_clean": CaptionStylePreset(
        name="yt_clean",
        orientation="16:9",
        width=1920,
        height=1080,
        font_name="Arial",
        font_size=56,
        bold=False,
        uppercase=False,
        primary_ass_color="&H00FFFFFF",
        active_ass_color="&H0000D7FF",
        border_style=1,
        outline=2.5,
        shadow=1.0,
        margin_v=76,
        margin_l=140,
        margin_r=140,
        max_words_per_line=6,
        max_lines=2,
        max_chars_per_line=42,
    ),
    "yt_bold_karaoke": CaptionStylePreset(
        name="yt_bold_karaoke",
        orientation="16:9",
        width=1920,
        height=1080,
        font_name="Arial",
        font_size=66,
        bold=True,
        uppercase=True,
        primary_ass_color="&H00FFFFFF",
        active_ass_color="&H0000E5FF",
        border_style=1,
        outline=3.5,
        shadow=1.5,
        margin_v=76,
        margin_l=140,
        margin_r=140,
        max_words_per_line=4,
        max_lines=1,
        max_chars_per_line=26,
    ),
    "yt_minimal_box": CaptionStylePreset(
        name="yt_minimal_box",
        orientation="16:9",
        width=1920,
        height=1080,
        font_name="Segoe UI",
        font_size=52,
        bold=False,
        uppercase=False,
        primary_ass_color="&H00FFFFFF",
        active_ass_color="&H0000D7FF",
        back_ass_color="&H80000000",
        border_style=3,
        outline=6.0,
        shadow=0.0,
        margin_v=76,
        margin_l=140,
        margin_r=140,
        max_words_per_line=6,
        max_lines=2,
        max_chars_per_line=42,
    ),
    "short_opus_yellow": CaptionStylePreset(
        name="short_opus_yellow",
        orientation="9:16",
        width=1080,
        height=1920,
        font_name="Arial",
        font_size=84,
        bold=True,
        uppercase=True,
        primary_ass_color="&H00FFFFFF",
        active_ass_color="&H0000E5FF",
        border_style=1,
        outline=4.0,
        shadow=2.0,
        margin_v=420,
        margin_l=90,
        margin_r=90,
        max_words_per_line=3,
        max_lines=2,
        max_chars_per_line=18,
    ),
    "short_opus_green": CaptionStylePreset(
        name="short_opus_green",
        orientation="9:16",
        width=1080,
        height=1920,
        font_name="Arial",
        font_size=84,
        bold=True,
        uppercase=True,
        primary_ass_color="&H00FFFFFF",
        active_ass_color="&H0055FF33",
        border_style=1,
        outline=4.0,
        shadow=2.0,
        margin_v=420,
        margin_l=90,
        margin_r=90,
        max_words_per_line=3,
        max_lines=2,
        max_chars_per_line=18,
    ),
    "short_clean_white": CaptionStylePreset(
        name="short_clean_white",
        orientation="9:16",
        width=1080,
        height=1920,
        font_name="Segoe UI",
        font_size=72,
        bold=True,
        uppercase=False,
        primary_ass_color="&H00FFFFFF",
        active_ass_color="&H00F8BD38",
        border_style=1,
        outline=3.0,
        shadow=1.5,
        margin_v=420,
        margin_l=90,
        margin_r=90,
        max_words_per_line=4,
        max_lines=2,
        max_chars_per_line=22,
    ),
}


def resolve_preset(
    preset_name: str,
    width: int,
    height: int,
) -> CaptionStylePreset:
    if preset_name == "auto":
        return (
            PRESETS["short_opus_yellow"]
            if height > width
            else PRESETS["yt_bold_karaoke"]
        )
    try:
        return PRESETS[preset_name]
    except KeyError as exc:
        raise ValueError("unknown_caption_preset") from exc


def list_presets(
    orientation: Literal["all", "16:9", "9:16"] = "all",
) -> list[CaptionStylePreset]:
    presets = list(PRESETS.values())
    if orientation == "all":
        return presets
    return [p for p in presets if p.orientation == orientation]


_FONT_ALIASES = {
    "arial": ("arial", "liberationsans", "dejavusans"),
    "segoeui": ("segoeui", "dejavusans"),
    "impact": ("impact",),
}


def _font_roots() -> list[Path]:
    home = Path.home()
    if sys.platform == "win32":
        return [
            Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts",
            Path(os.environ.get("LOCALAPPDATA", ""))
            / "Microsoft/Windows/Fonts",
        ]
    if sys.platform == "darwin":
        return [
            Path("/System/Library/Fonts"),
            Path("/Library/Fonts"),
            home / "Library/Fonts",
        ]
    return [
        Path("/usr/share/fonts"),
        Path("/usr/local/share/fonts"),
        home / ".fonts",
        home / ".local/share/fonts",
    ]


def _installed_font_keys() -> set[str]:
    keys: set[str] = set()
    for root in _font_roots():
        if not root.is_dir():
            continue
        for path in root.rglob("*"):
            if path.suffix.lower() not in {".ttf", ".ttc", ".otf"}:
                continue
            keys.add(
                path.stem.casefold().replace(" ", "").replace("-", "")
            )
    return keys


def _font_available(name: str, installed: set[str]) -> bool:
    key = name.casefold().replace(" ", "").replace("-", "")
    aliases = _FONT_ALIASES.get(key, (key,))
    return any(
        alias in installed
        or any(alias in candidate for candidate in installed)
        for alias in aliases
    )


def preset_fonts_status() -> dict[str, bool]:
    installed = _installed_font_keys()
    names = {"Arial", "Segoe UI", "Impact"}
    names.update(preset.font_name for preset in PRESETS.values())
    return {
        name: _font_available(name, installed)
        for name in sorted(names)
    }
