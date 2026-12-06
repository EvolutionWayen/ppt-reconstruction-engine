# V3 Target Architecture

## Product definition

A design-intelligence system that turns communication intent or visual references into high-quality editable PowerPoint decks.

- **Engine A — Creation:** brief/source → narrative and content model → visual encoding → slide plan → editable PPTX.
- **Engine B — Reconstruction:** screenshot/reference → visual decomposition → object hypotheses → editable reconstruction plan → editable PPTX.

Both share design ontology, IR, brand constraints, assets, compiler and QA.

## Seven-layer cognition model

1. Communication objective: audience, context, desired decision/action, medium, success criteria.
2. Content cognition: claims, facts, evidence, caveats and omissions.
3. Information architecture: hierarchy, grouping, sequence, causal logic and narrative.
4. Visual encoding: chart, diagram, typography, image, table, spatial metaphor or hybrid.
5. Composition: grid, alignment, proportion, balance, density, depth and focal hierarchy.
6. Visual treatment: color, type, imagery, material, lighting, shape language and brand.
7. Technical realization: native objects, SVG/raster, charts, tables, OOXML and renderer compatibility.

## Engine A — Creation

A1 Normalize brief and constraints.
A2 Extract facts, definitions, dates, units, sources and uncertainty.
A3 Build narrative architecture.
A4 Define slide intent and one primary message per slide.
A5 Rank visual encoding candidates by semantic fit, clarity, evidence and cost.
A6 Plan grid, focal point, object hierarchy and deck rhythm.
A7 Build native editable objects.
A8 Render, inspect and revise.

## Engine B — Reconstruction

B1 Intake reference and record dimensions, crop, quality and provenance.
B2 Extract global design system: grid, palette, typography, imagery and hierarchy.
B3 Segment regions into text, image, shape, chart, background and composite.
B4 Infer editable object types, alternatives and confidence.
B5 Build layer graph for z-order, overlap, masks, clipping and transparency.
B6 Reconstruct geometry, paths, rotation, alignment and crop.
B7 Extract styles and effects.
B8 Produce reconstruction plan with native-object choices and raster exceptions.
B9 Build and render.
B10 Compare composition, geometry, typography, color, crop and hierarchy.
B11 Iterate and document unresolved ambiguity.

## Shared intermediate representation

Each slide contains:
- `intent`: message, audience, narrative role and density profile.
- `canvas`: dimensions, units, safe area and grid.
- `brand`: immutable constraints and scenario tokens.
- `objects[]`: stable ID, semantic type, geometry, style, content, z-order, relationships, editability and provenance.
- `assets[]`: source, license, crop, focal point and transformation history.
- `evidence[]`: claim, value, unit, period, source and confidence.
- `constraints[]`: hard requirements and exceptions.
- `qa_expectations[]`: measurable checks and review notes.

Use normalized coordinates internally and convert to EMU at compile time.

## Visual Encoding Decision Engine

Inputs: semantic relation, entity count, data type, causal strength, audience familiarity, density, evidence quality, brand grammar, assets, editability and production cost.

Candidate families: typography-led statement, quantitative chart, comparison table, process/timeline, hierarchy/network, causal system, annotated photo/product anatomy, map, editorial image composition and hybrid.

Output: ranked candidates, criterion scores, rationale, evidence requirements, anti-patterns and fallback. Do not force one relation label to one diagram.

## Aesthetic Intelligence Engine

Page-level: hierarchy, focal point, balance, alignment, proportion, whitespace, contrast, rhythm, image integration, typography and coherence.
Deck-level: narrative progression, density rhythm, motif consistency, variation and transitions.
Brand-level: fidelity, asset correctness, color/type governance and tone.

Use machine checks for geometry, contrast, overflow and duplication; expert review for taste, originality, relevance and persuasive force. Prefer pairwise comparison over an opaque single beauty score.

## Brand DNA and narrative

Separate immutable constraints (logos, protected colors, trademarks), stable grammar (type, image direction, iconography, geometry) and flexible scenario expression (density, archetypes, accent and motion). Record authority and source; do not infer official rules from one slide.

Model page roles such as cover, thesis, context, evidence, explanation, comparison, implication, recommendation, transition and close. Track information load and visual intensity.

## Evidence and experiments

Every material claim carries source, retrieval date, period, unit, definition, calculation and confidence. Never fabricate missing data.

Every rule has lifecycle status: Hypothesis → Proposed → Tested → Validated → Deprecated, with scope, evidence, fixture, renderer/version, exceptions and revision history.

## Fifteen target modules

1. Design cognition and communication intent
2. Content and evidence extraction
3. Visual encoding decision
4. Layout and composition
5. Aesthetic intelligence
6. Typography
7. Color and effects
8. Image and asset pipeline
9. Vector and geometry
10. Layer and spatial relationships
11. Brand DNA
12. PowerPoint object compiler
13. Dual-engine orchestration
14. QA and visual regression
15. Knowledge graph and experiment registry

## Delivery phases

Phase 1: IR, evidence model, geometry and screenshot annotation.
Phase 2: reconstruction MVP for text, images, basic shapes, fills, lines and z-order.
Phase 3: visual comparison, typography and crop.
Phase 4: creation engine and visual encoding.
Phase 5: brand, deck narrative, advanced effects and charts.
Phase 6: regression suite, reference bank and rule governance.
