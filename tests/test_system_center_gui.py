import os
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "ralpha-system-center"


class SystemCenterGuiTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.bin = self.root / "bin"
        self.bin.mkdir()
        self.log = self.root / "commands.log"
        (self.bin / "kdialog").write_text("""#!/usr/bin/env python3
import os, sys
args = sys.argv[1:]
if args[0] == "--menu":
 counter = os.environ["MENU_COUNTER"]
 try: index = int(open(counter).read())
 except FileNotFoundError: index = 0
 values = os.environ["MENU_SELECTIONS"].split(",")
 if index >= len(values): sys.exit(1)
 print(values[index])
 open(counter, "w").write(str(index + 1))
elif args[0] in ("--msgbox", "--error"):
 with open(os.environ["DIALOG_LOG"], "a") as f: f.write(args[1] + "\\n")
""", encoding="utf-8")
        (self.bin / "ralpha-doctor").write_text("""#!/usr/bin/env python3
print("SYSTEM_DIAGNOSTICS_OK")
""", encoding="utf-8")
        for path in self.bin.iterdir():
            path.chmod(0o755)

    def tearDown(self):
        self.tmp.cleanup()

    def run_center(self, selections):
        env = os.environ.copy()
        env.update({
            "PATH": str(self.bin) + os.pathsep + env.get("PATH", ""),
            "MENU_COUNTER": str(self.root / "counter"),
            "MENU_SELECTIONS": selections,
            "DIALOG_LOG": str(self.log),
            "RALPHA_DOCTOR": "ralpha-doctor",
            "RALPHA_SECURITY_CHECK": "not-installed-security-check",
            "RALPHA_INSTALL_PREFLIGHT": "not-installed-preflight",
        })
        return subprocess.run(["bash", str(SCRIPT)], env=env, capture_output=True, text=True, timeout=3)

    def test_doctor_report_is_shown(self):
        result = self.run_center("doctor")
        self.assertEqual(result.returncode, 0)
        self.assertIn("SYSTEM_DIAGNOSTICS_OK", self.log.read_text())

    def test_missing_report_tool_is_reported(self):
        result = self.run_center("security")
        self.assertEqual(result.returncode, 0)
        self.assertIn("not installed", self.log.read_text())

    def test_menu_can_close_cleanly(self):
        result = self.run_center("close")
        self.assertEqual(result.returncode, 0)


if __name__ == "__main__":
    unittest.main()
