#!/usr/bin/env python3
"""Builds the interior pages of the NovaPans redesign mock from one shell.

Run from the repo root:  python3 _build/build.py
Every page is plain static HTML, so GitHub Pages serves it as-is.
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent

NAV = [
    ("product.html", "Shop"),
    ("index.html#compare", "Compare"),
    ("learn.html", "Learn"),
    ("videos.html", "Videos"),
    ("reviews.html", "Reviews"),
    ("orders.html", "Orders"),
    ("contact.html", "Contact"),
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
<link rel="icon" href="favicon.png" type="image/png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/site.css">
{THEME_SCRIPT}
</head>
<body>
"""


def header(current):
    links = "\n".join(
        f'    <a href="{href}"{" aria-current=\"page\"" if href == current else ""}>{label}</a>'
        for href, label in NAV
    )
    return f"""
<header class="site">
  <div class="wrap header-in">
    <a class="brand" href="index.html"><img class="mark" src="assets/logo.png" alt="" width="38" height="38"><span class="lockup"><b>NovaPans</b><span>Handpans</span></span></a>
    <nav class="main" aria-label="Main">
{links}
    </nav>
    <div class="header-cta">
      <a class="cart" href="#">Cart (0)</a>
{THEME_BUTTON}
      <a class="btn small" href="index.html#finder">Find Your Pan</a>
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
        <p class="small" style="max-width:32ch">Handpans made playable for 5,000 people since 2016.</p>
      </div>
      <div>
        <h4>Shop</h4>
        <ul>
          <li><a href="https://www.novapans.com/collections/all-starter-handpans">Starter Handpans</a></li>
          <li><a href="https://www.novapans.com/collections/all-premium-handpans">Premium Handpans</a></li>
          <li><a href="https://www.novapans.com/collections/all-handpan-accessories">Accessories</a></li>
        </ul>
      </div>
      <div>
        <h4>Learn</h4>
        <ul>
          <li><a href="learn.html">Learn The Handpan</a></li>
          <li><a href="choose.html">How To Choose</a></li>
          <li><a href="videos.html">Handpan Videos</a></li>
          <li><a href="faq.html">Questions</a></li>
        </ul>
      </div>
      <div>
        <h4>Help</h4>
        <ul>
          <li><a href="reviews.html">Reviews</a></li>
          <li><a href="orders.html">Orders</a></li>
          <li><a href="contact.html">Contact</a></li>
          <li><a href="https://www.novapans.com/policies/refund-policy">Returns</a></li>
          <li><a href="https://www.novapans.com/policies/privacy-policy">Privacy</a></li>
        </ul>
      </div>
    </div>
    <div class="foot-note">
      <span>Design proposal for novapans.com — not the live store.</span>
      <span id="buildStamp">Live preview</span>
    </div>
  </div>
</footer>

<script src="js/site.js"></script>
</body>
</html>
"""


def page(filename, title, description, current, body):
    html = head(title, description) + header(current) + body + FOOTER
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


