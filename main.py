"""Entry point: draw the Thursday 3 December 2026 poster.

Run with `python main.py`. It renders the whole front page with
render_poster.py and saves it as entry.png in this directory.
"""
import os

from render_poster import build_poster

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out = build_poster()
    print("Wrote", out)


if __name__ == "__main__":
    main()
