"""Deterministic offline HTML/CSS/JS templates with a virtual clock."""

from __future__ import annotations

import html
import json
import re
from typing import Any

from .models import MotionTemplateKind

_COLOR_RE = re.compile(r"^#[0-9A-Fa-f]{6}$")

_BASE_CSS = """
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body {
  width: 100%; height: 100%;
  background: transparent;
  overflow: hidden;
  font-family: Arial, Helvetica, sans-serif;
  color: #ffffff;
}
.stage { position: relative; width: 100%; height: 100%; }
.card {
  background: rgba(8, 12, 20, 0.82);
  border-radius: 18px;
  padding: 28px 34px;
  box-shadow: 0 12px 40px rgba(0,0,0,0.45);
}
.bottom-left { position: absolute; left: 48px; bottom: 48px; }
.kpi-label { font-size: 22px; letter-spacing: 3px; text-transform: uppercase; opacity: 0.85; }
.kpi-value { font-size: 84px; font-weight: 800; line-height: 1.05; margin-top: 8px; }
.chart-title { font-size: 40px; font-weight: 800; margin-bottom: 24px; }
.chart { position: absolute; left: 64px; top: 64px; width: 62%;
  background: rgba(8, 12, 20, 0.82); border-radius: 18px; padding: 30px 34px; }
.bar-row { display: flex; align-items: center; gap: 16px; margin: 14px 0; }
.bar-label { width: 180px; font-size: 22px; text-align: right; }
.bar-track { flex: 1; height: 26px; background: rgba(255,255,255,0.16);
  border-radius: 13px; overflow: hidden; }
.bar-fill { height: 100%; width: 0%; border-radius: 13px; }
.bar-value { width: 90px; font-size: 22px; font-weight: 700; }
.lower-third { position: absolute; left: 56px; bottom: 64px; display: flex; align-items: stretch; }
.lt-bar { width: 10px; border-radius: 5px; }
.lt-text { background: rgba(8, 12, 20, 0.85); padding: 18px 26px; border-radius: 0 14px 14px 0; }
.lt-name { font-size: 36px; font-weight: 800; }
.lt-role { font-size: 20px; opacity: 0.85; margin-top: 4px; }
.news-card { position: absolute; left: 56px; top: 56px; max-width: 58%; }
.news-source { display: inline-block; font-size: 18px; font-weight: 800;
  letter-spacing: 2px; padding: 8px 14px; border-radius: 8px; color: #111111; }
.news-headline { font-size: 44px; font-weight: 800; line-height: 1.15; margin-top: 16px; }
.kinetic { position: absolute; inset: 0; display: flex; flex-direction: column;
  align-items: center; justify-content: center; text-align: center; }
.kinetic-title { font-size: 96px; font-weight: 900; line-height: 1.05;
  text-shadow: 0 6px 30px rgba(0,0,0,0.55); }
.kinetic-sub { font-size: 32px; margin-top: 18px; opacity: 0.9;
  text-shadow: 0 4px 18px rgba(0,0,0,0.55); }
.callout { position: absolute; max-width: 420px; }
.callout.top_right { top: 48px; right: 48px; }
.callout.top_left { top: 48px; left: 48px; }
.callout.bottom_center { bottom: 48px; left: 50%; }
.callout-badge { display: inline-block; font-size: 16px; font-weight: 800;
  letter-spacing: 2px; padding: 7px 12px; border-radius: 8px; color: #111111; }
.callout-text { font-size: 30px; font-weight: 700; line-height: 1.25; margin-top: 12px; }
"""

_COMMON_JS = """
function __vfClamp01(x) { return Math.max(0, Math.min(1, x)); }
function __vfEaseOut(x) { var v = __vfClamp01(x); return 1 - Math.pow(1 - v, 3); }
function __vfInOut(t, dur) {
  var fade = 0.4;
  var pin = __vfEaseOut(t / fade);
  var pout = __vfEaseOut(Math.max(0, dur - t) / fade);
  return Math.min(pin, pout);
}
"""


def _esc(value: Any) -> str:
    return html.escape(str(value), quote=True)


def _safe_color(value: Any) -> str:
    text = str(value or "")
    return text if _COLOR_RE.match(text) else "#FFD60A"


def _number(value: Any, default: float = 0.0) -> float:
    if isinstance(value, bool):
        return default
    try:
        return float(value)
    except (TypeError, ValueError):
        return default


