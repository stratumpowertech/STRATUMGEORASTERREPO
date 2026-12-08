# Proposed backlog (not committed delivery scope)

| ID | Priority | Work item | Dependency / acceptance |
|---|---|---|---|
| GR-001 | P0 | Source registry and provenance | Validate all source IDs and URLs; pin revisions before use |
| GR-002 | P0 | License/dependency review and isolated build | SPDX evidence, SBOM and approved terms |
| GR-003 | P0 | GDAL/Rasterio ingestion | Mixed CRS/nodata, windowed reads and corrupted input recovery |
| GR-004 | P0 | PROJ coordinate contract | Axis/unit checks, independent control-point validation |
| GR-005 | P0 | PostGIS geometry schema | Invalid geometries rejected or quarantined, source linkage |
| GR-006 | P0 | MapLibre 2D map | Licensed basemap, layer visibility, correct bounds |
| GR-007 | P0 | Cesium 3D globe | Terrain and georeferenced 3D Tiles; no assumed elevations |
| GR-008 | P0 | Native vector vs raster PDF path | Preserve vector geometry, page provenance and DPI |
| GR-009 | P1 | Legend-aware drawing extraction | Project-held-out symbol precision/recall and no fabricated symbols |
| GR-010 | P1 | Printed map registration | Topo processor evaluation with known controls |
| GR-011 | P1 | Rasterized geometry QA | MapVR-inspired multi-resolution metrics plus topology checks |
| GR-012 | P1 | PMTiles/Martin/TiTiler | Byte-range, access control, cache and nodata tests |
| GR-013 | P1 | GeoLibre/Terria/RustGIS comparison | Feature and memory matrix; choose only needed modules |
| GR-014 | P1 | E2 adapter spike | Validate local/hosted functions, cost and fallback |
| GR-015 | P1 | Synchronized globe/map/floor navigation | Cross-view selection and stable local/global transforms |
| GR-016 | P1 | Site model overlays | Human-approved XY and unresolved vertical state |
| GR-017 | P1 | Raster optimization | Compare COG compression, CPU and storage |
| GR-018 | P1 | STAC and GeoParquet interoperability | Roundtrip metadata and geometry |
| GR-019 | P2 | 360 imagery | Panorama pose, hotspots, attribution, privacy |
| GR-020 | P2 | Drone and terrestrial reconstruction | Independent survey controls and accuracy report |
| GR-021 | P2 | Point clouds and Gaussian splats | Keep geometry/evidence separate from visual fidelity |
| GR-022 | P2 | AI segmentation and change candidates | Independent holdout, uncertainty and human review |
| GR-023 | P2 | Vector-guided synthetic imagery research | Explicit synthetic labels; no evidence substitution |
| GR-024 | P2 | Enterprise GIS interoperability | Authorized ArcGIS adapter, export tests |
| GR-025 | P2 | Routing/geocoding | Verify provider terms, data and no conflation with asset network |
| GR-026 | P2 | Portfolio spatial analytics | Scalable filtering and permissions |
| GR-027 | P3 | Distributed raster processing | Add Spark only on measured scale bottleneck |
| GR-028 | P3 | Legacy and dual-map references | Assess maintenance and alternatives |
| GR-029 | P1 | Evidence review and history | Candidate vs verified state, original preservation and audit |
| GR-030 | P1 | Performance and failure benchmark | Reproducible fixture manifest and metrics |
| GR-031 | P1 | Historical geographic snapshots | Explicit capture date, source and version |
| GR-032 | P2 | Infrastructure capacity/dependency layers | Verified links only; unknown data stays unknown |

P0 foundational; P1 first expansion; P2 optional later capabilities; P3 defer pending evidence. All tickets proposed, not implemented. Start with GR-001–008, validate a synthetic end-to-end sample, then prioritize drawing QA before optional GIS and capture expansion.
