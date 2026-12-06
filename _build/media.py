#!/usr/bin/env python3
"""NovaPans shop media pipeline.

Downloads every listing image from the live store, cuts it out of its black
backdrop along the pan's real silhouette (an ellipse, not a circle), and writes
js/shop-data.js with the colours, note counts and films for each model.

Run from the repo root:  python3 _build/media.py
Needs the product JSON in _build/data/ (fetch_media() does that if missing).
"""
import json
import pathlib
import re
import urllib.request

import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "_build" / "data"
ASSETS = ROOT / "assets" / "shop"

PRODUCTS = {
    "starter": "https://www.novapans.com/products/all-starter-handpans.js",
    "premium": "https://www.novapans.com/products/all-premium-handpans.js",
}
ACCESSORIES = "https://www.novapans.com/collections/all-handpan-accessories/products.json?limit=50"

UA = {"User-Agent": "Mozilla/5.0"}


def fetch(url, dest):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        dest.write_bytes(r.read())
    return dest


def load_json(name, url):
    DATA.mkdir(parents=True, exist_ok=True)
    path = DATA / (name + ".json")
    if not path.exists():
        fetch(url, path)
    return json.loads(path.read_text())


def slug(text):
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return s[:60] or "finish"


def silhouette(im):
    """Alpha mask of the pan: everything that is not the black backdrop."""
    a = np.array(im.convert("L")).astype(np.int16)
    mask = a > 6
    mask = ndimage.median_filter(mask, size=3)
    # background = the dark region connected to the frame edge
    dark = ~mask
    seed = np.zeros_like(dark)
    seed[0, :] = dark[0, :]
    seed[-1, :] = dark[-1, :]
    seed[:, 0] = dark[:, 0]
    seed[:, -1] = dark[:, -1]
    bg = ndimage.binary_propagation(seed, mask=dark)
    pan = ~bg
    # keep the largest blob only
    lab, n = ndimage.label(pan)
    if n > 1:
        sizes = ndimage.sum(pan, lab, range(1, n + 1))
        pan = lab == (int(np.argmax(sizes)) + 1)
    pan = ndimage.binary_fill_holes(pan)
    pan = ndimage.binary_closing(pan, np.ones((5, 5)))
    return pan


