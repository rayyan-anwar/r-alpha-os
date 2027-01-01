import hashlib
import json
import os
import tempfile
import unittest
from pathlib import Path

from importlib.machinery import SourceFileLoader

ROOT = Path(__file__).resolve().parents[1]
LOADER = SourceFileLoader("payload_verifier", str(ROOT / "scripts" / "verify-module-payload.py"))
MODULE = LOADER.load_module()


class PayloadVerifierTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.payload = self.root / "payload"
        self.payload.mkdir()
        (self.payload / "bin").mkdir()
        (self.payload / "bin" / "hello").write_bytes(b"hello r-alpha")
        self.manifest = self.root / "payload-files.json"

    def tearDown(self):
        self.tmp.cleanup()

    def write_manifest(self, entries):
        self.manifest.write_text(json.dumps({"schema_version": 1, "files": entries}), encoding="utf-8")

    def entry(self, path="bin/hello", data=b"hello r-alpha"):
        return {"path": path, "sha256": hashlib.sha256(data).hexdigest()}

    def test_valid_payload_passes_and_reports_file_count(self):
        self.write_manifest([self.entry()])
        result = MODULE.verify_payload(self.payload, self.manifest)
        self.assertEqual(result["verified_files"], 1)
        self.assertEqual(result["files"][0]["path"], "bin/hello")

    def test_modified_payload_is_rejected(self):
        self.write_manifest([self.entry()])
        (self.payload / "bin" / "hello").write_bytes(b"tampered")
        with self.assertRaisesRegex(ValueError, "SHA-256 mismatch"):
            MODULE.verify_payload(self.payload, self.manifest)

    def test_missing_file_is_rejected(self):
        self.write_manifest([self.entry("bin/missing")])
        with self.assertRaisesRegex(ValueError, "missing"):
            MODULE.verify_payload(self.payload, self.manifest)

    def test_path_traversal_is_rejected(self):
        self.write_manifest([self.entry("../outside")])
        with self.assertRaisesRegex(ValueError, "normalized relative path"):
            MODULE.verify_payload(self.payload, self.manifest)

    def test_absolute_path_is_rejected(self):
        self.write_manifest([self.entry("/etc/passwd")])
        with self.assertRaisesRegex(ValueError, "normalized relative path"):
            MODULE.verify_payload(self.payload, self.manifest)

    def test_duplicate_path_is_rejected(self):
        item = self.entry()
        self.write_manifest([item, item])
        with self.assertRaisesRegex(ValueError, "duplicate"):
            MODULE.verify_payload(self.payload, self.manifest)

    def test_symlink_is_rejected(self):
        outside = self.root / "outside"
        outside.write_bytes(b"hello r-alpha")
        link = self.payload / "linked"
        try:
            link.symlink_to(outside)
        except (OSError, NotImplementedError):
            self.skipTest("symlinks are unavailable on this platform")
        self.write_manifest([self.entry("linked")])
        with self.assertRaisesRegex(ValueError, "symlinks"):
            MODULE.verify_payload(self.payload, self.manifest)

    def test_invalid_digest_is_rejected(self):
        self.write_manifest([{"path": "bin/hello", "sha256": "not-a-digest"}])
        with self.assertRaisesRegex(ValueError, "invalid lowercase SHA-256"):
            MODULE.verify_payload(self.payload, self.manifest)

    def test_empty_file_list_is_rejected(self):
        self.write_manifest([])
        with self.assertRaisesRegex(ValueError, "non-empty array"):
            MODULE.verify_payload(self.payload, self.manifest)


if __name__ == "__main__":
    unittest.main()
