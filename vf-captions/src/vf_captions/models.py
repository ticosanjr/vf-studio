"""Pydantic contracts for selective caption generation."""

from __future__ import annotations

from typing import Literal

from pydantic import (
    AliasChoices,
    BaseModel,
    ConfigDict,
    Field,
    model_validator,
)

from .presets import CaptionStylePreset


class CaptionRange(BaseModel):
    model_config = ConfigDict(extra="forbid")

    start_sec: float = Field(ge=0.0)
    end_sec: float = Field(gt=0.0)
    preset: str = ""

    @model_validator(mode="after")
    def _check_bounds(self) -> CaptionRange:
        if self.end_sec <= self.start_sec:
            raise ValueError("range_invalid_bounds")
        return self


class CaptionWordTiming(BaseModel):
    model_config = ConfigDict(extra="forbid")

    text: str = Field(
        validation_alias=AliasChoices("text", "word"),
    )
    start_sec: float = Field(ge=0.0)
    end_sec: float = Field(ge=0.0)
    line_index: int = Field(default=0, ge=0)

    @model_validator(mode="after")
    def _check_bounds(self) -> CaptionWordTiming:
        if self.end_sec < self.start_sec:
            raise ValueError("word_invalid_bounds")
        return self


class CaptionChunk(BaseModel):
    model_config = ConfigDict(extra="forbid")

    words: list[CaptionWordTiming] = Field(min_length=1)
    start_sec: float = Field(ge=0.0)
    end_sec: float = Field(ge=0.0)
    preset: CaptionStylePreset

    @model_validator(mode="after")
    def _check_bounds(self) -> CaptionChunk:
        if self.end_sec < self.start_sec:
            raise ValueError("chunk_invalid_bounds")
        return self


class CaptionPlan(BaseModel):
    model_config = ConfigDict(extra="forbid")

    schema_version: Literal[1] = 1
    source_video: str = ""
    width: int = Field(gt=0)
    height: int = Field(gt=0)
    fps_num: int = Field(default=30, gt=0)
    fps_den: int = Field(default=1, gt=0)
    preset: str = "auto"
    highlight_mode: Literal["active_word", "karaoke_fill"] = "active_word"
    chunks: list[CaptionChunk] = Field(default_factory=list)
    dialogue_count: int = Field(default=0, ge=0)


class CaptionGenerateResult(BaseModel):
    model_config = ConfigDict(extra="forbid")

    kdenlive_path: str = ""
    ass_path: str = ""
    srt_path: str = ""
    manifest_path: str = ""
    job_state_path: str = ""
    caption_plan_path: str = ""
    preset_used: str = ""
    chunk_count: int = Field(default=0, ge=0)
    dialogue_count: int = Field(default=0, ge=0)
    transcript_origin: str = ""
