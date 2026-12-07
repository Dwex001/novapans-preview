#!/usr/bin/env node
/* ============================================================
   NovaPans chat — the live backend.
   Serves the static site and one small JSON API on the same origin,
   so the bubble and the Team Inbox work across real devices.

     PORT=8342 NP_CHAT_PIN=handpan node server/chat-server.js

   Data lives in server/data/chat.json. No dependencies.
   ============================================================ */
"use strict";

const http = require("http");
const fs = require("fs");
const path = require("path");
const crypto = require("crypto");

const ROOT = path.resolve(__dirname, "..");
const DATA_FILE = path.join(__dirname, "data", "chat.json");
const PORT = Number(process.env.PORT || 8342);
const PIN = process.env.NP_CHAT_PIN || "handpan";

/* ------------------------------------------------------------ store */
let db = { threads: {} };
try {
  db = JSON.parse(fs.readFileSync(DATA_FILE, "utf8"));
  if (!db.threads) db.threads = {};
} catch (e) {
  db = { threads: {} };
}

let saveTimer = null;
function persist() {
  clearTimeout(saveTimer);
  saveTimer = setTimeout(() => {
    try {
      fs.mkdirSync(path.dirname(DATA_FILE), { recursive: true });
      fs.writeFileSync(DATA_FILE, JSON.stringify(db, null, 2));
    } catch (e) {
      console.error("could not save chat data:", e.message);
    }
  }, 400);
}

const now = () => new Date().toISOString();
const uid = (p) => p + crypto.randomBytes(5).toString("hex");

function blankThread(id) {
  return {
    id, name: "", email: "", firstSeen: now(), lastSeen: now(), visits: 1,
    pages: [], tags: [], messages: [],
    masterReadAt: now(), visitorReadAt: now()
  };
}
function getThread(id) {
  if (!db.threads[id]) db.threads[id] = blankThread(id);
  return db.threads[id];
}
function unreadMaster(th) {
  return th.messages.filter((m) => m.from === "v" && (!th.masterReadAt || m.at > th.masterReadAt)).length;
}
function publicThread(th, withMessages) {
  const out = Object.assign({}, th, {
    unread: unreadMaster(th),
    online: Date.now() - new Date(th.lastSeen).getTime() < 90000,
    preview: th.messages.length ? th.messages[th.messages.length - 1] : null,
    hay: th.messages.map((m) => m.body).join(" ").toLowerCase()
  });
  if (!withMessages) delete out.messages;
  return out;
}

/* ------------------------------------------------------------ http helpers */
function send(res, code, obj) {
  const body = JSON.stringify(obj);
  res.writeHead(code, {
    "content-type": "application/json; charset=utf-8",
    "cache-control": "no-store",
    "access-control-allow-origin": "*",
    "access-control-allow-headers": "content-type, x-np-master",
    "access-control-allow-methods": "GET, POST, OPTIONS"
  });
  res.end(body);
}
function readBody(req) {
  return new Promise((resolve) => {
    let raw = "";
    req.on("data", (c) => { raw += c; if (raw.length > 200000) req.destroy(); });
    req.on("end", () => {
      try { resolve(raw ? JSON.parse(raw) : {}); } catch (e) { resolve({}); }
    });
  });
}
function clean(text, max) {
  return String(text || "").replace(/\s+$/g, "").slice(0, max || 4000);
}

const MIME = {
  ".html": "text/html; charset=utf-8",
  ".css": "text/css; charset=utf-8",
  ".js": "application/javascript; charset=utf-8",
  ".json": "application/json; charset=utf-8",
  ".png": "image/png",
  ".jpg": "image/jpeg",
  ".jpeg": "image/jpeg",
  ".webp": "image/webp",
  ".svg": "image/svg+xml",
  ".ico": "image/x-icon",
  ".mp4": "video/mp4",
  ".woff2": "font/woff2"
};

function serveStatic(req, res, pathname) {
  let rel = decodeURIComponent(pathname.split("?")[0]);
  if (rel === "/") rel = "/index.html";
  const file = path.join(ROOT, rel);
  if (!file.startsWith(ROOT) || file.includes("/server/") || file.startsWith(path.join(ROOT, "_build"))) {
    res.writeHead(403); res.end("forbidden"); return;
  }
  fs.stat(file, (err, stat) => {
    if (err || !stat.isFile()) {
      res.writeHead(404, { "content-type": "text/html; charset=utf-8" });
      res.end('<h1>404</h1><p>Not here. <a href="/">Back to NovaPans</a></p>');
      return;
    }
    res.writeHead(200, {
      "content-type": MIME[path.extname(file).toLowerCase()] || "application/octet-stream",
      "content-length": stat.size,
      "cache-control": "no-cache"
    });
    fs.createReadStream(file).pipe(res);
  });
}

