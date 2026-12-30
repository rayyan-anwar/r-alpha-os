import importlib.machinery
import importlib.util
import json
import tempfile
import unittest
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
PATH = ROOT / "scripts/ralpha-module"
LOADER = importlib.machinery.SourceFileLoader("ralpha_module", str(PATH))
MODULE = importlib.util.module_from_spec(importlib.util.spec_from_loader("ralpha_module", LOADER))
LOADER.exec_module(MODULE)


def manifest(module_id, dependencies=None):
    return {
        "id": module_id,
        "version": "1.0.0",
        "name": module_id,
        "description": "Test module",
        "platform": "desktop",
        "type": "application",
        "license": "Apache-2.0",
        "source": "https://example.org/source",
        "permissions": [],
        "dependencies": dependencies or [],
    }


class ModulePlannerTests(unittest.TestCase):
    def write_module(self, root, data):
        path = root / data["id"]
        path.mkdir()
        (path / "module.json").write_text(json.dumps(data), encoding="utf-8")

    def test_rejects_missing_catalog_directory(self):
        with tempfile.TemporaryDirectory() as tmp:
            catalog, errors = MODULE.load_catalog(Path(tmp) / "missing")
            self.assertEqual(catalog, {})
            self.assertTrue(any("catalog directory" in error for error in errors))

    def test_resolves_dependencies_before_target(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.write_module(root, manifest("org.ralpha.base"))
            self.write_module(root, manifest("org.ralpha.ui", ["org.ralpha.base"]))
            catalog, errors = MODULE.load_catalog(root)
            self.assertEqual(errors, [])
            self.assertEqual(MODULE.resolve_order(catalog, "org.ralpha.ui"), ["org.ralpha.base", "org.ralpha.ui"])

    def test_rejects_missing_dependency(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.write_module(root, manifest("org.ralpha.ui", ["org.ralpha.missing"]))
            catalog, errors = MODULE.load_catalog(root)
            self.assertEqual(errors, [])
            with self.assertRaisesRegex(ValueError, "missing dependency"):
                MODULE.resolve_order(catalog, "org.ralpha.ui")

    def test_rejects_dependency_cycle(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.write_module(root, manifest("org.ralpha.one", ["org.ralpha.two"]))
            self.write_module(root, manifest("org.ralpha.two", ["org.ralpha.one"]))
            catalog, errors = MODULE.load_catalog(root)
            self.assertEqual(errors, [])
            with self.assertRaisesRegex(ValueError, "cycle"):
                MODULE.resolve_order(catalog, "org.ralpha.one")

    def test_skips_invalid_manifests_and_reports_errors(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            folder = root / "broken"
            folder.mkdir()
            (folder / "module.json").write_text("{", encoding="utf-8")
            catalog, errors = MODULE.load_catalog(root)
            self.assertEqual(catalog, {})
            self.assertTrue(errors)


if __name__ == "__main__":
    unittest.main()
