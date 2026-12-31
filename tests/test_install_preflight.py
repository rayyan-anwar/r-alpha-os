import importlib.util
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

SCRIPT = Path(__file__).resolve().parents[1] / "core/installer/ralpha-install-preflight.py"
SPEC = importlib.util.spec_from_file_location("ralpha_preflight", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

class InstallPreflightTests(unittest.TestCase):
    def run_check(self, architecture="x86_64", memory_kib=8 * 1024 * 1024, free=40 * MODULE.GIB, uefi=True):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            meminfo = root / "meminfo"
            meminfo.write_text(f"MemTotal: {memory_kib} kB\n", encoding="utf-8")
            if uefi:
                (root / "sys/firmware/efi").mkdir(parents=True)
            disk = lambda _path: SimpleNamespace(total=100 * MODULE.GIB, used=100 * MODULE.GIB - free, free=free)
            return MODULE.inspect_system(root, meminfo, disk, architecture)

    def test_ready_on_supported_baseline(self):
        report = self.run_check()
        self.assertEqual(report["result"], "ready")
        self.assertTrue(report["read_only"])

    def test_blocks_unsupported_architecture(self):
        self.assertEqual(self.run_check(architecture="aarch64")["result"], "blocked")

    def test_blocks_low_memory_and_disk(self):
        self.assertEqual(self.run_check(memory_kib=2 * 1024 * 1024, free=10 * MODULE.GIB)["result"], "blocked")

    def test_legacy_firmware_is_warning(self):
        report = self.run_check(uefi=False)
        self.assertEqual(report["result"], "review")
        self.assertIn("warning", [item["status"] for item in report["checks"]])

    def test_missing_memory_is_blocked(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            disk = lambda _path: SimpleNamespace(total=100 * MODULE.GIB, used=50 * MODULE.GIB, free=50 * MODULE.GIB)
            report = MODULE.inspect_system(root, root / "missing", disk, "x86_64")
            self.assertEqual(report["result"], "blocked")

if __name__ == "__main__":
    unittest.main()
