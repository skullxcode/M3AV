"""Central configuration for visual design, coordinate windows, and credits metadata."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent
ASSETS_DIR = PROJECT_ROOT / "assets"
AUDIO_DIR = ASSETS_DIR / "audio"
CUES_MANIFEST_PATH = AUDIO_DIR / "cues_manifest.json"
OUTPUT_DIR = PROJECT_ROOT / "output"
SUBTITLES_DIR = PROJECT_ROOT / "subtitles"

# Video settings (1080p 16:9 @ 30fps, clean smooth classroom pacing)
PIXEL_WIDTH = 1920
PIXEL_HEIGHT = 1080
FRAME_RATE = 30
MAX_VIDEO_DURATION_SEC = 415.0  # Strict safety ceiling below 7:00 (6:55)

# Mathematical viewing windows (subset of full domain R^2)
SURFACE_DOMAIN_MIN = -1.75
SURFACE_DOMAIN_MAX = 1.75
SURFACE_Z_MAX = 10.0

PLANE_X_MIN = -2.9
PLANE_X_MAX = 2.9
PLANE_Y_MIN = -2.2
PLANE_Y_MAX = 2.2

SAMPLE_POINT = (1.0, 1.0)
SAMPLE_HEIGHT = 3.0
CONTOUR_LEVELS = (1.0, 2.0, 3.0, 5.0, 8.0)

# Typography
SANS_FONT = "Helvetica Neue"

# Editable closing-frame / credit metadata (update before final render if provided)
@dataclass(frozen=True)
class StudentCredits:
    student_name: str = "Ujjwal Jain"
    enrollment_id: str = "E25B070819"
    batch_section: str = "Neumann — Architecture"
    course: str = "Linear Algebra and Calculus (M3)"
    topic: str = "The Gradient Vector"
    narration_credit: str = "Presenter voice cloned via local F5-TTS (SWivid/F5-TTS)"
    music_credit: str = "None (narration-only audio)"
    software_credit: str = "Manim Community v0.19.0, Python 3.11, FFmpeg 9.1, TeX Live 2026"
    fonts_credit: str = "Helvetica Neue (system sans-serif) & Computer Modern (LaTeX)"
    ai_disclosure: str = (
        "AI assistance used for script refinement, Manim visualization code, "
        "verification docs, and F5-TTS voice synthesis from presenter audio."
    )


DEFAULT_CREDITS = StudentCredits()
