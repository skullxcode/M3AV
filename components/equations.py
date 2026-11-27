"""Reusable equation styling and smooth mathematical transitions."""

from __future__ import annotations

from manim import FadeIn, FadeOut, MathTex, ReplacementTransform, TransformMatchingTex, VGroup

from components.palette import CONTOUR_CYAN, GRADIENT_GOLD, SLICE_X_CORAL, SLICE_Y_MINT, TEXT_PRIMARY
from config import SANS_FONT


def styled_math(tex_str: str, font_size: int = 34, color: str = TEXT_PRIMARY) -> MathTex:
    """Create a crisp MathTex equation with standard styling."""
    return MathTex(tex_str, font_size=font_size, color=color)


def color_map_gradient_symbols(tex_mobj: MathTex) -> MathTex:
    """Apply consistent palette coloring to common gradient equation symbols."""
    tex_mobj.set_color_by_tex_to_color_map(
        {
            r"\nabla f": GRADIENT_GOLD,
            r"f_x": SLICE_X_CORAL,
            r"\frac{\partial f}{\partial x}": SLICE_X_CORAL,
            r"f_y": SLICE_Y_MINT,
            r"\frac{\partial f}{\partial y}": SLICE_Y_MINT,
            r"\mathbf{u}": CONTOUR_CYAN,
        }
    )
    return tex_mobj
