"""Academic editorial SVG components for Polar's GitHub profile."""

from __future__ import annotations

import base64
import math
from pathlib import Path

from .draw import clipped, hline, logo, ne_arrow, polar_reticle, rrect, svg, uid, vline
from .text import baseline, measure, paragraph, text, wrap
from .tokens import R_CARD, R_CHIP, R_TAG, Theme, W


def header_dossier(
    theme: Theme,
    eyebrow_l: str,
    eyebrow_r: str,
    name: str,
    real_name: str,
    role: str,
    bio: str,
    meta_items: list[tuple[str, str]],
    avatar: Path,
    avatar_mime: str,
) -> str:
    pad_x, bar_h, av = 30, 34, 122
    cx = W - 104
    col_w = cx - av / 2 - 36 - pad_x

    name_lh = 48.0
    role_lh = 20.0
    bio_lines = wrap(bio, 13, 400, col_w, "sans")
    bio_h = 13 * 1.6 * len(bio_lines)
    meta_h = 38.0

    y_name = bar_h + 20
    y_role = y_name + name_lh + 4
    y_bio = y_role + role_lh + 8
    y_meta = y_bio + bio_h + 14
    H = max(bar_h + 196, math.ceil(y_meta + meta_h + 18))

    bg = rrect(0, 0, W, H, R_CARD, theme.paper)
    bg += f'<rect x="0" y="0" width="{W}" height="{bar_h}" fill="{theme.mint_wash}"/>'
    bg += f'<rect x="0" y="0" width="{W}" height="2.5" fill="{theme.top_rule}"/>'
    bg += hline(0, W, bar_h, theme.rule)
    body = clipped(W, H, R_CARD, bg)

    # Top institutional bar
    body += text(eyebrow_l, 10.5, 600, pad_x, baseline(2.5, bar_h - 2.5, 10.5, 600, "mono"), theme.accent, "mono")
    ew_r = measure(eyebrow_r, 10.5, 500, "mono")
    body += text(eyebrow_r, 10.5, 500, W - pad_x - ew_r, baseline(2.5, bar_h - 2.5, 10.5, 500, "mono"), theme.muted, "mono")

    # Name + Real Name on shared baseline
    name_base = baseline(y_name, name_lh, 46, 700, "serif")
    body += text(name, 46, 700, pad_x - 2, name_base, theme.ink, "serif")
    name_w = measure(name, 46, 700, "serif")
    sep_x = pad_x - 2 + name_w + 14
    body += vline(sep_x, name_base - 15, name_base + 1, theme.rule)
    body += text(real_name, 16.5, 500, sep_x + 14, name_base, theme.muted, "sans")

    # Role + Bio
    body += text(role, 13.5, 600, pad_x, baseline(y_role, role_lh, 13.5, 600, "sans"), theme.accent, "sans")
    bio_svg, _ = paragraph(bio, 13, 400, pad_x, y_bio, col_w, 1.6, theme.ink2, "sans")
    body += bio_svg

    # 3-column ruled metadata strip
    body += hline(pad_x, pad_x + col_w, y_meta, theme.rule_subtle)
    col_step = col_w / len(meta_items)
    for i, (k, v) in enumerate(meta_items):
        mx = pad_x + i * col_step
        if i > 0:
            body += vline(mx, y_meta + 7, y_meta + meta_h, theme.rule_subtle)
            mx += 14
        body += text(k, 9.5, 600, mx, baseline(y_meta + 6, 13, 9.5, 600, "mono"), theme.muted, "mono")
        body += text(v, 12.5, 600, mx, baseline(y_meta + 20, 17, 12.5, 600, "sans"), theme.ink, "sans")

    # Right portrait + scientific polar reticle
    cy = bar_h + (H - bar_h) / 2
    body += polar_reticle(cx, cy, av / 2, theme.reticle, theme.accent)
    avatar_b64 = base64.b64encode(avatar.read_bytes()).decode()
    cid = uid("clip")
    ax, ay = cx - av / 2, cy - av / 2
    body += f'<clipPath id="{cid}"><circle cx="{cx:g}" cy="{cy:g}" r="{av / 2:g}"/></clipPath>'
    body += (
        f'<image x="{ax:g}" y="{ay:g}" width="{av}" height="{av}" clip-path="url(#{cid})" '
        f'preserveAspectRatio="xMidYMid slice" href="data:{avatar_mime};base64,{avatar_b64}"/>'
    )
    body += f'<circle cx="{cx:g}" cy="{cy:g}" r="{av / 2:g}" fill="none" stroke="{theme.rule}" stroke-width="1.2"/>'

    body += rrect(0, 0, W, H, R_CARD, "none", theme.rule)
    return svg(W, H, body)


