import tempfile
import unittest
from pathlib import Path

from pptx_compiler import CompileError, compile_document
from validators.pptx_package import inspect_pptx


def obj(oid, kind, z, payload, bounds=None):
    return {
        "model_version": "2.0.0", "object_id": oid, "kind": kind,
        "geometry": {"coordinate_space": "normalized_canvas",
                     "bounds": bounds or {"x": 0.1, "y": 0.1, "width": 0.5, "height": 0.2},
                     "transform": {"rotation_deg": 0}},
        "layer": {"z_index": z, "render_order": z, "hidden": False},
        "payload": payload
    }


class PptxCompilerTests(unittest.TestCase):
    def test_compiles_native_text_shape_and_line(self):
        doc = {"model_version": "2.0.0", "objects": [
            obj("backplate", "shape", 1, {"preset": "rect",
                "fill": {"type": "solid", "color": "#112233"},
                "stroke": {"dash": "none"}}),
            obj("headline", "text", 2, {"paragraphs": [{"runs": [
                {"text": "Editable headline", "font_size_pt": 28, "font_weight": "bold",
                 "color": "#FFFFFF"}]}]}),
            obj("rule", "line", 3, {"start": {"x": 0.1, "y": 0.5},
                "end": {"x": 0.9, "y": 0.5}, "stroke": {"color": "#FF0000", "width_pt": 2}})
        ]}
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "demo.pptx"
            result = compile_document(doc, path)
            report = inspect_pptx(path)
            self.assertEqual(result["status"], "compiled")
            self.assertEqual(report["slide_count"], 1)
            self.assertEqual(report["slides"][0]["native_shapes"], 2)
            self.assertEqual(report["slides"][0]["connectors"], 1)
            self.assertEqual(report["slides"][0]["text_runs"], 1)
            self.assertEqual(report["slides"][0]["shape_tree_order"],
                             ["backplate", "headline", "rule"])

    def test_rejects_unsupported_kind_instead_of_rasterizing(self):
        doc = {"model_version": "2.0.0", "objects": [
            obj("complex-group", "group", 1, {})]}
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(CompileError):
                compile_document(doc, Path(tmp) / "fail.pptx")

    def test_rejects_out_of_canvas_geometry(self):
        doc = {"model_version": "2.0.0", "objects": [
            obj("bad", "shape", 1, {"preset": "rect"},
                {"x": 0.8, "y": 0.1, "width": 0.4, "height": 0.2})]}
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(CompileError):
                compile_document(doc, Path(tmp) / "fail.pptx")


if __name__ == "__main__":
    unittest.main()
