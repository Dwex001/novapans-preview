#!/usr/bin/env python3
"""NovaPans — pull the store's own traffic numbers into js/traffic-data.js.

Source: ShopifyQL through the Admin GraphQL API (shopifyqlQuery). That needs the
custom app's `read_reports` scope; without it every query answers ACCESS_DENIED
and this writes a file the portal can explain instead of blank tables.

    python3 tools/traffic-sync.py            # 30 days, writes the data file
    python3 tools/traffic-sync.py --days 7
    python3 tools/traffic-sync.py --probe    # try a few dimensions, print which work

Token: $SHOPIFY_ADMIN_TOKEN, else ~/.config/novapans-ads/shopify.token,
else /tmp/np.token. Store: $SHOPIFY_STORE (default vje0gj-ez.myshopify.com).
"""

import argparse
import json
import os
import sys
import urllib.request
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "js", "traffic-data.js")
STORE = os.environ.get("SHOPIFY_STORE", "vje0gj-ez.myshopify.com")
API = os.environ.get("SHOPIFY_API_VERSION", "2025-01")
ENDPOINT = "https://%s/admin/api/%s/graphql.json" % (STORE, API)


def token():
    for path in (
        os.environ.get("SHOPIFY_ADMIN_TOKEN"),
        os.path.expanduser("~/.config/novapans-ads/shopify.token"),
        "/tmp/np.token",
    ):
        if not path:
            continue
        if os.path.exists(path):
            value = open(path).read().strip()
            if value:
                return value
    return None


def gql(query, variables=None):
    body = json.dumps({"query": query, "variables": variables or {}}).encode()
    req = urllib.request.Request(
        ENDPOINT,
        data=body,
        headers={
            "Content-Type": "application/json",
            "X-Shopify-Access-Token": token() or "",
        },
    )
    with urllib.request.urlopen(req, timeout=45) as r:
        return json.load(r)


def shopifyql(statement):
    """Run one ShopifyQL statement; return (columns, rows) or raise RuntimeError."""
    q = (
        "query($q: String!){ shopifyqlQuery(query: $q){ "
        "parseErrors tableData { columns { name dataType } rows } } }"
    )
    try:
        res = gql(q, {"q": statement})
    except urllib.error.HTTPError as e:
        raise RuntimeError("HTTP %s: %s" % (e.code, e.read()[:300]))
    if res.get("errors"):
        raise RuntimeError(res["errors"][0].get("message", "graphql error")[:300])
    data = (res.get("data") or {}).get("shopifyqlQuery") or {}
    if data.get("parseErrors"):
        raise RuntimeError("parse: " + "; ".join(data["parseErrors"])[:300])
    table = data.get("tableData") or {}
    cols = [c["name"] for c in (table.get("columns") or [])]
    return cols, table.get("rows") or []


def as_dicts(cols, rows):
    out = []
    for row in rows:
        if isinstance(row, dict):
            out.append(row)
        else:
            out.append({c: row[i] if i < len(row) else None for i, c in enumerate(cols)})
    return out


def pick(row, *names):
    for n in names:
        if n in row and row[n] not in (None, ""):
            return row[n]
    return None


