import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts/build-desktop-iso.sh"


class DesktopBuildContractTests(unittest.TestCase):
    def test_all_staged_sources_exist(self):
        lines = SCRIPT.read_text(encoding="utf-8").splitlines()
        install_lines = [line for line in lines if line.lstrip().startswith("install -D")]
        source_paths = [re.search(r'\$ROOT/([^" ]+)', line).group(1) for line in install_lines]
        self.assertTrue(source_paths)
        for relative in source_paths:
            with self.subTest(path=relative):
                self.assertTrue((ROOT / relative).is_file(), relative)

    def test_example_module_manifest_is_staged_into_image(self):
        source = SCRIPT.read_text(encoding="utf-8")
        self.assertIn('install -D -m 0644 "$ROOT/sdk/examples/example-theme/module.json"', source)
        self.assertIn('/usr/share/ralpha-os/modules/example-theme/module.json', source)

    def test_graphical_system_tools_are_staged_into_image(self):
        source = SCRIPT.read_text(encoding="utf-8")
        self.assertIn('install -D -m 0755 "$ROOT/scripts/ralpha-module-manager"', source)
        self.assertIn('install -D -m 0755 "$ROOT/scripts/ralpha-system-center"', source)
        self.assertIn('install -D -m 0644 "$ROOT/desktop/applications/ralpha-system-center.desktop"', source)

    def test_kdialog_is_declared_as_an_image_package(self):
        package_list = ROOT / "desktop/packages/ralpha-desktop.list.chroot"
        self.assertTrue(package_list.is_file())
        packages = package_list.read_text(encoding="utf-8").splitlines()
        self.assertIn("kdialog", packages)
        self.assertIn("pkexec", packages)


    def test_graphical_profile_manager_is_staged_into_image(self):
        source = SCRIPT.read_text(encoding="utf-8")
        self.assertIn('install -D -m 0755 "$ROOT/scripts/ralpha-profile-manager"', source)
        self.assertIn('install -D -m 0644 "$ROOT/desktop/applications/ralpha-profile-manager.desktop"', source)
        manager = ROOT / "scripts/ralpha-profile-manager"
        self.assertTrue(manager.is_file())

    def test_sbom_is_generated_from_built_image_inventory(self):
        source = SCRIPT.read_text(encoding="utf-8")
        self.assertIn('STATUS_DB="$WORKDIR/chroot/var/lib/dpkg/status"', source)
        self.assertIn('python3 "$ROOT/scripts/generate-sbom.py" "$STATUS_DB" "$SBOM"', source)
        self.assertIn('sha256sum "$SBOM" > "$SBOM.sha256"', source)

    def test_build_fails_when_package_inventory_is_missing(self):
        source = SCRIPT.read_text(encoding="utf-8")
        self.assertIn('if [[ ! -s "$STATUS_DB" ]]', source)
        self.assertIn('refusing to publish an image without an SBOM', source)

    def test_shell_continuations_have_odd_backslash_count(self):
        for number, line in enumerate(SCRIPT.read_text(encoding="utf-8").splitlines(), 1):
            stripped = line.rstrip()
            if stripped.endswith("\\"):
                count = len(stripped) - len(stripped.rstrip("\\"))
                with self.subTest(line=number):
                    self.assertEqual(count % 2, 1, "a continued shell line must end in an odd number of backslashes")


if __name__ == "__main__":
    unittest.main()
