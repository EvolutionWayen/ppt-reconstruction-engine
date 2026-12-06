import unittest

from validators.object_model_v2 import validate_document


def obj(object_id, kind="shape", z=1, target="sp", strategy="native"):
    return {
        "object_id": object_id,
        "kind": kind,
        "layer": {"z_index": z, "render_order": z},
        "powerpoint_mapping": {"target_kind": target, "strategy": strategy},
        "editability": {"level": "partially_editable", "assessment": "declared"},
        "geometry": {"coordinate_space": "normalized_canvas",
                     "bounds": {"x": 0.1, "y": 0.1, "width": 0.3, "height": 0.2}},
        "payload": {"preset": "rect"} if kind == "shape" else {},
        "relationships": [],
    }


class ObjectModelV2Tests(unittest.TestCase):
    def test_valid_document(self):
        self.assertEqual(validate_document({"model_version": "2.0.0", "objects": [obj("a")]}), [])

    def test_missing_relationship_target(self):
        a = obj("a")
        a["relationships"] = [{"type": "overlaps", "target_id": "missing"}]
        self.assertTrue(any("does not exist" in e for e in validate_document(
            {"model_version": "2.0.0", "objects": [a]})))

    def test_occlusion_must_match_z_order(self):
        front, back = obj("front", z=1), obj("back", z=2)
        front["relationships"] = [{"type": "occludes", "target_id": "back"}]
        self.assertTrue(any("not above it" in e for e in validate_document(
            {"model_version": "2.0.0", "objects": [front, back]})))

    def test_group_cycle(self):
        a, b = obj("a", kind="group", target="grpSp"), obj("b", kind="group", target="grpSp")
        a["payload"], b["payload"] = {"child_ids": ["b"]}, {"child_ids": ["a"]}
        self.assertTrue(any("cycle detected" in e for e in validate_document(
            {"model_version": "2.0.0", "objects": [a, b]})))

    def test_native_editability_requires_roundtrip_evidence(self):
        a = obj("a")
        a["editability"] = {"level": "fully_native", "assessment": "declared", "rasterized_ratio": 0}
        self.assertTrue(any("roundtrip_test_ref" in e for e in validate_document(
            {"model_version": "2.0.0", "objects": [a]})))


if __name__ == "__main__":
    unittest.main()
