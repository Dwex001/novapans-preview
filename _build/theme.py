#!/usr/bin/env python3
"""Package the static preview as an uploadable Shopify theme (draft).

  python3 _build/theme.py            # writes build/novapans-theme/ and the zip

Home is index.liquid, the shop is collection.liquid, the product page is
product.liquid and the cart is cart.liquid. Every other page is a snippet,
served by 404.liquid from its own path (/pages/<name>), so no Page objects
have to exist for the draft to be clickable. Assets keep their folders and
are addressed through asset_url; the page scripts get NP_ASSET_BASE so their
JSON image paths resolve on the Shopify CDN.
"""
import json
import pathlib
import re
import shutil
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "build" / "novapans-theme"
SHOP = ROOT / "_build" / "shop"
ZIP = ROOT / "build" / "NovaPans Design Preview.zip"

# page file -> (snippet slug) for everything that is not one of the four routes
SNIPPETS = [
    "starter", "accessories", "blog", "learn", "videos", "choose", "faq", "contact",
    "orders", "play", "players", "reviews", "story", "login", "privacy",
    "terms", "returns",
]
BLOG_POSTS = [
    "blog-432-vs-440", "blog-beginner-songs", "blog-care", "blog-first-handpan",
    "blog-how-a-handpan-is-made", "blog-nine-or-twelve", "blog-practice-ten-minutes",
    "blog-recording-the-handpan", "blog-scales-explained", "blog-the-ding",
    "blog-tuning-drift", "blog-used-handpan",
]

PRODUCT_HANDLES = {"starter": "all-starter-handpans", "g7": "all-premium-handpans", "premium": "all-premium-handpans"}


def page_route(path, query, frag):
    """Where a link to a preview page should point inside Shopify."""
    if path in ("index.html", ""):
        out = "/"
    elif path == "shop.html":
        out = "/collections/all"
    elif path == "product.html":
        model = ""
        for part in query.split("&"):
            if part.startswith("model="):
                model = part.split("=", 1)[1]
        handle = PRODUCT_HANDLES.get(model, PRODUCT_HANDLES["starter"])
        out = "/products/" + handle
    elif path == "cart.html":
        out = "/cart"
    elif path in ("portal.html", "sku-portal.html"):
        out = "#"
    elif path.endswith(".html"):
        out = "/pages/" + path[:-5]
    elif path.startswith("/"):
        out = path
    else:
        out = "#"
    if query and out.startswith("/"):
        out += "?" + query
    if frag:
        out += "#" + frag
    return out


def route_href(url):
    if not url or url.startswith(("http://", "https://", "mailto:", "tel:", "#", "//")):
        return url
    if url.startswith("/") and not url.endswith(".html"):
        return url
    path, _, frag = url.partition("#")
    path, _, query = path.partition("?")
    return page_route(path, query, frag)


ASSET_ATTR = re.compile(r'(src|href|poster)="assets/([^"]+)"')
SCRIPT_SRC = re.compile(r'src="js/([^"]+)"')
LINK_HREF = re.compile(r'href="([^"]+)"')
STYLE_URL = re.compile(r'url\((assets/[^)]+)\)')


from PIL import Image as PILImage

def dims(asset_path):
    f = ROOT / "assets" / asset_path
    if not f.exists():
        f = ROOT / asset_path
    try:
        with PILImage.open(f) as im:
            return im.size
    except Exception:
        return None


IMG_TAG = re.compile(r"<img\b[^>]*>")
YT_SRC = re.compile(r"src=\"https://i\.ytimg\.com/vi/[^/]+/([a-z0-9]+)\.jpg\"")
IMG_SRC = re.compile(r"src=\"\{\{ '([^']+)' \| asset_url \}\}\"")


def size_images(html):
    def fix(m):
        tag = m.group(0)
        if "width=" in tag and "height=" in tag:
            return tag
        yt = YT_SRC.search(tag)
        if yt:
            name = yt.group(1)
            wh = {"maxresdefault": (1280, 720), "sddefault": (640, 480),
                  "hqdefault": (480, 360), "mqdefault": (320, 180)}.get(name, (480, 360))
            return tag.replace("<img ", '<img width="%d" height="%d" ' % wh, 1)
        src = IMG_SRC.search(tag)
        if not src:
            return tag
        wh = dims(src.group(1))
        if not wh:
            return tag
        return tag.replace("<img ", '<img width="%d" height="%d" ' % wh, 1)

    return IMG_TAG.sub(fix, html)


