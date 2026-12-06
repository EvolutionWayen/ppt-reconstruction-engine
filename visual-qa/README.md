# Visual QA & Regression Engine V1

This stage separates deterministic technical/layout checks from subjective design judgment.

## 1. Object-level Visual QA

Run:

```bash
python validators/visual_qa.py examples/visual-qa/demo-document.json --output /tmp/visual-qa.json
```

Rules:
- GEO-001: non-normalized geometry is not spatially assessed.
- GEO-002: object bounds extend beyond canvas.
- GEO-003: non-positive visible bounds.
- LAY-001: unintentional bounding-box overlap. Explicit `relationships[].intentional=true` suppresses the pair; fully contained objects are treated as likely panel/background composition.
- TXT-001: estimated text height exceeds text-box height.

The report returns separate geometry and layout-safety heuristic scores. Subjective aesthetic quality is explicitly marked `not_scored`.

## 2. Pixel-level visual regression

```bash
python validators/visual_regression.py reference.png actual.png --diff /tmp/diff.png --max-mae 2 --max-changed-ratio 0.01
```

Metrics:
- RGB mean absolute error (MAE).
- Changed-pixel ratio using a configurable per-pixel grayscale difference threshold.
- Optional difference image.

Golden comparisons must pin renderer version, font set, DPI, slide dimensions and export settings. Otherwise antialiasing and font substitution can create noisy diffs.

## 3. Limits and next calibration work

Bounding-box overlap does not detect glyph-level or transparent-pixel obstruction. Text-fit estimation is a warning heuristic, not a typography engine. These checks do not assess composition quality, semantic hierarchy, brand fit, or human aesthetic preference.

Next work: add image alpha/focal-region intersection checks, object-level OCR/render geometry reconciliation, font-aware text measurement, reference-image alignment, calibrated design profiles, expert-labelled case sets and PowerPoint Windows round-trip tests. Never represent heuristic scores as expert aesthetic judgments.
