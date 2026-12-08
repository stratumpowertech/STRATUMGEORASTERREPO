#!/usr/bin/env python3
"""Print clone plan by default. Explicit opt-in fetches only approved pinned GitHub repositories."""
import argparse
import json
import re
import subprocess
from pathlib import Path
from urllib.parse import urlparse

root = Path(__file__).resolve().parents[1]
rows = {r["id"]: r for r in json.loads((root/"catalog/sources.json").read_text())["sources"]}
p = argparse.ArgumentParser(description=__doc__)
p.add_argument("ids", nargs="+", choices=sorted(k for k,v in rows.items() if v["type"]=="repository"))
p.add_argument("--execute", action="store_true", help="Clone only license-approved, pinned sources")
a = p.parse_args()
for key in dict.fromkeys(a.ids):
    r = rows[key]
    url = r["url"]
    parsed = urlparse(url)
    if parsed.scheme != "https" or parsed.netloc != "github.com" or not re.fullmatch(r"/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", parsed.path):
        raise SystemExit(f"Unsupported repository URL: {url}")
    dest = root/"upstreams"/key
    print(f"{key}: {url} -> {dest} (pin={r['pinned_commit']}, license={r['license_status']})")
    if not a.execute:
        continue
    sha = r["pinned_commit"]
    if r["license_status"] != "approved" or not sha or not re.fullmatch(r"[0-9a-f]{40}",sha):
        raise SystemExit(f"{key}: blocked pending license approval and exact revision pin")
    if dest.exists():
        raise SystemExit(f"{dest} already exists; no overwrite")
    dest.parent.mkdir(parents=True,exist_ok=True)
    subprocess.run(["git","clone","--no-checkout","--",url,str(dest)],check=True)
    subprocess.run(["git","-C",str(dest),"checkout","--detach",sha],check=True)
    print("Checked out only; do not run upstream code before security review.")
