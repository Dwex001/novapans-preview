#!/usr/bin/env python3
"""Builds the interior pages of the NovaPans redesign mock from one shell.

Run from the repo root:  python3 _build/build.py
Every page is plain static HTML, so GitHub Pages serves it as-is.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import journal

ROOT = pathlib.Path(__file__).resolve().parent.parent

NAV = [
    ("shop.html", "Shop"),
    ("learn.html", "Learn"),
    ("reviews.html", "Reviews"),
    ("story.html", "Story"),
    ("orders.html", "Support"),
]

THEME_SCRIPT = (
    '<script>(function(){try{var t=localStorage.getItem("np-theme");'
    'if(!t){t=window.matchMedia("(prefers-color-scheme: light)").matches?"light":"dark";}'
    'document.documentElement.setAttribute("data-theme",t);}'
    'catch(e){document.documentElement.setAttribute("data-theme","dark");}})();</script>'
)

THEME_BUTTON = """      <button class="theme-btn" id="themeToggle" type="button" aria-label="Switch to light mode">
        <svg class="sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4.2"/><path d="M12 2.5v2.3M12 19.2v2.3M2.5 12h2.3M19.2 12h2.3M5.2 5.2l1.6 1.6M17.2 17.2l1.6 1.6M18.8 5.2l-1.6 1.6M6.8 17.2l-1.6 1.6"/></svg>
        <svg class="moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.5A8.2 8.2 0 1 1 9.5 4a6.6 6.6 0 0 0 10.5 10.5z"/></svg>
      </button>"""


def head(title, description):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="icon" href="favicon-32.png" sizes="32x32" type="image/png">
<link rel="icon" href="favicon.png" sizes="64x64" type="image/png">
<link rel="apple-touch-icon" href="favicon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/site.css">
<link rel="stylesheet" href="css/chat.css">
{THEME_SCRIPT}
</head>
<body>
"""


CART_ICON = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 7h12l-1.2 11.2a2 2 0 0 1-2 1.8H9.2a2 2 0 0 1-2-1.8L6 7z"/>'
             '<path d="M9 7V6a3 3 0 0 1 6 0v1"/></svg>')

ACCOUNT_BUTTON = """      <a class="account" href="login.html" id="accountBtn" aria-label="Your Account">
        <span class="account-av" id="accountAv"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="9.2" r="3.4"/><path d="M5.4 19.4a6.9 6.9 0 0 1 13.2 0"/></svg></span>
      </a>"""

MENU = {
    "shop.html": [("All Handpans", "shop.html"), ("Starter Handpans", "starter.html"), ("Starter Handpan", "product.html?model=starter"),
                  ("Premium Handpan", "product.html?model=g7"), ("Accessories", "accessories.html"),
                  ("Compare Models", "index.html#compare")],
    "learn.html": [("Learn The Handpan", "learn.html"), ("How To Choose", "choose.html"),
                   ("Handpan Videos", "videos.html"), ("The Virtual Handpan", "play.html"),
                   ("The Journal", "blog.html"),
                   ("The NovaPans App", "learn.html#app"), ("Patterns", "learn.html#patterns"),
                   ("Those Who Play NovaPans", "players.html")],
    "orders.html": [("Track An Order", "orders.html"), ("Questions", "faq.html"),
                    ("Returns", "returns.html"), ("Contact", "contact.html")],
}

MOBILE_LINKS = [("All Handpans", "shop.html"), ("Starter Handpans", "starter.html"), ("Accessories", "accessories.html"),
                ("Learn The Handpan", "learn.html"), ("How To Choose", "choose.html"),
                ("Handpan Videos", "videos.html"), ("The Virtual Handpan", "play.html"), ("The Journal", "blog.html"), ("Reviews", "reviews.html"), ("Our Story", "story.html"),
                ("Those Who Play NovaPans", "players.html"),
                ("Track An Order", "orders.html"), ("Questions", "faq.html"),
                ("Returns", "returns.html"), ("Contact", "contact.html"), ("Cart", "cart.html")]


def header(current):
    items = []
    for href, label in NAV:
        menu = MENU.get(href)
        if menu:
            links = "\n".join('          <a href="%s">%s</a>' % (h, t) for t, h in menu)
            items.append(
                '      <div class="has-menu">\n'
                '        <a href="%s"%s>%s <i class="caret" aria-hidden="true"></i></a>\n'
                '        <div class="menu">\n%s\n        </div>\n'
                '      </div>' % (href, ' aria-current="page"' if href == current else "", label, links)
            )
        else:
            items.append('      <a href="%s"%s>%s</a>' % (href, ' aria-current="page"' if href == current else "", label))
    nav = "\n".join(items)
    mobile = "\n".join('      <a href="%s">%s</a>' % (h, t) for t, h in MOBILE_LINKS)
    return f"""
<header class="site">
  <div class="wrap header-in">
    <a class="brand" href="index.html"><img class="mark" src="assets/logo.png" alt="" width="38" height="38"><span class="lockup"><b>NovaPans</b><span>Handpans</span></span></a>
    <nav class="main" aria-label="Main">
{nav}
    </nav>
    <div class="header-cta">
      <a class="cart" href="cart.html" aria-label="Cart">{CART_ICON}<span>Cart (0)</span></a>
{ACCOUNT_BUTTON}
{THEME_BUTTON}
      <a class="btn small" href="index.html#finder">Find Your Handpan</a>
      <button class="menu-btn" id="menuBtn" type="button" aria-label="Menu" aria-expanded="false"><span class="menu-label">Menu</span><span></span><span></span><span></span></button>
    </div>
  </div>
  <div class="mobile-menu" id="mobileMenu" hidden>
    <div class="wrap">
{mobile}
    </div>
  </div>
</header>
"""


FOOTER = """
<footer class="site">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <a class="brand" href="index.html" style="margin-bottom:0.8rem"><img class="mark" src="assets/logo.png" alt="" width="38" height="38"><span class="lockup"><b>NovaPans</b><span>Handpans</span></span></a>
        <p class="small" style="max-width:32ch"><a href="story.html">Handpans made accessible for 5,000 people since 2016.</a></p>
        <p class="small" style="margin-top:0.8rem"><a href="reviews.html">4.99 / 5 from 209 verified reviews.</a></p>
      </div>
      <div>
        <h4>Shop</h4>
        <ul>
          <li><a href="shop.html#starter">Starter Handpans</a></li>
          <li><a href="shop.html#premium">Premium Handpans</a></li>
          <li><a href="accessories.html">Accessories</a></li>
          <li><a href="index.html#compare">Compare Models</a></li>
        </ul>
      </div>
      <div>
        <h4>Learn</h4>
        <ul>
          <li><a href="learn.html">Learn The Handpan</a></li>
          <li><a href="learn.html#app">The App</a></li>
          <li><a href="videos.html">Handpan Videos</a></li>
          <li><a href="choose.html">How To Choose</a></li>
          <li><a href="play.html">The Virtual Handpan</a></li>
          <li><a href="blog.html">The Journal</a></li>
          <li><a href="players.html">Those Who Play NovaPans</a></li>
        </ul>
      </div>
      <div>
        <h4>Help</h4>
        <ul>
          <li><a href="orders.html">Track An Order</a></li>
          <li><a href="faq.html">Questions</a></li>
          <li><a href="reviews.html">Reviews</a></li>
          <li><a href="contact.html">Contact</a></li>
          <li><a href="login.html">Your Account</a></li>
        </ul>
      </div>
      <div>
        <h4>Policies</h4>
        <ul>
          <li><a href="returns.html">Returns</a></li>
          <li><a href="privacy.html">Privacy</a></li>
          <li><a href="terms.html">Terms</a></li>
          <li><a href="cart.html">Cart</a></li>
        </ul>
      </div>
    </div>
    <div class="foot-note">
      <span>© 2027 NovaPans Handpans · NPUS LLC · sales@novapans.com</span>
      <span><a href="portal.html" class="np-internal" style="color:inherit">Team Inbox</a> · <span id="buildStamp">Live preview</span></span>
    </div>
  </div>
</footer>

<script src="js/site.js"></script>
<script src="js/chat-data.js"></script>
<script src="js/chat.js"></script>
</body>
</html>
"""


def swap_film(html):
    import re as _re
    def rep(m):
        t = m.group(0)
        t = _re.sub(r"\bFilms\b", "Videos", t)
        t = _re.sub(r"\bfilms\b", "videos", t)
        t = _re.sub(r"\bFilm\b", "Video", t)
        t = _re.sub(r"\bfilm\b", "video", t)
        t = _re.sub(r"\bFilmed\b", "Recorded", t)
        t = _re.sub(r"\bfilmed\b", "recorded", t)
        return t
    html = _re.sub(r">[^<>]+<", rep, html)
    html = _re.sub(r'(aria-label|alt|title)="[^"]*"', rep, html)
    return html


def page(filename, title, description, current, body):
    html = swap_film(head(title, description) + header(current) + body + FOOTER)
    (ROOT / filename).write_text(html, encoding="utf-8")
    print("wrote", filename)


# ---------------------------------------------------------------- Learn
LESSONS = [
    ("Start Here", [
        ("0.1", "The Touch Technique", "btuzkq9ziwI"),
        ("0.2", "The Handpan Scale", "0Idd6CSJFtI"),
    ]),
    ("Reading And Rhythm", [
        ("1", "Simplified Handpan Notation", "JMCcAvLpcsM"),
        ("2", "Quaver (Eighth Note) Rhythms", "1rLUVW1QlAk"),
        ("5", "Semiquaver (Sixteenth Note) Rhythms", "ZxkinmeHX04"),
        ("10", "Triplet Rhythms", "v9xb4Dxyusg"),
        ("11", "Ghost Notes", "mmJ8KmLzFtY"),
        ("13", "Dotted Rhythms", "yQ9-PZbVQhs"),
    ]),
    ("Touch And Tone", [
        ("3", "Dynamics", "0MZLiWq67mM"),
        ("4", "Accents", "h2JQmJFee6s"),
        ("6", "Harmonics And Pitch Bends", "5ktpTyxAKwM"),
        ("7", "Percussive Slaps", "dCWX1JbxJi0"),
        ("8", "Walking The Hands", "3eei5TpAQs8"),
        ("9", "Chords", "dpBhQtVpkmU"),
    ]),
    ("Playing Music", [
        ("12", "Rewriting The Ding", "AEtoN8J0U0k"),
        ("14", "Riffs And Patterns", "D7EtR6kSTtk"),
    ]),
]


def lesson_block(groups):
    out = []
    for name, items in groups:
        rows = "\n".join(
            f'          <li><a href="https://www.youtube.com/watch?v={vid}" target="_blank" rel="noopener">'
            f'<span class="no">{num}</span><span>{title}</span></a></li>'
            for num, title, vid in items
        )
        out.append(f"""        <div class="course-group">
          <h3>{name}</h3>
          <ul class="lesson-list">
{rows}
          </ul>
        </div>""")
    return "\n".join(out)



