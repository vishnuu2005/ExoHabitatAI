import unittest
import config


class TestFlaskConfig(unittest.TestCase):
    def test_flask_config_keys(self):
        self.assertIn("host", config.FLASK_CONFIG)
        self.assertIn("port", config.FLASK_CONFIG)
        self.assertIsInstance(config.FLASK_CONFIG["port"], int)


if __name__ == "__main__":
    unittest.main()
