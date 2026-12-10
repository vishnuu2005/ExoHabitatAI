import unittest
from pathlib import Path


class TestGitignore(unittest.TestCase):
    def test_gitignore_present(self):
        gi = Path(__file__).resolve().parent.parent / ".gitignore"
        self.assertTrue(gi.is_file())


if __name__ == "__main__":
    unittest.main()
