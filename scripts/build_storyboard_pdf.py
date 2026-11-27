"""Compile docs/STORYBOARD.tex -> docs/STORYBOARD.pdf via xelatex."""

from __future__ import annotations

import subprocess
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = PROJECT_ROOT / "docs"
TEX_PATH = DOCS_DIR / "STORYBOARD.tex"


def main() -> None:
    if not TEX_PATH.exists():
        raise FileNotFoundError(f"Missing LaTeX storyboard source: {TEX_PATH}")
    subprocess.run(
        ["xelatex", "-interaction=nonstopmode", "-output-directory", str(DOCS_DIR), str(TEX_PATH)],
        check=True,
    )
    # Run twice for clean page numbering/TOC references
    subprocess.run(
        ["xelatex", "-interaction=nonstopmode", "-output-directory", str(DOCS_DIR), str(TEX_PATH)],
        check=True,
    )
    for ext in [".aux", ".log", ".out"]:
        aux = DOCS_DIR / f"STORYBOARD{ext}"
        if aux.exists():
            aux.unlink()
    print(f"Generated {DOCS_DIR / 'STORYBOARD.pdf'}")


if __name__ == "__main__":
    main()
