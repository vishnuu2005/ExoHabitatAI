import ast
import unittest
from pathlib import Path


class TestPythonSyntax(unittest.TestCase):
    def test_all_py_files_parse(self):
        root = Path(__file__).resolve().parent.parent
        for py_file in root.rglob("*.py"):
            source = py_file.read_text(encoding="utf-8")
            ast.parse(source, filename=str(py_file))


if __name__ == "__main__":
    unittest.main()