def learn_body():
    left = lesson_block(LESSONS[:2])
    right = lesson_block(LESSONS[2:])
    return f"""
<main>

  <section class="wrap page-head">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> <span>/</span> <span>Learn</span></nav>
    <p class="eyebrow">Free With Every Pan</p>
    <h1>Learn The Handpan For Free</h1>
    <p class="lede">Sixteen films take you from the first touch to playing riffs. They are the same lessons that ship with every pan — no purchase, no sign-up, no sheet music to read first.</p>
    <div class="head-meta">
      <span><b>16</b> Films In The Course</span>
      <span><b>30</b> Patterns To Play</span>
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

  <section class="section wrap" id="app">
    <div class="section-head">
      <h2>The NovaPans App</h2>
      <p>The whole Patterns series, free for the public — on your phone, next to the pan.</p>
    </div>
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
        <p>The same library on Google Play. Free to use with or without a pan of your own.</p>
        <a class="more" href="https://play.google.com/store/apps/details?id=com.novapan.app">Play Store Download</a>
      </article>
      <article class="card-soft">
        <span class="tag">Paper And Screen</span>
        <h3>Sheet Music, Lifetime Access</h3>
        <p>Lessons, songs and patterns on the handpan, as downloadable sheet music — one purchase, kept for good.</p>
        <a class="more" href="https://www.novapans.com/products/lessons-on-the-handpan">See The Sheet Music</a>
      </article>
    </div>
  </section>

  <section class="section wrap" id="patterns">
    <div class="lv">
      <div class="lv-copy">
        <p class="eyebrow">After The Course</p>
        <h2>Thirty Patterns To Play</h2>
        <p>Once the touch technique is under your hands, patterns are where the playing starts to sound like music. Each one is filmed slowly enough to copy.</p>
        <ul class="lv-list">
          <li><a href="https://www.novapans.com/pages/pattern-videos">The Pattern Videos</a></li>
          <li><a href="https://www.youtube.com/@NovaPansHandpans">The YouTube Channel</a></li>
          <li><a href="videos.html">Every Scale, Played</a></li>
        </ul>
      </div>
      <figure class="video-card">
        <button class="video-poster" id="learnPoster" type="button" aria-label="Play the first lesson">
          <img src="https://i.ytimg.com/vi/btuzkq9ziwI/hqdefault.jpg" alt="">
          <span class="video-play" aria-hidden="true"><svg viewBox="0 0 16 16"><path d="M4 2.5l9 5.5-9 5.5z"/></svg></span>
        </button>
        <figcaption>
          <b>Lesson 0.1, The Touch Technique</b>
          <a href="https://www.youtube.com/watch?v=btuzkq9ziwI" target="_blank" rel="noopener">Watch On YouTube</a>
        </figcaption>
      </figure>
    </div>
  </section>

  <section class="section band tint">
    <div class="wrap" style="display:flex; align-items:flex-end; justify-content:space-between; gap:2rem; flex-wrap:wrap">
      <div>
        <p class="eyebrow">Then Choose The Pan</p>
        <h2>Hear It First, Then Own It</h2>
        <p class="lede" style="margin-top:0.8rem">Every scale in the shop has its own film, played on the pan you would be buying.</p>
      </div>
      <div style="display:flex; gap:0.7rem; flex-wrap:wrap">
        <a class="btn" href="index.html#finder">Find Your Pan</a>
        <a class="btn ghost" href="product.html">See The Pans</a>
      </div>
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
]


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
    <p class="lede">The scales we sell, filmed on the pans themselves — nine notes, no studio trickery. Press one and listen for the sustain before you pick.</p>
  </section>

  <section class="section wrap">
    <div class="film-grid">
{films}
    </div>
    <p class="small" style="margin-top:2rem; max-width:60ch">Every film here is NovaPans' own, published on their YouTube channel. Scales and finishes follow what is in the shop this month.</p>
  </section>

  <section class="section wrap">
    <div class="section-head">
      <h2>Which One Is Yours?</h2>
      <p>Three questions, and the finder picks the model and note count for the way you play.</p>
    </div>
    <div style="display:flex; gap:0.7rem; flex-wrap:wrap">
      <a class="btn" href="index.html#finder">Find Your Pan</a>
      <a class="btn ghost" href="choose.html">How To Choose</a>
      <a class="btn ghost" href="learn.html">Learn It Free</a>
    </div>
  </section>

</main>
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

  <section class="section wrap">
    <div class="prose">
      <h2>1. The Scale</h2>
      <p>The scale is the set of notes the pan is tuned to, and it decides the mood more than the price does. If you are still torn, almost everyone is happy starting on one of the two most popular scales — Kurd or Amara.</p>
      <p>Prefer to hear the difference first? Every scale in the shop has its own film on the <a href="videos.html">videos page</a>.</p>

      <h2>2. The Key</h2>
      <p>The key is the first note the scale starts on. D3 is the most common because it sits comfortably in the middle of the range most songs are played in. Lower keys such as C3 and C#3 feel darker and rarer; higher keys such as F3 and G3 sing out more easily over background noise or other instruments.</p>
      <p>Trust your instinct here. There is no wrong first note.</p>

      <h2>3. The Model</h2>
      <p>Two models, and the difference is not size — it is tuning work.</p>
    </div>

    <div class="card-grid" style="margin-top:2rem">
      <article class="card-soft">
        <span class="tag">Starter</span>
        <h3>Generation 4</h3>
        <p>Bright, forgiving, and the pan the free lessons are written for. Full scale, pitch bends and sustain, with 28 finishes and nine or twelve notes.</p>
        <a class="more" href="product.html">See The Gen 4</a>
      </article>
      <article class="card-soft">
        <span class="tag">Premium</span>
        <h3>Premium Handpan</h3>
        <p>Stainless steel, longer sustain, more overtones. Built for recording and for sound work — nine notes up to twenty-five.</p>
        <a class="more" href="product.html?model=g7">See The Premium</a>
      </article>
      <article class="card-soft">
        <span class="tag">If You Are Torn</span>
        <h3>Our Advice</h3>
        <p>On a budget, take the Generation 4. With a couple of hundred more to spend, the Premium is the pan people keep for life.</p>
        <a class="more" href="index.html#finder">Let The Finder Decide</a>
      </article>
    </div>

    <div class="prose" style="margin-top:2.4rem">
      <h2>4. The Size</h2>
      <p>Size barely mattered until the mini handpan arrived in October 2024. It is 3–4 cm smaller across than a full pan and keeps the same projection, sustain and resonance — useful for smaller players, or for a pan that travels.</p>
      <p>Still unsure? <a href="contact.html">Ask us</a> and we will tell you what we would pick for the way you play.</p>
    </div>
  </section>

  <section class="section band tint">
    <div class="wrap" style="display:flex; align-items:flex-end; justify-content:space-between; gap:2rem; flex-wrap:wrap">
      <div>
        <p class="eyebrow">Three Questions Instead</p>
        <h2>Not Sure Yet?</h2>
        <p class="lede" style="margin-top:0.8rem">Answer three questions about your playing and your budget, and the finder puts you on one pan.</p>
      </div>
      <a class="btn" href="index.html#finder">Find Your Pan</a>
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
    <p class="lede">Every review on the store is collected by Judge.me from people who bought a pan. The average has sat at 4.99 out of 5 across 209 verified reviews.</p>
    <div class="head-meta">
      <span><b>4.99 / 5</b> Average Rating</span>
      <span><b>209</b> Verified Reviews</span>
      <span><b>5,000+</b> Players Since 2016</span>
    </div>
  </section>

  <section class="section wrap">
    <div class="card-grid">
      <article class="card-soft">
        <span class="tag">The Rating</span>
        <h3>4.99 Out Of 5</h3>
        <p>Collected by Judge.me on the live store, from buyers only — no reviews written by us.</p>
        <a class="more" href="https://www.novapans.com/pages/reviews">Read All 209 Reviews</a>
      </article>
      <article class="card-soft">
        <span class="tag">The Service</span>
        <h3>Answers Before And After</h3>
        <p>Owners write about the conversations as much as the pans — questions about scale, key and shipping, answered by a person.</p>
        <a class="more" href="contact.html">Ask Us Anything</a>
      </article>
      <article class="card-soft">
        <span class="tag">The Long Run</span>
        <h3>Pans People Keep</h3>
        <p>Most owners start on a Generation 4 and keep it even after they add a Premium. The lessons ship with both.</p>
        <a class="more" href="choose.html">How To Choose</a>
      </article>
    </div>
    <p class="small" style="margin-top:2rem; max-width:62ch">The live store embeds the full Judge.me review feed on its own reviews page. This mock links to it rather than inventing quotes or names.</p>
  </section>

  <section class="section wrap" style="border-top:0">
    <div class="reviews-band" style="border-top:1px solid var(--line); border-bottom:0">
      <p><strong>4.99 out of 5</strong> from 209 verified owners, collected on the live store.</p>
      <a class="btn ghost" href="https://www.novapans.com/pages/reviews">Read All 209 Reviews</a>
    </div>
  </section>

</main>
"""


