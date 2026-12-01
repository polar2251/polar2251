# /// script
# requires-python = ">=3.10"
# dependencies = ["fonttools>=4.53", "uharfbuzz>=0.45"]
# ///
"""Builds Light and Dark SVG assets in assets/ for Polar's README.md.

    uv run scripts/build_assets.py
"""

from __future__ import annotations

import content
from readme_assets import OUT
from readme_assets import components as c
from readme_assets.fetch import cached, detect_image_mime, github_stars
from readme_assets.tokens import DARK, LIGHT, Theme, W


def write(name: str, svg: str) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / name).write_text(svg, encoding="utf-8")
    print(f"  {name}")


def build_theme(theme: Theme, suffix: str, stars: int, avatar_path, avatar_mime: str) -> None:
    badges = [
        ("DI Lab @ PNU", "icon-atom"),
        ("3 Publications", "icon-book"),
        ("MSIT Grand Prize", "icon-trophy"),
    ]
    if stars >= 5:
        badges.append((f"{stars:,} stars", "star"))

    write(
        f"hero{suffix}.svg",
        c.hero(theme, **content.HERO, badges=badges, avatar=avatar_path, avatar_mime=avatar_mime),
    )
    write(f"signature{suffix}.svg", c.signature(theme))

    for stem, label, icon, primary in content.BUTTONS:
        write(f"{stem}{suffix}.svg", c.link_button(theme, label, icon, primary))

    for stem, label, icon in content.FOOTER_LINKS:
        write(f"{stem}{suffix}.svg", c.footer_link(theme, label, icon))

    for stem, label, icon, pal in content.CHIPS:
        write(f"{stem}{suffix}.svg", c.badge_chip(theme, label, icon, pal))

    for stem, title, desc, shape_key, pal in content.BANDS:
        write(f"{stem}{suffix}.svg", c.band(theme, title, desc, shape_key, pal))

    for idx, (bars, title, desc, chips) in enumerate(content.STACK_ROWS, start=1):
        write(f"stack-{idx}{suffix}.svg", c.skills_row(theme, bars, title, desc, chips))

    pw = (W - 8) / 2
    inset_w = pw - 40
    honors_pv = c.honors_preview(theme, content.HONORS, inset_w)
    focus_pv = c.focus_preview(theme, content.FOCUS, inset_w)
    ph = max(
        c.panel_height(content.HONORS_DESC, honors_pv[1], pw),
        c.panel_height(content.FOCUS_DESC, focus_pv[1], pw),
    )
    write(f"panel-honors{suffix}.svg", c.panel(theme, "Honors", content.HONORS_DESC, "star", "ice", honors_pv, pw, ph))
    write(
        f"panel-focus{suffix}.svg",
        c.panel(theme, "Research Focus", content.FOCUS_DESC, "orbit", "aurora", focus_pv, pw, ph),
    )


def main() -> None:
    try:
        total, repo_count, _ = github_stars(content.USER)
    except Exception as exc:
        print(f"warning: github_stars fallback ({exc})")
        total, repo_count = 0, 1

    avatar_path = cached(f"https://github.com/{content.USER}.png?size=400", "avatar.img")
    avatar_mime = detect_image_mime(avatar_path.read_bytes())
    print(f"stars: {total} across {repo_count} public repos / avatar: {avatar_mime}")

    build_theme(LIGHT, "", total, avatar_path, avatar_mime)
    build_theme(DARK, "-dark", total, avatar_path, avatar_mime)


if __name__ == "__main__":
    main()
