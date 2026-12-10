import unittest
from pathlib import Path


class TestTemplatesExist(unittest.TestCase):
    def test_templates_present(self):
        tpl_dir = Path(__file__).resolve().parent.parent / "templates"
        for name in ("index.html", "dashboard.html", "results.html"):
            self.assertTrue((tpl_dir / name).is_file())


if __name__ == "__main__":
    unittest.main()
