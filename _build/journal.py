"""The Journal — the NovaPans blog set.

One index page and seven posts, generated into the same shell as the rest of
the mock. Target phrases first, posts second; every post answers the search
in the first paragraph and links into the shop or the lessons.
"""

INDEX_LEAD = (
    "Everything we know about choosing, playing and keeping a handpan, written out "
    "in plain words. No gear reviews for the sake of it, no top-ten lists."
)

# slug, card title, topic, read time, date, description, body
POSTS = [
    {
        "slug": "first-handpan",
        "title": "Your First Handpan: What Actually Matters",
        "topic": "Buying",
        "read": "6 min",
        "date": "2026-11-18",
        "date_label": "18 November 2026",
        "h1": "Your First Handpan: What Actually Matters",
        "description": "Scale, note count, key and budget for a first handpan, in the order that decides whether you keep playing.",
        "lead": "Most people buy their first handpan on looks, then spend a year learning around the choice. Here is the order we would decide in.",
        "body": """
<p class="answer"><b>The short answer.</b> A nine-note pan in D, on a scale you have actually heard, from a maker who tunes by hand. Everything else — finish, size, the extras in the box — is a preference.</p>

<h2>Start With The Scale, Not The Pan</h2>
<p>The scale is the set of notes the pan is tuned to, and it decides the mood more than the price does. A Kurd scale sounds minor and warm; an Amara sounds open and a little melancholy; a Hijaz sounds like the Middle East; a Pygmy sounds like a forest. You are not buying a pan and then choosing a scale — the scale is the instrument.</p>
<p>So hear them before you buy. Every scale we sell has its own film on the <a href="videos.html">videos page</a>, played on the pan you would receive. If you cannot decide, pick the one you would happily listen to for an hour with your eyes shut. That is the one you will practise.</p>

<h2>Then The Key</h2>
<p>The key is the first note the scale starts on. D3 is the most common because it sits in the middle of the range most handpan music is played in, and because almost every lesson, pattern and song online is written in D. Lower keys such as C3 feel darker; higher keys such as F3 and G3 cut through a room more easily.</p>
<p>There is no wrong first note, but D is the one that makes learning easier, because the lessons match the pan in your hands.</p>

<h2>Nine Notes Or Twelve</h2>
<p>Nine notes is a full scale and enough for a first year of playing. Twelve adds three notes an octave lower, so you can hold a bass note under the melody. It costs a little more and it is the upgrade people notice most when they get it. <a href="blog-nine-or-twelve.html">We wrote the long version here</a>.</p>

<h2>What You Are Paying For</h2>
<p>Not size. A pan is roughly the same diameter across the range; what changes is the tuning work. The <a href="product.html">Starter Handpan</a> is nitrided steel, tuned to full scale with pitch bends and sustain, and it is the pan our free lessons are written for — from $859. The <a href="product.html?model=g7">Premium Handpan</a> is stainless steel with longer sustain and more overtones, built for recording and sound work — from $1,419.</p>
<p>If you have never played an instrument, take the smaller pan. We have not met anyone who regretted buying the cheaper pan first, and we have met plenty who bought a professional instrument before they could play it and then felt guilty about the money.</p>

<h2>What Comes In The Box</h2>
<p>A softcase, a stand, a stool, a cleaning cloth and a busking microphone — the things you would otherwise buy in the first month. Shipping is free worldwide, and the pan is built to order in two to three weeks.</p>

<h2>The One Thing To Check Before You Pay</h2>
<p>Ask how the maker tunes. A handpan is tuned by hand, with a hammer, note by note, and the difference between a good pan and a cheap one is usually in that work — not in the steel. Our pans are hand-tuned and quality-checked against a five to ten cent threshold before they ship, and every one is played before it is packed.</p>

<p class="post-end">Next: <a href="blog-scales-explained.html">Handpan Scales Explained</a>, or go straight to <a href="choose.html">how to choose</a>.</p>
""",
    },
    {
        "slug": "scales-explained",
        "title": "Handpan Scales Explained, In Plain Words",
        "topic": "Scales",
        "read": "7 min",
        "date": "2026-11-24",
        "date_label": "24 November 2026",
        "h1": "Handpan Scales Explained, In Plain Words",
        "description": "Kurd, Amara, Hijaz, Pygmy, Sabye, Lake and Halcyon — what each handpan scale sounds like and who it suits.",
        "lead": "A handpan scale is not a tuning you can change later. It is the instrument's personality, decided before the first note is hammered. Here is what the common ones actually sound like.",
        "body": """
<p class="answer"><b>The short answer.</b> Minor scales (Kurd, Amara) are the safest first choice. Hijaz is dramatic, Pygmy is playful and open, Sabye and Lake sit between. If you can hum the mood you want, the scale list will tell you which one it is.</p>

<h2>What A Scale Is On A Handpan</h2>
<p>A handpan has a central note — the ding — and a ring of tone fields around it. The scale is the set of notes those fields are tuned to, usually nine, twelve or more. Because the fields are physically hammered into shape, the scale is fixed at the workshop. You choose it once, when you order.</p>
<p>The layout is not a keyboard. The notes are arranged so that neighbouring fields sound good together, which is why a handpan makes a pleasant sound even when you play randomly. That is also why the scale matters so much: the instrument is built to keep you inside it.</p>

<h2>The Scales we Sell, And What They Sound Like</h2>
<ul>
<li><b>D Kurd.</b> The classic. Minor, warm, forgiving. If someone plays a handpan in a film and you cannot name the scale, it is probably this one.</li>
<li><b>D Amara.</b> Also minor, but with a slightly different interval at the top — a little more wistful. Many players prefer it to Kurd once they have played both.</li>
<li><b>D Hijaz.</b> The dramatic one. That raised second is what makes it sound Middle Eastern; it is the scale people recognise from film scores.</li>
<li><b>C and D Sabye.</b> A gentler, more suspended mood. Good for meditation and for playing with others, because it leaves space.</li>
<li><b>G Lake.</b> Bright, open, a touch folky. Higher and clearer than the D pans, and it carries well outdoors.</li>
<li><b>B Natural Minor.</b> Softer and darker, because it starts lower. Lovely for slow playing, less useful if you want to be heard in a group.</li>
<li><b>F# Pygmy.</b> The playful one. Wide intervals, a pentatonic feel — almost impossible to make it sound sad.</li>
<li><b>F Halcyon.</b> A modern scale, calm and spacious, with a top end that rings for a long time.</li>
<li><b>G# Kurd, mini.</b> The same warm minor sound in a smaller pan — three to four centimetres across smaller, same projection.</li>
</ul>

<h2>How To Choose Without Hearing Them All</h2>
<p>Two useful questions. First: do you want to play alone, in a quiet room, or with other people and outdoors? Quiet and alone, take a low, dark scale. With others, take something brighter and higher. Second: what do you want it to feel like — warm, dramatic, or playful? Warm is Kurd or Amara, dramatic is Hijaz, playful is Pygmy.</p>
<p>Then hear the ones you shortlisted. Every scale we sell has its own film on the <a href="videos.html">videos page</a>, and the hero of the <a href="index.html">homepage</a> plays them one after another.</p>

<h2>Can The Scale Be Changed Later?</h2>
<p>No, and we would not trust anyone who says yes. Retuning a whole scale means re-hammering every tone field, which changes the steel. Any other tuning can be ordered from the workshop before it is built — Kurd, Amara, Celtic, Pygmy, Aegean, Lydian, Halcyon or something custom — but once the pan exists, the scale is the scale.</p>

<h2>What If we Want To Play With A Guitar?</h2>
<p>Then choose a key that matches what your friends play in. D is the easiest, because guitar players reach D chords without moving much. C is the next easiest. If you already play with a fixed group, ask us before you order and we will tell you which of our scales sits best with theirs.</p>

<p class="post-end">Next: <a href="blog-432-vs-440.html">432 Hz Or 440 Hz</a>, or hear them all on the <a href="videos.html">videos page</a>.</p>
""",
    },
    {
        "slug": "432-vs-440",
        "title": "432 Hz Or 440 Hz: The Honest Answer",
        "topic": "Tuning",
        "read": "5 min",
        "date": "2026-11-27",
        "date_label": "27 November 2026",
        "h1": "432 Hz Or 440 Hz: The Honest Answer",
        "description": "What 432 Hz and 440 Hz tuning actually change on a handpan, how to choose, and what it means when you play with others.",
        "lead": "Half the questions we get are about this, and most of the answers online are mysticism. Here is what the number actually does.",
        "body": """
<p class="answer"><b>The short answer.</b> 440 Hz matches the modern concert pitch everything else is tuned to. 432 Hz is a slightly lower reference that many players find calmer. Neither is more correct, and neither will make you a better player — but the choice matters if you play with other instruments.</p>

<h2>What The Number Means</h2>
<p>440 Hz is the frequency of the A above middle C, and it is the reference the whole world tunes to — orchestras, guitars, pianos, DAWs. When a pan is tuned to 440, its D is the same D as a guitar's D.</p>
<p>432 Hz lowers that reference by about a third of a semitone. The pan is not out of tune with itself; every note is shifted down very slightly, together. It sounds a little warmer, a little softer. Some people feel it in the body more. Others hear no difference at all, and they are not wrong.</p>

<h2>Which One Should You Order</h2>
<p>If you will play alone, at home, for yourself — take either, and take 432 only if you like the idea of it. If you will play with a guitar, a piano, a singer or a band, take 440. That is not a preference; it is the only way the notes will line up.</p>
<p>If you are buying your first pan and you are not sure, take 440. You can always play a 440 pan quietly. You cannot retune it to 432 later.</p>

<h2>The Claim we Will Not Make</h2>
<p>We will not tell you that 432 Hz heals anything, aligns your chakras, or is the frequency of the universe. We have sold both for years and we have never seen a player improve because of the number. What changes your playing is time with the instrument. What the number changes is how it sits with other musicians, and how it feels to you.</p>

<h2>How It Is Done</h2>
<p>Both tunings are set at the workshop, note by note, with a tuner. It is the same work either way — the target is simply a little lower. Every pan is checked before it ships, and the tuning is written on the label inside the rim.</p>

<h2>If You Already Own A Pan</h2>
<p>Check the label or ask the maker. Most pans are 440. If yours is 432, you will notice when you play along to a recording: it will sound slightly flat, and you will find yourself wanting to tune the recording up rather than the pan down. That is the giveaway, and it is normal.</p>

<p class="post-end">Next: <a href="blog-nine-or-twelve.html">Nine Notes Or Twelve?</a>, or see the pans on the <a href="shop.html">shop page</a>.</p>
""",
    },
    {
        "slug": "how-a-handpan-is-made",
        "title": "How A Handpan Is Made: Steel, Hammers And Tuning",
        "topic": "Craft",
        "read": "6 min",
        "date": "2026-12-01",
        "date_label": "1 December 2026",
        "h1": "How A Handpan Is Made: Steel, Hammers And Tuning",
        "description": "How a handpan is built: nitrided steel shells, hammered tone fields, hand tuning and the checks a pan passes before it ships.",
        "lead": "A handpan looks like one object. It is really two steel shells, a few hundred hammer blows and a long afternoon of tuning. Here is the whole process, without the romance.",
        "body": """
<p class="answer"><b>The short answer.</b> Two steel shells are shaped, glued into one body, and every tone field is hammered by hand until it sounds the right note. The last step — tuning — is the one that decides whether the pan is good.</p>

<h2>The Shells</h2>
<p>A handpan starts as two round steel shells, dimpled in the middle to form the ding. The top shell carries the tone fields; the bottom shell has a hole in it, the gu, which lets the air move and gives the pan its low resonance. The two are joined into one sealed body.</p>
<p>The steel matters. Nitrided steel is the standard for a reason: the surface hardens, so the pan resists rust and holds its tuning longer. It is what the Starter Handpan is made from. Stainless steel is harder to work and more expensive, but it rings longer and gives more overtones — that is the Premium Handpan.</p>

<h2>The Tone Fields</h2>
<p>Each note is a shallow dish hammered into the top shell, with a raised centre. The shape of that dish sets the pitch, and the hammer work around it sets the overtones. A tuner shows the note; the ear decides whether it sounds right.</p>
<p>This is why two pans in the same scale can sound different. The notes can both read D on a tuner and still feel different, because the overtones above the fundamental are shaped by hand, not by a machine.</p>

<h2>Tuning</h2>
<p>Tuning happens after the fields are formed, and it is slow. Every note has at least two or three partials that have to be brought into line with each other, and moving one affects its neighbours. A pan can go back and forth between the tuner and the hammer for hours before it settles.</p>
<p>Our pans are checked against a five to ten cent threshold — roughly the point where a trained ear starts to notice — and anything outside it goes back for retuning rather than into a box.</p>

<h2>What The Marks On The Steel Are</h2>
<p>Every handpan shows small dimples around the notes, and buyers sometimes mistake them for damage. They are tuning marks: the evidence of the hammer work that made the note. They are part of the instrument, not a fault, and they are on every pan that has been played into tune by a person.</p>

<h2>The Last Check</h2>
<p>Before it ships, the pan is played. Every note, both hands, softly and hard, checking for dead fields, buzzes and rattles, and checking that the scale holds together when you move around the ring. Then it is packed with its case, stand and microphone and sent out.</p>

<h2>Why It Takes Two To Three Weeks</h2>
<p>Because the tuning cannot be rushed and the pans are made to order. That wait is the whole difference between a handpan and a steel drum: one is tuned until it is right, the other is pressed until it is finished.</p>

<p class="post-end">Next: <a href="blog-care.html">Looking After A Handpan</a>, or see the <a href="shop.html">two models</a>.</p>
""",
    },
    {
        "slug": "nine-or-twelve",
        "title": "Nine Notes Or Twelve? How Many Notes You Need",
        "topic": "Buying",
        "read": "4 min",
        "date": "2026-12-03",
        "date_label": "3 December 2026",
        "h1": "Nine Notes Or Twelve? How Many Notes You Need",
        "description": "What the extra three notes on a twelve-note handpan actually give you, and whether they are worth it on a first pan.",
        "lead": "The upgrade people ask about most, and the one that is easiest to overpay for. Here is what the extra notes do.",
        "body": """
<p class="answer"><b>The short answer.</b> Nine notes is a full scale and enough for years of playing. Twelve adds three notes an octave below, which lets you hold a bass note under a melody. If you can afford it, it is the upgrade worth having.</p>

<h2>What The Notes Are</h2>
<p>A nine-note pan has the ding plus eight tone fields — the scale, top to bottom. A twelve-note pan has the ding plus eleven: the same scale, plus three notes an octave lower than the first three of the scale.</p>
<p>Nothing is taken away. The upper part of the pan is identical, so everything you learn on a nine-note pan transfers. The extra notes sit at the bottom of the ring and give you a lower register to play with.</p>

<h2>What They Let You Do</h2>
<p>Three things, roughly. You can play a bass note under a melody instead of only the melody. You can finish a phrase an octave down, which sounds resolved in a way the upper notes cannot. And you can accompany a singer or another instrument without everything sitting in the same register.</p>
<p>If you plan to record, or to play with other people, that lower octave is the difference between a nice sound and an arrangement.</p>

<h2>When Nine Is Enough</h2>
<p>If you are starting out, nine is genuinely enough — the whole free course on the <a href="learn.html">learn page</a> is written on a nine-note pan, and most of the music people play on a handpan lives in the upper ring anyway. Buy nine, play for a year, and if you find yourself reaching for a note that is not there, you will know exactly what to order next.</p>

<h2>The Cost Of The Upgrade</h2>
<p>On the Starter Handpan, twelve notes costs $90 more than nine — $949 against $859. That is the cheapest upgrade in the whole catalogue, and it is why most people take it when they order. On the Premium Handpan the range runs from nine notes up to twenty-five, and the price climbs with the tuning work.</p>

<h2>What we Would Do</h2>
<p>If this is your first pan and the $90 is easy, take twelve. If it is not easy, take nine and put the difference towards a case or a lesson. Both are real instruments; the extra octave is a tool, not a requirement.</p>

<p class="post-end">Next: <a href="blog-first-handpan.html">Your First Handpan</a>, or <a href="choose.html">how to choose</a> in four steps.</p>
""",
    },
    {
        "slug": "beginner-songs",
        "title": "Five Songs To Learn First On A Handpan",
        "topic": "Playing",
        "read": "5 min",
        "date": "2026-12-05",
        "date_label": "5 December 2026",
        "h1": "Five Songs To Learn First On A Handpan",
        "description": "Five pieces that work on a nine-note handpan in D, in the order to learn them, with the pattern each one teaches.",
        "lead": "You do not need sheet music to start. These five are the ones we give people in their first month, in the order that builds on itself.",
        "body": """
<p class="answer"><b>The short answer.</b> Start with a two-note pulse, then a walking pattern, then a simple melody you already know. The point is not the song — it is the hand movement each one teaches.</p>

<h2>Before The Songs: The Touch</h2>
<p>A handpan is played with the pads of the fingers and the base of the thumb, not the tips, and not with force. Strike near the edge of the field and let the note bloom. If you are pressing, you are damping it. Our first lesson film covers this in eleven minutes — <a href="learn.html">watch it before you learn a song</a>, because the songs assume it.</p>

<h2>1. The Ding Pulse</h2>
<p>Play the centre note with one thumb, steady, in time — four beats, then eight, then sixteen. Nothing else. It sounds like nothing and it teaches the two things everything else needs: a relaxed hand and a steady pulse. Do it for two minutes a day for a week.</p>

<h2>2. Two Notes, Alternating</h2>
<p>Pick the ding and one field next to it. Alternate between them in a slow, even pattern. This is the first real handpan sound, and it is where you learn to move without looking. When it is comfortable, swap the second note for a different field and notice how the mood changes.</p>

<h2>3. Walking The Ring</h2>
<p>Play around the ring of tone fields, one note per beat, all the way round and back. This is the pattern called walking the hands, and it is the backbone of most handpan playing. Once it is smooth, start leaving notes out — every other note, then every third. That is how riffs are made.</p>

<h2>4. A Melody You Already Know</h2>
<p>Take something simple — a nursery rhyme, a folk tune, a film theme — and find its notes on the pan. Because the scale is fixed, you will have to transpose it into the pan's key, and that is the exercise: working out which notes you have and which you do not. Most songs survive losing a note or two.</p>

<h2>5. A Two-Chord Loop</h2>
<p>Play a low note, then a small chord above it, and repeat. That is the shape of most handpan accompaniment, and it is what makes the instrument sound like a whole piece of music rather than a melody. Once you can hold a loop, you can improvise over it for as long as you like.</p>

<h2>How Long Until It Sounds Good</h2>
<p>Honestly, about a month of short daily practice. Ten minutes a day beats an hour on Sunday. The instrument is forgiving — it is hard to make a bad sound on it — and that is exactly why people stick with it.</p>
<p>If you want the structured version, the sixteen films on the <a href="learn.html">learn page</a> go through the same ground in order, and they are free.</p>

<p class="post-end">Next: <a href="blog-care.html">Looking After A Handpan</a>, or hear the scales on the <a href="videos.html">videos page</a>.</p>
""",
    },
    {
        "slug": "care",
        "title": "Looking After A Handpan: Rust, Tuning And Travel",
        "topic": "Keeping It",
        "read": "5 min",
        "date": "2026-12-06",
        "date_label": "6 December 2026",
        "h1": "Looking After A Handpan: Rust, Tuning And Travel",
        "description": "How to keep a handpan in tune and rust-free: hands, humidity, cleaning, cases, travel and the things that actually damage it.",
        "lead": "A handpan is a piece of tuned steel, which means two enemies: water and impact. Everything else is a habit.",
        "body": """
<p class="answer"><b>The short answer.</b> Clean and dry it after playing, keep it out of humid rooms, store it in its case, and never let anything hit a tone field. Do that and it will hold its tuning for years.</p>

<h2>Your Hands Are The Main Thing</h2>
<p>Sweat is acidic and steel does not like it. Wipe the pan down with a dry microfibre cloth after every session — the same cloth that comes in the box — and wash your hands before you play if you have been eating or working. That single habit prevents most of the rust we see.</p>

<h2>Humidity And Temperature</h2>
<p>Nitrided steel resists rust far better than plain steel, but no handpan enjoys a bathroom, a kitchen or a coastal room with the windows shut. Keep it somewhere dry and stable. Do not leave it in a car in the sun, and do not bring a cold pan straight into a warm damp room and play it — let it come to room temperature first.</p>

<h2>Cleaning</h2>
<p>Dry cloth for dust and fingerprints. If something sticks, a barely damp cloth, then dry it immediately and completely. No polish, no oil, no abrasive. If you see a spot of rust starting, treat it early with a soft cloth and a little care — a small spot is easy, a patch is not.</p>

<h2>Tuning</h2>
<p>A handpan does not go out of tune the way a guitar does. It drifts slowly, over years, and only if it is knocked or played very hard in one spot. If a note starts to sound dull or a field buzzes, that is usually a sign something has moved — send it to a tuner rather than adjusting it yourself. Hammering a field without the right tools makes it worse, and it is not reversible.</p>

<h2>Storing And Travelling</h2>
<p>Keep it in its softcase with nothing pressing on the top shell. In a car, put it on the floor behind a seat rather than in the boot loose. On a plane, a handpan fits in the overhead bin of most aircraft if it is in a softcase, but ask at the gate — and never check it as hold luggage without a hardcase.</p>

<h2>Playing Outdoors</h2>
<p>Busking is what these pans are made for, and the microphone in the box is there for it. Just keep it off wet grass, out of direct sun for long stretches, and wipe it down when you get home. Cold hands and cold steel sound different — give it a few minutes to warm up before you judge the tuning.</p>

<h2>What Actually Damages A Pan</h2>
<p>Dropping it, hitting a tone field with a ring or a key, leaving it damp, and leaving it in a hot car. Not playing it. Playing it is the point, and a well-kept pan that is played every day will outlast one that sits in a case.</p>

<p class="post-end">Next: <a href="blog-how-a-handpan-is-made.html">How A Handpan Is Made</a>, or see the <a href="accessories.html">cases and microphones</a>.</p>
""",
    },
]


