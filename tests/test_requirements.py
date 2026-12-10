import unittest
from pathlib import Path


class TestRequirements(unittest.TestCase):
    def test_core_packages_listed(self):
        text = (Path(__file__).resolve().parent.parent / "requirements.txt").read_text(encoding="utf-8")
        for pkg in ("flask", "pandas", "scikit-learn", "xgboost"):
            self.assertIn(pkg, text.lower())


if __name__ == "__main__":
    unittest.main()
