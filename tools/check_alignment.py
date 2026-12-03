"""Check that a Meshy edit lines up with the master Rufus image.

Usage:
    python tools/check_alignment.py art-source/meshy/02_base_v2_MASTER.png art-source/meshy/D_happy.png

Prints how closely the two outlines overlap (aim for 96% or more) and how much
each horizontal band of the picture changed. A good expression edit changes the
eye and mouth bands (roughly 256 to 640 pixels down) and almost nothing else.
"""
import sys

import numpy as np
from PIL import Image


def main(master_path, edit_path):
    a = np.asarray(Image.open(master_path).convert("L"), dtype=float)
    b = np.asarray(Image.open(edit_path).convert("L"), dtype=float)
    if a.shape != b.shape:
        sys.exit(f"Sizes differ: {a.shape} and {b.shape}. Both images must be the same size.")
    sa, sb = a < 235, b < 235
    overlap = 100 * (sa & sb).sum() / (sa | sb).sum()
    print(f"Outline overlap: {overlap:.1f}%")
    d = np.abs(a - b)
    bands = " ".join(f"{y}:{d[y:y + 128].mean():.0f}" for y in range(0, a.shape[0], 128))
    print("Change by band (top to bottom):", bands)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
