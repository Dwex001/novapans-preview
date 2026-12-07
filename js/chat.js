/* ============================================================
   NovaPans — the chat bubble that sits on every page.
   Drop in with one script tag; it builds its own markup and talks
   to the store in js/chat-data.js (window.NPCHAT).
   ============================================================ */
(function () {
  "use strict";

  var S = window.NPCHAT;
  if (!S) return;
  if (document.body && document.body.classList.contains("np-portal")) return;

  var TEASER_KEY = "npchat.v1.teaser";
  var pagePath = location.pathname.replace(/^.*\//, "") + location.search;
  var state = { open: false, thread: null, lastAt: "", busy: false, seenAt: "" };

  /* ------------------------------------------------------------ markup */
  function svgBubble() {
    return '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 12.4c0 3.7-3.6 6.7-8 6.7-1 0-2-.15-2.9-.42L4.6 20l.9-3.3C4.3 15.5 3.5 14 3.5 12.4c0-3.7 3.6-6.7 8-6.7s8.5 3 8.5 6.7z"/><path d="M8.6 12.4h.01M12 12.4h.01M15.4 12.4h.01"/></svg>';
  }
  function svgSend() {
    return '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12l15-7-4.6 15-3.1-6.2L4 12z"/><path d="M11.3 13.8L19 5"/></svg>';
  }

  var bubble = document.createElement("button");
  bubble.type = "button";
  bubble.className = "npch-bubble";
  bubble.setAttribute("aria-label", "Chat with NovaPans");
  bubble.setAttribute("aria-expanded", "false");
  bubble.innerHTML = svgBubble() + '<span class="npch-dot" aria-hidden="true">0</span>';

  var teaser = document.createElement("div");
  teaser.className = "npch-teaser";
  teaser.hidden = true;
  teaser.setAttribute("role", "button");
  teaser.tabIndex = 0;
  teaser.innerHTML = "<b>Questions about a handpan?</b><span>A real person replies here, not a bot.</span>";

  var panel = document.createElement("section");
  panel.className = "npch-panel";
  panel.hidden = true;
  panel.setAttribute("role", "dialog");
  panel.setAttribute("aria-modal", "false");
  panel.setAttribute("aria-label", "Chat with NovaPans");
  panel.innerHTML =
    '<header class="npch-head">' +
      '<img src="assets/logo.png" alt="" width="34" height="34">' +
      '<div class="npch-head-txt"><b>NovaPans</b><span>Usually replies within a few hours</span></div>' +
      '<button class="npch-icon-btn" type="button" data-close aria-label="Close chat">' +
        '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>' +
      "</button>" +
    "</header>" +
    '<div class="npch-body" role="log" aria-live="polite"></div>' +
    '<form class="npch-gate" hidden novalidate>' +
      '<b>Before you write</b>' +
      '<p>Your name and email, so we can write back even if you close the page.</p>' +
      '<input class="npch-g-name" name="name" type="text" maxlength="60" autocomplete="name" placeholder="Your name" required>' +
      '<input class="npch-g-mail" name="email" type="email" maxlength="80" autocomplete="email" placeholder="Your email" required>' +
      '<div class="npch-check">' +
        '<span>What is <b class="npch-sum">3 + 4</b>?</span>' +
        '<input class="npch-g-answer" name="answer" type="text" inputmode="numeric" maxlength="3" placeholder="Answer" required>' +
      '</div>' +
      '<input class="npch-honey" name="company" type="text" tabindex="-1" autocomplete="off" aria-hidden="true">' +
      '<button class="npch-gate-go" type="submit">Start The Chat</button>' +
      '<span class="npch-gate-err" role="alert"></span>' +
    '</form>' +
    '<form class="npch-compose">' +
      '<textarea rows="1" placeholder="Write a message…" aria-label="Your message"></textarea>' +
      '<button class="npch-send" type="submit" aria-label="Send message" disabled>' + svgSend() + "</button>" +
    "</form>" +
    '<p class="npch-fine"><span>Preview build — messages stay in this browser.</span>' +
      '<a href="portal.html">Team Inbox</a></p>';

  document.body.appendChild(bubble);
  document.body.appendChild(teaser);
  document.body.appendChild(panel);

  var body = panel.querySelector(".npch-body");
  var gate = panel.querySelector(".npch-gate");
  var gName = panel.querySelector(".npch-g-name");
  var gMail = panel.querySelector(".npch-g-mail");
  var gAnswer = panel.querySelector(".npch-g-answer");
  var gHoney = panel.querySelector(".npch-honey");
  var gSum = panel.querySelector(".npch-sum");
  var gErr = panel.querySelector(".npch-gate-err");
  var check = { a: 0, b: 0 };
  var form = panel.querySelector(".npch-compose");
  var input = panel.querySelector("textarea");
  var sendBtn = panel.querySelector(".npch-send");
  var dot = bubble.querySelector(".npch-dot");

  /* ------------------------------------------------------------ rendering */
  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text != null) n.textContent = text;
    return n;
  }

  function dayKey(iso) { var d = new Date(iso); return d.getFullYear() + "-" + d.getMonth() + "-" + d.getDate(); }

  function render(scroll) {
    var th = state.thread;
    if (!th) return;
    var nearBottom = body.scrollHeight - body.scrollTop - body.clientHeight < 60;
    body.innerHTML = "";

    if (!th.messages.length && verified()) {
      var hello = el("div", "npch-hello");
      hello.innerHTML = "<b>Hi — ask us anything.</b>" +
        "<p>Scales, sizes, shipping, how a handpan is made. A person on the team reads every message, usually within a few hours — and if you would rather be answered by email, leave your details and say so.</p>";
      var quick = el("div", "npch-quick");
      [
        "Which handpan suits a total beginner?",
        "How long does shipping take?",
        "Can I hear a scale before buying?"
      ].forEach(function (q) {
        var b = el("button", null, q);
        b.type = "button";
        b.addEventListener("click", function () { send(q); });
        quick.appendChild(b);
      });
      hello.appendChild(quick);
      body.appendChild(hello);
    }

    var lastDay = "";
    th.messages.forEach(function (m) {
      var k = dayKey(m.at);
      if (k !== lastDay) {
        body.appendChild(el("div", "npch-day", S.fmtDay(m.at)));
        lastDay = k;
      }
      var row = el("div", "npch-msg " + (m.from === "m" ? "them" : "me"));
      row.appendChild(document.createTextNode(m.body));
      var t = el("time", null, S.fmtTime(m.at));
      t.dateTime = m.at;
      row.appendChild(t);
      body.appendChild(row);
    });

    if (scroll || nearBottom) body.scrollTop = body.scrollHeight;
  }

  function markSeen() {
    state.seenAt = new Date().toISOString();
    if (state.thread) state.thread.visitorReadAt = state.seenAt;
    S.seenByVisitor();
  }

  function paintUnread() {
    var th = state.thread;
    var n = 0;
    if (th && th.messages) {
      var mark = state.seenAt || th.visitorReadAt || "";
      n = th.messages.filter(function (m) {
        return m.from === "m" && (!mark || m.at > mark);
      }).length;
    }
    if (!state.open && n > 0) {
      dot.textContent = n > 9 ? "9+" : String(n);
      bubble.classList.add("has-unread");
    } else {
      bubble.classList.remove("has-unread");
    }
  }

  /* ------------------------------------------------------------ actions */
  function refresh(silent) {
    return S.ready().then(function () { return S.pull(state.lastAt); }).then(function (th) {
      if (!th) return;
      var had = state.thread ? state.thread.messages.length : -1;
      var grew = had >= 0 && th.messages.length > had;
      var incoming = grew && th.messages[th.messages.length - 1].from === "m";
      state.thread = th;
      if (!state.seenAt) state.seenAt = th.visitorReadAt || "";
      state.lastAt = th.messages.length ? th.messages[th.messages.length - 1].at : "";
      if (state.open) {
        render(grew);
        markSeen();
      }
      paintUnread();
      if (incoming && !state.open) {
        bubble.classList.remove("ping");
        void bubble.offsetWidth;
        bubble.classList.add("ping");
      }
      if (!silent) paintGate();
    });
  }

  function newSum() {
    check.a = 2 + Math.floor(Math.random() * 8);
    check.b = 2 + Math.floor(Math.random() * 8);
    gSum.textContent = check.a + " + " + check.b;
  }

  function verified() {
    var m = S.me();
    return !!(m.name && m.email);
  }

  function paintGate() {
    if (!gate) return;
    var m = S.me();
    var needs = !verified();
    gate.hidden = !needs;
    body.style.display = needs ? "none" : "";
    if (needs) {
      if (!check.a) newSum();
      if (!gName.value) gName.value = m.name || "";
      if (!gMail.value) gMail.value = m.email || "";
      sendBtn.disabled = true;
      input.setAttribute("placeholder", "Leave your details first");
    } else {
      input.setAttribute("placeholder", "Write a message…");
      sendBtn.disabled = !input.value.trim() || state.busy;
    }
  }

  function open() {
    state.open = true;
    panel.hidden = false;
    bubble.setAttribute("aria-expanded", "true");
    teaser.hidden = true;
    try { localStorage.setItem(TEASER_KEY, "1"); } catch (e) {}
    paintGate();
    refresh(true).then(function () {
      render(true);
      markSeen();
      paintUnread();
      setTimeout(function () { input.focus(); }, 80);
    });
  }

  function close() {
    state.open = false;
    panel.hidden = true;
    bubble.setAttribute("aria-expanded", "false");
    paintUnread();
    bubble.focus({ preventScroll: true });
  }

  function send(text) {
    text = (text || input.value || "").trim();
    if (!text || state.busy) return;
    if (!verified()) {
      gate.hidden = false;
      gName.focus();
      return;
    }
    state.busy = true;
    sendBtn.disabled = true;
    S.ready().then(function () { return S.send(text); }).then(function (th) {
      input.value = "";
      input.style.height = "auto";
      state.thread = th;
      state.lastAt = th.messages.length ? th.messages[th.messages.length - 1].at : state.lastAt;
      state.busy = false;
      sendBtn.disabled = !input.value.trim();
      paintGate();
      render(true);
      markSeen();
      paintUnread();
    }).catch(function () {
      state.busy = false;
      sendBtn.disabled = !input.value.trim();
      body.appendChild(el("div", "npch-sys", "That did not go through — try again in a moment."));
    });
  }

  /* ------------------------------------------------------------ wiring */
  bubble.addEventListener("click", function () {
    if (state.open) close(); else open();
  });

  /* any "Speak To Us" button on the site opens this same chat */
  window.NPCHAT_OPEN = open;
  document.addEventListener("click", function (e) {
    var b = e.target.closest ? e.target.closest("[data-open-chat]") : null;
    if (!b) return;
    e.preventDefault();
    open();
  });

  teaser.addEventListener("click", open);
  teaser.addEventListener("keydown", function (e) {
    if (e.key === "Enter" || e.key === " ") { e.preventDefault(); open(); }
  });

  panel.querySelector("[data-close]").addEventListener("click", close);
  panel.addEventListener("keydown", function (e) { if (e.key === "Escape") close(); });

  form.addEventListener("submit", function (e) { e.preventDefault(); send(); });

  input.addEventListener("input", function () {
    sendBtn.disabled = !input.value.trim() || state.busy;
    input.style.height = "auto";
    input.style.height = Math.min(input.scrollHeight, 96) + "px";
  });

  input.addEventListener("keydown", function (e) {
    if (e.key === "Enter" && !e.shiftKey) { e.preventDefault(); send(); }
  });

  if (gate) {
    gate.addEventListener("submit", function (e) {
      e.preventDefault();
      gErr.textContent = "";
      var name = gName.value.trim();
      var mail = gMail.value.trim();
      if (gHoney.value) return;
      if (!name) { gErr.textContent = "Your name, please."; gName.focus(); return; }
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(mail)) { gErr.textContent = "That email does not look right."; gMail.focus(); return; }
      if (parseInt(gAnswer.value, 10) !== check.a + check.b) {
        gErr.textContent = "That is not the sum — try again.";
        gAnswer.value = "";
        newSum();
        gAnswer.focus();
        return;
      }
      S.ready().then(function () { return S.setName(name, mail); }).then(function () {
        gAnswer.value = "";
        check.a = 0;
        paintGate();
        render(true);
        input.focus();
      });
    });
  }

  /* ------------------------------------------------------------ boot */
  S.ready().then(function () {
    S.touch(pagePath).then(function (th) {
      state.thread = th;
      state.lastAt = th && th.messages.length ? th.messages[th.messages.length - 1].at : "";
      paintUnread();
      paintGate();
    });

    S.onChange(function () { refresh(true); });

    setInterval(function () {
      if (document.hidden) return;
      S.ping(pagePath);
      refresh(true);
    }, 5000);

    /* the little hello, once, on the first visit and only if nothing is waiting */
    setTimeout(function () {
      var seen = false;
      try { seen = !!localStorage.getItem(TEASER_KEY); } catch (e) {}
      if (seen || state.open) return;
      if (state.thread && (state.thread.messages.length || S.unreadForVisitor(state.thread) > 0)) return;
      teaser.hidden = false;
      setTimeout(function () { teaser.hidden = true; }, 12000);
    }, 6000);
  });
})();
