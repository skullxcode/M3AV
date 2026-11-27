"""Pure mathematical definitions for the canonical gradient animation example.

Canonical function:
    f(x, y) = x^2 + 2y^2

All calculations operate strictly in mathematical (x, y, z) coordinates,
completely independent of Manim scene or screen coordinates.
"""

from __future__ import annotations

import math
from typing import Tuple

Vector2D = Tuple[float, float]


def f(x: float, y: float) -> float:
    """Evaluate f(x, y) = x^2 + 2*y^2."""
    return float(x * x + 2.0 * y * y)


def partial_x(x: float, y: float) -> float:
    """Analytic partial derivative df/dx = 2*x."""
    _ = y  # y is held constant during x-differentiation
    return float(2.0 * x)


def partial_y(x: float, y: float) -> float:
    """Analytic partial derivative df/dy = 4*y."""
    _ = x  # x is held constant during y-differentiation
    return float(4.0 * y)


def gradient(x: float, y: float) -> Vector2D:
    """Return the 2D gradient vector nabla f(x, y) = (2x, 4y)."""
    return (partial_x(x, y), partial_y(x, y))


def dot(a: Vector2D, b: Vector2D) -> float:
    """Return the 2D Euclidean dot product a . b = a1*b1 + a2*b2."""
    return float(a[0] * b[0] + a[1] * b[1])


def magnitude(v: Vector2D) -> float:
    """Return the Euclidean length |v| = sqrt(v1^2 + v2^2)."""
    return float(math.hypot(v[0], v[1]))


def normalize(v: Vector2D) -> Vector2D:
    """Normalize a nonzero 2D vector to unit length."""
    mag = magnitude(v)
    if mag == 0.0:
        raise ValueError("Cannot normalize the zero vector (0, 0).")
    return (v[0] / mag, v[1] / mag)


def gradient_magnitude(x: float, y: float) -> float:
    """Return |nabla f(x, y)|."""
    return magnitude(gradient(x, y))


def normalized_gradient(x: float, y: float) -> Vector2D:
    """Return the unit vector pointing in the direction of nabla f(x, y)."""
    return normalize(gradient(x, y))


def unit_vector_from_angle(theta: float) -> Vector2D:
    """Return the unit direction vector u = (cos(theta), sin(theta))."""
    return (math.cos(theta), math.sin(theta))


def directional_derivative(x: float, y: float, u: Vector2D, normalize_u: bool = False) -> float:
    """Compute D_u f(x, y) = nabla f(x, y) . u.

    Args:
        x: x-coordinate of the evaluation point.
        y: y-coordinate of the evaluation point.
        u: 2D direction vector (must be unit length unless normalize_u=True).
        normalize_u: If True, normalize u before computing the dot product.
    """
    direction = normalize(u) if normalize_u else u
    if not math.isclose(magnitude(direction), 1.0, rel_tol=1e-9, abs_tol=1e-9):
        raise ValueError(
            f"Direction vector {u} must have unit length (got |u|={magnitude(direction):.6g})."
        )
    return dot(gradient(x, y), direction)


def contour_point(c: float, t: float) -> Vector2D:
    """Parametric point (x(t), y(t)) on the level curve x^2 + 2y^2 = c (c >= 0)."""
    if c < 0.0:
        raise ValueError(f"Level value c must be nonnegative (got {c}).")
    return (math.sqrt(c) * math.cos(t), math.sqrt(c / 2.0) * math.sin(t))


def contour_tangent_at_point(x: float, y: float) -> Vector2D:
    """Return a tangent vector (2y, -x) orthogonal to nabla f(x, y) = (2x, 4y) *wait*:
    Note: Since nabla f = (2x, 4y), a vector perpendicular to (2x, 4y) is (4y, -2x) = 2*(2y, -x).
    At (1, 1), (2y, -x) = (2, -1) and (2, 4) . (2, -1) = 4 - 4 = 0.
    """
    return (float(2.0 * y), float(-x))
