from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

from vf_core.contracts import (
    EditedSentence,
    EditedTranscript,
    EditedWord,
    ReviewItem,
    read_json_model,
    write_json_atomic,
)
from vf_core.ffmpeg import CoreMediaError, find_ffmpeg, run_ffmpeg_safe
from vf_core.review import build_review_html, build_transcript_check_html
from vf_core.transcript import (
    discover_transcript_path,
    resolve_transcript,
)

ROOT = Path(__file__).resolve().parents[1]


def _make_mp4(tmp_path: Path, *, audio: bool = True) -> Path:
    ffmpeg = find_ffmpeg()
    output = tmp_path / ("source.mp4" if audio else "silent.mp4")
    command = [
        ffmpeg,
        "-y",
        "-f",
        "lavfi",
        "-i",
        "testsrc2=size=320x180:rate=30:duration=1",
    ]
    if audio:
        command += [
            "-f",
            "lavfi",
            "-i",
            "sine=frequency=440:sample_rate=48000:duration=1",
        ]
    command += [
        "-t",
        "1",
        "-c:v",
        "libx264",
        "-preset",
        "ultrafast",
        "-pix_fmt",
        "yuv420p",
    ]
    if audio:
        command += [
            "-c:a",
            "aac",
            "-b:a",
            "128k",
            "-ar",
            "48000",
            "-ac",
            "2",
        ]
    command.append(str(output))
    run_ffmpeg_safe(command, timeout=60.0, stage="test_mp4")
    return output


def _transcript(
    video: Path,
    *,
    text: str = "ola mundo",
) -> EditedTranscript:
    word = EditedWord(
        word="ola",
        edited_start_sec=0.0,
        edited_end_sec=0.5,
        source_start_sec=0.0,
        source_end_sec=0.5,
        clip_id="1",
        prob=0.9,
    )
    sentence = EditedSentence(
        id=0,
        clip_id="1",
        edited_start_sec=0.0,
        edited_end_sec=1.0,
        source_start_sec=0.0,
        source_end_sec=1.0,
        text=text,
        words=[word],
    )
    return EditedTranscript(
        source_video=str(video.resolve()),
        fps_num=30,
        fps_den=1,
        width=320,
        height=180,
        edited_duration_sec=1.0,
        sentences=[sentence],
    )


def test_discover_transcript_path_priority(tmp_path: Path) -> None:
    video = tmp_path / "clip.mp4"
    video.write_bytes(b"video")
    generic = tmp_path / "edited_transcript.json"
    specific = tmp_path / "clip_edited_transcript.json"
    work = tmp_path / "work" / "edited_transcript.json"
    work.parent.mkdir()
    for path in (generic, specific, work):
        path.write_text("{}", encoding="utf-8")

    assert discover_transcript_path(video) == specific.resolve()
    specific.unlink()
    assert discover_transcript_path(video) == generic.resolve()
    generic.unlink()
    assert discover_transcript_path(video) == work.resolve()
    work.unlink()
    assert discover_transcript_path(video) is None

    with pytest.raises(FileNotFoundError, match="transcript_not_found"):
        discover_transcript_path(video, tmp_path / "missing.json")


def test_resolve_transcript_uses_json_without_asr(
    tmp_path: Path,
) -> None:
    video = tmp_path / "clip.mp4"
    video.write_bytes(b"video")
    transcript = _transcript(video)
    path = tmp_path / "clip_edited_transcript.json"
    write_json_atomic(path, transcript)

    def unexpected_factory() -> object:
        raise AssertionError("ASR must not be called")

    resolved, found = resolve_transcript(
        video,
        model_factory=unexpected_factory,
    )

    assert resolved == transcript
    assert found == path.resolve()


def test_resolve_transcript_errors(tmp_path: Path) -> None:
    video = tmp_path / "clip.mp4"
    video.write_bytes(b"video")
    invalid = tmp_path / "clip_edited_transcript.json"
    invalid.write_text('{"source_video": "x"}', encoding="utf-8")

    with pytest.raises(ValueError, match="invalid_transcript_schema"):
        resolve_transcript(video)

    invalid.unlink()
    with pytest.raises(FileNotFoundError, match="transcript_not_found"):
        resolve_transcript(video, allow_fallback_asr=False)


class _FakeModel:
    def transcribe(self, audio_path: str, **kwargs: object):
        assert Path(audio_path).is_file()
        words = [
            SimpleNamespace(
                word="ola",
                start=0.0,
                end=0.4,
                probability=0.9,
            ),
            SimpleNamespace(
                word="mundo",
                start=0.45,
                end=0.9,
                probability=0.8,
            ),
        ]
        segment = SimpleNamespace(
            start=0.0,
            end=1.0,
            text="ola mundo",
            words=words,
        )
        return [segment], SimpleNamespace(language="pt")