SONGS = [
    ("001", "Sam Maher's New York Subway Piece · Part I", "KVEra10lzeM"),
    ("001", "Sam Maher's New York Subway Piece · Part III", "W2y7VHVb5fs"),
    ("002", "Moonlight · Part I", "82Dx24UEx98"),
    ("003", "Marcel Hutter · Part I", "C3Iu1ZViz9Y"),
    ("003", "Marcel Hutter · Part II", "KYGbE5z_IeQ"),
    ("003", "Marcel Hutter · Part III", "QFODHLZc7yY"),
    ("004", "Kate Stone, Urban · Part I", "LD1GaN5tmSI"),
]

PATTERNS = [
    ("001", "Pattern 001", "Ds8K609CCRo"),
    ("002", "Pattern 002", "hPvscpDcuxo"),
    ("003", "Pattern 003", "L5ObqhRf04c"),
    ("013", "Pattern 013", "4Y6mcs2f13A"),
    ("019", "Pattern 019", "-uLAwsLlLs0"),
    ("022", "Pattern 022", "ybfLDRnYPqo"),
    ("023", "Pattern 023", "-H6pNbXzHbk"),
    ("024", "Pattern 024", "HSB35p5UZm8"),
    ("025", "Pattern 025", "FDFAEV8oY-k"),
    ("030", "Pattern 030", "UHLF18MmSs8"),
    ("031", "Pattern 031", "o4tDIqSPIc0"),
    ("032", "Pattern 032", "gjSJGwSm3lA"),
    ("033", "Pattern 033", "9VfxCR9cgGI"),
    ("034", "Pattern 034", "qG2bmwh2lVo"),
    ("035", "Pattern 035", "RMW_W6iQ4vs"),
    ("036", "Pattern 036", "BPy-TCZbU8w"),
    ("037", "Pattern 037", "Xj3Y_zpvcME"),
    ("038", "Pattern 038", "hwoYCoLEqVU"),
    ("039", "Pattern 039", "cvWXlxEbuAg"),
    ("040", "Pattern 040", "Oiih0Iqrl1c"),
    ("041", "Pattern 041", "YLkXkGianpE"),
    ("042", "Pattern 042", "y_eA1604c7w"),
]

MADE_SHORT = [
    ("001", "Pattern 1, Made Short", "Eu9mBF0ev0o"),
    ("002", "Pattern 2, Made Short", "wcrWQOoOGAM"),
    ("003", "Pattern 3, Made Short", "FM0WH0eO7g4"),
]


def series_block(items):
    rows = "\n".join(
        '          <li><a href="https://www.youtube.com/watch?v=%s" target="_blank" rel="noopener">'
        '<span class="no">%s</span><span>%s</span></a></li>' % (vid, num, title)
        for num, title, vid in items
    )
    return '          <ul class="lesson-list">\n%s\n          </ul>' % rows


def learn_body():
    left = lesson_block(LESSONS[:2])
    right = lesson_block(LESSONS[2:])
    return f"""
<main>

  <section class="wrap page-head">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> <span>/</span> <span>Learn</span></nav>
    <p class="eyebrow">Free With Every Handpan</p>
    <h1>Learn The Handpan For Free</h1>
    <p class="lede">We made sixteen films that take you from your first touch to playing riffs. They come free with the handpan — no sign-up, no sheet music to read first. We still use them ourselves when we teach.</p>
    <div class="head-meta">
      <span><b>48</b> Films Across Four Series</span>
      <span><b>42</b> Patterns To Play</span>
      <span><b>Free</b> App On iOS And Android</span>
      <span><b>Lifetime</b> Access</span>
    </div>
  </section>

  <section class="section wrap" id="course">
    <div class="section-head">
      <h2>The Course, In Order</h2>
      <p>Watch them in sequence on YouTube, or come back to one when you need it. Every film is played on a NovaPans handpan.</p>
    </div>
    <div class="course">
      <div>{left}</div>
      <div>{right}</div>
    </div>
  </section>

  <section class="section wrap" id="songs">
    <div class="section-head">
      <h2>Series 2: Songs</h2>
      <p>The songs people ask for, broken into parts — play the melody and the pattern underneath it.</p>
    </div>
    <figure class="film series-film">
      <button class="video-poster" type="button" aria-label="Play the first film in this series" data-video="KVEra10lzeM">
        <img src="assets/posters/series-2-songs.jpg" alt="">
        <span class="video-play" aria-hidden="true"><svg viewBox="0 0 16 16"><path d="M4 2.5l9 5.5-9 5.5z"/></svg></span>
      </button>
      <figcaption><b>Series Opener</b><span>Sam Maher's New York Subway Piece, Part I</span></figcaption>
    </figure>

    <div class="course">
      <div>
        <div class="course-group">
          <h3>Songs On The Handpan</h3>
""" + series_block(SONGS) + """
        </div>
      </div>
      <div>
        <div class="course-group">
          <h3>How To Use Them</h3>
          <p class="small" style="max-width:36ch">Each song is cut into parts. Learn a part slowly, then play it against the backing in the same film. Every one is played on a nine-note D Kurd handpan, so it transfers to any of the five scales we sell.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section wrap" id="patterns">
    <div class="section-head">
      <h2>Series 3: Patterns</h2>
      <p>Forty-two short studies so far — the fastest way from playing notes to playing music.</p>
    </div>
    <figure class="film series-film">
      <button class="video-poster" type="button" aria-label="Play the first film in this series" data-video="Ds8K609CCRo">
        <img src="https://i.ytimg.com/vi/Ds8K609CCRo/maxresdefault.jpg" alt="">
        <span class="video-play" aria-hidden="true"><svg viewBox="0 0 16 16"><path d="M4 2.5l9 5.5-9 5.5z"/></svg></span>
      </button>
      <figcaption><b>Series Opener</b><span>Pattern 001</span></figcaption>
    </figure>

    <div class="course">
      <div>
        <div class="course-group">
          <h3>Patterns 001 To 021</h3>
""" + series_block(PATTERNS[:10]) + """
        </div>
      </div>
      <div>
        <div class="course-group">
          <h3>Patterns 022 To 042</h3>
""" + series_block(PATTERNS[10:]) + """
        </div>
      </div>
    </div>
  </section>

  <section class="section wrap" id="shorts">
    <div class="section-head">
      <h2>Series 4: Patterns, Made Short</h2>
      <p>The same studies cut to the length of a scroll — one pattern, one take, no talking. Only the films in this series are listed here.</p>
    </div>

    <div class="course">
      <div>
        <div class="course-group">
          <h3>Made Short</h3>
""" + series_block(MADE_SHORT) + """
        </div>
      </div>
      <div>
        <div class="course-group">
          <h3>What They Are For</h3>
          <p class="small" style="max-width:36ch">Use these as a warm-up or a memory aid: watch one before practice, then play it from the long film in Series 3 once it is in your hands.</p>
          <p class="small" style="max-width:36ch; margin-top:0.8rem"><a href="https://www.youtube.com/@NovaPansHandpans" style="color:var(--accent)">The Full Channel</a></p>
        </div>
      </div>
    </div>
  </section>

  <section class="section wrap" id="app">
    <div class="section-head">
      <h2>Download the NovaPans Handpans App to Learn More!</h2>
      <p>The whole Patterns series, free for the public — on your phone, next to the handpan.</p>
    </div>
    <figure class="app-shot">
      <img src="assets/app/app-phones.webp" alt="The NovaPans app on two phones: the D Kurd handpan with every field numbered, and a pattern open in tutorial view." width="1026" height="1225" loading="lazy">
      <figcaption>The app shows the handpan with all nine fields numbered — the ding is 1 — and every pattern as a score or a tutorial.</figcaption>
    </figure>
    <div class="card-grid">
      <article class="card-soft">
        <span class="tag">iPhone And iPad</span>
        <h3>For Apple iOS</h3>
        <p>Every pattern, song and lesson in the series, plus the notation you need to follow along.</p>
        <a class="more" href="https://apps.apple.com/us/app/novapans/id6818600797">App Store Download</a>
      </article>
      <article class="card-soft">
        <span class="tag">Android</span>
        <h3>For Android</h3>
        <p>The same library on Google Play. Free to use with or without a handpan of your own.</p>
        <a class="more" href="https://play.google.com/store/apps/details?id=com.novapan.app">Play Store Download</a>
      </article>
      <article class="card-soft">
        <span class="tag">Paper And Screen</span>
        <h3>Sheet Music, Lifetime Access</h3>
        <p>Lessons, songs and patterns on the handpan, as downloadable sheet music — one purchase, kept for good.</p>
        <a class="more" href="accessories.html#sheet-music">See The Sheet Music</a>
      </article>
    </div>
  </section>

</main>
"""


# ---------------------------------------------------------------- Videos
FILMS = [
    ("D Hijaz", "D3, Nine Notes, Gold", "6DO9wxjF3Sk"),
    ("C Sabye", "C3, Nine Notes, Gold", "QAXilEGWlRA"),
    ("D Sabye", "D3, Nine Notes, Bronze", "Qn29xl4oXq0"),
    ("G Lake", "G3, Nine Notes, Bronze", "5JO_WXY4LBg"),
    ("B Natural Minor", "B2, Nine Notes, Bronze", "Yoro3nHLF5s"),
    ("F# Pygmy", "F#3, Nine Notes, Bronze", "XoAl4AuFutQ"),
    ("G# Kurd", "G#3, Nine Notes, Mini Handpan", "lsQYsExvP0o"),
    ("F Halcyon", "F3, Nine Notes, Turquoise", "zKfuqt0u4BU"),
]


