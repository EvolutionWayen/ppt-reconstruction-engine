"""Compile a conservative subset of Design Object Model V2 into editable PPTX objects.

Supported in MVP: text, preset shapes (rect/round_rect/ellipse/triangle), straight lines,
and raster images. Unsupported kinds fail closed. Coordinates are normalized to the slide.
This compiler does not certify PowerPoint round-trip editability or rendering fidelity.
"""
from __future__ import annotations

from pathlib import Path
from typing import Any
import re

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt


class CompileError(ValueError):
    """Raised when an object cannot be represented without an unapproved loss."""


SHAPES = {
    "rect": MSO_SHAPE.RECTANGLE,
    "round_rect": MSO_SHAPE.ROUNDED_RECTANGLE,
    "ellipse": MSO_SHAPE.OVAL,
    "triangle": MSO_SHAPE.ISOSCELES_TRIANGLE,
}
ALIGNMENTS = {"left": PP_ALIGN.LEFT, "center": PP_ALIGN.CENTER,
              "right": PP_ALIGN.RIGHT, "justify": PP_ALIGN.JUSTIFY}


def _color(value: str | None) -> RGBColor | None:
    if not value:
        return None
    match = re.fullmatch(r"#?([0-9a-fA-F]{6})", value)
    if not match:
        raise CompileError(f"Invalid RGB color: {value!r}")
    raw = match.group(1)
    return RGBColor(int(raw[0:2], 16), int(raw[2:4], 16), int(raw[4:6], 16))


def _bounds(obj: dict[str, Any], slide_w: int, slide_h: int) -> tuple[int, int, int, int]:
    geometry = obj.get("geometry", {})
    if geometry.get("coordinate_space") != "normalized_canvas":
        raise CompileError(f"{obj.get('object_id')}: MVP requires normalized_canvas coordinates")
    b = geometry.get("bounds", {})
    x, y, w, h = (b.get(k) for k in ("x", "y", "width", "height"))
    if not all(isinstance(v, (int, float)) for v in (x, y, w, h)):
        raise CompileError(f"{obj.get('object_id')}: invalid bounds")
    if w <= 0 or h <= 0 or x < 0 or y < 0 or x + w > 1 or y + h > 1:
        raise CompileError(f"{obj.get('object_id')}: bounds must be positive and inside the canvas")
    return round(x * slide_w), round(y * slide_h), round(w * slide_w), round(h * slide_h)


def _set_fill(shape, fill: dict[str, Any] | None) -> None:
    fill = fill or {"type": "none"}
    kind = fill.get("type", "none")
    if kind == "none":
        shape.fill.background()
    elif kind == "solid":
        color = _color(fill.get("color"))
        if color is None:
            raise CompileError("Solid fill requires a color")
        shape.fill.solid()
        shape.fill.fore_color.rgb = color
    else:
        raise CompileError(f"Fill type {kind!r} is not implemented in compiler MVP")


def _set_line(shape, stroke: dict[str, Any] | None) -> None:
    stroke = stroke or {"dash": "none"}
    if stroke.get("dash") == "none" or not stroke.get("color"):
        shape.line.fill.background()
        return
    color = _color(stroke["color"])
    shape.line.color.rgb = color
    shape.line.width = Pt(float(stroke.get("width_pt", 1)))


def _add_text(slide, obj, x, y, w, h):
    payload = obj["payload"]
    box = slide.shapes.add_textbox(x, y, w, h)
    tf = box.text_frame
    tf.clear()
    insets = payload.get("insets_pt", {})
    tf.margin_top = Pt(insets.get("top_pt", 0))
    tf.margin_right = Pt(insets.get("right_pt", 0))
    tf.margin_bottom = Pt(insets.get("bottom_pt", 0))
    tf.margin_left = Pt(insets.get("left_pt", 0))
    valign = payload.get("vertical_alignment", "top")
    tf.vertical_anchor = {"top": MSO_ANCHOR.TOP, "middle": MSO_ANCHOR.MIDDLE,
                          "bottom": MSO_ANCHOR.BOTTOM}.get(valign, MSO_ANCHOR.TOP)
    for index, paragraph_data in enumerate(payload.get("paragraphs", [])):
        p = tf.paragraphs[0] if index == 0 else tf.add_paragraph()
        p.alignment = ALIGNMENTS.get(paragraph_data.get("alignment", "left"), PP_ALIGN.LEFT)
        p.space_after = Pt(paragraph_data.get("space_after_pt", 0))
        for run_data in paragraph_data.get("runs", []):
            run = p.add_run()
            run.text = run_data.get("text", "")
            font = run.font
            if run_data.get("font_family"):
                font.name = run_data["font_family"]
            if run_data.get("font_size_pt"):
                font.size = Pt(run_data["font_size_pt"])
            font.bold = run_data.get("font_weight") in {"bold", "black", "semibold"}
            font.italic = bool(run_data.get("italic", False))
            color = _color(run_data.get("color"))
            if color:
                font.color.rgb = color
    return box


