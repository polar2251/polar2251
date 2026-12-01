"""Design tokens for Polar Mint (Light) and Polar Night (Dark) themes."""

from __future__ import annotations

from dataclasses import dataclass

W = 900
R_HERO, R_PANEL, R_INSET = 32, 28, 16

FONT_URLS = {
    "figtree": "https://raw.githubusercontent.com/google/fonts/main/ofl/figtree/Figtree%5Bwght%5D.ttf",
}


@dataclass(frozen=True)
class SectionPalette:
    bg: str
    shape: str
    accent_ink: str
    border: str | None


@dataclass(frozen=True)
class Theme:
    is_dark: bool
    surface: str
    chip_bg: str
    inset: str
    rule: str
    card_border: str | None
    ink: str
    ink2: str
    hero_bg: str
    hero_border: str | None
    primary_btn_bg: str
    primary_btn_fg: str
    primary_btn_border: str | None
    watermark_opacity: float
    sections: dict[str, SectionPalette]


LIGHT = Theme(
    is_dark=False,
    surface="#F9FEFC",
    chip_bg="#FFFFFF",
    inset="#FFFFFF",
    rule="#BCE3D6",
    card_border="#BCE3D6",
    ink="#0B262B",
    ink2="#3B6068",
    hero_bg="#D4F7E8",
    hero_border=None,
    primary_btn_bg="#0B262B",
    primary_btn_fg="#F9FEFC",
    primary_btn_border=None,
    watermark_opacity=0.85,
    sections={
        "mint": SectionPalette("#D4F7E8", "#20C997", "#0B6E52", None),
        "glacier": SectionPalette("#D6F3F8", "#17B8CE", "#0A6978", None),
        "ice": SectionPalette("#DCEBFE", "#3B82F6", "#1D4ED8", None),
        "aurora": SectionPalette("#E6E4FE", "#7C6FF6", "#4338CA", None),
    },
)

DARK = Theme(
    is_dark=True,
    surface="#0F1D26",
    chip_bg="#152834",
    inset="#0B151C",
    rule="#244354",
    card_border="#213E4D",
    ink="#EAF8F4",
    ink2="#92B5C0",
    hero_bg="#102B29",
    hero_border="#1F524C",
    primary_btn_bg="#28C796",
    primary_btn_fg="#071A1C",
    primary_btn_border="#34D399",
    watermark_opacity=0.22,
    sections={
        "mint": SectionPalette("#102B29", "#28C796", "#5EEAD4", "#1F524C"),
        "glacier": SectionPalette("#0F2733", "#1CB5CC", "#67E8F9", "#1E4B60"),
        "ice": SectionPalette("#11233A", "#4B8DF8", "#93C5FD", "#21436E"),
        "aurora": SectionPalette("#181E38", "#8B7CF8", "#C4B5FD", "#313C70"),
    },
)


def shape_body(kind: str, fill: str) -> str:
    """Bespoke Polar geometric shapes in a 100x100 viewBox."""
    if kind == "star":
        # Four-point Polar North Star with smooth inner curves
        return (
            f'<path d="M50 6C53.2 28.5 71.5 46.8 94 50C71.5 53.2 53.2 71.5 50 94'
            f'C46.8 71.5 28.5 53.2 6 50C28.5 46.8 46.8 28.5 50 6Z" fill="{fill}"/>'
        )
    if kind == "hex":
        # Rounded crystal lattice hexagon with subtle inner facet ring
        return (
            f'<path d="M45.5 8.8C48.3 7.2 51.7 7.2 54.5 8.8L83.7 25.6C86.5 27.2 88.2 30.2 88.2 33.4'
            f'V66.6C88.2 69.8 86.5 72.8 83.7 74.4L54.5 91.2C51.7 92.8 48.3 92.8 45.5 91.2'
            f'L16.3 74.4C13.5 72.8 11.8 69.8 11.8 66.6V33.4C11.8 30.2 13.5 27.2 16.3 25.6L45.5 8.8Z" '
            f'fill="{fill}"/>'
        )
    if kind == "octa":
        # Rounded coordination octahedron / diamond
        return (
            f'<rect x="19" y="19" width="62" height="62" rx="14" '
            f'transform="rotate(45 50 50)" fill="{fill}"/>'
        )
    if kind == "orbit":
        # Tilted atomic orbital ring + core nucleus
        return (
            f'<ellipse cx="50" cy="50" rx="41" ry="18" transform="rotate(-28 50 50)" '
            f'fill="none" stroke="{fill}" stroke-width="11"/>'
            f'<circle cx="50" cy="50" r="14" fill="{fill}"/>'
        )
    raise ValueError(f"Unknown shape kind: {kind}")
