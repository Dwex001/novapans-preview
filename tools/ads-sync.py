#!/usr/bin/env python3
"""Fill the portal's Ads tab from the Google Ads API.

Reads ~/.config/novapans-ads/config.json (client_id, client_secret, refresh_token,
customer_id) and rewrites js/ads-data.js as window.NP_ADS. Developer token header is
a placeholder: since the Sept 2026 change Google ignores its value and checks the
Cloud project's access level instead.

    python3 tools/ads-sync.py            # write js/ads-data.js
    python3 tools/ads-sync.py --print    # print the JSON instead
"""
import argparse, json, os, sys, urllib.parse, urllib.request
from datetime import date, timedelta

CFG = json.load(open(os.path.expanduser("~/.config/novapans-ads/config.json")))
API = "https://googleads.googleapis.com/v23"
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(HERE, "js", "ads-data.js")


def token():
    body = urllib.parse.urlencode({
        "client_id": CFG["client_id"], "client_secret": CFG["client_secret"],
        "refresh_token": CFG["refresh_token"], "grant_type": "refresh_token"}).encode()
    req = urllib.request.Request("https://oauth2.googleapis.com/token", data=body)
    return json.load(urllib.request.urlopen(req, timeout=30))["access_token"]


def query(tok, gaql):
    cid = CFG["customer_id"]
    req = urllib.request.Request(
        f"{API}/customers/{cid}/googleAds:searchStream",
        data=json.dumps({"query": gaql}).encode(),
        headers={"Authorization": "Bearer " + tok, "Content-Type": "application/json",
                 "developer-token": "placeholder"})
    with urllib.request.urlopen(req, timeout=60) as r:
        data = json.loads(r.read().decode())
    return [row for chunk in data for row in chunk.get("results", [])]


def money(micros):
    return round(int(micros or 0) / 1_000_000, 2)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--print", action="store_true")
    args = ap.parse_args()
    tok = token()

    # v23 has no campaign.start_date / end_date selectable fields (UNRECOGNIZED_FIELD); the
    # first day that has data comes from the daily series instead.
    totals = query(tok, "SELECT campaign.id, campaign.name, campaign.status, "
                         "campaign_budget.amount_micros, "
                         "metrics.impressions, metrics.clicks, metrics.cost_micros, "
                         "metrics.conversions, metrics.conversions_value FROM campaign")

    start = (date.today() - timedelta(days=30)).isoformat()
    end = date.today().isoformat()
    daily_rows = query(tok, "SELECT campaign.id, segments.date, metrics.impressions, metrics.clicks, "
                            "metrics.cost_micros, metrics.conversions, metrics.conversions_value "
                            f"FROM campaign WHERE segments.date BETWEEN '{start}' AND '{end}'")
    daily = {}
    for r in daily_rows:
        cid = r["campaign"]["id"]
        m = r.get("metrics", {})
        daily.setdefault(cid, []).append({
            "date": r["segments"]["date"],
            "spend": money(m.get("costMicros")),
            "clicks": int(m.get("clicks") or 0),
            "impressions": int(m.get("impressions") or 0),
            "conversions": float(m.get("conversions") or 0),
        })

    campaigns = []
    for r in totals:
        c, m = r["campaign"], r.get("metrics", {})
        budget = r.get("campaignBudget", {}).get("amountMicros")
        campaigns.append({
            "campaign": c["name"],
            "status": {"ENABLED": "Active", "PAUSED": "Paused", "REMOVED": "Ended"}.get(c["status"], c["status"].title()),
            "start": (daily.get(c["id"]) and sorted(daily[c["id"]], key=lambda d: d["date"])[0]["date"]) or "",
            "end": "",
            "budget": money(budget) if budget else None,
            "spend": money(m.get("costMicros")),
            "clicks": int(m.get("clicks") or 0),
            "impressions": int(m.get("impressions") or 0),
            "conversions": float(m.get("conversions") or 0),
            "revenue": round(float(m.get("conversionsValue") or 0), 2),
            "daily": sorted(daily.get(c["id"], []), key=lambda d: d["date"]),
        })
    campaigns.sort(key=lambda c: c["spend"], reverse=True)

    now = __import__("datetime").datetime.utcnow()
    hk = now + timedelta(hours=8)
    payload = {
        "fetched": hk.strftime("%Y-%m-%d %H:%M"),
        "currency": "USD",
        "note": "Pulled from the Google Ads API by tools/ads-sync.py. Explorer access caps this at 2,880 operations a day, plenty for one account.",
        "campaigns": campaigns,
    }
    blob = json.dumps(payload, indent=2)
    if args.print:
        print(blob)
        return
    with open(OUT, "w", encoding="utf-8") as f:
        f.write("/* Written by tools/ads-sync.py — do not edit by hand. */\nwindow.NP_ADS = " + blob + ";\n")
    print(f"wrote {OUT}: {len(campaigns)} campaigns, fetched {payload['fetched']}")


if __name__ == "__main__":
    main()
