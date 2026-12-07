#!/usr/bin/env python3
"""Re-cut shop pans with a geometric (disc) silhouette.

The luminance silhouette followed the shadow under each handpan, so the lower
rim came back with a taper: a soft grey band, then nothing, which reads as the
bottom of the pan being rubbed out. A handpan is a disc, so the mask is fitted
to the pan's own outline (least-squares circle from the parts of the edge that
are not shadowed) and cut to that, sampling the photograph itself.

Run from the repo root:  python3 _build/recut_disc.py [model ...]
"""
import pathlib
import sys

import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets" / "shop"


def rough(im, th=6):
    a = np.array(im.convert("L")).astype(np.int16)
    mask = ndimage.median_filter(a > th, size=3)
    dark = ~mask
    seed = np.zeros_like(dark)
    seed[0, :] = dark[0, :]
    seed[-1, :] = dark[-1, :]
    seed[:, 0] = dark[:, 0]
    seed[:, -1] = dark[:, -1]
    bg = ndimage.binary_propagation(seed, mask=dark)
    pan = ~bg
    lab, n = ndimage.label(pan)
    if n > 1:
        sizes = ndimage.sum(pan, lab, range(1, n + 1))
        pan = lab == (int(np.argmax(sizes)) + 1)
    return ndimage.binary_fill_holes(pan)


def silhouette(im):
    """Pan silhouette that does not run off the frame.

    Most listing photos sit on pure black, so the darkest threshold that keeps
    the blob inside the frame is the pan itself. A few gallery shots use a dark
    grey sweep that the lowest threshold cannot separate, so the threshold is
    raised until the blob pulls away from the border.
    """
    h, w = im.size[::-1]
    best = None
    for th in (6, 8, 10, 12, 15, 18, 22, 26, 30):
        m = rough(im, th)
        ys, xs = np.where(m)
        if not len(xs):
            continue
        touches = xs.min() <= 1 or ys.min() <= 1 or xs.max() >= w - 2 or ys.max() >= h - 2
        lab, n = ndimage.label(m)
        if n > 1:
            sizes = ndimage.sum(m, lab, range(1, n + 1))
            m = lab == (int(np.argmax(sizes)) + 1)
        m = ndimage.binary_fill_holes(m)
        ys, xs = np.where(m)
        if touches:
            best = m if best is None else best
            continue
        # a plausible pan fills a good part of the frame and is roughly round
        bw, bh = xs.max() - xs.min(), ys.max() - ys.min()
        if bw < 0.4 * w or bh < 0.4 * h:
            continue
        if abs(bw - bh) > 0.25 * max(bw, bh):
            continue
        best = m
        break
    if best is None:
        best = rough(im)
    return best


def mirror_bottom(mask):
    """Restore a shadowed lower rim from the pan's own top outline."""
    ys, xs = np.where(mask)
    cy = (ys.min() + ys.max()) / 2
    out = mask.copy()
    for y in range(int(cy), mask.shape[0]):
        src = int(round(2 * cy - y))
        if 0 <= src < mask.shape[0]:
            out[y] |= mask[src]
    out = ndimage.binary_fill_holes(out)
    return ndimage.binary_closing(out, np.ones((5, 5)))


def fit_circle(mask):
    """Least-squares circle through the top half of the pan's edge.

    The bottom edge is the unreliable one (shadow), so it is left out of the fit.
    """
    edge = mask ^ ndimage.binary_erosion(mask, np.ones((3, 3)))
    ys, xs = np.where(edge)
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    cx0, cy0 = (x0 + x1) / 2, (y0 + y1) / 2
    keep = ys < cy0 + 0.15 * (y1 - y0)
    xs, ys = xs[keep].astype(float), ys[keep].astype(float)
    # algebraic circle fit: x^2+y^2 + D x + E y + F = 0
    A = np.column_stack([xs, ys, np.ones_like(xs)])
    b = -(xs ** 2 + ys ** 2)
    (D, E, F), *_ = np.linalg.lstsq(A, b, rcond=None)
    cx, cy = -D / 2, -E / 2
    r = np.sqrt(cx ** 2 + cy ** 2 - F)
    return cx, cy, r, (x0, x1, y0, y1)


def disc_mask(shape, cx, cy, r, grow=1.004):
    h, w = shape
    yy, xx = np.ogrid[:h, :w]
    d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2)
    return d <= r * grow


def recut(src_path, out_webp, out_thumb, size=1200, thumb=96):
    im = Image.open(src_path).convert("RGB")
    m = mirror_bottom(silhouette(im))
    cx, cy, r, (x0, x1, y0, y1) = fit_circle(m)
    # sanity: fitted radius must sit close to the measured outline
    measured = max(x1 - x0, y1 - y0) / 2
    if not (0.9 * measured < r < 1.15 * measured):
        print("  ! fit off", src_path.name, round(r, 1), round(measured, 1))
    disc = disc_mask(im.size[::-1], cx, cy, r)
    ys, xs = np.where(disc)
    side = max(xs.max() - xs.min(), ys.max() - ys.min()) + int(2 * 0.015 * max(xs.max() - xs.min(), ys.max() - ys.min()))
    side = int(round(side))
    ccx, ccy = (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2
    left, top = int(round(ccx - side / 2)), int(round(ccy - side / 2))

    canvas = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    rgba = im.convert("RGBA")
    alpha = Image.fromarray((disc * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(0.7))
    rgba.putalpha(alpha)
    canvas.paste(rgba, (-left, -top), rgba)
    out = canvas.resize((size, size), Image.LANCZOS)
    out.save(out_webp, "WEBP", quality=92, method=6)
    out.resize((thumb, thumb), Image.LANCZOS).save(out_thumb, "WEBP", quality=90, method=6)
    return out


def main(models):
    for model in models:
        src_dir = ASSETS / model / "src"
        cut_dir = ASSETS / model / "cut"
        for src in sorted(src_dir.glob("*.jpg")):
            out = cut_dir / (src.stem + ".webp")
            if not out.exists():
                print("skip (no cut to replace):", src.name)
                continue
            recut(src, out, cut_dir / (src.stem + "-thumb.webp"))
            print("recut", model, src.stem)


if __name__ == "__main__":
    main(sys.argv[1:] or ["starter", "premium"])
