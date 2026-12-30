import importlib.util
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("ralpha_security_check", ROOT / "core/security/ralpha-security-check.py")
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class SecurityCheckTests(unittest.TestCase):
    def test_reports_unknown_when_tools_are_missing(self):
        report = MODULE.inspect_system(which=lambda _: None)
        self.assertEqual(report["mode"], "read-only")
        self.assertTrue(all(item["status"] == "unknown" for item in report["checks"].values()))

    def test_detects_secure_boot_enabled_without_confusing_disabled(self):
        def runner(command, **kwargs):
            return subprocess.CompletedProcess(command, 0, "SecureBoot enabled\n", "")
        report = MODULE.inspect_system(runner=runner, which=lambda _: True)
        self.assertEqual(report["checks"]["secure_boot"]["status"], "enabled")

    def test_detects_ufw_inactive(self):
        def runner(command, **kwargs):
            if command[0] == "ufw":
                return subprocess.CompletedProcess(command, 0, "Status: inactive\n", "")
            return subprocess.CompletedProcess(command, 1, "", "")
        report = MODULE.inspect_system(runner=runner, which=lambda _: True)
        self.assertEqual(report["checks"]["ufw_firewall"]["status"], "inactive")

    def test_does_not_claim_mapper_encrypted_without_cryptsetup_confirmation(self):
        def runner(command, **kwargs):
            if command[0] == "findmnt":
                return subprocess.CompletedProcess(command, 0, "/dev/mapper/vg-root\n", "")
            if command[0] == "cryptsetup":
                return subprocess.CompletedProcess(command, 1, "", "not active")
            return subprocess.CompletedProcess(command, 1, "", "")
        report = MODULE.inspect_system(runner=runner, which=lambda _: True)
        self.assertEqual(report["checks"]["root_encryption"]["status"], "unknown")

    def test_report_explicitly_states_limitations(self):
        report = MODULE.inspect_system(which=lambda _: None)
        self.assertTrue(any("not a penetration test" in item for item in report["limitations"]))


if __name__ == "__main__":
    unittest.main()
