# Schema Registry

Version: 0.1.0  
Dialect: JSON Schema Draft 2020-12  
Status: initial contract proposal; not yet validated against a production PPTX compiler or renderer.

## Contracts

- common.schema.json — shared IDs, geometry, colors, provenance and uncertainty.
- deck.schema.json — presentation metadata, goals, canvas and slide collection.
- slide.schema.json — slide intent, grid, background, objects and QA expectations.
- object.schema.json — editable object types, geometry, text, images, fills and strokes.
- brand.schema.json — brand constraints and design tokens.
- evidence.schema.json — claims, values, sources, calculations and uncertainty.
- reconstruction.schema.json — screenshot observations, object hypotheses and layer graph.
- qa.schema.json — machine checks, expert review and acceptance status.

## Visual case annotation

- [case-annotation.schema.json](case-annotation.schema.json) — page-level visual reference annotation, including source provenance, rights status, page role, evidence locators, observed/inferred/proposed tokens and QA state.
- [Blank annotation template](../examples/case-annotations/page-001.template.json)
- [Acquisition and annotation protocol](../docs/cases/07-visual-case-annotation-protocol.md)

This contract is separate from slide-object schemas: it describes evidence about a reference page, not the editable objects of a generated slide.

## Conventions

Coordinates and dimensions in geometry objects are normalized to 0–1. Larger z_index values render in front. IDs are stable within a deck. Reconstruction hypotheses must preserve confidence and provenance. Unknown information must remain unknown rather than be fabricated.

JSON Schema validates data shape; it does not prove visual quality, OOXML correctness or actual PowerPoint editability.

Rule lifecycle: hypothesis → proposed → tested → validated → deprecated. Schema versioning follows semantic versioning.

## Next validation work

1. Validate schemas against Draft 2020-12.
2. Add positive and negative fixtures.
3. Validate cross-file references and object IDs.
4. Connect contracts to a PPTX compiler and renderer regression suite.
