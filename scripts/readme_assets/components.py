"""README SVG building blocks for Polar's profile."""

from __future__ import annotations

import base64
import math
from pathlib import Path

from .draw import clipped, logo, mark, pill, rrect, star, svg, uid
from .text import baseline, measure, paragraph, text, wrap
from .tokens import R_HERO, R_INSET, R_PANEL, Theme, W

_SIGNATURE = (
    ("star", "mint"),
    ("hex", "glacier"),
    ("octa", "ice"),
    ("orbit", "aurora"),
)


def signature(theme: Theme) -> str:
    body = "".join(
        mark(kind, 7 + i * 18, 7, 12, theme.sections[pal].shape)
        for i, (kind, pal) in enumerate(_SIGNATURE)
    )
    return svg(68, 14, body)


def link_button(theme: Theme, label: str, icon: str, primary: bool) -> str:
    h = 32
    size = 13.5 if primary else 12.5
    tw = measure(label, size, 700)
    w = 16 + 14 + 7 + tw + 16
    if primary:
        body = pill(0, 0, w, h, theme.primary_btn_bg, theme.primary_btn_border)
        fg = theme.primary_btn_fg
    else:
        body = pill(0, 0, w, h, theme.surface, theme.rule)
        fg = theme.ink
    body += logo(icon, 16, 9, 14, 14, fg=fg if (primary or theme.is_dark) else None)
    body += text(label, size, 700, 37, baseline(0, h, size, 700), fg)
    return svg(w, h, body)


def footer_link(theme: Theme, label: str, icon: str) -> str:
    h = 33
    tw = measure(label, 13, 700)
    w = 10 + 13 + 6 + tw + 10
    fg = theme.ink
    body = logo(icon, 10, 10, 13, 13, fg=fg if theme.is_dark else None)
    body += text(label, 13, 700, 29, baseline(0, h, 13, 700), fg)
    return svg(w, h, body)


def badge_chip(theme: Theme, label: str, icon: str, palette_key: str) -> str:
    h = 25
    size = 12.5
    tw = measure(label, size, 700)
    w = 9 + 13 + 6 + tw + 11
    sec = theme.sections[palette_key]
    body = pill(0, 0, w, h, sec.bg, sec.border)
    body += logo(icon, 9, 6, 13, 13, fg=theme.ink if theme.is_dark else None)
    body += text(label, size, 700, 28, baseline(0, h, size, 700), theme.ink)
    return svg(w, h, body)


def hero(
    theme: Theme,
    name: str,
    role: str,
    intro: str,
    badges: list[tuple[str, str]],
    avatar: Path,
    avatar_mime: str,
) -> str:
    pad, av = 40, 196
    col_w = W - pad - av - 48 - pad

    name_lh = 96 * 0.85
    role_lh = 19 * 1.35
    intro_lines = wrap(intro, 14, 400, col_w)
    intro_h = 14 * 1.7 * len(intro_lines)
    chip_h = 30
    content_h = name_lh + 10 + role_lh + 10 + intro_h + 18 + chip_h
    H = max(276, math.ceil(content_h + 64))
    top = (H - content_h) / 2

    mint_sec = theme.sections["mint"]
    bg_content = rrect(0, 0, W, H, R_HERO, theme.hero_bg)
    bg_content += mark(
        "star",
        W - pad - av / 2 + 18,
        H / 2 - 14,
        250,
        mint_sec.shape,
        rotate=12,
        opacity=0.28 if not theme.is_dark else 0.14,
    )
    body = clipped(W, H, R_HERO, bg_content)
    if theme.hero_border:
        body += rrect(0, 0, W, H, R_HERO, "none", theme.hero_border)

    body += text(name, 96, 900, pad - 4, baseline(top, name_lh, 96, 900), theme.ink)
    y = top + name_lh + 10
    body += text(role, 19, 600, pad, baseline(y, role_lh, 19, 600), theme.ink2)
    y += role_lh + 10
    para, _ = paragraph(intro, 14, 400, pad, y, col_w, 1.7, theme.ink)
    body += para
    y += intro_h + 18

    x = pad
    for label, icon in badges:
        tw = measure(label, 12.5, 700)
        w = 12 + 14 + 6 + tw + 14
        body += pill(x, y, w, chip_h, theme.chip_bg, theme.rule if theme.is_dark else None)
        if icon == "star":
            body += star(x + 12 + 7, y + chip_h / 2, 6.2, theme.ink)
        else:
            body += logo(icon, x + 12, y + (chip_h - 14) / 2, 14, 14, fg=theme.ink if theme.is_dark else None)
        body += text(label, 12.5, 700, x + 12 + 14 + 6, baseline(y, chip_h, 12.5, 700), theme.ink)
        x += w + 8

    avatar_b64 = base64.b64encode(avatar.read_bytes()).decode()
    cid = uid("clip")
    ax, ay = W - pad - av, (H - av) / 2
    cx, cy, cr = ax + av / 2, ay + av / 2, av / 2
    body += f'<clipPath id="{cid}"><circle cx="{cx:g}" cy="{cy:g}" r="{cr:g}"/></clipPath>'
    body += (
        f'<image x="{ax:g}" y="{ay:g}" width="{av}" height="{av}" clip-path="url(#{cid})" '
        f'preserveAspectRatio="xMidYMid slice" href="data:{avatar_mime};base64,{avatar_b64}"/>'
    )
    ring_color = theme.rule if theme.is_dark else theme.surface
    body += f'<circle cx="{cx:g}" cy="{cy:g}" r="{cr - 1:g}" fill="none" stroke="{ring_color}" stroke-width="2.5"/>'
    return svg(W, H, body)


