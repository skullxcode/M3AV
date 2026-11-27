"""Helpers for building the 3D surface, slices, contours, and lifted curves."""

from __future__ import annotations

import math
from typing import Iterable

from manim import (
    Axes,
    DashedVMobject,
    Dot3D,
    Line3D,
    ManimColor,
    NumberPlane,
    ParametricFunction,
    Surface,
    ThreeDAxes,
    VGroup,
    WHITE,
)

from components.palette import (
    CONTOUR_CYAN,
    CONTOUR_HIGHLIGHT,
    GRADIENT_GOLD,
    SLICE_X_CORAL,
    SLICE_Y_MINT,
    SURFACE_HIGH,
    SURFACE_LOW,
    SURFACE_MESH,
    SURFACE_MID,
)
from config import CONTOUR_LEVELS, SAMPLE_POINT, SURFACE_DOMAIN_MAX, SURFACE_DOMAIN_MIN
from math_core import contour_point, f, partial_x, partial_y


def build_paraboloid_surface(
    axes: ThreeDAxes,
    u_range: tuple[float, float] = (SURFACE_DOMAIN_MIN, SURFACE_DOMAIN_MAX),
    v_range: tuple[float, float] = (SURFACE_DOMAIN_MIN, SURFACE_DOMAIN_MAX),
    resolution: tuple[int, int] = (24, 24),
    fill_opacity: float = 0.78,
) -> Surface:
    """Construct the elliptic paraboloid z = x^2 + 2y^2 on the supplied 3D axes."""
    surface = Surface(
        lambda u, v: axes.c2p(u, v, f(u, v)),
        u_range=u_range,
        v_range=v_range,
        resolution=resolution,
        should_make_jagged=False,
    )
    surface.set_fill_by_value(
        axes=axes,
        colorscale=[
            (ManimColor(SURFACE_LOW), 0.0),
            (ManimColor(SURFACE_MID), 3.8),
            (ManimColor(SURFACE_HIGH), 8.8),
        ],
        axis=2,
    )
    surface.set_style(fill_opacity=fill_opacity, stroke_color=SURFACE_MESH, stroke_width=0.45, stroke_opacity=0.35)
    return surface


def build_base_grid_3d(axes: ThreeDAxes, bound: float = 2.0) -> VGroup:
    """Build a subtle xy-plane coordinate grid at z = 0 on 3D axes."""
    lines = VGroup()
    steps = [-2.0, -1.5, -1.0, -0.5, 0.0, 0.5, 1.0, 1.5, 2.0]
    for s in steps:
        lines.add(
            Line3D(
                axes.c2p(-bound, s, 0.0),
                axes.c2p(bound, s, 0.0),
                thickness=0.008 if s != 0 else 0.015,
                color=SURFACE_MESH if s == 0 else "#1B314E",
            ),
            Line3D(
                axes.c2p(s, -bound, 0.0),
                axes.c2p(s, bound, 0.0),
                thickness=0.008 if s != 0 else 0.015,
                color=SURFACE_MESH if s == 0 else "#1B314E",
            ),
        )
    return lines


def build_x_slice_objects(
    axes: ThreeDAxes,
    y_fixed: float = 1.0,
    x_point: float = 1.0,
    x_range: tuple[float, float] = (-1.75, 1.75),
) -> tuple[Surface, ParametricFunction, Line3D]:
    """Build vertical slicing plane y=y_fixed, 1D cross-section curve, and tangent segment."""
    plane = Surface(
        lambda u, z: axes.c2p(u, y_fixed, z),
        u_range=x_range,
        v_range=(0.0, 7.5),
        resolution=(2, 2),
        fill_color=SLICE_X_CORAL,
        fill_opacity=0.22,
        stroke_color=SLICE_X_CORAL,
        stroke_width=1.0,
    )
    curve = ParametricFunction(
        lambda x: axes.c2p(x, y_fixed, f(x, y_fixed)),
        t_range=[x_range[0], x_range[1], 0.05],
        color=SLICE_X_CORAL,
        stroke_width=5.0,
    )
    slope = partial_x(x_point, y_fixed)
    z0 = f(x_point, y_fixed)
    dt = 0.85
    tangent = Line3D(
        axes.c2p(x_point - dt, y_fixed, z0 - slope * dt),
        axes.c2p(x_point + dt, y_fixed, z0 + slope * dt),
        color="#FFD166",
        thickness=0.032,
    )
    return plane, curve, tangent