/* ------------------------------------------------------------ API */
async function api(req, res, url) {
  const pathname = url.pathname;
  const master = req.headers["x-np-master"] === PIN;

  if (req.method === "OPTIONS") return send(res, 204, {});

  if (pathname === "/api/chat/health") {
    return send(res, 200, { ok: true, threads: Object.keys(db.threads).length });
  }

  /* ---------- visitor ---------- */
  if (pathname === "/api/chat/hello" && req.method === "POST") {
    const body = await readBody(req);
    const id = String(body.visitor || "").slice(0, 60) || uid("v-");
    const th = getThread(id);
    const isNew = th.messages.length === 0 && th.pages.length === 0 && th.visits === 1 && !th.name;
    if (isNew && body.visit !== false) th.visits = 1;
    else if (body.visit) th.visits = (th.visits || 1) + 1;
    if (body.name) th.name = clean(body.name, 60);
    if (body.email) th.email = clean(body.email, 80);
    /* how long they have actually spent on the site, and what is in their bag */
    if (body.seconds) {
      th.seconds = Math.min((th.seconds || 0) + Math.max(0, Math.min(600, Number(body.seconds) || 0)), 60 * 60 * 60);
    }
    if (typeof body.cart !== "undefined" && body.cart !== null && !isNaN(Number(body.cart))) {
      th.cart = Math.max(0, Math.min(99, Number(body.cart)));
      th.cartAt = now();
      th.peakCart = Math.max(th.peakCart || 0, th.cart);
    }
    th.lastSeen = now();
    if (body.page) {
      const last = th.pages[th.pages.length - 1];
      if (!last || last.path !== body.page) th.pages.push({ path: String(body.page).slice(0, 200), at: now() });
      th.pages = th.pages.slice(-24);
    }
    persist();
    return send(res, 200, { visitor: { id, name: th.name, email: th.email }, thread: publicThread(th, true) });
  }

  if (pathname === "/api/chat/say" && req.method === "POST") {
    const body = await readBody(req);
    const text = clean(body.body);
    if (!text) return send(res, 400, { error: "empty" });
    const th = getThread(String(body.visitor || "").slice(0, 60));
    if (body.name) th.name = clean(body.name, 60);
    th.messages.push({ id: uid("m-"), from: "v", body: text, at: now() });
    th.lastSeen = now();
    persist();
    return send(res, 200, { thread: publicThread(th, true) });
  }

  if (pathname === "/api/chat/pull") {
    const th = getThread(String(url.searchParams.get("visitor") || "").slice(0, 60));
    const since = url.searchParams.get("since") || "";
    if (!since) th.lastSeen = now();
    persist();
    return send(res, 200, { thread: publicThread(th, true) });
  }

  if (pathname === "/api/chat/seen" && req.method === "POST") {
    const body = await readBody(req);
    const th = getThread(String(body.visitor || "").slice(0, 60));
    th.visitorReadAt = now();
    persist();
    return send(res, 200, { ok: true });
  }

  /* ---------- master ---------- */
  if (pathname === "/api/chat/master/login" && req.method === "POST") {
    const body = await readBody(req);
    return send(res, 200, { ok: String(body.pin || "").toLowerCase() === PIN });
  }

  if (pathname.startsWith("/api/chat/master/") && !master) {
    return send(res, 401, { error: "unauthorized" });
  }

  if (pathname === "/api/chat/master/list") {
    const threads = Object.keys(db.threads)
      .map((k) => publicThread(db.threads[k], false))
      .sort((a, b) => new Date(b.lastSeen) - new Date(a.lastSeen));
    return send(res, 200, { threads });
  }

  if (pathname === "/api/chat/master/thread") {
    const th = db.threads[String(url.searchParams.get("id") || "")];
    return send(res, 200, { thread: th ? publicThread(th, true) : null });
  }

  if (pathname === "/api/chat/master/reply" && req.method === "POST") {
    const body = await readBody(req);
    const text = clean(body.body);
    if (!text) return send(res, 400, { error: "empty" });
    const th = db.threads[String(body.id || "")];
    if (!th) return send(res, 404, { error: "no thread" });
    const message = { id: uid("m-"), from: "m", body: text, at: now() };
    th.messages.push(message);
    th.masterReadAt = now();
    persist();
    return send(res, 200, { message });
  }

  if (pathname === "/api/chat/master/seen" && req.method === "POST") {
    const body = await readBody(req);
    const th = db.threads[String(body.id || "")];
    if (th) { th.masterReadAt = now(); persist(); }
    return send(res, 200, { ok: true });
  }

  if (pathname === "/api/chat/master/tag" && req.method === "POST") {
    const body = await readBody(req);
    const th = db.threads[String(body.id || "")];
    if (!th) return send(res, 404, { error: "no thread" });
    th.tags = th.tags || [];
    const i = th.tags.indexOf(body.tag);
    if (body.on && i < 0) th.tags.push(String(body.tag));
    if (!body.on && i >= 0) th.tags.splice(i, 1);
    persist();
    return send(res, 200, { thread: publicThread(th, false) });
  }

  return send(res, 404, { error: "no such endpoint" });
}

/* ------------------------------------------------------------ server */
http.createServer((req, res) => {
  const url = new URL(req.url, "http://" + (req.headers.host || "localhost"));
  if (url.pathname.startsWith("/api/")) {
    api(req, res, url).catch((e) => {
      console.error(e);
      if (!res.headersSent) send(res, 500, { error: "server error" });
    });
    return;
  }
  serveStatic(req, res, url.pathname);
}).listen(PORT, () => {
  console.log("NovaPans chat + site on http://127.0.0.1:" + PORT + "  (master passcode: " + PIN + ")");
});