def nav_tab(theme: Theme, label: str, icon: str, primary: bool = False) -> str:
    h = 28
    tw = measure(label, 12, 600, "sans")
    w = 11 + 13 + 7 + tw + 7 + 7 + 11
    if primary:
        body = rrect(0, 0, w, h, R_CHIP, theme.primary_bg, theme.primary_border)
        fg = theme.primary_fg
        arrow_c = theme.primary_fg
    else:
        body = rrect(0, 0, w, h, R_CHIP, theme.paper, theme.rule)
        fg = theme.ink
        arrow_c = theme.muted

    body += logo(icon, 11, 7.5, 13, 13, fg=fg if (primary or theme.is_dark) else None)
    body += text(label, 12, 600, 31, baseline(0, h, 12, 600, "sans"), fg, "sans")
    body += ne_arrow(31 + tw + 7, 10.5, 7, arrow_c, 1.35)
    return svg(w, h, body)


def _measure_pillars_rows(rows: list[tuple[str, str, str]], width: float) -> tuple[list[tuple[str, str, list[str], float]], float]:
    max_w = width - 46 - 18
    measured: list[tuple[str, str, list[str], float]] = []
    body_h = 0.0
    for roman, heading, detail in rows:
        d_lines = wrap(detail, 12, 400, max_w, "sans")
        rh = 18 + 3 + len(d_lines) * (12 * 1.45)
        measured.append((roman, heading, d_lines, rh))
        body_h += rh
    return measured, body_h


def _measure_honors_rows(rows: list[tuple[str, str, str]], width: float) -> tuple[list[tuple[str, list[str], list[str], float]], float]:
    max_w = width - 82 - 18
    measured: list[tuple[str, list[str], list[str], float]] = []
    body_h = 0.0
    for date, award, venue in rows:
        a_lines = wrap(award, 12.5, 600, max_w, "sans")
        v_lines = wrap(venue, 11.5, 400, max_w, "sans")
        rh = len(a_lines) * (12.5 * 1.35) + 3 + len(v_lines) * (11.5 * 1.4)
        measured.append((date, a_lines, v_lines, rh))
        body_h += rh
    return measured, body_h


