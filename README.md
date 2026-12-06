# PPT Reconstruction Engine

A design-intelligence and engineering system for creating and reconstructing editable PowerPoint presentations.

## Two workflows
- **Creation Engine:** brief/source → evidence and narrative → visual encoding → slide plan → editable PPTX.
- **Reconstruction Engine:** screenshot/reference → visual decomposition → object hypotheses → editable reconstruction plan → editable PPTX.

Both share a design ontology, intermediate representation (IR), brand constraints, PowerPoint object model, compiler and quality assurance.

## Repository map
- [Original v2 source](docs/01-original-v2.md)
- [V2 review and upgrade plan](docs/02-v2-review-and-upgrade.md)
- [V3 architecture](docs/03-v3-system-architecture.md)
- [Screenshot reconstruction method](docs/04-screenshot-to-editable-ppt.md)
- [PowerPoint technical standards](docs/05-powerpoint-technical-standards.md)
- [Quality assurance](docs/06-quality-assurance.md)
- [Chinese PPT design case library](docs/cases/README.md)
- [Machine-readable style profiles](docs/cases/style-profiles.yaml)
- [AI operator Skill](SKILL.md)

## Design Object Model and mapping
- [Schema contracts](schemas/README.md)
- [V2 object model validator](validators/object_model_v2.py)
- [PowerPoint mapping engine](powerpoint-mapping/README.md)
- [Mapping planner](validators/powerpoint_mapping.py)

## PPTX Compiler & Renderer
- [Compiler](pptx_compiler/compiler.py) — editable text, preset shapes, connectors and raster picture objects.
- [OOXML package inspector](validators/pptx_package.py).
- [LibreOffice renderer](renderers/libreoffice.py) — PDF and PNG render output.
- [PPTX MVP fixture](examples/pptx-mvp/demo-document.json).

## Visual QA & Regression Engine V1
- [Visual QA documentation](visual-qa/README.md)
- [Object-level layout QA](validators/visual_qa.py)
- [Pixel regression comparison](validators/visual_regression.py)
- [QA test suite](tests/test_visual_qa.py)
- [Regression test suite](tests/test_visual_regression.py)
- [QA fixture](examples/visual-qa/demo-document.json)

## Aesthetic Intelligence Engine (AIE) V1
AIE separates deterministic design measurements from subjective expert judgment. It does not produce a misleading aggregate beauty score.

- [AIE architecture and limitations](aesthetic-engine/README.md)
- [Machine-readable rule registry](aesthetic-engine/rules.v1.json)
- [Corporate report profile](aesthetic-engine/profiles/corporate-report.json)
- [AIE analyzer](validators/aesthetic_qa.py)
- [AIE tests](tests/test_aesthetic_qa.py)
- [AIE fixture](examples/aesthetic-qa/demo-document.json)

Run AIE locally:

    python validators/aesthetic_qa.py examples/aesthetic-qa/demo-document.json --brand examples/aesthetic-qa/demo-brand.json --profile aesthetic-engine/profiles/corporate-report.json --output /tmp/aie-report.json

Run the full test suite:

    python -m pip install jsonschema python-pptx lxml pillow
    python -m unittest discover -s tests -v
    python validators/validate_object_schemas.py

CI validates schemas, tests, mapping plans, PPTX compilation, OOXML package structure, LibreOffice rendering, Visual QA, AIE measurements and deterministic pixel regression.

## Aesthetic Intelligence Engine V1
- [AIE architecture and scoring boundaries](aesthetic-engine/README.md)
- [Machine-readable AIE rules](aesthetic-engine/rules.v1.json)
- [Premium editorial profile](aesthetic-engine/profiles/premium-editorial.json)
- [AIE evaluator](validators/aesthetic_qa.py)
- [AIE fixture](examples/aesthetic-qa/demo-document.json)

Run locally:

```bash
python validators/aesthetic_qa.py examples/aesthetic-qa/demo-document.json --profile aesthetic-engine/profiles/premium-editorial.json --output /tmp/aesthetic-report.json
```

AIE reports measurable typography, layout grammar, information-density and declared-color indicators. It deliberately does not produce an overall beauty score.

## Evidence and scoring boundaries
- Geometry and overlap checks are bounding-box heuristics.
- Text overflow is an estimate; font metrics and line shaping affect actual results.
- AIE composition, density, typography and color metrics are measurements, not perceptual truth.
- Brand-token exact matching does not understand approved tints or semantic exceptions.
- Subjective hierarchy, balance, reading path, image focal-point protection and art direction require expert/vision review.
- Pixel regression depends on renderer version, fonts, antialiasing, DPI and export settings.
- LibreOffice rendering and OOXML inspection do not certify Microsoft PowerPoint round-trip editability.

Do not represent heuristic metrics as expert aesthetic judgments. Distinguish proposed, implemented, tested and validated behavior.
