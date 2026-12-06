# PPTX Compiler & Renderer — MVP

The compiler emits a real PPTX using native PowerPoint objects. The renderer converts the generated file through LibreOffice and rasterizes each page.

## Compiler support
- Editable text boxes with paragraphs/runs and basic font formatting.
- Native rectangle, rounded rectangle, ellipse and triangle shapes.
- Straight native connectors and raster image picture objects.
- Normalized canvas geometry, rotation, hidden-object skipping and back-to-front z-order.
- Fail-closed behavior for unsupported object kinds, geometry and fill modes.

## Renderer support
- LibreOffice headless conversion from PPTX to PDF.
- Poppler rasterization of PDF pages to PNG.
- Renderer version, DPI, page count and pixel dimensions in a JSON report.
- Renderer-specific output is not treated as Microsoft PowerPoint equivalence.

## Not yet supported
Gradient fills, advanced text effects, freeform/custom geometry, SVG path conversion, groups, charts, tables, video, masks, complex effects, PowerPoint GUI reopen/edit/resave round-trip, and pixel-level comparison against a PowerPoint golden render.

Run:
- Install python-pptx, lxml and pillow.
- Install LibreOffice Impress and Poppler for rendering.
- Run unit tests, compiler CLI, package inspector and renderer CLI as described in the root README.

CI runs compiler, OOXML package inspection and LibreOffice render smoke tests. None alone certifies full application-level editability or cross-renderer fidelity.
