"""Consistent color palette for the entire Gradient animation."""

from __future__ import annotations

# Background & neutrals
BG_NAVY = "#07111F"
PANEL_DARK = "#0D1B2E"
PANEL_BORDER = "#243B5A"
TEXT_PRIMARY = "#F4F7FB"
TEXT_SECONDARY = "#B6C6DC"
GRID_SUBTLE = "#1B2E48"
AXIS_COLOR = "#8AA3C4"
DIRECTION_NEUTRAL = "#DCE6F2"

# Mathematical objects (kept strictly consistent across all 6 scenes)
SURFACE_LOW = "#143A6B"
SURFACE_MID = "#235FA4"
SURFACE_HIGH = "#5A4FCF"
SURFACE_MESH = "#7CB7FF"

GRADIENT_GOLD = "#FFC857"
GRADIENT_GOLD_BRIGHT = "#FFE08A"
CONTOUR_CYAN = "#55DDE0"
CONTOUR_HIGHLIGHT = "#88F7FA"

SLICE_X_CORAL = "#FF6B5A"
SLICE_Y_MINT = "#3EDBB5"

ROUTE_A_COLOR = "#FF6B5A"   # East (+x)
ROUTE_B_COLOR = "#3EDBB5"   # North (+y)
ROUTE_C_COLOR = "#FFC857"   # Steepest ascent (gradient direction)
ROUTE_NEG_COLOR = "#B07BFF" # Opposite gradient (-u_max)
TANGENT_COLOR = "#E2EDF8"   # Tangent direction along contour
ORIGIN_CAVEAT_COLOR = "#FF9F43"
