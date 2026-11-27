"""Typography, captions, definition cards, and safe-zone layout helpers."""

from __future__ import annotations

from manim import (
    DOWN,
    LEFT,
    RIGHT,
    UP,
    Group,
    MathTex,
    RoundedRectangle,
    Text,
    VGroup,
)

from components.palette import (
    BG_NAVY,
    GRADIENT_GOLD,
    PANEL_BORDER,
    PANEL_DARK,
    TEXT_PRIMARY,
    TEXT_SECONDARY,
)
from config import SANS_FONT

TITLE_SIZE = 32
SUBTITLE_SIZE = 22
BODY_SIZE = 22
CARD_TITLE_SIZE = 20
CARD_BODY_SIZE = 18
LABEL_SIZE = 20
SMALL_LABEL_SIZE = 17
MATH_LARGE = 40
MATH_MED = 34
MATH_SMALL = 28


def make_scene_header(title_text: str, subtitle_text: str = "") -> VGroup:
    """Create a top-left scene title badge staying well inside 1080p safe margins."""
    title = Text(title_text, font=SANS_FONT, font_size=TITLE_SIZE, color=TEXT_PRIMARY, weight="BOLD")
    group = VGroup(title)
    if subtitle_text:
        sub = Text(subtitle_text, font=SANS_FONT, font_size=SUBTITLE_SIZE, color=TEXT_SECONDARY)
        sub.next_to(title, DOWN, aligned_edge=LEFT, buff=0.08)
        group.add(sub)
    group.to_corner(UP + LEFT, buff=0.42)
    return group


def make_definition_card(
    term: str,
    definition: str,
    accent_color: str = GRADIENT_GOLD,
    max_width: float = 4.9,
) -> VGroup:
    """Build a crisp translucent definition card for introducing new math terms."""
    title = Text(term, font=SANS_FONT, font_size=CARD_TITLE_SIZE, color=accent_color, weight="BOLD")
    body = Text(
        definition,
        font=SANS_FONT,
        font_size=CARD_BODY_SIZE,
        color=TEXT_PRIMARY,
        line_spacing=1.18,
    )
    if body.width > max_width - 0.5:
        body.scale_to_fit_width(max_width - 0.5)
    if title.width > max_width - 0.5:
        title.scale_to_fit_width(max_width - 0.5)

    text_group = VGroup(title, body).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
    box = RoundedRectangle(
        corner_radius=0.14,
        width=max(text_group.width + 0.48, 3.2),
        height=text_group.height + 0.38,
        fill_color=PANEL_DARK,
        fill_opacity=0.90,
        stroke_color=accent_color,
        stroke_width=1.8,
    )
    text_group.move_to(box.get_center())
    return VGroup(box, text_group)


def make_info_panel(
    mobjects: list,
    border_color: str = PANEL_BORDER,
    pad_x: float = 0.44,
    pad_y: float = 0.36,
    buff: float = 0.20,
    aligned_edge=LEFT,
) -> VGroup:
    """Wrap equations or text lines in a dark semi-opaque card for legibility."""
    content = VGroup(*mobjects).arrange(DOWN, aligned_edge=aligned_edge, buff=buff)
    box = RoundedRectangle(
        corner_radius=0.14,
        width=content.width + pad_x,
        height=content.height + pad_y,
        fill_color=PANEL_DARK,
        fill_opacity=0.88,
        stroke_color=border_color,
        stroke_width=1.6,
    )
    content.move_to(box.get_center())
    return VGroup(box, content)


def make_legend_item(label_text: str, color: str) -> VGroup:
    """Create one compact color-coded legend row."""
    from manim import Line

    swatch = Line(LEFT * 0.18, RIGHT * 0.18, color=color, stroke_width=5)
    label = Text(label_text, font=SANS_FONT, font_size=16, color=TEXT_PRIMARY)
    label.next_to(swatch, RIGHT, buff=0.12)
    return VGroup(swatch, label)


def make_color_legend(items: list[tuple[str, str]]) -> VGroup:
    """Create a persistent color legend for multi-object views."""
    rows = [make_legend_item(text, color) for text, color in items]
    content = VGroup(*rows).arrange(DOWN, aligned_edge=LEFT, buff=0.10)
    box = RoundedRectangle(
        corner_radius=0.10,
        width=content.width + 0.34,
        height=content.height + 0.24,
        fill_color=PANEL_DARK,
        fill_opacity=0.84,
        stroke_color=PANEL_BORDER,
        stroke_width=1.2,
    )
    content.move_to(box.get_center())
    return VGroup(box, content)


def clamp_to_frame(mobj: Group | VGroup | MathTex | Text, margin_x: float = 0.35, margin_y: float = 0.3) -> None:
    """Ensure a 2D/fixed-frame mobject never clips outside Manim's 14.22 x 8.0 frame."""
    half_w = 7.11 - margin_x
    half_h = 4.0 - margin_y
    if mobj.width > 2 * half_w:
        mobj.scale_to_fit_width(2 * half_w)
    if mobj.height > 2 * half_h:
        mobj.scale_to_fit_height(2 * half_h)
    dx = 0.0
    dy = 0.0
    if mobj.get_right()[0] > half_w:
        dx = half_w - mobj.get_right()[0]
    elif mobj.get_left()[0] < -half_w:
        dx = -half_w - mobj.get_left()[0]
    if mobj.get_top()[1] > half_h:
        dy = half_h - mobj.get_top()[1]
    elif mobj.get_bottom()[1] < -half_h:
        dy = -half_h - mobj.get_bottom()[1]
    if dx != 0.0 or dy != 0.0:
        mobj.shift([dx, dy, 0.0])


def make_pill_label(mobj: MathTex | Text, pad_x: float = 0.16, pad_y: float = 0.10, bg_opacity: float = 0.88) -> VGroup:
    """Place a subtle dark rounded pill behind a label so underlying grid/curves never collide."""
    bg = RoundedRectangle(
        corner_radius=0.07,
        width=mobj.width + pad_x,
        height=mobj.height + pad_y,
        fill_color=BG_NAVY,
        fill_opacity=bg_opacity,
        stroke_width=0,
    )
    mobj.move_to(bg.get_center())
    return VGroup(bg, mobj)
