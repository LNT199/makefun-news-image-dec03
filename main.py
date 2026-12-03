"""Entry program for the 3 December 2026 world-news poster.

The poster image (entry.png, exactly 1024x1024) is rendered offline by
render_poster.py and shipped next to this file. This program only copies it
into the output directory: a plain copy keeps the deliverable byte-stable and
avoids importing the renderer (PIL) at run time, so the entry works with the
standard library alone.
"""

import os
import shutil
import sys


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dest)
    os.chmod(dest, 0o644)
    print(dest)


if __name__ == "__main__":
    main()
