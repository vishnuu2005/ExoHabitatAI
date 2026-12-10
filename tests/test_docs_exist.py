import unittest
from pathlib import Path


class TestDocsExist(unittest.TestCase):
    def test_docs_files_present(self):
        docs_dir = Path(__file__).resolve().parent.parent / "docs"
        for name in ("QUICK_START.md", "PROJECT_OVERVIEW.md", "EXPORT_GUIDE.md", "HABITABILITY_SCORE_INDEX.md"):
            self.assertTrue((docs_dir / name).is_file())


if __name__ == "__main__":
    unittest.main()
