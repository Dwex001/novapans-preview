#!/usr/bin/env python3
"""Tightens the hand-cut product images in assets/cut/.

The silhouette pass left ~1% of the black studio background inside the
alpha, so a dark halo shows when the image sits on white. This erodes the
mask by ~1% of the width, rebuilds the rim with the nearest interior
colour (no dark fringe survives), feathers one pixel and re-saves WebP.
Run from the repo root: python3 _build/recut.py
"""
import pathlib
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

ROOT = pathlib.Path(__file__).resolve().parent.parent
CUT = ROOT / "assets" / "cut"


def disk(r):
    y, x = np.ogrid[-r:r + 1, -r:r + 1]
    return (x * x + y * y) <= r * r


def recut(path: pathlib.Path, erode_frac=0.011, feat=0.7):
    im = Image.open(path).convert("RGBA")
    a = np.array(im).astype(np.float32)
    h, w = a.shape[:2]
    alpha = a[:, :, 3] / 255.0
    core = alpha > 0.5
    r = max(2, int(round(w * erode_frac)))
    tight = ndimage.binary_erosion(core, disk(r))
    if tight.sum() < 0.05 * core.sum():
        tight = ndimage.binary_erosion(core, disk(max(2, r // 2)))

    # nearest interior colour for every pixel: the rim never carries the backdrop
    idx = ndimage.distance_transform_edt(~tight, return_distances=False, return_indices=True)
    rgb = a[:, :, :3][tuple(idx)]

    edge = ndimage.gaussian_filter(tight.astype(np.float32), feat)
    alpha_out = np.clip(edge, 0, 1) * 255.0

    out = np.dstack([np.clip(rgb, 0, 255), alpha_out]).astype(np.uint8)
    img = Image.fromarray(out, "RGBA")
    img.save(path, "WEBP", quality=94, method=6)

    # the 44-96 px thumb that sits beside it
    thumb = path.with_name(path.stem + "-thumb.webp")
    t = img.copy()
    t.thumbnail((96, 96), Image.LANCZOS)
    t.save(thumb, "WEBP", quality=92, method=6)
    return path.name, r


if __name__ == "__main__":
    for f in sorted(CUT.glob("*.webp")):
        if f.stem.endswith("-thumb"):
            continue
        print(*recut(f))
