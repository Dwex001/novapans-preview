#!/usr/bin/env python3
"""Static portal server + a live /api/ads endpoint.

Serves the mockup directory exactly like `python3 -m http.server` and, on
GET /api/ads, runs tools/ads-sync.py --print and returns the JSON, cached for
CACHE_SECONDS so a page that polls once a minute costs one API call a minute.

    python3 server/ads-server.py [port]      # default 8313
"""
import json
import os
import subprocess
import sys
import time
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(ROOT, "tools", "ads-sync.py")
CACHE_SECONDS = 55
_cache = {"at": 0.0, "body": None}


def live_payload():
    now = time.time()
    if _cache["body"] and now - _cache["at"] < CACHE_SECONDS:
        return _cache["body"]
    try:
        out = subprocess.run([sys.executable, SCRIPT, "--print"], cwd=ROOT,
                             capture_output=True, text=True, timeout=90)
        if out.returncode != 0:
            raise RuntimeError(out.stderr.strip()[:300] or "ads-sync failed")
        body = json.loads(out.stdout)
        body["live"] = True
        _cache.update(at=now, body=body)
        return body
    except Exception as exc:  # keep serving the last good numbers
        if _cache["body"]:
            stale = dict(_cache["body"])
            stale["stale"] = str(exc)[:200]
            return stale
        return {"fetched": None, "currency": "USD", "campaigns": [], "error": str(exc)[:200]}


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=ROOT, **kw)

    def do_GET(self):
        if self.path.split("?")[0] in ("/api/ads", "/api/ads/"):
            body = json.dumps(live_payload()).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        super().do_GET()

    def log_message(self, fmt, *args):
        if "/api/ads" in (args[0] if args else ""):
            return
        super().log_message(fmt, *args)


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8313
    print(f"portal + /api/ads on http://0.0.0.0:{port} (root {ROOT})", flush=True)
    ThreadingHTTPServer(("0.0.0.0", port), Handler).serve_forever()