def compile_document(document: dict[str, Any], output_path: str | Path,
                     slide_width_in: float = 13.333333,
                     slide_height_in: float = 7.5,
                     asset_root: str | Path | None = None) -> dict[str, Any]:
    if document.get("model_version") != "2.0.0":
        raise CompileError("Only Design Object Model 2.0.0 is supported")
    objects = document.get("objects")
    if not isinstance(objects, list):
        raise CompileError("document.objects must be an array")

    prs = Presentation()
    prs.slide_width = Inches(slide_width_in)
    prs.slide_height = Inches(slide_height_in)
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    sw, sh = prs.slide_width, prs.slide_height
    root = Path(asset_root or ".")
    emitted = []
    skipped_hidden = []

    # PowerPoint shape-tree order is back-to-front. Stable sort preserves input order on ties.
    ordered = sorted(enumerate(objects),
                     key=lambda pair: (pair[1].get("layer", {}).get("z_index", 0), pair[0]))
    for _, obj in ordered:
        oid = obj.get("object_id", "<missing-id>")
        if obj.get("layer", {}).get("hidden", False):
            skipped_hidden.append(oid)
            continue
        kind = obj.get("kind")
        x, y, w, h = _bounds(obj, sw, sh)
        payload = obj.get("payload", {})
        if kind == "text":
            shape = _add_text(slide, obj, x, y, w, h)
        elif kind == "shape":
            preset = payload.get("preset")
            if preset not in SHAPES:
                raise CompileError(f"{oid}: unsupported shape preset {preset!r}")
            shape = slide.shapes.add_shape(SHAPES[preset], x, y, w, h)
            _set_fill(shape, payload.get("fill"))
            _set_line(shape, payload.get("stroke"))
        elif kind == "line":
            start, end = payload.get("start", {}), payload.get("end", {})
            sx, sy = int(start.get("x", 0) * sw), int(start.get("y", 0) * sh)
            ex, ey = int(end.get("x", 1) * sw), int(end.get("y", 1) * sh)
            shape = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, sx, sy, ex, ey)
            _set_line(shape, payload.get("stroke"))
        elif kind == "image":
            asset_ref = payload.get("asset_ref")
            if not asset_ref:
                raise CompileError(f"{oid}: image payload requires asset_ref")
            asset = (root / asset_ref).resolve()
            if not asset.is_file():
                raise CompileError(f"{oid}: image asset not found: {asset}")
            shape = slide.shapes.add_picture(str(asset), x, y, width=w, height=h)
        else:
            raise CompileError(f"{oid}: object kind {kind!r} is not supported by compiler MVP")
        shape.name = oid
        rotation = obj.get("geometry", {}).get("transform", {}).get("rotation_deg")
        if rotation:
            shape.rotation = float(rotation)
        emitted.append({"object_id": oid, "kind": kind, "shape_name": shape.name})

    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    prs.save(out)
    return {
        "status": "compiled",
        "output": str(out),
        "slide_count": len(prs.slides),
        "emitted_objects": emitted,
        "skipped_hidden_objects": skipped_hidden,
        "compiler_version": "0.1.0",
        "limitations": [
            "MVP supports text, four preset shapes, straight lines and raster images only.",
            "Gradient fills, advanced effects, freeforms, groups, charts, tables, SVG path conversion and video are not implemented.",
            "Compilation does not prove PowerPoint GUI round-trip editability or cross-renderer visual fidelity."
        ]
    }
