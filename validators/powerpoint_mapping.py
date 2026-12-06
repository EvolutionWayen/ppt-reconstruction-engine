"""Capability-aware mapping planner: Design Object Model V2 -> PresentationML target plan.

This module plans mappings only. It does not write OOXML or certify editability.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

RULES: dict[str, dict[str, Any]] = {
    "text": {"target": "sp", "strategy": "native", "required": {"text_body", "paragraph_runs"}, "editable": "fully_native"},
    "shape": {"target": "sp", "strategy": "native", "required": {"shape_geometry"}, "editable": "fully_native"},
    "freeform": {"target": "sp", "strategy": "native", "required": {"custom_geometry"}, "editable": "fully_native"},
    "line": {"target": "cxnSp", "strategy": "native", "required": {"connector_geometry"}, "editable": "fully_native"},
    "image": {"target": "pic", "strategy": "native", "required": {"image_asset"}, "editable": "partially_editable"},
    "svg": {"target": "pic", "strategy": "svg_embed", "required": {"svg_asset"}, "editable": "partially_editable"},
    "group": {"target": "grpSp", "strategy": "native", "required": {"child_objects", "group_transform"}, "editable": "fully_native"},
    "chart": {"target": "graphicFrame", "strategy": "native", "required": {"chart_data"}, "editable": "fully_native"},
    "table": {"target": "graphicFrame", "strategy": "native", "required": {"table_cells"}, "editable": "fully_native"},
    "icon": {"target": "sp", "strategy": "vector_conversion", "required": {"icon_vector_asset"}, "editable": "fully_native"},
    "video": {"target": "pic", "strategy": "native_with_extensions", "required": {"media_asset", "media_relationships"}, "editable": "partially_editable"},
}

TARGETS = {
    "text": "sp", "shape": "sp", "freeform": "sp", "line": "cxnSp",
    "image": "pic", "svg": "pic", "group": "grpSp",
    "chart": "graphicFrame", "table": "graphicFrame", "icon": "sp", "video": "pic",
}


def resolve_object(obj: dict[str, Any], supported_features: set[str]) -> dict[str, Any]:
    oid = obj.get("object_id", "unknown")
    kind = obj.get("kind")
    req = obj.get("requirements") or {}
    rule = RULES.get(kind)
    if not rule:
        return {"object_id": oid, "status": "unsupported", "reason": f"Unknown object kind: {kind}"}

    required = set(rule["required"]) | set(req.get("features", []))
    missing = sorted(required - supported_features)
    must_edit = bool(req.get("must_remain_editable", False))
    allow_raster = bool(req.get("allow_rasterization", False))

    # SVG-as-picture is scalable but its internal paths are not individual PowerPoint shapes.
    if kind == "svg" and must_edit:
        if "svg_to_native_shapes" in supported_features:
            return {
                "object_id": oid, "status": "planned", "target_kind": "sp",
                "strategy": "vector_conversion", "editability_level": "fully_native",
                "assessment": "inferred", "missing_features": [],
                "notes": ["Convert SVG paths to native DrawingML custom geometry; verify path fidelity after export."]
            }
        missing = sorted(set(missing) | {"svg_to_native_shapes"})

    if not missing:
        level = rule["editable"]
        if kind == "svg":
            level = "partially_editable"
        return {
            "object_id": oid, "status": "planned", "target_kind": rule["target"],
            "strategy": rule["strategy"], "editability_level": level,
            "assessment": "inferred", "missing_features": [],
            "notes": ["Mapping plan only; editability must be proven by package inspection and round-trip test."]
        }

    # Raster fallback is an explicit last resort and may not satisfy editable-object requirements.
    if allow_raster and not must_edit and "rasterize" in supported_features:
        return {
            "object_id": oid, "status": "planned_with_loss", "target_kind": "pic",
            "strategy": "raster_fallback", "editability_level": "raster_only",
            "assessment": "inferred", "missing_features": missing,
            "notes": ["Raster fallback explicitly permitted; record rasterized ratio, source retention, and fidelity loss."]
        }

    return {
        "object_id": oid, "status": "unsupported", "target_kind": TARGETS.get(kind, "unknown"),
        "strategy": "unsupported", "editability_level": "unknown",
        "assessment": "unknown", "missing_features": missing,
        "reason": "Required exporter capabilities are missing and no permitted fallback satisfies the request."
    }


def create_plan(request: dict[str, Any]) -> dict[str, Any]:
    env = request.get("environment") or {}
    supported = set(env.get("supported_features", []))
    plans = [resolve_object(obj, supported) for obj in request.get("objects", [])]
    statuses = {p["status"] for p in plans}
    overall = "blocked" if "unsupported" in statuses else ("degraded" if "planned_with_loss" in statuses else "planned")
    return {
        "mapping_engine_version": "1.0.0",
        "model_version": request.get("model_version"),
        "environment": env,
        "status": overall,
        "object_plans": plans,
        "disclaimer": "This is a mapping plan, not a generated or validated PPTX."
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("request", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    try:
        request = json.loads(args.request.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    plan = create_plan(request)
    rendered = json.dumps(plan, ensure_ascii=False, indent=2) + "\\n"
    if args.output:
        args.output.write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")
    return 1 if plan["status"] == "blocked" else 0


if __name__ == "__main__":
    raise SystemExit(main())
