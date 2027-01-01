import os
import subprocess
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "ralpha-module-manager"


class ModuleManagerGuiTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.bin = self.root / "bin"
        self.bin.mkdir()
        self.catalog = self.root / "catalog"
        self.catalog.mkdir()
        self.log = self.root / "commands.log"
        (self.bin / "ralpha-module").write_text("""#!/usr/bin/env python3
import os, sys
args = sys.argv[1:]
with open(os.environ["COMMAND_LOG"], "a") as f: f.write(" ".join(args) + "\\n")
if args[-1] == "list":
 print("org.ralpha.example 1.0 Example")
elif args[-2:] == ["status", "org.ralpha.example"]:
 print("org.ralpha.example: enabled (local preference)")
elif args[-2:] == ["review", "org.ralpha.example"]:
 print("Permission review: no declared permissions")
else:
 print("preference saved")
""", encoding="utf-8")
        (self.bin / "kdialog").write_text("""#!/usr/bin/env python3
import os, sys
args = sys.argv[1:]
if args[0] == "--menu":
 counter = os.environ["MENU_COUNTER"]
 try:
  index = int(open(counter).read())
 except FileNotFoundError:
  index = 0
 selections = os.environ.get("MENU_SELECTIONS", "org.ralpha.example,review").split(",")
 if index >= len(selections):
  sys.exit(1)
 print(selections[index])
 open(counter, "w").write(str(index + 1))
elif args[0] == "--yesno":
 sys.exit(0)
elif args[0] in ("--msgbox", "--error"):
 pass
""", encoding="utf-8")
        for path in self.bin.iterdir():
            path.chmod(0o755)

    def tearDown(self):
        self.tmp.cleanup()

    def run_manager(self, selections, index="0"):
        env = os.environ.copy()
        env.update({
            "PATH": str(self.bin) + os.pathsep + env.get("PATH", ""),
            "RALPHA_MODULE_CATALOG": str(self.catalog),
            "RALPHA_MODULE_CLI": "ralpha-module",
            "K_DIALOG": "kdialog",
            "MENU_SELECTIONS": selections,
            "MENU_COUNTER": str(self.root / "menu-counter"),
            "COMMAND_LOG": str(self.log),
        })
        return subprocess.run(["bash", str(SCRIPT)], env=env, capture_output=True, text=True, timeout=3)

    def test_review_action_uses_existing_read_only_cli(self):
        result = self.run_manager("org.ralpha.example,review")
        self.assertEqual(result.returncode, 0)
        self.assertIn("review org.ralpha.example", self.log.read_text())

    def test_enable_action_calls_preference_command(self):
        result = self.run_manager("org.ralpha.example,enable")
        self.assertEqual(result.returncode, 0)
        self.assertIn("enable org.ralpha.example", self.log.read_text())

    def test_missing_catalog_is_reported(self):
        env = os.environ.copy()
        env.update({"PATH": str(self.bin) + os.pathsep + env.get("PATH", ""), "RALPHA_MODULE_CATALOG": str(self.root / "missing")})
        result = subprocess.run(["bash", str(SCRIPT)], env=env, capture_output=True, text=True, timeout=3)
        self.assertEqual(result.returncode, 2)


if __name__ == "__main__":
    unittest.main()