# ---------------------------------------------------------------- Shorts
# The fifteen most-watched films from the NovaPans channel's Shorts tab,
# ranked by view count as YouTube shows it (read 2026-12-07).
SHORTS = [
    ("eQKoeK6-UVY", "Handpan Melodies", "7K"),
    ("yedR8KQ6Ei8", "Handpan Melodies (2)", "3.9K"),
    ("Uoo-mrA8ZYM", "This Is How You Play Something Really Cool On The Handpan", "2.8K"),
    ("QCVwHwgH9xY", "Classical Music On The Handpan", "2.6K"),
    ("LKYlYLFllqw", "Arpeggios On The Handpan", "2.1K"),
    ("1PRNxyi_VHo", "The Tremolo Effect On The Handpan", "1.8K"),
    ("5U6bax5zNVc", "Keep A Straight Back Y'All!", "1.8K"),
    ("2jA7sy0ipFw", "Do You Recognise This Masterpiece?", "1.7K"),
    ("Lew6JTkARx4", "Jamming On Rooftops", "1.5K"),
    ("P5D2ILnVQPk", "The Delay Effect On The Handpan", "1.4K"),
    ("JukAfBtLjiE", "The Chorus Effect On The Handpan", "1.3K"),
    ("7zFDcRAUanI", "What Experimenting On The Handpan Looks Like", "1.2K"),
    ("ztVU-hMj6mU", "Learn Kate Stone On The Handpan", "1.2K"),
    ("mkOJtfAXPtQ", "Misty Mountains, The Hobbit \u2014 On The Handpan", "1.2K"),
    ("Ca_ke1skoz4", "Watch Me Make The Flowers Dance", "1.1K"),
    ("IXyMALrD894", "Which Was Your Favorite", "1K"),
    ("a55vbl0ynHs", "Phrygian (Hijaz) Handpan on the Beach", "996"),
    ("hKJnfLPO4lc", "Which Was Your Favorite", "987"),
    ("7uz5fpkD-vg", "One Note at a Time Does Just Fine", "986"),
    ("33ZPrIW-bdI", "A Lovely Landscape", "953"),
    ("ivG8c55XVME", "My First Double-sided Handpans", "903"),
    ("ZNCxwoXoOBc", "Learn the Handpan for Free", "841"),
    ("SZCkY73c5To", "What Type of Handpan Song Was This, Would You Say", "812"),
    ("gF1vOalEuOs", "Loving My Novapans' F2 Pygmy Handpan", "753"),
    ("X1h3Mz_1dTc", "Something Beatful", "730"),
    ("5YhLCP4TVDI", "A Silver Handpan by Novapans", "705"),
    ("9KhxfQZvtS8", "For Legacies", "583"),
    ("b0rEg0AMDcA", "Every Handpan Tells a Story", "534"),
    ("zxEhHbBuPiY", "Under the Sea", "503"),
    ("PtXtiYxfHzU", "A Few Different Handpans", "481"),
    ("ADfdlUEj3uQ", "Sax Night Jams", "463"),
    ("W3n2gAj9Fks", "Another Lovely Little Melody on the Handpan", "459"),
    ("1MEvymd7bzg", "The Mini Handpan and Van Gogh's Sunflowers", "422"),
    ("1jQ0L5OSnQs", "Handpan Melodies (3)", "404"),
    ("Ogad6sww6tE", "\"Impressive Stuff\" on the Handpan", "401"),
    ("UftK2jtlD-Q", "Mini Handpan Adventures", "387"),
    ("IJpV4zVMqh8", "Bringing Back the Mini Handpan", "369"),
    ("2F3PS5aZM5c", "Looping on a Handpan and Saxophone", "362"),
    ("a-56CFkRgoA", "Exploring the Pygmy Scale on a Novapans Handpan", "356"),
    ("CiPB00KltnI", "Looping on the Handpan", "339"),
    ("xKBaDmZaSIo", "What Scene Could This Music Be for", "312"),
    ("wrqYwa3bsvs", "More on the Handpan", "289"),
    ("cXTT8mJxjqo", "Introducing the Novapans Handpans App! Handpan Learning for All", "223"),
    ("taLurm2Az30", "How Fast Is Fast on the Handpan", "169"),
    ("M8nTjyhIURY", "A Handpan Song Anybody Can Learn", "144"),
]


def shorts_section():
    cards = "\n".join(
        f"""      <a class="short-card" href="https://www.youtube.com/shorts/{vid}" target="_blank" rel="noopener">
        <span class="short-thumb">
          <img src="assets/shorts/{vid}.webp" alt="" width="270" height="480" loading="lazy">
          <span class="short-rank">{i + 1}</span>
          <span class="short-views">{views} views</span>
        </span>
        <span class="short-meta"><b>{title}</b></span>
      </a>"""
        for i, (vid, title, views) in enumerate(SHORTS)
    )
    return f"""
  <section class="section wrap" id="shorts">
    <div class="section-head">
      <h2>Forty-Five Shorts, Most Watched First</h2>
      <p>The channel's short films — one idea each, usually a single pattern or effect, filmed in one take. Ranked by views; scroll the row to see all forty-five.</p>
    </div>
    <div class="short-rail">
{cards}
    </div>
    <p class="small" style="margin-top:1.2rem">Every one opens on YouTube's own shorts player.</p>
  </section>
"""


def videos_body():
    films = "\n".join(
        f"""      <figure class="film">
        <button class="video-poster" type="button" aria-label="Play the {scale} film" data-video="{vid}">
          <img src="https://i.ytimg.com/vi/{vid}/hqdefault.jpg" alt="">
          <span class="video-play" aria-hidden="true"><svg viewBox="0 0 16 16"><path d="M4 2.5l9 5.5-9 5.5z"/></svg></span>
        </button>
        <figcaption><b>{scale}</b><span>{desc}</span></figcaption>
      </figure>"""
        for scale, desc, vid in FILMS
    )
    return f"""
<main>

  <section class="wrap page-head">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> <span>/</span> <span>Videos</span></nav>
    <p class="eyebrow">Every Scale, Played</p>
    <h1>Handpan Videos</h1>
    <p class="lede">Every scale we sell, filmed on the handpan itself — multiple notes, scales, colors, and more! Press one and listen for the sustain before you choose. Want to try the layout yourself? <a href="play.html">Play the virtual handpan</a>.</p>
  </section>

  <section class="section wrap">
    <div class="film-grid">
{films}
    </div>
    <p class="small" style="margin-top:2rem; max-width:60ch">Every film above is NovaPans' own, published on their YouTube channel. Scales and finishes follow what is in the shop this month.</p>
  </section>  <section class="section band tint">
    <div class="wrap" style="display:flex; align-items:flex-end; justify-content:space-between; gap:2rem; flex-wrap:wrap">
      <div>
        <p class="eyebrow">Then Choose The Handpan</p>
        <h2>Hear It First</h2>
        <p class="lede" style="margin-top:0.8rem">Every scale in the NovaPans store has its own video, each with its own unique story.</p>
      </div>
      <div style="display:flex; gap:0.7rem; flex-wrap:wrap">
        <a class="btn" href="index.html#finder">Find Your Handpan</a>
        <a class="btn ghost" href="product.html">See The Handpans</a>
      </div>
    </div>
  </section>



{shorts_section()}
  <section class="section wrap" id="community">
    <div class="section-head">
      <h2>Played By Everyone Else</h2>
      <p>Independent players and reviewers, most-watched first. None of these are our films, and none of them were paid for — they are what people made after the box arrived.</p>
    </div>
    <div class="film-grid">
      <figure class="film">
        <button class="video-poster" type="button" aria-label="Play NovaPan DKurd by Marcel Hutter" data-video="RMF6sp6tWHM">
          <img src="https://i.ytimg.com/vi/RMF6sp6tWHM/hqdefault.jpg" alt="">
          <span class="video-play" aria-hidden="true"><svg viewBox="0 0 16 16"><path d="M4 2.5l9 5.5-9 5.5z"/></svg></span>
        </button>
        <figcaption><b>Marcel Hutter</b><span>29K views · NovaPan DKurd</span></figcaption>
      </figure>
      <figure class="film">
        <button class="video-poster" type="button" aria-label="Play $600 vs $1,400 by Musical Molly Khan" data-video="v4bnb7UlLOU">
          <img src="https://i.ytimg.com/vi/v4bnb7UlLOU/hqdefault.jpg" alt="">
          <span class="video-play" aria-hidden="true"><svg viewBox="0 0 16 16"><path d="M4 2.5l9 5.5-9 5.5z"/></svg></span>
        </button>
        <figcaption><b>Molly Khan</b><span>22K views · $600 vs $1,400</span></figcaption>
      </figure>
      <figure class="film">
        <button class="video-poster" type="button" aria-label="Play $600 vs $1,100 NovaPan by Musical Molly Khan" data-video="a2obxggmcac">
          <img src="https://i.ytimg.com/vi/a2obxggmcac/hqdefault.jpg" alt="">
          <span class="video-play" aria-hidden="true"><svg viewBox="0 0 16 16"><path d="M4 2.5l9 5.5-9 5.5z"/></svg></span>
        </button>
        <figcaption><b>Molly Khan</b><span>16K views · $600 vs $1,100</span></figcaption>
      </figure>
      <figure class="film">
        <button class="video-poster" type="button" aria-label="Play Her First Handpan, Gen 4 by Musical Molly Khan" data-video="y2FpYmQuGT0">
          <img src="https://i.ytimg.com/vi/y2FpYmQuGT0/hqdefault.jpg" alt="">
          <span class="video-play" aria-hidden="true"><svg viewBox="0 0 16 16"><path d="M4 2.5l9 5.5-9 5.5z"/></svg></span>
        </button>
        <figcaption><b>Molly Khan</b><span>6.1K views · First Handpan</span></figcaption>
      </figure>
      <figure class="film">
        <button class="video-poster" type="button" aria-label="Play Gen 7 Unboxing by Musical Molly Khan" data-video="OxR7sB4RWvo">
          <img src="https://i.ytimg.com/vi/OxR7sB4RWvo/hqdefault.jpg" alt="">
          <span class="video-play" aria-hidden="true"><svg viewBox="0 0 16 16"><path d="M4 2.5l9 5.5-9 5.5z"/></svg></span>
        </button>
        <figcaption><b>Molly Khan</b><span>3.6K views · Gen 7 Unboxing</span></figcaption>
      </figure>
      <figure class="film">
        <button class="video-poster" type="button" aria-label="Play Handpan Solo by Mayiia" data-video="XJXa1qnUS3w">
          <img src="https://i.ytimg.com/vi/XJXa1qnUS3w/hqdefault.jpg" alt="">
          <span class="video-play" aria-hidden="true"><svg viewBox="0 0 16 16"><path d="M4 2.5l9 5.5-9 5.5z"/></svg></span>
        </button>
        <figcaption><b>Mayiia</b><span>3K views · Handpan Solo</span></figcaption>
      </figure>
      <figure class="film">
        <button class="video-poster" type="button" aria-label="Play A Christmas Carol by Molly Khan" data-video="aYZMErIj6Mk">
          <img src="https://i.ytimg.com/vi/aYZMErIj6Mk/hqdefault.jpg" alt="">
          <span class="video-play" aria-hidden="true"><svg viewBox="0 0 16 16"><path d="M4 2.5l9 5.5-9 5.5z"/></svg></span>
        </button>
        <figcaption><b>Molly Khan</b><span>2.6K views · A Christmas Carol</span></figcaption>
      </figure>
      <figure class="film">
        <button class="video-poster" type="button" aria-label="Play Gen 3 Unboxing by Molly Khan" data-video="KJflEjHrZgY">
          <img src="https://i.ytimg.com/vi/KJflEjHrZgY/hqdefault.jpg" alt="">
          <span class="video-play" aria-hidden="true"><svg viewBox="0 0 16 16"><path d="M4 2.5l9 5.5-9 5.5z"/></svg></span>
        </button>
        <figcaption><b>Molly Khan</b><span>1.3K views · Gen 3 Unboxing</span></figcaption>
      </figure>
      <figure class="film">
        <button class="video-poster" type="button" aria-label="Play Hard Case Fit by Molly Khan" data-video="lGhSCWMi_8Y">
          <img src="https://i.ytimg.com/vi/lGhSCWMi_8Y/hqdefault.jpg" alt="">
          <span class="video-play" aria-hidden="true"><svg viewBox="0 0 16 16"><path d="M4 2.5l9 5.5-9 5.5z"/></svg></span>
        </button>
        <figcaption><b>Molly Khan</b><span>1.1K views · Hard Case Fit</span></figcaption>
      </figure>
      <figure class="film">
        <button class="video-poster" type="button" aria-label="Play New Drum, Gen 4 by AFINI" data-video="JUqpu5XSdGw">
          <img src="https://i.ytimg.com/vi/JUqpu5XSdGw/hqdefault.jpg" alt="">
          <span class="video-play" aria-hidden="true"><svg viewBox="0 0 16 16"><path d="M4 2.5l9 5.5-9 5.5z"/></svg></span>
        </button>
        <figcaption><b>AFINI</b><span>1.1K views · New Drum, Gen 4</span></figcaption>
      </figure>
      <figure class="film">
        <button class="video-poster" type="button" aria-label="Play Unboxing And Tuning by Mark Perry" data-video="41RBFQ6Su3c">
          <img src="https://i.ytimg.com/vi/41RBFQ6Su3c/hqdefault.jpg" alt="">
          <span class="video-play" aria-hidden="true"><svg viewBox="0 0 16 16"><path d="M4 2.5l9 5.5-9 5.5z"/></svg></span>
        </button>
        <figcaption><b>Mark Perry</b><span>1K views · Unboxing And Tuning</span></figcaption>
      </figure>
      <figure class="film">
        <button class="video-poster" type="button" aria-label="Play Nine-Note Hijaz by SëhSHN" data-video="UNBmvpY4M_4">
          <img src="https://i.ytimg.com/vi/UNBmvpY4M_4/hqdefault.jpg" alt="">
          <span class="video-play" aria-hidden="true"><svg viewBox="0 0 16 16"><path d="M4 2.5l9 5.5-9 5.5z"/></svg></span>
        </button>
        <figcaption><b>SëhSHN</b><span>610 views · Nine-Note Hijaz</span></figcaption>
      </figure>
      <figure class="film">
        <button class="video-poster" type="button" aria-label="Play Unboxing And Review by Maya Majik" data-video="U6dm2XYlQIo">
          <img src="https://i.ytimg.com/vi/U6dm2XYlQIo/hqdefault.jpg" alt="">
          <span class="video-play" aria-hidden="true"><svg viewBox="0 0 16 16"><path d="M4 2.5l9 5.5-9 5.5z"/></svg></span>
        </button>
        <figcaption><b>Maya Majik</b><span>488 views · Unboxing And Review</span></figcaption>
      </figure>
      <figure class="film">
        <button class="video-poster" type="button" aria-label="Play Twelve-Note D Kurd by Ethan Conner" data-video="1ZwjafM2wlc">
          <img src="https://i.ytimg.com/vi/1ZwjafM2wlc/hqdefault.jpg" alt="">
          <span class="video-play" aria-hidden="true"><svg viewBox="0 0 16 16"><path d="M4 2.5l9 5.5-9 5.5z"/></svg></span>
        </button>
        <figcaption><b>Ethan Conner</b><span>114 views · Twelve-Note D Kurd</span></figcaption>
      </figure>
      <figure class="film">
        <button class="video-poster" type="button" aria-label="Play Exploration by Gabriele Pollina" data-video="fsMpoG-MO1s">
          <img src="https://i.ytimg.com/vi/fsMpoG-MO1s/hqdefault.jpg" alt="">
          <span class="video-play" aria-hidden="true"><svg viewBox="0 0 16 16"><path d="M4 2.5l9 5.5-9 5.5z"/></svg></span>
        </button>
        <figcaption><b>Gabriele Pollina</b><span>2.4K views · Exploration</span></figcaption>
      </figure>
      <figure class="film">
        <button class="video-poster" type="button" aria-label="Play Demo And Unboxing by CAMI LOOPS" data-video="cEudsWPl5LU">
          <img src="https://i.ytimg.com/vi/cEudsWPl5LU/hqdefault.jpg" alt="">
          <span class="video-play" aria-hidden="true"><svg viewBox="0 0 16 16"><path d="M4 2.5l9 5.5-9 5.5z"/></svg></span>
        </button>
        <figcaption><b>CAMI LOOPS</b><span>1.6K views · Demo And Unboxing</span></figcaption>
      </figure>
    </div>
    <p class="small" style="margin-top:1.6rem">View counts as they stood in December 2026. The players themselves are on the <a href="players.html">Those Who Play NovaPans</a> page.</p>
  </section>

  <section class="section wrap">
    <div class="section-head">
      <h2>Which One Is For You?</h2>
      <p>Let's help find you your ideal handpan or ideal handpan learning curriculum!</p>
    </div>
    <div style="display:flex; gap:0.7rem; flex-wrap:wrap">
      <a class="btn" href="index.html#finder">Find Your Handpan</a>
      <a class="btn ghost" href="choose.html">How To Choose</a>
      <a class="btn ghost" href="learn.html">Learn It For Free</a>
    </div>
  </section>

</main>
"""


