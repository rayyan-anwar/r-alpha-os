import importlib.util
import json
import tempfile
import stat
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("timeflow", ROOT / "desktop/tools/ralpha-timeflow.py")
TIMEFLOW = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(TIMEFLOW)


class TimeFlowTests(unittest.TestCase):
    def test_save_and_load_round_trip(self):
        with tempfile.TemporaryDirectory() as tmp:
            apps = [{"executable": "firefox", "args": ["--new-window"]}]
            TIMEFLOW.save_snapshot(Path(tmp), "research", apps)
            saved = Path(tmp) / "research.json"
            self.assertEqual(TIMEFLOW.load_snapshot(Path(tmp), "research")["applications"], apps)
            self.assertEqual(stat.S_IMODE(saved.stat().st_mode), 0o600)
            self.assertFalse(list(Path(tmp).glob("*.tmp")))

    def test_rejects_path_as_executable(self):
        data = {"schema": 1, "applications": [{"executable": "/bin/sh", "args": []}]}
        self.assertTrue(TIMEFLOW.validate_snapshot(data))

    def test_rejects_shell_injection_as_executable(self):
        data = {"schema": 1, "applications": [{"executable": "sh;touch /tmp/pwned", "args": []}]}
        self.assertTrue(TIMEFLOW.validate_snapshot(data))

    def test_rejects_unknown_snapshot_fields(self):
        data = {"schema": 1, "applications": [{"executable": "firefox", "args": [], "shell": True}]}
        self.assertTrue(TIMEFLOW.validate_snapshot(data))

    def test_restore_defaults_to_non_executing_check(self):
        data = {"schema": 1, "applications": [{"executable": "python3", "args": ["--version"]}]}
        results = TIMEFLOW.restore_snapshot(data)
        self.assertEqual(results[0][1], "ready")

    def test_missing_application_is_reported_as_failure(self):
        data = {"schema": 1, "applications": [{"executable": "ralpha-command-that-does-not-exist", "args": []}]}
        self.assertEqual(TIMEFLOW.restore_snapshot(data)[0][1], "missing")

    def test_rejects_too_many_applications(self):
        data = {"schema": 1, "applications": [{"executable": "app", "args": []}] * 65}
        self.assertTrue(TIMEFLOW.validate_snapshot(data))


if __name__ == "__main__":
    unittest.main()
