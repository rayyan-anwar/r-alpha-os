import importlib.machinery
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("ralpha_profile", ROOT / "scripts/ralpha-profile")
LOADER = importlib.machinery.SourceFileLoader("ralpha_profile", str(ROOT / "scripts/ralpha-profile"))
PROFILE = importlib.util.module_from_spec(importlib.util.spec_from_loader("ralpha_profile", LOADER))
LOADER.exec_module(PROFILE)


class ProfileTests(unittest.TestCase):
    def test_repository_profiles_are_valid(self):
        profiles = PROFILE.load_profiles(ROOT / "desktop/profiles")
        self.assertTrue({"everyday", "developer", "gaming", "education", "privacy", "ai"} <= set(profiles))

    def test_install_confirmation_defaults_to_no(self):
        self.assertFalse(PROFILE.confirm_install(["firefox"], input_fn=lambda prompt: "n"))

    def test_install_confirmation_accepts_yes(self):
        self.assertTrue(PROFILE.confirm_install(["firefox"], input_fn=lambda prompt: "yes"))

    def test_noninteractive_install_requires_explicit_yes(self):
        def no_input(_prompt):
            raise EOFError
        self.assertFalse(PROFILE.confirm_install(["firefox"], input_fn=no_input))
        self.assertTrue(PROFILE.confirm_install(["firefox"], assume_yes=True))

    def test_rejects_shell_metacharacters_in_package_name(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "profiles.json"
            path.write_text(json.dumps({"developer": {"packages": ["safe;evil"]}}), encoding="utf-8")
            with self.assertRaises(ValueError):
                PROFILE.load_profiles(Path(tmp))


if __name__ == "__main__":
    unittest.main()
