"""Exercise the user launcher without requiring the converter in repository CI."""
from pathlib import Path
import subprocess
import tempfile
import unittest

TOOL = Path(__file__).resolve().parents[1] / "project-markitdown"


class ProjectDocument(unittest.TestCase):
    def test_rejections(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            cwd = root / "repo"
            cwd.mkdir()
            (root / "external.pdf").touch()
            (cwd / "link.pdf").symlink_to(root / "external.pdf")
            for name in ("old.doc", "old.ppt", "bad\nname.pdf", "--help"):
                (cwd / name).touch()
            for args in [[], ["one", "two"], ["--help"], ["https://example.org/test.pdf"],
                         ["../external.pdf"], ["link.pdf"], ["bad\nname.pdf"],
                         ["old.doc"], ["old.ppt"], ["."]]:
                with self.subTest(args=args):
                    result = subprocess.run([TOOL, *args], cwd=cwd, capture_output=True)
                    self.assertEqual(result.returncode, 2)
                    self.assertFalse(result.stdout)
