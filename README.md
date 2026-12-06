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

The first writer implementation compiles a conservative subset of DOM V2 into a real PPTX using native PowerPoint objects.

**Supported now**
- Text boxes with editable paragraphs/runs and basic font formatting.
- Native preset shapes: rectangle, rounded rectangle, ellipse and triangle.
- Straight native connectors.
- Raster images as editable picture objects.
- Normalized canvas geometry, rotation, hidden-object skipping and back-to-front z-order emission.
- Fail-closed behavior for unsupported object kinds, geometry and fill modes.

**Not yet supported**
- Gradient fills, advanced text effects, freeform/custom geometry, SVG path conversion, groups, charts, tables, video, masks and complex effects.
- PowerPoint GUI reopen/edit/resave round-trip.
- Pixel-level comparison across PowerPoint and LibreOffice renderers.

Files:
- [Compiler package](pptx_compiler/)
- [Compiler implementation](pptx_compiler/compiler.py)
- [Package inspector](validators/pptx_package.py)
- [Compiler tests](tests/test_pptx_compiler.py)
- [Demo document](examples/pptx-mvp/demo-document.json)

Run locally:

```bash
python -m pip install python-pptx lxml jsonschema
python -m unittest discover -s tests -v
python validators/validate_object_schemas.py
python -m pptx_compiler.cli examples/pptx-mvp/demo-document.json /tmp/compiler-demo.pptx
python validators/pptx_package.py /tmp/compiler-demo.pptx
```

The package inspector checks ZIP integrity, required PresentationML parts, slide count, native object counts, text runs and shape-tree order. This is package-level evidence only. It does not certify PowerPoint application round-trip editability, renderer fidelity, font availability or semantic correctness of every visual relationship.

## Evidence policy

Distinguish proposed, implemented, tested and validated behavior. A successful compile means a PPTX package was written; a successful package inspection means expected package structures were found. Neither means that every feature works identically in Microsoft PowerPoint. Never claim test results or capabilities that have not been executed in the declared environment.
