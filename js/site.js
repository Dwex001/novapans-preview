/* NovaPans mock — page behaviour. Sound comes only from NovaPans' own videos. */
(function () {
  "use strict";

  /* ---------- the pans and their own videos ---------- */
  var PANS = {
    "d-hijaz":  { label: "D Hijaz",           notes: ["D3","A3","Bb3","C#4","D4","E4","F4","G4","A4"],
                  video: "6DO9wxjF3Sk", title: "D3 Hijaz, nine notes, Premium Handpan" },
    "c-sabye":  { label: "C Sabye",           notes: ["C3","G3","Bb3","C4","D4","Eb4","F4","G4","Bb4"],
                  video: "QAXilEGWlRA", title: "C3 Sabye, nine notes, Premium Handpan" },
    "d-sabye":  { label: "D Sabye",           notes: ["D3","A3","Bb3","C4","D4","Eb4","F4","G4","Bb4"],
                  video: "Qn29xl4oXq0", title: "D3 Sabye, nine notes, Premium Handpan" },
    "g-lake":   { label: "G Lake",            notes: ["G3","D4","E4","F#4","G4","A4","B4","C5","D5"],
                  video: "5JO_WXY4LBg", title: "G3 Lake, nine notes, Premium Handpan" },
    "b-minor":  { label: "B Natural Minor",   notes: ["B2","F#3","G3","A3","B3","C#4","D4","E4","F#4"],
                  video: "Yoro3nHLF5s", title: "B2 Natural Minor, nine notes, Premium Handpan" },
    "fs-pygmy": { label: "F# Pygmy",          notes: ["F#3","C#4","D4","E4","F#4","G#4","A4","B4","C#5"],
                  video: "XoAl4AuFutQ", title: "F#3 Pygmy, nine notes, bronze Premium Handpan" },
    "gs-kurd":  { label: "G# Kurd",           notes: ["G#3","D#4","E4","F#4","G#4","A#4","B4","C#5","D#5"],
                  video: "lsQYsExvP0o", title: "G#3 Kurd, nine notes, mini handpan" },
    /* the two the store also offers that the channel has not filmed alone yet */
    "d-amara":  { label: "D Amara / Celtic",  notes: ["D3","A3","C4","D4","E4","F4","G4","A4","C5"] },
    "d-aegean": { label: "D Aegean / Lydian", notes: ["D3","E3","F#3","G#3","A3","B3","C#4","D4","E4"] }
  };

  window.NP_PANS = PANS;

  function down(name) {
    var m = /^([A-G][#b]?)(-?\d)$/.exec(name);
    return m ? m[1] + (parseInt(m[2], 10) - 1) : name;
  }
  function notesFor(scaleId, count) {
    var base = (PANS[scaleId] || PANS["d-hijaz"]).notes.slice();
    var out = base.slice(0, Math.min(count, base.length));
    var i = 1;
    while (out.length < count) { out.push(down(base[i % base.length])); i++; }
    return out;
  }
  /* the key is its own control: E2 up to F3, same as the virtual handpan */
  var KEYS = ["E2","F2","F#2","G2","G#2","A2","A#2","B2","C3","C#3","D3","D#3","E3","F3"];
  var NOTE_NAMES = ["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"];
  function midiOf(n) {
    var m = /^([A-G][#b]?)(-?\d)$/.exec(n || "");
    if (!m) return 60;
    var pc = m[1].replace("b", "#");
    return 12 * (parseInt(m[2], 10) + 1) + NOTE_NAMES.indexOf(pc);
  }
  function nameOf(m) { return NOTE_NAMES[((m % 12) + 12) % 12] + (Math.floor(m / 12) - 1); }
  function rootOf(scaleId) { return (PANS[scaleId] || PANS["d-hijaz"]).notes[0]; }
  function transposed(scaleId, key) {
    var base = (PANS[scaleId] || PANS["d-hijaz"]).notes;
    var d = midiOf(key) - midiOf(base[0]);
    if (!d) return base.slice();
    return base.map(function (n) { return nameOf(midiOf(n) + d); });
  }

  function thumbFor(id) { return "https://i.ytimg.com/vi/" + id + "/hqdefault.jpg"; }
  function watchFor(id) { return "https://www.youtube.com/watch?v=" + id; }

  /* a poster that turns into the original video on click */
  function videoPoster(poster, scaleId) {
    if (!poster) return;
    var pan = PANS[scaleId];
    if (!pan) return;
    poster.innerHTML =
      '<img src="' + thumbFor(pan.video) + '" alt="">' +
      '<span class="video-play" aria-hidden="true"><svg viewBox="0 0 16 16"><path d="M4 2.5l9 5.5-9 5.5z"/></svg></span>';
    poster.setAttribute("aria-label", "Play the " + pan.label + " video");
    poster.dataset.playing = "";
  }

  function mountVideo(poster, getScale) {
    if (!poster) return;
    poster.addEventListener("click", function () {
      var pan = PANS[getScale()];
      if (!pan || poster.dataset.playing) return;
      poster.innerHTML =
        '<iframe src="https://www.youtube-nocookie.com/embed/' + pan.video + '?autoplay=1&rel=0" ' +
        'title="' + pan.title + '" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" ' +
        'allowfullscreen loading="lazy"></iframe>';
      poster.dataset.playing = "1";
    });
  }

  /* the pan finder is a dropdown now */
  var finderToggle = document.getElementById("finderToggle");
  var finderBody = document.getElementById("finderBody");
  if (finderToggle && finderBody) {
    finderToggle.addEventListener("click", function () {
      var open = finderToggle.getAttribute("aria-expanded") === "true";
      finderToggle.setAttribute("aria-expanded", open ? "false" : "true");
      if (open) finderBody.setAttribute("hidden", "");
      else finderBody.removeAttribute("hidden");
    });
  }

  /* ---------- build stamp ---------- */
  var stamp = document.getElementById("buildStamp");
  if (stamp) {
    var when = new Date(document.lastModified);
    if (!isNaN(when)) {
      stamp.textContent = "Built " + when.toLocaleString("en-GB", {
        timeZone: "Asia/Hong_Kong", day: "numeric", month: "short",
        hour: "2-digit", minute: "2-digit"
      }) + " HKT";
    }
  }

  /* ---------- theme ---------- */
  var themeBtn = document.getElementById("themeToggle");
  if (themeBtn) {
    var current = function () { return document.documentElement.getAttribute("data-theme") === "light" ? "light" : "dark"; };
    var setLabel = function (t) { themeBtn.setAttribute("aria-label", t === "light" ? "Switch to dark mode" : "Switch to light mode"); };
    setLabel(current());
    themeBtn.addEventListener("click", function () {
      var next = current() === "light" ? "dark" : "light";
      document.documentElement.setAttribute("data-theme", next);
      setLabel(next);
      try { localStorage.setItem("np-theme", next); } catch (e) {}
    });
  }

  /* ---------- note map (a handpan layout, drawn; not a sound) ---------- */
  function buildNoteMap(svg, notes) {
    if (!svg) return;
    var NS = "http://www.w3.org/2000/svg";
    while (svg.firstChild) svg.removeChild(svg.firstChild);
    function el(tag, attrs) {
      var e = document.createElementNS(NS, tag);
      for (var k in attrs) e.setAttribute(k, attrs[k]);
      return e;
    }
    /* up to thirteen notes live on the playing side; beyond that the rest are
       on the underside, played with the handpan turned over */
    var top = notes.slice(0, Math.min(notes.length, 13));
    var under = notes.slice(13);
    svg.setAttribute("viewBox", under.length ? "0 0 340 470" : "0 0 340 340");

    /* the true handpan pattern: the ding sits in the middle, the first tone
       hangs straight below it at six o'clock, and the rest climb the shell in
       an adjacent left, right, left, right run — lowest pitch nearest the
       bottom, highest at the top. list[0] is the ding. */
    function ring(cx, cy, R, r, list, startIndex, withDing) {
      var g = el("g", {});
      var tones = withDing ? list.slice(1) : list.slice();
      var pts = [{ x: cx, y: cy }];
      if (withDing && tones.length) pts.push({ x: cx, y: cy + R });   /* six o'clock */
      var rest = withDing ? tones.slice(1) : tones;
      var leftTotal = Math.ceil(rest.length / 2);
      var rightTotal = rest.length - leftTotal;
      var li = 0, ri = 0;
      for (var k = 0; k < rest.length; k++) {
        var a;
        if (k % 2 === 0) { li++; a = 90 + (180 * li) / (leftTotal + 1); }
        else { ri++; a = 90 - (180 * ri) / (rightTotal + 1); }
        var rad = (a * Math.PI) / 180;
        pts.push({ x: cx + R * Math.cos(rad), y: cy + R * Math.sin(rad) });
      }
      for (var i = 0; i < list.length; i++) {
        var p = pts[i] || { x: cx, y: cy };
        var node = el("g", { class: "nm-node" });
        node.appendChild(el("circle", { cx: p.x, cy: p.y, r: r }));
        var t = el("text", { x: p.x, y: p.y + 3.4, "text-anchor": "middle" });
        t.textContent = list[i];
        node.appendChild(t);
        node.dataset.note = list[i];
        g.appendChild(node);
      }
      return g;
    }

    /* -- the playing side -- */
    var c = 170, cy = under.length ? 132 : 170;
    var R = top.length > 12 ? 100 : 104;
    var r = top.length > 12 ? 15 : top.length > 9 ? 18 : 22;
    /* the shell itself: a solid rim so the note fields sit on the pan, not in space */
    var rim = under.length ? 118 : 150;
    svg.appendChild(el("circle", { cx: c, cy: cy, r: rim, class: "nm-rim" }));
    svg.appendChild(el("circle", { cx: c, cy: cy, r: rim - 12, class: "nm-ding" }));
    svg.appendChild(el("circle", { cx: c, cy: cy, r: R, class: "nm-line", "stroke-dasharray": "3 6" }));
    svg.appendChild(ring(c, cy, R, r, top, 0, true));

    /* -- the underside, kept in its own panel so the two sides never mix -- */
    if (under.length) {
      var panelY = 300, panelH = 158, uy = 392, uR = 52, ur = 70;
      svg.appendChild(el("rect", { x: 22, y: panelY, width: 296, height: panelH, rx: 18, class: "nm-under-panel" }));
      var lab = el("text", { x: 38, y: panelY + 22, class: "nm-under-label" });
      lab.textContent = "UNDERSIDE · " + under.length + (under.length === 1 ? " NOTE" : " NOTES");
      svg.appendChild(lab);
      /* a visible seam between the two sides */
      svg.appendChild(el("line", { x1: 60, y1: 286, x2: 280, y2: 286, class: "nm-seam" }));
      var ug = el("g", {});
      ug.appendChild(el("circle", { cx: c, cy: uy, r: ur, class: "nm-rim nm-rim--under" }));
      ug.appendChild(el("circle", { cx: c, cy: uy, r: uR, class: "nm-line", "stroke-dasharray": "3 6" }));
      ug.appendChild(ring(c, uy, uR, 9, under, 0, false));
      svg.appendChild(ug);
    }
  }

  /* ---------- homepage ---------- */
  var heroPoster = document.getElementById("heroPoster");
  if (heroPoster) {
    var heroScale = "d-hijaz";
    var heroTitle = document.getElementById("heroVideoTitle");
    var heroLink = document.getElementById("heroVideoLink");
    var chips = document.querySelectorAll(".chip[data-scale]");

    function paintHero() {
      var pan = PANS[heroScale];
      if (heroTitle) heroTitle.textContent = pan.title;
      if (heroLink) heroLink.href = watchFor(pan.video);
      videoPoster(heroPoster, heroScale);
    }

    chips.forEach(function (c) {
      c.addEventListener("click", function () {
        heroScale = c.dataset.scale;
        chips.forEach(function (o) { o.setAttribute("aria-pressed", o === c ? "true" : "false"); });
        paintHero();
      });
    });
    mountVideo(heroPoster, function () { return heroScale; });
    paintHero();
  }

  /* ---------- finder ---------- */
  var finder = document.getElementById("finder");
  if (finder) {
    var step = 0, score = 0;
    var qs = finder.querySelectorAll(".q");
    var count = document.getElementById("qCount");
    var bar = document.getElementById("qBar");
    var result = document.getElementById("finderResult");

    var finderPan = document.getElementById("finderPan");
    var finderPanImg = document.getElementById("finderPanImg");
    var defaultPan = finderPanImg ? finderPanImg.getAttribute("src") : "";

    var outcomes = {
      g4n: {
        img: "assets/shop/starter/cut/silver-golden-dimples.webp",
        link: "product.html",
        label: "See the Starter Handpan",
        title: "Start With The Starter Handpan, Nine Notes",
        body: "It is the handpan the free lessons are written for, and the one most people keep even after they upgrade. From $859.",
        cta: "See The 9-Note Handpan", href: "product.html",
        why: "Nine notes is enough for a first year of playing, and it is the same scale every lesson uses."
      },
      g4t: {
        img: "assets/shop/starter/cut/silver-golden-dimples.webp",
        link: "product.html",
        label: "See the twelve-note Starter Handpan",
        title: "The Starter Handpan With Twelve Notes",
        body: "Three extra notes an octave down, so you can hold a bass note under a melody. From $949.",
        cta: "See The 12-Note Handpan", href: "product.html",
        why: "The extra octave is the upgrade people notice most, and it costs $90 more."
      },
      g7: {
        img: "assets/shop/premium/cut/silver-polished.webp",
        link: "product.html?model=g7&colour=Silver%20(polished)",
        label: "See the silver Premium Handpan",
        title: "The Premium Handpan",
        body: "Deeper, more overtones, tuned for longer sustain — the handpan people record with. From $1,419, up to 21 notes.",
        cta: "See the Premium Handpan", href: "product.html?model=g7",
        why: "At this budget you are paying for tuning work, not size."
      }
    };

    function show(i) {
      qs.forEach(function (q, k) { q.classList.toggle("active", k === i); });
      count.textContent = "Question " + (i + 1) + " of 3";
      bar.style.width = ((i + 1) / 3) * 100 + "%";
    }

    function finish() {
      qs.forEach(function (q) { q.classList.remove("active"); });
      var key = score <= 2 ? "g4n" : score <= 5 ? "g4t" : "g7";
      var o = outcomes[key];
      document.getElementById("resTitle").textContent = o.title;
      document.getElementById("resBody").textContent = o.body;
      document.getElementById("resWhy").textContent = o.why;
      var cta = document.getElementById("resCta");
      cta.textContent = o.cta;
      cta.href = o.href;
      count.textContent = "Your Handpan";
      bar.style.width = "100%";
      result.classList.add("show");
      if (finderPanImg && o.img) {
        finderPanImg.src = o.img;
        finderPanImg.alt = o.label.replace("See ", "").toLowerCase();
        finderPan.href = o.link;
        finderPan.setAttribute("aria-label", o.label);
      }
    }

    finder.querySelectorAll(".opt").forEach(function (b) {
      b.addEventListener("click", function () {
        score += parseInt(b.dataset.v, 10);
        step++;
        if (step >= 3) finish(); else show(step);
      });
    });

    document.getElementById("resetFinder").addEventListener("click", function () {
      step = 0; score = 0;
      result.classList.remove("show");
      if (finderPanImg && defaultPan) {
        finderPanImg.src = defaultPan;
        finderPanImg.alt = "";
        finderPan.href = "product.html?model=g7&colour=Silver%20(polished)";
        finderPan.setAttribute("aria-label", "See the silver Premium Handpan");
      }
      show(0);
    });
  }

  /* ---------- product page (driven by js/shop-data.js) ---------- */
  var pdp = document.getElementById("pdpPan");
  if (pdp && window.SHOP_DATA) {

    var SD = window.SHOP_DATA.models;
    var META = {
      starter: {
        crumb: "Starter Handpan", title: "Starter Handpan",
        price: "$859", priceNote: "9 or 12 notes, free worldwide shipping",
        intro: "The handpan most people start on. Bright, forgiving, and the one the free lessons are written for."
      },
      premium: {
        crumb: "Premium Handpan", title: "Premium Handpan",
        price: "$1,419", priceNote: "9 to 25 notes, free worldwide shipping",
        intro: "The premium tuning. More overtones, longer sustain, a deeper voice — the handpan people record with."
      }
    };

    function pretty(s) {
      return s.toLowerCase().replace(/(^|[\s+(])([a-z])/g, function (m, a, b) { return a + b.toUpperCase(); });
    }

    var params = new URLSearchParams(location.search);
    var state = {
      model: (params.get("model") === "premium" || params.get("model") === "g7") ? "premium" : "starter",
      scale: params.get("scale") && PANS[params.get("scale")] ? params.get("scale") : "d-hijaz",
      notes: parseInt(params.get("notes"), 10) || 9,
      key: params.get("key") || "",
      size: params.get("size") === "mini" ? "mini" : "standard",
      tune: parseInt(params.get("tune"), 10) || 440,
      colour: params.get("colour") || "",
      media: 0
    };

    var svg = document.getElementById("noteMap");
    var notesToggle = document.getElementById("notesToggle");
    var poster = document.getElementById("videoPoster");
    var strip = document.getElementById("mediaStrip");
    var swatches = document.getElementById("colourSwatches");
    var mainImg = document.getElementById("pdpImg");

    function model() { return SD[state.model]; }

    function sizeEntry() {
      var m = SD[state.model];
      if (!m.sizes) return null;
      return m.sizes[state.size] || m.sizes.standard;
    }
    function notesList() {
      var e = sizeEntry();
      return e ? e.notes : SD[state.model].notes;
    }
    function dimText() {
      var e = sizeEntry();
      return e ? e.dim : "24 × 57 cm";
    }

    function colourEntry(name) {
      var list = model().colours;
      if (!name) return list[0];
      var lower = name.toLowerCase();
      for (var i = 0; i < list.length; i++) {
        if (pretty(list[i].colour).toLowerCase() === lower || list[i].colour.toLowerCase() === lower) return list[i];
      }
      return list[0];
    }

    /* ---- sound: a struck tone per note ---- */
    var AC = null, SEMI = { C: 0, "C#": 1, Db: 1, D: 2, "D#": 3, Eb: 3, E: 4, F: 5, "F#": 6, Gb: 6, G: 7, "G#": 8, Ab: 8, A: 9, "A#": 10, Bb: 10, B: 11 };

    /* real NovaPans notes, the same recordings the virtual handpan plays */
    var NOTES = [], notesAsked = false;
    (function () {
      var d = window.NP_NOTES;
      if (!d || !window.fetch) return;
      Object.keys(d).forEach(function (k) {
        var n = d[k];
        n.midi = parseInt(k, 10);
        n.buf = null;
        NOTES.push(n);
      });
      NOTES.sort(function (a, b) { return a.midi - b.midi; });
      NOTES.forEach(function (n) {
        n.ready = fetch(n.file).then(function (r) { return r.arrayBuffer(); }).catch(function () {});
      });
    })();

    function loadNotes() {
      if (notesAsked || !NOTES.length || !AC) return;
      notesAsked = true;
      NOTES.forEach(function (n) {
        if (!n.ready) return;
        n.ready.then(function (buf) {
          if (!buf) return;
          var done = function (b) { if (b) n.buf = b; };
          try {
            var m = AC.decodeAudioData(buf.slice(0), done, function () {});
            if (m && m.then) m.then(done, function () {});
          } catch (e) {}
        });
      });
    }

    function sampleFor(midi) {
      var best = null, bd = 1e9;
      for (var i = 0; i < NOTES.length; i++) {
        var d = Math.abs(NOTES[i].midi - midi);
        if (d < bd) { bd = d; best = NOTES[i]; }
      }
      return best;
    }

    function ctx() {
      if (!AC) {
        var ACtor = window.AudioContext || window.webkitAudioContext;
        if (!ACtor) return null;
        AC = new ACtor();
      }
      if (AC.state === "suspended") AC.resume();
      loadNotes();
      return AC;
    }

    function freqOf(name) {
      var m = /^([A-G][#b]?)(-?\d)$/.exec(name);
      if (!m) return 440;
      var midi = 12 * (parseInt(m[2], 10) + 1) + SEMI[m[1]];
      return state.tune * Math.pow(2, (midi - 69) / 12);
    }

    function playNote(name, delay) {
      var ac = ctx();
      if (!ac) return;
      var t0 = ac.currentTime + (delay || 0);
      var f = freqOf(name);
      var s = sampleFor(69 + 12 * Math.log2(f / 440));
      if (s && s.buf) {
        var src = ac.createBufferSource();
        src.buffer = s.buf;
        src.playbackRate.value = f / s.hz;
        var sg = ac.createGain();
        sg.gain.value = 0.9;
        src.connect(sg);
        sg.connect(ac.destination);
        src.start(t0);
        src.stop(t0 + s.buf.duration / src.playbackRate.value + 0.05);
        return;
      }
      var out = ac.createGain();
      out.connect(ac.destination);
      out.gain.setValueAtTime(0.0001, t0);
      out.gain.exponentialRampToValueAtTime(0.26, t0 + 0.012);
      out.gain.exponentialRampToValueAtTime(0.0008, t0 + 3.2);
      [1, 2.005, 3.01, 4.04].forEach(function (mult, i) {
        var o = ac.createOscillator();
        var g = ac.createGain();
        o.type = "sine";
        o.frequency.setValueAtTime(f * mult, t0);
        g.gain.setValueAtTime(i === 0 ? 1 : 0.3 / (i * i), t0);
        g.gain.exponentialRampToValueAtTime(0.0008, t0 + (i === 0 ? 3.2 : 1.1));
        o.connect(g);
        g.connect(out);
        o.start(t0);
        o.stop(t0 + 3.3);
      });
      var strike = ac.createBufferSource();
      var buf = ac.createBuffer(1, Math.floor(ac.sampleRate * 0.04), ac.sampleRate);
      var data = buf.getChannelData(0);
      for (var i2 = 0; i2 < data.length; i2++) {
        data[i2] = (Math.random() * 2 - 1) * Math.pow(1 - i2 / data.length, 3);
      }
      strike.buffer = buf;
      var bp = ac.createBiquadFilter();
      bp.type = "bandpass";
      bp.frequency.value = f * 2;
      bp.Q.value = 1.2;
      var sg = ac.createGain();
      sg.gain.value = 0.12;
      strike.connect(bp); bp.connect(sg); sg.connect(out);
      strike.start(t0);
    }

    /* ---- render ---- */
    function paintMedia() {
      strip.innerHTML = "";
      model().gallery.forEach(function (item, i) {
        var b = document.createElement("button");
        b.type = "button";
        b.className = "media-thumb" + (i === state.media ? " on" : "");
        if (item.video) {
          b.innerHTML = '<img src="' + item.poster + '" alt=""><span class="mt-play" aria-hidden="true"><svg viewBox="0 0 16 16"><path d="M4 2.5l9 5.5-9 5.5z"/></svg></span>';
          b.setAttribute("aria-label", "Play a video of this handpan");
          b.addEventListener("click", function () { state.media = i; paintMedia(); showFilm(item); });
        } else {
          b.innerHTML = '<img src="' + item.thumb + '" alt="">';
          b.setAttribute("aria-label", "Show this finish");
          b.addEventListener("click", function () {
            state.media = i;
            for (var k = 0; k < model().colours.length; k++) {
              if (model().colours[k].img === item.img) { state.colour = pretty(model().colours[k].colour); break; }
            }
            paintMedia(); paintColours(false); showImage(item.img);
          });
        }
        strip.appendChild(b);
      });
    }

    function showImage(src, alt) {
      pdp.innerHTML = '<img id="pdpImg" src="' + src + '" alt="' + (alt || "A NovaPans handpan seen from above") + '" width="1200" height="1200">';
      mainImg = document.getElementById("pdpImg");
      pdp.querySelector("video") && pdp.querySelector("video").pause();
    }

    function showFilm(item) {
      pdp.innerHTML = '<video controls autoplay playsinline poster="' + item.poster + '" src="' + item.video + '"></video>';
    }

    function paintColours(updateImage) {
      var list = model().colours;
      var active = colourEntry(state.colour);
      state.colour = pretty(active.colour);
      document.getElementById("colourName").textContent = state.colour;
      var galColour = document.getElementById("galColour");
      if (galColour) galColour.textContent = state.colour;
      if (updateImage !== false) showImage(active.img, "A " + state.colour.toLowerCase() + " handpan seen from above");
      if (!swatches.children.length || swatches.dataset.model !== state.model) {
        swatches.innerHTML = "";
        swatches.dataset.model = state.model;
        list.forEach(function (c) {
          var b = document.createElement("button");
          b.type = "button";
          b.className = "sw";
          b.dataset.name = pretty(c.colour);
          b.innerHTML = '<img src="' + c.thumb + '" alt="">';
          b.setAttribute("aria-label", pretty(c.colour));
          b.setAttribute("title", pretty(c.colour));
          b.addEventListener("click", function () {
            state.colour = b.dataset.name;
            paintColours(true);
            paintSwatchState();
            var idx = model().gallery.findIndex(function (g) { return g.img === colourEntry(state.colour).img; });
            if (idx > -1) { state.media = idx; paintMedia(); }
          });
          swatches.appendChild(b);
        });
      }
      paintSwatchState();
    }

    function paintSwatchState() {
      Array.prototype.forEach.call(swatches.children, function (b) {
        b.setAttribute("aria-pressed", b.dataset.name === state.colour ? "true" : "false");
      });
    }

    var SCALE_SHAPES = [
      ["d-hijaz", "Hijaz"], ["d-sabye", "Sabye"], ["g-lake", "Lake"],
      ["b-minor", "Natural Minor"], ["fs-pygmy", "Pygmy"], ["gs-kurd", "Kurd"],
      ["d-amara", "Amara / Celtic"], ["d-aegean", "Aegean / Lydian"]
    ];

    function scaleLabel() {
      var hit = SCALE_SHAPES.filter(function (p) { return p[0] === state.scale; })[0];
      return hit ? hit[1] : PANS[state.scale].label;
    }

    function paintScales() {
      var bar = document.getElementById("scaleChips");
      if (!bar) return;
      bar.innerHTML = "";
      SCALE_SHAPES.forEach(function (pair) {
        var id = pair[0];
        var b = document.createElement("button");
        b.type = "button";
        b.className = "chip";
        b.dataset.scale = id;
        b.textContent = pair[1];
        b.setAttribute("aria-label", pair[1] + " scale");
        b.setAttribute("aria-pressed", id === state.scale ? "true" : "false");
        b.addEventListener("click", function () {
          state.scale = id;
          if (!state.key) state.key = rootOf(id);
          paintScales();
          paintKeys();
          paintPan();
          paintVideo();
          updateMeta();
        });
        bar.appendChild(b);
      });
      var nm = document.getElementById("scaleName");
      if (nm) nm.textContent = scaleLabel();
    }

    function paintSize() {
      var field = document.getElementById("sizeField");
      var bar = document.getElementById("sizeToggle");
      var entry = sizeEntry();
      if (!field || !bar) return;
      if (!entry) { field.hidden = true; bar.innerHTML = ""; return; }
      field.hidden = false;
      bar.innerHTML = "";
      ["standard", "mini"].forEach(function (id) {
        var b = document.createElement("button");
        b.type = "button";
        b.dataset.size = id;
        b.textContent = SD[state.model].sizes[id].label;
        b.setAttribute("aria-pressed", id === state.size ? "true" : "false");
        b.addEventListener("click", function () {
          state.size = id;
          if (notesList().indexOf(state.notes) === -1) state.notes = notesList()[0];
          paintSize();
          paintNotes();
          paintPan();
          paintVideo();
          updateMeta();
        });
        bar.appendChild(b);
      });
      var nm = document.getElementById("sizeName");
      if (nm) nm.textContent = entry.label;
      var dm = document.getElementById("sizeDims");
      if (dm) dm.textContent = entry.dim + " · " + entry.inch;
      var sd = document.getElementById("specDim");
      if (sd) sd.textContent = entry.dim;
      var gh = document.getElementById("galHint");
      if (gh) gh.textContent = entry.dim;
    }

    function paintKeys() {
      var bar = document.getElementById("keyChips");
      if (!bar) return;
      bar.innerHTML = "";
      KEYS.forEach(function (k) {
        var b = document.createElement("button");
        b.type = "button";
        b.className = "chip chip-key";
        b.dataset.key = k;
        b.textContent = k;
        b.setAttribute("aria-pressed", k === state.key ? "true" : "false");
        b.addEventListener("click", function () {
          state.key = k;
          paintKeys();
          paintPan();
          updateMeta();
        });
        bar.appendChild(b);
      });
      var nm = document.getElementById("keyName");
      if (nm) nm.textContent = state.key;
    }

    function paintNotes() {
      notesToggle.innerHTML = "";
      notesList().forEach(function (n) {
        var b = document.createElement("button");
        b.type = "button";
        b.textContent = n;
        b.setAttribute("aria-pressed", n === state.notes ? "true" : "false");
        b.addEventListener("click", function () {
          state.notes = n;
          paintNotes();
          paintPan();
          updateMeta();
        });
        notesToggle.appendChild(b);
      });
    }

    function pNotes() {
      var base = transposed(state.scale, state.key || rootOf(state.scale));
      var out = base.slice(0, Math.min(state.notes, base.length));
      var used = {};
      out.forEach(function (n) { used[midiOf(n)] = 1; });
      /* the extra notes are octaves of the same scale, lowest first, so a
         fifteen or eighteen note pan really does fill up */
      for (var oct = 1; oct <= 5 && out.length < state.notes; oct++) {
        for (var i = 0; i < base.length && out.length < state.notes; i++) {
          var cand = nameOf(midiOf(base[i]) - 12 * oct);
          if (!used[midiOf(cand)]) { out.push(cand); used[midiOf(cand)] = 1; }
        }
      }
      return out;
    }

    function paintPan() {
      buildNoteMap(svg, pNotes());
      Array.prototype.forEach.call(svg.querySelectorAll(".nm-node"), function (g, i) {
        g.addEventListener("click", function () {
          playNote(pNotes()[i]);
          g.classList.add("lit");
          setTimeout(function () { g.classList.remove("lit"); }, 420);
        });
      });
      document.getElementById("nmLabel").textContent = scaleLabel() + " · " + state.key + " · " + state.notes + " notes";
      var cap = document.getElementById("noteMapCaption");
      if (cap) {
        if (state.notes > 13) {
          cap.textContent = "Thirteen notes on the playing side, and " + Math.max(0, pNotes().length - 13) +
            " more on the underside — turn the handpan over to play those. Tap any note to hear it.";
        } else {
          cap.textContent = (state.notes > 1 ? state.notes + " notes" : "One note") + ", the centre note first. Tap one to hear it.";
        }
      }
      var body = document.getElementById("notesBody");
      if (body) {
        var ns = pNotes();
        var txt = ns.slice(0, 13).join(", ") + " — the centre note first.";
        txt += ns.length > 13 ? " Underside: " + ns.slice(13).join(", ") + "." : "";
        body.textContent = txt;
      }
    }

    function paintVideo() {
      var pan = PANS[state.scale];
      if (!pan || !poster) return;
      var fig = poster.closest("figure") || poster.parentElement;
      if (!pan.video) { if (fig) fig.hidden = true; return; }
      if (fig) fig.hidden = false;
      var title = document.getElementById("videoTitle");
      var link = document.getElementById("videoLink");
      if (title) title.textContent = pan.label + ", " + state.notes + " notes";
      if (link) link.href = watchFor(pan.video);
      if (link) link.textContent = "Watch On YouTube";
      videoPoster(poster, state.scale);
    }

    var LIST_PRICE = {
      starter: { "9": 899, "12": 999 },
      premium: { "9": 1699, "13": 1899, "15": 1999, "17": 2199, "18": 2299, "21": 2499, "25": 2799 },
      mini: { "9": 1599, "13": 1899, "16": 2299 }
    };
    function listFor() {
      var sz = sizeEntry();
      var ladder = (state.model === "premium" && state.size === "mini") ? LIST_PRICE.mini : LIST_PRICE[state.model];
      return ladder && ladder[String(state.notes)];
    }
    function wasFor(now) {
      var was = listFor();
      return was && was > now ? was : null;
    }
    function money(n) { return "$" + Math.round(n).toLocaleString("en-US"); }

    function priceFor() {
      var mdl = SD[state.model];
      var sz = sizeEntry();
      var entry = colourEntry(state.colour) || {};
      var ladder = sz ? sz.prices : (entry.prices || mdl.prices || {});
      var v = ladder[String(state.notes)];
      if (!v) v = ladder[String((sz ? sz.notes : mdl.notes)[0])] || 0;
      return "$" + Math.round(v).toLocaleString("en-US");
    }

    function updateMeta() {
      var m = META[state.model];
      var price = priceFor();
      document.getElementById("stickyPrice").textContent = price;
      document.getElementById("btnPrice").textContent = price;
      var ladderNow = (sizeEntry() ? (sizeEntry().prices || {}) : ((colourEntry(state.colour) || {}).prices || SD[state.model].prices || {}));
      var now = ladderNow[String(state.notes)] || 0;
      var was = wasFor(now);
      document.getElementById("pdpPrice").innerHTML = price +
        (was ? ' <s class="was">' + money(was) + '</s><b class="save">Save ' + money(was - now) + '</b>' : '') +
        " <small>" + state.notes + " notes, free worldwide shipping</small>";
      var steel = document.getElementById("specSteel");
      if (steel) steel.textContent = state.model === "premium" ? "Stainless Steel" : "Nitrided Steel";
      document.getElementById("stickyMeta").textContent =
        m.crumb + " · " + PANS[state.scale].label + " · " + state.key + " · " + state.notes + " notes · " + state.tune + " Hz";
    }

    function paintModel() {
      var m = META[state.model];
      document.title = m.title + " — NovaPans Handpans";
      document.getElementById("pdpTitle").textContent = m.title;
      document.getElementById("pdpIntro").textContent = m.intro;
      document.getElementById("crumbModel").textContent = m.crumb;
      Array.prototype.forEach.call(document.querySelectorAll(".chip[data-model]"), function (c) {
        c.setAttribute("aria-pressed", c.dataset.model === state.model ? "true" : "false");
      });
      swatches.dataset.model = "";
      if (notesList().indexOf(state.notes) === -1) state.notes = notesList()[0];
      if (!state.colour) state.colour = pretty(model().colours[0].colour);
      if (!state.key) state.key = rootOf(state.scale);
      document.getElementById("scaleName").textContent = scaleLabel();
      paintColours(true);
      paintMedia();
      paintScales();
      paintKeys();
      paintSize();
      paintNotes();
      paintPan();
      paintVideo();
      updateMeta();
    }

    Array.prototype.forEach.call(document.querySelectorAll(".chip[data-model]"), function (c) {
      c.addEventListener("click", function () {
        state.model = c.dataset.model;
        state.colour = "";
        state.notes = 9;
        paintModel();
      });
    });

    Array.prototype.forEach.call(document.querySelectorAll("#tuneToggle button"), function (b) {
      b.addEventListener("click", function () {
        state.tune = parseInt(b.dataset.tune, 10);
        Array.prototype.forEach.call(document.querySelectorAll("#tuneToggle button"), function (o) {
          o.setAttribute("aria-pressed", o === b ? "true" : "false");
        });
        updateMeta();
      });
    });

    var playBtn = document.getElementById("playScale");
    if (playBtn) {
      playBtn.addEventListener("click", function () {
        var up = pNotes();
        var down = up.slice(0, -1).reverse();          /* up, then back down the same notes */
        var seq = up.concat(down);
        var nodes = svg.querySelectorAll(".nm-node");
        var gap = 380, hold = 520;                      /* a moment on the top note before coming down */
        var t = 0;
        var label = playBtn.textContent;
        playBtn.textContent = "Playing Up, Then Down";
        playBtn.disabled = true;
        setTimeout(function () { playBtn.textContent = label; playBtn.disabled = false; },
          seq.length * gap + hold + 400);
        seq.forEach(function (n, i) {
          var idx = i < up.length ? i : (up.length - 1) - (i - up.length) - 1;
          setTimeout(function () {
            playNote(n, 0);
            var el = nodes[idx];
            if (el) {
              el.classList.add("lit");
              setTimeout(function () { el.classList.remove("lit"); }, 460);
            }
          }, t);
          t += (i === up.length - 1 ? hold : gap);
        });
      });
    }

    function added() {
      var label = document.getElementById("cartLabel");
      if (!label) return;
      label.textContent = "Added — This Is A Mock";
      setTimeout(function () { label.textContent = "Add To Cart"; }, 2200);
    }
    document.getElementById("addToCart").addEventListener("click", added);
    document.getElementById("stickyAdd").addEventListener("click", added);

    document.querySelectorAll(".addon button").forEach(function (b) {
      b.addEventListener("click", function () {
        if (b.dataset.added) return;
        b.dataset.added = "1";
        b.classList.add("done");
        b.textContent = "Added";
        setTimeout(function () { b.dataset.added = ""; b.classList.remove("done"); b.textContent = "Add"; }, 2400);
      });
    });

    mountVideo(poster, function () { return state.scale; });
    paintModel();
  }

/* ---------- video galleries (videos page + learn page) ---------- */
  function playDirect(poster, id) {
    if (!poster || poster.dataset.playing) return;
    poster.innerHTML =
      '<iframe src="https://www.youtube-nocookie.com/embed/' + id + '?autoplay=1&rel=0" ' +
      'title="A NovaPans handpan video" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" ' +
      'allowfullscreen loading="lazy"></iframe>';
    poster.dataset.playing = "1";
  }
  document.querySelectorAll(".video-poster[data-video]").forEach(function (p) {
    p.addEventListener("click", function () { playDirect(p, p.dataset.video); });
  });
  var learnPoster = document.getElementById("learnPoster");
  if (learnPoster) {
    learnPoster.addEventListener("click", function () { playDirect(learnPoster, "btuzkq9ziwI"); });
  }


/* ---------- header menu ---------- */
  var menuBtn = document.getElementById("menuBtn");
  var mobileMenu = document.getElementById("mobileMenu");
  if (menuBtn && mobileMenu) {
    var label = menuBtn.querySelector(".menu-label");
    menuBtn.addEventListener("click", function () {
      var open = mobileMenu.hidden;
      mobileMenu.hidden = !open;
      menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
      if (label) label.textContent = open ? "Close" : "Menu";
      menuBtn.setAttribute("aria-label", open ? "Close menu" : "Menu");
    });
  }

  /* ---------- shop grid + accessories ---------- */
  function prettyName(s) {
    return s.toLowerCase().replace(/(^|[\s+(])([a-z])/g, function (m, a, b) { return a + b.toUpperCase(); });
  }

  function colourGrid(el, modelKey, modelParam) {
    if (!el) return;
    var data = window.SHOP_DATA.models[modelKey];
    var tiles = [];
    data.colours.forEach(function (c) {
      var a = document.createElement("button");
      a.type = "button";
      a.className = "colour-tile";
      a.dataset.colour = prettyName(c.colour);
      a.setAttribute("aria-label", prettyName(c.colour));
      a.innerHTML =
        '<img src="' + c.img + '" alt="' + prettyName(c.colour) + '" loading="lazy">' +
        "<span>" + prettyName(c.colour) + "</span>";
      el.appendChild(a);
      tiles.push(a);
    });

    /* the big view above the grid: click a finish, or walk them with the arrows */
    var cat = el.closest(".shop-cat");
    var viewer = cat ? cat.querySelector(".shop-viewer") : null;
    if (!viewer) {
      el.addEventListener("click", function (e) {
        var t = e.target.closest(".colour-tile");
        if (t) location.href = "product.html?model=" + modelParam + "&colour=" + encodeURIComponent(t.dataset.colour);
      });
      return;
    }

    var big = viewer.querySelector(".shop-big");
    var name = viewer.querySelector(".shop-name");
    var count = viewer.querySelector(".shop-count");
    var at = 0;

    function paintViewer(i) {
      at = (i + data.colours.length) % data.colours.length;
      var c = data.colours[at];
      big.src = c.img;
      big.alt = prettyName(c.colour) + " handpan";
      name.textContent = prettyName(c.colour);
      count.textContent = (at + 1) + " / " + data.colours.length;
      tiles.forEach(function (t, k) { t.classList.toggle("is-current", k === at); });
    }

    el.addEventListener("click", function (e) {
      var t = e.target.closest(".colour-tile");
      if (!t) return;
      paintViewer(tiles.indexOf(t));
      viewer.scrollIntoView({ behavior: "smooth", block: "center" });
    });

    var prevBtn = viewer.querySelector(".prev");
    var nextBtn = viewer.querySelector(".next");
    if (prevBtn) prevBtn.addEventListener("click", function () { paintViewer(at - 1); });
    if (nextBtn) nextBtn.addEventListener("click", function () { paintViewer(at + 1); });

    /* arrow keys walk the finishes while the viewer has focus */
    viewer.tabIndex = 0;
    viewer.addEventListener("keydown", function (e) {
      if (e.key === "ArrowLeft") { e.preventDefault(); paintViewer(at - 1); }
      if (e.key === "ArrowRight") { e.preventDefault(); paintViewer(at + 1); }
    });

    paintViewer(0);
  }
  if (window.SHOP_DATA) {
    colourGrid(document.getElementById("starterGrid"), "starter", "starter");
    colourGrid(document.getElementById("premiumGrid"), "premium", "premium");

    var accGrid = document.getElementById("accGrid");
    if (accGrid) {
      window.SHOP_DATA.accessories.forEach(function (a) {
        var card = document.createElement("article");
        card.className = "acc-card";
        if (/sheet music/i.test(a.title)) card.id = "sheet-music";
        card.innerHTML =
          '<img src="' + a.img + '" alt="' + a.title + '" loading="lazy">' +
          '<div class="acc-body"><h3>' + a.title + "</h3>" +
          '<p class="acc-price">' + a.price + "</p>" +
          '<button class="btn ghost small" type="button">Add To Cart</button></div>';
        accGrid.appendChild(card);
      });
      accGrid.addEventListener("click", function (e) {
        var b = e.target.closest("button");
        if (!b) return;
        b.textContent = "Added — This Is A Mock";
        setTimeout(function () { b.textContent = "Add To Cart"; }, 2000);
      });
    }
  }

  /* ---------- reviews ---------- */
  if (window.REVIEWS_DATA) {
    var R = window.REVIEWS_DATA;
    var avg = document.getElementById("revAvg");
    if (avg) {
      avg.textContent = Number(R.avg).toFixed(2);
      document.getElementById("revCount").textContent = R.count + " reviews";
      var hist = document.getElementById("revHist");
      R.hist.slice().reverse().forEach(function (row) {
        var line = document.createElement("div");
        line.className = "hist-row";
        line.innerHTML =
          '<span class="hist-star">' + row.rating + " ★</span>" +
          '<span class="hist-bar"><i style="width:' + row.percentage + '%"></i></span>' +
          '<span class="hist-num">' + row.frequency + "</span>";
        hist.appendChild(line);
      });

      var list = document.getElementById("revList");
      R.reviews.forEach(function (rv) {
        var card = document.createElement("article");
        card.className = "rev-card";
        var stars = "";
        for (var i = 0; i < 5; i++) stars += i < rv.rating ? "★" : "☆";
        var when = new Date(rv.date).toLocaleDateString("en-GB", { day: "numeric", month: "short", year: "numeric" });
        card.innerHTML =
          '<div class="rev-head"><b>' + rv.name + "</b>" +
          (rv.verified ? '<span class="rev-verified">Verified Buyer</span>' : "") +
          "<time>" + when + "</time></div>" +
          '<span class="stars" aria-label="' + rv.rating + ' out of 5">' + stars + "</span>" +
          (rv.title ? "<h3>" + rv.title + "</h3>" : "") +
          "<p>" + rv.body + "</p>" +
          (rv.product
            ? '<div class="rev-buy">' +
              (rv.img ? '<img src="' + rv.img + '" alt="" width="240" height="240" loading="lazy">' : "") +
              "<span><b>" + rv.product + "</b>" +
              (rv.variant ? "<i>" + rv.variant + "</i>" : "") + "</span></div>"
            : "");
        list.appendChild(card);
      });
    }
  }

  /* ---------- orders: lookup + live stage flow ---------- */
  var ORDERS = {
    "NP-1842": {
      placed: "2026-11-26T09:12:00Z",
      stage: 1,
      updated: "2026-12-05T23:40:00Z",
      lines: [
        ["Handpan", "Premium Handpan"],
        ["Finish", "Gold (polished)"],
        ["Scale", "D Hijaz"],
        ["Notes", "9 of 9"],
        ["Tuning", "440 Hz"],
        ["Shipping", "Free worldwide"]
      ],
      scans: [
        ["In the workshop — tuning began", "2026-12-05T23:40:00Z"],
        ["Payment confirmed", "2026-11-26T09:14:00Z"],
        ["Order placed", "2026-11-26T09:12:00Z"]
      ],
      dates: [null, "2026-12-05T23:40:00Z", null, null, null, null]
    },
    "NP-1790": {
      placed: "2026-11-12T04:05:00Z",
      stage: 4,
      updated: "2026-12-04T08:20:00Z",
      lines: [
        ["Handpan", "Starter Handpan"],
        ["Finish", "Blue + golden dimples"],
        ["Scale", "C Sabye"],
        ["Notes", "12"],
        ["Tuning", "432 Hz"],
        ["Tracking", "DHL 9384 2100 4471 20"]
      ],
      scans: [
        ["With the courier — customs cleared", "2026-12-04T08:20:00Z"],
        ["Packed and shipped", "2026-12-01T06:10:00Z"],
        ["Quality check passed", "2026-11-29T02:15:00Z"],
        ["In the workshop — tuning began", "2026-11-14T01:30:00Z"],
        ["Order placed", "2026-11-12T04:05:00Z"]
      ],
      dates: ["2026-11-12T04:05:00Z", "2026-11-14T01:30:00Z", "2026-11-29T02:15:00Z", "2026-12-01T06:10:00Z", "2026-12-04T08:20:00Z", null]
    },
    "NP-1771": {
      placed: "2026-10-28T11:40:00Z",
      stage: 5,
      updated: "2026-11-19T05:55:00Z",
      lines: [
        ["Handpan", "Premium Handpan"],
        ["Finish", "Silver (polished)"],
        ["Scale", "G Lake"],
        ["Notes", "9"],
        ["Tuning", "440 Hz"],
        ["Delivered", "19 November 2026"]
      ],
      scans: [
        ["Delivered — signed for", "2026-11-19T05:55:00Z"],
        ["Out for delivery", "2026-11-19T00:40:00Z"],
        ["With the courier", "2026-11-16T03:20:00Z"],
        ["Packed and shipped", "2026-11-14T07:05:00Z"],
        ["Quality check passed", "2026-11-12T01:10:00Z"],
        ["Order placed", "2026-10-28T11:40:00Z"]
      ],
      dates: ["2026-10-28T11:40:00Z", "2026-11-02T02:00:00Z", "2026-11-12T01:10:00Z", "2026-11-14T07:05:00Z", "2026-11-16T03:20:00Z", "2026-11-19T05:55:00Z"]
    }
  };

  function dayFmt(iso) {
    return new Date(iso).toLocaleDateString("en-GB", { day: "numeric", month: "short", year: "numeric", timeZone: "Asia/Hong_Kong" });
  }
  function clockFmt(iso) {
    return new Date(iso).toLocaleString("en-GB", { day: "numeric", month: "short", hour: "2-digit", minute: "2-digit", timeZone: "Asia/Hong_Kong" }) + " HKT";
  }
  function agoFmt(iso) {
    var mins = Math.max(0, Math.round((Date.now() - new Date(iso).getTime()) / 60000));
    if (mins < 1) return "just now";
    if (mins < 60) return mins + (mins === 1 ? " minute ago" : " minutes ago");
    var hrs = Math.round(mins / 60);
    if (hrs < 24) return hrs + (hrs === 1 ? " hour ago" : " hours ago");
    var days = Math.round(hrs / 24);
    return days + (days === 1 ? " day ago" : " days ago");
  }

  var orderForm = document.getElementById("orderForm");
  if (orderForm) {
    var field = document.getElementById("orderNo");
    var panel = document.getElementById("orderPanel");
    var errBox = document.getElementById("orderError");
    var stages = document.querySelectorAll(".stage");
    var flow = document.getElementById("flow");
    var current = null;

    function paint(order, key) {
      current = order;
      document.getElementById("ordTitle").textContent = "Order " + key;
      document.getElementById("ordSub").textContent = "Placed " + dayFmt(order.placed) + " · updated " + agoFmt(order.updated);

      var p = stages.length > 1 ? order.stage / (stages.length - 1) : 1;
      flow.style.setProperty("--p", p);

      stages.forEach(function (el, i) {
        el.classList.toggle("done", i < order.stage);
        el.classList.toggle("current", i === order.stage);
        var t = el.querySelector("time");
        t.textContent = order.dates[i] ? dayFmt(order.dates[i]) : (t.dataset.meta || "");
      });

      var lines = document.getElementById("ordLines");
      lines.innerHTML = order.lines.map(function (row) {
        return "<li><span>" + row[0] + "</span><span>" + row[1] + "</span></li>";
      }).join("");

      var scans = document.getElementById("ordScans");
      scans.innerHTML = order.scans.map(function (row) {
        return '<li><span class="pip"></span><b>' + row[0] + "</b><time>" + clockFmt(row[1]) + "</time></li>";
      }).join("");

      document.getElementById("ordUpdated").textContent =
        "Live status checked " + agoFmt(order.updated) + " · " + clockFmt(order.updated);

      if (window.NP_SHOW_POSTBUY) setTimeout(window.NP_SHOW_POSTBUY, 700);

      panel.hidden = false;
      errBox.hidden = true;
    }

    function lookup(raw) {
      var key = String(raw || "").toUpperCase().replace(/\s+/g, "");
      if (!key) return;
      var order = ORDERS[key];
      if (order) {
        paint(order, key);
        try { history.replaceState(null, "", "?order=" + encodeURIComponent(key)); } catch (e) {}
        panel && panel.scrollIntoView({ behavior: "smooth", block: "start" });
      } else {
        panel.hidden = true;
        errBox.hidden = false;
        errBox.innerHTML = 'No order called <b>' + key.replace(/[<>&]/g, "") + "</b> here. Check the number in your confirmation email, or <a href=\"contact.html\" style=\"color:var(--accent)\">ask us</a> and we will find it.";
      }
    }

    orderForm.addEventListener("submit", function (e) {
      e.preventDefault();
      lookup(field.value);
    });

    document.querySelectorAll("[data-demo]").forEach(function (b) {
      b.addEventListener("click", function () {
        field.value = b.dataset.demo;
        lookup(b.dataset.demo);
      });
    });

    var qs = new URLSearchParams(location.search).get("order");
    if (qs) { field.value = qs; lookup(qs); }

    /* the "checked N minutes ago" line keeps counting */
    setInterval(function () {
      if (current) {
        document.getElementById("ordUpdated").textContent =
          "Live status checked " + agoFmt(current.updated) + " · " + clockFmt(current.updated);
      }
    }, 30000);
  }

  /* ---------- the account: header avatar, sign-in, your orders ---------- */
  var ACCOUNT_KEY = "np-account";
  var PERSON_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="9.2" r="3.4"/><path d="M5.4 19.4a6.9 6.9 0 0 1 13.2 0"/></svg>';

  function getAccount() {
    try { return JSON.parse(localStorage.getItem(ACCOUNT_KEY) || "null"); } catch (e) { return null; }
  }
  function setAccount(acct) {
    try {
      if (acct) localStorage.setItem(ACCOUNT_KEY, JSON.stringify(acct));
      else localStorage.removeItem(ACCOUNT_KEY);
    } catch (e) {}
  }
  function initialsOf(name) {
    return String(name || "?").trim().split(/\s+/).map(function (w) { return w.charAt(0); }).join("").slice(0, 2).toUpperCase();
  }
  function nameFromEmail(email) {
    return email.split("@")[0].replace(/[._\-]+/g, " ").replace(/\b\w/g, function (c) { return c.toUpperCase(); }).trim() || "You";
  }

  function paintAccount() {
    var btn = document.getElementById("accountBtn");
    var av = document.getElementById("accountAv");
    if (!btn || !av) return;
    var acct = getAccount();
    if (acct) {
      av.textContent = initialsOf(acct.name);
      av.classList.add("is-in");
      btn.setAttribute("href", "orders.html");
      btn.setAttribute("aria-label", "Your account, " + acct.name);
    } else {
      av.innerHTML = PERSON_SVG;
      av.classList.remove("is-in");
      btn.setAttribute("href", "login.html");
      btn.setAttribute("aria-label", "Log in to your account");
    }
  }
  paintAccount();

  /* sign-in page */
  var loginForm = document.getElementById("loginForm");
  if (loginForm) {
    var loginOpen = document.getElementById("loginOpen");
    var loginDone = document.getElementById("loginDone");

    function paintLogin() {
      var acct = getAccount();
      loginOpen.hidden = !!acct;
      loginDone.hidden = !acct;
      if (acct) {
        document.getElementById("loginName").textContent = "Hello, " + acct.name;
        document.getElementById("loginMail").textContent = acct.email;
      }
    }

    var modeLogin = document.getElementById("modeLogin");
    var modeSignup = document.getElementById("modeSignup");
    var signupErr = document.getElementById("signupErr");

    function showMode(which) {
      if (modeLogin) modeLogin.hidden = which !== "login";
      if (modeSignup) modeSignup.hidden = which !== "signup";
      if (signupErr) signupErr.textContent = "";
    }
    if (document.getElementById("toSignup")) document.getElementById("toSignup").addEventListener("click", function () { showMode("signup"); });
    if (document.getElementById("toLogin")) document.getElementById("toLogin").addEventListener("click", function () { showMode("login"); });

    function finish(email) {
      setAccount({ email: email, name: nameFromEmail(email) });
      paintLogin();
      paintAccount();
      var next = new URLSearchParams(location.search).get("next") || "orders.html";
      setTimeout(function () { location.href = next; }, 450);
    }

    function googleSignIn() {
      /* the Google flow is the real one once the store is connected; in the mock it
         stands in as the same account with a demo address, so the screens can be walked */
      finish("you@gmail.com");
    }
    ["googleBtn", "googleBtn2"].forEach(function (id) {
      var b = document.getElementById(id);
      if (b) b.addEventListener("click", googleSignIn);
    });

    loginForm.addEventListener("submit", function (e) {
      e.preventDefault();
      var signingUp = modeSignup && !modeSignup.hidden;
      if (!signingUp) {
        var email = document.getElementById("acctEmail").value.trim();
        var pass = document.getElementById("acctPass").value;
        if (!email || email.indexOf("@") < 1) { document.getElementById("acctEmail").focus(); return; }
        if (!pass) { document.getElementById("acctPass").focus(); return; }
        finish(email);
        return;
      }
      var mail = document.getElementById("newEmail").value.trim();
      var p1 = document.getElementById("newPass").value;
      var p2 = document.getElementById("newPass2").value;
      var cap = document.getElementById("capCheck");
      function bad(msg, el) { if (signupErr) signupErr.textContent = msg; if (el) el.focus(); }
      if (!mail || mail.indexOf("@") < 1) return bad("That email does not look right.", document.getElementById("newEmail"));
      if (p1.length < 8) return bad("A password needs eight characters or more.", document.getElementById("newPass"));
      if (p1 !== p2) return bad("The two passwords are not the same.", document.getElementById("newPass2"));
      if (!cap.checked) return bad("Tick the box to show you are a person.", cap);
      finish(mail);
    });

    document.getElementById("loginOut").addEventListener("click", function () {
      setAccount(null);
      paintLogin();
      paintAccount();
    });

    paintLogin();
  }

  /* orders page: the gate, then the account's own list */
  var acctGate = document.getElementById("acctGate");
  var acctOrders = document.getElementById("acctOrders");
  if (acctGate && acctOrders) {
    var me = getAccount();
    if (me) {
      acctGate.hidden = true;
      acctOrders.hidden = false;
      document.getElementById("acctHello").textContent = "Hello, " + me.name;
      document.getElementById("acctSub").textContent = "Signed in as " + me.email;

      var stageNames = Array.prototype.map.call(document.querySelectorAll(".stage h3"), function (n) { return n.textContent; });
      var grid = document.getElementById("acctOrderGrid");
      grid.innerHTML = Object.keys(ORDERS).map(function (key) {
        var o = ORDERS[key];
        var stage = stageNames[o.stage] || "In Progress";
        return '<button class="acct-order card-soft" type="button" data-order="' + key + '">' +
          '<span class="tag">' + stage + '</span>' +
          "<h3>" + o.lines[0][1] + "</h3>" +
          "<p>" + o.lines[1][1] + " · " + o.lines[2][1] + " · " + o.lines[3][1] + "</p>" +
          '<p class="small">Order ' + key + " · placed " + dayFmt(o.placed) + "</p>" +
          '<span class="more">Open The Order</span></button>';
      }).join("");

      grid.addEventListener("click", function (e) {
        var b = e.target.closest("[data-order]");
        if (!b) return;
        field.value = b.dataset.order;
        orderForm.dispatchEvent(new Event("submit", { cancelable: true }));
        document.getElementById("orderLookup").scrollIntoView({ behavior: "smooth", block: "start" });
      });


    document.getElementById("signOut").addEventListener("click", function () {
        setAccount(null);
        location.reload();
      });
    } else {
      acctGate.hidden = false;
      acctOrders.hidden = true;
    }

    /* after a lookup, offer an account to the person who is not signed in */
  var postbuy = document.getElementById("postbuy");
  if (postbuy) {
    var pbForm = document.getElementById("postbuyForm");
    var pbErr = document.getElementById("pbErr");
    function showPostbuy() {
      if (getAccount()) return;
      postbuy.hidden = false;
      var mail = document.getElementById("pbEmail");
      if (mail && !mail.value) mail.focus();
    }
    var pbGoogle = document.getElementById("pbGoogle");
    if (pbGoogle) pbGoogle.addEventListener("click", function () {
      setAccount({ email: "you@gmail.com", name: "You" });
      paintAccount();
      postbuy.hidden = true;
    });
    var pbLater = document.getElementById("pbLater");
    if (pbLater) pbLater.addEventListener("click", function () { postbuy.hidden = true; });
    pbForm.addEventListener("submit", function (e) {
      e.preventDefault();
      var mail = document.getElementById("pbEmail").value.trim();
      var p1 = document.getElementById("pbPass").value;
      var p2 = document.getElementById("pbPass2").value;
      var cap = document.getElementById("pbCheck");
      if (!mail || mail.indexOf("@") < 1) { pbErr.textContent = "That email does not look right."; return; }
      if (p1.length < 8) { pbErr.textContent = "A password needs eight characters or more."; return; }
      if (p1 !== p2) { pbErr.textContent = "The two passwords are not the same."; return; }
      if (!cap.checked) { pbErr.textContent = "Tick the box to show you are a person."; return; }
      setAccount({ email: mail, name: nameFromEmail(mail) });
      paintAccount();
      postbuy.hidden = true;
    });
    window.NP_SHOW_POSTBUY = showPostbuy;
  }
  }



  /* ---------- questions page: leave a question ---------- */
  var faqForm = document.getElementById("faqForm");
  if (faqForm) {
    faqForm.addEventListener("submit", function (e) {
      e.preventDefault();
      var q = document.getElementById("faqQ");
      var mail = document.getElementById("faqMail");
      var st = document.getElementById("faqState");
      var text = (q.value || "").trim();
      if (text.length < 4) {
        st.textContent = "Write a little more and we will answer it properly.";
        q.focus();
        return;
      }
      var store = [];
      try { store = JSON.parse(localStorage.getItem("np-faq-pending") || "[]"); } catch (err) { store = []; }
      if (!Array.isArray(store)) store = [];
      store.push({ q: text, email: (mail.value || "").trim(), page: location.pathname, at: new Date().toISOString() });
      try { localStorage.setItem("np-faq-pending", JSON.stringify(store)); } catch (err) {}
      q.value = "";
      st.textContent = "Sent. It is in our list — the chat is open too if you want an answer today.";
      if (window.NPCHAT_OPEN) { try { window.NPCHAT_OPEN(); } catch (err) {} }
    });
  }

})();
