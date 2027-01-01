import os
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANAGER = ROOT / "scripts" / "ralpha-profile-manager"


class ProfileManagerGuiTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.bin = self.root / "bin"
        self.bin.mkdir()
        self.log = self.root / "privilege.log"
        self.kdialog = self.bin / "kdialog"
        self.kdialog.write_text(
            "#!/bin/bash\n"
            "case \"$1\" in\n"
            "  --menu) echo \"${RALPHA_TEST_SELECTION:-developer}\" ;;\n"
            "  --yesno) exit \"${RALPHA_TEST_CONFIRM:-0}\" ;;\n"
            "  *) exit 0 ;;\n"
            "esac\n",
            encoding="utf-8",
        )
        self.kdialog.chmod(0o755)
        self.profile_cli = self.bin / "ralpha-profile"
        self.profile_cli.write_text(
            "#!/bin/bash\n"
            "case \"$1\" in\n"
            "  --list) printf 'developer: Build tools and runtimes\\nprivacy: Privacy tools\\n' ;;\n"
            "  --show) printf 'git\\ncmake\\n' ;;\n"
            "  *) exit 2 ;;\n"
            "esac\n",
            encoding="utf-8",
        )
        self.profile_cli.chmod(0o755)
        self.pkexec = self.bin / "pkexec"
        self.pkexec.write_text(
            "#!/bin/bash\nprintf '%s\\n' \"$@\" > \"$RALPHA_TEST_PRIVILEGE_LOG\"\n",
            encoding="utf-8",
        )
        self.pkexec.chmod(0o755)

    def tearDown(self):
        self.temp.cleanup()

    def run_manager(self, **extra):
        env = os.environ.copy()
        env.update({
            "PATH": f"{self.bin}:{env['PATH']}",
            "RALPHA_PROFILE_CLI": str(self.profile_cli),
            "RALPHA_PRIVILEGE_COMMAND": str(self.pkexec),
            "RALPHA_TEST_PRIVILEGE_LOG": str(self.log),
        })
        env.update(extra)
        return subprocess.run(
            ["bash", str(MANAGER)], env=env, text=True,
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
        )

    def test_confirmed_profile_uses_privilege_helper_and_explicit_yes(self):
        result = self.run_manager()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            self.log.read_text(encoding="utf-8").splitlines(),
            [str(self.profile_cli), "--install", "developer", "--yes"],
        )

    def test_cancelled_confirmation_never_invokes_installer(self):
        result = self.run_manager(RALPHA_TEST_CONFIRM="1")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse(self.log.exists())

    def test_invalid_profile_selection_is_rejected(self):
        result = self.run_manager(RALPHA_TEST_SELECTION="../../unsafe")
        self.assertEqual(result.returncode, 2)
        self.assertFalse(self.log.exists())


if __name__ == "__main__":
    unittest.main()