def band(theme: Theme, title: str, desc: str, shape_key: str, palette_key: str) -> str:
    H, pad = 126, 28
    sec = theme.sections[palette_key]
    inner = rrect(0, 0, W, H, R_PANEL, sec.bg)
    inner += mark(shape_key, W - 104, 86, 196, sec.shape, rotate=16, opacity=theme.watermark_opacity)
    body = clipped(W, H, R_PANEL, inner)
    if sec.border:
        body += rrect(0.5, 0.5, W - 1, H - 1, R_PANEL - 0.5, "none", sec.border)
    title_lh = 38 * 1.08
    body += text(title, 38, 700, pad - 2, baseline(pad, title_lh, 38, 700), theme.ink)
    body += text(desc, 14, 400, pad, baseline(pad + title_lh + 6, 14 * 1.6, 14, 400), theme.ink2 if theme.is_dark else theme.ink)
    return svg(W, H, body)


def _pillar_bars(theme: Theme, count: int, x: float, y: float) -> str:
    mint_shape = theme.sections["mint"].shape
    return "".join(
        rrect(x + i * 16, y, 12, 12, 3, mint_shape if i < count else theme.rule)
        for i in range(3)
    )


def skills_row(theme: Theme, bars: int, title: str, desc: str, chips: list[tuple[str, str]]) -> str:
    side, pad, gap = 232, 20, 8
    chip_h = 36
    chips_x = side + pad
    max_x = W - pad - 1

    placed: list[tuple[float, int, str, str, float]] = []
    x, row = chips_x, 0
    for name, icon in chips:
        tw = measure(name, 14, 700)
        w = 10 + 18 + 8 + tw + 14
        if x + w > max_x and x > chips_x:
            x, row = chips_x, row + 1
        placed.append((x, row, name, icon, w))
        x += w + gap
    rows = row + 1
    chips_h = pad + rows * chip_h + (rows - 1) * gap + pad

    side_w = side - 2 * pad
    desc_lines = wrap(desc, 13, 400, side_w)
    side_h = pad + 12 + 10 + 18 * 1.25 + 8 + 13 * 1.6 * len(desc_lines) + pad
    H = max(chips_h, side_h)

    mint_sec = theme.sections["mint"]
    body = rrect(0, 0, W, H, R_PANEL, theme.surface)
    body += clipped(W, H, R_PANEL, rrect(0, 0, side, H, 0, mint_sec.bg))
    if theme.card_border:
        body += rrect(0.5, 0.5, W - 1, H - 1, R_PANEL - 0.5, "none", theme.card_border)

    y = pad
    body += _pillar_bars(theme, bars, pad, y)
    y += 12 + 10
    body += text(title, 18, 700, pad, baseline(y, 18 * 1.25, 18, 700), theme.ink)
    y += 18 * 1.25 + 8
    para, _ = paragraph(desc, 13, 400, pad, y, side_w, 1.6, theme.ink2)
    body += para

    for cx, crow, name, icon, cw in placed:
        cy = pad + crow * (chip_h + gap)
        body += pill(cx, cy, cw, chip_h, theme.chip_bg, theme.rule)
        body += logo(icon, cx + 10, cy + 9, 18, 18, fg=theme.ink if theme.is_dark else None)
        body += text(name, 14, 700, cx + 36, baseline(cy, chip_h, 14, 700), theme.ink)
    return svg(W, H, body)


_PANEL_PAD, _PANEL_GAP, _PANEL_TITLE_LH = 20, 12, 32 * 1.25


