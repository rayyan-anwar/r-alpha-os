#!/usr/bin/env bash
set -Eeuo pipefail
ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
WORKDIR="${WORKDIR:-$ROOT/build/kubuntu-live}"
DISTDIR="${DISTDIR:-$ROOT/dist}"
if [[ "$(id -u)" -ne 0 ]]; then
  echo "Run this script as root (for example: sudo scripts/build-desktop-iso.sh)." >&2
  exit 1
fi
for command in apt-get cp install sha256sum find python3; do
  command -v "$command" >/dev/null || { echo "Missing required command: $command" >&2; exit 1; }
done
apt-get update
apt-get install -y --no-install-recommends livecd-rootfs
AUTO_DIR="/usr/share/livecd-rootfs/live-build/auto"
if [[ ! -x "$AUTO_DIR/config" || ! -x "$AUTO_DIR/build" ]]; then
  echo "livecd-rootfs did not provide the expected build entrypoints." >&2
  exit 1
fi
mkdir -p "$WORKDIR" "$DISTDIR"
cp -a "$AUTO_DIR" "$WORKDIR/"
cd "$WORKDIR"
export ARCH=amd64 PROJECT=kubuntu SUBPROJECT=live SUITE=resolute
"$WORKDIR/auto/clean"
"$WORKDIR/auto/config"
install -D -m 0644 "$ROOT/desktop/branding/os-release" "$WORKDIR/config/includes.chroot/etc/ralpha-os-release"
install -D -m 0644 "$ROOT/desktop/profiles/profiles.json" "$WORKDIR/config/includes.chroot/usr/share/ralpha-os/profiles/profiles.json"
install -D -m 0755 "$ROOT/scripts/ralpha-profile" "$WORKDIR/config/includes.chroot/usr/bin/ralpha-profile"
install -D -m 0755 "$ROOT/scripts/ralpha-profile-manager" "$WORKDIR/config/includes.chroot/usr/bin/ralpha-profile-manager"
install -D -m 0644 "$ROOT/desktop/applications/ralpha-profile-manager.desktop" "$WORKDIR/config/includes.chroot/usr/share/applications/ralpha-profile-manager.desktop"
install -D -m 0755 "$ROOT/scripts/ralpha-desktop-setup" "$WORKDIR/config/includes.chroot/usr/bin/ralpha-desktop-setup"
install -D -m 0755 "$ROOT/core/diagnostics/ralpha-doctor.py" "$WORKDIR/config/includes.chroot/usr/bin/ralpha-doctor"
install -D -m 0755 "$ROOT/core/security/ralpha-security-check.py" "$WORKDIR/config/includes.chroot/usr/bin/ralpha-security-check"
install -D -m 0755 "$ROOT/scripts/ralpha-module" "$WORKDIR/config/includes.chroot/usr/bin/ralpha-module"
install -D -m 0755 "$ROOT/scripts/ralpha-module-manager" "$WORKDIR/config/includes.chroot/usr/bin/ralpha-module-manager"
install -D -m 0755 "$ROOT/scripts/ralpha-system-center" "$WORKDIR/config/includes.chroot/usr/bin/ralpha-system-center"
install -D -m 0644 "$ROOT/desktop/applications/ralpha-module-manager.desktop" "$WORKDIR/config/includes.chroot/usr/share/applications/ralpha-module-manager.desktop"
install -D -m 0644 "$ROOT/desktop/applications/ralpha-system-center.desktop" "$WORKDIR/config/includes.chroot/usr/share/applications/ralpha-system-center.desktop"
install -D -m 0644 "$ROOT/desktop/packages/ralpha-desktop.list.chroot" "$WORKDIR/config/package-lists/ralpha-desktop.list.chroot"
install -D -m 0755 "$ROOT/core/installer/ralpha-install-preflight.py" "$WORKDIR/config/includes.chroot/usr/bin/ralpha-install-preflight"
install -D -m 0644 "$ROOT/scripts/validate-module.py" "$WORKDIR/config/includes.chroot/usr/bin/validate-module.py"
install -D -m 0644 "$ROOT/sdk/examples/example-theme/module.json" "$WORKDIR/config/includes.chroot/usr/share/ralpha-os/modules/example-theme/module.json"
install -D -m 0644 "$ROOT/desktop/look-and-feel/ralpha/metadata.json" "$WORKDIR/config/includes.chroot/usr/share/plasma/look-and-feel/org.ralpha.desktop/metadata.json"
install -D -m 0644 "$ROOT/desktop/look-and-feel/ralpha/contents/layouts/org.kde.plasma.desktop-layout.js" "$WORKDIR/config/includes.chroot/usr/share/plasma/look-and-feel/org.ralpha.desktop/contents/layouts/org.kde.plasma.desktop-layout.js"
"$WORKDIR/auto/build"
mapfile -t images < <(find "$WORKDIR" -maxdepth 1 -type f -name '*.iso' -print)
if [[ "${#images[@]}" -ne 1 ]]; then
  printf 'Expected one ISO output, found %s. Inspect %s for build output.\n' "${#images[@]}" "$WORKDIR" >&2
  exit 1
fi
OUTPUT="$DISTDIR/r-alpha-os-desktop-0.1.0-prealpha-amd64.iso"
install -m 0644 "${images[0]}" "$OUTPUT"
sha256sum "$OUTPUT" > "$OUTPUT.sha256"
STATUS_DB="$WORKDIR/chroot/var/lib/dpkg/status"
SBOM="$DISTDIR/r-alpha-os-desktop-0.1.0-prealpha-amd64.sbom.json"
if [[ ! -s "$STATUS_DB" ]]; then
  echo "Installed package database missing; refusing to publish an image without an SBOM." >&2
  exit 1
fi
python3 "$ROOT/scripts/generate-sbom.py" "$STATUS_DB" "$SBOM"
sha256sum "$SBOM" > "$SBOM.sha256"
BUILD_INFO="$DISTDIR/r-alpha-os-desktop-0.1.0-prealpha-amd64.build-info.json"
python3 "$ROOT/scripts/generate-build-info.py" --iso "$OUTPUT" --sbom "$SBOM" --output "$BUILD_INFO" --source-commit "${GITHUB_SHA:-unknown}" --suite "$SUITE" --architecture "$ARCH"
printf 'Built image: %s\n' "$OUTPUT"
cat "$OUTPUT.sha256"
printf 'SBOM: %s\n' "$SBOM"
cat "$SBOM.sha256"
printf 'Build provenance: %s\n' "$BUILD_INFO"
cat "$BUILD_INFO"
