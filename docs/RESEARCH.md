# Research and raster/vector workstream

## MapVR — Zhang et al.
[Paper, arXiv:2306.10502v1 (18 June 2023)](https://arxiv.org/html/2306.10502v1) · [Code](https://github.com/ZhangGongjie/MapVR).
The authors combine vector predictions with differentiable rasterization during training and compare rasterized predictions and labels using overlap metrics. It is an autonomous-driving HD map study, not a validated CAD reconstruction model. The paper reports no additional rasterization overhead at inference because the training component is removed.
Proposed experiment: rasterize reference and predicted line/polygon geometry at several explicit resolutions; compute IoU, endpoint errors, topology consistency and class-wise precision/recall. Compare vector-only and hybrid training on project-separated datasets. Paper v1 displays CC BY-SA 4.0; code, data and weights require separate review.

## Du, Zeng, Cai and Qiu — Scientific Reports
[A method for compiling satellite image map geographic objects based on vector map data via deep learning](https://www.nature.com/articles/s41598-026-39096-0), 16, 9295 (2026), [DOI](https://doi.org/10.1038/s41598-026-39096-0). Published 16 February 2026; version of record 18 March 2026 per publisher.
The study uses vector edits and a learned vector-to-image mapping to generate controlled changes in satellite-style imagery. Insertion, deletion, distortion and displacement are synthesis tasks, not measurement. Research opportunity: clearly marked hypothetical scenarios, synthetic test fixtures and visual QA. Never use generated imagery as evidence of an actual observed asset. The publisher states data are available upon reasonable request. Verify final license and any code/data terms; early article version indicates CC BY-NC-ND 4.0. No article text or figures reproduced.

## Other new additions
- [topo_map_processor](https://github.com/ramSeraph/topo_map_processor): sheet processing and georeferencing reference; adapt grid detection and registration only with independent control points.
- [opencv-image-processing](https://github.com/aimanfazal/opencv-image-processing): general Python/OpenCV examples, including image transforms; not a specialized GIS or drawing parser. Face recognition is unrelated to this workstream. Use the maintained [OpenCV](https://github.com/opencv/opencv) library after dependency approval.
- [RustGIS](https://github.com/opengeos/RustGIS): broad GIS candidate; inspect desktop versus browser feature parity, formats, WASM memory and external dependency constraints.
- [Rasterizer](https://github.com/maxbrundev/Rasterizer): CPU graphics rasterization reference, not geographic raster conversion or image vectorization. Evaluate coverage and clipping rules separately from georeferencing.

## Proposed drawing pipeline
1. Preserve immutable original and hash; classify vector PDF/CAD versus raster scan. Prefer native vectors when present.
2. Render each page at known DPI; record pixel-to-page transform. Extract text, legend and symbol samples separately from drawing area.
3. Deskew, denoise and threshold non-destructively; keep every derived image traceable. Compare adaptive thresholding, morphology, Hough lines and contour methods; avoid removing genuine linework.
4. Detect line/arc/polygon/symbol candidates with bounding boxes and confidence; recognize legends and associate only supported symbols.
5. Merge segments with configurable tolerance, preserve junctions, separate visual overlap from verified connectivity.
6. Compare candidate vectors against source raster via multi-scale IoU, boundary distance, endpoint error, symbol confusion and topology metrics.
7. Propose scale and georeferencing from printed dimensions, scale bars or known control points; hold out validation points. Missing or conflicting scale/CRS remains unresolved.
8. Validate geometry independently before elevation or global location. Never infer a verified Z from a flat drawing. Human approval required for authoritative changes.
9. Export only evidence-qualified geometry; preserve original sources, transformations, confidence, corrections and review decisions.

## Experiment design
Use synthetic and licensed real fixtures separately. Split by project, not adjacent tiles. Include low-resolution scans, skew, mixed vector/raster pages, overlapping text, repeated legends, non-SLD drawings, missing dimensions and deliberately corrupted metadata. Compare native vector baseline, classical CV, learned extraction and hybrid scoring. Record precision/recall, class F1, vector overlap by resolution, Hausdorff/boundary distance, endpoint and junction errors, control-point residuals, runtime, peak RSS and failure modes. Establish thresholds with domain experts before promotion; no paper result is assumed transferable.