def overview_pair(
    theme: Theme,
    pillars: list[tuple[str, str, str]],
    honors: list[tuple[str, str, str]],
    width: float,
) -> tuple[str, str]:
    hdr_h = 40
    min_row_pad = 13

    p_rows, p_body_h = _measure_pillars_rows(pillars, width)
    h_rows, h_body_h = _measure_honors_rows(honors, width)

    p_natural = hdr_h + p_body_h + len(pillars) * 2 * min_row_pad
    h_natural = hdr_h + h_body_h + len(honors) * 2 * min_row_pad
    H = math.ceil(max(p_natural, h_natural))

    def card_shell(idx: str, title: str) -> str:
        bg = rrect(0, 0, width, H, R_CARD, theme.paper)
        bg += f'<rect x="0" y="0" width="{width:g}" height="{hdr_h}" fill="{theme.mint_wash}"/>'
        bg += f'<rect x="0" y="0" width="{width:g}" height="2" fill="{theme.top_rule}"/>'
        bg += hline(0, width, hdr_h, theme.rule)
        s = clipped(width, H, R_CARD, bg)
        s += text(idx, 11, 600, 18, baseline(2, hdr_h - 2, 11, 600, "mono"), theme.accent, "mono")
        s += text(title, 17, 600, 44, baseline(2, hdr_h - 2, 17, 600, "serif"), theme.ink, "serif")
        s += ne_arrow(width - 25, 16, 8, theme.muted, 1.3)
        return s

    # Build Pillars SVG
    sp = card_shell("01", "Research Areas")
    p_pad = (H - hdr_h - p_body_h) / (2 * len(p_rows))
    y = float(hdr_h)
    for i, (roman, heading, d_lines, rh) in enumerate(p_rows):
        if i > 0:
            sp += hline(18, width - 18, y, theme.rule_subtle)
        cy = y + p_pad
        sp += text(roman, 11, 600, 18, baseline(cy, 18, 11, 600, "mono"), theme.accent, "mono")
        sp += text(heading, 13, 600, 46, baseline(cy, 18, 13, 600, "sans"), theme.ink, "sans")
        dy = cy + 18 + 3
        for li, line in enumerate(d_lines):
            sp += text(line, 12, 400, 46, baseline(dy + li * 12 * 1.45, 12 * 1.45, 12, 400, "sans"), theme.ink2, "sans")
        y += rh + 2 * p_pad
    sp += rrect(0, 0, width, H, R_CARD, "none", theme.rule)

    # Build Honors SVG
    sh = card_shell("02", "Selected Honors")
    h_pad = (H - hdr_h - h_body_h) / (2 * len(h_rows))
    y = float(hdr_h)
    for i, (date, a_lines, v_lines, rh) in enumerate(h_rows):
        if i > 0:
            sh += hline(18, width - 18, y, theme.rule_subtle)
        cy = y + h_pad
        sh += text(date, 11, 600, 18, baseline(cy, 12.5 * 1.35, 11, 600, "mono"), theme.accent, "mono")
        for li, line in enumerate(a_lines):
            sh += text(line, 12.5, 600, 82, baseline(cy + li * 12.5 * 1.35, 12.5 * 1.35, 12.5, 600, "sans"), theme.ink, "sans")
        vy = cy + len(a_lines) * (12.5 * 1.35) + 3
        for li, line in enumerate(v_lines):
            sh += text(line, 11.5, 400, 82, baseline(vy + li * 11.5 * 1.4, 11.5 * 1.4, 11.5, 400, "sans"), theme.muted, "sans")
        y += rh + 2 * h_pad
    sh += rrect(0, 0, width, H, R_CARD, "none", theme.rule)

    return svg(width, H, sp), svg(width, H, sh)


def section_header(theme: Theme, index_str: str, title: str, right_note: str) -> str:
    H = 44
    body = f'<rect x="0" y="0" width="{W}" height="2" fill="{theme.top_rule}"/>'
    body += hline(0, W, H - 1, theme.rule)
    body += text(index_str, 11.5, 600, 4, baseline(4, H - 6, 11.5, 600, "mono"), theme.accent, "mono")
    body += text(title, 19, 600, 34, baseline(4, H - 6, 19, 600, "serif"), theme.ink, "serif")
    rw = measure(right_note, 10.5, 500, "mono")
    body += text(right_note, 10.5, 500, W - 4 - rw, baseline(4, H - 6, 10.5, 500, "mono"), theme.muted, "mono")
    return svg(W, H, body)


def work_tag(theme: Theme, label: str, is_software: bool = False) -> str:
    h = 22
    tw = measure(label, 10.5, 600, "mono")
    w = 9 + tw + 9
    fill = theme.mint_tint if is_software else theme.paper
    fg = theme.accent if is_software else theme.ink2
    body = rrect(0, 0, w, h, R_TAG, fill, theme.rule)
    body += text(label, 10.5, 600, 9, baseline(0, h, 10.5, 600, "mono"), fg, "mono")
    return svg(w, h, body)


