# Mapping Decision Record — V1

## DR-001: Preserve editable text as PresentationML shape text

Decision: map DOM `text` to `p:sp` with `p:txBody`, paragraph and run structures. Do not render text as a bitmap unless the object explicitly permits rasterization and editability is not required.

Rationale: text body, paragraph, and run boundaries preserve editable content and local formatting. Advanced WordArt/text warp features may require lower-level DrawingML authoring and must be recorded as capability requirements.

## DR-002: Treat SVG picture embedding and editable vector conversion as different strategies

Decision: `svg_embed` targets a picture object and preserves scalable vector display, but is not equivalent to individual native PowerPoint paths. If editable paths are required, select `vector_conversion` only when the exporter advertises and tests `svg_to_native_shapes`.

## DR-003: Never silently flatten charts, tables, or groups

Decision: charts and tables requiring data editability must use a graphic-frame-backed native representation. Groups must preserve child objects and transforms. Raster fallback is blocked when `must_remain_editable=true`.

## DR-004: Capability claims are environment-specific

Decision: the mapping planner requires explicit `environment.supported_features`. A feature is not assumed available merely because the OOXML standard defines an element. The actual exporter, version, target application, and render engine must be recorded.

## DR-005: Editability is a measured outcome

Decision: the mapping planner returns inferred editability only. A downstream validator may promote the result to measured only after package inspection and reopen/edit/re-save round-trip testing.
