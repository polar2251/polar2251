# /// script
# requires-python = ">=3.10"
# dependencies = ["fonttools>=4.53", "uharfbuzz>=0.45"]
# ///
"""Builds minimal Light and Dark SVG assets in assets/ for Polar's README.md.

    uv run scripts/build_assets.py
"""

from __future__ import annotations

import content
from readme_assets import OUT
from readme_assets import components as c
from readme_assets.fetch import cached, detect_image_mime
from readme_assets.tokens import DARK, LIGHT, Theme


def write(name: str, svg: str) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / name).write_text(svg, encoding="utf-8")
    print(f"  {name}")


def build_theme(theme: Theme, suffix: str, avatar_path, avatar_mime: str) -> None:
    write(
        f"header{suffix}.svg",
        c.header(theme, **content.HEADER, avatar=avatar_path, avatar_mime=avatar_mime),
    )

    for stem, label, icon in content.LINKS:
        write(f"{stem}{suffix}.svg", c.link_pill(theme, label, icon))

    write(f"sec-work{suffix}.svg", c.section_title(theme, "Selected Work"))

    for stem, title, summary, meta in content.WORKS:
        write(f"{stem}{suffix}.svg", c.work_row(theme, title, summary, meta))

    write(f"honors{suffix}.svg", c.honors_block(theme, "Honors", content.HONORS))
    write(f"stack{suffix}.svg", c.stack_block(theme, "Stack", content.STACK))


def main() -> None:
    avatar_path = cached(f"https://github.com/{content.USER}.png?size=400", "avatar.img")
    avatar_mime = detect_image_mime(avatar_path.read_bytes())
    print(f"avatar: {avatar_mime}")

    build_theme(LIGHT, "", avatar_path, avatar_mime)
    build_theme(DARK, "-dark", avatar_path, avatar_mime)


if __name__ == "__main__":
    main()
