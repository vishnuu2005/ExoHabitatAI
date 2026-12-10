import unittest
from pathlib import Path


class TestStaticAssets(unittest.TestCase):
    def test_static_files_present(self):
        static_dir = Path(__file__).resolve().parent.parent / "static"
        self.assertTrue((static_dir / "css" / "style.css").is_file())
        self.assertTrue((static_dir / "js" / "main.js").is_file())
        self.assertTrue((static_dir / "js" / "dashboard.js").is_file())


if __name__ == "__main__":
    unittest.main()
