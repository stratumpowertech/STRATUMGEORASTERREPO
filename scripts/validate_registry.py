#!/usr/bin/env python3
"""Validate catalog structure and baseline completeness; does not check upstream availability."""
import json
from pathlib import Path
from urllib.parse import urlparse

path = Path(__file__).resolve().parents[1] / "catalog" / "sources.json"
data = json.loads(path.read_text(encoding="utf-8"))
rows = data["sources"]
required = {"id","name","url","category","priority","capability","evaluation","origin","type","status","license_status","pinned_commit"}
assert len(rows) >= 48, "Baseline source count missing"
assert len({r["id"] for r in rows}) == len(rows), "Duplicate IDs"
assert len({r["url"].lower().rstrip("/") for r in rows}) == len(rows), "Duplicate URLs"
assert sum(r["origin"] == "user-supplied" for r in rows) >= 27
assert sum(r["origin"] == "prior-recommendation" for r in rows) >= 21
assert sum(r["type"] == "paper" for r in rows) >= 2
assert set(data["duplicates"]) >= {"maplibre/maplibre-gl-js","esri/optimizerasters","ramSeraph/topo_map_processor"}
for r in rows:
    assert required <= r.keys(), r
    assert urlparse(r["url"]).scheme == "https", r["id"]
    assert r["priority"] in {"P0","P1","P2","P3"}, r["id"]
    assert r["type"] in {"repository","resource","paper"}, r["id"]
    assert r["origin"] in {"user-supplied","prior-recommendation"}, r["id"]
    assert all(r[k] for k in ("id","name","capability","evaluation","license_status")), r["id"]
print(f"PASS: {len(rows)} unique catalog records; structural validation only")
