# The Gradient Vector — Multivariable Calculus Educational Animation

A mathematically rigorous, cinematic Manim Community Edition educational video explaining **the gradient vector**, its partial-derivative components, the directional-derivative proof of steepest ascent, level-curve perpendicularity, and the origin critical-point caveat for the canonical function:

$$f(x, y) = x^2 + 2y^2$$

## Learning Objective

Teach a student comfortable with basic single-variable differentiation (without assuming prior multivariable calculus vocabulary) what the gradient $\nabla f(x, y)$ is, why its components are the partial derivatives $(f_x, f_y)$, why $\nabla f$ points in the direction of steepest instantaneous increase when nonzero, why $|\nabla f|$ equals that maximum directional rate, and why $\nabla f$ is perpendicular to smooth level curves $f(x, y) = c$.

## Tested Software & Versions

| Tool / Package | Version |
|---|---|
| Operating System | macOS (`arm64`) |
| Python | `3.11.18` |
| Manim Community Edition | `0.19.0` |
| NumPy | `2.4.6` |
| SciPy | `1.17.1` |
| Pillow | `13.0.0` |
| pytest | `9.2.0` |
| pydub | `0.25.1` |
| srt | `3.5.3` |
| FFmpeg / ffprobe | `9.1` |
| TeX Live (`latex`, `pdflatex`, `xelatex`, `dvisvgm`) | `TeX Live 2026` (`dvisvgm 3.6`) |

## Installation

### Required System Dependencies
- **FFmpeg** (video encoding and audio muxing)
- **LaTeX** (TeX Live / MacTeX / MiKTeX with `latex` and `dvisvgm` for Manim `MathTex`)
- **Cairo & Pango** (required by `pycairo` and `manimpango`)

#### macOS (Homebrew + MacTeX)
```bash
brew install python@3.11 ffmpeg cairo pango pkg-config
# Install MacTeX or BasicTeX (+ dvisvgm / amsmath / standalone)
```

#### Linux (Ubuntu/Debian)
```bash
sudo apt update && sudo apt install -y python3.11 python3.11-venv ffmpeg libcairo2-dev libpango1.0-dev pkg-config texlive-full
```

#### Windows
Install Python 3.11, FFmpeg (on `PATH`), and MiKTeX/TeX Live (`latex` + `dvisvgm` on `PATH`), then install Python dependencies inside a virtual environment.

### Python Environment Setup
```bash
python3.11 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install --upgrade pip
pip install -r requirements.txt
```

## Mathematical & Geometry Verification Tests
```bash
pytest -v
```

## Rendering Commands

### Render Individual Scenes
- **Scene 1 (Hook / Context):**
  ```bash
  python -m manim -qh --fps 30 scenes/scene_01_hook.py Scene01Hook
  ```
- **Scene 2 (Concept Introduction):**
  ```bash
  python -m manim -qh --fps 30 scenes/scene_02_function_surface.py Scene02FunctionSurface
  ```
- **Scene 3 (Visual Intuition — Partial Derivatives & Gradient):**
  ```bash
  python -m manim -qh --fps 30 scenes/scene_03_partial_derivatives_gradient.py Scene03PartialDerivativesGradient
  ```
- **Scene 4 (Worked Example & Proof of Steepest Increase):**
  ```bash
  python -m manim -qh --fps 30 scenes/scene_04_steepest_ascent_proof.py Scene04SteepestAscentProof
  ```
- **Scene 5 (Numerical Result, Contours & Zero-Gradient Caveat):**
  ```bash
  python -m manim -qh --fps 30 scenes/scene_05_interpretation_contours.py Scene05InterpretationContours
  ```
- **Scene 6 (Summary & Credits):**
  ```bash
  python -m manim -qh --fps 30 scenes/scene_06_summary_credits.py Scene06SummaryCredits
  ```

### Render Complete Video & Assemble Audio + Subtitles
```bash
# Quick low-quality draft (480p15)
python main.py --quality low --all --assemble

# Full production 1080p30 16:9 render + narration sync + SRT captions
python main.py --quality high --all --assemble
```

- **Final Video Output:** `output/gradient_animation_final.mp4` (1920×1080, 16:9, 30 fps)
- **Subtitles Output:** `subtitles/gradient_animation.srt`

## Narration & Subtitles Integration

1. Spoken cue texts live in `docs/NARRATION.md`.
2. `scripts/synthesize_narration.py` generates per-cue WAV clips under `assets/audio/cues/` using local F5-TTS (`F5TTS_v1_Base`) conditioned on `assets/audio/ref_8s.wav` and writes exact durations to `assets/audio/cues_manifest.json`.
3. Every scene uses `CueTimeline` (`components/reusable_animations.py`) so visual beats align strictly to measured speech duration and record exact timestamps to `assets/audio/scene_0X_timeline.json`.
4. `scripts/build_audio_and_subtitles.py` mixes the cue WAVs at their recorded timestamps into 48 kHz stereo scene audio tracks, muxes each scene, stitches the final MP4 via FFmpeg, and generates `subtitles/gradient_animation.srt`. No background music is added.

## Project Structure
```text
M3AV/
├── README.md
├── requirements.txt
├── pyproject.toml
├── config.py
├── math_core.py
├── main.py
├── scenes/
│   ├── scene_01_hook.py
│   ├── scene_02_function_surface.py
│   ├── scene_03_partial_derivatives_gradient.py
│   ├── scene_04_steepest_ascent_proof.py
│   ├── scene_05_interpretation_contours.py
│   └── scene_06_summary_credits.py
├── components/
│   ├── palette.py
│   ├── typography.py
│   ├── equations.py
│   ├── axes_helpers.py
│   ├── vector_helpers.py
│   ├── surface_helpers.py
│   └── reusable_animations.py
├── scripts/
│   ├── synthesize_narration.py
│   └── build_audio_and_subtitles.py
├── tests/
│   ├── test_math.py
│   └── test_visual_geometry.py
├── docs/
│   ├── STORYBOARD.md
│   ├── STORYBOARD.pdf
│   ├── NARRATION.md
│   ├── GLOSSARY.md
│   ├── MATHEMATICAL_VERIFICATION.md
│   ├── VIVA_PREPARATION.md
│   └── AI_DISCLOSURE_AND_CREDITS.md
├── assets/
│   └── audio/
├── subtitles/
│   └── gradient_animation.srt
└── output/
    └── gradient_animation_final.mp4
```

## Credits and AI Disclosure
See [docs/AI_DISCLOSURE_AND_CREDITS.md](docs/AI_DISCLOSURE_AND_CREDITS.md).
