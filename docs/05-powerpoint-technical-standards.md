# PowerPoint Technical Standards

## Four technical layers

1. Object properties: type, geometry, text, fill, line, transparency, effects and accessibility metadata.
2. Spatial relationships: alignment, grouping, containment, overlap, z-order, clipping and anchoring.
3. Package structure: PPTX ZIP, relationships, PresentationML, DrawingML, charts, media and embedded workbooks.
4. Renderer compatibility: PowerPoint desktop/web, PDF export and explicitly supported alternatives.

A valid package is not automatically visually correct.

## Canvas and coordinates

Declare slide dimensions and units. Use normalized coordinates in layout planning and convert through named functions to EMU. Never mix pixels, points, inches and EMU implicitly. Screenshot pixel dimensions are not PowerPoint dimensions.

## Object model

Each object stores stable ID, semantic role, PPT class, x/y/width/height/rotation, z-order, group relationship, text properties, fill/line/effects, provenance and editability target.

## Layering and collision

Detect using bounding boxes and visible contours where possible. Classify overlaps as intentional, acceptable, suspicious or blocking. Examples of blocking: text obscures key content, logo clipped, accidental off-slide object. Intentional: cut-out breaks panel edge, title overlays background photo, shadow extends beyond object.

## Typography

Store family, size, weight, color, alignment, margins, line spacing, paragraph spacing, character spacing and language. Validate missing fonts, substitutions, wrapping, clipping, hierarchy and contrast. Do not ban a font universally without explicit brand/delivery authority.

## Color and effects

Preserve color space and alpha. Record gradient stops/direction/opacity and shadow blur/distance/angle/color/opacity. Contrast should be evaluated against the effective composited background, not nominal slide background alone. Apply accessibility ratios in the relevant context, not blindly to every decorative/photo situation.

## Images, SVG, shapes

For raster assets store source dimensions, crop, focal point, transparency and compression. Validate SVG safety, viewBox, dimensions, font dependencies and Office compatibility. Use native preset shapes for standard geometry and freeforms for custom silhouettes.

## Tables and charts

Use native PowerPoint tables/charts when data editing is required. Preserve workbook relationships, series, axes, labels, units, number formats and color assignments. If converted to vector artwork, declare that it is no longer data-editable.

## OOXML discipline

Treat OOXML ordering and relationships as specification-sensitive. Promote an implementation observation to a hard rule only after a minimal reproducible PPTX, ECMA-376/Microsoft documentation review, open/save tests, renderer comparison and regression fixture.

## Delivery checks

PPTX opens without repair; relationships resolve; no unintended hidden/off-slide objects; fonts/media are available or declared; text is editable; charts/tables remain editable when required; rendered output matches intent; file size/media quality are appropriate; accessibility/read order are checked where required.

Every rule is labelled Hard Constraint, Recommended Range, Style Token, Hypothesis or Deprecated, with evidence and supported renderer/version.
