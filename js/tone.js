/* NovaPans mock — a small handpan-ish tone engine (Web Audio, synthesised).
   Real recordings replace this on the live store; the interaction is the point. */
(function () {
  var ctx = null, master = null, wet = null, timers = [], playing = false;
  var SEMI = { C: 0, D: 2, E: 4, F: 5, G: 7, A: 9, B: 11 };

  function midiOf(name) {
    var m = /^([A-G])([#b]?)(-?\d)$/.exec(name);
    if (!m) return 69;
    var pc = SEMI[m[1]] + (m[2] === "#" ? 1 : m[2] === "b" ? -1 : 0);
    return 12 * (parseInt(m[3], 10) + 1) + pc;
  }

  function ensure() {
    if (ctx) return ctx;
    var AC = window.AudioContext || window.webkitAudioContext;
    if (!AC) return null;
    ctx = new AC();
    master = ctx.createGain();
    master.gain.value = 0.85;

    // a soft room so the notes do not sound dry
    var len = Math.floor(ctx.sampleRate * 2.6);
    var imp = ctx.createBuffer(2, len, ctx.sampleRate);
    for (var c = 0; c < 2; c++) {
      var d = imp.getChannelData(c);
      for (var i = 0; i < len; i++) {
        d[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / len, 2.6);
      }
    }
    var conv = ctx.createConvolver();
    conv.buffer = imp;
    wet = ctx.createGain();
    wet.gain.value = 0.3;
    conv.connect(wet);
    wet.connect(master);
    master.connect(ctx.destination);
    return ctx;
  }

  function voice(freq, when, gain) {
    var t = when;
    var g = ctx.createGain();
    g.connect(master);
    var send = ctx.createGain();
    send.gain.value = 0.55;
    g.connect(send);
    send.connect(wet);

    // partials of a struck steel pan: fundamental plus a metallic stack
    var parts = [
      { r: 1, a: 0.48, d: 4.3, type: "sine" },
      { r: 1.5, a: 0.11, d: 3.2, type: "sine" },
      { r: 2, a: 0.21, d: 2.7, type: "sine" },
      { r: 2.99, a: 0.08, d: 1.7, type: "sine" },
      { r: 4.11, a: 0.03, d: 1.1, type: "triangle" }
    ];
    parts.forEach(function (p) {
      var o = ctx.createOscillator();
      var pg = ctx.createGain();
      o.type = p.type;
      o.frequency.value = freq * p.r;
      o.detune.value = (Math.random() - 0.5) * 6;
      pg.gain.setValueAtTime(0.0001, t);
      pg.gain.exponentialRampToValueAtTime(p.a * gain, t + 0.006);
      pg.gain.exponentialRampToValueAtTime(0.0001, t + p.d);
      o.connect(pg);
      pg.connect(g);
      o.start(t);
      o.stop(t + p.d + 0.05);
    });

    // the mallet touch
    var nlen = Math.floor(ctx.sampleRate * 0.05);
    var nb = ctx.createBuffer(1, nlen, ctx.sampleRate);
    var nd = nb.getChannelData(0);
    for (var i = 0; i < nlen; i++) nd[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / nlen, 3);
    var ns = ctx.createBufferSource();
    ns.buffer = nb;
    var bp = ctx.createBiquadFilter();
    bp.type = "bandpass";
    bp.frequency.value = Math.min(9000, freq * 7);
    bp.Q.value = 1.1;
    var ng = ctx.createGain();
    ng.gain.value = 0.09 * gain;
    ns.connect(bp); bp.connect(ng); ng.connect(g);
    ns.start(t);
  }

  var scales = {
    "d-kurd": {
      label: "D Kurd",
      sub: "bright, forgiving, the classic first pan",
      notes: ["D3", "A3", "Bb3", "C4", "D4", "E4", "F4", "G4", "A4"]
    },
    "d-hijaz": {
      label: "D Hijaz",
      sub: "eastern colour, the most requested premium tuning",
      notes: ["D3", "A3", "Bb3", "C#4", "D4", "E4", "F4", "G4", "A4"]
    },
    "c-sabye": {
      label: "C Sabye",
      sub: "warm and unhurried, good for slow playing",
      notes: ["C3", "G3", "Bb3", "C4", "D4", "Eb4", "F4", "G4", "Bb4"]
    },
    "b-minor": {
      label: "B Natural Minor",
      sub: "deep and even, the lowest voice in the range",
      notes: ["B2", "F#3", "G3", "A3", "B3", "C#4", "D4", "E4", "F#4"]
    }
  };


  function noteHz(name, tuning) {
    return (tuning || 440) * Math.pow(2, (midiOf(name) - 69) / 12);
  }

  function stopAll() {
    timers.forEach(clearTimeout);
    timers = [];
    playing = false;
  }

  function playScale(id, opts) {
    opts = opts || {};
    if (!ensure()) return false;
    if (ctx.state === "suspended") ctx.resume();
    stopAll();
    var sc = scales[id] || scales["d-kurd"];
    var names = (opts.notes && opts.notes.length) ? opts.notes : sc.notes;
    var tuning = opts.tuning || 440;
    var gap = opts.gap || 215;
    var start = ctx.currentTime + 0.06;
    playing = true;
    if (opts.onStart) opts.onStart(sc, playing);
    names.forEach(function (n, i) {
      voice(noteHz(n, tuning), start + i * gap / 1000, 0.9);
      timers.push(setTimeout(function () {
        if (opts.onNote) opts.onNote(i, sc);
        if (i === names.length - 1 && opts.onEnd) {
          playing = false;
          opts.onEnd(sc);
        }
      }, 60 + i * gap));
    });
    return true;
  }

  function playNote(index, id, opts) {
    opts = opts || {};
    if (!ensure()) return false;
    if (ctx.state === "suspended") ctx.resume();
    var sc = scales[id] || scales["d-kurd"];
    var n = sc.notes[index];
    if (!n) return false;
    voice(noteHz(n, opts.tuning || 440), ctx.currentTime + 0.02, 1);
    if (opts.onNote) opts.onNote(index, sc);
    return true;
  }

  window.Pan = {
    scales: scales,
    playScale: playScale,
    playNote: playNote,
    stop: stopAll,
    noteHz: noteHz,
    isPlaying: function () { return playing; }
  };
})();
