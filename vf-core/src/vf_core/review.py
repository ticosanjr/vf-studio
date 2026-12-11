"""Static HTML review and transcript-sync check pages."""

from __future__ import annotations

import html
import os
from collections.abc import Sequence
from pathlib import Path
from typing import Any

from .contracts import EditedTranscript, ReviewItem, read_json_model


def _format_clock(seconds: float) -> str:
    total = max(0, int(round(seconds)))
    return f"{total // 60:02d}:{total % 60:02d}"


def _asset_uri(path: Path, base_dir: Path) -> str:
    resolved = path.resolve()
    base = base_dir.resolve()
    try:
        relative = os.path.relpath(resolved, base)
        if not relative.startswith(".." + os.sep) and relative != "..":
            return Path(relative).as_posix()
    except ValueError:
        pass
    return resolved.as_uri()


def _validated_items(
    project_dir: Path,
    items: Sequence[ReviewItem | dict[str, Any]],
) -> list[tuple[ReviewItem, Path]]:
    validated: list[tuple[ReviewItem, Path]] = []
    for raw in items:
        item = ReviewItem.model_validate(raw)
        local = Path(item.local_path)
        if not local.is_absolute():
            local = project_dir / local
        if not local.is_file():
            raise FileNotFoundError(f"asset_missing: {local}")
        validated.append((item, local.resolve()))
    return validated


def _asset_markup(
    item: ReviewItem,
    local_path: Path,
    project_dir: Path,
) -> str:
    uri = html.escape(_asset_uri(local_path, project_dir), quote=True)
    if item.kind == "video":
        return (
            '<video class="asset" controls muted preload="metadata" '
            f'src="{uri}"></video>'
        )
    if item.kind == "audio":
        return (
            '<audio class="asset" controls preload="metadata" '
            f'src="{uri}"></audio>'
        )
    if item.kind == "image":
        return (
            '<img class="asset" loading="lazy" '
            f'alt="{html.escape(item.title or item.asset_id, quote=True)}" '
            f'src="{uri}">'
        )
    return (
        '<div class="asset card">'
        f"{html.escape(item.title or item.asset_id)}"
        "</div>"
    )


def build_review_html(
    project_dir: Path,
    items: Sequence[ReviewItem | dict[str, Any]],
    *,
    output_name: str = "review.html",
    title: str = "VF Studio — Revisão de Assets",
) -> Path:
    base = Path(project_dir).resolve()
    validated = _validated_items(base, items)
    cards: list[str] = []
    for item, local_path in validated:
        clock = (
            f"[{_format_clock(item.start_sec)}–"
            f"{_format_clock(item.end_sec)}]"
        )
        context = (
            f'<p class="context">{html.escape(item.spoken_context)}</p>'
            if item.spoken_context
            else ""
        )
        license_label = " ".join(
            value
            for value in (item.license, item.license_version)
            if value
        ).strip()
        metadata = " · ".join(
            value
            for value in (item.creator, license_label, item.provider)
            if value
        )
        source_link = ""
        if item.source_url:
            source_href = html.escape(item.source_url, quote=True)
            source_link = (
                '<p class="source"><a href="'
                f'{source_href}" target="_blank" rel="noopener">'
                f"{html.escape(item.source_url)}</a></p>"
            )
        asset_id = html.escape(item.asset_id, quote=True)
        cards.append(
            '<article class="item" '
            f'data-asset-id="{asset_id}">'
            f"{_asset_markup(item, local_path, base)}"
            f'<div class="badge">{clock}</div>'
            f"<h2>{html.escape(item.title or item.asset_id)}</h2>"
            f"{context}"
            f'<p class="meta">{html.escape(metadata)}</p>'
            f"{source_link}"
            f'<p class="note">{html.escape(item.note)}</p>'
            '<div class="actions">'
            f'<button type="button" data-decision="approve" '
            f'data-asset-id="{asset_id}">Aprovar</button>'
            f'<button type="button" data-decision="reject" '
            f'data-asset-id="{asset_id}">Rejeitar</button>'
            "</div>"
            "</article>"
        )

    document = f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<style>
