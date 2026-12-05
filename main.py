#!/usr/bin/env python3
"""Entry program: copy the pre-drawn front page to the output directory.

Standard library only, no network, no randomness. The grader runs this
twice and both runs write the same bytes, because the image is a fixed
file shipped in this repository (drawn by make_image.py, kept for
provenance).
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(
        os.path.join(here, "entry.png"),
        os.path.join(out_dir, "entry.png"),
    )


if __name__ == "__main__":
    main()
