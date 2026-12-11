"""Pydantic contracts for vf-audio."""

from __future__ import annotations

from typing import Literal

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    model_validator,
)

AudioKind = Literal["music", "sfx"]
AudioProvider = Literal[
    "local",
    "freesound",
    "jamendo",
    "coverr",
    "openverse",
    "wikimedia",
    "archive",
]
DialogueNormMode = Literal["auto", "track_gain", "normalized_wav"]


class AudioCandidate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    candidate_id: str = Field(min_length=1)
    kind: AudioKind
    provider: AudioProvider
    title: str = ""
    creator: str = ""
    license: str = "unknown"
    license_version: str = ""
    license_safe: bool
    attribution_required: bool = False
    source_url: str = ""
    download_url: str = ""
    local_path: str = ""
    duration_sec: float = Field(default=0.0, ge=0.0)
    sample_rate: int = Field(default=0, ge=0)
    channels: int = Field(default=0, ge=0)
    query: str = ""


class MusicPlacement(BaseModel):
    model_config = ConfigDict(extra="forbid")

    asset_id: str = Field(pattern=r"^[a-zA-Z0-9_-]{1,64}$")
    candidate_id: str = ""
    local_path: str = ""
    start_sec: float = Field(default=0.0, ge=0.0)
    end_sec: float = Field(default=0.0, ge=0.0)
    loop: bool = True
    base_gain_db: float = Field(default=-18.0, ge=-48.0, le=0.0)
    duck_gain_db: float = Field(default=-30.0, ge=-54.0, le=-6.0)
    fade_in_sec: float = Field(default=1.0, ge=0.0, le=5.0)
    fade_out_sec: float = Field(default=1.5, ge=0.0, le=8.0)
    approved: bool = True
    title: str = ""
    provider: str = "local"
    creator: str = ""
    license: str = "local_curated"
    license_version: str = ""
    source_url: str = ""

    @model_validator(mode="after")
    def _check_bounds(self) -> MusicPlacement:
        if not self.local_path and not self.candidate_id:
            raise ValueError("missing_audio_path")
        if self.end_sec != 0.0 and self.end_sec <= self.start_sec:
            raise ValueError("placement_invalid_bounds")
        if self.duck_gain_db > self.base_gain_db:
            raise ValueError("duck_gain_db_must_not_exceed_base_gain_db")
        return self


class SfxPlacement(BaseModel):
    model_config = ConfigDict(extra="forbid")

    asset_id: str = Field(pattern=r"^[a-zA-Z0-9_-]{1,64}$")
    candidate_id: str = ""
    local_path: str = ""
    at_sec: float = Field(ge=0.0)

    @model_validator(mode="after")
    def _check_path(self) -> SfxPlacement:
        if not self.local_path and not self.candidate_id:
            raise ValueError("missing_audio_path")
        return self
    max_duration_sec: float = Field(default=2.5, gt=0.05, le=15.0)
    gain_db: float = Field(default=-10.0, ge=-48.0, le=6.0)
    fade_in_sec: float = Field(default=0.01, ge=0.0, le=0.5)
    fade_out_sec: float = Field(default=0.08, ge=0.0, le=1.0)
    approved: bool = True
    reason: str = ""
    title: str = ""
    provider: str = "local"
    creator: str = ""
    license: str = "local_curated"
    license_version: str = ""
    source_url: str = ""


class AudioCueSuggestion(BaseModel):
    model_config = ConfigDict(extra="forbid")

    start_sec: float = Field(ge=0.0)
    end_sec: float = Field(gt=0.0)
    kind: AudioKind
    suggested_queries: list[str] = Field(
        default_factory=list,
        min_length=1,
        max_length=3,
    )
    reason: str = ""
    score: float = 0.0
    signals: list[str] = Field(default_factory=list)

    @model_validator(mode="after")
    def _check_bounds(self) -> AudioCueSuggestion:
        if self.end_sec <= self.start_sec:
            raise ValueError("cue_invalid_bounds")
        return self


class AudioApplyResult(BaseModel):
    model_config = ConfigDict(extra="forbid")

    output_dir: str = ""
    kdenlive_path: str = ""
    manifest_path: str = ""
    review_html_path: str = ""
    job_state_path: str = ""
    music_count: int = Field(default=0, ge=0)
    sfx_count: int = Field(default=0, ge=0)
    approved_count: int = Field(default=0, ge=0)
    dialogue_gain_db: float | None = None
    measured_lufs: float | None = None
    true_peak_dbtp: float | None = None
    effective_lufs: float | None = None
    target_reached: bool = True
    dialogue_mode_used: str = ""
    dialogue_wav_path: str = ""
    warnings: list[str] = Field(default_factory=list)