def build_y_slice_objects(
    axes: ThreeDAxes,
    x_fixed: float = 1.0,
    y_point: float = 1.0,
    y_range: tuple[float, float] = (-1.75, 1.75),
) -> tuple[Surface, ParametricFunction, Line3D]:
    """Build vertical slicing plane x=x_fixed, 1D cross-section curve, and tangent segment."""
    plane = Surface(
        lambda v, z: axes.c2p(x_fixed, v, z),
        u_range=y_range,
        v_range=(0.0, 7.5),
        resolution=(2, 2),
        fill_color=SLICE_Y_MINT,
        fill_opacity=0.22,
        stroke_color=SLICE_Y_MINT,
        stroke_width=1.0,
    )
    curve = ParametricFunction(
        lambda y: axes.c2p(x_fixed, y, f(x_fixed, y)),
        t_range=[y_range[0], y_range[1], 0.05],
        color=SLICE_Y_MINT,
        stroke_width=5.0,
    )
    slope = partial_y(x_fixed, y_point)
    z0 = f(x_fixed, y_point)
    dt = 0.72
    tangent = Line3D(
        axes.c2p(x_fixed, y_point - dt, z0 - slope * dt),
        axes.c2p(x_fixed, y_point + dt, z0 + slope * dt),
        color="#FFE08A",
        thickness=0.032,
    )
    return plane, curve, tangent


def build_lifted_path_3d(
    axes: ThreeDAxes,
    start_xy: tuple[float, float],
    direction_xy: tuple[float, float],
    step_len: float = 0.7,
    color: str = GRADIENT_GOLD,
) -> tuple[Line3D, ParametricFunction, DashedVMobject]:
    """Build the 2D input-plane direction segment and its lifted curve on z=f(x,y)."""
    x0, y0 = start_xy
    dx, dy = direction_xy
    norm = math.hypot(dx, dy)
    ux, uy = dx / norm, dy / norm
    end_x, end_y = x0 + step_len * ux, y0 + step_len * uy

    plane_seg = Line3D(
        axes.c2p(x0, y0, 0.0),
        axes.c2p(end_x, end_y, 0.0),
        color=color,
        thickness=0.028,
    )
    lifted_curve = ParametricFunction(
        lambda s: axes.c2p(x0 + s * ux, y0 + s * uy, f(x0 + s * ux, y0 + s * uy)),
        t_range=[0.0, step_len, 0.02],
        color=color,
        stroke_width=5.0,
    )
    drop_end = DashedVMobject(
        ParametricFunction(
            lambda s: axes.c2p(end_x, end_y, s * f(end_x, end_y)),
            t_range=[0.0, 1.0, 0.05],
            color=WHITE,
            stroke_width=2.0,
        ),
        num_dashes=8,
    )
    return plane_seg, lifted_curve, drop_end


def build_contour_ellipse_2d(
    plane: NumberPlane,
    c: float,
    color: str = CONTOUR_CYAN,
    stroke_width: float = 2.5,
    highlight: bool = False,
) -> ParametricFunction:
    """Create the exact level curve x^2 + 2y^2 = c on a 2D NumberPlane."""
    return ParametricFunction(
        lambda t: plane.c2p(*contour_point(c, t)),
        t_range=[0.0, 2.0 * math.pi, 0.04],
        color=CONTOUR_HIGHLIGHT if highlight else color,
        stroke_width=4.2 if highlight else stroke_width,
    )


def build_contour_ellipse_3d(
    axes: ThreeDAxes,
    c: float,
    z_level: float = 0.0,
    color: str = CONTOUR_CYAN,
    stroke_width: float = 2.4,
) -> ParametricFunction:
    """Create an exact level curve on 3D axes at height z_level (0 for xy-plane, c for lifted)."""
    return ParametricFunction(
        lambda t: axes.c2p(*contour_point(c, t), z_level),
        t_range=[0.0, 2.0 * math.pi, 0.05],
        color=color,
        stroke_width=stroke_width,
    )


def build_contour_family_2d(
    plane: NumberPlane,
    levels: Iterable[float] = CONTOUR_LEVELS,
    highlight_c: float = 3.0,
) -> dict[float, ParametricFunction]:
    """Return a dict mapping c -> exact contour ParametricFunction on the 2D plane."""
    return {
        c: build_contour_ellipse_2d(plane, c, highlight=(abs(c - highlight_c) < 1e-9))
        for c in levels
    }


def make_surface_point_marker(axes: ThreeDAxes, x: float = SAMPLE_POINT[0], y: float = SAMPLE_POINT[1]):
    """Create the input-plane dot, vertical height stem, and 3D surface dot at (x, y, f(x,y))."""
    z = f(x, y)
    dot_2d = Dot3D(axes.c2p(x, y, 0.0), radius=0.065, color=GRADIENT_GOLD)
    dot_3d = Dot3D(axes.c2p(x, y, z), radius=0.08, color=GRADIENT_GOLD)
    stem = DashedVMobject(
        ParametricFunction(
            lambda s: axes.c2p(x, y, s * z),
            t_range=[0.0, 1.0, 0.05],
            color="#D9E6F5",
            stroke_width=2.2,
        ),
        num_dashes=9,
    )
    return dot_2d, stem, dot_3d
