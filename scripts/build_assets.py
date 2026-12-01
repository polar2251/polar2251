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


def build_theme(theme: Theme, suffix: str, repo_count: int, stars: int, avatar_path, avatar_mime: str) -> None:
    meta_items = [
        ("RESEARCH", "DFT · MLIP · Battery"),
        ("OUTPUT", "3 Papers · ATMOS"),
        ("HONORS", f"{stars:,} Stars" if stars >= 5 else "MSIT Grand Prize"),
    ]

    write(
        f"header{suffix}.svg",
        c.header_dossier(theme, **content.HEADER, meta_items=meta_items, avatar=avatar_path, avatar_mime=avatar_mime),
    )

    for stem, label, icon, primary in content.NAV_TABS:
        write(f"{stem}{suffix}.svg", c.nav_tab(theme, label, icon, primary))

    pw = (W - 12) / 2
    pillars_svg, honors_svg = c.overview_pair(theme, content.PILLARS, content.HONORS, pw)
    write(f"overview-pillars{suffix}.svg", pillars_svg)
    write(f"overview-honors{suffix}.svg", honors_svg)

    write(
        f"sec-works{suffix}.svg",
        c.section_header(theme, "03", "Software & Publications", "OPEN-SOURCE & PEER-REVIEWED"),
    )

    for stem, label, is_sw in content.TAGS:
        write(f"{stem}{suffix}.svg", c.work_tag(theme, label, is_sw))

    write(
        f"stack{suffix}.svg",
        c.stack_matrix(
            theme,
            "04",
            "Computational & Engineering Environment",
            "SIMULATION · GRAPHICS · CLOUD",
            content.STACK_DOMAINS,
        ),
    )

    write(f"colophon{suffix}.svg", c.colophon(theme, *content.COLOPHON))


def main() -> None:
    try:
        total, repo_count, _ = github_stars(content.USER)
    except Exception as exc:
        print(f"warning: github_stars fallback ({exc})")
        total, repo_count = 0, 1

    avatar_path = cached(f"https://github.com/{content.USER}.png?size=400", "avatar.img")
    avatar_mime = detect_image_mime(avatar_path.read_bytes())
    print(f"stars: {total} across {repo_count} public repos / avatar: {avatar_mime}")

    build_theme(LIGHT, "", repo_count, total, avatar_path, avatar_mime)
    build_theme(DARK, "-dark", repo_count, total, avatar_path, avatar_mime)


if __name__ == "__main__":
    main()
