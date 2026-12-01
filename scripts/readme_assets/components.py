"""Minimal borderless typographic SVG components for Polar's GitHub profile."""

from __future__ import annotations

import base64
import math
from pathlib import Path

from .draw import hline, logo, rrect, svg, uid
from .text import baseline, measure, text
from .tokens import COL2_X, R_PILL, Theme, W


def _section_header_svg(theme: Theme, title: str, top_pad: float) -> tuple[str, float]:
    y_title = top_pad
    y_rule = y_title + 22
    body = text(title, 13, 600, 0, baseline(y_title, 18, 13, 600, "sans"), theme.ink, "sans")
    body += hline(0, W, y_rule, theme.rule)
    return body, top_pad + 28


def header(
    theme: Theme,
    name: str,
    real_name: str,
    affiliation: str,
    bio: str,
    avatar: Path,
    avatar_mime: str,
) -> str:
    """Minimal borderless profile header with right-aligned circular portrait."""
    H = 108
    av = 76
    cx, cy = W - av / 2, H / 2

    name_base = baseline(8, 36, 30, 600, "sans")
    body = text(name, 30, 600, 0, name_base, theme.ink, "sans")
    name_w = measure(name, 30, 600, "sans")
    body += text(real_name, 15, 400, name_w + 12, name_base, theme.muted, "sans")

    body += text(affiliation, 13.5, 500, 0, baseline(48, 20, 13.5, 500, "sans"), theme.accent, "sans")
    body += text(bio, 13.5, 400, 0, baseline(71, 20, 13.5, 400, "sans"), theme.ink2, "sans")

    avatar_b64 = base64.b64encode(avatar.read_bytes()).decode()
    cid = uid("clip")
    ax, ay = cx - av / 2, cy - av / 2
    body += f'<clipPath id="{cid}"><circle cx="{cx:g}" cy="{cy:g}" r="{av / 2:g}"/></clipPath>'
    body += (
        f'<image x="{ax:g}" y="{ay:g}" width="{av}" height="{av}" clip-path="url(#{cid})" '
        f'preserveAspectRatio="xMidYMid slice" href="data:{avatar_mime};base64,{avatar_b64}"/>'
    )
    body += f'<circle cx="{cx:g}" cy="{cy:g}" r="{av / 2:g}" fill="none" stroke="{theme.rule}" stroke-width="1"/>'
    return svg(W, H, body)


def link_pill(theme: Theme, label: str, icon: str) -> str:
    """Quiet compact navigation pill."""
    h = 26
    tw = measure(label, 12, 500, "sans")
    w = 9 + 12 + 6 + tw + 11
    body = rrect(0, 0, w, h, R_PILL, theme.pill_bg, theme.pill_border)
    body += logo(icon, 9, 7, 12, 12, fg=theme.ink if theme.is_dark else theme.ink2)
    body += text(label, 12, 500, 27, baseline(0, h, 12, 500, "sans"), theme.ink, "sans")
    return svg(w, h, body)


def section_title(theme: Theme, title: str, top_pad: float = 14) -> str:
    """Quiet typographic section header with a single hairline rule."""
    body, H = _section_header_svg(theme, title, top_pad)
    return svg(W, H, body)


def work_row(theme: Theme, title: str, summary: str, meta: str) -> str:
    """Borderless single-line work entry aligned to the shared column grid."""
    H = 28
    base_sans = baseline(0, H, 13.5, 600, "sans")
    body = text(title, 13.5, 600, 0, base_sans, theme.ink, "sans")
    body += text(summary, 13, 400, COL2_X, baseline(0, H, 13, 400, "sans"), theme.ink2, "sans")
    mw = measure(meta, 11.5, 400, "mono")
    body += text(meta, 11.5, 400, W - mw, baseline(0, H, 11.5, 400, "mono"), theme.muted, "mono")
    return svg(W, H, body)


def honors_block(theme: Theme, title: str, items: list[tuple[str, str, str]], top_pad: float = 14) -> str:
    """Section header plus clean borderless rows for awards."""
    body, start_y = _section_header_svg(theme, title, top_pad)
    row_pitch = 32
    y = start_y + 2
    for award, venue, year in items:
        body += text(award, 13.5, 500, 0, baseline(y, 28, 13.5, 500, "sans"), theme.ink, "sans")
        body += text(venue, 13, 400, COL2_X, baseline(y, 28, 13, 400, "sans"), theme.ink2, "sans")
        yw = measure(year, 11.5, 400, "mono")
        body += text(year, 11.5, 400, W - yw, baseline(y, 28, 11.5, 400, "mono"), theme.muted, "mono")
        y += row_pitch
    return svg(W, y - 4, body)


def stack_block(theme: Theme, title: str, tools: list[tuple[str, str]], top_pad: float = 14) -> str:
    """Section header plus wrapped minimal tool pills."""
    body, start_y = _section_header_svg(theme, title, top_pad)
    pill_h, gap = 26, 7
    x, row = 0.0, 0
    y0 = start_y + 4
    placed: list[tuple[float, int, str, str, float]] = []

    for label, icon in tools:
        tw = measure(label, 12, 500, "sans")
        pw = 9 + 13 + 6 + tw + 11
        if x + pw > W and x > 0:
            x = 0.0
            row += 1
        placed.append((x, row, label, icon, pw))
        x += pw + gap

    for px, prow, label, icon, pw in placed:
        py = y0 + prow * (pill_h + gap)
        body += rrect(px, py, pw, pill_h, R_PILL, theme.pill_bg, theme.pill_border)
        body += logo(icon, px + 9, py + 6.5, 13, 13, fg=theme.ink if theme.is_dark else None)
        body += text(label, 12, 500, px + 28, baseline(py, pill_h, 12, 500, "sans"), theme.ink, "sans")

    rows_n = row + 1
    H = math.ceil(y0 + rows_n * pill_h + (rows_n - 1) * gap + 4)
    return svg(W, H, body)
