import importlib.machinery
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "core/diagnostics/ralpha-doctor.py"
LOADER = importlib.machinery.SourceFileLoader("ralpha_doctor", str(PATH))
DOCTOR = importlib.util.module_from_spec(importlib.util.spec_from_loader("ralpha_doctor", LOADER))
LOADER.exec_module(DOCTOR)


class DoctorTests(unittest.TestCase):
    def test_detects_ralpha_identity_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            identity = Path(tmp) / "ralpha-os-release"
            identity.write_text('NAME="R-Alpha OS"\\n', encoding="utf-8")
            self.assertTrue(DOCTOR.check_os_identity(identity))

    def test_reads_available_memory_without_shelling_out(self):
        with tempfile.TemporaryDirectory() as tmp:
            meminfo = Path(tmp) / "meminfo"
            meminfo.write_text("MemTotal: 4096 kB\\nMemAvailable: 2048 kB\\n", encoding="utf-8")
            self.assertEqual(DOCTOR.check_memory(meminfo), {"total_bytes": 4194304, "available_bytes": 2097152})

    def test_missing_memory_file_is_non_fatal(self):
        self.assertIsNone(DOCTOR.check_memory(Path("/definitely/missing/ralpha-meminfo")))

    def test_report_is_json_serializable(self):
        report = DOCTOR.run_checks(identity_path=Path("/definitely/missing/ralpha-os-release"))
        self.assertFalse(report["os_identity"])
        json.dumps(report)


if __name__ == "__main__":
    unittest.main()
