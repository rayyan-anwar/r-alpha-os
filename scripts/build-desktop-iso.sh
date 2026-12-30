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
  command -v "$command" >/dev/null || {
    echo "Missing required command: $command" >&2
    exit 1
  }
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

export ARCH=amd64
export PROJECT=kubuntu
export SUBPROJECT=live
export SUITE=resolute

"$WORKDIR/auto/clean"
"$WORKDIR/auto/config"

# Add R-Alpha identity and a safe, repository-backed optional profile tool.
install -D -m 0644 "$ROOT/desktop/branding/os-release" \
  "$WORKDIR/config/includes.chroot/etc/ralpha-os-release"
install -D -m 0644 "$ROOT/desktop/profiles/profiles.json" \
  "$WORKDIR/config/includes.chroot/usr/share/ralpha-os/profiles/profiles.json"
install -D -m 0755 "$ROOT/scripts/ralpha-profile" \
  "$WORKDIR/config/includes.chroot/usr/bin/ralpha-profile"
install -D -m 0755 "$ROOT/scripts/ralpha-desktop-setup" \
  "$WORKDIR/config/includes.chroot/usr/bin/ralpha-desktop-setup"
install -D -m 0755 "$ROOT/core/diagnostics/ralpha-doctor.py" \
  "$WORKDIR/config/includes.chroot/usr/bin/ralpha-doctor"
install -D -m 0755 "$ROOT/scripts/ralpha-module" \
  "$WORKDIR/config/includes.chroot/usr/bin/ralpha-module"
install -D -m 0644 "$ROOT/scripts/validate-module.py" \
  "$WORKDIR/config/includes.chroot/usr/bin/validate-module.py"
install -D -m 0644 "$ROOT/desktop/look-and-feel/ralpha/metadata.json" \
  "$WORKDIR/config/includes.chroot/usr/share/plasma/look-and-feel/org.ralpha.desktop/metadata.json"
install -D -m 0644 "$ROOT/desktop/look-and-feel/ralpha/contents/layouts/org.kde.plasma.desktop-layout.js" \
  "$WORKDIR/config/includes.chroot/usr/share/plasma/look-and-feel/org.ralpha.desktop/contents/layouts/org.kde.plasma.desktop-layout.js"

"$WORKDIR/auto/build"

mapfile -t images < <(find "$WORKDIR" -maxdepth 1 -type f -name '*.iso' -print)
if [[ "${#images[@]}" -ne 1 ]]; then
  printf 'Expected one ISO output, found %s. Inspect %s for build output.\n' "${#images[@]}" "$WORKDIR" >&2
  exit 1
fi

OUTPUT="$DISTDIR/r-alpha-os-desktop-0.1.0-prealpha-amd64.iso"
install -m 0644 "${images[0]}" "$OUTPUT"
sha256sum "$OUTPUT" > "$OUTPUT.sha256"
printf 'Built image: %s\n' "$OUTPUT"
cat "$OUTPUT.sha256"
