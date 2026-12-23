# Master source catalog

52 distinct entries: 27 user-supplied (including two papers), 25 additional recommendations. MapLibre, OptimizeRasters and topo_map_processor were repeated and deduplicated. Priorities are proposed. No entry is approved for production; licenses and versions require review.

## user-supplied

| ID / source | Category | Priority | Capability | Evaluation / proposed application |
|---|---|---|---|---|
| E2 — [EmbedEarth](https://github.com/EmbedEarth/e2) | mapping | P1 | Programmable geographic search, routing, map rendering and compute | Prototype replaceable API adapter; hosted/offline coverage and service terms require review |
| OPEN3D — [Open3Dmap](https://github.com/x4dqn/Open3Dmap) | capture | P2 | Candidate GPS-anchored 3D capture/mapping | Assess capture accuracy, export, maintenance and license before adoption |
| SPHR — [SPHR](https://github.com/lukehollis/sphr) | capture | P2 | Immersive scene and reality-capture visualization candidate | Validate supported formats and registration; render splats as observed imagery, not surveyed geometry |
| PSV — [Photo Sphere Viewer](https://github.com/mistic100/Photo-Sphere-Viewer) | capture | P1 | Panorama viewer and virtual-tour plugins | Connect panorama hotspots to asset IDs; verify plugin licenses and orientation |
| LIBRETOURS — [LibreTours 360](https://github.com/wishmerhill/libretours-360) | capture | P2 | Self-hosted virtual tour authoring candidate | Evaluate tour schema, exports and deployment requirements |
| PANNELLUM — [Pannellum](https://github.com/mpetroff/pannellum) | capture | P2 | Lightweight panorama viewer | Compare memory, mobile performance and multi-resolution tiling against PSV |
| CESIUM — [CesiumJS](https://github.com/CesiumGS/cesium) | mapping | P0 | 3D globe, terrain and 3D Tiles visualization | Globe/site viewer; hosted ion and imagery are separate commercial/data decisions |
| TERRIA — [TerriaJS](https://github.com/terriajs/terriajs) | mapping | P1 | Multi-layer geospatial catalog and exploration | Reference architecture for catalog, layer composition and interoperability |
| GEOLIBRE — [GeoLibre](https://github.com/opengeos/GeoLibre) | mapping | P1 | GIS workspace candidate | Evaluate data formats, desktop/browser support and overlap with RustGIS |
| GEE — [Google Earth Enterprise](https://github.com/google/earthenterprise) | mapping | P3 | Self-hosted geospatial globe/server infrastructure | Legacy alternative; check maintenance, build and data licensing |
| MAPLIBRE — [MapLibre GL JS](https://github.com/maplibre/maplibre-gl-js) | mapping | P0 | Vector-tile web rendering and map styles | Primary 2D view; verify style and tile data rights |
| DUALMAPS — [DualMaps](https://dualmaps.com/opensource) | mapping | P3 | Synchronized multi-map reference | Study camera synchronization; review third-party services |
| MCX — [MCX DualFreeMaps](https://github.com/mapchannels/mcx-dualfreemaps) | mapping | P3 | Multi-map comparison reference | Evaluate implementation and licensing; do not assume map providers are free |
| GDAL — [GDAL](https://github.com/OSGeo/gdal) | raster | P0 | Raster/vector I/O, conversion, warp and rasterization | Isolated ingestion workers; preserve CRS, metadata, nodata and source hashes |
| RASTERIO — [Rasterio](https://github.com/rasterio/rasterio) | raster | P0 | Python raster I/O and geospatial transformations | Windowed processing, masks, COG generation and comparison |
| GEORASTERIZE — [geo-rasterize](https://github.com/msalib/geo-rasterize) | raster | P2 | Rust vector-to-raster candidate | Compare coverage rules and speed with GDAL; check maintenance |
| MAPNIK — [Mapnik](https://github.com/mapnik/mapnik) | raster | P2 | Server-side cartographic rendering | Evaluate deterministic rendering and tile output |
| TOPO — [topo_map_processor](https://github.com/ramSeraph/topo_map_processor) | raster | P1 | Printed topographic sheet processing and georeferencing utilities | Study map grids, line removal and control points; adapt only after tests on engineering drawings |
| OPTIMIZE — [OptimizeRasters](https://github.com/esri/optimizerasters) | raster | P1 | Raster conversion and cloud optimization workflow | Compare COG and upload workflows; verify dependencies and service fees |
| ARCGIS — [ArcGIS Python API](https://github.com/Esri/arcgis-python-api) | interop | P2 | ArcGIS automation documentation and samples | Enterprise interoperability only; SDK/service entitlement separate from repository license |
| RASTERFRAMES — [RasterFrames](https://github.com/locationtech/rasterframes) | raster | P3 | Spark-based distributed raster analytics | Benchmark only when single-node/windowed processing is insufficient |
| MAPVR — [MapVR](https://github.com/ZhangGongjie/MapVR) | research-code | P1 | Differentiable rasterization supervision for HD road-map vectorization | Research geometry matching and evaluation; not a pretrained engineering drawing recognizer |
| OPENCVEX — [opencv-image-processing](https://github.com/aimanfazal/opencv-image-processing) | vision | P2 | Python/OpenCV educational image transformation and face recognition examples | Reference basic image operations only; face recognition out of scope; use maintained OpenCV for production |
| NATURE2026 — [Du et al. Scientific Reports (2026)](https://www.nature.com/articles/s41598-026-39096-0) | paper | P2 | Vector-guided generative satellite cartography | Synthetic edited imagery must remain explicitly synthetic; never source evidence; data by request |
| RUSTGIS — [RustGIS](https://github.com/opengeos/RustGIS) | mapping | P1 | Rust GIS desktop/browser and spatial tools | Compare feature coverage, WASM performance and format support; replaceable adapter |
| ARXIV2023 — [Online Map Vectorization for Autonomous Driving: A Rasterization Perspective](https://arxiv.org/html/2306.10502v1) | paper | P1 | MapVR paper; differentiable rasterization and raster overlap metrics | Use geometry-aware loss and evaluation as experimental inspiration; validate on independent drawing sets |
| CPURASTER — [Rasterizer](https://github.com/maxbrundev/Rasterizer) | graphics | P2 | Real-time CPU software rasterizer in C++ | Reference rendering and coverage algorithms; not GIS georeferencing or raster-to-vector |

## prior-recommendation

| ID / source | Category | Priority | Capability | Evaluation / proposed application |
|---|---|---|---|---|
| POSTGIS — [PostGIS](https://github.com/postgis/postgis) | storage | P0 | Spatial SQL data types and indexing | Geometry validation, spatial indexes and evidence joins |
| PROJ — [PROJ](https://github.com/OSGeo/PROJ) | raster | P0 | Coordinate reference transformations | Require explicit CRS, axis order, units and transform accuracy |
| OSM — [OpenStreetMap](https://github.com/openstreetmap) | data | P0 | Open geographic data ecosystem (GitHub organization) | Obtain datasets via licensed extracts; ODbL and tile usage conditions apply |
| OVERTURE — [Overture Maps](https://github.com/OvertureMaps) | data | P1 | Global standardized map data ecosystem (GitHub organization) | Check release-specific themes, attribution and data licenses |
| OPENFREEMAP — [OpenFreeMap](https://github.com/hyperknot/openfreemap) | tiles | P1 | Open map serving stack | Evaluate self-hosted tiles and service limits |
| PLANETILER — [Planetiler](https://github.com/onthegomap/planetiler) | tiles | P1 | Vector tile generation | Generate reproducible tiles from licensed sources |
| PMTILES — [PMTiles](https://github.com/protomaps/PMTiles) | tiles | P1 | Range-readable tile archive | Object storage and immutable tile releases |
| MARTIN — [Martin](https://github.com/maplibre/martin) | tiles | P1 | Vector tile server | Serve approved spatial layers with access controls |
| TITILER — [TiTiler](https://github.com/developmentseed/titiler) | tiles | P1 | Dynamic raster tiles from cloud imagery | COG visualization with authorization and caching |
| ODM — [OpenDroneMap](https://github.com/OpenDroneMap/ODM) | capture | P2 | Drone photogrammetry | Orthomosaics and point clouds; ground-control validation |
| OPENSFM — [OpenSfM](https://github.com/mapillary/OpenSfM) | capture | P2 | Structure-from-motion pipeline | Camera reconstruction and pose candidates |
| COLMAP — [COLMAP](https://github.com/colmap/colmap) | capture | P2 | Structure-from-motion and multi-view stereo | Benchmark registration and reconstruction against surveyed control |
| POTREE — [Potree](https://github.com/potree/potree) | capture | P2 | Web point cloud visualization | Stream dense scan data and display measurement limitations |
| PDAL — [PDAL](https://github.com/PDAL/PDAL) | capture | P2 | Point cloud processing | LAS/LAZ pipelines, filtering and coordinate transforms |
| NERF — [Nerfstudio](https://github.com/nerfstudio-project/nerfstudio) | capture | P2 | Neural rendering and Gaussian splatting | Photorealistic view layer; preserve raw observations |
| OPENLAYERS — [OpenLayers](https://github.com/openlayers/openlayers) | mapping | P2 | Web GIS and map interoperability | Alternative for advanced GIS interactions and services |
| DECKGL — [deck.gl](https://github.com/visgl/deck.gl) | mapping | P2 | GPU spatial visualization layers | Portfolio-scale analytics overlays |
| VALHALLA — [Valhalla](https://github.com/valhalla/valhalla) | routing | P2 | Routing and network analysis | Routing optional; not authoritative infrastructure connectivity |
| NOMINATIM — [Nominatim](https://github.com/osm-search/Nominatim) | routing | P2 | Geocoding and reverse geocoding | Self-host or approved provider; respect public usage policy |
| SAMGEO — [SAMGeo](https://github.com/opengeos/segment-geospatial) | vision | P2 | AI-assisted geospatial segmentation | Candidate features only; domain-specific validation and weight-license review |
| DUCKDB — [DuckDB Spatial](https://github.com/duckdb/duckdb-spatial) | storage | P1 | Embedded analytical spatial queries | Batch GeoParquet analysis and lightweight local experiments |
| HIGHS — [HiGHS](https://github.com/ERGO-Code/HiGHS) | optimization | P1 | Linear and mixed-integer optimization solver | Assign loads to equipment within ratings; benchmark on real site sizes before adoption |
| HIGHSJS — [highs-js](https://github.com/lovasoa/highs-js) | optimization | P1 | HiGHS compiled to WebAssembly for browser and Node | Run small site-layout models in the browser; check bundle size and solver version |
| ORTOOLS — [OR-Tools](https://github.com/google/or-tools) | optimization | P2 | Optimization suite including the CP-SAT constraint solver | Server-side candidate for full layout optimization; needs a Python or C++ host |
| SUMO — [Eclipse SUMO](https://github.com/eclipse-sumo/sumo) | simulation | P2 | Microscopic traffic simulation | Reference to check yard circulation and queue results; confirm parking and charging support |
