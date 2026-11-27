"""Helpers for anchored 2D/3D vectors, unit vectors, and right-angle markers."""

from __future__ import annotations

import numpy as np
from manim import Arrow, Arrow3D, Line, NumberPlane, RightAngle, ThreeDAxes, VGroup

from components.palette import GRADIENT_GOLD, TANGENT_COLOR, TEXT_PRIMARY
from math_core import gradient, normalize


def make_2d_vector(
    plane: NumberPlane,
    start_xy: tuple[float, float],
    vec_xy: tuple[float, float],
    color: str = GRADIENT_GOLD,
    scale: float = 1.0,
    stroke_width: float = 5.0,
    tip_length: float = 0.22,
) -> Arrow:
    """Create a 2D Arrow strictly anchored in plane data coordinates."""
    x0, y0 = start_xy
    vx, vy = vec_xy[0] * scale, vec_xy[1] * scale
    p0 = plane.c2p(x0, y0)
    p1 = plane.c2p(x0 + vx, y0 + vy)
    return Arrow(
        p0,
        p1,
        buff=0,
        color=color,
        stroke_width=stroke_width,
        max_tip_length_to_length_ratio=0.35,
        tip_length=tip_length,
    )


def make_3d_plane_vector(
    axes: ThreeDAxes,
    start_xy: tuple[float, float],
    vec_xy: tuple[float, float],
    z_plane: float = 0.0,
    scale: float = 1.0,
    color: str = GRADIENT_GOLD,
    thickness: float = 0.025,
) -> Arrow3D:
    """Create a horizontal 3D arrow anchored in the z = z_plane plane."""
    x0, y0 = start_xy
    vx, vy = vec_xy[0] * scale, vec_xy[1] * scale
    return Arrow3D(
        start=axes.c2p(x0, y0, z_plane),
        end=axes.c2p(x0 + vx, y0 + vy, z_plane),
        color=color,
        thickness=thickness,
        height=0.18,
        base_radius=0.065,
    )


def make_right_angle_between_vectors(
    plane: NumberPlane,
    origin_xy: tuple[float, float],
    vec_a: tuple[float, float],
    vec_b: tuple[float, float],
    length: float = 0.24,
    color: str = TEXT_PRIMARY,
) -> RightAngle:
    """Build a Manim RightAngle marker at origin_xy between two orthogonal 2D vectors."""
    p0 = np.array(plane.c2p(*origin_xy))
    ua = normalize(vec_a)
    ub = normalize(vec_b)
    pa = np.array(plane.c2p(origin_xy[0] + ua[0], origin_xy[1] + ua[1]))
    pb = np.array(plane.c2p(origin_xy[0] + ub[0], origin_xy[1] + ub[1]))
    line_a = Line(p0, pa)
    line_b = Line(p0, pb)
    return RightAngle(line_a, line_b, length=length, color=color, stroke_width=2.5)


def make_gradient_field_2d(
    plane: NumberPlane,
    points: list[tuple[float, float]],
    scale: float = 0.16,
    color: str = GRADIENT_GOLD,
) -> VGroup:
    """Draw scaled gradient arrows at a grid of domain points in the 2D plane."""
    arrows = VGroup()
    for x, y in points:
        gx, gy = gradient(x, y)
        if gx == 0.0 and gy == 0.0:
            continue
        arrows.add(
            make_2d_vector(
                plane,
                (x, y),
                (gx, gy),
                scale=scale,
                color=color,
                stroke_width=3.2,
                tip_length=0.14,
            )
        )
    return arrows
