# STRATUM GeoRaster Master Repository

Public research and integration catalog for geographic visualization, GIS, raster/vector processing, engineering drawing recognition, 3D and reality capture. This is a reference and evaluation repository, not a deployed product or a fork of every upstream.

## Scope
- All 27 distinct user-supplied resources, including two research papers (duplicates retained as provenance in the registry).
- 21 additional candidates from the prior architecture review, and 4 added 2026-12-23 for site layout research.
- 52 total distinct catalog entries. Upstream links are canonical where known; unverified entries are explicitly flagged.
- No third-party source, weights, imagery, customer drawings, credentials or proprietary architecture copied into this public repository.

## Navigation
- [Master catalog](catalog/SOURCES.md) / [machine-readable registry](catalog/sources.json)
- [Research and raster/vector workstream](docs/RESEARCH.md)
- [Reference architecture](docs/ARCHITECTURE.md)
- [Prioritized roadmap](docs/ROADMAP.md)
- [License, security and evidence gates](docs/GOVERNANCE.md)
- [Acceptance and benchmarking plan](docs/ACCEPTANCE.md)
- [Registry validator](scripts/validate_registry.py)
- [Upstream checkout helper](scripts/checkout_upstreams.py)

## Recommended starting point
MapLibre + CesiumJS for complementary map/globe views; GDAL, Rasterio and PROJ for processing and coordinate transforms; PostGIS for spatial persistence. Keep optional engines behind adapters. Use MapVR as a research reference for rasterized geometry validation, not a proven engineering drawing parser.

## Quick start
```sh
python3 scripts/validate_registry.py
python3 scripts/checkout_upstreams.py --help
```
Checkout is opt-in, outside tracked source; review license and security before running upstream code. See governance for required approvals. All implementation priorities are proposals, not claims of integration or accuracy.

## Original upstream source links

See [Original repositories and pinned revisions](catalog/ORIGINAL_REPOSITORIES.md) for all 52 original links, including 43 Git submodules under `originals/`. These references are not license approvals or executed code. Initialize individual modules only after reviewing terms and security. No recursive checkout is required for documentation.
