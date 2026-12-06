# Design Object Model 2.0 — Migration Guide

Status: proposed contract, version 2.0.0. JSON Schema dialect: Draft 2020-12.

## Why V2 exists

V0.1 stores a useful first-pass object description, but it flattens several concepts that must remain distinct for reliable reconstruction and editable PowerPoint export. V2 separates geometry, layer order, semantic relationships, type-specific payload, rendering style, PowerPoint mapping, and editability evidence.

## Compatibility policy

- Keep `object.schema.json` and all `schema_version: 0.1.0` fixtures unchanged.
- New producers may emit V2 objects using `object-v2.schema.json`.
- A deck-level migration must explicitly declare its source and target schema versions; do not silently reinterpret V0.1 fields.
- V2 is a proposed contract until fixtures, validators, and a real PPTX round-trip test pass.

## Field mapping

| V0.1 field | V2 destination | Migration rule |
|---|---|---|
| `object_id` | `object_id` | Preserve exactly |
| `kind` | `kind` | Map known kinds; preserve unsupported as `unknown` |
| `geometry` | `geometry.bounds` | Wrap existing normalized rectangle; set coordinate_space to `normalized_canvas` |
| `z_index` | `layer.z_index` | Preserve; assign deterministic `render_order` |
| `parent_id`, `child_ids` | `relationships` and group payload | Preserve references; validate graph separately |
| `text.content` | `payload.paragraphs[0].runs[0].text` | Preserve text; split into runs only when source formatting is known |
| `text.style` | text run / paragraph properties | Map known attributes; never invent missing typography |
| `fill`, `stroke` | `payload` or `style` | Map by object kind |
| `image.asset_ref` | `payload.asset_ref` | Preserve reference; crop semantics must be normalized and documented |
| `editability` | `editability.level` | Map conservatively; legacy declaration becomes assessment=`declared` |
| `intended_overlap` | `relationships[].intentional` | Requires a target object; otherwise retain as unresolved migration note |
| `clip_behavior` | image mask / constraints / relationships | Map only when the clipping target is known |
| `provenance`, `uncertainty` | same-named V2 fields | Preserve without increasing confidence |

## Coordinate and crop conventions

- `normalized_canvas` and `normalized_parent` use a 0–1 coordinate frame.
- `points` and `pixels` must identify their frame and conversion basis in the producing pipeline.
- Image crop values represent source-image fractions removed from each edge; they are not destination bounds.
- SVG viewBox and freeform path coordinates remain in their declared local coordinate space.

## Required semantic validation beyond JSON Schema

1. Every referenced object ID exists in the same deck.
2. Parent/child and group membership graphs contain no cycles.
3. A group payload's child IDs agree with containment relationships.
4. A relationship marked occludes/occluded_by agrees with resolved layer order or is explicitly unresolved.
5. No object references itself through a relationship.
6. Crop edges are internally consistent; protected regions remain within source bounds.
7. PowerPoint target kind and strategy are compatible with object kind.
8. A claim of fully_native editability requires a successful PPTX round-trip test reference.
9. Rasterized ratio and loss declarations must match exported artifact inspection, not author intention.

## PowerPoint mapping boundary

The V2 model is renderer-independent. `powerpoint_mapping` is an export instruction, not a guarantee that a particular OOXML construct is supported by every PowerPoint version or library. The exporter must record the actual OOXML strategy and any fallback. Do not use a raster fallback while reporting fully native editability.

## Release gates

V2 must not be labelled validated until:
- Draft 2020-12 schema validation passes;
- positive and negative fixtures behave as expected;
- semantic graph checks pass;
- a generated PPTX opens in PowerPoint-compatible software;
- unzip/XML inspection confirms expected object types;
- render comparison passes defined tolerances;
- editability is verified by reopening and modifying representative native objects.

## Semantic validator scope

The repository includes `validators/object_model_v2.py` and unit tests. Run them from the repository root:

```bash
python validators/object_model_v2.py path/to/object-model-v2-document.json
python -m unittest tests/test_object_model_v2.py
```

These checks are intentionally separate from JSON Schema validation. They check cross-object references, group containment cycles, occlusion ordering, object-kind/PowerPoint-target compatibility, image crop exhaustion, and evidence for fully-native editability claims. They do not inspect generated OOXML or prove PowerPoint round-trip behavior.