def stack_matrix(
    theme: Theme,
    index_str: str,
    title: str,
    right_note: str,
    domains: list[tuple[str, str, str, list[tuple[str, str]]]],
) -> str:
    hdr_h, side_w, pad, gap = 42, 224, 16, 7
    chip_h = 28
    chips_x = side_w + pad
    max_x = W - pad - 1

    layout_rows: list[tuple[str, str, list[str], list[tuple[float, int, str, str, float]], float]] = []
    total_body_h = 0.0
    for code, d_title, d_scope, chips in domains:
        placed: list[tuple[float, int, str, str, float]] = []
        x, row = chips_x, 0
        for label, icon in chips:
            tw = measure(label, 12.5, 500, "sans")
            w = 9 + 14 + 7 + tw + 11
            if x + w > max_x and x > chips_x:
                x, row = chips_x, row + 1
            placed.append((x, row, label, icon, w))
            x += w + gap
        rows_n = row + 1
        chips_h = pad + rows_n * chip_h + (rows_n - 1) * gap + pad

        scope_lines = wrap(d_scope, 11.5, 400, side_w - 2 * pad, "sans")
        side_h = pad + 14 + 4 + 18 + 3 + len(scope_lines) * (11.5 * 1.45) + pad
        rh = math.ceil(max(chips_h, side_h))
        layout_rows.append((code, d_title, scope_lines, placed, rh))
        total_body_h += rh

    H = hdr_h + total_body_h
    bg = rrect(0, 0, W, H, R_CARD, theme.paper)
    bg += f'<rect x="0" y="0" width="{W}" height="{hdr_h}" fill="{theme.mint_wash}"/>'
    bg += f'<rect x="0" y="{hdr_h}" width="{side_w}" height="{total_body_h:g}" fill="{theme.mint_wash}" opacity="0.55"/>'
    bg += f'<rect x="0" y="0" width="{W}" height="2" fill="{theme.top_rule}"/>'
    bg += hline(0, W, hdr_h, theme.rule)
    bg += vline(side_w, hdr_h, H, theme.rule)
    body = clipped(W, H, R_CARD, bg)

    # Header bar text
    body += text(index_str, 11, 600, 18, baseline(2, hdr_h - 2, 11, 600, "mono"), theme.accent, "mono")
    body += text(title, 17.5, 600, 46, baseline(2, hdr_h - 2, 17.5, 600, "serif"), theme.ink, "serif")
    rw = measure(right_note, 10.5, 500, "mono")
    body += text(right_note, 10.5, 500, W - 18 - rw, baseline(2, hdr_h - 2, 10.5, 500, "mono"), theme.muted, "mono")

    # Domain rows
    y = float(hdr_h)
    for i, (code, d_title, scope_lines, placed, rh) in enumerate(layout_rows):
        if i > 0:
            body += hline(0, W, y, theme.rule)
        sy = y + pad
        body += text(code, 10.5, 600, pad, baseline(sy, 14, 10.5, 600, "mono"), theme.accent, "mono")
        sy += 14 + 4
        body += text(d_title, 14, 600, pad, baseline(sy, 18, 14, 600, "sans"), theme.ink, "sans")
        sy += 18 + 3
        for li, line in enumerate(scope_lines):
            body += text(line, 11.5, 400, pad, baseline(sy + li * 11.5 * 1.45, 11.5 * 1.45, 11.5, 400, "sans"), theme.muted, "sans")

        for cx, crow, label, icon, cw in placed:
            cy = y + pad + crow * (chip_h + gap)
            body += rrect(cx, cy, cw, chip_h, R_CHIP, theme.cell, theme.rule)
            body += logo(icon, cx + 9, cy + 7, 14, 14, fg=theme.ink if theme.is_dark else None)
            body += text(label, 12.5, 500, cx + 30, baseline(cy, chip_h, 12.5, 500, "sans"), theme.ink, "sans")
        y += rh

    body += rrect(0, 0, W, H, R_CARD, "none", theme.rule)
    return svg(W, H, body)


def colophon(theme: Theme, left_text: str, right_text: str) -> str:
    H = 34
    body = hline(0, W, 0.5, theme.rule)
    body += f'<polygon points="8,14 13,19 8,24 3,19" fill="none" stroke="{theme.accent}" stroke-width="1.15"/>'
    body += text(left_text, 10.5, 500, 22, baseline(6, H - 8, 10.5, 500, "mono"), theme.muted, "mono")
    rw = measure(right_text, 10.5, 500, "mono")
    body += text(right_text, 10.5, 500, W - 4 - rw, baseline(6, H - 8, 10.5, 500, "mono"), theme.muted, "mono")
    return svg(W, H, body)
