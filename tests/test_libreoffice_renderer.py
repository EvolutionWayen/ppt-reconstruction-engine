import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from renderers.libreoffice import RenderError, render_pptx

class LibreOfficeRendererTests(unittest.TestCase):
    def test_missing_renderer_fails_with_actionable_message(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "source.pptx"
            source.write_bytes(b"placeholder")
            with patch("renderers.libreoffice.shutil.which", return_value=None):
                with self.assertRaisesRegex(RenderError, "LibreOffice and poppler-utils"):
                    render_pptx(source, Path(tmp) / "out")

if __name__ == "__main__":
    unittest.main()
