/* NovaPans mock — the virtual handpan.
   A pan drawn from the shop's own scales, struck with a synthesised voice. */
(function () {
  "use strict";

  function boot() {
  var host = document.getElementById("vpPan");
  if (!host || !window.NP_PANS) return;

  var PANS = window.NP_PANS;
  var state = { scale: "d-hijaz", key: "D3", tune: 440, size: "standard" };

  var SEMI = { C: 0, "C#": 1, Db: 1, D: 2, "D#": 3, Eb: 3, E: 4, F: 5, "F#": 6, Gb: 6, G: 7, "G#": 8, Ab: 8, A: 9, "A#": 10, Bb: 10, B: 11 };

  /* ---------- scales are shapes, keys are roots ---------- */
  var SHARP = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"];
  var FLAT = ["C", "Db", "D", "Eb", "E", "F", "Gb", "G", "Ab", "A", "Bb", "B"];
  var SHARP_KEYS = ["G", "D", "A", "E", "B", "F#", "C#"];
  var KEYS = ["E2", "F2", "F#2", "G2", "G#2", "A2", "A#2", "B2", "C3", "C#3", "D3", "D#3", "E3", "F3"];
  function namesFor(key) { return SHARP_KEYS.indexOf(key.replace(/-?\d$/, "")) >= 0 ? SHARP : FLAT; }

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
  SCALES = SCALES.filter(function (s) { return s.id !== "gs-kurd"; });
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
    if (state.key.replace(/-?\d$/, "") === sc.base && sc.notes) return sc.notes.slice();
    var root = midiOf(state.key);
    var names = namesFor(state.key);
    return sc.steps.map(function (step) { return nameOf(root + step, names); });
  }

  /* ---------- sound ---------- */
  var AC = null, master = null, verb = null, verbGain = null, FX = null;

  /* ---------- the real voice: D W's own note files ----------
     Each file is one struck field of a NovaPans. A note is played by the
     nearest recording, resampled to the exact frequency the key asks for,
     so every scale and key sounds like the instrument rather than a synth. */
  var SAMPLES = [];
  (function () {
    var data = window.NP_NOTES;
    if (!data) return;
    Object.keys(data).forEach(function (k) {
      var s = data[k];
      s.midi = parseInt(k, 10);
      s.buf = null;
      SAMPLES.push(s);
    });
    SAMPLES.sort(function (a, b) { return a.midi - b.midi; });
    if (!window.fetch) return;
    SAMPLES.forEach(function (s) {
      s.ready = fetch(s.file).then(function (r) { return r.arrayBuffer(); }).catch(function () {});
    });
  })();

  var samplesAsked = false;
  function loadSamples() {
    if (samplesAsked || !SAMPLES.length) return;
    samplesAsked = true;
    SAMPLES.forEach(function (s) {
      if (!s.ready) return;
      s.ready.then(function (buf) {
        if (!buf) return;
        var done = function (b) { if (b) s.buf = b; };
        try {
          var maybe = AC.decodeAudioData(buf.slice(0), done, function () {});
          if (maybe && maybe.then) maybe.then(done, function () {});
        } catch (e) {}
      });
    });
  }

  function nearestSample(midi) {
    var best = null, bd = 1e9;
    for (var i = 0; i < SAMPLES.length; i++) {
      var d = Math.abs(SAMPLES[i].midi - midi);
      if (d < bd) { bd = d; best = SAMPLES[i]; }
    }
    return best;
  }

  function playSample(ac, sample, f, soft) {
    var src = ac.createBufferSource();
    src.buffer = sample.buf;
    src.playbackRate.value = f / sample.hz;
    var g = ac.createGain();
    g.gain.value = (soft ? 0.34 : 0.58);
    src.connect(g);
    g.connect(master);
    if (verb) {
      var wet = ac.createGain();
      wet.gain.value = 0.10;
      g.connect(wet);
      wet.connect(verb);
    }
    var t0 = ac.currentTime + 0.002;
    src.start(t0);
    src.stop(t0 + sample.buf.duration / src.playbackRate.value + 0.05);
  }

  function audio() {
    if (!AC) {
      var Ctor = window.AudioContext || window.webkitAudioContext;
      if (!Ctor) return null;
      AC = new Ctor();
      master = AC.createGain();
      master.gain.value = 0.72;
      /* a compressor catches stacked notes, and a soft clip after it is a hard
         ceiling: nine overlapping tails can no longer reach full scale, so
         nothing turns to fizz on the loudest fields */
      var comp = AC.createDynamicsCompressor();
      comp.threshold.value = -12;
      comp.knee.value = 6;
      comp.ratio.value = 6;
      comp.attack.value = 0.006;
      comp.release.value = 0.2;
      var ceiling = AC.createWaveShaper();
      var lim = new Float32Array(2048);
      for (var q = 0; q < lim.length; q++) {
        var v = q / (lim.length - 1) * 2 - 1;
        lim[q] = Math.tanh(v * 1.6) / Math.tanh(1.6);
      }
      ceiling.curve = lim;
      ceiling.oversample = "4x";
      comp.connect(ceiling);
      ceiling.connect(AC.destination);

      /* master -> tremolo -> dry + effect sends -> limiter */
      FX = {};
      var trem = AC.createGain(); trem.gain.value = 1;
      master.connect(trem);
      var lfo = AC.createOscillator(), depth = AC.createGain();
      lfo.frequency.value = 4.5; depth.gain.value = 0;
      lfo.connect(depth); depth.connect(trem.gain); lfo.start();
      FX.trem = depth;

      var dry = AC.createGain(); dry.gain.value = 1;
      trem.connect(dry); dry.connect(comp);

      /* room */
      var rv = AC.createGain(); rv.gain.value = 0;
      var conv = AC.createConvolver();
      var rlen = Math.floor(AC.sampleRate * 2.2);
      var rbuf = AC.createBuffer(2, rlen, AC.sampleRate);
      for (var c2 = 0; c2 < 2; c2++) {
        var dd = rbuf.getChannelData(c2);
        for (var j = 0; j < rlen; j++) dd[j] = (Math.random() * 2 - 1) * Math.pow(1 - j / rlen, 3);
      }
      conv.buffer = rbuf;
      trem.connect(rv); rv.connect(conv); conv.connect(comp);
      FX.reverb = rv;

      /* delay */
      var ds = AC.createGain(); ds.gain.value = 0;
      var dl = AC.createDelay(1.0); dl.delayTime.value = 0.3;
      var fb = AC.createGain(); fb.gain.value = 0.34;
      trem.connect(ds); ds.connect(dl); dl.connect(fb); fb.connect(dl); dl.connect(comp);
      FX.delay = ds;

      /* chorus */
      var cs = AC.createGain(); cs.gain.value = 0;
      var cd = AC.createDelay(0.1); cd.delayTime.value = 0.022;
      var clfo = AC.createOscillator(), cdepth = AC.createGain();
      clfo.frequency.value = 0.55; cdepth.gain.value = 0.004;
      clfo.connect(cdepth); cdepth.connect(cd.delayTime); clfo.start();
      trem.connect(cs); cs.connect(cd); cd.connect(comp);
      FX.chorus = cs;

      /* drive */
      var drs = AC.createGain(); drs.gain.value = 0;
      var shaper = AC.createWaveShaper();
      var curve = new Float32Array(1024);
      for (var k2 = 0; k2 < curve.length; k2++) {
        var xx = k2 / (curve.length - 1) * 2 - 1;
        curve[k2] = Math.tanh(xx * 2.4);
      }
      shaper.curve = curve;
      var tone = AC.createBiquadFilter(); tone.type = "lowpass"; tone.frequency.value = 5200;
      trem.connect(drs); drs.connect(shaper); shaper.connect(tone); tone.connect(comp);
      FX.drive = drs;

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
      verbGain.gain.value = 0.3;
      verb.connect(verbGain);
      /* back into the limiter, never into master: master feeds the reverb send,
         so a return to master would regenerate the room on every pass */
      verbGain.connect(comp);
    }
    if (AC.state === "suspended") AC.resume();
    loadSamples();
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
    var f = freqOf(name);
    var midi = 69 + 12 * Math.log2(f / 440);

    var sample = nearestSample(midi);
    if (sample && sample.buf) { playSample(ac, sample, f, soft); return; }

    var t0 = ac.currentTime;
    /* low notes ring for the better part of six seconds, the top note about three */
    var tail = Math.max(2.4, 6.2 - (midi - 48) * 0.14);

    var out = ac.createGain();
    out.gain.value = 1;
    out.connect(master);
    out.connect(verb);

    /* the shell: a low-pass that closes as the note dies, plus a little body */
    var body = ac.createBiquadFilter();
    body.type = "lowpass";
    body.frequency.setValueAtTime(Math.min(9000, f * 10), t0);
    body.frequency.exponentialRampToValueAtTime(Math.max(520, f * 2.6), t0 + tail * 0.55);
    body.Q.value = 0.35;

    var warm = ac.createBiquadFilter();
    warm.type = "peaking";
    warm.frequency.value = Math.max(140, f * 1.5);
    warm.Q.value = 1.1;
    warm.gain.value = midi < 60 ? 4.5 : 2.2;

    body.connect(warm);
    warm.connect(out);

    /* the dome's partials: 1 : 2 : 3 : 4.18 : 5.43, each dying faster than the last */
    var parts = [
      [1.000, 1.00, 1.00],
      [2.001, 0.30, 0.62],
      [2.997, 0.13, 0.40],
      [4.185, 0.060, 0.26],
      [5.430, 0.030, 0.16]
    ];
    var level = (soft ? 0.5 : 1) * 0.42;

    parts.forEach(function (part) {
      var voices = part[0] === 1 ? [-1, 1] : [0];
      voices.forEach(function (detuneCents) {
        var o = ac.createOscillator();
        var g = ac.createGain();
        var life = tail * part[2];
        o.type = "sine";
        o.frequency.setValueAtTime(f * part[0] * 1.006, t0);
        o.frequency.exponentialRampToValueAtTime(f * part[0], t0 + 0.055);
        o.frequency.exponentialRampToValueAtTime(f * part[0] * 0.9992, t0 + life);
        if (detuneCents) o.detune.value = detuneCents;
        g.gain.setValueAtTime(0.0001, t0);
        g.gain.exponentialRampToValueAtTime(level * (detuneCents ? 0.5 : 1) * part[1], t0 + 0.006);
        g.gain.exponentialRampToValueAtTime(0.0001, t0 + life);
        o.connect(g);
        g.connect(body);
        o.start(t0);
        o.stop(t0 + life + 0.05);
      });
    });

    /* the finger: a very short band of noise where the hand lands */
    var tick = ac.createBufferSource();
    var buflen = Math.floor(ac.sampleRate * 0.026);
    var buf = ac.createBuffer(1, buflen, ac.sampleRate);
    var data = buf.getChannelData(0);
    for (var i = 0; i < buflen; i++) data[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / buflen, 3.2);
    tick.buffer = buf;
    var hp = ac.createBiquadFilter();
    hp.type = "bandpass";
    hp.frequency.value = Math.min(8000, f * 6);
    hp.Q.value = 0.8;
    var tg = ac.createGain();
    tg.gain.value = soft ? 0.05 : 0.085;
    tick.connect(hp); hp.connect(tg); tg.connect(out);
    tick.start(t0);
  }

  /* ---------- the pan ---------- */
  var NS = "http://www.w3.org/2000/svg";
  var CX = 300, CY = 300, RING = 196, FIELD = 39;
  /* the nine regions of the photograph itself, clockwise from the top:
     ding, then T, TR, R, BR, B, BL, L, TL (600-unit space) */
  var POS = [
    [300, 232, 54],
    [300, 95, 40], [465, 155, 44], [510, 268, 46], [455, 402, 48],
    [295, 472, 52], [125, 372, 50], [95, 237, 46], [170, 122, 42]
  ];
  /* the same nine regions on the Mini photograph */
  var POS_MINI = [
    [300, 240, 58],
    [245, 78, 40], [400, 98, 42], [490, 185, 42], [495, 335, 44],
    [355, 450, 48], [155, 415, 46], [65, 265, 46], [122, 130, 42]
  ];

  function el(tag, attrs) {
    var e = document.createElementNS(NS, tag);
    for (var k in attrs) e.setAttribute(k, attrs[k]);
    return e;
  }

  function draw() {
    var notes = currentNotes();
    host.innerHTML = "";
    var mini = state.size === "mini";
    var pos = mini ? POS_MINI : POS;
    var root = el("g", {});
    host.appendChild(root);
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
    defs.innerHTML += '<clipPath id="vpClip"><circle cx="300" cy="300" r="290"/></clipPath>';
    root.appendChild(defs);
    /* the instrument itself: NovaPans' own photograph of a Premium Handpan */
    var photo = el("image", {
      href: mini ? "assets/shop/premium/cut/mini-handpan.webp" : "assets/shop/premium/cut/gold-polished.webp",
      x: 6, y: 6, width: 588, height: 588, class: "vp-photo",
      "clip-path": "url(#vpClip)",
      preserveAspectRatio: "xMidYMid meet"
    });
    root.appendChild(photo);

    /* the ding */
    var ding = el("g", { class: "vp-field vp-ding", tabindex: "0", role: "button", "aria-label": "Ding, " + notes[0] });
    ding.appendChild(el("circle", { cx: pos[0][0], cy: pos[0][1], r: pos[0][2] + 4, class: "vp-hit" }));
    ding.appendChild(el("circle", { cx: pos[0][0], cy: pos[0][1], r: pos[0][2], class: "vp-bowl" }));
    var dt = el("text", { x: pos[0][0], y: pos[0][1] + 7, class: "vp-note", "text-anchor": "middle" });
    dt.textContent = notes[0];
    ding.appendChild(dt);
    var dn = el("text", { x: pos[0][0], y: pos[0][1] - pos[0][2] - 7, class: "vp-num", "text-anchor": "middle" });
    dn.textContent = "1";
    ding.appendChild(dn);
    root.appendChild(ding);

    /* the tone fields, all the way round */
    for (var i = 1; i < notes.length; i++) {
      var pp = pos[i] || [CX, CY, FIELD];
      var x = pp[0], y = pp[1], rad = pp[2];
      var g = el("g", { class: "vp-field", tabindex: "0", role: "button", "aria-label": notes[i] });
      g.appendChild(el("circle", { cx: x, cy: y, r: rad + 4, class: "vp-hit" }));
      g.appendChild(el("circle", { cx: x, cy: y, r: rad, class: "vp-bowl" }));
      var t = el("text", { x: x, y: y + 6, class: "vp-note", "text-anchor": "middle" });
      t.textContent = notes[i];
      g.appendChild(t);
      var tn = el("text", { x: x, y: y - rad - 7, class: "vp-num", "text-anchor": "middle" });
      tn.textContent = String(i + 1);
      g.appendChild(tn);
      g.dataset.note = notes[i];
      root.appendChild(g);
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
  var sizeBar = document.getElementById("vpSize");
  var songBtn = document.getElementById("vpSong");
  var fxBar = document.getElementById("vpFx");
  var micBtn = document.getElementById("vpMic");
  var micState = document.getElementById("vpMicState");
  var fxOn = {};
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

  function paintSizes() {
    if (!sizeBar) return;
    sizeBar.innerHTML = "";
    [["standard", "Standard"], ["mini", "Mini"]].forEach(function (o) {
      var b = document.createElement("button");
      b.type = "button";
      b.className = "chip";
      b.dataset.size = o[0];
      b.textContent = o[1];
      b.setAttribute("aria-pressed", state.size === o[0] ? "true" : "false");
      b.addEventListener("click", function () {
        state.size = o[0];
        paintSizes();
        draw();
      });
      sizeBar.appendChild(b);
    });
  }

  /* ---------- effects + audio in ---------- */
  var FX_LIST = [["reverb", "Reverb"], ["delay", "Delay"], ["chorus", "Chorus"],
                 ["drive", "Drive"], ["tremolo", "Tremolo"]];

  function applyFx() {
    if (!FX) return;
    FX.reverb.gain.value = fxOn.reverb ? 0.5 : 0;
    FX.delay.gain.value = fxOn.delay ? 0.38 : 0;
    FX.chorus.gain.value = fxOn.chorus ? 0.6 : 0;
    FX.drive.gain.value = fxOn.drive ? 0.45 : 0;
    FX.trem.gain.value = fxOn.tremolo ? 0.55 : 0;
  }

  function paintFx() {
    if (!fxBar) return;
    fxBar.innerHTML = "";
    FX_LIST.forEach(function (f) {
      var b = document.createElement("button");
      b.type = "button";
      b.className = "chip";
      b.dataset.fx = f[0];
      b.textContent = f[1];
      b.setAttribute("aria-pressed", fxOn[f[0]] ? "true" : "false");
      b.addEventListener("click", function () {
        audio();
        fxOn[f[0]] = !fxOn[f[0]];
        applyFx();
        paintFx();
      });
      fxBar.appendChild(b);
    });
  }

  var micStream = null, micGain = null;
  function micOn() {
    var ac = audio();
    if (!ac || !navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
      micState.textContent = "This browser cannot open a microphone. A recent Chrome, Safari or Firefox can.";
      return;
    }
    micState.textContent = "Asking for the microphone…";
    navigator.mediaDevices.getUserMedia({
      audio: { echoCancellation: false, noiseSuppression: false, autoGainControl: false }
    }).then(function (stream) {
      micStream = stream;
      var src = ac.createMediaStreamSource(stream);
      micGain = ac.createGain();
      micGain.gain.value = 0.9;
      src.connect(micGain);
      micGain.connect(master);
      micBtn.textContent = "Audio In — Stop The Microphone";
      micState.textContent = "Listening. Play your handpan into the microphone — the effects above apply to it too.";
    }).catch(function () {
      micState.textContent = "The microphone was blocked. Allow it for this site, then try again.";
    });
  }
  function micOff() {
    if (micStream) micStream.getTracks().forEach(function (t) { t.stop(); });
    micStream = null;
    if (micGain) { try { micGain.disconnect(); } catch (e) {} }
    micGain = null;
    micBtn.textContent = "Audio In — Use My Microphone";
    micState.textContent = "Microphone off. Use headphones so the speakers do not feed back.";
  }
  if (micBtn) {
    micBtn.addEventListener("click", function () {
      if (micStream) micOff(); else micOn();
    });
  }

  /* a short phrase in the chosen type, scale, key and frequency */
  function playSong() {
    var fields = host.querySelectorAll(".vp-field");
    var seq = [0, 2, 4, 6, 8, 6, 4, 2, 0];
    var gap = state.size === "mini" ? 240 : 300;
    seq.forEach(function (n, i) {
      setTimeout(function () { if (fields[n]) hit(fields[n]); }, i * gap);
    });
  }
  if (songBtn) songBtn.addEventListener("click", playSong);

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

  /* keys: 1 is the ding, 2 to 9 walk the ring */
  document.addEventListener("keydown", function (e) {
    if (e.target.closest && e.target.closest("input, textarea, select")) return;
    var fields = host.querySelectorAll(".vp-field");
    var n = -1;
    if (/^[1-9]$/.test(e.key)) n = parseInt(e.key, 10) - 1;
    if (n > -1 && fields[n]) { e.preventDefault(); hit(fields[n]); }
  });

  /* decode the real notes up front, while the page settles; the first
     tap then has the instrument ready instead of a synth stand-in */
  try { audio(); } catch (e) {}

  paintChips();
  paintSizes();
  paintFx();
  paintKeys();
  draw();
  paintHead();
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
  else boot();
})();
