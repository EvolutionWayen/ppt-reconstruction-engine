# Quality Assurance and Visual Regression

## Four acceptance layers

**Content integrity:** claims trace to sources; figures, dates, units and definitions are correct; calculations reproducible; uncertainty visible; no fabricated data.

**Information/narrative integrity:** each slide has a clear message; hierarchy and argument cohere; visual encoding fits information; no missing steps, duplicate claims or empty placeholders; deck progression is purposeful.

**Technical integrity:** PPTX opens; objects, relationships and media are valid; no unintended overflow/collision; editability meets requirement; renderer compatibility verified.

**Visual/presentation quality:** hierarchy, balance, alignment, proportion, typography, color, contrast, image integration, rhythm, coherence, brand fidelity and projection readability.

## Severity

- **P0 Blocker:** factual error, broken file, missing essential content, severe overlap, unreadable critical text or corrupted relationship.
- **P1 Major:** weak hierarchy, significant imbalance, poor crop, inconsistent brand treatment or important editability gap.
- **P2 Polish:** minor spacing/alignment or low-impact stylistic inconsistency.

No unresolved P0 may pass. P1 requires remediation or explicit acceptance.

## Machine gates

Bounds/safe area, overflow, font substitution, contrast estimate on composited background, duplicate text, empty placeholders, suspicious overlaps, missing media relationships, chart/table editability, slide/section requirements and source citation presence. Machine gates must not claim to measure subjective taste reliably.

## Expert aesthetic review

Review message clarity, focal hierarchy, composition, balance, proportion, spacing, typographic quality, tonal control, image choice/crop, originality, distinctiveness and brand/audience fit. Record evidence. Use pairwise comparisons for alternatives.

## Visual regression

1. Freeze inputs and design tokens.
2. Build PPTX.
3. Render with named renderer/version/settings.
4. Compare approved baseline.
5. Produce full-slide and region overlays/differences.
6. Classify expected/unexpected deltas.
7. Review high-impact changes.
8. Update baseline only with reviewer approval.

## Deck-level review

Check narrative arc, transitions, density variation, repeated archetypes, motif consistency, fatigue, opening promise and final action. Repetition can be intentional; avoid mechanical anti-repeat rules.

## Fixtures

Maintain simple text/shape slides, complex layered cut-outs, dense Chinese report pages, charts/tables, brand-sensitive slides, font fallback, transparent PNG/SVG, intentional overlap and off-canvas bleed.

## Release gate

All P0 pass; P1 resolved or accepted; source/build traceable; regression reviewed; editability and renderer compatibility confirmed; limitations disclosed.
