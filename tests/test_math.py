"""Automated mathematical verification suite for f(x, y) = x^2 + 2y^2.

Implements all 15 mandatory mathematical checks from Section 8 of the project brief,
plus geometric cross-checks for the level curves and surface coordinates.
"""

from __future__ import annotations

import math
import pytest

from math_core import (
    contour_point,
    contour_tangent_at_point,
    directional_derivative,
    dot,
    f,
    gradient,
    gradient_magnitude,
    magnitude,
    normalize,
    normalized_gradient,
    partial_x,
    partial_y,
    unit_vector_from_angle,
)

TOL = 1e-10


def test_01_sample_value():
    """1. f(1, 1) == 3."""
    assert math.isclose(f(1.0, 1.0), 3.0, abs_tol=TOL)


def test_02_partial_x():
    """2. f_x(x, y) == 2*x across sample points."""
    for x, y in [(0.0, 0.0), (1.0, 1.0), (-1.5, 2.0), (2.3, -0.7)]:
        assert math.isclose(partial_x(x, y), 2.0 * x, abs_tol=TOL)
    assert math.isclose(partial_x(1.0, 1.0), 2.0, abs_tol=TOL)


def test_03_partial_y():
    """3. f_y(x, y) == 4*y across sample points."""
    for x, y in [(0.0, 0.0), (1.0, 1.0), (-1.5, 2.0), (2.3, -0.7)]:
        assert math.isclose(partial_y(x, y), 4.0 * y, abs_tol=TOL)
    assert math.isclose(partial_y(1.0, 1.0), 4.0, abs_tol=TOL)


def test_04_gradient_at_sample_point():
    """4. gradient(1, 1) == (2, 4)."""
    gx, gy = gradient(1.0, 1.0)
    assert math.isclose(gx, 2.0, abs_tol=TOL)
    assert math.isclose(gy, 4.0, abs_tol=TOL)


def test_05_gradient_magnitude_at_sample_point():
    """5. gradient_magnitude(1, 1) == sqrt(20) == 2*sqrt(5)."""
    expected = math.sqrt(20.0)
    assert math.isclose(gradient_magnitude(1.0, 1.0), expected, abs_tol=TOL)
    assert math.isclose(gradient_magnitude(1.0, 1.0), 2.0 * math.sqrt(5.0), abs_tol=TOL)


def test_06_normalized_gradient_has_unit_length():
    """6. The normalized gradient has length 1."""
    u_max = normalized_gradient(1.0, 1.0)
    assert math.isclose(magnitude(u_max), 1.0, abs_tol=TOL)
    assert math.isclose(u_max[0], 1.0 / math.sqrt(5.0), abs_tol=TOL)
    assert math.isclose(u_max[1], 2.0 / math.sqrt(5.0), abs_tol=TOL)


def test_07_directional_derivative_east():
    """7. The directional derivative along (1, 0) at (1, 1) is 2."""
    assert math.isclose(directional_derivative(1.0, 1.0, (1.0, 0.0)), 2.0, abs_tol=TOL)


def test_08_directional_derivative_north():
    """8. The directional derivative along (0, 1) at (1, 1) is 4."""
    assert math.isclose(directional_derivative(1.0, 1.0, (0.0, 1.0)), 4.0, abs_tol=TOL)


def test_09_directional_derivative_along_normalized_gradient():
    """9. The directional derivative along the normalized gradient at (1, 1) is sqrt(20)."""
    u_max = normalized_gradient(1.0, 1.0)
    assert math.isclose(directional_derivative(1.0, 1.0, u_max), math.sqrt(20.0), abs_tol=TOL)


def test_10_directional_derivative_opposite_normalized_gradient():
    """10. The directional derivative along the opposite normalized gradient is -sqrt(20)."""
    u_max = normalized_gradient(1.0, 1.0)
    u_min = (-u_max[0], -u_max[1])
    assert math.isclose(directional_derivative(1.0, 1.0, u_min), -math.sqrt(20.0), abs_tol=TOL)


def test_11_directional_derivative_orthogonal_unit_direction():
    """11. The directional derivative along (2/sqrt(5), -1/sqrt(5)) is 0."""
    u_perp = (2.0 / math.sqrt(5.0), -1.0 / math.sqrt(5.0))
    assert math.isclose(magnitude(u_perp), 1.0, abs_tol=TOL)
    assert math.isclose(directional_derivative(1.0, 1.0, u_perp), 0.0, abs_tol=TOL)


def test_12_contour_through_sample_point():
    """12. f(1, 1) = 3, so the contour through (1, 1) is c = 3."""
    assert math.isclose(f(1.0, 1.0), 3.0, abs_tol=TOL)
    for c in [1.0, 2.0, 3.0, 5.0, 8.0]:
        for k in range(16):
            t = 2.0 * math.pi * k / 16.0
            px, py = contour_point(c, t)
            assert math.isclose(f(px, py), c, abs_tol=TOL)
    t_sample = math.atan2(math.sqrt(2.0), 1.0)
    sx, sy = contour_point(3.0, t_sample)
    assert math.isclose(sx, 1.0, abs_tol=TOL)
    assert math.isclose(sy, 1.0, abs_tol=TOL)


def test_13_tangent_perpendicular_to_gradient():
    """13. Tangent vector (2, -1) is perpendicular to gradient (2, 4) (dot product == 0)."""
    g = gradient(1.0, 1.0)
    t_vec = contour_tangent_at_point(1.0, 1.0)
    assert math.isclose(t_vec[0], 2.0, abs_tol=TOL)
    assert math.isclose(t_vec[1], -1.0, abs_tol=TOL)
    assert math.isclose(dot(g, t_vec), 0.0, abs_tol=TOL)


def test_14_gradient_at_origin():
    """14. The gradient at the origin is (0, 0)."""
    gx, gy = gradient(0.0, 0.0)
    assert math.isclose(gx, 0.0, abs_tol=TOL)
    assert math.isclose(gy, 0.0, abs_tol=TOL)
    assert math.isclose(gradient_magnitude(0.0, 0.0), 0.0, abs_tol=TOL)
    with pytest.raises(ValueError):
        normalize((gx, gy))


def test_15_nonnegative_and_unique_global_minimum():
    """15. f(x, y) >= 0 everywhere and equals 0 only at (0, 0)."""
    assert math.isclose(f(0.0, 0.0), 0.0, abs_tol=TOL)
    for x in [-3.0, -1.0, -1e-4, 0.0, 1e-4, 1.0, 3.0]:
        for y in [-3.0, -1.0, -1e-4, 0.0, 1e-4, 1.0, 3.0]:
            val = f(x, y)
            assert val >= 0.0
            if x != 0.0 or y != 0.0:
                assert val > 0.0


def test_cosine_identity_for_directional_derivative():
    """Verify D_u f = |nabla f| cos(phi) across all angles theta in [0, 2*pi)."""
    g = gradient(1.0, 1.0)
    g_mag = magnitude(g)
    theta_grad = math.atan2(g[1], g[0])
    max_val = -math.inf
    for k in range(360):
        theta = math.radians(k)
        u = unit_vector_from_angle(theta)
        d_val = directional_derivative(1.0, 1.0, u)
        phi = theta - theta_grad
        assert math.isclose(d_val, g_mag * math.cos(phi), abs_tol=TOL)
        max_val = max(max_val, d_val)
    assert max_val <= g_mag + TOL