def index_body():
    cards = "\n".join(
        f"""      <article class="post-card">
        <a href="blog-{p['slug']}.html">
          <span class="post-topic">{p['topic']}</span>
          <h3>{p['title']}</h3>
          <p>{p['description']}</p>
          <span class="post-meta">{p['date_label']} · {p['read']} read</span>
        </a>
      </article>"""
        for p in POSTS[1:]
    )
    first = POSTS[0]
    return f"""
<main>

  <section class="wrap page-head">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> <span>/</span> <span>The Journal</span></nav>
    <p class="eyebrow">Notes From The Workshop</p>
    <h1>The Journal</h1>
    <p class="lede">{INDEX_LEAD}</p>
  </section>

  <section class="section wrap">
    <a class="post-feature" href="blog-{first['slug']}.html">
      <span class="post-topic">Start Here</span>
      <h2>{first['title']}</h2>
      <p>{first['lead']}</p>
      <span class="post-meta">{first['date_label']} · {first['read']} read</span>
    </a>
  </section>

  <section class="section wrap">
    <div class="post-grid">
{cards}
    </div>
  </section>

  <section class="section band tint">
    <div class="wrap" style="display:flex; align-items:flex-end; justify-content:space-between; gap:2rem; flex-wrap:wrap">
      <div>
        <p class="eyebrow">Hear It, Don't Read It</p>
        <h2>Every Scale, Played</h2>
        <p class="lede" style="margin-top:0.8rem">Reading about a scale is no substitute for hearing one. Every handpan we have has its own video.</p>
      </div>
      <a class="btn" href="videos.html">Hear The Scales</a>
    </div>
  </section>

</main>
"""


