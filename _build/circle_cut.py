#!/usr/bin/env python3
"""Cuts a product photo to a perfectly round disc, centred on the pan.

The photographic cut follows the instrument's real rim, which is ~1% ragged,
and the pan is a pixel or two off the centre of its frame. On the virtual
handpan that reads as a wobbly black edge. This rebuilds the alpha as a true
circle around the pan's own centre, just inside the rim, with the rim colour
carried to the edge.

    python3 _build/circle_cut.py assets/shop/premium/cut/gold-polished.webp
"""
import sys
import pathlib
import numpy as np
from PIL import Image, ImageFilter

ROOT = pathlib.Path(__file__).resolve().parent.parent


def circle_cut(path, radius_frac=0.4667, feather=1.4):
    path = pathlib.Path(path)
    im = Image.open(path).convert("RGBA")
    a = np.array(im).astype(np.float32)
    h, w = a.shape[:2]
    alpha = a[:, :, 3] / 255.0
    ys, xs = np.mgrid[0:h, 0:w]
    cx = (alpha * xs).sum() / alpha.sum()
    cy = (alpha * ys).sum() / alpha.sum()

    # centre the pan in the frame (whole-pixel shift; the wrap seam lands
    # outside the circle and is thrown away)
    dx, dy = int(round(w / 2 - cx)), int(round(h / 2 - cy))
    if dx or dy:
        a = np.roll(np.roll(a, dy, axis=0), dx, axis=1)

    r = radius_frac * w
    yy, xx = np.mgrid[0:h, 0:w]
    dist = np.hypot(xx - w / 2, yy - h / 2)
    disc = (dist <= r).astype(np.float32)
    soft = np.array(Image.fromarray((disc * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(feather))) / 255.0

    out = a.copy()
    out[:, :, 3] = np.clip(soft, 0, 1) * 255.0
    img = Image.fromarray(out.astype(np.uint8), "RGBA")
    img.save(path, "WEBP", quality=94, method=6)
    thumb = path.with_name(path.stem + "-thumb.webp")
    t = img.copy()
    t.thumbnail((96, 96), Image.LANCZOS)
    t.save(thumb, "WEBP", quality=92, method=6)
    return path.name, round(cx, 1), round(cy, 1), round(r, 1)


if __name__ == "__main__":
    for f in sys.argv[1:]:
        print(circle_cut(f))