# ---------------------------------------------------------------- FAQ
FAQS = [
    ("How Long Until My Handpan Arrives?",
     "Production takes two to three weeks, then shipping is free worldwide. You are not buying stock off a shelf — the pan is tuned for you and then sent."),
    ("Do I Need To Read Music?",
     "No. The free sixteen-film course starts with the touch technique and the layout of the scale, and the app holds the patterns you can copy by eye."),
    ("Nine Notes Or More?",
     "Nine is enough for a first year of playing and is the layout every lesson uses. The Generation 4 comes in nine or twelve notes; the Premium goes from nine up to twenty-five."),
    ("432 Hz Or 440 Hz?",
     "Both are offered, and you choose at checkout. The pan is tuned to your choice before it is packed — 440 Hz matches most recordings, 432 Hz is the calmer tuning many players prefer."),
    ("What Comes In The Box?",
     "A padded softcase with backpack straps, a folding stool at playing height, a handpan stand, a cleaning cloth with care notes, a busking and recording microphone, and five entries in the NovaPans raffle."),
    ("Can I Choose The Finish?",
     "Yes. The Generation 4 has 28 finishes and the Premium has 13, all shown on the product page. Where a finish has been photographed, the gallery swaps to that pan."),
    ("Is It Tuned Before It Ships?",
     "Every pan is hand-tuned and played through its full scale by the tuner before it is packed."),
    ("Do You Ship To My Country?",
     "Shipping is free worldwide. Local duties and taxes are set by your country rather than by us — ask and we will tell you what other buyers in your country have paid."),
    ("What If It Is Not Right For Me?",
     "Returns are accepted on unplayed pans within the window set out in the returns policy on the live store."),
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
    <p class="lede">Scale, key, shipping, or a pan that has been played for years and needs advice — ask. Most questions are answered the same day.</p>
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
          <span class="tag">On The Live Store</span>
          <h3>Contact The Team</h3>
          <p>The same form, wired up, on novapans.com.</p>
          <a class="more" href="https://www.novapans.com/pages/contact">Open The Contact Page</a>
        </div>
        <div class="card-soft">
          <span class="tag">Orders</span>
          <h3>An Order Already Placed</h3>
          <p>Questions about a pan in production or on its way.</p>
          <a class="more" href="https://www.novapans.com/pages/contact">Ask About An Order</a>
        </div>
        <div class="card-soft">
          <span class="tag">Before You Buy</span>
          <h3>Choosing A Pan</h3>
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


def orders_body():
    return """
<main>

  <section class="wrap page-head">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> <span>/</span> <span>Orders</span></nav>
    <p class="eyebrow">Track Your Pan</p>
    <h1>Where Is My Order?</h1>
    <p class="lede">Every pan is built to order, so the wait is real — two to three weeks in the workshop. Follow it stage by stage from the moment you pay to the knock at the door.</p>
  </section>

  <section class="section wrap">
    <form class="order-lookup" id="orderForm" novalidate>
      <div class="field">
        <label class="label" for="orderNo">Order Number</label>
        <input id="orderNo" name="order" type="text" placeholder="NP-1842" autocomplete="off" spellcheck="false">
      </div>
      <button class="btn" type="submit">Track Order</button>
    </form>
    <p class="lookup-hint">Your order number is in the confirmation email. Try a sample: <button type="button" data-demo="NP-1842">NP-1842</button> · <button type="button" data-demo="NP-1790">NP-1790</button> · <button type="button" data-demo="NP-1771">NP-1771</button></p>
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

    <p class="small" style="margin-top:2rem; max-width:64ch">This preview shows sample orders so the flow can be seen end to end. On the live store the same lookup reads the real order and its carrier scans.</p>
  </section>

  <section class="section wrap">
    <div class="section-head">
      <h2>Something Wrong With It?</h2>
      <p>A pan that has not moved in a week, the wrong scale, a courier that missed you — tell us and it is sorted.</p>
    </div>
    <div style="display:flex; gap:0.7rem; flex-wrap:wrap">
      <a class="btn" href="contact.html">Contact Us About An Order</a>
      <a class="btn ghost" href="faq.html">Shipping Questions</a>
    </div>
  </section>

</main>
""".replace("__STAGES__", stage_html())


if __name__ == "__main__":
    page("learn.html", "Learn The Handpan — Free Lessons | NovaPans",
         "Sixteen free handpan lessons, the NovaPans app, sheet music and thirty patterns. Learn the touch technique before you buy.",
         "learn.html", learn_body())
    page("videos.html", "Handpan Videos — Every Scale, Played | NovaPans",
         "Hear every handpan scale we sell, filmed on the pans themselves. D Hijaz, C Sabye, D Sabye, G Lake and B Natural Minor.",
         "videos.html", videos_body())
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
    page("contact.html", "Talk To Us | NovaPans",
         "Ask about scale, key, shipping or an order already placed. A person answers.",
         "contact.html", contact_body())