def rewrite_body(html):
    html = STYLE_URL.sub(lambda m: "url({{ '" + m.group(1)[7:] + "' | asset_url }})", html)
    html = ASSET_ATTR.sub(lambda m: '%s="{{ \'%s\' | asset_url }}"' % (m.group(1), m.group(2)), html)
    html = SCRIPT_SRC.sub(lambda m: 'src="{{ \'js/%s\' | asset_url }}"' % m.group(1), html)

    def link(m):
        return 'href="%s"' % route_href(m.group(1))

    html = LINK_HREF.sub(link, html)
    # parser blocking scripts are what the theme linter flags; defer keeps order
    html = re.sub(r'<script src="([^"]+)"></script>', r'<script src="\1" defer></script>', html)
    html = size_images(html)
    # internal tools stay out of the store copy
    html = html.replace('<a href="#" style="color:inherit">Team Inbox</a> · ', "")
    # the cart link in the header carries the real count
    html = html.replace("Cart (0)", "Cart ({{ cart.item_count }})")
    # the account link goes to the store's real account, not the mock login page
    html = html.replace('href="/pages/login"', 'href="{{ routes.account_url }}"')
    return html


def body_of(path):
    s = path.read_text()
    m = re.search(r"<body[^>]*>(.*)</body>", s, re.S)
    body = m.group(1)
    # the live storefront does not show the internal inbox link or a preview stamp
    body = re.sub(r'<span><a href="portal\.html"[^<]*</a> · <span id="buildStamp">[^<]*</span></span>', "", body)
    body = body.replace('id="buildStamp">Live Preview<', 'id="buildStamp">Live<')
    return rewrite_body(body)


def rewrite_js(text):
    # markup built inside a JS string: break out of the quote and concatenate
    text = text.replace('src="assets/logo.png"', 'src="\' + NP_BASE + \'logo.png"')
    text = re.sub(r'"assets/', 'NP_BASE + "', text)
    text = re.sub(r"'assets/", "NP_BASE + '", text)

    def link(m):
        return '"%s"' % route_href(m.group(1))

    return re.sub(r'"((?:[a-z0-9-]+\.html)(?:\?[^"]*)?)"', link, text)


LAYOUT = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{% if page_title and template.name != 'index' %}{{ page_title }} — {{ shop.name }}{% else %}NovaPans Handpans — Handpan Drums Built By Hand{% endif %}</title>
<meta name="description" content="{% if page_description %}{{ page_description | escape }}{% else %}Handpans built and tuned by hand since 2016 — nitrided and stainless steel, 9 to 25 notes, free worldwide shipping.{% endif %}">
{{ content_for_header }}
<link rel="icon" href="{{ 'favicon-32.png' | asset_url }}" sizes="32x32" type="image/png">
<link rel="icon" href="{{ 'favicon.png' | asset_url }}" sizes="64x64" type="image/png">
<link rel="apple-touch-icon" href="{{ 'favicon-180.png' | asset_url }}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{{ 'css/site.css' | asset_url }}">
<link rel="stylesheet" href="{{ 'css/chat.css' | asset_url }}">
{% assign np_probe = 'logo.png' | asset_url %}
<script>
window.NP_ASSET_BASE = {{ np_probe | split: 'logo.png' | first | json }};
window.NP_BASE = window.NP_ASSET_BASE;
(function(){try{var t=localStorage.getItem("np-theme");if(!t){t=window.matchMedia("(prefers-color-scheme: light)").matches?"light":"dark";}document.documentElement.setAttribute("data-theme",t);}catch(e){document.documentElement.setAttribute("data-theme","dark");}})();
</script>
</head>
<body>
{{ content_for_layout }}
</body>
</html>
"""

NOT_FOUND = """<section class="wrap page-head">
  <p class="eyebrow">Page Not Found</p>
  <h1>We Could Not Find That Page</h1>
  <p class="lede">The link may be old, or the page may have moved. The handpans, the free lessons, the scales and the cart are all one click away.</p>
  <div style="display:flex; gap:0.7rem; flex-wrap:wrap; margin-top:1.2rem">
    <a class="btn" href="/">Home</a>
    <a class="btn ghost" href="/collections/all">Shop All Handpans</a>
    <a class="btn ghost" href="/cart">Cart</a>
  </div>