def schema(post):
    return (
        '<script type="application/ld+json">'
        '{"@context":"https://schema.org","@type":"BlogPosting",'
        f'"headline":"{post["title"]}",'
        f'"description":"{post["description"]}",'
        f'"datePublished":"{post["date"]}",'
        '"author":{"@type":"Person","name":"David","worksFor":{"@type":"Organization","name":"NovaPans Handpans"}},'
        '"publisher":{"@type":"Organization","name":"NovaPans Handpans"},'
        '"mainEntityOfPage":{"@type":"WebPage","@id":"blog-' + post["slug"] + '.html"}'
        '}</script>'
    )


def post_body(post, prev_post, next_post):
    prev_link = next_link = ""
    if prev_post:
        prev_link = f'<a href="blog-{prev_post["slug"]}.html">← {prev_post["title"]}</a>'
    if next_post:
        next_link = f'<a href="blog-{next_post["slug"]}.html">{next_post["title"]} →</a>'
    return f"""{schema(post)}
<main>

  <article class="wrap article">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> <span>/</span> <a href="blog.html">The Journal</a> <span>/</span> <span>{post['topic']}</span></nav>
    <p class="eyebrow">{post['topic']}</p>
    <h1>{post['h1']}</h1>
    <p class="lede">{post['lead']}</p>
    <p class="article-meta">{post['date_label']} · {post['read']} read · By David, NovaPans</p>

    <div class="prose article-body">
{post['body']}
    </div>

    <div class="article-foot">
      {prev_link}
      {next_link}
    </div>
  </article>

  <section class="section band tint">
    <div class="wrap" style="display:flex; align-items:flex-end; justify-content:space-between; gap:2rem; flex-wrap:wrap">
      <div>
        <p class="eyebrow">Two Pans, One Decision</p>
        <h2>See The Pans</h2>
        <p class="lede" style="margin-top:0.8rem">The Starter Handpan from $859, the Premium Handpan from $1,419. Free shipping, built in 2–3 weeks.</p>
      </div>
      <a class="btn" href="shop.html">See The Pans</a>
    </div>
  </section>

</main>
"""