_PORTRAIT_CSS = """
.stage.portrait .card { max-width: 92%; }
.stage.portrait .bottom-left { left: 4%; right: 4%; bottom: 6%; }
.stage.portrait .kpi-value { font-size: 104px; }
.stage.portrait .chart { left: 4%; right: 4%; top: 5%; width: auto; }
.stage.portrait .bar-label { width: 30%; }
.stage.portrait .bar-value { width: 64px; }
.stage.portrait .lower-third { left: 4%; right: 4%; bottom: 8%; }
.stage.portrait .news-card { left: 4%; top: 5%; max-width: 92%; }
.stage.portrait .news-headline { font-size: 40px; }
.stage.portrait .kinetic { padding: 0 6%; }
.stage.portrait .kinetic-title { font-size: 68px; }
.stage.portrait .kinetic-sub { font-size: 28px; }
.stage.portrait .callout { max-width: 72%; }
.stage.portrait .callout.top_right { top: 4%; right: 4%; }
.stage.portrait .callout.top_left { top: 4%; left: 4%; }
.stage.portrait .callout.bottom_center { bottom: 6%; left: 50%; }
"""


def _document(
    body: str,
    script: str,
    *,
    width: int = 1920,
    height: int = 1080,
) -> str:
    portrait = height > width
    stage_class = "stage portrait" if portrait else "stage"
    extra_css = _PORTRAIT_CSS if portrait else ""
    return (
        "<!doctype html>\n<html><head><meta charset=\"utf-8\">"
        "<style>" + _BASE_CSS + extra_css + "</style></head><body>"
        f"<div class=\"{stage_class}\">" + body + "</div>"
        "<script>" + _COMMON_JS + script + "</script>"
        "</body></html>"
    )


def _kpi_counter(params: dict[str, Any]) -> tuple[str, str]:
    value_from = _number(params.get("value_from"), 0.0)
    value_to = _number(params.get("value_to"), 0.0)
    accent = _safe_color(params.get("accent_color"))
    decimals = 0 if float(value_to).is_integer() else 2
    body = (
        '<div class="card bottom-left" id="kpiCard">'
        '<div class="kpi-label" style="color:' + accent + '">'
        + _esc(params.get("label", "")) + "</div>"
        '<div class="kpi-value" style="color:' + accent + '" id="kpiValue"></div>'
        "</div>"
    )
    script = (
        "const FROM=" + json.dumps(value_from)
        + ",TO=" + json.dumps(value_to)
        + ",DEC=" + json.dumps(decimals)
        + ",PRE=" + json.dumps(str(params.get("prefix", "")))
        + ",SUF=" + json.dumps(str(params.get("suffix", ""))) + ";\n"
        + "window.__vfSetTime = function(t) {"
        + "var p = __vfEaseOut(t / 1.4);"
        + "var v = FROM + (TO - FROM) * p;"
        + "var el = document.getElementById('kpiValue');"
        + "if (el) { el.textContent = PRE + v.toFixed(DEC) + SUF; }"
        + "var card = document.getElementById('kpiCard');"
        + "if (card) { card.style.opacity = String(p);"
        + "card.style.transform = 'translateY(' + ((1-p)*18) + 'px)'; }"
        + "};"
    )
    return body, script


def _bar_chart(params: dict[str, Any]) -> tuple[str, str]:
    bars = params.get("bars")
    if not isinstance(bars, list) or not bars:
        raise ValueError("invalid_template_param:bar_chart:bars")
    cleaned: list[dict[str, Any]] = []
    maximum = 0.0
    for bar in bars:
        if not isinstance(bar, dict):
            raise ValueError("invalid_template_param:bar_chart:bars")
        value = _number(bar.get("value"), 0.0)
        maximum = max(maximum, abs(value))
        cleaned.append(
            {
                "label": _esc(bar.get("label", "")),
                "value": value,
                "color": _safe_color(bar.get("color")),
            }
        )
    rows = ""
    for index, bar in enumerate(cleaned):
        pct = (abs(bar["value"]) / maximum * 100.0) if maximum > 0 else 0.0
        rows += (
            '<div class="bar-row"><div class="bar-label">'
            + bar["label"]
            + '</div><div class="bar-track"><div class="bar-fill" id="bar'
            + str(index)
            + '" style="background:'
            + bar["color"]
            + '"></div></div><div class="bar-value">'
            + _esc(bar["value"])
            + "</div></div>"
        )
        bar["pct"] = pct
    body = (
        '<div class="chart"><div class="chart-title">'
        + _esc(params.get("title", ""))
        + "</div>" + rows + "</div>"
    )
    script = (
        "const PCTS=" + json.dumps([bar["pct"] for bar in cleaned]) + ";\n"
        + "window.__vfSetTime = function(t) {"
        + "for (var i = 0; i < PCTS.length; i++) {"
        + "var p = __vfEaseOut((t - i * 0.15) / 0.9);"
        + "var el = document.getElementById('bar' + i);"
        + "if (el) { el.style.width = (PCTS[i] * p) + '%'; }"
        + "}};"
    )
    return body, script