def first_working(statements):
    """Try statements in order, return (cols, rows) of the first that parses."""
    errors = []
    for st in statements:
        try:
            return shopifyql(st)
        except RuntimeError as e:
            errors.append(str(e))
    raise RuntimeError(" | ".join(errors)[:600])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=30)
    ap.add_argument("--probe", action="store_true")
    args = ap.parse_args()
    since = "-%dd" % args.days

    if args.probe:
        for dim in ("referrer_source", "referring_site", "referrer_domain", "traffic_type",
                    "landing_page_path", "landing_page", "session_country", "country"):
            try:
                cols, rows = shopifyql(
                    "FROM sessions SHOW sessions BY %s SINCE %s ORDER BY sessions DESC LIMIT 3"
                    % (dim, since))
                print("OK   %-20s %s  %s" % (dim, cols, rows[:2]))
            except RuntimeError as e:
                print("FAIL %-20s %s" % (dim, str(e)[:120]))
        return

    payload = {
        "ok": False,
        "fetched": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "range": args.days,
        "window": "last %d days" % args.days,
        "reason": "",
    }

    try:
        cols, rows = shopifyql(
            "FROM sessions SHOW sessions, online_store_visitors, pageviews, "
            "average_session_duration, bounce_rate, conversion_rate SINCE %s" % since)
        rows = as_dicts(cols, rows)
        r = rows[0] if rows else {}
        payload["totals"] = {
            "visitors": pick(r, "online_store_visitors", "visitors"),
            "sessions": pick(r, "sessions"),
            "pageviews": pick(r, "pageviews"),
            "avgSeconds": pick(r, "average_session_duration"),
            "bounce": pick(r, "bounce_rate"),
            "conversion": pick(r, "conversion_rate"),
        }
    except RuntimeError as e:
        if "read_reports" in str(e) or "ACCESS_DENIED" in str(e):
            payload["reason"] = ("The store will not hand over its analytics yet: the custom app "
                                 "needs the read_reports permission ticked.")
        else:
            payload["reason"] = "Store analytics error: " + str(e)[:200]
        write(payload)
        print("wrote", OUT, "(no data:", payload["reason"], ")")
        return

    try:
        cols, rows = shopifyql(
            "FROM sessions SHOW sessions, online_store_visitors TIMESERIES day SINCE %s" % since)
        payload["days"] = [
            {"date": str(pick(d, "day")), "sessions": pick(d, "sessions"),
             "visitors": pick(d, "online_store_visitors")}
            for d in as_dicts(cols, rows)
        ]
    except RuntimeError:
        payload["days"] = []

    try:
        cols, rows = first_working([
            "FROM sessions SHOW sessions, online_store_visitors BY referrer_source SINCE %s ORDER BY sessions DESC LIMIT 12" % since,
            "FROM sessions SHOW sessions, online_store_visitors BY referring_site SINCE %s ORDER BY sessions DESC LIMIT 12" % since,
        ])
        payload["sources"] = [
            {"source": pick(s, "referrer_source", "referring_site") or "Direct / none",
             "sessions": pick(s, "sessions"), "visitors": pick(s, "online_store_visitors")}
            for s in as_dicts(cols, rows)
        ]
    except RuntimeError:
        payload["sources"] = []

    try:
        cols, rows = first_working([
            "FROM sessions SHOW sessions, pageviews, average_session_duration, bounce_rate BY landing_page_path SINCE %s ORDER BY sessions DESC LIMIT 25" % since,
            "FROM sessions SHOW sessions, pageviews, average_session_duration, bounce_rate BY landing_page SINCE %s ORDER BY sessions DESC LIMIT 25" % since,
        ])
        payload["pages"] = [
            {"path": pick(p, "landing_page_path", "landing_page") or "/",
             "sessions": pick(p, "sessions"), "pageviews": pick(p, "pageviews"),
             "avgSeconds": pick(p, "average_session_duration"), "bounce": pick(p, "bounce_rate")}
            for p in as_dicts(cols, rows)
        ]
    except RuntimeError:
        payload["pages"] = []

    try:
        cols, rows = first_working([
            "FROM sessions SHOW sessions BY session_country SINCE %s ORDER BY sessions DESC LIMIT 12" % since,
        ])
        payload["countries"] = [
            {"country": pick(c, "session_country"), "sessions": pick(c, "sessions")}
            for c in as_dicts(cols, rows)
        ]
    except RuntimeError:
        payload["countries"] = []

    payload["ok"] = True
    write(payload)
    t = payload["totals"]
    print("wrote %s — %s visitors, %s sessions, %d pages" % (
        OUT, t.get("visitors"), t.get("sessions"), len(payload["pages"])))


def write(payload):
    body = json.dumps(payload, indent=2, ensure_ascii=False)
    with open(OUT, "w") as f:
        f.write("/* generated by tools/traffic-sync.py — do not edit by hand */\n")
        f.write("window.NPTRAFFIC = " + body + ";\n")


if __name__ == "__main__":
    sys.exit(main())
