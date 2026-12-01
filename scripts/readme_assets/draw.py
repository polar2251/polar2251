"""SVG primitives: architectural boxes, booktabs rules, polar reticle, and inlined logos."""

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


def vline(x: float, y1: float, y2: float, stroke: str, width: float = 1.0) -> str:
    xc = math.floor(x) + 0.5 if width == 1.0 else x
    return f'<line x1="{xc:g}" y1="{y1:g}" x2="{xc:g}" y2="{y2:g}" stroke="{stroke}" stroke-width="{width:g}"/>'


def clipped(w: float, h: float, r: float, body: str) -> str:
    cid = uid("clip")
    return f'<clipPath id="{cid}">{rrect(0, 0, w, h, r, "#000")}</clipPath><g clip-path="url(#{cid})">{body}</g>'


def ne_arrow(x: float, y: float, size: float, stroke: str, width: float = 1.3) -> str:
    """Explicit northeast arrow vector path (font-independent)."""
    return (
        f'<path d="M{x:g} {y + size:g}L{x + size:g} {y:g}'
        f'M{x + size * 0.28:g} {y:g}H{x + size:g}V{y + size * 0.72:g}" '
        f'fill="none" stroke="{stroke}" stroke-width="{width:g}" stroke-linecap="round" stroke-linejoin="round"/>'
    )


def polar_reticle(cx: float, cy: float, r_avatar: float, stroke: str, accent: str) -> str:
    """Fine scientific polar stereographic + reciprocal-lattice reticle framing the portrait."""
    r_inner = r_avatar + 7
    r_outer = r_avatar + 16
    r_oct = r_avatar + 11.5
    parts: list[str] = [
        f'<circle cx="{cx:g}" cy="{cy:g}" r="{r_outer:g}" fill="none" stroke="{stroke}" stroke-width="0.85" stroke-dasharray="2.5 3.5"/>',
        f'<circle cx="{cx:g}" cy="{cy:g}" r="{r_inner:g}" fill="none" stroke="{stroke}" stroke-width="0.85"/>',
        (
            f'<rect x="{cx - r_oct:g}" y="{cy - r_oct:g}" width="{2 * r_oct:g}" height="{2 * r_oct:g}" '
            f'transform="rotate(45 {cx:g} {cy:g})" fill="none" stroke="{stroke}" stroke-width="0.7" opacity="0.6"/>'
        ),
    ]
    for deg in range(0, 360, 30):
        rad = math.radians(deg)
        is_cardinal = deg % 90 == 0
        r0 = r_avatar + 4
        r1 = r_avatar + (21 if is_cardinal else 10.5)
        x0, y0 = cx + r0 * math.cos(rad), cy + r0 * math.sin(rad)
        x1, y1 = cx + r1 * math.cos(rad), cy + r1 * math.sin(rad)
        parts.append(
            f'<line x1="{x0:.2f}" y1="{y0:.2f}" x2="{x1:.2f}" y2="{y1:.2f}" '
            f'stroke="{stroke}" stroke-width="{0.95 if is_cardinal else 0.75}"/>'
        )
        if is_cardinal:
            parts.append(f'<circle cx="{x1:.2f}" cy="{y1:.2f}" r="1.9" fill="{accent}"/>')
    return "".join(parts)


def _is_dark(hex_: str) -> bool:
    h = hex_.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    r, g, b = (int(h[i : i + 2], 16) for i in (0, 2, 4))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b < 85


def _on_ink(inner: str, fg: str) -> str:
    """Swap dark fills/strokes for foreground `fg`; vivid brand colours stay as they are."""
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
    recolor: dict[str, str] | None = None,
    fg: str | None = None,
    viewbox: str | None = None,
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
    if viewbox:
        attrs["viewBox"] = viewbox
    keep = " ".join(f'{k}="{v}"' for k, v in attrs.items() if k not in _ROOT_ATTR_DROP and not k.startswith("xmlns"))
    prefix = uid("l") + "-"
    for i in set(re.findall(r'\bid="([^"]+)"', inner)):
        inner = re.sub(rf'\bid="{re.escape(i)}"', f'id="{prefix}{i}"', inner)
        inner = inner.replace(f"url(#{i})", f"url(#{prefix}{i})")
        inner = re.sub(rf'href="#{re.escape(i)}"', f'href="#{prefix}{i}"', inner)
    for old, new in (recolor or {}).items():
        inner = inner.replace(old, new)
    if fg:
        inner = _on_ink(inner, fg)
    return f'<svg x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" {keep}>{inner}</svg>'
