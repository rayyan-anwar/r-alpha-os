import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("validate_module", ROOT / "scripts/validate-module.py")
VALIDATOR = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VALIDATOR)
validate = VALIDATOR.validate


class ModuleManifestTests(unittest.TestCase):
    def setUp(self):
        self.manifest = json.loads(
            (ROOT / "sdk/examples/example-theme/module.json").read_text(encoding="utf-8")
        )

    def test_example_manifest_is_valid(self):
        self.assertEqual(validate(self.manifest), [])

    def test_rejects_unknown_privilege(self):
        self.manifest["permissions"] = ["root:shell"]
        self.assertTrue(any("unknown permissions" in error for error in validate(self.manifest)))

    def test_rejects_non_https_source(self):
        self.manifest["source"] = "http://example.com"
        self.assertTrue(any("HTTPS" in error for error in validate(self.manifest)))

    def test_rejects_duplicate_dependencies(self):
        self.manifest["dependencies"] = ["org.ralpha.base", "org.ralpha.base"]
        self.assertTrue(any("duplicates" in error for error in validate(self.manifest)))

    def test_rejects_malformed_permission_values_safely(self):
        self.manifest["permissions"] = [{"unexpected": "object"}]
        self.assertTrue(validate(self.manifest))


if __name__ == "__main__":
    unittest.main()
