"""Visual coordinate-mapping tests verifying Manim axes transformations match math_core."""

from __future__ import annotations

import numpy as np
from manim import MathTex, NumberPlane, ThreeDAxes

from components.axes_helpers import create_2d_plane, create_3d_axes
from components.surface_helpers import build_contour_ellipse_2d
from components.vector_helpers import make_2d_vector, make_right_angle_between_vectors
from math_core import contour_point, f, gradient


def test_3d_axes_maps_sample_point_accurately():
    axes, _ = create_3d_axes()
    p_plane = axes.c2p(1.0, 1.0, 0.0)
    p_surf = axes.c2p(1.0, 1.0, f(1.0, 1.0))
    p_origin = axes.c2p(0.0, 0.0, 0.0)
    # Moving along +z from z=0 to z=3 must strictly increase the 3rd scene coordinate
    assert p_surf[2] > p_plane[2]
    assert np.allclose(p_surf[:2], p_plane[:2], atol=1e-6)
    assert np.linalg.norm(p_plane - p_origin) > 0.0


def test_2d_plane_gradient_and_contour_alignment():
    plane, _ = create_2d_plane()
    arrow = make_2d_vector(plane, (1.0, 1.0), gradient(1.0, 1.0), scale=0.35)
    start = arrow.get_start()
    end = arrow.get_end()
    expected_start = plane.c2p(1.0, 1.0)
    expected_end = plane.c2p(1.0 + 0.35 * 2.0, 1.0 + 0.35 * 4.0)
    assert np.allclose(start, expected_start, atol=1e-4)
    assert np.allclose(end, expected_end, atol=1e-4)

    # Contour c=3 passes through (1, 1) and perpendicular marker builds cleanly
    contour_3 = build_contour_ellipse_2d(plane, 3.0, highlight=True)
    assert len(contour_3.points) > 10
    ra = make_right_angle_between_vectors(plane, (1.0, 1.0), (2.0, 4.0), (2.0, -1.0))
    assert len(ra.points) > 0
