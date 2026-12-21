/* Pulls each order's tracking status from 17TRACK and writes js/tracking-data.js.
   Runs in GitHub Actions; both the Shopify token and the 17TRACK key stay in repo secrets. */
const SHOP = process.env.NP_SHOP;
const TOKEN = await (await import("./np-token.mjs")).shopifyToken(SHOP);
const TRACK = process.env.NP_17TRACK;
const fs = await import("node:fs");
if (!SHOP) { console.error("NP_SHOP is required"); process.exit(1); }
if (!TRACK) { console.error("NP_17TRACK is empty, nothing to sync"); process.exit(0); }

const res = await fetch(`https://${SHOP}/admin/api/2024-10/orders.json?status=any&limit=250&fields=name,fulfillments`, {
  headers: { "X-Shopify-Access-Token": TOKEN }
});
if (!res.ok) { console.error("Shopify said", res.status, await res.text()); process.exit(1); }
const orders = (await res.json()).orders || [];

const byNumber = new Map();
for (const o of orders) {
  for (const f of o.fulfillments || []) {
    if (f.tracking_number) byNumber.set(f.tracking_number, { order: o.name, carrier: f.tracking_company || "" });
  }
}
const numbers = [...byNumber.keys()];
if (!numbers.length) { fs.writeFileSync("js/tracking-data.js", 'window.NP_TRACKING = {"fetched":null,"rows":{}};\n'); process.exit(0); }

const api = (path, body) => fetch("https://api.17track.net/track/v2.2/" + path, {
  method: "POST",
  headers: { "17token": TRACK, "Content-Type": "application/json" },
  body: JSON.stringify(body)
}).then((r) => r.json());

/* registering is idempotent: numbers already on the account come back rejected, which is fine */
await api("register", numbers.map((n) => ({ number: n })));
const info = await api("gettrackinfo", numbers.map((n) => ({ number: n })));

const STATUS = {
  0: "Not found", 10: "In transit", 20: "Expired", 30: "Pending", 35: "Undefined",
  40: "Delivered", 50: "Unavailable"
};
const rows = {};
for (const a of (info.data && info.data.accepted) || []) {
  const meta = byNumber.get(a.number) || {};
  const t = (a.track_info && a.track_info.tracking) || {};
  const ev = t.latest_event || {};
  const st = t.status ?? 0;
  rows[meta.order || a.number] = {
    number: a.number,
    carrier: (t.providers && t.providers[0] && t.providers[0].provider && t.providers[0].provider.name) || meta.carrier || "",
    status: STATUS[st] || "Pending",
    stage: String(st),
    event: ev.description || "",
    time: ev.time_iso || "",
    link: "https://t.17track.net/en#nums=" + a.number
  };
}
fs.writeFileSync("js/tracking-data.js", "window.NP_TRACKING = " + JSON.stringify({ fetched: new Date().toISOString(), rows }) + ";\n");
console.log(Object.keys(rows).length + " shipments written");
