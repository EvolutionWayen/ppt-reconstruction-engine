# V2 Review and Upgrade Recommendations

## Scope and evidence boundary

This review is based on the supplied article archived in [01-original-v2.md](./01-original-v2.md). It is not a source-code audit: the article references local schemas, code, screenshots, telemetry and PPTX cases that were not included with the Markdown source. Those claims are therefore **source-reported, not independently verified in this repository**.

## What v2 establishes well

- Four-stage design sequence: content, logic, spatial/density planning, visual rendering.
- Content hierarchy and separation of speaker-note material.
- A controlled vocabulary of 17 logical relations and logic-to-visual routing.
- Three Chinese density profiles (L1/L2/L3) and deck rhythm constraints.
- Background/stage/foreground spatial layering.
- Reference-driven visual language from a reported eight-slide Pitch specimen.
- PowerPoint editability and DrawingML implementation concerns.
- Ten proposed machine validation gates.
- A practice-review feedback loop.

## Critical gaps

### 1. Evidence provenance
Measurements, test counts and implementation claims need their original artifacts, capture date, tool/version, method, raw results and reproducibility record.

### 2. Universalized thresholds
Word counts, whitespace, minimum font sizes, contrast ratios, radii and shadow values are context-dependent. Classify each as:
- Hard constraint
- Recommended range
- Style token
- Hypothesis awaiting validation

### 3. Deterministic logic-to-visual mapping
A relation label does not uniquely determine a diagram. The choice must also consider evidence, entity count, data type, audience, density, visual purpose and production cost. Return ranked alternatives and rationale.

### 4. Incomplete reconstruction ontology
A screenshot workflow needs region segmentation, semantic object classification, geometry, visible contours, layer order, clipping, masks, occlusion, text metrics, image crop, confidence and alternative hypotheses. The original object tree cannot be known from a screenshot alone.

### 5. Aesthetic evaluation
Whitespace and contrast checks do not measure taste. Evaluate hierarchy, composition, proportion, balance, rhythm, coherence, restraint, originality and audience fit through machine checks plus expert review.

### 6. Deck-level narrative
Add argument progression, section transitions, evidence accumulation, density rhythm, visual motif variation, opening promise and closing action.

### 7. Brand DNA
Include immutable brand constraints, typography, image direction, graphic grammar, iconography, geometry, motion, tone and scenario-specific variation—not just palette and fonts.

### 8. Renderer-aware engineering
OOXML validity, editability and visual fidelity are separate acceptance dimensions. Test each declared target renderer.

## Twelve upgrades

1. Seven-layer cognition model: objective, content, information architecture, visual encoding, composition, visual treatment, implementation.
2. Visual Encoding Decision Engine.
3. Adaptive density budgets.
4. Aesthetic Intelligence Engine.
5. Diverse reference bank.
6. Four-level PowerPoint technical model.
7. Threshold governance.
8. Brand DNA Engine.
9. Deck Narrative & Rhythm Engine.
10. Evidence & Data Integrity Engine.
11. Candidate generation and comparison.
12. Case-based technical, structural, visual and presentation validation.

## Architectural decisions

**Dual workflow:** creation and reconstruction must be separate orchestrations over shared IR, brand, compiler and QA.

**Design knowledge graph:** connect observation → principle → communication function → visual encoding → PowerPoint object → implementation technique → applicability → anti-pattern → validation.

**Experiment registry:** rule lifecycle is Hypothesis → Proposed → Tested → Validated → Deprecated, with scope, fixtures, renderer versions, exceptions and evidence.

## Governance of source v2 values

- L1/L2/L3 counts and whitespace: initial profile hypotheses.
- 12pt floor: source recommendation, validate by viewing context.
- 4.5:1 / 3:1 contrast: source-proposed thresholds, verify application to slide text and composited backgrounds.
- OOXML ordering claims: require minimal reproducible PPTX and specification verification.
- “Zero Microsoft YaHei”: brand/font policy proposal, not universal technical law.
- “1,624 passed” and “14+1 review”: source-reported, not independently verified here.

## Priority

P0: evidence provenance, dual-engine model, IR, object/layer model, technical acceptance.
P1: visual encoding, brand system, aesthetic evaluation, deck narrative.
P2: reference bank, candidate generation, knowledge graph.

## Conclusion

V2 is a strong design-and-production specification draft. The next step is a traceable system with a shared object model, distinct workflows, explicit uncertainty, executable contracts, representative fixtures and renderer-based validation.
