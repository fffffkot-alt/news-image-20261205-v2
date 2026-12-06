#!/usr/bin/env python3
"""Entry program for make.fun bounty news-image-20261205.

Deterministically copies the bundled image (source.png) to /output/entry.png.
No network, no randomness, no timestamps: two runs produce identical bytes.
Requires Python 3.13 (any Python 3 works). Run:  python3 main.py
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "source.png")
DST_DIR = "/output"
DST = os.path.join(DST_DIR, "entry.png")


def main():
    os.makedirs(DST_DIR, exist_ok=True)
    shutil.copyfile(SRC, DST)
    print("wrote", DST)


if __name__ == "__main__":
    main()
