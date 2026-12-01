"""Minimal design tokens for Light and Dark GitHub canvases."""

from __future__ import annotations

from dataclasses import dataclass

W = 880
R_PILL = 6
COL2_X = 216

FONT_URLS = {
    "sans": "https://raw.githubusercontent.com/google/fonts/main/ofl/ibmplexsans/IBMPlexSans%5Bwdth%2Cwght%5D.ttf",
    "mono": "https://raw.githubusercontent.com/google/fonts/main/ofl/jetbrainsmono/JetBrainsMono%5Bwght%5D.ttf",
}


@dataclass(frozen=True)
class Theme:
    is_dark: bool
    ink: str
    ink2: str
    muted: str
    accent: str
    rule: str
    pill_bg: str
    pill_border: str


LIGHT = Theme(
    is_dark=False,
    ink="#11181C",
    ink2="#4F5B62",
    muted="#7B878E",
    accent="#1F5E50",
    rule="#E6ECE9",
    pill_bg="#F6F9F8",
    pill_border="#DCE5E2",
)

DARK = Theme(
    is_dark=True,
    ink="#E6EDF3",
    ink2="#919EAB",
    muted="#63707D",
    accent="#63C2AC",
    rule="#212830",
    pill_bg="#141B21",
    pill_border="#263038",
)