def panel_height(desc: str, preview_h: float, width: float) -> float:
    desc_h = 14 * 1.7 * len(wrap(desc, 14, 400, width - 2 * _PANEL_PAD - 48))
    return _PANEL_PAD + _PANEL_TITLE_LH + _PANEL_GAP + desc_h + _PANEL_GAP + preview_h + 22


def panel(
    theme: Theme,
    title: str,
    desc: str,
    shape_key: str,
    palette_key: str,
    preview: tuple[str, float],
    width: float,
    H: float,
) -> str:
    pad, gap, title_lh = _PANEL_PAD, _PANEL_GAP, _PANEL_TITLE_LH
    preview_svg, preview_h = preview
    sec = theme.sections[palette_key]

    bg = rrect(0, 0, width, H, R_PANEL, sec.bg)
    bg += mark(shape_key, width + 24 - 55, H + 34 - 55, 114, sec.shape, opacity=theme.watermark_opacity)
    body = clipped(width, H, R_PANEL, bg)
    if sec.border:
        body += rrect(0.5, 0.5, width - 1, H - 1, R_PANEL - 0.5, "none", sec.border)

    body += text(title, 32, 700, pad - 1, baseline(pad, title_lh, 32, 700), theme.ink)
    para, _ = paragraph(desc, 14, 400, pad, pad + title_lh + gap, width - 2 * pad - 48, 1.7, theme.ink)
    body += para
    body += f'<g transform="translate({pad} {H - 22 - preview_h:g})">{preview_svg}</g>'

    btn_bg = theme.chip_bg if theme.is_dark else theme.surface
    body += f'<circle cx="{width - pad - 20:g}" cy="{pad + 20}" r="20" fill="{btn_bg}"/>'
    if theme.is_dark:
        body += f'<circle cx="{width - pad - 20:g}" cy="{pad + 20}" r="19.5" fill="none" stroke="{theme.rule}"/>'
    body += logo("icon-arrow-right", width - pad - 29, pad + 11, 18, 18, fg=theme.ink if theme.is_dark else None)
    return svg(width, H, body)


def honors_preview(theme: Theme, entries: list[tuple[str, str]], width: float) -> tuple[str, float]:
    px, py, row_gap = 14, 12, 7
    size = 12.5
    row_lh = size * 1.5
    date_x = px
    title_x = px + 60
    max_title_w = width - title_x - px
    accent = theme.sections["ice"].accent_ink

    rows_data: list[tuple[str, list[str]]] = []
    total_lines = 0
    for date, title in entries:
        lines = wrap(title, size, 700, max_title_w)
        rows_data.append((date, lines))
        total_lines += len(lines)

    H = py * 2 + total_lines * row_lh + max(0, len(rows_data) - 1) * row_gap
    body = rrect(0, 0, width, H, R_INSET, theme.inset, theme.rule if theme.is_dark else None)

    y = float(py)
    for date, lines in rows_data:
        body += text(date, size, 700, date_x, baseline(y, row_lh, size, 700), accent)
        for i, line in enumerate(lines):
            body += text(line, size, 700, title_x, baseline(y + i * row_lh, row_lh, size, 700), theme.ink)
        y += len(lines) * row_lh + row_gap
    return body, H


def focus_preview(theme: Theme, entries: list[tuple[str, str]], width: float) -> tuple[str, float]:
    px, py, row_gap = 14, 12, 7
    size = 12.5
    row_lh = size * 1.5
    tag_w = 56
    text_x = px + tag_w + 10
    max_text_w = width - text_x - px
    aurora = theme.sections["aurora"]

    rows_data: list[tuple[str, list[str]]] = []
    total_lines = 0
    for tag, desc in entries:
        lines = wrap(desc, size, 600, max_text_w)
        rows_data.append((tag, lines))
        total_lines += len(lines)

    H = py * 2 + total_lines * row_lh + max(0, len(rows_data) - 1) * row_gap
    body = rrect(0, 0, width, H, R_INSET, theme.inset, theme.rule if theme.is_dark else None)

    y = float(py)
    for tag, lines in rows_data:
        tag_h = 20
        tag_y = y + (row_lh - tag_h) / 2
        body += pill(px, tag_y, tag_w, tag_h, aurora.bg, aurora.border)
        tw = measure(tag, 11.5, 700)
        body += text(tag, 11.5, 700, px + (tag_w - tw) / 2, baseline(tag_y, tag_h, 11.5, 700), aurora.accent_ink)
        for i, line in enumerate(lines):
            body += text(line, size, 600, text_x, baseline(y + i * row_lh, row_lh, size, 600), theme.ink)
        y += len(lines) * row_lh + row_gap
    return body, H
