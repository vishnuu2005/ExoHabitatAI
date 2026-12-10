import unittest
from pathlib import Path


class TestReadme(unittest.TestCase):
    def test_readme_mentions_exohabitatai(self):
        readme = Path(__file__).resolve().parent.parent / "README.md"
        self.assertTrue(readme.is_file())
        self.assertIn("ExoHabitatAI", readme.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
