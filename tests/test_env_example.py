import unittest
from pathlib import Path


class TestEnvExample(unittest.TestCase):
    def test_env_example_non_empty(self):
        env_file = Path(__file__).resolve().parent.parent / ".env.example"
        self.assertTrue(env_file.is_file())
        self.assertGreater(len(env_file.read_text(encoding="utf-8").strip()), 0)


if __name__ == "__main__":
    unittest.main()