body {{ font-family: system-ui, sans-serif; margin: 0; background: #f5f5f4; color: #1c1917; }}
header {{ padding: 24px; background: #1c1917; color: #fafaf9; }}
main {{
  display: grid; gap: 16px; padding: 24px;
  grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
}}
.item {{ background: white; border-radius: 12px; padding: 14px; box-shadow: 0 2px 10px #0001; }}
.asset {{
  width: 100%; max-height: 260px; object-fit: contain;
  background: #e7e5e4; border-radius: 8px;
}}
.card {{ min-height: 120px; display: grid; place-items: center; font-size: 24px; }}
.badge {{ font-variant-numeric: tabular-nums; color: #57534e; margin-top: 8px; }}
h2 {{ font-size: 17px; margin: 8px 0; }}
.context, .note, .meta, .source {{ color: #57534e; font-size: 14px; }}
.source a {{ color: #2563eb; word-break: break-all; }}
.actions {{ display: flex; gap: 8px; }}
button {{ border: 0; border-radius: 8px; padding: 8px 14px; cursor: pointer; }}
[data-decision="approve"] {{ background: #dcfce7; color: #166534; }}
[data-decision="reject"] {{ background: #fee2e2; color: #991b1b; }}
.item.approved {{ outline: 3px solid #16a34a; }}
.item.rejected {{ outline: 3px solid #dc2626; }}
#copy-decisions {{ background: #1c1917; color: white; }}
#decision-fallback {{ width: 100%; min-height: 100px; margin-top: 12px; }}
</style>
</head>
<body>
<header>
<h1>{html.escape(title)}</h1>
<button id="copy-decisions" type="button">Copiar Decisões (JSON)</button>
<textarea id="decision-fallback" hidden></textarea>
</header>
<main>
{"".join(cards)}
</main>
<script>
const decisions = {{ approved: [], rejected: [] }};
function setDecision(assetId, decision) {{
  decisions.approved = decisions.approved.filter((id) => id !== assetId);
  decisions.rejected = decisions.rejected.filter((id) => id !== assetId);
  decisions[decision].push(assetId);
  const item = document.querySelector('[data-asset-id="' + assetId + '"]');
  if (item) {{
    item.classList.toggle('approved', decision === 'approved');
    item.classList.toggle('rejected', decision === 'rejected');
  }}
}}
document.querySelectorAll('[data-decision]').forEach((button) => {{
  button.addEventListener('click', () => {{
    const decision = button.dataset.decision === 'approve'
      ? 'approved' : 'rejected';
    setDecision(button.dataset.assetId, decision);
  }});
}});
document.getElementById('copy-decisions').addEventListener('click', async () => {{
  const payload = JSON.stringify(decisions, null, 2);
  try {{
    await navigator.clipboard.writeText(payload);
  }} catch (error) {{
    const fallback = document.getElementById('decision-fallback');
    fallback.value = payload;
    fallback.hidden = false;
    fallback.focus();
    fallback.select();
  }}
}});
</script>
</body>
</html>
"""
    output = base / output_name
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(document, encoding="utf-8")
    return output


def build_transcript_check_html(
    video_path: Path,
    transcript_path: Path,
    output_html: Path,
) -> Path:
    video = Path(video_path)
    if not video.is_file():
        raise FileNotFoundError("video_not_found")
    transcript = read_json_model(
        Path(transcript_path),
        EditedTranscript,
    )
    output = Path(output_html)
    output.parent.mkdir(parents=True, exist_ok=True)
    video_uri = html.escape(
        _asset_uri(video, output.parent),
        quote=True,
    )
    rows: list[str] = []
    for sentence in transcript.sentences:
        clock = _format_clock(sentence.edited_start_sec)
        words = " ".join(
            '<span class="word" '
            f'data-start="{word.edited_start_sec}" '
            f'data-end="{word.edited_end_sec}">'
            f"{html.escape(word.word)}</span>"
            for word in sentence.words
        )
        rows.append(
            '<div class="sentence" '
            f'data-start="{sentence.edited_start_sec}" '
            f'data-end="{sentence.edited_end_sec}">'
            f'<button class="sentence-button" type="button" '
            f'data-start="{sentence.edited_start_sec}">'
            f"{clock}</button>"
            f'<span class="sentence-text">'
            f"{html.escape(sentence.text)}</span>"
            f'<div class="words">{words}</div>'
            "</div>"
        )
    document = f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>VF Core — Conferência de Sincronia</title>
<style>
body {{ margin: 0; background: #0c0a09; color: #fafaf9; font-family: system-ui, sans-serif; }}
main {{
  display: grid; gap: 18px; padding: 18px;
  grid-template-columns: minmax(320px, 1fr) minmax(320px, 1fr);
}}
video {{ width: 100%; max-height: 70vh; background: black; border-radius: 10px; }}
.transcript {{ max-height: 78vh; overflow: auto; padding-right: 6px; }}
.sentence {{ border-bottom: 1px solid #292524; padding: 10px 8px; border-radius: 8px; }}
.sentence.active {{ background: #292524; }}
.sentence-button {{
  border: 0; border-radius: 6px; padding: 4px 8px; margin-right: 8px;
  cursor: pointer; background: #44403c; color: white;
  font-variant-numeric: tabular-nums;
}}
.sentence-text {{ font-size: 16px; }}
.words {{ margin-top: 6px; color: #d6d3d1; }}
.word {{ cursor: pointer; padding: 1px 3px; border-radius: 4px; }}
.word.active {{ background: #fbbf24; color: #1c1917; }}
@media (max-width: 800px) {{ main {{ grid-template-columns: 1fr; }} }}
</style>
</head>
<body>
<main>
<div><video id="player" controls preload="metadata" src="{video_uri}"></video></div>
<div class="transcript" id="transcript">
{"".join(rows)}
</div>
</main>
<script>
const player = document.getElementById('player');
const sentences = Array.from(document.querySelectorAll('.sentence'));
const words = Array.from(document.querySelectorAll('.word'));
document.querySelectorAll('[data-start]').forEach((element) => {{
  element.addEventListener('click', () => {{
    player.currentTime = parseFloat(element.dataset.start);
    player.play();
  }});
}});
function updateActive() {{
  const time = player.currentTime;
  sentences.forEach((sentence) => {{
    const start = parseFloat(sentence.dataset.start);
    const end = parseFloat(sentence.dataset.end);
    sentence.classList.toggle('active', time >= start && time <= end);
  }});
  words.forEach((word) => {{
    const start = parseFloat(word.dataset.start);
    const end = parseFloat(word.dataset.end);
    word.classList.toggle('active', time >= start && time <= end);
  }});
}}
player.addEventListener('timeupdate', updateActive);
player.addEventListener('loadedmetadata', updateActive);
</script>
</body>
</html>
"""
    output.write_text(document, encoding="utf-8")
    return output
