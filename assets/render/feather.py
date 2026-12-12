"""Feather render alpha toward the frame edges so floor shadows never end in a hard line.
usage: python3 feather.py SRC_DIR DST_DIR"""
import sys, pathlib
import numpy as np
from PIL import Image

src, dst = map(pathlib.Path, sys.argv[1:3])
dst.mkdir(parents=True, exist_ok=True)
for f in sorted(src.glob("*.png")):
    im = np.asarray(Image.open(f).convert("RGBA")).astype(np.float32)
    h, w = im.shape[:2]
    y, x = np.mgrid[0:h, 0:w]
    d = np.sqrt(((x / w - 0.5) / 0.5) ** 2 + ((y / h - 0.6) / 0.42) ** 2)
    t = np.clip((d - 0.62) / (1.0 - 0.62), 0, 1)
    fall = 1 - t * t * (3 - 2 * t)
    im[..., 3] *= fall
    Image.fromarray(im.astype(np.uint8)).save(dst / f.name, optimize=True)
    print("feathered", f.name)
