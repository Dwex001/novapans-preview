/* NovaPans mock — page behaviour. Sound comes only from NovaPans' own videos. */
(function () {
  "use strict";

  /* ---------- the pans and their own films ---------- */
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
                  video: "Yoro3nHLF5s", title: "B2 Natural Minor, nine notes, Premium Handpan" }
  };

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
  function thumbFor(id) { return "https://i.ytimg.com/vi/" + id + "/hqdefault.jpg"; }
  function watchFor(id) { return "https://www.youtube.com/watch?v=" + id; }

  /* a poster that turns into the original film on click */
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
    var c = 170, ring = notes.length - 1;
    var R = notes.length > 12 ? 116 : notes.length > 9 ? 114 : 110;
    var r = notes.length > 15 ? 14 : notes.length > 12 ? 16 : notes.length > 9 ? 19 : 23;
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
      var g = el("g", { class: "nm-node" });
      g.appendChild(el("circle", { cx: x, cy: y, r: r }));
      var t = el("text", { x: x, y: y + 3.4, "text-anchor": "middle" });
      t.textContent = notes[i];
      g.appendChild(t);
      svg.appendChild(g);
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

    var outcomes = {
      g4n: {
        title: "Start With The Generation 4, Nine Notes",
        body: "It is the pan the free lessons are written for, and the one most people keep even after they upgrade. From $859.",
        cta: "See The 9-Note Pan", href: "product.html",
        why: "Nine notes is enough for a first year of playing, and it is the same scale every lesson uses."
      },
      g4t: {
        title: "The Generation 4 With Twelve Notes",
        body: "Three extra notes an octave down, so you can hold a bass note under a melody. From $949.",
        cta: "See The 12-Note Pan", href: "product.html",
        why: "The extra octave is the upgrade people notice most, and it costs $90 more."
      },
      g7: {
        title: "The Premium Handpan",
        body: "Deeper, more overtones, tuned for longer sustain — the pan people record with. From $1,419, up to 21 notes.",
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
      count.textContent = "Your pan";
      bar.style.width = "100%";
      result.classList.add("show");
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
      show(0);
    });
  }

  /* ---------- product page ---------- */
  var pdp = document.getElementById("pdpPan");
  if (pdp) {
    var models = {
      g4: {
        crumb: "Generation 4", title: "Generation 4 Handpan", price: "$859",
        priceNote: "9 notes, free worldwide shipping",
        intro: "The pan most people start on. Bright, forgiving, and the one the free lessons are written for.",
        notes: [9, 12],
        scales: ["d-hijaz", "c-sabye"],
        colours: ["Silver + golden dimples","Gold","Silver","Blue + golden dimples + mandala","Purple + golden dimples","Black + golden dimples","Black + golden dimples + mandala","Gold + silver dimples + mandala","Purple","Caramel","White","Pink","Saphire","Turquoise","Red","Neptune (blue + silver floral)","Aztek (crimson)","Blue spiralled","Silver + silver scute scaled","Gold goidelic","Iridescent","Botanic (blue + golden floral)","Crimson + silver long scaled","Gold murmured","Dark blue spiralled","Silver long scaled + golden dimples","Gold mayan","Crimson long scaled"]
      },
      g7: {
        crumb: "Premium Handpan", title: "Premium Handpan", price: "$1,419",
        priceNote: "9 to 25 notes, free worldwide shipping",
        intro: "The premium tuning. More overtones, longer sustain, a deeper voice — the pan people record with.",
        notes: [9, 13, 15, 17, 18, 21, 25],
        scales: ["d-hijaz", "c-sabye", "d-sabye", "g-lake", "b-minor"],
        colours: ["Gold (polished)","Gold","Gold (striped)","Silver (polished)","Silver","Silver + golden dimples","Bronze (polished)","Bronze","Crimson gold","Deep blue","Turquoise","Kaleidoscope","Prismatic"]
      },
    };

    var params = new URLSearchParams(location.search);
    var state = {
      model: params.get("model") === "g7" ? "g7" : "g4",
      scale: params.get("scale") && PANS[params.get("scale")] ? params.get("scale") : "d-hijaz",
      notes: 9, tune: 440, colour: params.get("colour") || ""
    };

    var svg = document.getElementById("noteMap");
    var scaleList = document.getElementById("scaleList");
    var notesToggle = document.getElementById("notesToggle");
    var poster = document.getElementById("videoPoster");

    function pNotes() { return notesFor(state.scale, state.notes); }

    function paintPan() {
      buildNoteMap(svg, pNotes());
      document.getElementById("nmLabel").textContent = PANS[state.scale].label + " · " + state.notes + " notes";
      var cap = document.getElementById("noteMapCaption");
      if (cap) cap.textContent = state.notes + " notes, the centre note first.";
      var body = document.getElementById("notesBody");
      if (body) body.textContent = pNotes().join(", ") + " — the centre note first.";
    }

    function paintVideo() {
      var pan = PANS[state.scale];
      if (!pan || !poster) return;
      var title = document.getElementById("videoTitle");
      var link = document.getElementById("videoLink");
      if (title) title.textContent = pan.title;
      if (link) link.href = watchFor(pan.video);
      videoPoster(poster, state.scale);
    }

    function paintScales() {
      var m = models[state.model];
      scaleList.innerHTML = "";
      m.scales.forEach(function (id) {
        var pan = PANS[id];
        var b = document.createElement("button");
        b.className = "scale";
        b.type = "button";
        b.setAttribute("aria-pressed", id === state.scale ? "true" : "false");
        b.innerHTML =
          '<span class="sc-name"><b>' + pan.label + "</b><span>" + pan.notes.join(" · ") + "</span></span>" +
          '<span class="sc-play" aria-hidden="true"><svg viewBox="0 0 10 10"><path d="M2 1l7 4-7 4z"/></svg></span>';
        b.addEventListener("click", function () {
          state.scale = id;
          paintScales();
          paintPan();
          paintVideo();
          updateMeta();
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
        });
        notesToggle.appendChild(b);
      });
    }

    function updateMeta() {
      var m = models[state.model];
      document.getElementById("stickyPrice").textContent = m.price;
      document.getElementById("stickyMeta").textContent =
        m.crumb + " · " + PANS[state.scale].label + " · " + state.notes + " notes · " + state.tune + " Hz";
      var bp = document.getElementById("btnPrice");
      if (bp) bp.textContent = m.price;
    }

    var photoByColour = {
      "Gold": "assets/cut/gold.webp",
      "Silver + golden dimples": "assets/cut/silver-gd.webp",
      "Blue + golden dimples + mandala": "assets/cut/blue-gd-gm.webp",
      "Purple + golden dimples": "assets/cut/purple-gd.webp",
      "Black + golden dimples": "assets/cut/black-gd.webp",
      "Caramel": "assets/cut/caramel.webp",
      "Gold (polished)": "assets/cut/g7-gold-polished.webp",
      "Gold (striped)": "assets/cut/g7-gold-striped.webp",
      "Silver (polished)": "assets/cut/g7-silver-polished.webp"
    };

    function paintColours() {
      var sel = document.getElementById("colourSelect");
      if (!sel) return;
      var list = models[state.model].colours;
      var pick = list.indexOf(state.colour) !== -1 ? state.colour : list[0];
      sel.innerHTML = "";
      list.forEach(function (name) {
        var o = document.createElement("option");
        o.value = name; o.textContent = name;
        if (name === pick) o.selected = true;
        sel.appendChild(o);
      });
      state.colour = pick;
      applyColour(pick);
      sel.onchange = function () { state.colour = sel.value; applyColour(sel.value); };
    }

    function applyColour(name) {
      var img = document.getElementById("pdpImg");
      var gc = document.getElementById("galColour");
      var src = photoByColour[name];
      if (img && src) {
        img.src = src;
        img.alt = "A " + name.toLowerCase() + " handpan seen from above";
      }
      if (gc) gc.textContent = name + (src ? "" : " — photo to follow");
    }

    function paintModel() {
      var m = models[state.model];
      document.title = m.title + " — NovaPans";
      document.getElementById("pdpTitle").textContent = m.title;
      document.getElementById("pdpPrice").innerHTML = m.price + ' <small>' + m.priceNote + "</small>";
      document.getElementById("pdpIntro").textContent = m.intro;
      document.getElementById("crumbModel").textContent = m.crumb;
      document.querySelectorAll(".chip[data-model]").forEach(function (c) {
        c.setAttribute("aria-pressed", c.dataset.model === state.model ? "true" : "false");
      });
      if (m.notes.indexOf(state.notes) === -1) state.notes = m.notes[0];
      if (m.scales.indexOf(state.scale) === -1) state.scale = m.scales[0];
      document.getElementById("scaleName").textContent = PANS[state.scale].label;
      paintColours();
      paintScales();
      paintNotes();
      paintPan();
      paintVideo();
      updateMeta();
    }

    document.querySelectorAll(".chip[data-model]").forEach(function (c) {
      c.addEventListener("click", function () { state.model = c.dataset.model; paintModel(); });
    });

    document.querySelectorAll("#tuneToggle button").forEach(function (b) {
      b.addEventListener("click", function () {
        state.tune = parseInt(b.dataset.tune, 10);
        document.querySelectorAll("#tuneToggle button").forEach(function (o) {
          o.setAttribute("aria-pressed", o === b ? "true" : "false");
        });
        updateMeta();
      });
    });

    function added() {
      var label = document.getElementById("cartLabel");
      if (!label) return;
      label.textContent = "Added — This Is A Mock";
      setTimeout(function () { label.textContent = "Add To Cart"; }, 2200);
    }
    document.getElementById("addToCart").addEventListener("click", added);
    document.getElementById("stickyAdd").addEventListener("click", added);

    mountVideo(poster, function () { return state.scale; });
    paintModel();
  }
/* ---------- film galleries (videos page + learn page) ---------- */
  function playDirect(poster, id) {
    if (!poster || poster.dataset.playing) return;
    poster.innerHTML =
      '<iframe src="https://www.youtube-nocookie.com/embed/' + id + '?autoplay=1&rel=0" ' +
      'title="A NovaPans handpan film" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" ' +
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

/* ---------- orders: lookup + live stage flow ---------- */
  var ORDERS = {
    "NP-1842": {
      placed: "2026-11-26T09:12:00Z",
      stage: 1,
      updated: "2026-12-05T23:40:00Z",
      lines: [
        ["Pan", "Premium Handpan"],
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
        ["Pan", "Generation 4 Handpan"],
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
        ["Pan", "Premium Handpan"],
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

})();
