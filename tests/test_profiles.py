import json
import tempfile
import unittest
from pathlib import Path
import importlib.util

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("ralpha_profile", ROOT / "scripts/ralpha-profile")
PROFILE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(PROFILE)


class ProfileTests(unittest.TestCase):
    def test_repository_profiles_are_valid(self):
        profiles = PROFILE.load_profiles(ROOT / "desktop/profiles")
        self.assertEqual(set(profiles), {"everyday", "developer", "gaming", "education", "privacy", "ai"})

    def test_rejects_shell_metacharacters_in_package_names(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            (path / "profiles.json").write_text(
                json.dumps({"bad": {"packages": ["bash; rm -rf /"]}}), encoding="utf-8"
            )
            with self.assertRaises(ValueError):
                PROFILE.load_profiles(path)

    def test_rejects_duplicate_packages(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            (path / "profiles.json").write_text(
                json.dumps({"bad": {"packages": ["git", "git"]}}), encoding="utf-8"
            )
            with self.assertRaises(ValueError):
                PROFILE.load_profiles(path)


if __name__ == "__main__":
    unittest.main()
