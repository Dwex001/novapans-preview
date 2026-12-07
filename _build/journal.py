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
        "slug": "the-ding",
        "title": "The Ding: The Note Everything Is Built Around",
        "topic": "Anatomy",
        "read": "5 min",
        "date": "2026-12-07",
        "date_label": "7 December 2026",
        "h1": "The Ding: The Note Everything Is Built Around",
        "description": "What the ding is, why it sits in the middle of the handpan, and why the whole scale is named after it.",
        "lead": "Every handpan has one big note in the middle and eight or eleven smaller ones around it. The one in the middle is the ding, and it decides everything else.",
        "body": """
<p class="answer"><b>The short answer.</b> The ding is the round dome in the centre of the handpan. It carries the root note of the scale, it is the lowest note you can play, and it is the one note every other field is tuned against.</p>

<h2>Why It Is Called The Ding</h2>
<p>Because that is roughly what it sounds like — a clean, low, bell-like strike with very little of the wobble the tone fields have. Early makers used the word and it stuck. In notation it is number 1: the ding is the first note, then the ring runs 2 to 9, which is why every lesson and every tab starts from the middle rather than the outside.</p>
<p>The app shows this clearly: open any pattern and the handpan has all nine fields numbered, with the ding sitting in the middle as 1. <a href="learn.html#app">It is free to download</a>.</p>

<h2>It Is The Root, Not A Bonus Note</h2>
<p>On a D Kurd handpan the ding is D. The nine fields around it are the rest of the scale, and every one of them is tuned as an interval from that D. That is why the scale is named after the ding: D Kurd means the ding is D and the shape above it is Kurd. Move the ding to E and you have E Kurd — same shape, new root.</p>
<p>It also means the ding is the note you will return to. Play a phrase and it wants to finish there. Most beginners under-use it and treat it as a drum; players who have been at it a year treat it as home.</p>

<h2>Why It Sits In A Dome</h2>
<p>Strike the middle of a flat piece of steel and you get a dull thud. Stretch the steel into a dome and it becomes a tuned resonator with a strong fundamental, a long tail and a soft attack — much softer than the tone fields, because the dome cannot be struck sharply the way a smaller field can. Hold your hand flat over the middle for a moment after a strike and you will hear the note disappear, which is a useful trick for ending a phrase cleanly.</p>

<h2>How To Play It Well</h2>
<p>Use the pad of the finger or the side of the thumb, not the nail, and let the hand bounce. The dome is big enough that you can strike slightly off-centre and lose almost nothing, which makes it a forgiving place to learn a steady rhythm. If you are playing a fast pattern, the ding can carry the pulse underneath it while the fields do the melody.</p>
<p>One habit worth building early: when you play the ding, do not hit harder than the fields. Beginners tend to thump it because it is bigger, and the bass then swamps the melody. Same weight, softer strike, and the mix holds together.</p>

<h2>Twelve Notes Change Nothing About It</h2>
<p>A twelve-note handpan adds three low notes around the outside, not inside. The ding stays the ding, still 1, still in the middle, still the root. <a href="blog-nine-or-twelve.html">We wrote about the difference between nine and twelve here.</a></p>

<p class="post-end">Next: <a href="blog-tuning-drift.html">Why Handpans Go Out Of Tune</a>, or hear a scale played <a href="videos.html">note by note in the videos</a>.</p>
""",
    },
    {
        "slug": "tuning-drift",
        "title": "Why Handpans Go Out Of Tune, And What To Do About It",
        "topic": "Keeping It",
        "read": "6 min",
        "date": "2026-12-07",
        "date_label": "7 December 2026",
        "h1": "Why Handpans Go Out Of Tune, And What To Do About It",
        "description": "How a handpan drifts out of tune, the signs worth listening for, and why retuning is a tuner's job rather than a home repair.",
        "lead": "A handpan does not slip out of tune the way a guitar does. It moves slowly, in one or two fields, and only when something has happened to the steel.",
        "body": """
<p class="answer"><b>The short answer.</b> Steel moves with impact, heat and time. A handpan that has been dropped, knocked, or played very hard in one spot will drift, and the fix is a tuner with the right hammers — not a home adjustment.</p>

<h2>What A Drifting Note Sounds Like</h2>
<p>The tell is rarely that a note is obviously wrong. It is that a field stops ringing as long, or develops a beat — a faint wobble or shimmer against the note beside it. Play the scale slowly and listen for the one that does not bloom. Sometimes the note has dropped a few cents; sometimes the pitch is fine and the overtone has moved, which sounds dull rather than flat.</p>
<p>A quick check: play the field, then hum the note you expect. If the hum and the handpan fight each other, the field has moved.</p>

<h2>Four Causes, In Order Of Likelihood</h2>
<p><b>Impact.</b> A knock against a table, a dropped bag, a ring hitting a field while playing. This is the common one, and it is why we say never let anything touch a tone field.</p>
<p><b>Heat.</b> A handpan left in a car in summer, or in direct sun for an hour at a market, moves unevenly as it warms and cools. Not usually permanent, but repeat it often enough and it stops being temporary.</p>
<p><b>Hard play in one spot.</b> Hitting the same field with a nail, a stick or a heavy hand for months will deform it. The steel remembers.</p>
<p><b>Time.</b> Years of ordinary playing move a handpan by a few cents. That is normal and most players never need it corrected.</p>

<h2>What Not To Do</h2>
<p>Do not hammer a field. Do not "tap it back". Do not use a rubber mallet, a screwdriver handle, or advice from a forum thread with a photo. A tone field holds its pitch through a specific shape under tension, and a home adjustment does not restore shape, it displaces it — usually into a worse position than the field was in. We have seen handpans arrive for tuning where a small drift had been hammered into three wrong notes.</p>

<h2>What A Tuning Actually Involves</h2>
<p>A tuner works the field from the outside in with a hammer and a small anvil, checking the fundamental and the first overtone together — a handpan note is tuned in two layers, and moving one moves the other. It takes an experienced tuner twenty minutes to an hour for a single field, and it is done by ear and by meter at the same time.</p>
<p>Our handpans leave the workshop tuned and quality-checked against a five to ten cent threshold, and every one is played through its full scale before it is packed. If yours arrives wrong, that is ours to fix, not yours.</p>

<h2>How To Keep It Where It Is</h2>
<p>Wipe it dry after playing, store it in its case, keep it out of hot cars and damp rooms, and do not strike a field with anything except your hands. That is genuinely most of it. <a href="blog-care.html">The longer care guide is here</a>.</p>

<p class="post-end">Next: <a href="blog-used-handpan.html">Buying A Used Handpan</a>, or see <a href="shop.html">the two models</a>.</p>
""",
    },
    {
        "slug": "used-handpan",
        "title": "Buying A Used Handpan: Eight Things To Check",
        "topic": "Buying",
        "read": "7 min",
        "date": "2026-12-06",
        "date_label": "6 December 2026",
        "h1": "Buying A Used Handpan: Eight Things To Check",
        "description": "A second-hand handpan can be a bargain or an expensive lesson. Eight checks, in the order that catches the expensive problems first.",
        "lead": "A used handpan is often the cheapest way into a real instrument, and the easiest way to buy someone else's mistake. These are the checks worth doing before money changes hands.",
        "body": """
<p class="answer"><b>The short answer.</b> Hear it played on a live call, check every field for a clean bloom, look for rust and dents at the rim and the ding, and ask who tuned it and when. If the seller will not play it live, walk away.</p>

<h2>1. Insist On A Live Call, Not A Recording</h2>
<p>A recording can be edited, and a good player can hide a dull field inside fast playing. Ask for a video call where they play each note slowly, one at a time, and hold it. You are listening for a clean bloom on every field and a tail that lasts. If they refuse, that is the answer.</p>

<h2>2. Play Every Field, Slowly</h2>
<p>Not the scale, the notes. Nine separate strikes, each left to ring out. Listen for one that stops early, buzzes, or fights the note beside it. Any field that sounds dull is either drifting or dented, and both cost money.</p>

<h2>3. Look At The Ding</h2>
<p>The dome in the middle should be smooth and symmetrical. A ding with a crease, a flat spot or a wobble in the circle has taken a hit, and the ding is the hardest note to put right.</p>

<h2>4. Check The Rim And The Underside</h2>
<p>Run a finger around the rolled rim — dents there throw off how the shell rings. Turn it over and look inside: rust starts in the bottom shell, where condensation sits, long before it shows on top.</p>

<h2>5. Look For Rust, Not Patina</h2>
<p>Nitrided steel develops a warm, uneven surface over time and that is fine. Orange-brown bloom, flaking, or anything that leaves a mark on a cloth is rust, and rust under a tone field means a tuning bill.</p>

<h2>6. Ask Who Tuned It And When</h2>
<p>A maker's name is worth more than a finish. Hand-tuned means a person, and a good tuner will remember the instrument. If the seller cannot say who made it or when it was last tuned, treat the price as if a tuning is needed.</p>

<h2>7. Check The Scale Is What They Say It Is</h2>
<p>People misremember. Have them play the scale from the ding upward and count the notes with them: nine fields plus the ding, or twelve. Then check the spellings against a reference — a "D Kurd" that is actually a D Hijaz is a different instrument, and the person who mislabelled it did not choose it deliberately.</p>

<h2>8. Price It Against A New One</h2>
<p>A Starter Handpan is $859 new, with a case, a stand, a stool, a microphone and the free course. A used handpan at $700 with no case is not a bargain. Used prices only make sense when the instrument is genuinely better than what the same money buys new, or when it is rare.</p>

<h2>The One Thing Worth Paying For</h2>
<p>If the seller is a player who has kept it in a case and can tell you the tuner's name, a used handpan is a good purchase — steel improves with playing, and the instrument is already settled. If the seller is vague, the photos are of the top only, and the price is suspiciously low, keep your money. <a href="blog-first-handpan.html">The guide to a first handpan is here</a>.</p>

<p class="post-end">Next: <a href="blog-practice-ten-minutes.html">Ten Minutes A Day</a>, or see <a href="product.html">the Starter Handpan</a>.</p>
""",
    },
    {
        "slug": "practice-ten-minutes",
        "title": "Ten Minutes A Day: What To Actually Practise",
        "topic": "Playing",
        "read": "5 min",
        "date": "2026-12-05",
        "date_label": "5 December 2026",
        "h1": "Ten Minutes A Day: What To Actually Practise",
        "description": "A simple ten-minute practice routine for a beginner handpan player, in four parts, with nothing to read and no theory first.",
        "lead": "Most people who stop playing do not stop because the handpan is hard. They stop because nobody told them what to do on day four.",
        "body": """
<p class="answer"><b>The short answer.</b> Two minutes of touch, two of a single pattern, four of a song you like, two of free playing. Ten minutes, every day, beats an hour on Sunday.</p>

<h2>Minute 0–2: The Touch</h2>
<p>Play one field over and over with the pad of the finger, listening for the cleanest strike you can get. Not fast, not loud. You are teaching your hand the difference between a strike that rings and a tap that thuds. Then do the same on the ding, softer than you think.</p>
<p>This is the whole technique, and it is the thing players skip. A clean touch on nine notes sounds better than a busy pattern played badly.</p>

<h2>Minute 2–4: One Pattern, Both Hands</h2>
<p>Pick one pattern and play it until it is boring. The first thirty in <a href="learn.html#patterns">the Patterns series</a> are built for this. Alternate hands: right, left, right, left, so the pattern becomes a rhythm rather than a sequence of notes you are remembering.</p>
<p>If a pattern has a jump your hand does not like, practise the jump alone for thirty seconds. That is where the time goes.</p>

<h2>Minute 4–8: A Song You Actually Like</h2>
<p>Not an exercise. A piece of music you would play for someone. Take four bars at a time and stop at the end of each — stopping is part of practice, it tells your hand where the phrase ends. <a href="blog-beginner-songs.html">Five songs that work early are here</a>.</p>

<h2>Minute 8–10: Play, Don't Practise</h2>
<p>Close your eyes and play whatever comes out. No counting, no correcting. This is where the instrument stops being homework and starts being yours, and it is the part adults skip because it does not feel productive. It is the most productive two minutes in the ten.</p>

<h2>Three Habits That Make It Stick</h2>
<p><b>Leave the handpan out.</b> A handpan in a case is a handpan you do not play. On a stand, in the room you sit in, it gets picked up for thirty seconds at a time — and those thirty seconds add up faster than scheduled sessions.</p>
<p><b>Same time, not a longer time.</b> Ten minutes after breakfast beats a promise to practise "properly later".</p>
<p><b>Record yourself once a week.</b> Phone voice memo, thirty seconds. It is the only way to hear that you have improved, because day to day you cannot.</p>

<h2>What Progress Looks Like</h2>
<p>Week one: clean single notes. Week four: two patterns that feel automatic. Week eight: a song all the way through, slowly. That is a good pace, and it is the pace most people who stick with it actually move at. Anyone telling you otherwise is selling something.</p>

<p class="post-end">Next: <a href="blog-nine-or-twelve.html">Nine Notes Or Twelve</a>, or <a href="play.html">try the virtual handpan</a> before you buy.</p>
""",
    },
    {
        "slug": "recording-the-handpan",
        "title": "Recording A Handpan: Mics, Rooms And Effects",
        "topic": "Playing",
        "read": "6 min",
        "date": "2026-12-04",
        "date_label": "4 December 2026",
        "h1": "Recording A Handpan: Mics, Rooms And Effects",
        "description": "How to record a handpan with one microphone, where to put it, what the room does to the sound, and which effects are worth adding.",
        "lead": "A handpan is one of the easier instruments to record badly and one of the harder ones to record well, because almost all of its character is in the tail.",
        "body": """
<p class="answer"><b>The short answer.</b> One small-diaphragm microphone, 30–50 cm above the pan and slightly off-axis, in the driest room you have, recorded at a modest level. Effects come after, not during.</p>

<h2>Where To Put The Microphone</h2>
<p>Directly above the ding, pointing down, is the safe starting point: it hears the fields evenly and the dome without boom. Move it toward the fields you play most if the piece lives on one side. Thirty to fifty centimetres is close enough to keep the room out and far enough that the strike does not overload the capsule.</p>
<p>Aim slightly across the pan rather than straight down — off-axis softens the attack transient, which on a handpan is the least interesting part of the sound.</p>

<h2>The Room Matters More Than The Microphone</h2>
<p>A handpan tail is long, and a long tail in a live room turns into mud. Record in the room with the most soft furnishings and the fewest parallel hard surfaces: a bedroom with a bed and a curtain beats a kitchen every time. If the room rings, hang a duvet behind the microphone rather than buying anything.</p>

<h2>Levels</h2>
<p>Record peaks around −12 dBFS, not −3. You want headroom for the tail and for the fact that the strike is much louder than the sustain. If your interface has a pad, use it. Clipping a handpan does not sound like clipping a guitar — it sounds like a click, and it cannot be repaired.</p>

<h2>One Mic Or Two</h2>
<p>Two microphones — one above, one at the rim, panned wide — gives a sense of the shell and is worth trying once you know the room. But a single well-placed microphone in a quiet room will beat a stereo pair in a bad one.</p>

<h2>Effects: Add Them After, Not During</h2>
<p>Reverb and delay are the two that suit a handpan, and both are easy to overdo because the instrument already has a tail. A short room reverb at 10–15% is usually enough. Delay works at a slow tempo, long enough that the repeats fall between phrases rather than on them.</p>
<p>If you want to hear what an effect will do before you commit, the <a href="play.html#effects">Effects section on the virtual handpan</a> runs the same rack — reverb, delay, chorus, drive and tremolo — over the instrument in your browser, and you can play your own handpan into it through the microphone to test a chain on the real thing.</p>

<h2>The Busking Microphone In The Box</h2>
<p>The piezo microphone that comes with every handpan is a contact pickup, which means it hears the shell rather than the room: perfect for a small amp on a street, less good for a recording. Use it as a second track blended under the main microphone if you want more body and less room.</p>

<h2>The One Habit That Improves Everything</h2>
<p>Record a take, listen back on headphones, and fix one thing. Then record again. Ten takes with one change each will teach you more about your own playing than any amount of reading, because the handpan is honest on tape — every uneven strike shows up.</p>

<p class="post-end">Next: <a href="blog-practice-ten-minutes.html">Ten Minutes A Day</a>, or hear the <a href="videos.html">scales recorded on the real instrument</a>.</p>
""",
    },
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
