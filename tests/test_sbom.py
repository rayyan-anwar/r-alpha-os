import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("generate_sbom", ROOT / "scripts/generate-sbom.py")
SBOM = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(SBOM)


class SbomTests(unittest.TestCase):
    def test_includes_only_installed_packages(self):
        status = """Package: zlib1g
Status: install ok installed
Version: 1.3
Architecture: amd64

Package: pending-package
Status: deinstall ok config-files
Version: 2.0
Architecture: amd64
"""
        components = SBOM.components_from_status(status)
        self.assertEqual(len(components), 1)
        self.assertEqual(components[0]["name"], "zlib1g")
        self.assertEqual(components[0]["purl"], "pkg:deb/ubuntu/zlib1g@1.3?arch=amd64")

    def test_rejects_incomplete_installed_record(self):
        with self.assertRaisesRegex(ValueError, "missing Package"):
            SBOM.components_from_status("Package: broken\nStatus: install ok installed\n")

    def test_rejects_empty_inventory(self):
        with self.assertRaisesRegex(ValueError, "no installed packages"):
            SBOM.components_from_status("Package: absent\nStatus: deinstall ok config-files\n")

    def test_encodes_purl_reserved_characters(self):
        components = SBOM.components_from_status(
            "Package: demo\nStatus: install ok installed\nVersion: 1:2.0+ubuntu1\nArchitecture: amd64\n"
        )
        self.assertIn("@1%3A2.0%2Bubuntu1?arch=amd64", components[0]["purl"])

    def test_writes_valid_cyclonedx_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            source, target = Path(tmp) / "status", Path(tmp) / "sbom.json"
            source.write_text("Package: bash\nStatus: install ok installed\nVersion: 5.2\nArchitecture: amd64\n", encoding="utf-8")
            result = SBOM.build_sbom(source)
            target.write_text(json.dumps(result), encoding="utf-8")
            parsed = json.loads(target.read_text(encoding="utf-8"))
            self.assertEqual(parsed["bomFormat"], "CycloneDX")
            self.assertEqual(parsed["specVersion"], "1.5")
            self.assertEqual(len(parsed["components"]), 1)


if __name__ == "__main__":
    unittest.main()
