#!/usr/bin/env bash
set -Eeuo pipefail

if [[ $# -ne 1 ]]; then
  echo "Usage: verify-desktop-iso.sh path/to/image.iso" >&2
  exit 2
fi

ISO="$1"
CHECKSUM="$ISO.sha256"

[[ -s "$ISO" ]] || { echo "ISO is missing or empty: $ISO" >&2; exit 1; }
[[ -s "$CHECKSUM" ]] || { echo "Checksum file is missing: $CHECKSUM" >&2; exit 1; }
command -v file >/dev/null
command -v sha256sum >/dev/null
command -v xorriso >/dev/null || {
  echo "Install xorriso to verify the El Torito boot catalog." >&2
  exit 2
}

sha256sum --check "$CHECKSUM"
DESCRIPTION="$(file -b "$ISO")"
case "$DESCRIPTION" in
  *"ISO 9660"*) ;;
  *) echo "Not recognised as an ISO 9660 image: $DESCRIPTION" >&2; exit 1 ;;
esac

REPORT="$(mktemp)"
trap 'rm -f "$REPORT"' EXIT
xorriso -indev "$ISO" -report_el_torito plain >"$REPORT" 2>&1
if ! grep -Eiq "El Torito boot img|El Torito catalog" "$REPORT"; then
  cat "$REPORT" >&2
  echo "No El Torito boot catalog detected." >&2
  exit 1
fi

echo "ISO file, checksum and El Torito boot catalog checks passed."