def test_resolve_transcript_fallback_asr(
    tmp_path: Path,
) -> None:
    video = _make_mp4(tmp_path)
    work = tmp_path / "work"

    transcript, path = resolve_transcript(
        video,
        work_dir=work,
        allow_fallback_asr=True,
        model_factory=lambda: _FakeModel(),
    )

    assert transcript.origin == "fallback_asr"
    assert path == (work / "source_edited_transcript.json").resolve()
    assert path.is_file()
    loaded = read_json_model(path, EditedTranscript)
    assert loaded == transcript
    assert len(transcript.sentences) == 1
    assert [word.word for word in transcript.sentences[0].words] == [
        "ola",
        "mundo",
    ]
    assert (
        transcript.sentences[0].edited_end_sec
        <= transcript.edited_duration_sec
    )


def test_resolve_transcript_asr_missing_and_no_audio(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    with_audio = _make_mp4(tmp_path)
    monkeypatch.setitem(sys.modules, "faster_whisper", None)
    with pytest.raises(RuntimeError, match="asr_dependency_missing"):
        resolve_transcript(
            with_audio,
            work_dir=tmp_path / "work_a",
            allow_fallback_asr=True,
        )

    silent = _make_mp4(tmp_path, audio=False)
    with pytest.raises(CoreMediaError) as error:
        resolve_transcript(
            silent,
            work_dir=tmp_path / "work_b",
            allow_fallback_asr=True,
            model_factory=lambda: _FakeModel(),
        )
    assert error.value.code == "no_audio_stream"


def test_build_review_html_escapes_and_validates(
    tmp_path: Path,
) -> None:
    project = tmp_path / "project"
    project.mkdir()
    (project / "clip.mp4").write_bytes(b"video")
    (project / "audio.wav").write_bytes(b"audio")
    (project / "image.png").write_bytes(b"image")
    items = [
        ReviewItem(
            asset_id="clip_1",
            kind="video",
            local_path="clip.mp4",
            start_sec=0.0,
            end_sec=5.0,
            title="<script>alert(1)</script>",
            spoken_context="<img onerror=alert(1)>",
            license="CC-BY",
            provider="local",
        ),
        ReviewItem(
            asset_id="audio_1",
            kind="audio",
            local_path="audio.wav",
            start_sec=5.0,
            end_sec=8.0,
            title="Trilha",
        ),
        ReviewItem(
            asset_id="image_1",
            kind="image",
            local_path="image.png",
            start_sec=8.0,
            end_sec=10.0,
            title="Imagem",
        ),
    ]

    output = build_review_html(project, items)
    text = output.read_text(encoding="utf-8")

    assert output.is_file()
    assert "<video" in text
    assert "<audio" in text
    assert "<img" in text
    assert "Copiar Decisões (JSON)" in text
    assert "Aprovar" in text
    assert "Rejeitar" in text
    assert "http://" not in text
    assert "https://" not in text
    assert "<script>alert(1)</script>" not in text
    assert "&lt;script&gt;" in text
    assert "&lt;img onerror" in text

    with pytest.raises(FileNotFoundError, match="asset_missing"):
        build_review_html(
            project,
            [
                ReviewItem(
                    asset_id="missing",
                    kind="video",
                    local_path="missing.mp4",
                    start_sec=0.0,
                    end_sec=1.0,
                )
            ],
        )


def test_build_transcript_check_html(
    tmp_path: Path,
) -> None:
    video = _make_mp4(tmp_path)
    transcript = _transcript(
        video,
        text="ola </script><img onerror=alert(1)>",
    )
    transcript_path = tmp_path / "clip_edited_transcript.json"
    write_json_atomic(transcript_path, transcript)
    output = tmp_path / "transcript_check.html"

    result = build_transcript_check_html(
        video,
        transcript_path,
        output,
    )
    text = result.read_text(encoding="utf-8")

    assert result == output
    assert 'id="player"' in text
    assert 'data-start="0.0"' in text
    assert 'data-end="1.0"' in text
    assert "ola" in text
    assert "</script><img" not in text
    assert "&lt;/script&gt;" in text


def test_cli_health_and_check_transcript(
    tmp_path: Path,
) -> None:
    health = subprocess.run(
        ["uv", "run", "vf-core", "health"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )
    assert health.returncode == 0
    health_payload = json.loads(health.stdout)
    assert health_payload["ok"] is True
    assert health_payload["version"] == "1.0.0"
    assert health_payload["ffmpeg"]

    video = _make_mp4(tmp_path)
    transcript = _transcript(video)
    transcript_path = tmp_path / "clip_edited_transcript.json"
    write_json_atomic(transcript_path, transcript)
    output = tmp_path / "transcript_check.html"

    check = subprocess.run(
        [
            "uv",
            "run",
            "vf-core",
            "check-transcript",
            str(video),
            "--transcript",
            str(transcript_path),
            "--out",
            str(output),
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )
    assert check.returncode == 0
    payload = json.loads(check.stdout)
    assert payload["ok"] is True
    assert payload["sentence_count"] == 1
    assert payload["word_count"] == 1
    assert Path(payload["html_path"]).is_file()
