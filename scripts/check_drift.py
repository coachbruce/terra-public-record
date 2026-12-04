#!/usr/bin/env python3
"""Zero-dependency HTTP SHA-256 drift verifier for terra-public-record.
Exits 0 if all checked endpoints match the 2026-12-03 baseline, or 1 if any endpoint changed or was unreachable.
Note: Running this script contacts the listed live web servers directly from your network interface.
"""
import hashlib, json, os, sys, time, urllib.request

manifest_path = os.path.join(os.path.dirname(__file__), "../data/archive-manifest.json")
manifest = json.load(open(manifest_path))
UA = "Mozilla/5.0 (compatible; HTTPBaselineCheck/1.0)"
include_dynamic = "--all" in sys.argv


def fetch_once(url):
    last_err = None
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=15) as r:
                return r.status, r.read()
        except Exception as e:
            last_err = e
            if attempt < 2:
                time.sleep(0.8)
    raise last_err


matched, changed, errors = 0, 0, 0
for entry in manifest["live_http_sha256_baseline"]:
    url = entry["url"]
    if not include_dynamic and (url.endswith(".json") or "/feed/" in url):
        continue
    try:
        status, raw = fetch_once(url)
        sha = hashlib.sha256(raw).hexdigest()
        ok = (status == entry["http_status"]) and (sha == entry["sha256"])
        print(f"[{'MATCH  ' if ok else 'CHANGED'}] {url} (HTTP {status}, sha256={sha[:12]})")
        if ok:
            matched += 1
        else:
            changed += 1
    except Exception as e:
        print(f"[ERROR  ] {url}: {e}")
        errors += 1

print(f"\nSummary: {matched} byte-identical, {changed} changed, {errors} unreachable (baseline date: 2026-12-03).")
sys.exit(0 if (changed == 0 and errors == 0) else 1)
