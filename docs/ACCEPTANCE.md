# Acceptance and benchmark plan

| Test | Method | Expected evidence |
|---|---|---|
| Registry completeness | Run validator | 52 entries, 27 supplied, 25 recommended, 2 papers, 3 known duplicates |
| Upstream integrity | Resolve exact approved SHA | License evidence, SHA, date and SBOM |
| Raster roundtrip | Synthetic GeoTIFF with nodata, CRS and known transform | Pixel and metadata comparison; no silent changes |
| Georeferencing | Known control points and holdout | RMSE, maximum residual, units and independent validation |
| PDF/scan extraction | Native vector, raster, mixed and skewed fixtures | Per-page counts, DPI, legend accuracy, source links |
| Geometry fidelity | Render at defined resolutions | IoU, boundary error, endpoint error and topology diagnostics |
| Topology | Crossings, junctions, disconnected segments | False joins and missed connections measured independently |
| 2D/3D synchronization | Known site/floor local frame | Stable selection, explicit transform and no invented Z |
| Capture | Surveyed scene and synthetic panorama | Registration residuals and observed-vs-verified labels |
| Failure/recovery | Corrupt or huge inputs, worker crash, duplicate job | Bounded resources, readable error, last valid result intact |
| Performance | Fixed datasets, recorded hardware, repeated runs | p50/p95 latency, peak memory, throughput and storage |
| Security/privacy | Unauthorized layer/URL, malicious archive, secrets scan | Access denied, quarantine, no leak |
| Synthetic imagery | Controlled generated scenario | Prominent synthetic designation and excluded from verification |

Set numerical tolerances per project, source quality, intended use and applicable survey requirements before running tests. No numerical success claims without actual measurement. Record fixture hashes, tool versions, environment, commands, metrics, logs, screenshots where appropriate, reviewer and explicit PASS/FAIL/BLOCKED.
