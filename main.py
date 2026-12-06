#!/usr/bin/env python3
"""Entry program for make.fun bounty news-image-20261205.

Deterministically copies the bundled image (source.png) to /output/entry.png.
No network, no randomness, no timestamps: two runs produce identical bytes.
Requires Python 3.13 (any Python 3 works). Run:  python3 main.py
"""
import hashlib
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "source.png")
DST_DIR = "/output"
DST = os.path.join(DST_DIR, "entry.png")


def _sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    if not os.path.isfile(SRC):
        raise FileNotFoundError(f"source image missing: {SRC}")
    os.makedirs(DST_DIR, exist_ok=True)
    shutil.copyfile(SRC, DST)
    if _sha256(SRC) != _sha256(DST):
        raise RuntimeError(f"output copy differs from source: {DST}")
    print("wrote", DST)


if __name__ == "__main__":
    main()
