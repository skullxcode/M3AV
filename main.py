"""Render entry point for The Gradient Vector animation project.

Examples:
    python main.py --quality low --scenes 1 2
    python main.py --quality high --all --assemble
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

SCENE_SPECS = {
    1: ("scenes/scene_01_hook.py", "Scene01Hook", "scene_01"),
    2: ("scenes/scene_02_function_surface.py", "Scene02FunctionSurface", "scene_02"),
    3: ("scenes/scene_03_partial_derivatives_gradient.py", "Scene03PartialDerivativesGradient", "scene_03"),
    4: ("scenes/scene_04_steepest_ascent_proof.py", "Scene04SteepestAscentProof", "scene_04"),
    5: ("scenes/scene_05_interpretation_contours.py", "Scene05InterpretationContours", "scene_05"),
    6: ("scenes/scene_06_summary_credits.py", "Scene06SummaryCredits", "scene_06"),
}

QUALITY_FLAGS = {
    "low": ["-ql", "--fps", "15"],
    "medium": ["-qm", "--fps", "30"],
    "high": ["-qh", "--fps", "30"],
}


def run_cmd(cmd: list[str]) -> None:
    print("+", " ".join(cmd))
    subprocess.run(cmd, check=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="Render Gradient Vector Manim scenes.")
    parser.add_argument("--quality", choices=["low", "medium", "high"], default="low")
    parser.add_argument("--scenes", type=int, nargs="*", default=[1, 2, 3, 4, 5, 6])
    parser.add_argument("--all", action="store_true", help="Render all 6 scenes")
    parser.add_argument("--assemble", action="store_true", help="Assemble final MP4 + audio + SRT")
    parser.add_argument("--disable-caching", action="store_true")
    args = parser.parse_args()

    selected = list(SCENE_SPECS.keys()) if args.all else args.scenes
    q_flags = QUALITY_FLAGS[args.quality]

    for idx in selected:
        file_path, cls_name, _ = SCENE_SPECS[idx]
        cmd = [sys.executable, "-m", "manim", *q_flags]
        if args.disable_caching:
            cmd.append("--disable_caching")
        cmd.extend([file_path, cls_name])
        run_cmd(cmd)

    if args.assemble:
        run_cmd([sys.executable, "scripts/build_audio_and_subtitles.py", "--quality", args.quality])


if __name__ == "__main__":
    main()
