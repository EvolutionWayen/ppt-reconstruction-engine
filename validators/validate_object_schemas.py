"""Validate V2 JSON Schemas and the checked-in V2 object fixture."""
from __future__ import annotations

import json
from pathlib import Path

from jsonschema import Draft202012Validator
from referencing import Registry, Resource

ROOT = Path(__file__).resolve().parents[1]
SCHEMAS = ROOT / "schemas"
COMMON = json.loads((SCHEMAS / "common.schema.json").read_text(encoding="utf-8"))
OBJECT = json.loads((SCHEMAS / "object-v2.schema.json").read_text(encoding="utf-8"))
DOCUMENT = json.loads((SCHEMAS / "object-model-v2-document.schema.json").read_text(encoding="utf-8"))
FIXTURE = json.loads((ROOT / "examples/schema-v2/text-with-layering.json").read_text(encoding="utf-8"))

for schema in (COMMON, OBJECT, DOCUMENT):
    Draft202012Validator.check_schema(schema)

registry = Registry().with_resource(COMMON["$id"], Resource.from_contents(COMMON))
registry = registry.with_resource(OBJECT["$id"], Resource.from_contents(OBJECT))
validator = Draft202012Validator(DOCUMENT, registry=registry)
document = {"model_version": "2.0.0", "objects": [FIXTURE]}
errors = sorted(validator.iter_errors(document), key=lambda error: list(error.path))
if errors:
    for error in errors:
        path = ".".join(str(part) for part in error.absolute_path) or "$"
        print(f"FAIL {path}: {error.message}")
    raise SystemExit(1)

print("PASS: Draft 2020-12 schemas and V2 object fixture")
