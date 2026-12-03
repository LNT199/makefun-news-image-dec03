"""Entry point: copy the rendered Thursday 3 December 2026 poster to the output directory.

The grader runs `python3 -P -s /bot/main.py` from a different working
directory, with the repo read-only and an empty writable output directory
at MAKEFUN_OUTPUT_DIR. It uses only the standard library, imports nothing
from the repo, and copies the pre-rendered entry.png that ships alongside
main.py into the output directory.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    src = os.path.join(HERE, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    print("Wrote", dst)


if __name__ == "__main__":
    main()