# ---------------------------------------------------------------- Virtual handpan
def play_body():
    return """
<main>

  <section class="wrap page-head">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> <span>/</span> <a href="learn.html">Learn</a> <span>/</span> <span>The Virtual Handpan</span></nav>
    <p class="eyebrow">Play It In The Browser</p>
    <h1>The Virtual Handpan</h1>
    <p class="lede">Every tuning in the shop, on a handpan you can tap right now — and the key is yours to move. Pick a scale, pick a key, then play the fields with your fingers: the ding in the middle, the notes around it.</p>
    <div class="head-meta">
      <span><b>7</b> Scales</span>
      <span><b>E2–F3</b> Keys</span>
      <span><b>9</b> Notes Each</span>
      <span><b>440</b> Or 432 Hz</span>
    </div>
  </section>

  <section class="section wrap">
    <div class="vp">
      <div class="vp-bar">
        <div class="vp-group">
          <span class="vp-label">Type</span>
          <div class="chips" id="vpSize" role="group" aria-label="Choose Standard or Mini"></div>
        </div>
        <div class="vp-group">
          <span class="vp-label">Frequency</span>
          <div class="vp-tune" id="vpTune" role="group" aria-label="Choose 440 or 432 Hz">
            <button type="button" data-tune="440" aria-pressed="true">440 Hz</button>
            <button type="button" data-tune="432" aria-pressed="false">432 Hz</button>
          </div>
        </div>
      </div>

      <div class="vp-bar vp-bar-key">
        <div class="vp-group">
          <span class="vp-label">Scale</span>
          <div class="chips" id="vpScales" role="group" aria-label="Choose a scale"></div>
        </div>
      </div>

      <div class="vp-bar vp-bar-key">
        <div class="vp-group">
          <span class="vp-label">Key</span>
          <div class="chips" id="vpKeys" role="group" aria-label="Choose a key"></div>
        </div>
      </div>

      <div class="vp-stage">
        <div class="vp-instrument">
          <svg id="vpPan" viewBox="0 0 600 600" role="application" aria-label="The handpan. Tap a field to play it."></svg>
        </div>
        <div class="vp-readout">
          <button class="vp-song" id="vpSong" type="button">
            <svg viewBox="0 0 16 16" aria-hidden="true"><path d="M4 2.5l9 5.5-9 5.5z"/></svg>
            <span>Play A Short Song</span>
          </button>
          <b id="vpTitle">D Hijaz</b>
          <span id="vpNotes">D3 · A3 · Bb3 · C#4 · D4 · E4 · F4 · G4 · A4 · 440 Hz</span>
          <span class="vp-readout-note">One phrase in the type, scale, key and tuning you have chosen.</span>
        </div>
      </div>

      <p class="vp-hint">Tap a field, drag across several, or use the number keys — 1 is the ding, 2 to 9 walk the ring. Headphones make the low notes easier to hear.</p>
      <p class="vp-fine">The scale sets the shape of the nine notes; the key moves all nine to a new root. Every note is a real recording from a NovaPans, moved to the key and tuning you choose. <a href="videos.html">Hear the instruments</a> in real life — every scale has its own video online.</p>
    </div>
  </section>

  <section class="section wrap" id="effects">
    <div class="section-head">
      <h2>Effects</h2>
      <p>Add some effects to the handpan sound to hear what your NovaPans would sound like if run through any of these effects (done quite easily with a microphone and software).</p>
    </div>
    <div class="chips vp-fx" id="vpFx" role="group" aria-label="Add effects to the handpan"></div>
    <div class="vp-in">
      <button class="btn ghost small" id="vpMic" type="button">Audio In — Use My Microphone</button>
      <span class="vp-in-state" id="vpMicState" role="status">Microphone off. Use headphones so the speakers do not feed back.</span>
    </div>
  </section>

  <section class="section band tint">
    <div class="wrap" style="display:flex; align-items:flex-end; justify-content:space-between; gap:2rem; flex-wrap:wrap">
      <div>
        <p class="eyebrow">From Sketch To Steel</p>
        <h2>Own The Real Thing</h2>
        <p class="lede" style="margin-top:0.8rem">Same scale, same layout, tuned by hand and built to order in 2–3 weeks.</p>
      </div>
      <a class="btn" href="shop.html">See The Handpans</a>
    </div>
  </section>

</main>

<script src="js/notes-data.js"></script>
<script src="js/play.js"></script>
"""


