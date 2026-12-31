import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / "scripts" / "ralpha-module"


def manifest(module_id, dependencies=None):
    return {
        "id": module_id,
        "version": "1.0.0",
        "name": module_id,
        "description": "CLI integration fixture",
        "platform": "desktop",
        "type": "application",
        "license": "Apache-2.0",
        "source": "https://example.org/source",
        "permissions": [],
        "dependencies": dependencies or [],
    }


class ModuleCliTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.catalog = self.root / "catalog"
        self.catalog.mkdir()
        self.state = self.root / "modules.json"
        self.write_module(manifest("org.ralpha.base"))
        self.write_module(manifest("org.ralpha.ui", ["org.ralpha.base"]))

    def tearDown(self):
        self.tmp.cleanup()

    def write_module(self, data):
        folder = self.catalog / data["id"]
        folder.mkdir()
        (folder / "module.json").write_text(json.dumps(data), encoding="utf-8")

    def run_cli(self, *args):
        return subprocess.run(
            [sys.executable, str(CLI), "--catalog", str(self.catalog),
             "--state-file", str(self.state), *args],
            text=True, capture_output=True, check=False,
        )

    def test_enable_cli_enables_dependency_chain(self):
        result = self.run_cli("enable", "org.ralpha.ui")
        self.assertEqual(result.returncode, 0, result.stderr)
        state = json.loads(self.state.read_text(encoding="utf-8"))
        self.assertTrue(state["modules"]["org.ralpha.base"])
        self.assertTrue(state["modules"]["org.ralpha.ui"])

    def test_disable_cli_refuses_required_dependency(self):
        result = self.run_cli("disable", "org.ralpha.base")
        self.assertEqual(result.returncode, 2)
        self.assertIn("depends on it", result.stderr)
        self.assertFalse(self.state.exists())

    def test_disable_cli_allows_dependency_after_dependent(self):
        self.assertEqual(self.run_cli("disable", "org.ralpha.ui").returncode, 0)
        result = self.run_cli("disable", "org.ralpha.base")
        self.assertEqual(result.returncode, 0, result.stderr)
        state = json.loads(self.state.read_text(encoding="utf-8"))
        self.assertFalse(state["modules"]["org.ralpha.ui"])
        self.assertFalse(state["modules"]["org.ralpha.base"])


if __name__ == "__main__":
    unittest.main()
