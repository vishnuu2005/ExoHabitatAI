import unittest
import config


class TestDatabaseConfig(unittest.TestCase):
    def test_csv_paths_configured(self):
        csv_cfg = config.DATABASE_CONFIG["csv"]
        self.assertIn("raw_file", csv_cfg)
        self.assertIn("processed_file", csv_cfg)
        self.assertIn("sample_file", csv_cfg)


if __name__ == "__main__":
    unittest.main()
