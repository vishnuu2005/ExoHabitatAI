import unittest
import config


class TestDatabaseUrlParsing(unittest.TestCase):
    def test_empty_url_returns_none(self):
        self.assertIsNone(config.parse_database_url(""))

    def test_valid_postgres_url(self):
        parsed = config.parse_database_url("postgresql://user:pass@localhost:5432/exodb")
        self.assertEqual(parsed["host"], "localhost")
        self.assertEqual(parsed["port"], 5432)
        self.assertEqual(parsed["database"], "exodb")


if __name__ == "__main__":
    unittest.main()
