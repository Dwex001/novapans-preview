/* ============================================================
   NovaPans chat — the store behind the bubble and the Master inbox.
   Two modes, one interface:
     demo  — everything lives in this browser (localStorage), the
             tabs talk to each other through storage events. This is
             what runs on the static preview.
     live  — the same interface over HTTP, against chat-server.js.
   Every method returns a promise, so callers do not care which one.
   ============================================================ */
(function () {
  "use strict";

  var KEY = "npchat.v1";
  var ME_KEY = "npchat.v1.me";
  var SESSION_KEY = "npchat.v1.session";
  var PIN = "handpan";
  var API = null;               // "" for same origin, or a full base URL
  var mode = "demo";
  var listeners = [];
  var lastPing = 0;

  /* ------------------------------------------------------------ helpers */
  function nowISO() { return new Date().toISOString(); }

  var activeMs = 0, lastTick = Date.now();
  setInterval(function () {
    var n = Date.now();
    if (!document.hidden) activeMs += Math.min(n - lastTick, 5000);
    lastTick = n;
  }, 1000);
  function takeSeconds() { var s = Math.round(activeMs / 1000); activeMs = 0; return s; }
  function uid(p) { return p + Math.random().toString(36).slice(2, 10); }
  function clone(v) { return JSON.parse(JSON.stringify(v)); }
  function emit() { listeners.forEach(function (fn) { try { fn(mode); } catch (e) {} }); }

  var bootPromise = null;
  function boot() {
    if (bootPromise) return bootPromise;
    if (window.NP_CHAT_API !== undefined) {
      API = window.NP_CHAT_API;
      mode = API === null ? "demo" : "live";
    } else if (/github\.io$/.test(location.hostname) || location.protocol === "file:") {
      mode = "demo";
    } else {
      API = "";
      mode = "live";
    }
    if (mode === "live") {
      bootPromise = fetch(API + "/api/chat/health").then(function (r) { return r.json(); })
        .then(function (j) { if (!j || !j.ok) { mode = "demo"; } })
        .catch(function () { mode = "demo"; });
    } else {
      bootPromise = Promise.resolve("demo");
    }
    return bootPromise;
  }

  /* ------------------------------------------------------------ demo store */
  function load() {
    var raw;
    try { raw = localStorage.getItem(KEY); } catch (e) { raw = null; }
    var data = null;
    if (raw) { try { data = JSON.parse(raw); } catch (e) { data = null; } }
    if (!data || !data.threads) { data = { threads: {}, seeded: false }; }
    return data;
  }
  function save(data) {
    try { localStorage.setItem(KEY, JSON.stringify(data)); } catch (e) {}
  }
  function me() {
    var m = null;
    try { m = JSON.parse(localStorage.getItem(ME_KEY) || "null"); } catch (e) {}
    if (!m || !m.id) {
      m = { id: uid("v-"), first: nowISO(), name: "", email: "" };
      try { localStorage.setItem(ME_KEY, JSON.stringify(m)); } catch (e) {}
    }
    return m;
  }
  function saveMe(m) { try { localStorage.setItem(ME_KEY, JSON.stringify(m)); } catch (e) {} }

  function blankThread(id, name) {
    return {
      id: id, name: name || "", email: "",
      firstSeen: nowISO(), lastSeen: nowISO(), visits: 1,
      pages: [], tags: [], messages: [],
      masterReadAt: nowISO(), visitorReadAt: nowISO(),
      sample: false, source: "site"
    };
  }

  /* four conversations so the inbox is not empty on first open.
     Facts match the site: from $859, 2-3 weeks production, free
     worldwide shipping, 9 or 12 notes, 432 / 440 Hz, order NP-1842. */
  function seed(data) {
    if (data.seeded) return data;
    var t = Date.now();
    var H = 3600 * 1000, D = 24 * H, M = 60 * 1000;
    function at(ms) { return new Date(t - ms).toISOString(); }
    function mk(id, o) {
      var th = blankThread(id, o.name);
      th.email = o.email || "";
      th.tags = o.tags || [];
      th.visits = o.visits || 1;
      th.firstSeen = o.firstSeen || at(9 * D);
      th.lastSeen = o.lastSeen || at(4 * M);
      th.pages = o.pages || [];
      th.sample = true;
      th.messages = (o.messages || []).map(function (m, i) {
        return { id: "seed-" + id + "-" + i, from: m[0], body: m[1], at: m[2] };
      });
      th.masterReadAt = o.masterReadAt || at(4 * M);
      th.visitorReadAt = o.visitorReadAt || o.lastSeen || at(4 * M);
      return th;
    }

    data.threads["v-maya"] = mk("v-maya", {
      name: "Maya R.", email: "maya.reyes@example.com", visits: 6,
      tags: ["customer"], firstSeen: at(23 * D), lastSeen: at(11 * M),
      pages: [
        { path: "orders.html?order=NP-1842", at: at(12 * M) },
        { path: "product.html", at: at(22 * D) },
        { path: "learn.html", at: at(9 * D) }
      ],
      messages: [
        ["v", "Hi! I ordered a Premium Handpan in D Hijaz on the 26th — order NP-1842. Could you tell me where it is?", at(2 * D + 40 * M)],
        ["m", "Hi Maya — it went into the workshop on the 5th and the tuning has started. A Premium Handpan takes 2–3 weeks from payment, so it should ship within the week. You can follow each stage on Track An Order with NP-1842.", at(2 * D + 12 * M)],
        ["v", "Perfect, and does the soft case arrive with it?", at(2 * H)],
        ["m", "It does — softcase, stand, stool and a cloth are all in the box. The piezo mic is the only extra.", at(95 * M)],
        ["v", "Great. One last thing: is the D Hijaz comfortable for a total beginner, or should I have gone with D Kurd?", at(11 * M)]
      ],
      masterReadAt: at(4 * H)
    });

    data.threads["v-tom"] = mk("v-tom", {
      name: "Tom H.", email: "t.harris@example.com", visits: 2,
      tags: ["lead"], firstSeen: at(4 * D), lastSeen: at(52 * M),
      pages: [
        { path: "choose.html", at: at(55 * M) },
        { path: "product.html?model=g4", at: at(3 * D) }
      ],
      messages: [
        ["v", "I've never played an instrument. Is a nine-note handpan limiting, or should I pay more for twelve?", at(3 * D)],
        ["m", "Nine notes is the classic place to start — every course in Learn is written for a nine-note pan, so nothing is missing while you learn. Twelve adds three low notes for the pieces that need them; almost nobody regrets starting at nine.", at(3 * D + 5 * H)],
        ["v", "That helps. And is there any difference in tone between the Starter and the Premium, or only size?", at(52 * M)]
      ],
      masterReadAt: at(3 * D + 4 * H)
    });

    data.threads["v-ines"] = mk("v-ines", {
      name: "Ines B.", email: "", visits: 3,
      tags: [], firstSeen: at(11 * D), lastSeen: at(3 * H),
      pages: [
        { path: "learn.html", at: at(3 * H) },
        { path: "play.html", at: at(3 * H + 6 * M) }
      ],
      messages: [
        ["v", "Does the app work offline? I practise on a train with no signal.", at(3 * H)]
      ],
      masterReadAt: at(1 * D)
    });

    data.threads["v-jonas"] = mk("v-jonas", {
      name: "", email: "", visits: 1, tags: [], firstSeen: at(6 * M), lastSeen: at(1 * M),
      pages: [
        { path: "shop.html", at: at(6 * M) },
        { path: "product.html", at: at(3 * M) },
        { path: "accessories.html", at: at(1 * M) }
      ],
      messages: [],
      masterReadAt: at(1 * M)
    });

    data.seeded = true;
    return data;
  }

  function visitorUnread(th) {
    if (!th) return 0;
    return th.messages.filter(function (m) {
      return m.from === "m" && (!th.visitorReadAt || m.at > th.visitorReadAt);
    }).length;
  }
  function masterUnread(th) {
    return th.messages.filter(function (m) {
      return m.from === "v" && (!th.masterReadAt || m.at > th.masterReadAt);
    }).length;
  }

  /* ------------------------------------------------------------ live store */
  function api(path, opts) {
    opts = opts || {};
    opts.headers = Object.assign({ "Content-Type": "application/json" }, opts.headers || {});
    return fetch(API + path, opts).then(function (r) {
      if (!r.ok) throw new Error("chat " + r.status);
      return r.json();
    });
  }
  function masterHeaders(pin) { return { "x-np-master": pin || PIN }; }

  /* ------------------------------------------------------------ the interface */
  var NPCHAT = {
    mode: function () { return mode; },
    PIN: PIN,

    ready: function () { return boot(); },

    init: function () {
      return boot().then(function () {
        if (mode === "demo") {
          var d = load();
          if (!d.seeded) { save(seed(d)); }
        }
        return mode;
      });
    },

    onChange: function (fn) {
      listeners.push(fn);
      return function () { listeners = listeners.filter(function (f) { return f !== fn; }); };
    },

    /* -------- visitor -------- */
    touch: function (pagePath) {
      lastPing = Date.now();
      var m = me();
      var fresh = false;
      try {
        if (!sessionStorage.getItem(SESSION_KEY)) { sessionStorage.setItem(SESSION_KEY, "1"); fresh = true; }
      } catch (e) { fresh = true; }
      if (mode === "demo") {
        var d = seed(load());
        var th = d.threads[m.id];
        var brandNew = !th;
        if (brandNew) {
          th = blankThread(m.id, m.name);
          th.email = m.email || "";
          d.threads[m.id] = th;
        }
        if (fresh && !brandNew) th.visits = (th.visits || 1) + 1;
        th.seconds = (th.seconds || 0) + takeSeconds();
        if (typeof window.NP_CART === "number") {
          th.cart = window.NP_CART;
          th.peakCart = Math.max(th.peakCart || 0, th.cart);
        }
        th.lastSeen = nowISO();
        if (pagePath) {
          var last = th.pages[th.pages.length - 1];
          if (!last || last.path !== pagePath) th.pages.push({ path: pagePath, at: nowISO() });
          th.pages = th.pages.slice(-24);
        }
        save(d);
        return Promise.resolve(clone(th));
      }
      return api("/api/chat/hello", {
        method: "POST",
        body: JSON.stringify({
          visitor: m.id, page: pagePath, name: m.name, email: m.email, visit: fresh,
          seconds: takeSeconds(),
          cart: typeof window.NP_CART === "number" ? window.NP_CART : undefined
        })
      }).then(function (j) {
        if (j.visitor && j.visitor.id && j.visitor.id !== m.id) {
          m.id = j.visitor.id; saveMe(m);
        }
        return j.thread;
      });
    },

    /* a light heartbeat so the Master can see who is reading right now */
    ping: function (pagePath) {
      if (Date.now() - lastPing < 20000) return Promise.resolve(null);
      return NPCHAT.touch(pagePath);
    },

    me: me,

    setName: function (name, email) {
      var m = me();
      m.name = (name || "").trim().slice(0, 60);
      if (email !== undefined) m.email = (email || "").trim().slice(0, 80);
      saveMe(m);
      if (mode === "demo") {
        var d = seed(load());
        var th = d.threads[m.id] || (d.threads[m.id] = blankThread(m.id));
        th.name = m.name; th.email = m.email || th.email;
        save(d);
        emit();
        return Promise.resolve(clone(th));
      }
      return api("/api/chat/hello", {
        method: "POST",
        body: JSON.stringify({ visitor: m.id, name: m.name, email: m.email })
      });
    },

    thread: function () {
      var m = me();
      if (mode === "demo") {
        var d = seed(load());
        return Promise.resolve(clone(d.threads[m.id] || blankThread(m.id)));
      }
      return api("/api/chat/pull?visitor=" + encodeURIComponent(m.id) + "&since=")
        .then(function (j) { return j.thread; });
    },

    pull: function (since) {
      var m = me();
      if (mode === "demo") return NPCHAT.thread();
      return api("/api/chat/pull?visitor=" + encodeURIComponent(m.id) + "&since=" + encodeURIComponent(since || ""))
        .then(function (j) { return j.thread; });
    },

    send: function (text) {
      text = (text || "").trim();
      if (!text) return Promise.reject(new Error("empty"));
      var m = me();
      if (mode === "demo") {
        var d = seed(load());
        var th = d.threads[m.id] || (d.threads[m.id] = blankThread(m.id, m.name));
        th.messages.push({ id: uid("m-"), from: "v", body: text, at: nowISO() });
        th.lastSeen = nowISO();
        save(d);
        emit();
        return Promise.resolve(clone(th));
      }
      return api("/api/chat/say", {
        method: "POST",
        body: JSON.stringify({ visitor: m.id, body: text, name: m.name })
      }).then(function (j) { return j.thread; });
    },

    seenByVisitor: function () {
      var m = me();
      if (mode === "demo") {
        var d = seed(load());
        var th = d.threads[m.id];
        if (th) { th.visitorReadAt = nowISO(); save(d); }
        return Promise.resolve();
      }
      return api("/api/chat/seen", {
        method: "POST", body: JSON.stringify({ visitor: m.id, who: "visitor" })
      }).catch(function () {});
    },

    unreadForVisitor: function (th) { return visitorUnread(th); },

    /* -------- master -------- */
    login: function (pin) {
      if (mode === "demo") {
        return Promise.resolve(pin === PIN);
      }
      return api("/api/chat/master/login", { method: "POST", body: JSON.stringify({ pin: pin }) })
        .then(function (j) { return !!j.ok; }).catch(function () { return false; });
    },

    threads: function (pin) {
      if (mode === "demo") {
        var d = seed(load());
        return Promise.resolve(Object.keys(d.threads).map(function (k) {
          var th = d.threads[k];
          var c = clone(th);
          c.unread = masterUnread(th);
          c.online = Date.now() - new Date(th.lastSeen).getTime() < 90000;
          c.preview = th.messages.length ? th.messages[th.messages.length - 1] : null;
          c.hay = th.messages.map(function (m) { return m.body; }).join(" ").toLowerCase();
          delete c.messages;
          return c;
        }).sort(function (a, b) {
          return new Date(b.lastSeen) - new Date(a.lastSeen);
        }));
      }
      return api("/api/chat/master/list", { headers: masterHeaders(pin) }).then(function (j) { return j.threads; });
    },

    threadFor: function (id, pin) {
      if (mode === "demo") {
        var d = seed(load());
        return Promise.resolve(d.threads[id] ? clone(d.threads[id]) : null);
      }
      return api("/api/chat/master/thread?id=" + encodeURIComponent(id), { headers: masterHeaders(pin) })
        .then(function (j) { return j.thread; });
    },

    reply: function (id, text, pin) {
      text = (text || "").trim();
      if (!text) return Promise.reject(new Error("empty"));
      if (mode === "demo") {
        var d = seed(load());
        var th = d.threads[id];
        if (!th) return Promise.reject(new Error("no thread"));
        var msg = { id: uid("m-"), from: "m", body: text, at: nowISO() };
        th.messages.push(msg);
        th.masterReadAt = nowISO();
        th.sample = false;
        save(d);
        emit();
        return Promise.resolve(clone(msg));
      }
      return api("/api/chat/master/reply", {
        method: "POST", headers: masterHeaders(pin),
        body: JSON.stringify({ id: id, body: text })
      }).then(function (j) { return j.message; });
    },

    markRead: function (id, pin) {
      if (mode === "demo") {
        var d = seed(load());
        var th = d.threads[id];
        if (th) { th.masterReadAt = nowISO(); save(d); }
        return Promise.resolve();
      }
      return api("/api/chat/master/seen", {
        method: "POST", headers: masterHeaders(pin), body: JSON.stringify({ id: id })
      }).catch(function () {});
    },

    tag: function (id, tag, on, pin) {
      if (mode === "demo") {
        var d = seed(load());
        var th = d.threads[id];
        if (th) {
          th.tags = th.tags || [];
          var i = th.tags.indexOf(tag);
          if (on && i < 0) th.tags.push(tag);
          if (!on && i >= 0) th.tags.splice(i, 1);
          save(d);
          emit();
        }
        return Promise.resolve();
      }
      return api("/api/chat/master/tag", {
        method: "POST", headers: masterHeaders(pin),
        body: JSON.stringify({ id: id, tag: tag, on: !!on })
      });
    },

    /* -------- shared formatting -------- */
    fmtTime: function (iso) {
      var d = new Date(iso);
      return d.toLocaleTimeString([], { hour: "numeric", minute: "2-digit" });
    },
    fmtDay: function (iso) {
      var d = new Date(iso), n = new Date();
      var day = function (x) { return new Date(x.getFullYear(), x.getMonth(), x.getDate()).getTime(); };
      var diff = Math.round((day(n) - day(d)) / 86400000);
      if (diff === 0) return "Today";
      if (diff === 1) return "Yesterday";
      if (diff < 7) return d.toLocaleDateString([], { weekday: "long" });
      return d.toLocaleDateString([], { day: "numeric", month: "short" });
    },
    fmtWhen: function (iso) {
      var d = new Date(iso), n = Date.now() - d.getTime();
      if (n < 60000) return "Just now";
      if (n < 3600000) return Math.round(n / 60000) + "m ago";
      if (n < 86400000) return Math.round(n / 3600000) + "h ago";
      if (n < 7 * 86400000) return Math.round(n / 86400000) + "d ago";
      return d.toLocaleDateString([], { day: "numeric", month: "short" });
    },
    fmtList: function (iso) {
      var d = new Date(iso), now = new Date();
      var sameDay = d.toDateString() === now.toDateString();
      if (sameDay) return d.toLocaleTimeString([], { hour: "numeric", minute: "2-digit" });
      if (now - d < 6 * 86400000) return d.toLocaleDateString([], { weekday: "short" });
      return d.toLocaleDateString([], { day: "numeric", month: "short" });
    },
    initials: function (name, id) {
      if (name && name.trim()) {
        var parts = name.trim().split(/\s+/);
        return (parts[0][0] + (parts[1] ? parts[1][0] : "")).toUpperCase();
      }
      return (id || "?").replace(/^v-/, "").replace(/[^a-z0-9]/gi, "").slice(0, 2).toUpperCase();
    },
    displayName: function (th) {
      if (th.name && th.name.trim()) return th.name;
      return "Visitor " + (th.id || "").replace(/^v-/, "").replace(/[^a-z0-9]/gi, "").slice(0, 4).toUpperCase();
    },
    avatar: function (id) {
      var h = 0, s = (id || "x");
      for (var i = 0; i < s.length; i++) h = (h * 31 + s.charCodeAt(i)) % 360;
      return { a: "hsl(" + h + " 62% 74%)", b: "hsl(" + ((h + 24) % 360) + " 58% 56%)" };
    }
  };

  /* the tabs hear each other: a message typed on one page shows up on the other */
  window.addEventListener("storage", function (e) {
    if (e.key === KEY) emit();
  });

  NPCHAT.init().then(function () { emit(); });

  window.NPCHAT = NPCHAT;
})();
