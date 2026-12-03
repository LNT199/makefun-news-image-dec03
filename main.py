#!/usr/bin/env python3
"""Copy the bundled front-page image to the output directory.

Standard library only. The image is drawn by render_poster.py (kept in
this repository as the image's source); this program just places the
finished PNG at the location the competition expects.
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    target = Path(out_dir) / "entry.png"
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, target)


if __name__ == "__main__":
    main()
