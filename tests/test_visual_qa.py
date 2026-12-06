import unittest
from validators.visual_qa import analyze_document

def obj(oid,kind="shape",bounds=None,z=1,payload=None,relationships=None):
    return {"object_id":oid,"kind":kind,"geometry":{"coordinate_space":"normalized_canvas",
        "bounds":bounds or {"x":.1,"y":.1,"width":.2,"height":.2}},
        "layer":{"z_index":z,"render_order":z,"hidden":False},
        "payload":payload or ({"preset":"rect"} if kind=="shape" else {}),
        "relationships":relationships or []}

class VisualQATests(unittest.TestCase):
    def test_detects_out_of_canvas(self):
        r=analyze_document({"objects":[obj("x",bounds={"x":.9,"y":.1,"width":.2,"height":.2})]})
        self.assertTrue(any(f["rule_id"]=="GEO-002" for f in r["findings"]))
        self.assertEqual(r["status"],"fail")
    def test_detects_unintended_overlap(self):
        a=obj("a",bounds={"x":.1,"y":.1,"width":.5,"height":.5})
        b=obj("b",bounds={"x":.4,"y":.4,"width":.5,"height":.5})
        r=analyze_document({"objects":[a,b]})
        self.assertTrue(any(f["rule_id"]=="LAY-001" for f in r["findings"]))
    def test_intentional_overlap_is_not_reported(self):
        a=obj("a",bounds={"x":.1,"y":.1,"width":.5,"height":.5},
              relationships=[{"type":"overlaps","target_id":"b","intentional":True}])
        b=obj("b",bounds={"x":.4,"y":.4,"width":.5,"height":.5})
        r=analyze_document({"objects":[a,b]})
        self.assertFalse(any(f["rule_id"]=="LAY-001" for f in r["findings"]))
    def test_contained_text_on_panel_is_not_overlap_error(self):
        a=obj("panel",bounds={"x":.05,"y":.05,"width":.9,"height":.9})
        b=obj("text","text",bounds={"x":.1,"y":.1,"width":.5,"height":.2},
              payload={"paragraphs":[{"runs":[{"text":"Hello","font_size_pt":24}]}]})
        r=analyze_document({"objects":[a,b]})
        self.assertFalse(any(f["rule_id"]=="LAY-001" for f in r["findings"]))
    def test_text_overflow_estimate(self):
        b=obj("text","text",bounds={"x":.1,"y":.1,"width":.2,"height":.02},
              payload={"paragraphs":[{"runs":[{"text":"A very long heading that cannot fit","font_size_pt":30}]}]})
        r=analyze_document({"objects":[b]})
        self.assertTrue(any(f["rule_id"]=="TXT-001" for f in r["findings"]))

if __name__=="__main__":
    unittest.main()
