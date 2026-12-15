/* ============================================================
   NovaPans — the Master's inbox (portal.html).
   One thread per visitor. Reply here and it lands on their page.
   ============================================================ */
(function () {
  "use strict";

  var S = window.NPCHAT;
  var PIN_KEY = "npchat.v1.pin";
  /* embedded inside the Master portal: the portal gate has already run */
  var EMBED = window.NPP_EMBED === true;

  var gate = document.getElementById("gate");
  var app = document.getElementById("app");
  var gateForm = document.getElementById("gateForm");
  var pinInput = document.getElementById("pin");
  var gateErr = document.getElementById("gateErr");

  var listEl = document.getElementById("list");
  var searchEl = document.getElementById("search");
  var headName = document.getElementById("headName");
  var headMeta = document.getElementById("headMeta");
  var headAv = document.getElementById("headAv");
  var headTags = document.getElementById("headTags");
  var threadEl = document.getElementById("thread");
  var compose = document.getElementById("compose");
  var quickEl = document.getElementById("quick");
  var replyEl = document.getElementById("reply");
  var sendBtn = document.getElementById("sendBtn");
  var sendNote = document.getElementById("sendNote");
  var toastEl = document.getElementById("toast");
  var backBtn = document.getElementById("backBtn");

  var state = { pin: "", threads: [], id: null, thread: null, summary: null, filter: "all", query: "", lastVisitorCount: 0, busy: false };

  /* ------------------------------------------------------------ small helpers */
  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text != null) n.textContent = text;
    return n;
  }
  var toastTimer = null;
  function toast(text) {
    toastEl.textContent = text;
    toastEl.classList.add("show");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { toastEl.classList.remove("show"); }, 2600);
  }
  function dayKey(iso) { var d = new Date(iso); return d.getFullYear() + "-" + d.getMonth() + "-" + d.getDate(); }
  function shortDate(iso) { var d = new Date(iso); if (isNaN(d.getTime())) return String(iso || ""); var p = function (n) { return (n < 10 ? "0" : "") + n; }; return p(d.getDate()) + "-" + p(d.getMonth() + 1) + "-" + d.getFullYear(); }

  /* ------------------------------------------------------------ gate */
  function tryEnter(pin) {
    return S.login(pin).then(function (ok) {
      if (!ok) { if (gateErr) gateErr.textContent = "That passcode is not right."; return false; }
      state.pin = pin;
      try { sessionStorage.setItem(PIN_KEY, pin); } catch (e) {}
      if (gate) gate.hidden = true;
      if (app) app.hidden = false;
      sendNote.textContent = S.mode() === "demo"
        ? "Preview: conversations are stored in this browser"
        : "Live: replies reach the visitor's page";
      refreshList(true).then(function () {
        if (state.threads.length && window.innerWidth > 900) select(state.threads[0].id);
      });
      return true;
    });
  }

  if (gateForm) gateForm.addEventListener("submit", function (e) {
    e.preventDefault();
    gateErr.textContent = "";
    tryEnter(pinInput.value.trim().toLowerCase()).then(function (ok) {
      if (!ok) pinInput.select();
    });
  });

  /* ------------------------------------------------------------ the list */
  function minsOn(t) { return Math.round((t.seconds || 0) / 60); }
  function itemsInBag(t) { return t.cart || 0; }
  function ordersOf(t) { return t.orders || 0; }
  function rankScore(t) { return ordersOf(t) * 10000 + itemsInBag(t) * 100 + minsOn(t); }
  function statsLine(t) {
    var m = minsOn(t);
    var bits = [m < 1 ? "under a minute on site" : m + (m === 1 ? " minute" : " minutes") + " on site"];
    if (itemsInBag(t)) bits.push(itemsInBag(t) + (itemsInBag(t) === 1 ? " item" : " items") + " in the bag");
    bits.push(ordersOf(t) ? ordersOf(t) + (ordersOf(t) === 1 ? " order" : " orders") : "no orders yet");
    return bits.join(" · ");
  }

  function matches(t) {
    if (state.filter === "unread" && !(t.unread > 0)) return false;
    if (state.filter === "returning" && !(t.visits > 1)) return false;
    if (state.filter === "live" && !t.online) return false;
    var q = state.query.trim().toLowerCase();
    if (!q) return true;
    var hay = (t.name + " " + t.id + " " + (t.hay || "") + " " + (t.pages || []).map(function (p) { return p.path; }).join(" ")).toLowerCase();
    return hay.indexOf(q) >= 0;
  }

  function rowFor(t) {
    var row = el("button", "npp-row" + (t.id === state.id ? " is-active" : ""));
    row.type = "button";
    row.setAttribute("role", "listitem");
    row.dataset.id = t.id;

    var av = el("span", "npp-av", state.filter === "ranked" ? "#" + (state.threads.slice().sort(function (a, b) { return rankScore(b) - rankScore(a); }).indexOf(t) + 1) : S.initials(t.name, t.id));
    var c = S.avatar(t.id);
    av.style.setProperty("--av-a", c.a);
    av.style.setProperty("--av-b", c.b);

    var mid = el("span", "npp-mid");
    var name = el("span", "npp-name");
    name.appendChild(document.createTextNode(S.displayName(t)));
    if ((t.tags || []).indexOf("customer") >= 0) name.appendChild(el("span", "npp-tag cust", "Customer"));
    else if (t.visits > 1) name.appendChild(el("span", "npp-tag", "Returning"));
    mid.appendChild(name);

    var snip = el("span", "npp-snip");
    if (t.preview) {
      if (t.preview.from === "m") {
        snip.appendChild(el("i", null, "You: "));
      }
      snip.appendChild(document.createTextNode(t.preview.body));
    } else {
      var lastPage = (t.pages && t.pages.length) ? t.pages[t.pages.length - 1].path.split("?")[0] : "the site";
      snip.appendChild(document.createTextNode((t.online ? "Reading " : "Last looked at ") + lastPage + " — no messages yet"));
    }
    mid.appendChild(snip);
    mid.appendChild(el("span", "npp-stats", statsLine(t)));

    var side = el("span", "npp-side");
    side.appendChild(el("span", "npp-time", S.fmtList(t.lastSeen)));
    if (t.unread > 0) side.appendChild(el("span", "npp-unread", String(t.unread)));
    else if (t.online) side.appendChild(el("span", "npp-online"));

    row.appendChild(av);
    row.appendChild(mid);
    row.appendChild(side);
    row.addEventListener("click", function () { select(t.id); });
    return row;
  }

  function renderList() {
    listEl.innerHTML = "";
    var shown = state.threads.filter(matches);
    if (state.filter === "ranked") {
      shown = shown.slice().sort(function (a, b) { return rankScore(b) - rankScore(a); });
    }
    var counts = {
      all: state.threads.length,
      unread: state.threads.filter(function (t) { return t.unread > 0; }).length,
      returning: state.threads.filter(function (t) { return t.visits > 1; }).length,
      live: state.threads.filter(function (t) { return t.online; }).length
    };
    document.getElementById("cAll").textContent = counts.all;
    document.getElementById("cUnread").textContent = counts.unread;
    document.getElementById("cReturning").textContent = counts.returning;
    document.getElementById("cLive").textContent = counts.live;
    var rankEl = document.getElementById("cRank");
    if (rankEl) rankEl.textContent = counts.all;

    if (!shown.length) {
      listEl.appendChild(el("div", "npp-list-empty", state.query
        ? "Nothing matches “" + state.query + "”."
        : state.filter === "unread" ? "Nothing unread — every visitor has an answer."
        : state.filter === "live" ? "Nobody on the site right now."
        : "No conversations yet."));
      return;
    }
    shown.forEach(function (t) { listEl.appendChild(rowFor(t)); });
  }

  /* ------------------------------------------------------------ one thread */
  function renderHead(t) {
    if (!t) {
      headName.textContent = "Nobody selected";
      headMeta.innerHTML = "<span>Pick a conversation on the left</span>";
      headAv.textContent = "?";
      headAv.style.removeProperty("--av-a");
      headAv.style.removeProperty("--av-b");
      headTags.innerHTML = "";
      return;
    }
    headName.textContent = S.displayName(t);
    headAv.textContent = S.initials(t.name, t.id);
    var c = S.avatar(t.id);
    headAv.style.setProperty("--av-a", c.a);
    headAv.style.setProperty("--av-b", c.b);

    var meta = [];
    meta.push(t.name ? "Visitor " + String(t.id).replace(/[^a-z0-9]/gi, "").slice(-4).toUpperCase() : "Not signed in");
    meta.push(t.visits + (t.visits === 1 ? " visit" : " visits"));
    meta.push(minsOn(t) < 1 ? "under a minute on site" : minsOn(t) + " min on site");
    if (itemsInBag(t)) meta.push(itemsInBag(t) + " in the bag right now");
    meta.push(ordersOf(t) ? ordersOf(t) + " orders placed" : "no orders yet");
    meta.push("First seen " + shortDate(t.firstSeen));
    if (t.online) {
      var lastPage = t.pages && t.pages.length ? t.pages[t.pages.length - 1].path.split("?")[0] : "the site";
      meta.push("Reading " + lastPage + " now");
    } else {
      meta.push("Last seen " + S.fmtWhen(t.lastSeen));
    }
    if (t.email) meta.push(t.email);
    headMeta.innerHTML = "";
    meta.forEach(function (m) { headMeta.appendChild(el("span", null, m)); });
    if (t.online) headMeta.appendChild(el("span", "npp-live", "On site"));

    headTags.innerHTML = "";
    (t.tags || []).forEach(function (tag) {
      var chip = el("span", "npp-tagchip " + (tag === "customer" ? "cust" : tag === "lead" ? "lead" : ""));
      chip.appendChild(document.createTextNode(tag));
      var x = el("button", null, "×");
      x.type = "button";
      x.setAttribute("aria-label", "Remove tag " + tag);
      x.addEventListener("click", function () {
        S.tag(t.id, tag, false, state.pin).then(function () { refreshList(true); });
      });
      chip.appendChild(x);
      headTags.appendChild(chip);
    });
    [["lead", "Lead"], ["customer", "Customer"]].forEach(function (pair) {
      if ((t.tags || []).indexOf(pair[0]) >= 0) return;
      var add = el("button", "npp-tagadd", "+ " + pair[1]);
      add.type = "button";
      add.addEventListener("click", function () {
        S.tag(t.id, pair[0], true, state.pin).then(function () { refreshList(true); });
      });
      headTags.appendChild(add);
    });
  }

  function renderThread(scroll) {
    var t = state.thread;
    threadEl.innerHTML = "";
    if (!t) {
      var empty = el("div", "npp-empty");
      empty.appendChild(el("b", null, "Every visitor has a thread."));
      empty.appendChild(el("p", null, "Choose one on the left. New messages arrive here while the inbox is open."));
      threadEl.appendChild(empty);
      return;
    }

    var ctx = el("div", "npp-ctx");
    ctx.innerHTML = "";
    var lastPath = t.pages && t.pages.length ? t.pages[t.pages.length - 1].path : "the site";
    ctx.appendChild(document.createTextNode("Came in from "));
    ctx.appendChild(el("b", null, "novapans.com/" + (lastPath.indexOf("?") === 0 ? "" : lastPath)));
    ctx.appendChild(document.createTextNode(" · " + (t.pages ? t.pages.length : 0) + " page" + (t.pages && t.pages.length === 1 ? "" : "s") + " this session · " + t.visits + (t.visits === 1 ? " visit" : " visits") + " since " + shortDate(t.firstSeen) + "."));
    threadEl.appendChild(ctx);

    if (!t.messages.length) {
      var intro = el("div", "npp-msg sys", "No messages yet. You can write first — it shows up on their page as a chat from NovaPans.");
      threadEl.appendChild(intro);
    }

    var lastDay = "";
    t.messages.forEach(function (m) {
      var k = dayKey(m.at);
      if (k !== lastDay) {
        threadEl.appendChild(el("div", "npch-day", S.fmtDay(m.at)));
        lastDay = k;
      }
      var row = el("div", "npp-msg " + (m.from === "m" ? "from-m" : "from-v"));
      row.appendChild(document.createTextNode(m.body));
      var time = el("time", null, S.fmtTime(m.at));
      time.dateTime = m.at;
      row.appendChild(time);
      threadEl.appendChild(row);
    });

    if (scroll) threadEl.scrollTop = threadEl.scrollHeight;
  }

  /* ------------------------------------------------------------ actions */
  function refreshList(silent) {
    return S.threads(state.pin).then(function (list) {
      var visitorMsgs = 0;
      list.forEach(function (t) { if (t.unread > 0) visitorMsgs += 1; });
      if (!silent && state.lastVisitorCount && list.filter(function (t) { return t.unread > 0; }).length > state.lastVisitorCount) {
        var top = list.filter(function (t) { return t.unread > 0; })[0];
        toast("New message from " + S.displayName(top));
      }
      state.lastVisitorCount = list.filter(function (t) { return t.unread > 0; }).length;
      state.threads = list;
      renderList();
      if (state.id) {
        var current = list.filter(function (t) { return t.id === state.id; })[0];
        if (current) { state.summary = current; renderHead(current); }
      }
      return list;
    });
  }

  function select(id) {
    state.id = id;
    app.classList.add("is-open");
    return S.threadFor(id, state.pin).then(function (t) {
      state.thread = t;
      state.summary = t;
      if (!t) return;
      renderHead(t);
      renderThread(true);
      compose.hidden = false;
      replyEl.value = "";
      replyEl.style.height = "auto";
      sendBtn.disabled = true;
      renderList();
      S.markRead(id, state.pin).then(function () {
        var row = state.threads.filter(function (x) { return x.id === id; })[0];
        if (row) row.unread = 0;
        renderList();
      });
      if (window.innerWidth <= 900) replyEl.blur();
    });
  }

  function syncThread() {
    if (!state.id) return;
    return S.threadFor(state.id, state.pin).then(function (t) {
      if (!t) return;
      var had = state.thread && state.thread.messages ? state.thread.messages.length : 0;
      var grew = (t.messages || []).length > had;
      state.thread = t;
      state.summary = t;
      renderHead(t);
      if (grew) {
        renderThread(true);
        S.markRead(state.id, state.pin);
        var row = state.threads.filter(function (x) { return x.id === state.id; })[0];
        if (row) row.unread = 0;
        renderList();
      }
    });
  }

  function sendReply() {
    var text = replyEl.value.trim();
    if (!text || !state.id || state.busy) return;
    state.busy = true;
    sendBtn.disabled = true;
    S.reply(state.id, text, state.pin).then(function () {
      state.busy = false;
      replyEl.value = "";
      replyEl.style.height = "auto";
      sendBtn.disabled = true;
      return syncThread();
    }).then(function () {
      return refreshList(true);
    }).then(function () {
      replyEl.focus();
      toast("Sent — it is on their page now");
    }).catch(function () {
      state.busy = false;
      sendBtn.disabled = false;
      toast("That did not send. Try again.");
    });
  }

  /* ------------------------------------------------------------ canvas */
  document.querySelectorAll(".npp-filter").forEach(function (btn) {
    btn.addEventListener("click", function () {
      state.filter = btn.dataset.filter;
      document.querySelectorAll(".npp-filter").forEach(function (b) {
        b.setAttribute("aria-pressed", String(b === btn));
      });
      renderList();
    });
  });

  searchEl.addEventListener("input", function () {
    state.query = searchEl.value;
    renderList();
  });

  backBtn.addEventListener("click", function () {
    app.classList.remove("is-open");
    state.id = null;
    state.thread = null;
    state.summary = null;
    renderHead(null);
    renderThread(false);
    compose.hidden = true;
    renderList();
  });

  document.getElementById("quick").innerHTML = "";
  [
    "Thanks for writing — give me a moment and I'll answer properly.",
    "Which scale are you leaning towards?",
    "Would a short video of that handpan help?",
    "Shipping is free worldwide; production takes 2–3 weeks."
  ].forEach(function (text) {
    var b = el("button", null, text.length > 42 ? text.slice(0, 39) + "…" : text);
    b.type = "button";
    b.title = text;
    b.addEventListener("click", function () {
      replyEl.value = text;
      replyEl.dispatchEvent(new Event("input"));
      replyEl.focus();
    });
    quickEl.appendChild(b);
  });

  replyEl.addEventListener("input", function () {
    replyEl.style.height = "auto";
    replyEl.style.height = Math.min(replyEl.scrollHeight, 130) + "px";
    sendBtn.disabled = !replyEl.value.trim() || state.busy;
  });
  replyEl.addEventListener("keydown", function (e) {
    if (e.key === "Enter" && !e.shiftKey) { e.preventDefault(); sendReply(); }
  });
  sendBtn.addEventListener("click", sendReply);

  /* ------------------------------------------------------------ boot + poll */
  S.init().then(function () {
    if (EMBED) { tryEnter(S.PIN); return; }
    var saved = "";
    try { saved = sessionStorage.getItem(PIN_KEY) || ""; } catch (e) {}
    if (saved) tryEnter(saved);
  });

  S.onChange(function () {
    if (!state.pin) return;
    refreshList(true).then(function () { return syncThread(); });
  });

  setInterval(function () {
    if (!state.pin || document.hidden) return;
    refreshList(false).then(function () { return syncThread(); });
  }, 4000);

  window.addEventListener("focus", function () {
    if (state.pin) refreshList(true).then(function () { return syncThread(); });
  });
})();
