# PPT Reconstruction Engine

A design-intelligence and engineering system for creating and reconstructing editable PowerPoint presentations.

## Two workflows

- **Creation Engine:** brief/source → evidence and narrative → visual encoding → slide plan → editable PPTX.
- **Reconstruction Engine:** screenshot/reference → visual decomposition → object hypotheses → editable reconstruction plan → editable PPTX.

Both share a design ontology, intermediate representation (IR), brand constraints, PowerPoint object model, compiler and quality assurance.

## Repository map

- [Original v2 source](docs/01-original-v2.md) — verbatim archived article.
- [V2 review and upgrade plan](docs/02-v2-review-and-upgrade.md).
- [V3 architecture](docs/03-v3-system-architecture.md).
- [Screenshot reconstruction method](docs/04-screenshot-to-editable-ppt.md).
- [PowerPoint technical standards](docs/05-powerpoint-technical-standards.md).
- [Quality assurance](docs/06-quality-assurance.md).
- [Chinese PPT design case library](docs/cases/README.md).
- [Machine-readable style profiles](docs/cases/style-profiles.yaml).
- [Style-system mapping](docs/cases/05-style-system-mapping.md).
- [AI operator Skill](SKILL.md).

## Machine-readable contracts

The initial JSON Schema contract set is in [schemas/README.md](schemas/README.md). V0.1 is an initial proposal. V2 adds type-specific payloads, spatial relationships, layer order, visual effects, export mapping and editability assessment. Structural and semantic validation do not prove rendered fidelity or GUI editability.

## PowerPoint Object Mapping Engine

The mapping layer converts DOM V2 objects into explicit PresentationML export plans. It is capability-aware and refuses silent rasterization when editability is required.

- [Mapping engine overview](powerpoint-mapping/README.md)
- [Mapping rules](powerpoint-mapping/mapping-rules.v1.json)
- [Capability matrix](powerpoint-mapping/capability-matrix.v1.json)
- [Mapping planner](validators/powerpoint_mapping.py)

## PPTX Compiler & Renderer — MVP

The first writer implementation compiles a conservative subset of DOM V2 into real PPTX native objects.

Compiler currently supports editable text boxes, four preset shapes, straight connectors, raster picture objects, normalized canvas geometry, rotation, hidden-object skipping and back-to-front z-order. Unsupported kinds and fill modes fail closed instead of silently flattening.

Renderer currently supports LibreOffice headless PPTX-to-PDF conversion and Poppler PDF-to-PNG rasterization. It records renderer version, DPI, page count and pixel dimensions.

- [Compiler package](pptx_compiler/)
- [Compiler implementation](pptx_compiler/compiler.py)
- [PPTX package inspector](validators/pptx_package.py)
- [LibreOffice renderer](renderers/libreoffice.py)
- [Compiler and renderer tests](tests/)
- [PPTX MVP fixture](examples/pptx-mvp/demo-document.json)

Run locally:

```bash
python -m pip install jsonschema python-pptx lxml pillow
python -m unittest discover -s tests -v
python validators/validate_object_schemas.py
python -m pptx_compiler.cli examples/pptx-mvp/demo-document.json /tmp/compiler-demo.pptx
python validators/pptx_package.py /tmp/compiler-demo.pptx
python -m renderers.libreoffice /tmp/compiler-demo.pptx /tmp/rendered --report /tmp/render-report.json
```

For rendering, install LibreOffice Impress and Poppler (pdftoppm). GitHub Actions runs schema checks, unit tests, mapping-plan validation, PPTX compilation, OOXML package inspection and a LibreOffice render smoke test.

**Evidence boundary:** package inspection confirms expected OOXML structures; LibreOffice smoke rendering confirms the file can be rendered by that engine. Neither proves Microsoft PowerPoint GUI round-trip editability or identical rendering across applications. Gradient fills, freeforms, SVG path conversion, groups, charts, tables, video, advanced effects and visual golden-image comparison remain future work.

## Evidence policy

Distinguish proposed, implemented, tested and validated behavior. Never claim test results or capabilities that have not been executed in the declared environment.
