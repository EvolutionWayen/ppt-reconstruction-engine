import unittest
from validators.aesthetic_qa import analyze_document

def obj(oid,kind="shape",x=.1,y=.1,w=.2,h=.2,payload=None):
    return {"object_id":oid,"kind":kind,"geometry":{"coordinate_space":"normalized_canvas",
      "bounds":{"x":x,"y":y,"width":w,"height":h}},"layer":{"z_index":1,"render_order":1},
      "payload":payload or ({"preset":"rect"} if kind=="shape" else {})}

class AestheticQATests(unittest.TestCase):
    def test_typography_scale_review(self):
        a=obj("a","text",payload={"paragraphs":[{"runs":[{"text":"Title","font_size_pt":48,"font_family":"A"}]}]})
        b=obj("b","text",payload={"paragraphs":[{"runs":[{"text":"Note","font_size_pt":8,"font_family":"A"}]}]})
        r=analyze_document({"objects":[a,b]})
        self.assertTrue(any(f["rule_id"]=="AIE-TYP-001" for f in r["findings"]))
        self.assertEqual(r["scores"]["overall_aesthetic_quality"],"not_scored")
    def test_density_metric_and_profile(self):
        doc={"objects":[obj(str(i),x=.01*i,y=.01*i,w=.3,h=.3) for i in range(30)]}
        r=analyze_document(doc,{"profile_id":"test","thresholds":{"object_count_review":20}})
        self.assertTrue(any(f["rule_id"]=="AIE-DEN-001" for f in r["findings"]))
    def test_hidden_objects_excluded(self):
        a=obj("hidden"); a["layer"]["hidden"]=True
        r=analyze_document({"objects":[a]})
        self.assertEqual(r["summary"]["visible_object_count"],0)
    def test_color_count(self):
        a=obj("a","text",payload={"paragraphs":[{"runs":[{"text":"X","color":"#112233","font_size_pt":20}]}]})
        r=analyze_document({"objects":[a]})
        self.assertEqual(r["scores"]["color_system"]["distinct_declared_solid_color_count"],1)
    def test_missing_font_declarations_are_reported(self):
        a=obj("a","text",payload={"paragraphs":[{"runs":[{"text":"body"}]}]})
        r=analyze_document({"objects":[a]})
        self.assertTrue(any(f["rule_id"]=="AIE-TYP-002" for f in r["findings"]))

if __name__=="__main__": unittest.main()
