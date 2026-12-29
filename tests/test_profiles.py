import importlib.util
import json
import tempfile
import unittest
from importlib.machinery import SourceFileLoader
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOADER = SourceFileLoader("ralpha_profile", str(ROOT / "scripts/ralpha-profile"))
SPEC = importlib.util.spec_from_loader(LOADER.name, LOADER)
PROFILE = importlib.util.module_from_spec(SPEC)
LOADER.exec_module(PROFILE)


class ProfileTests(unittest.TestCase):
    def test_plasma_theme_metadata_and_layout_are_present(self):
        theme_dir = ROOT / "desktop/look-and-feel/ralpha"
        metadata = json.loads((theme_dir / "metadata.json").read_text(encoding="utf-8"))
        self.assertEqual(metadata["KPlugin"]["Id"], "org.ralpha.desktop")
        self.assertEqual(metadata["KPlugin"]["License"], "Apache-2.0")
        layout = (theme_dir / "contents/layouts/org.kde.plasma.desktop-layout.js").read_text(encoding="utf-8")
        for widget in ("kickoff", "icontasks", "systemtray", "digitalclock", "showdesktop"):
            self.assertIn(f"org.kde.plasma.{widget}", layout)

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