</section>"""


def snippet_router(assign="{% assign np_seg = request.path | split: '/' | last %}"):
    lines = ["<div class=\"np-route\">",
             assign,
             "{% case np_seg %}"]
    for name in SNIPPETS + BLOG_POSTS:
        lines.append("{% when '" + name + "' %}{% render 'np-" + name + "' %}")
    lines.append("{% else %}")
    lines.append(NOT_FOUND)
    lines.append("{% endcase %}")
    lines.append("</div>")
    return "\n".join(lines)


STUB = """<section class="wrap page-head">
  <p class="eyebrow">NovaPans</p>
  <h1>%(title)s</h1>
  <p class="lede">This page is part of the NovaPans storefront. Start from the home page or the shop.</p>
  <div style="display:flex; gap:0.7rem; flex-wrap:wrap; margin-top:1.2rem">
    <a class="btn" href="/">Home</a>
    <a class="btn ghost" href="/collections/all">Shop All Handpans</a>
  </div>
</section>"""


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    for d in ("assets", "config", "layout", "locales", "snippets", "templates", "templates/customers"):
        (OUT / d).mkdir(parents=True, exist_ok=True)

    # css + js
    for css in (ROOT / "css").glob("*.css"):
        dest = OUT / "assets" / "css" / css.name
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(css, dest)
    for js in (ROOT / "js").glob("*.js"):
        dest = OUT / "assets" / "js" / js.name
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(rewrite_js(js.read_text()))

    # the favicons sit at the repo root in the static build
    for icon in ("favicon-32.png", "favicon.png", "favicon-180.png"):
        shutil.copy2(ROOT / icon, OUT / "assets" / icon)

    # every image, font and fragment the pages use
    for item in (ROOT / "assets").rglob("*"):
        if item.is_file():
            dest = OUT / "assets" / item.relative_to(ROOT / "assets")
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(item, dest)

    (OUT / "layout" / "theme.liquid").write_text(LAYOUT)

    (OUT / "templates" / "index.liquid").write_text(body_of(ROOT / "index.html") + "\n")

    # the three shopping pages are written for real products, variants and the cart
    for name in ("collection", "product", "cart"):
        (OUT / "templates" / (name + ".liquid")).write_text((SHOP / (name + ".liquid")).read_text())
    shutil.copy2(SHOP / "shop.js", OUT / "assets" / "js" / "shop.js")

    for name in SNIPPETS + BLOG_POSTS:
        (OUT / "snippets" / ("np-%s.liquid" % name)).write_text(body_of(ROOT / (name + ".html")) + "\n")

    (OUT / "templates" / "404.liquid").write_text(snippet_router() + "\n")

    # a page that exists in the store gets the same design, matched on its handle
    (OUT / "templates" / "page.liquid").write_text(
        snippet_router("{% assign np_seg = page.handle %}") + "\n"
    )

    for name, title in [
        ("blog", "The Journal"), ("article", "Journal Post"), ("list-collections", "Collections"),
        ("search", "Search"), ("gift_card", "Gift Card"),
    ]:
        (OUT / "templates" / (name + ".liquid")).write_text(STUB % {"title": title} + "\n")
    for name, title in [
        ("login", "Sign In"), ("register", "Create An Account"), ("account", "Your Account"),
        ("order", "Your Order"), ("addresses", "Your Addresses"),
        ("activate_account", "Activate Your Account"), ("reset_password", "Reset Your Password"),
    ]:
        (OUT / "templates" / "customers" / (name + ".liquid")).write_text(STUB % {"title": title} + "\n")

    (OUT / "config" / "settings_schema.json").write_text(json.dumps([{
        "name": "theme_info",
        "theme_name": "NovaPans 2027",
        "theme_version": "1.0.0",
        "theme_author": "NovaPans",
        "theme_documentation_url": "https://www.novapans.com",
        "theme_support_url": "https://www.novapans.com",
    }], indent=2))
    (OUT / "config" / "settings_data.json").write_text(json.dumps({"current": {}}, indent=2))
    (OUT / "locales" / "en.default.json").write_text(json.dumps({
        "general": {"meta": {"tags": "Tagged \"{{ tags }}\"", "page": "Page {{ page }}"}},
        "products": {"product": {"add_to_cart": "Add To Cart", "sold_out": "Sold Out", "unavailable": "Unavailable"}},
    }, indent=2))

    if ZIP.exists():
        ZIP.unlink()
    with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(OUT.rglob("*")):
            if f.is_file():
                z.write(f, f.relative_to(OUT))
    print("wrote", ZIP, round(ZIP.stat().st_size / 1e6, 1), "MB")
    print("files", sum(1 for _ in OUT.rglob("*") if _.is_file()))


if __name__ == "__main__":
    main()
