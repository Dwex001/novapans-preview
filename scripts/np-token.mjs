/* A Shopify Admin API token for this run.
   The store's app hands out client-credentials tokens that last 24 hours, so
   the sync mints a fresh one every run instead of keeping a copy in repo
   secrets that quietly goes stale. NP_TOKEN is still honoured as a fallback. */
export async function shopifyToken(shop) {
  const id = process.env.NP_CLIENT_ID;
  const secret = process.env.NP_CLIENT_SECRET;

  if (id && secret) {
    const res = await fetch(`https://${shop}/admin/oauth/access_token`, {
      method: "POST",
      headers: { "Content-Type": "application/x-www-form-urlencoded" },
      body: new URLSearchParams({
        grant_type: "client_credentials",
        client_id: id,
        client_secret: secret
      })
    });
    if (!res.ok) {
      console.error("Shopify refused the app credentials", res.status, await res.text());
      process.exit(1);
    }
    const data = await res.json();
    if (!data.access_token) {
      console.error("Shopify returned no token", JSON.stringify(data));
      process.exit(1);
    }
    return data.access_token;
  }

  if (process.env.NP_TOKEN) return process.env.NP_TOKEN;

  console.error("No Shopify credentials: set NP_CLIENT_ID and NP_CLIENT_SECRET");
  process.exit(1);
}
