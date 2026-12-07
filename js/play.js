/* NovaPans mock — the virtual handpan.
   A pan drawn from the shop's own scales, struck with a synthesised voice. */
(function () {
  "use strict";

  function boot() {
  var host = document.getElementById("vpPan");
  if (!host || !window.NP_PANS) return;

  var PANS = window.NP_PANS;
  var state = { scale: "d-hijaz", key: "D", tune: 440 };

  var SEMI = { C: 0, "C#": 1, Db: 1, D: 2, "D#": 3, Eb: 3, E: 4, F: 5, "F#": 6, Gb: 6, G: 7, "G#": 8, Ab: 8, A: 9, "A#": 10, Bb: 10, B: 11 };

  /* ---------- scales are shapes, keys are roots ---------- */
  var SHARP = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"];
  var FLAT = ["C", "Db", "D", "Eb", "E", "F", "Gb", "G", "Ab", "A", "Bb", "B"];
  var SHARP_KEYS = ["G", "D", "A", "E", "B", "F#", "C#"];
  var KEYS = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "G#", "A", "Bb", "B"];
  function namesFor(key) { return SHARP_KEYS.indexOf(key) >= 0 ? SHARP : FLAT; }

  function midiOf(name) {
    var m = /^([A-G][#b]?)(-?\d)$/.exec(name);
    if (!m) return 50;
    return 12 * (parseInt(m[2], 10) + 1) + SEMI[m[1]];
  }
  function nameOf(midi, names) {
    var table = names || SHARP;
    return table[((midi % 12) + 12) % 12] + (Math.floor(midi / 12) - 1);
  }

  /* each pan in the shop gives the shape of its nine notes: the steps above
     its own ding. The key then lifts the whole shape onto a new root, so any
     scale can be played in any of the twelve keys. */
  var NAME_FIX = { "d-sabye": "Sabye Deep", "gs-kurd": "Kurd Mini" };

  var SCALES = [];
  Object.keys(PANS).forEach(function (id) {
    var pan = PANS[id];
    var m = /^([A-G][#b]?)\s+(.+)$/.exec(pan.label);
    var base = midiOf(pan.notes[0]);
    SCALES.push({
      id: id,
      name: NAME_FIX[id] || (m ? m[2] : pan.label),
      base: m ? m[1] : "D",
      notes: pan.notes.slice(),
      steps: pan.notes.map(function (n) { return midiOf(n) - base; })
    });
  });
  /* the classic D Kurd, the scale most people start on */
  SCALES.unshift({ id: "d-kurd", name: "Kurd", base: "D",
                   notes: ["D3", "A3", "Bb3", "C4", "D4", "E4", "F4", "G4", "A4"],
                   steps: [0, 7, 8, 10, 12, 14, 15, 17, 19] });

  function scaleOf(id) {
    var hit = SCALES.filter(function (s) { return s.id === id; })[0];
    return hit || SCALES[0];
  }
  function currentNotes() {
    var sc = scaleOf(state.scale);
    /* in its own key the pan keeps the exact spelling the shop prints */
    if (state.key === sc.base && sc.notes) return sc.notes.slice();
    var root = 12 * (3 + 1) + SEMI[state.key];
    var names = namesFor(state.key);
    return sc.steps.map(function (step) { return nameOf(root + step, names); });
  }

  /* ---------- sound ---------- */
  var AC = null, master = null, verb = null, verbGain = null;

  function audio() {
    if (!AC) {
      var Ctor = window.AudioContext || window.webkitAudioContext;
      if (!Ctor) return null;
      AC = new Ctor();
      master = AC.createGain();
      master.gain.value = 0.85;
      master.connect(AC.destination);

      /* a small, warm room: exponentially decaying noise as the impulse */
      verb = AC.createConvolver();
      var len = Math.floor(AC.sampleRate * 1.6);
      var ir = AC.createBuffer(2, len, AC.sampleRate);
      for (var ch = 0; ch < 2; ch++) {
        var d = ir.getChannelData(ch);
        for (var i = 0; i < len; i++) d[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / len, 2.6);
      }
      verb.buffer = ir;
      verbGain = AC.createGain();
      verbGain.gain.value = 0.34;
      verb.connect(verbGain);
      verbGain.connect(master);
    }
    if (AC.state === "suspended") AC.resume();
    return AC;
  }

  function freqOf(name) {
    var m = /^([A-G][#b]?)(-?\d)$/.exec(name);
    if (!m) return 440;
    var midi = 12 * (parseInt(m[2], 10) + 1) + SEMI[m[1]];
    return state.tune * Math.pow(2, (midi - 69) / 12);
  }

  function strike(name, soft) {
    var ac = audio();
    if (!ac) return;
    var t0 = ac.currentTime;
    var f = freqOf(name);
    var out = ac.createGain();
    out.gain.value = 1;
    out.connect(master);
    out.connect(verb);

    var body = ac.createBiquadFilter();
    body.type = "lowpass";
    body.frequency.setValueAtTime(Math.min(9000, f * 9), t0);
    body.frequency.exponentialRampToValueAtTime(Math.max(600, f * 3), t0 + 1.4);
    body.Q.value = 0.4;
    body.connect(out);

    /* the note and its overtones — handpan partials sit close to 1 : 2 : 3 : 4.2 */
    var parts = [
      [1, 1.0, 3.1],
      [2.003, 0.34, 1.5],
      [3.008, 0.16, 0.9],
      [4.21, 0.07, 0.55]
    ];
    parts.forEach(function (p) {
      var o = ac.createOscillator();
      var g = ac.createGain();
      o.type = "sine";
      o.frequency.setValueAtTime(f * p[0], t0);
      o.frequency.exponentialRampToValueAtTime(f * p[0] * 0.9985, t0 + p[2]);
      g.gain.setValueAtTime(0.0001, t0);
      g.gain.exponentialRampToValueAtTime(0.5 * p[1] * (soft ? 0.6 : 1), t0 + 0.006);
      g.gain.exponentialRampToValueAtTime(0.0001, t0 + p[2]);
      o.connect(g);
      g.connect(body);
      o.start(t0);
      o.stop(t0 + p[2] + 0.05);
    });

    /* the finger: a very short noise tick that gives the strike its edge */
    var tick = ac.createBufferSource();
    var buf = ac.createBuffer(1, Math.floor(ac.sampleRate * 0.03), ac.sampleRate);
    var data = buf.getChannelData(0);
    for (var i = 0; i < data.length; i++) data[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / data.length, 4);
    tick.buffer = buf;
    var hp = ac.createBiquadFilter();
    hp.type = "bandpass";
    hp.frequency.value = Math.min(7000, f * 5);
    hp.Q.value = 0.9;
    var tg = ac.createGain();
    tg.gain.value = 0.1;
    tick.connect(hp); hp.connect(tg); tg.connect(out);
    tick.start(t0);
  }

  /* ---------- the pan ---------- */
  var NS = "http://www.w3.org/2000/svg";
  var CX = 300, CY = 300, RING = 176, FIELD = 47;

  function el(tag, attrs) {
    var e = document.createElementNS(NS, tag);
    for (var k in attrs) e.setAttribute(k, attrs[k]);
    return e;
  }

  function draw() {
    var notes = currentNotes();
    host.innerHTML = "";
    var defs = el("defs", {});
    defs.innerHTML =
      '<radialGradient id="vpMetal" cx="34%" cy="26%" r="84%">' +
        '<stop offset="0" stop-color="#ded5c4"/><stop offset="0.5" stop-color="#b6ab97"/>' +
        '<stop offset="1" stop-color="#746b5c"/></radialGradient>' +
      '<radialGradient id="vpFace" cx="38%" cy="30%" r="80%">' +
        '<stop offset="0" stop-color="#d9d0be"/><stop offset="0.68" stop-color="#b0a693"/>' +
        '<stop offset="1" stop-color="#8b8170"/></radialGradient>' +
      '<linearGradient id="vpBowl" x1="30%" y1="18%" x2="76%" y2="88%">' +
        '<stop offset="0" stop-color="#f4eee2"/><stop offset="0.55" stop-color="#cfc5b3"/>' +
        '<stop offset="1" stop-color="#998f7d"/></linearGradient>' +
      '<radialGradient id="vpDimple" cx="34%" cy="26%" r="76%">' +
        '<stop offset="0" stop-color="#fbf6ea"/><stop offset="0.55" stop-color="#ded5c3"/>' +
        '<stop offset="1" stop-color="#8d8371"/></radialGradient>';
    host.appendChild(defs);
    /* the instrument itself: NovaPans' own photograph of a Premium Handpan */
    host.appendChild(el("image", {
      href: "assets/shop/premium/cut/gold-polished.webp",
      x: 6, y: 6, width: 588, height: 588, class: "vp-photo",
      preserveAspectRatio: "xMidYMid meet"
    }));

    /* the ding */
    var ding = el("g", { class: "vp-field vp-ding", tabindex: "0", role: "button", "aria-label": "Ding, " + notes[0] });
    ding.appendChild(el("circle", { cx: CX, cy: CY, r: 54, class: "vp-hit" }));
    ding.appendChild(el("circle", { cx: CX, cy: CY, r: 47, class: "vp-bowl" }));
    ding.appendChild(el("circle", { cx: CX, cy: CY - 6, r: 14, class: "vp-dimple" }));
    var dt = el("text", { x: CX, y: CY + 32, class: "vp-note", "text-anchor": "middle" });
    dt.textContent = notes[0];
    ding.appendChild(dt);
    host.appendChild(ding);

    /* the tone fields, all the way round */
    for (var i = 1; i < notes.length; i++) {
      var a = (-90 + ((i - 1) * 360) / (notes.length - 1)) * (Math.PI / 180);
      var x = CX + RING * Math.cos(a);
      var y = CY + RING * Math.sin(a);
      var g = el("g", { class: "vp-field", tabindex: "0", role: "button", "aria-label": notes[i] });
      g.appendChild(el("circle", { cx: x, cy: y, r: FIELD + 4, class: "vp-hit" }));
      g.appendChild(el("circle", { cx: x, cy: y, r: FIELD, class: "vp-bowl" }));
      g.appendChild(el("circle", { cx: x, cy: y - 8, r: 14, class: "vp-dimple" }));
      var t = el("text", { x: x, y: y + 22, class: "vp-note", "text-anchor": "middle" });
      t.textContent = notes[i];
      g.appendChild(t);
      g.dataset.note = notes[i];
      host.appendChild(g);
    }

    host.querySelector(".vp-ding").dataset.note = notes[0];
    var fields = host.querySelectorAll(".vp-field");
    for (var k = 0; k < fields.length; k++) bind(fields[k]);
  }

  function flash(g) {
    g.classList.add("lit");
    clearTimeout(g._t);
    g._t = setTimeout(function () { g.classList.remove("lit"); }, 380);
  }

  function hit(g, soft) {
    if (!g) return;
    strike(g.dataset.note, soft);
    flash(g);
  }

  function bind(g) {
    g.addEventListener("pointerdown", function (e) {
      e.preventDefault();
      hit(g);
      g.setPointerCapture && g.setPointerCapture(e.pointerId);
      g._down = true;
    });
    g.addEventListener("pointerup", function () { g._down = false; });
    g.addEventListener("pointercancel", function () { g._down = false; });
    /* dragging across the pan plays every field it crosses */
    g.addEventListener("pointerenter", function (e) {
      if (e.buttons === 1) hit(g, true);
    });
    g.addEventListener("keydown", function (e) {
      if (e.key === "Enter" || e.key === " ") { e.preventDefault(); hit(g); }
    });
  }

  /* ---------- scale chips + tuning ---------- */
  var chipBar = document.getElementById("vpScales");
  var keyBar = document.getElementById("vpKeys");
  var tuneBar = document.getElementById("vpTune");
  var title = document.getElementById("vpTitle");
  var sub = document.getElementById("vpNotes");

  function paintChips() {
    chipBar.innerHTML = "";
    SCALES.forEach(function (sc) {
      var b = document.createElement("button");
      b.type = "button";
      b.className = "chip";
      b.dataset.scale = sc.id;
      b.textContent = sc.name;
      b.setAttribute("aria-pressed", sc.id === state.scale ? "true" : "false");
      b.addEventListener("click", function () {
        state.scale = sc.id;
        paintChips();
        draw();
        paintHead();
      });
      chipBar.appendChild(b);
    });
  }

  function paintKeys() {
    if (!keyBar) return;
    keyBar.innerHTML = "";
    KEYS.forEach(function (k) {
      var b = document.createElement("button");
      b.type = "button";
      b.className = "chip chip-key";
      b.dataset.key = k;
      b.textContent = k;
      b.setAttribute("aria-pressed", k === state.key ? "true" : "false");
      b.setAttribute("aria-label", "Key of " + k);
      b.addEventListener("click", function () {
        state.key = k;
        paintKeys();
        draw();
        paintHead();
      });
      keyBar.appendChild(b);
    });
  }

  function paintHead() {
    var sc = scaleOf(state.scale);
    if (title) title.textContent = state.key + " " + sc.name;
    if (sub) sub.textContent = currentNotes().join(" · ") + " · " + state.tune + " Hz";
  }

  if (tuneBar) {
    tuneBar.addEventListener("click", function (e) {
      var b = e.target.closest("button");
      if (!b) return;
      state.tune = b.dataset.tune === "432" ? 432 : 440;
      var all = tuneBar.querySelectorAll("button");
      for (var i = 0; i < all.length; i++) all[i].setAttribute("aria-pressed", all[i] === b ? "true" : "false");
      paintHead();
    });
  }

  /* keys: 0 plays the ding, 1 to 8 walk the ring */
  document.addEventListener("keydown", function (e) {
    if (e.target.closest && e.target.closest("input, textarea, select")) return;
    var fields = host.querySelectorAll(".vp-field");
    var n = -1;
    if (e.key === "0") n = 0;
    else if (/^[1-9]$/.test(e.key)) n = parseInt(e.key, 10);
    if (n > -1 && fields[n]) { e.preventDefault(); hit(fields[n]); }
  });

  paintChips();
  paintKeys();
  draw();
  paintHead();
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
  else boot();
})();
