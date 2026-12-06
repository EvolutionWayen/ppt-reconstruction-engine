# PPT Reconstruction Engine

A design-intelligence and engineering system for creating and reconstructing editable PowerPoint presentations.

## Two workflows

- **Creation Engine:** brief/source → evidence and narrative → visual encoding → slide plan → editable PPTX.
- **Reconstruction Engine:** screenshot/reference → visual decomposition → object hypotheses → editable reconstruction plan → editable PPTX.

Both share a design ontology, intermediate representation (IR), brand constraints, PowerPoint object model, compiler and quality assurance.

## Repository map

- [Original v2 source](docs/01-original-v2.md) — verbatim archived article.
- [V2 review and upgrade plan](docs/02-v2-review-and-upgrade.md) — critical review and proposed improvements.
- [V3 architecture](docs/03-v3-system-architecture.md) — dual-engine target architecture.
- [Screenshot reconstruction method](docs/04-screenshot-to-editable-ppt.md).
- [PowerPoint technical standards](docs/05-powerpoint-technical-standards.md).
- [Quality assurance](docs/06-quality-assurance.md).
- [Chinese PPT design case library](docs/cases/README.md) — research on Ruip, Pangmen Zuodao, Wo Dong Ge P and Qiuye PPT; includes real public cases, style rules, reproduction exercises and evaluation criteria.
- [Machine-readable style profiles](docs/cases/style-profiles.yaml) — four research-derived style strategies and selection/QA gates.
- [Style-system mapping](docs/cases/05-style-system-mapping.md) — converts public design methods into engine style profiles and evaluation logic.
- [AI operator Skill](SKILL.md).

## Machine-readable contracts

The initial JSON Schema contract set is in [`schemas/README.md`](schemas/README.md). It defines the shared object model and payloads consumed by creation, reconstruction and QA workflows. Version 0.1.0 is an initial proposal; it has not yet been validated against a production compiler or renderer.

## Evidence and implementation policy

This repository distinguishes source-archived claims, observations, inferences, proposals, implemented code, tested behavior and validated rules. Numeric thresholds in the source article remain source proposals until independently tested. Referenced local screenshots, telemetry, PPTX examples and code are not considered present unless separately committed.

## Principles

1. Preserve original source material.
2. Separate observation, inference, proposal and verified fact.
3. Prefer editable native PowerPoint objects over flattened slide images.
4. Model meaning and relationships before visual styling.
5. Evaluate aesthetics with both measurable checks and expert review.
6. Validate rendered output in declared target environments.
7. Never invent data, brand assets, test results or implementation status.
8. Learn abstract design principles from public examples; do not reproduce protected slide artwork, characters, templates, logos or assets without permission.

## Design Object Model 2.0

The V0.1 contracts remain intact for backward compatibility. V2 introduces a richer, renderer-independent object representation with explicit type-specific payloads, spatial relationships, layer order, visual effects, PowerPoint export mapping, and editability assessment.

- [Object Model V2 schema](schemas/object-v2.schema.json)
- [V0.1 → V2 migration guide](schemas/object-model-v2-migration.md)
- [V2 text/layering fixture](examples/schema-v2/text-with-layering.json)

V2 is a proposed contract, not yet a validated production format. JSON Schema checks structural shape only; semantic graph integrity, OOXML output, rendering fidelity, and actual editability require separate tests.

### V2 semantic validation

- [Document envelope schema](schemas/object-model-v2-document.schema.json)
- [Semantic validator](validators/object_model_v2.py)
- [Validator tests](tests/test_object_model_v2.py)

Run semantic checks with:

```bash
python validators/object_model_v2.py path/to/object-model-v2-document.json
python -m unittest discover -s tests -v
```

The semantic validator complements JSON Schema by checking object references, group containment cycles, occlusion order, export target compatibility, crop bounds, and evidence required for fully-native editability claims. JSON Schema validation must still run separately.

## PowerPoint Object Mapping Engine

The mapping layer converts DOM V2 objects into explicit PresentationML export plans. It is capability-aware and refuses silent rasterization when editability is required.

- [Mapping engine overview](powerpoint-mapping/README.md)
- [Mapping rules](powerpoint-mapping/mapping-rules.v1.json)
- [Capability matrix](powerpoint-mapping/capability-matrix.v1.json)
- [Mapping decisions](powerpoint-mapping/decision-record.md)
- [Technical references](powerpoint-mapping/references.md)
- [Mapping planner](validators/powerpoint_mapping.py)
- [Mapping planner tests](tests/test_powerpoint_mapping.py)

Run locally:

```bash
python -m pip install jsonschema
python -m unittest discover -s tests -v
python validators/validate_object_schemas.py
python validators/powerpoint_mapping.py examples/mapping-v1/mapping-request.json
```

GitHub Actions runs unit tests and Draft 2020-12 fixture validation when relevant files change. The mapping planner creates an export plan only; a PPTX writer, OOXML package inspection, renderer comparison, and editability round-trip are still required.