# ---------------------------------------------------------------- Choose
def choose_body():
    return """
<main>

  <section class="wrap page-head">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> <span>/</span> <span>How To Choose</span></nav>
    <p class="eyebrow">Four Steps, No Jargon</p>
    <h1>How To Choose Your Handpan</h1>
    <p class="lede">Twenty questions and the more you research, the less you can decide. Here is the short version, in the order that actually matters: the scale, the key, the model, then the size.</p>
  </section>

  <section class="wrap finder-cta">
    <p class="eyebrow">Find Your Handpan</p>
    <h2 class="finder-cta-title">Which Handpan Is For You?</h2>
    <p class="finder-cta-sub">Three questions about the way you play and what you want to spend, and the finder puts you on one of the three. Then hear every scale before you decide.</p>
    <div class="finder-cta-actions">
      <a class="btn" href="index.html#finder">Take The Three Questions</a>
      <button class="btn ghost" type="button" data-open-chat>Speak To Us</button>
    </div>
  </section>

  <section class="wrap choose-film">
    <figure class="film">
      <button class="video-poster" type="button" aria-label="Watch how to choose a handpan" data-video="u_wFk9vhv18">
        <img src="https://i.ytimg.com/vi/u_wFk9vhv18/maxresdefault.jpg" alt="">
        <span class="video-play" aria-hidden="true"><svg viewBox="0 0 16 16"><path d="M4 2.5l9 5.5-9 5.5z"/></svg></span>
      </button>
      <figcaption>How we choose a handpan, in eleven minutes</figcaption>
    </figure>
  </section>

  <section class="section wrap">
    <div class="prose">
      <h2>1. The Scale</h2>
      <p>The scale is the set of notes the handpan is tuned to, and it decides the mood more than the price does. If you are still torn, almost everyone is happy starting on one of the two most popular scales — Kurd or Amara.</p>
      <p>Prefer to hear the difference first? Every handpan in the shop has its own video on the <a href="videos.html">videos page</a>.</p>

      <h2>2. The Key</h2>
      <p>The key is the first note the scale starts on. D3 is the most common because it sits comfortably in the middle of the range most songs are played in. Lower keys such as C3 and C#3 feel darker and rarer; higher keys such as F3 and G3 sing out more easily over background noise or other instruments.</p>
      <p>Trust your instinct here. There is no wrong first note.</p>

      <h2>3. The Model</h2>
      <p>Two models, and the difference is not size — it is tuning work.</p>
    </div>

    <div class="card-grid" style="margin-top:2rem">
      <article class="card-soft">
        <span class="tag">Starter</span>
        <h3>Starter Handpan</h3>
        <p>Bright, forgiving, and the handpan the free lessons are written for. Full scale, pitch bends and sustain, with 28 finishes and nine or twelve notes.</p>
        <div class="card-foot"><a class="more" href="product.html">See The Starter Handpan</a><span class="card-art" aria-hidden="true"><img src="assets/cut/silver-gd.webp" alt="" width="78" height="78" loading="lazy"></span></div>
      </article>
      <article class="card-soft">
        <span class="tag">Premium</span>
        <h3>Premium Handpan</h3>
        <p>Stainless steel, longer sustain, more overtones. Built for recording and for sound work — nine notes up to twenty-five.</p>
        <div class="card-foot"><a class="more" href="product.html?model=g7">See The Premium</a><span class="card-art" aria-hidden="true"><img src="assets/cut/g7-silver-polished.webp" alt="" width="78" height="78" loading="lazy"></span></div>
      </article>
      <article class="card-soft">
        <span class="tag">If You Are Torn</span>
        <h3>Our Advice</h3>
        <p>On a budget, take the Starter Handpan. With a couple of hundred more to spend, the Premium is the handpan people keep for life.</p>
        <div class="card-foot"><a class="more" href="index.html#finder">Let The Finder Decide</a><span class="card-art duo" aria-hidden="true"><img src="assets/cut/silver-gd.webp" alt="" width="78" height="78" loading="lazy"><img src="assets/cut/g7-silver-polished.webp" alt="" width="78" height="78" loading="lazy"></span></div>
      </article>
    </div>

    <div class="prose" style="margin-top:2.4rem">
      <h2>4. The Size</h2>
      <p>Size barely mattered until the mini handpan arrived in October 2024. It is 3–4 cm smaller across than a full handpan and keeps the same projection, sustain and resonance — useful for smaller players, or for a handpan that travels.</p>
      <p>Still unsure? <a href="contact.html">Ask us</a> and we will tell you what we would pick for the way you play.</p>
    </div>
  </section>


</main>
"""


# ---------------------------------------------------------------- Reviews
def reviews_body():
    return """
<main>

  <section class="wrap page-head">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> <span>/</span> <span>Reviews</span></nav>
    <p class="eyebrow">209 Verified Owners</p>
    <h1>What Owners Say</h1>
    <p class="lede">Judge.me collects these from people who bought a handpan from us. The average has held at 4.99 out of 5 across 209 reviews — we read every one.</p>
  </section>

  <section class="wrap market-review">
    <h2>Before Judge.me, The Reviews Were On Amazon And Etsy</h2>
    <p class="market-lead">For the first seven years most of what people wrote about us landed on marketplace pages we never owned. Those pages are still public, so the record from the past years is yours to read — including a lot of five-star notes from people who found the handpan there first.</p>
    <div class="market-grid">
      <a class="market-card" href="https://www.amazon.com/stores/NOVAPANSPANNIVERSE/page/160206F8-420C-4CFA-9D5D-56F088EF8DC7" target="_blank" rel="noopener">
        <span class="tag">Amazon</span>
        <b>The Panniverse Storefront</b>
        <span>Ratings and reviews from buyers across the Amazon listings, still live.</span>
      </a>
      <a class="market-card" href="https://www.etsy.com/market/novapans_handpan" target="_blank" rel="noopener">
        <span class="tag">Etsy</span>
        <b>The Old Etsy Shop</b>
        <span>The shop is closed now, and its reviews stayed on the page — five stars, in buyers' own words.</span>
      </a>
      <a class="market-card" href="https://www.trustpilot.com/review/www.novapans.com" target="_blank" rel="noopener">
        <span class="tag">Trustpilot</span>
        <b>Years Of Trustpilot</b>
        <span>Reviews going back to the first handpans, from people who ordered direct.</span>
      </a>
    </div>
  </section>

  <section class="section wrap">
    <div class="rev-summary">
      <div class="rev-score">
        <b id="revAvg">4.99</b>
        <span class="stars" aria-hidden="true">★★★★★</span>
        <span id="revCount">209 reviews</span>
      </div>
      <div class="rev-hist" id="revHist"></div>
    </div>
  </section>

  <section class="section wrap">
    <div class="rev-list" id="revList"></div>
    <p class="small" style="margin-top:1.6rem; max-width:62ch" id="revNote">Showing the ten most recent reviews. The full feed of 209 lives in the store's Judge.me widget; nothing here is written by us.</p>
  </section>

  <section class="section wrap">
    <div class="section-head section-head-pair">
      <h2>Ask A Question First</h2>
      <p>Scale, key, shipping — a person answers, usually the same day.</p>
    </div>
    <div style="display:flex; gap:0.7rem; flex-wrap:wrap">
      <a class="btn" href="contact.html">Ask Us Anything</a>
      <a class="btn ghost" href="choose.html">How To Choose</a>
    </div>
  </section>

</main>
<script src="js/reviews-data.js"></script>
"""


# ---------------------------------------------------------------- FAQ
FAQS = [
    ("How Long Until My Handpan Arrives?",
     "Production takes two to three weeks, then shipping is free worldwide. You are not buying stock off a shelf — the handpan is tuned for you and then sent."),
    ("Do I Need To Read Music?",
     "No. The free sixteen-film course starts with the touch technique and the layout of the scale, and the app holds the patterns you can copy by eye."),
    ("Nine Notes Or More?",
     "Nine is enough for a first year of playing and is the layout every lesson uses. The Starter Handpan comes in nine or twelve notes; the Premium goes from nine up to twenty-five."),
    ("432 Hz Or 440 Hz?",
     "Both are offered, and you choose at checkout. The handpan is tuned to your choice before it is packed — 440 Hz matches most recordings, 432 Hz is the calmer tuning many players prefer."),
    ("What Comes In The Box?",
     "A padded softcase with backpack straps, a folding stool at playing height, a handpan stand, a cleaning cloth with care notes, a busking and recording microphone, and five entries in the NovaPans raffle."),
    ("Can I Choose The Finish?",
     "Yes. The Starter Handpan has 28 finishes and the Premium has 13, all shown on the product page. Where a finish has been photographed, the gallery swaps to that handpan."),
    ("Is It Tuned Before It Ships?",
     "Every handpan is hand-tuned and played through its full scale by the tuner before it is packed."),
    ("Do You Ship To My Country?",
     "Shipping is free worldwide. Local duties and taxes are set by your country rather than by us — ask and we will tell you what other buyers in your country have paid."),
    ("What If It Is Not Right For Me?",
     "Returns are accepted on unplayed handpans within the window set out in the returns policy on the live store."),
]


def faq_body():
    items = "\n".join(
        f"""      <details{' open' if i == 0 else ''}>
        <summary>{q}</summary>
        <div class="a">{a}</div>
      </details>"""
        for i, (q, a) in enumerate(FAQS)
    )
    return f"""
<main>

  <section class="wrap page-head">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> <span>/</span> <span>Questions</span></nav>
    <p class="eyebrow">Before You Buy</p>
    <h1>Questions, Answered</h1>
    <p class="lede">The things buyers ask most, in plain words. Anything missing, ask a person — there is one on the other end.</p>
  </section>

  <section class="section wrap">
    <div class="faq">
{items}
    </div>
    <div style="margin-top:2rem; display:flex; gap:0.7rem; flex-wrap:wrap">
      <a class="btn" href="contact.html">Ask A Question</a>
      <a class="btn ghost" href="choose.html">How To Choose</a>
    </div>
  </section>

  <section class="section wrap" id="leave-a-question">
    <div class="faq-ask">
      <h2>Have A Question, Leave It Here</h2>
      <p>Write it below and it comes to us with the page you were reading. We read every one, and the ones that come up often get their own answer on this page.</p>
      <form class="faq-form" id="faqForm" novalidate>
        <label for="faqQ">Your question</label>
        <textarea id="faqQ" name="q" rows="3" placeholder="Nine notes or twelve? How long to the Philippines? Can I tune it myself?" required></textarea>
        <label for="faqMail">Where to reply <span>(optional — leave it blank and we answer in the chat)</span></label>
        <input id="faqMail" name="email" type="email" placeholder="you@example.com">
        <div class="faq-form-actions">
          <button class="btn" type="submit">Send The Question</button>
          <span class="faq-form-state" id="faqState" role="status"></span>
        </div>
      </form>
    </div>
  </section>

</main>
"""


# ---------------------------------------------------------------- Contact
def contact_body():
    return """
<main>

  <section class="wrap page-head">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> <span>/</span> <span>Contact</span></nav>
    <p class="eyebrow">A Person, Not A Bot</p>
    <h1>Talk To Us</h1>
    <p class="lede">Scale, key, shipping, or a handpan that has been played for years and needs advice — ask. Most questions are answered the same day.</p>
  </section>

  <section class="section wrap">
    <div class="contact-grid">
      <form class="form" onsubmit="return false">
        <div>
          <label for="cname">Your Name</label>
          <input id="cname" name="name" type="text" autocomplete="name" placeholder="Name">
        </div>
        <div>
          <label for="cemail">Email</label>
          <input id="cemail" name="email" type="email" autocomplete="email" placeholder="you@example.com">
        </div>
        <div>
          <label for="cmsg">What Can We Help With?</label>
          <textarea id="cmsg" name="message" placeholder="Scale, key, shipping, an order..."></textarea>
        </div>
        <div style="display:flex; align-items:center; gap:1rem; flex-wrap:wrap">
          <button class="btn" type="submit">Send The Message</button>
          <span class="note">This is a design mock — the form does not send. The live store's form reaches the team.</span>
        </div>
      </form>

      <aside class="contact-aside">
        <div class="card-soft">
          <span class="tag">Direct</span>
          <h3>Where We Actually Are</h3>
          <dl class="contact-facts">
            <dt>Email</dt>
            <dd><a href="mailto:sales@novapans.com">sales@novapans.com</a></dd>
            <dt>WhatsApp</dt>
            <dd><a href="https://wa.me/18087200497" target="_blank" rel="noopener">+1 808-720-0497</a></dd>
            <dt>Company</dt>
            <dd>NPUS LLC<br>651 N Broad St Ste 206<br>Middletown, Delaware 19709-6402<br>United States</dd>
          </dl>
        </div>
        <div class="card-soft">
          <span class="tag">On The Live Store</span>
          <h3>Contact The Team</h3>
          <p>The same form, wired up, on the live store.</p>
          <button class="more" type="button" data-open-chat>Speak To An Advisor</button>
        </div>
        <div class="card-soft">
          <span class="tag">Orders</span>
          <h3>An Order Already Placed?</h3>
          <p>Questions about a handpan in production or on its way.</p>
          <a class="more" href="contact.html">Ask About An Order</a>
        </div>
        <div class="card-soft">
          <span class="tag">Before You Buy</span>
          <h3>Choosing A Handpan</h3>
          <p>Most of the choosing questions are already answered in one place.</p>
          <a class="more" href="choose.html">How To Choose</a>
        </div>
      </aside>
    </div>
  </section>

</main>
"""


