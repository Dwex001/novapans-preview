/* NovaPans mock — page behaviour: the pan, the finder, the product options */
(function () {
  "use strict";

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

  /* ---------- note helpers ---------- */
  function down(name) {
    var m = /^([A-G][#b]?)(-?\d)$/.exec(name);
    return m ? m[1] + (parseInt(m[2], 10) - 1) : name;
  }
  function notesFor(scaleId, count) {
    var base = (window.Pan.scales[scaleId] || window.Pan.scales["d-kurd"]).notes.slice();
    var out = base.slice(0, Math.min(count, base.length));
    var i = 1;
    while (out.length < count) {
      out.push(down(base[i % base.length]));
      i++;
    }
    return out;
  }

  /* ---------- note map (a handpan layout, drawn) ---------- */
  function buildNoteMap(svg, notes, onPick) {
    if (!svg) return [];
    var NS = "http://www.w3.org/2000/svg";
    while (svg.firstChild) svg.removeChild(svg.firstChild);
    var c = 170, ring = notes.length - 1;
    var R = notes.length > 12 ? 116 : notes.length > 9 ? 114 : 110;
    var r = notes.length > 15 ? 14 : notes.length > 12 ? 16 : notes.length > 9 ? 19 : 23;
    var nodes = [];

    function el(tag, attrs) {
      var e = document.createElementNS(NS, tag);
      for (var k in attrs) e.setAttribute(k, attrs[k]);
      return e;
    }

    svg.appendChild(el("circle", { cx: c, cy: c, r: 158, class: "nm-ding" }));
    svg.appendChild(el("circle", { cx: c, cy: c, r: R, class: "nm-line", "stroke-dasharray": "3 6" }));

    for (var i = 0; i < notes.length; i++) {
      var x = c, y = c;
      if (i > 0) {
        var a = (-90 + ((i - 1) * 360) / ring) * (Math.PI / 180);
        x = c + R * Math.cos(a);
        y = c + R * Math.sin(a);
      }
      var g = el("g", { class: "nm-node", "data-i": i, tabindex: "0", role: "button" });
      g.setAttribute("aria-label", "Play " + notes[i]);
      g.appendChild(el("circle", { cx: x, cy: y, r: r }));
      var t = el("text", { x: x, y: y + 3.4, "text-anchor": "middle" });
      t.textContent = notes[i];
      g.appendChild(t);
      (function (idx) {
        var go = function () { onPick(idx); };
        g.addEventListener("click", go);
        g.addEventListener("keydown", function (ev) {
          if (ev.key === "Enter" || ev.key === " ") { ev.preventDefault(); go(); }
        });
      })(i);
      svg.appendChild(g);
      nodes.push(g);
    }
    return nodes;
  }
  function lightNode(nodes, i) {
    var n = nodes[i];
    if (!n) return;
    n.classList.add("lit");
    setTimeout(function () { n.classList.remove("lit"); }, 640);
  }
  function clearNodes(nodes) {
    nodes.forEach(function (n) { n.classList.remove("lit"); });
  }
  function burst(el) {
    if (!el) return;
    el.classList.remove("go");
    void el.offsetWidth;
    el.classList.add("go");
  }

  /* ---------- homepage ---------- */
  var heroPan = document.getElementById("heroPan");
  if (heroPan) {
    var heroScale = "d-kurd", heroTune = 440;
    var heroBurst = document.getElementById("heroBurst");
    var heroBtn = document.getElementById("heroPlay");
    var heroLabel = document.getElementById("heroLabel");
    var heroSub = document.getElementById("heroSub");
    var chips = document.querySelectorAll(".chip[data-scale]");
    var heroNotes = function () { return notesFor(heroScale, 9); };

    function paintHero() {
      var sc = window.Pan.scales[heroScale];
      heroSub.textContent = sc.label + " · 9 notes · " + heroTune + " Hz";
    }

    function playHero() {
      heroBtn.classList.add("is-playing");
      heroLabel.textContent = "Playing " + window.Pan.scales[heroScale].label;
      var ok = window.Pan.playScale(heroScale, {
        tuning: heroTune,
        notes: heroNotes(),
        onNote: function () { burst(heroBurst); },
        onEnd: function () {
          heroBtn.classList.remove("is-playing");
          heroLabel.textContent = "Play again";
        }
      });
      if (!ok) {
        heroBtn.classList.remove("is-playing");
        heroLabel.textContent = "Your browser blocked the audio";
      }
    }

    chips.forEach(function (c) {
      c.addEventListener("click", function () {
        heroScale = c.dataset.scale;
        chips.forEach(function (o) { o.setAttribute("aria-pressed", o === c ? "true" : "false"); });
        paintHero();
        playHero();
      });
    });
    heroBtn.addEventListener("click", playHero);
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

    var outcomes = {
      g4n: {
        title: "Start with the Generation 4, nine notes",
        body: "It is the pan the free lessons are written for, and the one most people keep even after they upgrade. From $859.",
        cta: "See the 9-note pan",
        href: "product.html",
        why: "Nine notes is enough for a first year of playing, and it is the same scale every tutorial on the site uses."
      },
      g4t: {
        title: "The Generation 4 with twelve notes",
        body: "Three extra notes an octave down, so you can hold a bass note under a melody the way the recordings do. From $949.",
        cta: "See the 12-note pan",
        href: "product.html",
        why: "The extra octave is the upgrade people notice most, and it costs $90 more than the nine-note pan."
      },
      g7: {
        title: "The Generation 7",
        body: "Deeper, more overtones, tuned for longer sustain — the pan people record with. From $1,419, up to 21 notes.",
        cta: "See the Generation 7",
        href: "product.html?model=g7",
        why: "At this budget you are paying for tuning work, not size: more notes and a longer sustain."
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
      count.textContent = "Your pan";
      bar.style.width = "100%";
      result.classList.add("show");
    }

    finder.querySelectorAll(".opt").forEach(function (b) {
      b.addEventListener("click", function () {
        score += parseInt(b.dataset.v, 10);
        step++;
        if (step >= 3) finish();
        else show(step);
      });
    });

    document.getElementById("resetFinder").addEventListener("click", function () {
      step = 0; score = 0;
      result.classList.remove("show");
      show(0);
    });
  }

  /* ---------- product page ---------- */
  var pdp = document.getElementById("pdpPan");
  if (pdp) {
    var models = {
      g4: {
        crumb: "Generation 4",
        title: "Generation 4 Handpan",
        price: "$859",
        priceNote: "9 notes, free worldwide shipping",
        intro: "The pan most people start on. Bright, forgiving, and the one the free lessons are written for — the same nine-note layout you will find in every tutorial on the site.",
        notes: [9, 12],
        scales: ["d-kurd", "d-hijaz"]
      },
      g7: {
        crumb: "Generation 7",
        title: "Generation 7 Handpan",
        price: "$1,419",
        priceNote: "9 to 21 notes, free worldwide shipping",
        intro: "The premium tuning. More overtones, a longer sustain and a deeper voice — the pan people record and perform with.",
        notes: [9, 13, 15, 17],
        scales: ["d-kurd", "d-hijaz", "c-sabye", "b-minor"]
      }
    };

    var params = new URLSearchParams(location.search);
    var state = {
      model: params.get("model") === "g7" ? "g7" : "g4",
      scale: "d-kurd",
      notes: 9,
      tune: 440,
      colour: "Gold"
    };

    var svg = document.getElementById("noteMap");
    var scaleList = document.getElementById("scaleList");
    var notesToggle = document.getElementById("notesToggle");
    var pdpBurst = document.getElementById("pdpBurst");
    var nodes = [];


    /* ---- lessons: one NovaPans video per scale ---- */
    var videos = {
      "d-kurd":  { id: "XnYPjwyBpQI", title: "D Kurd, played by NovaPans" },
      "d-hijaz": { id: "6DO9wxjF3Sk", title: "D Hijaz, played by NovaPans" },
      "c-sabye": { id: "QAXilEGWlRA", title: "C Sabye, played by NovaPans" },
      "b-minor": { id: "Yoro3nHLF5s", title: "B Natural Minor, played by NovaPans" }
    };
    var poster = document.getElementById("videoPoster");

    function renderPoster(v) {
      if (!poster) return;
      poster.innerHTML =
        '<img src="https://i.ytimg.com/vi/' + v.id + '/hqdefault.jpg" alt="">' +
        '<span class="video-play" aria-hidden="true"><svg viewBox="0 0 16 16"><path d="M4 2.5l9 5.5-9 5.5z"/></svg></span>';
      poster.setAttribute("aria-label", "Play the " + v.title + " video");
      poster.dataset.playing = "";
    }

    function paintVideo() {
      var v = videos[state.scale];
      if (!v || !poster) return;
      var title = document.getElementById("videoTitle");
      var link = document.getElementById("videoLink");
      if (title) title.textContent = v.title;
      if (link) link.href = "https://www.youtube.com/watch?v=" + v.id;
      renderPoster(v);
    }

    if (poster) {
      poster.addEventListener("click", function () {
        var v = videos[state.scale];
        if (!v || poster.dataset.playing) return;
        poster.innerHTML =
          '<iframe src="https://www.youtube-nocookie.com/embed/' + v.id + '?autoplay=1&rel=0" ' +
          'title="' + v.title + '" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" ' +
          'allowfullscreen loading="lazy"></iframe>';
        poster.dataset.playing = "1";
      });
    }

    function pNotes() { return notesFor(state.scale, state.notes); }

    function paintPan() {
      nodes = buildNoteMap(svg, pNotes(), function (i) {
        window.Pan.playNote(i, state.scale, { tuning: state.tune, onNote: function (n) { lightNode(nodes, n); } });
      });
      document.getElementById("nmLabel").textContent =
        window.Pan.scales[state.scale].label + " · " + state.notes + " notes";
    }

    function paintScales() {
      var m = models[state.model];
      scaleList.innerHTML = "";
      m.scales.forEach(function (id) {
        var sc = window.Pan.scales[id];
        var b = document.createElement("button");
        b.className = "scale";
        b.type = "button";
        b.setAttribute("aria-pressed", id === state.scale ? "true" : "false");
        b.innerHTML =
          '<span class="sc-name"><b>' + sc.label + "</b><span>" + sc.sub + "</span></span>" +
          '<span class="sc-play" aria-hidden="true"><svg viewBox="0 0 10 10"><path d="M2 1l7 4-7 4z"/></svg></span>';
        b.addEventListener("click", function () {
          state.scale = id;
          paintScales();
          paintPan();
          document.getElementById("scaleName").textContent = sc.label;
          document.getElementById("notesBody").textContent = pNotes().join(", ") + " — centre note first.";
          paintVideo();
          updateMeta();
          play();
        });
        scaleList.appendChild(b);
      });
    }

    function paintNotes() {
      var m = models[state.model];
      notesToggle.innerHTML = "";
      m.notes.forEach(function (n) {
        var b = document.createElement("button");
        b.type = "button";
        b.textContent = n;
        b.setAttribute("aria-pressed", n === state.notes ? "true" : "false");
        b.addEventListener("click", function () {
          state.notes = n;
          paintNotes();
          paintPan();
          updateMeta();
          play();
        });
        notesToggle.appendChild(b);
      });
    }

    function updateMeta() {
      var m = models[state.model];
      document.getElementById("stickyPrice").textContent = m.price;
      document.getElementById("stickyMeta").textContent =
        m.crumb + " · " + window.Pan.scales[state.scale].label + " · " + state.notes + " notes · " + state.tune + " Hz";
      var bp = document.getElementById("btnPrice");
      if (bp) bp.textContent = m.price;
    }

    function play() {
      clearNodes(nodes);
      window.Pan.playScale(state.scale, {
        tuning: state.tune,
        notes: pNotes(),
        onNote: function (i) { lightNode(nodes, i); burst(pdpBurst); },
        onEnd: function () { setTimeout(function () { clearNodes(nodes); }, 700); }
      });
    }

    function paintModel() {
      var m = models[state.model];
      document.getElementById("pdpTitle").textContent = m.title;
      document.getElementById("pdpPrice").innerHTML = m.price + ' <small>' + m.priceNote + "</small>";
      document.getElementById("pdpIntro").textContent = m.intro;
      document.getElementById("crumbModel").textContent = m.crumb;
      document.querySelectorAll(".chip[data-model]").forEach(function (c) {
        c.setAttribute("aria-pressed", c.dataset.model === state.model ? "true" : "false");
      });
      if (m.notes.indexOf(state.notes) === -1) state.notes = m.notes[0];
      if (m.scales.indexOf(state.scale) === -1) state.scale = m.scales[0];
      document.getElementById("scaleName").textContent = window.Pan.scales[state.scale].label;
      document.getElementById("notesBody").textContent = pNotes().join(", ") + " — centre note first.";
      paintScales();
      paintNotes();
      paintPan();
      paintVideo();
      updateMeta();
    }

    document.querySelectorAll(".chip[data-model]").forEach(function (c) {
      c.addEventListener("click", function () { state.model = c.dataset.model; paintModel(); });
    });

    document.querySelectorAll(".sw").forEach(function (s) {
      s.addEventListener("click", function () {
        document.querySelectorAll(".sw").forEach(function (o) { o.setAttribute("aria-pressed", o === s ? "true" : "false"); });
        var img = document.getElementById("pdpImg");
        if (img) {
          img.src = s.dataset.img;
          img.alt = "A " + s.dataset.name.toLowerCase() + " handpan seen from above";
        }
        var gc = document.getElementById("galColour");
        if (gc) gc.textContent = s.dataset.name;
      });
    });

    document.querySelectorAll("#tuneToggle button").forEach(function (b) {
      b.addEventListener("click", function () {
        state.tune = parseInt(b.dataset.tune, 10);
        document.querySelectorAll("#tuneToggle button").forEach(function (o) {
          o.setAttribute("aria-pressed", o === b ? "true" : "false");
        });
        updateMeta();
        play();
      });
    });

    function added() {
      var label = document.getElementById("cartLabel");
      if (!label) return;
      label.textContent = "Added — this is a mock";
      var status = document.getElementById("cartStatus");
      if (status) status.textContent = "Added to cart (mock)";
      setTimeout(function () { label.textContent = "Add to cart"; }, 2200);
    }
    document.getElementById("addToCart").addEventListener("click", added);
    document.getElementById("stickyAdd").addEventListener("click", added);

    paintModel();
  }
})();
