import unittest
from validators.aesthetic_qa import analyze_aesthetics,contrast_ratio

def obj(oid,kind,bounds,payload,z=1):
 return {"model_version":"2.0.0","object_id":oid,"kind":kind,
 "geometry":{"coordinate_space":"normalized_canvas","bounds":bounds,"transform":{}},
 "layer":{"z_index":z,"render_order":z},"payload":payload}

class AestheticQATests(unittest.TestCase):
 def test_subjective_scores_are_not_fabricated(self):
  r=analyze_aesthetics({"model_version":"2.0.0","objects":[]})
  self.assertIsNone(r["subjective_review"]["composition_balance"]["score"])
  self.assertEqual(r["subjective_review"]["composition_balance"]["status"],"expert_review_required")
 def test_font_levels(self):
  t=obj("t","text",{"x":.1,"y":.1,"width":.8,"height":.2},{"paragraphs":[{"runs":[{"text":"a","font_size_pt":12},{"text":"b","font_size_pt":24},{"text":"c","font_size_pt":36}]}]})
  r=analyze_aesthetics({"model_version":"2.0.0","objects":[t]},profile={"thresholds":{"max_font_size_levels":2}})
  self.assertEqual(r["metrics"]["typography"]["level_count"],3)
  self.assertTrue(any(x["rule_id"]=="AIE-TYPE-001" for x in r["findings"]))
 def test_brand_palette(self):
  s=obj("s","shape",{"x":0,"y":0,"width":1,"height":1},{"preset":"rect","fill":{"type":"solid","color":"#FF0000"}})
  r=analyze_aesthetics({"model_version":"2.0.0","objects":[s]},{"brand_id":"b","tokens":{"colors":{"navy":"#183B56"}}})
  self.assertIn("#FF0000",r["metrics"]["color"]["not_exact_brand_tokens"])
 def test_contrast_math(self):
  self.assertAlmostEqual(contrast_ratio((0,0,0),(1,1,1)),21.0,places=2)
 def test_low_text_contrast_finding(self):
  bg=obj("bg","shape",{"x":.05,"y":.05,"width":.9,"height":.9},{"preset":"rect","fill":{"type":"solid","color":"#FFFFFF"}},1)
  tx=obj("tx","text",{"x":.1,"y":.1,"width":.7,"height":.2},{"paragraphs":[{"runs":[{"text":"low contrast","font_size_pt":18,"color":"#AAAAAA"}]}]},2)
  r=analyze_aesthetics({"model_version":"2.0.0","objects":[bg,tx]})
  self.assertTrue(any(x["rule_id"]=="AIE-COLOR-002" for x in r["findings"]))
 def test_density_proxy_is_labeled(self):
  r=analyze_aesthetics({"model_version":"2.0.0","objects":[]})
  self.assertIn("proxy",r["metrics"]["density"]["interpretation"])

if __name__=="__main__": unittest.main()
