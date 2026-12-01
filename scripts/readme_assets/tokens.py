"""Design tokens for Mineral Mint & Paper (Light) and Obsidian Pine & Celadon (Dark)."""

from __future__ import annotations

from dataclasses import dataclass

W = 900
R_CARD, R_CHIP, R_TAG = 8, 5, 4

FONT_URLS = {
    "serif": "https://raw.githubusercontent.com/google/fonts/main/ofl/sourceserif4/SourceSerif4%5Bopsz%2Cwght%5D.ttf",
    "sans": "https://raw.githubusercontent.com/google/fonts/main/ofl/ibmplexsans/IBMPlexSans%5Bwdth%2Cwght%5D.ttf",
    "mono": "https://raw.githubusercontent.com/google/fonts/main/ofl/jetbrainsmono/JetBrainsMono%5Bwght%5D.ttf",
}


@dataclass(frozen=True)
class Theme:
    is_dark: bool
    paper: str
    cell: str
    mint_wash: str
    mint_tint: str
    rule: str
    rule_subtle: str
    top_rule: str
    ink: str
    ink2: str
    muted: str
    accent: str
    reticle: str
    primary_bg: str
    primary_fg: str
    primary_border: str


LIGHT = Theme(
    is_dark=False,
    paper="#FAFDFB",
    cell="#FFFFFF",
    mint_wash="#EAF4F0",
    mint_tint="#DCECE6",
    rule="#C9DCD5",
    rule_subtle="#E1EDE8",
    top_rule="#195247",
    ink="#102320",
    ink2="#3B544F",
    muted="#627C77",
    accent="#195247",
    reticle="#8EBAB0",
    primary_bg="#195247",
    primary_fg="#F7FCFA",
    primary_border="#195247",
)

DARK = Theme(
    is_dark=True,
    paper="#0E1616",
    cell="#131F1E",
    mint_wash="#132321",
    mint_tint="#19302D",
    rule="#243A37",
    rule_subtle="#1A2B29",
    top_rule="#5BC4AF",
    ink="#E7F2EF",
    ink2="#9EB5B0",
    muted="#6B8782",
    accent="#68CBB7",
    reticle="#2F544D",
    primary_bg="#1A3833",
    primary_fg="#7CE0CB",
    primary_border="#2E6159",
)
