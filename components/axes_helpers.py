"""Reusable 2D and 3D coordinate axes builders that preserve data coordinates."""

from __future__ import annotations

from manim import Axes, NumberPlane, Text, ThreeDAxes, VGroup, MathTex, UP, DOWN, LEFT, RIGHT, OUT

from components.palette import AXIS_COLOR, BG_NAVY, GRID_SUBTLE, TEXT_PRIMARY
from config import (
    PLANE_X_MAX,
    PLANE_X_MIN,
    PLANE_Y_MAX,
    PLANE_Y_MIN,
    SANS_FONT,
    SURFACE_Z_MAX,
)


def create_3d_axes(
    x_range: tuple[float, float, float] = (-2.0, 2.0, 1.0),
    y_range: tuple[float, float, float] = (-2.0, 2.0, 1.0),
    z_range: tuple[float, float, float] = (0.0, SURFACE_Z_MAX, 2.0),
    x_length: float = 4.8,
    y_length: float = 4.8,
    z_length: float = 3.35,
) -> tuple[ThreeDAxes, VGroup]:
    """Create cleanly styled 3D axes and non-colliding axis labels."""
    axes = ThreeDAxes(
        x_range=x_range,
        y_range=y_range,
        z_range=z_range,
        x_length=x_length,
        y_length=y_length,
        z_length=z_length,
        axis_config={"color": AXIS_COLOR, "stroke_width": 2.0, "include_tip": True, "tip_length": 0.18},
    )
    x_lbl = MathTex("x", font_size=28, color=TEXT_PRIMARY).move_to(axes.c2p(x_range[1] + 0.36, 0.0, 0.0))
    y_lbl = MathTex("y", font_size=28, color=TEXT_PRIMARY).move_to(axes.c2p(0.0, y_range[1] + 0.48, 0.0))
    z_lbl = MathTex("z", font_size=28, color=TEXT_PRIMARY).move_to(axes.c2p(0.0, 0.0, z_range[1] + 0.85))
    labels = VGroup(x_lbl, y_lbl, z_lbl)
    return axes, labels


def build_3d_axis_numbers(
    axes: ThreeDAxes,
    xy_vals: tuple[int, ...] = (-1, 1, 2),
    z_vals: tuple[int, ...] = (2, 4, 6, 8),
) -> tuple[list[MathTex], list[MathTex]]:
    """Build subtle camera-facing coordinate numbers anchored along 3D axes with clean contour halo."""

    def _halo_num(tex_str: str, pos, size: int) -> MathTex:
        t = MathTex(tex_str, font_size=size, color=AXIS_COLOR)
        t.set_stroke(BG_NAVY, width=5.0, background=True)
        return t.move_to(pos)

    xy_nums: list[MathTex] = []
    for v in xy_vals:
        xy_nums.append(_halo_num(str(v), axes.c2p(float(v), -0.28, 0.0), 18))
        xy_nums.append(_halo_num(str(v), axes.c2p(-0.28, float(v), 0.0), 18))
    z_nums: list[MathTex] = [_halo_num(str(z), axes.c2p(-0.28, 0.0, float(z)), 17) for z in z_vals]
    return xy_nums, z_nums


def create_2d_plane(
    x_range: tuple[float, float, float] = (PLANE_X_MIN, PLANE_X_MAX, 1.0),
    y_range: tuple[float, float, float] = (PLANE_Y_MIN, PLANE_Y_MAX, 1.0),
    x_length: float = 6.6,
    y_length: float = 5.0,
    include_numbers: bool = True,
) -> tuple[NumberPlane, VGroup]:
    """Create a 2D input plane with square aspect ratio (equal scale per unit)."""
    plane = NumberPlane(
        x_range=x_range,
        y_range=y_range,
        x_length=x_length,
        y_length=y_length,
        background_line_style={
            "stroke_color": GRID_SUBTLE,
            "stroke_width": 1.2,
            "stroke_opacity": 0.85,
        },
        axis_config={
            "color": AXIS_COLOR,
            "stroke_width": 2.2,
            "include_tip": True,
            "tip_length": 0.16,
            "include_numbers": include_numbers,
            "font_size": 18,
            "decimal_number_config": {"num_decimal_places": 0, "color": AXIS_COLOR},
        },
        faded_line_ratio=2,
    )
    x_lbl = MathTex("x", font_size=28, color=TEXT_PRIMARY).next_to(plane.c2p(x_range[1], 0.0), RIGHT, buff=0.14)
    y_lbl = MathTex("y", font_size=28, color=TEXT_PRIMARY).next_to(plane.c2p(0.0, y_range[1]), UP, buff=0.14)
    lbl_text = Text("xy-input plane", font=SANS_FONT, font_size=16, color=AXIS_COLOR)
    lbl_text.next_to(plane, DOWN, aligned_edge=LEFT, buff=0.15)
    return plane, VGroup(x_lbl, y_lbl, lbl_text)
