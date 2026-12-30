#!/usr/bin/env python3
"""Read-only security posture checks for an R-Alpha Linux desktop."""

import argparse
import json
import shutil
import subprocess
from pathlib import Path


def run(command, runner=subprocess.run, which=shutil.which):
    """Run a fixed, non-shell command and return a normalized result."""
    if not which(command[0]):
        return None
    try:
        return runner(command, capture_output=True, text=True, check=False, timeout=5)
    except (OSError, subprocess.TimeoutExpired):
        return None


def inspect_system(runner=subprocess.run, which=shutil.which, root_mount="/"):
    checks = {}

    if which("mokutil"):
        result = run(["mokutil", "--sb-state"], runner, which)
        output = (result.stdout + result.stderr).lower() if result else ""
        if "enabled" in output and "disabled" not in output:
            checks["secure_boot"] = {"status": "enabled", "detail": "Firmware reports Secure Boot enabled."}
        elif "disabled" in output:
            checks["secure_boot"] = {"status": "disabled", "detail": "Firmware reports Secure Boot disabled."}
        else:
            checks["secure_boot"] = {"status": "unknown", "detail": "Secure Boot state could not be determined."}
    else:
        checks["secure_boot"] = {"status": "unknown", "detail": "mokutil is unavailable."}

    if which("aa-status"):
        result = run(["aa-status", "--enabled"], runner, which)
        checks["apparmor"] = {
            "status": "enabled" if result and result.returncode == 0 else "unknown" if result is None else "disabled",
            "detail": "AppArmor kernel support check.",
        }
    else:
        checks["apparmor"] = {"status": "unknown", "detail": "aa-status is unavailable."}

    if which("ufw"):
        result = run(["ufw", "status"], runner, which)
        output = result.stdout.lower() if result else ""
        if result and "status: active" in output:
            status = "active"
        elif result and "status: inactive" in output:
            status = "inactive"
        else:
            status = "unknown"
        checks["ufw_firewall"] = {"status": status, "detail": "Checks UFW only; other firewall managers are not assessed."}
    else:
        checks["ufw_firewall"] = {"status": "unknown", "detail": "UFW is unavailable; another firewall may be in use."}

    source = None
    if which("findmnt"):
        result = run(["findmnt", "-n", "-o", "SOURCE", "--target", root_mount], runner, which)
        if result and result.returncode == 0:
            source = result.stdout.strip().splitlines()[0] if result.stdout.strip() else None
    if source and source.startswith("/dev/mapper/") and which("cryptsetup"):
        mapper = Path(source).name
        result = run(["cryptsetup", "status", mapper], runner, which)
        encrypted = bool(result and result.returncode == 0 and "is active" in result.stdout.lower())
        checks["root_encryption"] = {
            "status": "encrypted" if encrypted else "unknown",
            "detail": "Root mapper checked with cryptsetup; an inactive or unrecognized mapper is not assumed encrypted.",
        }
    elif source and source.startswith("/dev/"):
        checks["root_encryption"] = {"status": "not-detected", "detail": "Root is not exposed as a device-mapper crypt target; encryption is not inferred."}
    else:
        checks["root_encryption"] = {"status": "unknown", "detail": "Root block-device mapping could not be determined."}

    if which("systemctl"):
        result = run(["systemctl", "is-active", "ssh.service"], runner, which)
        status = "active" if result and result.returncode == 0 else "inactive" if result and result.returncode != 0 else "unknown"
        checks["ssh_service"] = {"status": status, "detail": "Checks the conventional ssh.service unit only."}
    else:
        checks["ssh_service"] = {"status": "unknown", "detail": "systemctl is unavailable."}

    return {
        "schema_version": 1,
        "tool": "ralpha-security-check",
        "mode": "read-only",
        "checks": checks,
        "limitations": [
            "This is a local configuration snapshot, not a penetration test or security certification.",
            "Unknown means the check could not establish a result; it does not mean secure.",
            "Only UFW and the conventional ssh.service unit are inspected.",
            "No files, services, firewall rules, keys or system settings are changed.",
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="emit machine-readable JSON")
    args = parser.parse_args()
    report = inspect_system()
    if args.json:
        print(json.dumps(report, indent=2, sort_keys=True))
    else:
        print("R-Alpha Security Check (read-only)")
        for name, item in report["checks"].items():
            print(f"{name}: {item['status']} - {item['detail']}")
        print("This is not a security certification.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
