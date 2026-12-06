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
This layer deliberately separates deterministic technical checks from subjective design judgment.

- [Visual QA documentation](visual-qa/README.md)
- [Object-level layout QA](validators/visual_qa.py)
- [Pixel regression comparison](validators/visual_regression.py)
- [QA test suite](tests/test_visual_qa.py)
- [Regression test suite](tests/test_visual_regression.py)
- [QA fixture](examples/visual-qa/demo-document.json)

Run locally:

```bash
python -m pip install jsonschema python-pptx lxml pillow
python -m unittest discover -s tests -v
python validators/validate_object_schemas.py
python validators/visual_qa.py examples/visual-qa/demo-document.json --output /tmp/visual-qa.json
python -m pptx_compiler.cli examples/pptx-mvp/demo-document.json /tmp/compiler-demo.pptx
python validators/pptx_package.py /tmp/compiler-demo.pptx
python -m renderers.libreoffice /tmp/compiler-demo.pptx /tmp/rendered
python validators/visual_regression.py /tmp/reference.png /tmp/rendered/compiler-demo-slide-1.png --diff /tmp/diff.png
```

CI validates schemas, tests, mapping plans, PPTX compilation, OOXML package structure, LibreOffice rendering, object-level QA and a deterministic identical-image regression baseline.

## Evidence and scoring boundaries
- Geometry and overlap checks are deterministic bounding-box heuristics.
- Text overflow is an estimate; font metrics and line shaping can change actual results.
- Pixel regression is sensitive to renderer version, fonts, antialiasing, DPI and export settings.
- The engine does not yet score subjective aesthetics, semantic hierarchy, brand fit, or image focal-point obstruction.
- A passing LibreOffice render does not certify Microsoft PowerPoint round-trip editability or pixel equivalence.

Do not represent heuristic layout scores as expert aesthetic judgments. Distinguish proposed, implemented, tested and validated behavior.
