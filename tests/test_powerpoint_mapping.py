import unittest

from validators.powerpoint_mapping import create_plan, resolve_object


class MappingPlannerTests(unittest.TestCase):
    def test_text_maps_to_native_shape_when_capabilities_exist(self):
        result = resolve_object(
            {"object_id": "t1", "kind": "text", "requirements": {"features": []}},
            {"text_body", "paragraph_runs"},
        )
        self.assertEqual(result["status"], "planned")
        self.assertEqual(result["target_kind"], "sp")
        self.assertEqual(result["strategy"], "native")

    def test_chart_blocks_without_editable_data_capability(self):
        result = resolve_object(
            {"object_id": "c1", "kind": "chart", "requirements": {"must_remain_editable": True}},
            set(),
        )
        self.assertEqual(result["status"], "unsupported")
        self.assertIn("chart_data", result["missing_features"])

    def test_raster_fallback_requires_explicit_permission(self):
        result = resolve_object(
            {"object_id": "x1", "kind": "svg", "requirements": {"allow_rasterization": True}},
            {"rasterize"},
        )
        self.assertEqual(result["status"], "planned_with_loss")
        self.assertEqual(result["editability_level"], "raster_only")

    def test_editable_svg_uses_native_vector_conversion(self):
        result = resolve_object(
            {"object_id": "s1", "kind": "svg", "requirements": {"must_remain_editable": True}},
            {"svg_asset", "svg_to_native_shapes"},
        )
        self.assertEqual(result["strategy"], "vector_conversion")
        self.assertEqual(result["target_kind"], "sp")

    def test_editable_svg_does_not_silently_rasterize(self):
        result = resolve_object(
            {"object_id": "s1", "kind": "svg", "requirements": {
                "must_remain_editable": True, "allow_rasterization": True}},
            {"rasterize"},
        )
        self.assertEqual(result["status"], "unsupported")

    def test_plan_reports_blocked_when_any_object_unsupported(self):
        plan = create_plan({"model_version": "2.0.0", "environment": {"supported_features": []},
                            "objects": [{"object_id": "t1", "kind": "text"}]})
        self.assertEqual(plan["status"], "blocked")


if __name__ == "__main__":
    unittest.main()
