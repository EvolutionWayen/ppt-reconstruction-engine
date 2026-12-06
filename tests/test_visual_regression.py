import tempfile, unittest
from pathlib import Path
from PIL import Image
from validators.visual_regression import compare_images

class VisualRegressionTests(unittest.TestCase):
    def test_identical_images_have_zero_difference(self):
        with tempfile.TemporaryDirectory() as tmp:
            a=Path(tmp)/"a.png"; b=Path(tmp)/"b.png"
            Image.new("RGB",(16,16),(255,255,255)).save(a); Image.new("RGB",(16,16),(255,255,255)).save(b)
            r=compare_images(a,b)
            self.assertEqual(r["mae_rgb"],0)
            self.assertEqual(r["changed_pixel_ratio"],0)
    def test_changed_pixels_are_detected(self):
        with tempfile.TemporaryDirectory() as tmp:
            a=Path(tmp)/"a.png"; b=Path(tmp)/"b.png"
            Image.new("RGB",(16,16),(255,255,255)).save(a); Image.new("RGB",(16,16),(0,0,0)).save(b)
            r=compare_images(a,b)
            self.assertGreater(r["changed_pixel_ratio"],.99)
    def test_dimension_mismatch_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            a=Path(tmp)/"a.png"; b=Path(tmp)/"b.png"
            Image.new("RGB",(16,16)).save(a); Image.new("RGB",(32,16)).save(b)
            self.assertEqual(compare_images(a,b)["status"],"fail")

if __name__=="__main__":
    unittest.main()