# ---------------------------------------------------------------- Orders
STAGES = [
    ("Order Placed", "We have your order", "Received"),
    ("In The Workshop", "Tuned and built by hand", "2–3 weeks"),
    ("Quality Check", "Played through the scale", "Before packing"),
    ("Packed And Shipped", "Tracking added", "Free worldwide"),
    ("With The Courier", "On its way to you", "Customs cleared"),
    ("Delivered", "Time to play", "Signature on arrival"),
]


def stage_html():
    rows = []
    for i, (name, blurb, meta) in enumerate(STAGES):
        rows.append(
            '        <li class="stage" data-stage="%d">\n'
            '          <span class="dot">%d</span>\n'
            '          <div>\n'
            '            <h3>%s</h3>\n'
            '            <p>%s</p>\n'
            '            <time data-meta="%s">%s</time>\n'
            '          </div>\n'
            '        </li>' % (i, i + 1, name, blurb, meta, meta)
        )
    return "\n".join(rows)


def login_body():
    return """
<main>

  <section class="wrap page-head">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> <span>/</span> <span>Your Account</span></nav>
    <p class="eyebrow">Your Account</p>
    <h1>Login To See Your Orders</h1>
    <p class="lede">One sign-in for every handpan you have bought — its stage in the workshop, its finish and its tracking number, waiting where you left them.</p>
  </section>

  <section class="section wrap">
    <div class="acct-split">
      <form class="acct-form" id="loginForm" novalidate>
        <div id="loginOpen">
          <div class="field">
            <label class="label" for="acctEmail">Email</label>
            <input id="acctEmail" name="email" type="email" autocomplete="email" placeholder="you@example.com" spellcheck="false">
          </div>
          <div class="field">
            <label class="label" for="acctPass">Password</label>
            <input id="acctPass" name="password" type="password" autocomplete="current-password" placeholder="Your password">
          </div>
          <button class="btn" type="submit" style="width:100%">Log In</button>
          <p class="small" style="margin-top:0.9rem">First time here? The same form creates your account — there is nothing else to fill in.</p>
          <p class="small" style="margin-top:0.5rem">Preview build: any email and password work, and they stay in this browser.</p>
        </div>

        <div id="loginDone" hidden>
          <span class="eyebrow">Signed In</span>
          <h2 id="loginName" style="margin-top:0.5rem">Your Account</h2>
          <p class="small" id="loginMail">—</p>
          <div class="acct-actions" style="margin-top:1.2rem">
            <a class="btn" href="orders.html">See Your Orders</a>
            <button class="btn ghost" type="button" id="loginOut">Sign Out</button>
          </div>
        </div>
      </form>

      <aside class="acct-side">
        <div class="card-soft"><span class="tag">Orders</span><h3>Every Order In One Place</h3><p>Stage by stage, from the workshop to your door, with the finish, scale and note count you chose.</p></div>
        <div class="card-soft"><span class="tag">Tracking</span><h3>No Order Number To Find</h3><p>You should not have to search an old email for NP-1842. It is simply there.</p></div>
        <div class="card-soft"><span class="tag">Support</span><h3>Ask Us Anything</h3><p>Reply from your order, or open the chat in the corner on any page.</p></div>
      </aside>
    </div>
  </section>

</main>
"""


def orders_body():
    return """
<main>

  <section class="wrap page-head">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> <span>/</span> <span>Orders</span></nav>
    <p class="eyebrow">Track Your Handpan</p>
    <h1>Where Is My Order?</h1>
    <p class="lede">Every handpan is built to order, so the wait is real — two to three weeks in the workshop. Follow it stage by stage from the moment you pay to the knock at the door.</p>
  </section>

  <section class="section wrap" id="yourOrders">
    <div class="acct-gate" id="acctGate">
      <span class="eyebrow">Your Orders</span>
      <h2>Login To See Your Orders</h2>
      <p>Sign in once and every handpan you have bought sits here with its stage, its finish and its tracking — no order number to dig out of an email.</p>
      <div class="acct-actions">
        <a class="btn" href="login.html?next=orders.html">Log In</a>
        <a class="btn ghost" href="#orderForm">Track By Order Number</a>
      </div>
    </div>

    <div class="acct-orders" id="acctOrders" hidden>
      <div class="acct-orders-head">
        <div>
          <span class="eyebrow">Your Orders</span>
          <h2 id="acctHello">Your Handpans</h2>
          <p class="small" id="acctSub">Signed in as —</p>
        </div>
        <button class="btn ghost small" type="button" id="signOut">Sign Out</button>
      </div>
      <div class="acct-order-grid" id="acctOrderGrid"></div>
    </div>
  </section>

  <section class="section wrap" id="orderLookup">
    <form class="order-lookup" id="orderForm" novalidate>
      <div class="field">
        <label class="label" for="orderNo">Order Number</label>
        <input id="orderNo" name="order" type="text" placeholder="NP-1842" autocomplete="off" spellcheck="false">
      </div>
      <button class="btn" type="submit">Track Order</button>
    </form>
    <div class="lookup-error" id="orderError" hidden></div>

    <div class="order-panel" id="orderPanel" hidden>
      <div class="order-top">
        <div class="order-title">
          <h2 id="ordTitle">Order NP-1842</h2>
          <p id="ordSub">Placed 26 November 2026</p>
        </div>
        <span class="live"><i></i>Live Status</span>
      </div>

      <div class="flow-wrap">
        <ol class="flow" id="flow">
__STAGES__
        </ol>
      </div>

      <div class="order-grid">
        <div class="order-card">
          <h3>The Order</h3>
          <ul class="order-lines" id="ordLines"></ul>
        </div>
        <div class="order-card">
          <h3>Status Updates</h3>
          <ul class="scans" id="ordScans"></ul>
          <p class="order-note" id="ordUpdated">Last update —</p>
        </div>
      </div>
    </div>

  </section>

  <section class="section wrap">
    <div class="section-head">
      <h2>Something Wrong With It?</h2>
      <p>A handpan that has not moved in a week, the wrong scale, a courier that missed you — tell us and it is sorted.</p>
    </div>
    <div style="display:flex; gap:0.7rem; flex-wrap:wrap">
      <a class="btn" href="contact.html">Contact Us About An Order</a>
      <a class="btn ghost" href="faq.html">Shipping Questions</a>
    </div>
  </section>

</main>
""".replace("__STAGES__", stage_html())



# ---------------------------------------------------------------- Story
def story_body():
    return """
<main>

  <section class="wrap page-head">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> <span>/</span> <span>Our Story</span></nav>
    <p class="eyebrow">Since 2016</p>
    <h1>Making The Handpan Accessible</h1>
    <p class="lede">I play most days, and I still remember the first handpan I touched — it belonged to somebody else, and I was almost afraid to hit it. Everything since 2016 has been an attempt to make that moment ordinary, and to make the instrument itself something an ordinary person can afford.</p>
  </section>

  <section class="wrap">
    <figure class="story-portrait">
      <img src="assets/story-workshop.webp" alt="A NovaPans workshop session: a player passing a handpan to a circle sitting on mats" width="1600" height="1066">
      <figcaption>The workshop, on a teaching day: a handpan passed around a circle, everyone playing the same scale.</figcaption>
    </figure>
  </section>

  <section class="section wrap">
    <div class="story-grid">
      <div class="prose">
        <h2>The First One I Could Not Afford</h2>
        <p>In 2016 I went looking for a handpan of my own. The ones I loved cost more than a used car, and the ones I could afford were not worth the money. I kept coming back to the same thought: this is one of the easiest instruments in the world to make a first sound on, so why is it one of the hardest to buy?</p>
        <p>So I started making them. Not to launch a brand — I wanted the pan, and the only honest way to get one at a fair price was to build them in volume and sell them myself.</p>

        <h2>Why The Price Is What It Is</h2>
        <p>Every pan is still tuned by hand, and that is the part I will not rush. What we do differently is everything around it: we build in batches instead of ones and twos, we sell directly instead of through dealers and showrooms, and we keep the catalogue simple.</p>
        <p>That is why the same nine notes cost $859 here instead of $2,000 and up. Nothing is missing from the handpan. Nothing is added to the price.</p>

        <h2>What I Refuse To Cut</h2>
        <p>Stainless steel that will not rust under your hands. Every scale played through, note by note, before a pan goes in its case. Free shipping, wherever you are. Twenty-eight finishes on the starter model, because it should look like something you chose, not something you settled for.</p>
        <p>And the teaching stays free: forty-eight films across four series, the app, the patterns, the songs — whether you buy from us or not. I filmed that library myself, in the garden behind the workshop, usually in one take, because I would rather show you how it is actually played than sell you a perfect edit.</p>

        <h2>What I Want Out Of This</h2>
        <p>I do not want a handpan to feel precious. I want a nine-year-old in a school hall and a seventy-year-old on a balcony to own one, and to learn it without paying for lessons.</p>
        <p>If you have never touched one, you are exactly who this was built for.</p>
      </div>

      <aside class="story-facts">
        <div class="card-soft"><span class="tag">Players</span><h3>5,000+ Since 2016</h3><p>People who bought a pan and learned on it.</p></div>
        <div class="card-soft"><span class="tag">Rating</span><h3>4.99 Out Of 5</h3><p>From 209 verified reviews, collected by Judge.me.</p></div>
        <div class="card-soft"><span class="tag">Price</span><h3>From $859</h3><p>Free worldwide shipping, built in two to three weeks.</p></div>
        <div class="card-soft"><span class="tag">Lessons</span><h3>Always Free</h3><p>Forty-eight films across four series, plus the app.</p></div>
      </aside>
    </div>
  </section>

  <section class="section wrap" id="raffle">
    <div class="raffle">
      <div>
        <p class="eyebrow">The Giveaway</p>
        <h2>A Handpan Every Month, For Three Years</h2>
        <p style="margin-top:1rem">From 2020 to 2023 a handpan left the workshop every month for someone who had entered, not bought. The raffle ran through <b>Ethereal in E</b> — three years of it, month after month, while the shop was still small.</p>
        <p style="margin-top:0.9rem">That run has ended, but the giving has not. We still put handpans into giveaways on our YouTube channel from time to time. If you want to be in the next one, follow along — it costs nothing to enter, and that was always the point.</p>
        <div class="raffle-actions">
          <a class="btn ghost small" href="https://www.youtube.com/@NovaPansHandpans" target="_blank" rel="noopener">Follow The Channel</a>
          <a class="btn ghost small" href="learn.html">Learn It Free First</a>
        </div>
      </div>
      <div class="raffle-stats">
        <div><b>2020–2023</b><span>Three years, unbroken</span></div>
        <div><b>One A Month</b><span>Given, never sold</span></div>
        <div><b>Ethereal In E</b><span>Where the raffle ran</span></div>
        <div><b>Now</b><span>Occasional YouTube giveaways</span></div>
      </div>
    </div>
  </section>

  <section class="section band tint" id="pledge">
    <div class="wrap">
      <div class="pledge-grid">
        <div>
          <p class="eyebrow">What This Is Really About</p>
          <h2>Read The Intentions, Not The Layout</h2>
          <p style="margin-top:1rem">The handpan used to be a guarded thing — a small scene, a high price, and a way of treating newcomers that made you feel you had walked into the wrong room. Some of the people selling you a pan today came out of that room. The shopfront is simply prettier now.</p>
          <p style="margin-top:0.9rem">A site can look lovely and still want only your money. Design proves nothing. What a brand does when nobody is watching is the only evidence that counts: whether it teaches you for free, whether it answers you on a day when there is nothing to sell you, whether it tells you that the pan you like is the wrong one for you.</p>
          <p style="margin-top:0.9rem">So read the intention before you read the price. Money is a fine thing to want and a poor thing to serve. Support a brand which you know supports others. Always.</p>
        </div>
        <ul class="pledge-list">
          <li><b>Teach First</b><span>Forty-eight films, the app, the patterns and the songs stay free whether you buy from us or not.</span></li>
          <li><b>Say No When The Answer Is No</b><span>If a nine-note pan is the right one for you, we will say so — even when the twelve costs more.</span></li>
          <li><b>Answer Like A Person</b><span>A human replies to every message. No scripts, no chasing, no funnel.</span></li>
          <li><b>No Fear Selling</b><span>We will not tell you the instrument is scarce, or that you must decide tonight. It is not, and you must not.</span></li>
        </ul>
      </div>
    </div>
  </section>

  <section class="section band tint">
    <div class="wrap" style="display:flex; align-items:flex-end; justify-content:space-between; gap:2rem; flex-wrap:wrap">
      <div>
        <p class="eyebrow">The Point Of All Of It</p>
        <h2>An Instrument For Everyone</h2>
        <p class="lede" style="margin-top:0.8rem">Not a collector's piece, not a ceremony prop — a pan you can own, play badly at first, and keep for years.</p>
      </div>
      <div style="display:flex; gap:0.7rem; flex-wrap:wrap">
        <a class="btn" href="shop.html">See The Handpans</a>
        <a class="btn ghost" href="learn.html">Start Learning</a>
      </div>
    </div>
  </section>

  <section class="section wrap" id="message-david">
    <div class="david-note">
      <img class="david-face" src="assets/story-david.jpg" alt="David, who builds and tunes every NovaPans handpan" width="1200" height="800" loading="lazy">
      <div>
        <p class="eyebrow">Straight To The Workshop</p>
        <h2>Message David</h2>
        <p>Not a support queue. A question about a scale, a finish, a tuning, or whether this is even the right instrument for you — it lands with the person who builds them and tunes them, and you get an answer, usually the same day.</p>
        <div class="david-actions">
          <button class="btn" type="button" data-open-chat>Message David</button>
          <a class="btn ghost" href="contact.html">Email Instead</a>
        </div>
        <p class="small">Nothing is automated here. If you write at midnight, it is answered in the morning, not by a bot.</p>
      </div>
    </div>
  </section>

</main>
"""