def cut(src_path, out_webp, out_thumb, size=1200, thumb=96, pad=0.015):
    im = Image.open(src_path).convert("RGB")
    mask = silhouette(im)
    ys, xs = np.where(mask)
    if not len(xs):
        raise SystemExit("no pan found in %s" % src_path)
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    w, h = x1 - x0 + 1, y1 - y0 + 1
    pad_px = int(max(w, h) * pad)
    # square crop centred on the pan
    side = max(w, h) + pad_px * 2
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    left = int(round(cx - side / 2))
    top = int(round(cy - side / 2))

    canvas = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    rgba = im.convert("RGBA")
    alpha = Image.fromarray((mask * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(0.8))
    rgba.putalpha(alpha)
    canvas.paste(rgba, (-left, -top), rgba)
    out = canvas.resize((size, size), Image.LANCZOS)
    out.save(out_webp, "WEBP", quality=92, method=6)
    out.resize((thumb, thumb), Image.LANCZOS).save(out_thumb, "WEBP", quality=90, method=6)
    return out


def process_product(model, spec):
    data = spec
    opts = {o["name"]: o["values"] for o in data["options"]}
    colours = opts.get("COLOR", [])
    notes = [int(re.sub(r"\D", "", v)) for v in opts.get("NUMBER OF NOTES", []) if re.search(r"\d", v)]

    # colour -> image url
    by_colour = {}
    for v in data["variants"]:
        img = (v.get("featured_image") or {}).get("src")
        if img and v["option1"] not in by_colour:
            by_colour[v["option1"]] = img

    src_dir = ASSETS / model / "src"
    cut_dir = ASSETS / model / "cut"
    poster_dir = ASSETS / model / "posters"
    for d in (src_dir, cut_dir, poster_dir):
        d.mkdir(parents=True, exist_ok=True)

    images = []
    by_url = {}
    for colour in colours:
        url = by_colour.get(colour)
        if not url:
            continue
        url = "https:" + url if url.startswith("//") else url
        name = slug(colour)
        raw = src_dir / (name + ".jpg")
        if not raw.exists():
            fetch(url + ("&" if "?" in url else "?") + "width=1000", raw)
        cut_path = cut_dir / (name + ".webp")
        thumb_path = cut_dir / (name + "-thumb.webp")
        if not cut_path.exists() or not thumb_path.exists():
            cut(raw, cut_path, thumb_path)
        row = {"colour": colour, "img": str(cut_path.relative_to(ROOT)).replace("\\", "/"),
               "thumb": str(thumb_path.relative_to(ROOT)).replace("\\", "/")}
        by_url[url.split("?")[0]] = row
        images.append(row)

    # listing-order gallery (all images, even repeats of colours)
    gallery = []
    seen = set()
    for m in data.get("media", []):
        if m.get("media_type") == "image":
            src = m["preview_image"]["src"]
            key = src.split("?")[0]
            if key in seen:
                continue
            seen.add(key)
            if key in by_url:
                gallery.append(by_url[key])
                continue
            base = slug(src.split("/")[-1].split("?")[0].rsplit(".", 1)[0])
            path = cut_dir / (base + ".webp")
            if not path.exists():
                raw = src_dir / (base + ".jpg")
                if not raw.exists():
                    fetch(src + ("&" if "?" in src else "?") + "width=1000", raw)
                cut(raw, path, cut_dir / (base + "-thumb.webp"))
            gallery.append({"img": str(path.relative_to(ROOT)).replace("\\", "/"),
                            "thumb": str((cut_dir / (base + "-thumb.webp")).relative_to(ROOT)).replace("\\", "/")})
        elif m.get("media_type") == "video":
            sources = [s for s in m.get("sources", []) if s.get("format") == "mp4"]
            if not sources:
                continue
            sources.sort(key=lambda s: s.get("height", 0))
            mp4 = sources[min(1, len(sources) - 1)]["url"]
            pbase = slug(str(m["id"]).split("/")[-1])
            poster_src = m["preview_image"]["src"]
            poster = poster_dir / (pbase + ".jpg")
            if not poster.exists():
                fetch(poster_src + ("&" if "?" in poster_src else "?") + "width=900", poster)
            gallery.append({"video": mp4,
                            "poster": str(poster.relative_to(ROOT)).replace("\\", "/")})

    return {
        "title": data["title"],
        "price": "$%s" % ("{:,.0f}".format(min(v["price"] for v in data["variants"]) / 100)),
        "colours": images,
        "notes": notes,
        "gallery": gallery,
    }


def main():
    out = {}
    for model, url in PRODUCTS.items():
        data = load_json(model, url)
        out[model] = process_product(model, data)
        print(model, len(out[model]["colours"]), "colours,", len(out[model]["gallery"]), "gallery items")

    # accessories
    acc = load_json("accessories", ACCESSORIES)
    acc_rows = []
    acc_dir = ASSETS / "accessories"
    acc_dir.mkdir(parents=True, exist_ok=True)
    for p in acc["products"]:
        if not p["images"]:
            continue
        src = p["images"][0]["src"]
        base = slug(p["handle"])
        raw = acc_dir / (base + ".jpg")
        if not raw.exists():
            fetch(src + ("&" if "?" in src else "?") + "width=900", raw)
        thumb = acc_dir / (base + ".webp")
        if not thumb.exists():
            Image.open(raw).convert("RGB").resize((600, 600), Image.LANCZOS).save(thumb, "WEBP", quality=88)
        acc_rows.append({
            "title": p["title"],
            "handle": p["handle"],
            "price": "$%s" % ("{:,.0f}".format(float(p["variants"][0]["price"]))),
            "img": str(thumb.relative_to(ROOT)).replace("\\", "/"),
        })

    js = "window.SHOP_DATA = " + json.dumps({"models": out, "accessories": acc_rows}, indent=1) + ";\n"
    (ROOT / "js" / "shop-data.js").write_text(js)
    print("wrote js/shop-data.js", len(js) // 1024, "KB")


if __name__ == "__main__":
    main()
