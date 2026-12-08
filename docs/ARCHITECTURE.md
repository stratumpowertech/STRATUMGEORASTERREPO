# Reference architecture (public proposal)

```mermaid
flowchart TD
 A[Licensed inputs: maps, PDFs, CAD, BIM, imagery, scans] --> B[Intake and provenance]
 B --> C[GDAL / Rasterio / PROJ workers]
 B --> D[Native vector extraction and CV candidates]
 C --> E[Geometry and coordinate review]
 D --> E
 E --> F[PostGIS / object storage / catalog]
 F --> G[MapLibre and CesiumJS]
 F --> H[Optional panorama and point cloud viewers]
 E --> I[Evidence and review records]
```

## Components and boundaries
| Layer | Preferred candidate | Alternatives / references |
|---|---|---|
| Map & globe | MapLibre, CesiumJS | TerriaJS, GeoLibre, RustGIS, OpenLayers, deck.gl, GEE |
| Geographic services | OSM/Overture licensed extracts, E2 optional | Valhalla, Nominatim |
| Processing | GDAL, Rasterio, PROJ | geo-rasterize, Mapnik, OptimizeRasters, RasterFrames |
| Drawing recognition | native vector extraction + CV experiments | topo_map_processor, MapVR, OpenCV examples, SAMGeo |
| Storage | PostGIS + object storage | DuckDB Spatial for local analytics |
| Tile delivery | PMTiles, Martin, TiTiler | OpenFreeMap, Planetiler |
| Immersive capture | Photo Sphere Viewer, ODM, COLMAP, PDAL | SPHR, Open3Dmap, LibreTours, Pannellum, OpenSfM, Potree, Nerfstudio |
| Interoperability | open formats first | ArcGIS adapter only when required |

Use asynchronous isolated workers, idempotent job IDs, bounded resource limits, retry and quarantine. Never force project coordinates into WGS84 without a verified transform. Coordinate contract: source units, source CRS or local-frame ID, target CRS, transform method/version, control points, residuals, axis order, vertical datum, uncertainty, reviewer and approval. Geometry candidates retain source page/bounds and evidence IDs. Store originals separately from derived artifacts. Publish only authorized layers.

## Formats
OGC 3D Tiles, COG, STAC, GeoParquet, GeoJSON, PMTiles, IFC, OpenUSD, glTF/GLB, LAS/LAZ/COPC, E57, WMS/WMTS/WFS. Each requires format-specific capability tests; listing does not imply support. Separate global/site coordinates, local engineering coordinates, and capture coordinates. A synthetic/observed/design/verified classification must survive export.

## Security and performance
No secrets in registry or client bundles. Private customer inputs never enter this public repository. Validate archive traversal, parser crashes, oversized pages, external URL access and untrusted metadata. Use signed asset URLs, tenant-scoped authorization, cache keys that include authorization, and retention controls. Prefer COG window reads and tile streaming over downloading full datasets; evaluate GPU/browser memory budgets. Existing engineering and operations systems should integrate through versioned interfaces, not a forced migration.