# ---------------------------------------------------------------- Shop
def starter_body():
    return """
<main>

  <section class="wrap" style="padding-bottom:0">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> <span>/</span> <a href="shop.html">Shop</a> <span>/</span> <span>Starter Handpans</span></nav>
  </section>

  <section class="wrap np-intro">
    <div class="np-intro__copy">
      <p class="eyebrow">The One Most People Start On</p>
      <h1>Introducing Our Starter Handpans</h1>
      <p class="np-intro__lead">Nine notes, or twelve with three an octave down — the handpan the free lessons are written on, in twenty-five finishes.</p>
      <p>Nitrided steel, tuned by hand to 432 or 440 Hz before it leaves the workshop, and $859 to start. Every handpan in the ring is a real photograph of that finish: tap one to bring it round, or let it turn.</p>

      <figure class="np-intro__figure">
        <button class="video-poster" type="button" aria-label="Play the twelve-note D Kurd film" data-video="CVh5VEmO0QM">
          <img src="https://i.ytimg.com/vi/CVh5VEmO0QM/sddefault.jpg" alt="" width="640" height="480" loading="lazy">
          <span class="video-play" aria-hidden="true"><svg viewBox="0 0 16 16"><path d="M4 2.5l9 5.5-9 5.5z"/></svg></span>
        </button>
        <figcaption>Twelve notes, D Kurd in 432 Hz, played on a gold Starter.</figcaption>
      </figure>

      <div class="np-intro__cta">
        <a class="btn" href="product.html?model=starter">See The Starter Handpan</a>
        <a class="btn ghost" href="shop.html#starter">Every Finish</a>
      </div>
    </div>

    <div class="np-intro__media">
      <div class="np-rotor" data-rotor>
        <div class="np-rotor__disc"><div class="np-rotor__stage"></div></div>
        <div class="np-rotor__orbit" aria-label="Starter finishes"></div>
        <p class="np-rotor__cap" aria-live="polite"></p>
      </div>
    </div>
  </section>

  <section class="wrap" style="padding-bottom:clamp(2rem, 1.4rem + 3vw, 4rem)">
    <div class="np-intro__facts">
      <div><b>From $859</b><span>Nine notes; $949 in twelve</span></div>
      <div><b>9 Or 12 Notes</b><span>D Kurd, D Hijaz and more</span></div>
      <div><b>25 Finishes</b><span>Every one photographed</span></div>
      <div><b>Free Shipping</b><span>Built in 2–3 weeks</span></div>
    </div>
  </section>

  <section class="band wrap">
    <div class="section-head">
      <h2>Not Sure It Is For You?</h2>
      <p>Three questions, and the finder puts you on the right handpan — Starter or Premium, nine notes or twelve.</p>
    </div>
    <div style="display:flex; gap:0.7rem; flex-wrap:wrap">
      <a class="btn" href="index.html#finder">Find Your Handpan</a>
      <a class="btn ghost" href="choose.html">How To Choose</a>
      <a class="btn ghost" href="learn.html">Learn For Free</a>
    </div>
  </section>

</main>
<script src="js/shop-data.js"></script>
<script src="js/rotor.js"></script>
"""


def shop_body():
    return """
<main>

  <section class="wrap page-head">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> <span>/</span> <span>Shop</span></nav>
    <p class="eyebrow">Two Models, Every Finish</p>
    <h1>All Handpans</h1>
    <p class="lede lede--tight">We make two models, in every finish you see here. Tell us 432, 440, 442 or 444 Hz at checkout and we tune yours to it before it leaves the workshop, shipped free anywhere.</p>
    <p class="lede lede--tight">If the handpan that brought you here was a video, that is how almost everyone started: order one, and you are playing a pattern the same week. Nine notes is enough for your first year — take the Premium when you want the deeper voice.</p>
  </section>

  <section class="section wrap">
    <div class="shop-split">

      <section class="shop-cat" id="starter">
        <div class="shop-cat-head">
          <h2>Starter Handpans</h2>
          <span class="sales">Part Of 5,000+ Players Since 2016</span>
        </div>
        <p class="shop-cat-copy">From $859 in 9 notes, $949 in 12. Nitrided steel, 24 × 57 cm, 25 finishes — the handpan the free lessons are written for, and the one we put in a first-time player's hands.</p>
        <a class="btn small" href="product.html?model=starter">Go To Product Page</a>

        <div class="shop-viewer" data-model="starter">
          <div class="shop-stage">
            <img class="shop-big" alt="" width="720" height="720">
          </div>
          <p class="shop-stage-meta"><b class="shop-name">Starter Handpan</b><span class="shop-count"></span></p>
        </div>

        <div class="colour-grid" id="starterGrid"></div>
        <p class="small" style="margin-top:0.9rem">All 25 finishes, each with its own photograph.</p>
      </section>

      <section class="shop-cat" id="premium">
        <div class="shop-cat-head">
          <h2>Premium Handpans</h2>
          <span class="sales">Part Of 5,000+ Players Since 2016</span>
        </div>
        <p class="shop-cat-copy">From $1,419 in 9 notes, up to $2,329 at 25. Stainless steel, Standard at 24 × 57 cm or Mini at 24 × 46 cm, 13 finishes — the deeper voice, for players who record.</p>
        <a class="btn small" href="product.html?model=g7">Go To Product Page</a>

        <div class="shop-viewer" data-model="premium">
          <div class="shop-stage">
            <img class="shop-big" alt="" width="720" height="720">
          </div>
          <p class="shop-stage-meta"><b class="shop-name">Premium Handpan</b><span class="shop-count"></span></p>
        </div>

        <div class="colour-grid" id="premiumGrid"></div>
        <p class="small" style="margin-top:0.9rem">All 13 finishes, each with its own photograph.</p>
      </section>

    </div>
  </section>

  <section class="section wrap">
    <div class="section-head">
      <h2>Not Sure Which?</h2>
      <p>Three questions about your playing and your budget, and the finder puts you on one handpan.</p>
    </div>
    <div style="display:flex; gap:0.7rem; flex-wrap:wrap">
      <a class="btn" href="index.html#finder">Find Your Handpan</a>
      <a class="btn ghost" href="choose.html">How To Choose</a>
      <a class="btn ghost" href="accessories.html">See Accessories</a>
    </div>
  </section>

</main>
<script src="js/shop-data.js"></script>
"""


# ---------------------------------------------------------------- Accessories
def accessories_body():
    return """
<main>

  <section class="wrap page-head">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> <span>/</span> <a href="shop.html">Shop</a> <span>/</span> <span>Accessories</span></nav>
    <p class="eyebrow">Where The Handpan Goes</p>
    <h1>Handpan Accessories</h1>
    <p class="lede">The case, the paper, the microphone — the things that make a handpan travel and record. Every handpan already ships with a softcase, a stool, a stand, a cloth and a mic.</p>
  </section>

  <section class="section wrap">
    <div class="acc-grid" id="accGrid"></div>
  </section>

  <section class="section wrap">
    <div class="reviews-band" style="border-top:1px solid var(--line); border-bottom:0">
      <p><strong>70% off a hardcase</strong> when it is bought with any handpan.</p>
      <a class="btn ghost" href="shop.html">See The Handpans</a>
    </div>
  </section>

</main>
<script src="js/shop-data.js"></script>
"""


