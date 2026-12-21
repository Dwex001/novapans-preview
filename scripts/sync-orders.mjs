/* Pulls the store's orders into js/orders-data.js, so the portal's Orders tab
   keeps itself current. Runs in GitHub Actions; the token stays in repo secrets. */
const SHOP = process.env.NP_SHOP;
const TOKEN = await (await import("./np-token.mjs")).shopifyToken(SHOP);
if (!SHOP) { console.error("NP_SHOP is required"); process.exit(1); }

const url = "https://" + SHOP + "/admin/api/2024-10/orders.json?status=any&limit=250&fields=id,name,created_at,email,contact_email,current_total_price,currency,financial_status,fulfillment_status,customer,line_items";
const res = await fetch(url, { headers: { "X-Shopify-Access-Token": TOKEN } });
if (!res.ok) { console.error("Shopify said", res.status, await res.text()); process.exit(1); }
const data = await res.json();

const rows = (data.orders || []).map((o) => {
  const c = o.customer || {};
  const who = ((c.first_name || "") + " " + (c.last_name || "")).trim() || o.contact_email || o.email || "Guest";
  const items = o.line_items || [];
  const pan = items.slice(0, 3).map((li) => li.title + (li.variant_title ? " — " + li.variant_title : "")).join(", ") || "—";
  const qty = items.reduce((a, li) => a + (li.quantity || 0), 0);
  const fin = o.financial_status || "";
  const ful = o.fulfillment_status || "unfulfilled";
  return {
    no: o.name,
    date: (o.created_at || "").slice(0, 10),
    who,
    pan,
    items: qty,
    total: Number(o.current_total_price || 0),
    status: fin ? fin + " / " + ful : ful,
    email: o.contact_email || o.email || ""
  };
}).sort((a, b) => (a.date < b.date ? 1 : a.date > b.date ? -1 : 0));

const out = "window.NP_ORDERS = " + JSON.stringify({ fetched: new Date().toISOString(), currency: "USD", rows }) + ";\n";
const fs = await import("node:fs");
fs.writeFileSync("js/orders-data.js", out);
console.log(rows.length + " orders written");
