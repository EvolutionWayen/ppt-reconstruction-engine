# Aesthetic Intelligence Engine (AIE) V1

AIE is an explainable design-evaluation layer over Design Object Model V2, not an opaque beauty-score generator.

## Run

    python validators/aesthetic_qa.py examples/aesthetic-qa/demo-document.json --brand examples/aesthetic-qa/demo-brand.json --profile aesthetic-engine/profiles/corporate-report.json --output /tmp/aie-report.json

## V1 measurable dimensions

- Composition proxies: normalized bounds, shared alignment guides, margins, content envelope and summed bounding-box area.
- Typography: explicit font-size levels, size range and font-family inventory.
- Color: explicit hex colors, exact brand-token comparison and contrast where foreground and containing solid background are explicit.
- Assets: image count and crop-metadata inventory.

These are measurements and screening signals, not perceptual scores.

## Subjective review dimensions

Composition balance, visual hierarchy, reading path, whitespace quality, brand aesthetic fit, image-subject protection and overall art direction remain unscored and require calibrated expert/vision review.

## Rule lifecycle

V1 rules are proposed until validated against expert-labelled cases. Promotion requires reproducible evidence, false-positive analysis and calibration notes.

## Limitations

Bounding boxes do not represent visible alpha/glyph pixels. Exact palette matching does not understand semantic roles or approved tints. Contrast is not reliable over photographs, gradients, transparency or complex overlays. Density is a geometric proxy, not a clutter detector. No aggregate aesthetic score is produced.
