import unittest
import config


class TestModelConfig(unittest.TestCase):
    def test_models_configured(self):
        self.assertIn("random_forest", config.MODEL_CONFIG)
        self.assertIn("xgboost", config.MODEL_CONFIG)
        self.assertEqual(config.MODEL_CONFIG["random_forest"]["random_state"], 42)


if __name__ == "__main__":
    unittest.main()
