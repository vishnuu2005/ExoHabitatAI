import unittest
from pathlib import Path


class TestDeploymentFiles(unittest.TestCase):
    def test_deploy_configs_present(self):
        root = Path(__file__).resolve().parent.parent
        for name in ("Dockerfile", "Procfile", "render.yaml", "runtime.txt"):
            self.assertTrue((root / name).is_file())


if __name__ == "__main__":
    unittest.main()
