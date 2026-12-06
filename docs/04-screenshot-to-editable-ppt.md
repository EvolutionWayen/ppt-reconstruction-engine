# Screenshot-to-Editable-PowerPoint Method

## Objective

Reconstruct a reference slide as editable PowerPoint elements. A full-slide screenshot used as the only slide object is not an editable reconstruction; it is acceptable only as a temporary tracing layer. A screenshot does not reveal the original object tree, so reconstruction is inference, not guaranteed source recovery.

## 1. Intake

Record image dimensions, aspect ratio, crop, quality, source/rights, target slide size, renderer and availability of exact text/fonts/assets. Preserve the untouched source.

## 2. Global design extraction

Infer grid, margins, palette, typography, image treatment, focal points, shape grammar, line weights, shadows, gradients, transparency, hierarchy and recurring brand motifs. Separate direct observations from hypotheses.

## 3. Region/object decomposition

Classify regions as text, photo/raster, logo, geometric shape, freeform/vector, chart/table, background, texture or composite. For each object record stable ID, bounds, rotation, semantic role, visible contour, fill/stroke/opacity/effects, text metrics, crop, z-order, proposed PPT object, confidence and alternatives.

## 4. Layer graph

Represent A → B as A behind B. Track intentional overlap, cut-outs, masks, clipping, partial occlusion and off-slide bleed. Do not flag every bounding-box intersection as an error: compare visible contours and composition intent.

## 5. Editable reconstruction

Preferred order:
1. Native text boxes.
2. Native shapes and freeform paths.
3. Native charts and tables.
4. SVG for complex vector artwork where target compatibility is acceptable.
5. Raster images for photography and textures.
6. Grouped combinations for composite objects.

Do not rasterize text, simple diagrams or basic geometry without justification.

## 6. Typography and images

Estimate family, weight, size, tracking, line height, alignment and line breaks. Account for Chinese glyph width and font fallback. Match rendered metrics, not just guessed font names.

For images, infer crop, focal point, aspect ratio, transparency and edge treatment. A cut-out may use transparent PNG or vector mask over native shapes. Keep original asset separate from crop/effects.

## 7. Geometry and effects

Use native geometry for standard shapes and freeforms for distinctive silhouettes. Recreate gradients, transparency and shadows after base composition matches. Record reference observation, implementation choice and renderer limitation.

## 8. Render/compare loop

Render to comparable aspect ratio and resolution. Correct in order: global composition, major position/scale, z-order, text dimensions/line breaks, crop/focal point, color/tonality, then fine effects. Use overlays and region differences; prioritize perceptual impact.

## 9. Acceptance

Key text editable; major shapes/diagrams editable; images separate; intended overlap preserved; no accidental clipping/overflow; hierarchy recognizable; deck opens and renders in target environment; approximations documented.

## 10. Reconstruction manifest

For every slide, list object ID, semantic type, geometry, z-order, source asset, implementation type, editability, confidence, ambiguity and QA result.
