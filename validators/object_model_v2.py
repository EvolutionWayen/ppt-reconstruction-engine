"""Semantic validation for Design Object Model 2.0 documents.

This validator complements JSON Schema. It intentionally uses only Python's
standard library so it can run in CI without a third-party dependency.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any


EXPECTED_TARGETS = {
    "text": {"sp"},
    "shape": {"sp"},
    "line": {"cxnSp", "sp"},
    "image": {"pic"},
    "svg": {"pic", "graphicFrame", "contentPart"},
    "freeform": {"sp"},
    "group": {"grpSp"},
    "chart": {"graphicFrame"},
    "table": {"graphicFrame"},
    "video": {"pic", "contentPart", "oleObject"},
    "icon": {"pic", "sp"},
    "unknown": {"unknown", "unsupported"},
}


def validate_document(document: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    if document.get("model_version") != "2.0.0":
        errors.append("document.model_version must be 2.0.0")
    objects = document.get("objects")
    if not isinstance(objects, list):
        return errors + ["document.objects must be an array"]

    by_id: dict[str, dict[str, Any]] = {}
    for index, obj in enumerate(objects):
        if not isinstance(obj, dict):
            errors.append(f"objects[{index}] must be an object")
            continue
        oid = obj.get("object_id")
        if not isinstance(oid, str) or not oid:
            errors.append(f"objects[{index}].object_id must be a non-empty string")
            continue
        if oid in by_id:
            errors.append(f"duplicate object_id: {oid}")
        else:
            by_id[oid] = obj

    # Reference integrity, type-to-export mapping, and editability claims.
    for oid, obj in by_id.items():
        kind = obj.get("kind")
        mapping = obj.get("powerpoint_mapping") or {}
        target = mapping.get("target_kind")
        allowed = EXPECTED_TARGETS.get(kind, set())
        if allowed and target not in allowed:
            errors.append(f"{oid}: target_kind {target!r} is incompatible with kind {kind!r}")

        editability = obj.get("editability") or {}
        if editability.get("level") == "fully_native":
            if mapping.get("strategy") not in {"native", "native_with_extensions"}:
                errors.append(f"{oid}: fully_native requires a native export strategy")
            if editability.get("rasterized_ratio", 0) != 0:
                errors.append(f"{oid}: fully_native cannot have rasterized_ratio > 0")
            if not editability.get("roundtrip_test_ref"):
                errors.append(f"{oid}: fully_native requires roundtrip_test_ref")

        geometry = obj.get("geometry") or {}
        bounds = geometry.get("bounds") or {}
        if geometry.get("coordinate_space") in {"normalized_canvas", "normalized_parent"}:
            for key in ("width", "height"):
                value = bounds.get(key)
                if isinstance(value, (int, float)) and value > 1:
                    errors.append(f"{oid}: normalized {key} cannot exceed 1")
            if geometry.get("coordinate_space") == "normalized_parent":
                for key in ("x", "y", "width", "height"):
                    value = bounds.get(key)
                    if isinstance(value, (int, float)) and not 0 <= value <= 1:
                        errors.append(f"{oid}: normalized_parent {key} must be within 0..1")

        payload = obj.get("payload") or {}
        if kind == "image":
            crop = payload.get("crop") or {}
            left, right = crop.get("left", 0), crop.get("right", 0)
            top, bottom = crop.get("top", 0), crop.get("bottom", 0)
            if left + right >= 1:
                errors.append(f"{oid}: image crop removes the full source width")
            if top + bottom >= 1:
                errors.append(f"{oid}: image crop removes the full source height")

        for rel in obj.get("relationships", []):
            target_id = rel.get("target_id")
            if target_id == oid:
                errors.append(f"{oid}: self-referential relationship is not allowed")
            elif target_id not in by_id:
                errors.append(f"{oid}: relationship target {target_id!r} does not exist")
            elif rel.get("type") == "occludes":
                other_z = (by_id[target_id].get("layer") or {}).get("z_index")
                this_z = (obj.get("layer") or {}).get("z_index")
                if isinstance(other_z, int) and isinstance(this_z, int) and this_z <= other_z:
                    errors.append(f"{oid}: occludes target {target_id} but is not above it in z-order")
            elif rel.get("type") == "occluded_by":
                other_z = (by_id[target_id].get("layer") or {}).get("z_index")
                this_z = (obj.get("layer") or {}).get("z_index")
                if isinstance(other_z, int) and isinstance(this_z, int) and this_z >= other_z:
                    errors.append(f"{oid}: marked occluded_by {target_id} but is not below it in z-order")

        if kind == "group":
            child_ids = payload.get("child_ids", [])
            if oid in child_ids:
                errors.append(f"{oid}: group cannot contain itself")
            for child_id in child_ids:
                if child_id not in by_id:
                    errors.append(f"{oid}: group child {child_id!r} does not exist")

    # Containment graph cycle detection across group payloads.
    graph = {
        oid: [child for child in ((obj.get("payload") or {}).get("child_ids", []))
              if child in by_id]
        for oid, obj in by_id.items() if obj.get("kind") == "group"
    }
    visiting: set[str] = set()
    visited: set[str] = set()

    def visit(node: str) -> None:
        if node in visiting:
            errors.append(f"group containment cycle detected at {node}")
            return
        if node in visited:
            return
        visiting.add(node)
        for child in graph.get(node, []):
            if child in graph:
                visit(child)
        visiting.remove(node)
        visited.add(node)

    for node in graph:
        visit(node)

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("document", type=Path, help="JSON document containing model_version and objects")
    args = parser.parse_args()
    try:
        document = json.loads(args.document.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    errors = validate_document(document)
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print("PASS: Design Object Model 2.0 semantic checks")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
