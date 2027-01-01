import json
import tempfile
import unittest
from pathlib import Path
import importlib.util

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "generate-build-info.py"
SPEC = importlib.util.spec_from_file_location("generate_build_info", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class BuildInfoTests(unittest.TestCase):
    def test_record_links_source_and_real_artifact_hashes(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            iso = root / "image.iso"
            sbom = root / "image.sbom.json"
            iso.write_bytes(b"iso-content")
            sbom.write_text('{"bomFormat":"CycloneDX"}', encoding="utf-8")
            record = MODULE.build_record(iso, sbom, "abc123", "resolute", "amd64")
            self.assertEqual(record["source_commit"], "abc123")
            self.assertEqual(record["artifacts"]["iso"]["sha256"], MODULE.sha256(iso))
            self.assertEqual(record["artifacts"]["sbom"]["sha256"], MODULE.sha256(sbom))
            self.assertEqual(record["artifacts"]["iso"]["size_bytes"], len(b"iso-content"))
            self.assertIn("not a digital signature", record["limitations"][0])

    def test_missing_or_empty_artifact_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            iso = root / "image.iso"
            sbom = root / "image.sbom.json"
            iso.write_bytes(b"")
            sbom.write_text("{}", encoding="utf-8")
            with self.assertRaises(ValueError):
                MODULE.build_record(iso, sbom, "abc123", "resolute", "amd64")

    def test_invalid_source_commit_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            iso = root / "image.iso"
            sbom = root / "image.sbom.json"
            iso.write_bytes(b"iso")
            sbom.write_text("{}", encoding="utf-8")
            with self.assertRaises(ValueError):
                MODULE.build_record(iso, sbom, "bad commit", "resolute", "amd64")


if __name__ == "__main__":
    unittest.main()
