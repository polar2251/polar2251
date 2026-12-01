"""Minimal SVG primitives: document wrapper, rounded rects, hairline rules, and inlined logos."""

from __future__ import annotations

import math
import re

from . import LOGOS

_uid = 0


def uid(prefix: str) -> str:
    global _uid
    _uid += 1
    return f"{prefix}{_uid}"


def svg(width: float, height: float, body: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
        f'width="{width:g}" height="{height:g}" viewBox="0 0 {width:g} {height:g}">{body}</svg>\n'
    )


def rrect(x: float, y: float, w: float, h: float, r: float, fill: str, stroke: str | None = None) -> str:
    if stroke and fill != "none":
        return (
            f'<rect x="{x + 0.5:g}" y="{y + 0.5:g}" width="{w - 1:g}" height="{h - 1:g}" '
            f'rx="{max(0, r - 0.5):g}" fill="{fill}" stroke="{stroke}"/>'
        )
    if stroke and fill == "none":
        return (
            f'<rect x="{x + 0.5:g}" y="{y + 0.5:g}" width="{w - 1:g}" height="{h - 1:g}" '
            f'rx="{max(0, r - 0.5):g}" fill="none" stroke="{stroke}"/>'
        )
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r:g}" fill="{fill}"/>'


def hline(x1: float, x2: float, y: float, stroke: str, width: float = 1.0) -> str:
    yc = math.floor(y) + 0.5 if width == 1.0 else y
    return f'<line x1="{x1:g}" y1="{yc:g}" x2="{x2:g}" y2="{yc:g}" stroke="{stroke}" stroke-width="{width:g}"/>'


def _is_dark(hex_: str) -> bool:
    h = hex_.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    r, g, b = (int(h[i : i + 2], 16) for i in (0, 2, 4))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b < 85


def _on_ink(inner: str, fg: str) -> str:
    """Swap dark fills/strokes for foreground `fg`; vivid brand colours stay intact."""
    return re.sub(
        r'(fill|stroke)(="|:)(#[0-9a-fA-F]{3,6})',
        lambda m: f"{m.group(1)}{m.group(2)}{fg if _is_dark(m.group(3)) else m.group(3)}",
        inner,
    )


_ROOT_ATTR_DROP = {"width", "height", "xmlns", "version", "id", "style", "class", "preserveAspectRatio", "overflow"}


def logo(
    name: str,
    x: float,
    y: float,
    w: float,
    h: float,
    fg: str | None = None,
) -> str:
    """Inline scripts/logos/<name>.svg scaled into a box."""
    raw = (LOGOS / f"{name}.svg").read_text(encoding="utf-8")
    raw = re.sub(r"<\?xml[^>]*\?>|<!--.*?-->|<!DOCTYPE[^>]*>", "", raw, flags=re.S)
    m = re.search(r"<svg\b([^>]*)>(.*)</svg>", raw, flags=re.S)
    if not m:
        raise ValueError(f"{name}: not an svg")
    attrs = dict(re.findall(r'([\w:-]+)="([^"]*)"', m.group(1)))
    inner = m.group(2)
    if "viewBox" not in attrs:
        attrs["viewBox"] = f"0 0 {attrs['width']} {attrs['height']}"
    keep = " ".join(f'{k}="{v}"' for k, v in attrs.items() if k not in _ROOT_ATTR_DROP and not k.startswith("xmlns"))
    prefix = uid("l") + "-"
    for i in set(re.findall(r'\bid="([^"]+)"', inner)):
        inner = re.sub(rf'\bid="{re.escape(i)}"', f'id="{prefix}{i}"', inner)
        inner = inner.replace(f"url(#{i})", f"url(#{prefix}{i})")
        inner = re.sub(rf'href="#{re.escape(i)}"', f'href="#{prefix}{i}"', inner)
    if fg:
        inner = _on_ink(inner, fg)
    return f'<svg x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" {keep}>{inner}</svg>'
