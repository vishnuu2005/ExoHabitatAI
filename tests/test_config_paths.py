import unittest
import config


class TestConfigPaths(unittest.TestCase):
    def test_base_dirs_exist(self):
        self.assertTrue(config.BASE_DIR.exists())
        self.assertTrue(config.DATA_DIR.exists())
        self.assertTrue(config.MODELS_DIR.exists())


if __name__ == "__main__":
    unittest.main()
