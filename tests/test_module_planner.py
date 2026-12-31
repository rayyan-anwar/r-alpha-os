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

    def test_modules_are_enabled_by_default_and_can_be_disabled(self):
        state = {"schema_version": 1, "modules": {}}
        self.assertTrue(MODULE.module_enabled(state, "org.ralpha.theme"))
        state["modules"]["org.ralpha.theme"] = False
        self.assertFalse(MODULE.module_enabled(state, "org.ralpha.theme"))

    def test_enabling_module_enables_its_dependencies(self):
        catalog = {
            "org.ralpha.base": manifest("org.ralpha.base"),
            "org.ralpha.ui": manifest("org.ralpha.ui", ["org.ralpha.base"]),
        }
        state = {"schema_version": 1, "modules": {"org.ralpha.base": False}}
        MODULE.set_activation(catalog, state, "org.ralpha.ui", True)
        self.assertTrue(MODULE.module_enabled(state, "org.ralpha.base"))
        self.assertTrue(MODULE.module_enabled(state, "org.ralpha.ui"))

    def test_cannot_disable_dependency_of_enabled_module(self):
        catalog = {
            "org.ralpha.base": manifest("org.ralpha.base"),
            "org.ralpha.ui": manifest("org.ralpha.ui", ["org.ralpha.base"]),
        }
        state = {"schema_version": 1, "modules": {}}
        with self.assertRaisesRegex(ValueError, "depends on it"):
            MODULE.set_activation(catalog, state, "org.ralpha.base", False)
        self.assertTrue(MODULE.module_enabled(state, "org.ralpha.base"))

    def test_can_disable_dependency_after_dependents(self):
        catalog = {
            "org.ralpha.base": manifest("org.ralpha.base"),
            "org.ralpha.ui": manifest("org.ralpha.ui", ["org.ralpha.base"]),
        }
        state = {"schema_version": 1, "modules": {}}
        MODULE.set_activation(catalog, state, "org.ralpha.ui", False)
        MODULE.set_activation(catalog, state, "org.ralpha.base", False)
        self.assertFalse(MODULE.module_enabled(state, "org.ralpha.ui"))
        self.assertFalse(MODULE.module_enabled(state, "org.ralpha.base"))

    def test_state_round_trip_is_private(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "config" / "modules.json"
            state = {"schema_version": 1, "modules": {"org.ralpha.theme": False}}
            MODULE.save_state(path, state)
            self.assertEqual(MODULE.load_state(path), state)
            self.assertEqual(path.stat().st_mode & 0o777, 0o600)

    def test_rejects_corrupt_state_without_overwriting_it(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "modules.json"
            path.write_text("{broken", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "cannot read module state"):
                MODULE.load_state(path)
            self.assertEqual(path.read_text(encoding="utf-8"), "{broken")


if __name__ == "__main__":
    unittest.main()
