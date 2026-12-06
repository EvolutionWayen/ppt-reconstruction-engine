# Aesthetic Intelligence Engine (AIE) V1

AIE evaluates design evidence; it is not a subjective beauty oracle. It consumes a Design Object Model V2 document and an optional profile, then emits explainable metrics, findings, confidence, and explicit review boundaries.

## Evaluation contract

- Input: `{model_version, objects}`, optional profile JSON and brand-token JSON (`tokens.colors`, `tokens.typography`).
- Output: dimension-level measured scores, rule findings, object-level evidence, confidence, and review requirements.
- Technical layout safety remains owned by Visual QA. AIE does not duplicate or override its pass/fail gate.
- Deterministic metrics are not expert taste. Composition quality, narrative hierarchy, image focal-point protection, brand fit, and overall aesthetic quality remain `not_scored` until calibrated against expert-labelled cases.

## V1 dimensions

| Dimension | V1 measurement | Boundary |
|---|---|---|
| Typography | font-size scale, explicit font coverage, family count | Does not judge typeface beauty or actual glyph rendering |
| Layout grammar | shared left/top alignment, margin consistency, canvas occupancy | Bounding-box heuristics; not a grid-intent detector |
| Information density | visible object count and occupied-area ratio | No semantic importance model |
| Color system | distinct declared solid colors and palette spread | Does not calculate text/background contrast without reliable pairing |
| Composition | expert review required | No objective composition score in V1 |
| Asset quality | expert review required | No image-resolution/focal-point inspection in V1 |
| Brand fidelity | profile coverage only when explicit constraints exist | Missing brand data is unknown, never a pass |

## Run

```bash
python validators/aesthetic_qa.py examples/aesthetic-qa/demo-document.json --brand examples/aesthetic-qa/demo-brand.json --profile aesthetic-engine/profiles/premium-editorial.json --output /tmp/aesthetic-report.json
python -m unittest discover -s tests -v
```

## Rule lifecycle

Every rule has a lifecycle: `hypothesis`, `proposed`, `tested`, `validated`, or `deprecated`. V1 rules are deliberately marked `tested` only after unit coverage; thresholds are starting heuristics, not universal design laws.

## Calibration roadmap

1. Build a labelled corpus of real slides and expert pairwise judgments.
2. Record scene, audience, brand, slide role, renderer, fonts, and reference provenance.
3. Calibrate thresholds by profile and slide role; report inter-rater agreement.
4. Add image-region and rendered-pixel evidence before judging focal points or optical balance.
5. Keep model judgment separate from measured metrics and preserve reviewer overrides.

AIE report scores are diagnostic indicators, not a single composite "beauty score".