def _lower_third(params: dict[str, Any], duration: float) -> tuple[str, str]:
    accent = _safe_color(params.get("accent_color"))
    body = (
        '<div class="lower-third" id="lt">'
        '<div class="lt-bar" style="background:' + accent + '"></div>'
        '<div class="lt-text"><div class="lt-name">'
        + _esc(params.get("name", ""))
        + '</div><div class="lt-role" style="color:' + accent + '">'
        + _esc(params.get("role", ""))
        + "</div></div></div>"
    )
    script = (
        "const DUR=" + json.dumps(float(duration)) + ";\n"
        + "window.__vfSetTime = function(t) {"
        + "var p = __vfInOut(t, DUR);"
        + "var el = document.getElementById('lt');"
        + "if (el) { el.style.opacity = String(p);"
        + "el.style.transform = 'translateX(' + ((1-p)*-36) + 'px)'; }"
        + "};"
    )
    return body, script


def _news_card(params: dict[str, Any]) -> tuple[str, str]:
    accent = _safe_color(params.get("accent_color"))
    body = (
        '<div class="card news-card" id="news">'
        '<span class="news-source" style="background:' + accent + '">'
        + _esc(params.get("source", ""))
        + '</span><div class="news-headline">'
        + _esc(params.get("headline", ""))
        + ' <span style="color:' + accent + '">'
        + _esc(params.get("highlight", ""))
        + "</span></div></div>"
    )
    script = (
        "window.__vfSetTime = function(t) {"
        + "var p = __vfEaseOut(t / 0.55);"
        + "var el = document.getElementById('news');"
        + "if (el) { el.style.opacity = String(p);"
        + "el.style.transform = 'translateX(' + ((1-p)*-48) + 'px)'; }"
        + "};"
    )
    return body, script


def _kinetic_title(params: dict[str, Any]) -> tuple[str, str]:
    accent = _safe_color(params.get("accent_color"))
    body = (
        '<div class="kinetic" id="kinetic">'
        '<div class="kinetic-title" style="color:' + accent + '">'
        + _esc(params.get("title", ""))
        + '</div><div class="kinetic-sub">'
        + _esc(params.get("subtitle", ""))
        + "</div></div>"
    )
    script = (
        "window.__vfSetTime = function(t) {"
        + "var p = __vfEaseOut(t / 0.7);"
        + "var el = document.getElementById('kinetic');"
        + "if (el) { el.style.opacity = String(p);"
        + "el.style.transform = 'scale(' + (0.92 + 0.08 * p) + ')'; }"
        + "};"
    )
    return body, script


def _callout_box(params: dict[str, Any]) -> tuple[str, str]:
    accent = _safe_color(params.get("accent_color"))
    position = str(params.get("position") or "top_right")
    if position not in {"top_right", "top_left", "bottom_center"}:
        position = "top_right"
    body = (
        '<div class="card callout ' + position + '" id="callout">'
        '<span class="callout-badge" style="background:' + accent + '">'
        + _esc(params.get("badge", ""))
        + '</span><div class="callout-text">'
        + _esc(params.get("text", ""))
        + "</div></div>"
    )
    script = (
        "window.__vfSetTime = function(t) {"
        + "var ease = __vfEaseOut(t / 0.5);"
        + "var pop = 0.82 + 0.18 * ease;"
        + "var el = document.getElementById('callout');"
        + "if (el) { el.style.opacity = String(ease);"
        + "el.style.transform = 'scale(' + pop + ')'; }"
        + "};"
    )
    return body, script


def render_template(
    template: MotionTemplateKind,
    params: dict[str, Any] | None = None,
    *,
    width: int = 1920,
    height: int = 1080,
    duration_sec: float = 3.5,
) -> str:
    """Render one deterministic offline HTML template document."""
    values: dict[str, Any] = dict(params or {})
    if template == "kpi_counter":
        body, script = _kpi_counter(values)
    elif template == "bar_chart":
        body, script = _bar_chart(values)
    elif template == "lower_third":
        body, script = _lower_third(values, duration_sec)
    elif template == "news_card":
        body, script = _news_card(values)
    elif template == "kinetic_title":
        body, script = _kinetic_title(values)
    elif template == "callout_box":
        body, script = _callout_box(values)
    else:
        raise ValueError("unknown_motion_template")
    return _document(body, script, width=width, height=height)