# ---------------------------------------------------------------- Policies
def policy_body(title, lede, rows):
    blocks = "\n".join(
        "      <h2>%s</h2>\n      <p>%s</p>" % (h, t) for h, t in rows
    )
    return """
<main>

  <section class="wrap page-head">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> <span>/</span> <span>%s</span></nav>
    <p class="eyebrow">Plain Words, No Small Print</p>
    <h1>%s</h1>
    <p class="lede">%s</p>
  </section>

  <section class="section wrap">
    <div class="prose">
%s
    </div>
  </section>

</main>
""" % (title, title, lede, blocks)


RETURNS_ROWS = [
    ("Return Window", "Request a return within 30 days of receiving the handpan. Write to us first and we arrange the rest."),
    ("Condition", "The handpan comes back unplayed, in the case it arrived in. If something is wrong with the tuning, tell us — that is on us, not on the 30 days."),
    ("Refunds", "The refund goes back to the way you paid, once the handpan is with us again. Shipping back is at cost unless the fault was ours."),
    ("Customs And Duties", "If an unforeseen customs charge appears on delivery, send us the receipt and we reimburse it in full."),
    ("Something Damaged", "Send a photograph of the handpan and the packaging within 48 hours of delivery and we replace or repair it."),
]

PRIVACY_ROWS = [
    ("What We Keep", "Your name, address, email and the details of your order, so the handpan can be built, shipped and supported."),
    ("What We Do Not Keep", "No card numbers and no passwords. Payment is handled by the payment provider, and we never see the card."),
    ("Marketing", "You are on the list only if you asked to be. Every message has a way off it."),
    ("Your Data", "Ask and we will show you what we hold, correct it, or delete what the law lets us delete."),
    ("Cookies", "The site remembers your theme and your cart. Analytics are aggregate and never sold."),
]

TERMS_ROWS = [
    ("The Handpans", "Every handpan is built to order and hand-tuned. Two to three weeks is the normal production time; a rare key can take longer and we will tell you."),
    ("Prices", "Prices are shown in US dollars and include free worldwide shipping. Local duties are set by your country."),
    ("Orders", "An order is accepted when it is confirmed by email. If a finish turns out to be unavailable we offer the nearest, or refund it."),
    ("Returns", "The 30-day window and its conditions are set out on the returns page."),
    ("Lessons And Media", "The lessons, films and sheet music are for the person who bought them — please do not resell or republish them."),
]


# ---------------------------------------------------------------- Cart
def cart_body():
    return """
<main>

  <section class="wrap page-head">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> <span>/</span> <span>Cart</span></nav>
    <p class="eyebrow">Your Cart</p>
    <h1>Cart</h1>
    <p class="lede">A design mock: nothing here charges anything. On the live store this page holds the handpan you configured, with shipping and duties before you pay.</p>
  </section>

  <section class="section wrap">
    <div class="cart-empty">
      <div>
        <h2>Your Cart Is Empty</h2>
        <p>Pick a model, a finish and a scale, and it lands here.</p>
        <div style="display:flex; gap:0.7rem; flex-wrap:wrap; margin-top:1.2rem">
          <a class="btn" href="shop.html">See The Handpans</a>
          <a class="btn ghost" href="accessories.html">See Accessories</a>
        </div>
      </div>
      <div class="cart-lines">
        <h3>A Handpan In The Cart Looks Like This</h3>
        <ul class="order-lines">
          <li><span>Handpan</span><span>Premium Handpan</span></li>
          <li><span>Finish</span><span>Gold (Polished)</span></li>
          <li><span>Scale</span><span>D Hijaz</span></li>
          <li><span>Notes</span><span>9</span></li>
          <li><span>Tuning</span><span>440 Hz</span></li>
          <li><span>Shipping</span><span>Free worldwide</span></li>
          <li><span>First Handpan Offer</span><span>&minus;$101</span></li>
        </ul>
        <div class="cart-total"><span>Total</span><b>$1,318</b></div>
        <p class="small" style="margin:0 0 0.9rem">The $101 comes off your first handpan automatically at checkout &mdash; nothing to type in.</p>
        <a class="btn" href="product.html?model=premium" style="width:100%">Configure A Handpan</a>
      </div>
    </div>
  </section>

</main>
"""


# ---------------------------------------------------------------- Players
def players_body():
    rows = [
        ("https://www.youtube.com/@Ethereal.in.E", "Ethereal in E", "every coloured handpan he plays is a NovaPans", "ethereal"),
        ("https://www.youtube.com/watch?v=fsMpoG-MO1s", "Gabriele Pollina", "Italy — “Exploration”", "gabriele"),
        ("https://www.youtube.com/Nadayana", "Nadayana", "Romania — nine-note D Kurd", "nadayana"),
        ("https://www.youtube.com/watch?v=RMF6sp6tWHM", "Marcel Hutter", "29,000 views", "marcel"),
        ("https://www.youtube.com/watch?v=v4bnb7UlLOU", "Molly Khan", "her $600 vs $1,400 test", "molly"),
        ("https://www.youtube.com/watch?v=XJXa1qnUS3w", "Mayiia", "one solo, one take", "mayiia"),
        ("https://www.youtube.com/watch?v=cEudsWPl5LU", "Cami", "demo and unboxing", "cami"),
        ("https://www.youtube.com/watch?v=41RBFQ6Su3c", "Mark Perry", "unboxing and tuning check", "mark"),
        ("https://www.youtube.com/watch?v=JUqpu5XSdGw", "AFINI", "Starter Handpan, opened", "afini"),
    ]
    items = "\n".join(
        '      <li><a href="%s" target="_blank" rel="noopener">'
        '<img class="player-face" src="assets/players/%s.jpg" alt="%s" width="420" height="420" loading="lazy">'
        '<span class="player-name">%s</span><span class="player-line">%s</span></a></li>' % (u, slug, name, name, line)
        for u, name, line, slug in rows
    )
    return f"""
<main>

  <section class="wrap page-head">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> <span>/</span> <span>Those Who Play NovaPans</span></nav>
    <p class="eyebrow">Heard In The Wild</p>
    <h1>Those Who Play NovaPans</h1>
    <p class="lede">A short list, the ones we actually send people to. Every link goes to the player, not to us.</p>
  </section>

  <section class="section wrap">
    <ul class="player-list">
{items}
    </ul>
    <p class="small" style="margin-top:1.6rem">If you would rather learn than watch, <a href="learn.html#pros">Learn With Pros</a> is where we keep the teachers.</p>
  </section>

</main>
"""


if __name__ == "__main__":
    page("learn.html", "Learn The Handpan — Free Lessons | NovaPans",
         "Sixteen free handpan lessons, the NovaPans app, sheet music and thirty patterns. Learn the touch technique before you buy.",
         "learn.html", learn_body())
    page("videos.html", "Handpan Videos — Every Scale, Played | NovaPans",
         "Hear every handpan scale we sell, filmed on the handpans themselves. D Hijaz, C Sabye, D Sabye, G Lake, B Natural Minor, F# Pygmy, G# Kurd and F Halcyon.",
         "videos.html", videos_body())
    page("play.html", "The Virtual Handpan — Play Every Scale | NovaPans",
         "Play every NovaPans scale in the browser: tap the fields, switch scales, try 440 or 432 Hz.",
         "play.html", play_body())

    page("blog.html", "The Journal — Handpan Notes From The Workshop | NovaPans",
         "Guides to choosing, playing and keeping a handpan: scales, keys, note counts, tuning, care and the first songs to learn.",
         "blog.html", journal.index_body())
    for i, post in enumerate(journal.POSTS):
        prev_post = journal.POSTS[i - 1] if i else None
        next_post = journal.POSTS[i + 1] if i + 1 < len(journal.POSTS) else None
        page(f"blog-{post['slug']}.html", post["title"] + " | NovaPans Handpans",
             post["description"], "blog.html", journal.post_body(post, prev_post, next_post))

    page("choose.html", "How To Choose Your Handpan | NovaPans",
         "The short version of choosing a handpan: scale, key, model and size, in plain words.",
         "choose.html", choose_body())
    page("reviews.html", "Reviews — 4.99 From 209 Verified Owners | NovaPans",
         "209 verified Judge.me reviews averaging 4.99 out of 5, from handpan owners since 2016.",
         "reviews.html", reviews_body())
    page("faq.html", "Questions, Answered | NovaPans",
         "Shipping, note counts, tuning, finishes, the box contents and returns — the questions handpan buyers ask most.",
         "faq.html", faq_body())
    page("orders.html", "Track Your Order — Orders | NovaPans",
         "Follow your handpan from the workshop to your door, stage by stage.",
         "orders.html", orders_body())

    page("login.html", "Login — Your Account | NovaPans Handpans",
         "Sign in to see every handpan you have ordered, its stage in the workshop and its tracking.",
         "login.html", login_body())

    page("players.html", "Those Who Play NovaPans | NovaPans Handpans",
         "The players we send people to — from Ethereal in E to Gabriele Pollina, Nadayana and the community films.",
         "players.html", players_body())
    page("story.html", "Our Story — Making The Handpan Accessible | NovaPans Handpans",
         "Since 2016 NovaPans has worked to make the handpan accessible and affordable — built in volume, tuned by hand and sold directly.",
         "story.html", story_body())
    page("starter.html", "Starter Handpans — Every Finish, From $859 | NovaPans Handpans",
         "The NovaPans Starter Handpan in every finish: nine or twelve notes, nitrided steel, tuned by hand to 432 or 440. From $859.",
         "shop.html", starter_body())
    page("shop.html", "All Handpans — Every Finish | NovaPans Handpans",
         "Every NovaPans finish with its own photograph, across the Starter Handpan and the Premium Handpan.",
         "shop.html", shop_body())
    page("accessories.html", "Handpan Accessories | NovaPans Handpans",
         "Hardcases, softcases, busking microphones and sheet music for the handpan.",
         "accessories.html", accessories_body())
    page("returns.html", "Returns | NovaPans Handpans",
         "The 30-day return window, condition, refunds, customs and damage — in plain words.",
         "returns.html", policy_body("Returns", "Thirty days to change your mind, and a real person to write to.", RETURNS_ROWS))
    page("privacy.html", "Privacy | NovaPans Handpans",
         "What we keep, what we never keep, and how to have your data corrected or deleted.",
         "privacy.html", policy_body("Privacy", "What we hold, why we hold it, and how to have it removed.", PRIVACY_ROWS))
    page("terms.html", "Terms | NovaPans Handpans",
         "Production times, prices, orders, returns and the lesson library — the short version.",
         "terms.html", policy_body("Terms", "The short version of buying a handpan here.", TERMS_ROWS))
    page("cart.html", "Cart | NovaPans Handpans",
         "Your handpan, configured and ready — a design mock of the cart.",
         "cart.html", cart_body())
    page("contact.html", "Talk To Us | NovaPans",
         "Ask about scale, key, shipping or an order already placed. A person answers.",
         "contact.html", contact_body())
