# PowerPoint Object Mapping Engine

Status: proposed implementation contract. This layer translates renderer-independent Design Object Model (DOM) V2 objects into an export plan for PresentationML / DrawingML. It does not itself claim that a generated file is PowerPoint-valid or editable.

## Architecture

`DOM V2 object → mapping resolver → export plan → OOXML/PPTX writer → package validation → render regression → editability round-trip`

The resolver is deterministic and capability-aware. It must not choose rasterization merely because a vector/native route is inconvenient. Raster fallback requires explicit permission from the object and a recorded loss assessment.

## Core PresentationML shape-tree targets

| DOM kind | Preferred PresentationML target | Key DrawingML structure | Notes |
|---|---|---|---|
| text | `p:sp` | `p:spPr`, `p:txBody`, `a:p`, `a:r` | Text remains editable as runs |
| shape | `p:sp` | `a:prstGeom` or `a:custGeom` | Preset and custom geometry |
| freeform | `p:sp` | `a:custGeom` | Path fidelity depends on path conversion |
| line | `p:cxnSp` | `a:ln`, connector geometry | Use connector for connector semantics |
| image | `p:pic` | `p:blipFill`, `a:srcRect` | Pixels remain raster; crop is native |
| svg | `p:pic` with SVG extension, or vector-converted shapes | SVG blip extension / DrawingML shapes | SVG embedding support varies by Office version and consumer |
| group | `p:grpSp` | `p:grpSpPr`, group transform | Children remain individual objects |
| chart | `p:graphicFrame` | chart part relationship | Native chart only when data/model can be represented |
| table | `p:graphicFrame` | DrawingML table | Cells are editable |
| icon | `p:pic` or `p:sp` | image or shape tree | Prefer shape conversion for simple editable vectors |
| video | package-specific media object | relationships + media parts | Compatibility and playback require integration tests |

PresentationML slide shape trees contain shape, picture, connector, group, and graphic-frame elements. Shape-tree order defines z-order; group transforms apply to children. Text is represented through text body, paragraph, and run structures. See the source references in `references.md`.

## Resolver policy

1. Preserve semantic kind and editability requirements.
2. Resolve the preferred native target for the object kind.
3. Check exporter and target-application capabilities.
4. Check whether all required features are supported (geometry, fill, text, effects, transparency, crop, mask, media).
5. If native support is complete, select native output.
6. If partially supported, use a documented composite/vector-conversion strategy only when it preserves required editability.
7. Rasterize only if `allow_rasterization=true`, recording rasterized ratio and expected loss.
8. If no permitted strategy exists, return `unsupported`; never silently flatten.

## Important distinctions

- A text box and WordArt are both shape-tree objects with text-body content, but advanced text warping and effects may require DrawingML constructs not exposed by a high-level library.
- An SVG placed as a picture is not the same as an editable collection of PowerPoint shapes.
- A picture with alpha is not a transparent editable vector.
- A clipping mask and a picture crop are different operations.
- A group is not a raster composite: it preserves child objects and applies a shared transform.
- A chart or table is a graphic frame with its own package part or table structure; it should not be exported as a screenshot when editable data is required.
- `fully_native` must be assigned only after package inspection and reopen/edit/re-save round-trip testing.

## Run resolver

```bash
python -m unittest discover -s tests -v
python validators/powerpoint_mapping.py examples/mapping-v1/mapping-request.json
```

The resolver produces a mapping plan only. It does not generate a PPTX. OOXML package writing and PowerPoint-compatible rendering are later integration stages.
