#!/usr/bin/env python3
"""Read-only, offline diagnostics for an R-Alpha OS desktop installation."""

import argparse
import json
import os
import platform
import shutil
from pathlib import Path


def check_os_identity(identity_path=Path("/etc/ralpha-os-release")):
    return identity_path.is_file()


def check_desktop():
    return bool(os.environ.get("XDG_CURRENT_DESKTOP") or os.environ.get("WAYLAND_DISPLAY") or os.environ.get("DISPLAY"))


def check_root_disk(path="/"):
    usage = shutil.disk_usage(path)
    return {"free_bytes": usage.free, "total_bytes": usage.total, "free_percent": round(usage.free / usage.total * 100, 1) if usage.total else 0}


def check_memory(meminfo=Path("/proc/meminfo")):
    try:
        values = {}
        for line in meminfo.read_text(encoding="utf-8").splitlines():
            key, _, raw = line.partition(":")
            if key in {"MemTotal", "MemAvailable"}:
                values[key] = int(raw.strip().split()[0]) * 1024
        if "MemTotal" not in values:
            return None
        return {"total_bytes": values["MemTotal"], "available_bytes": values.get("MemAvailable")}
    except (OSError, ValueError, IndexError):
        return None


def run_checks(identity_path=Path("/etc/ralpha-os-release"), meminfo=Path("/proc/meminfo")):
    commands = {name: shutil.which(name) is not None for name in ("apt-get", "systemctl", "plasmashell", "journalctl")}
    disk = check_root_disk()
    memory = check_memory(meminfo)
    return {
        "os_identity": check_os_identity(identity_path),
        "kernel": platform.release(),
        "architecture": platform.machine(),
        "desktop_session": check_desktop(),
        "commands": commands,
        "root_disk": disk,
        "memory": memory,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="print machine-readable JSON")
    args = parser.parse_args()
    report = run_checks()
    if args.json:
        print(json.dumps(report, indent=2, sort_keys=True))
        return 0
    print("R-Alpha OS System Check (read-only; no telemetry)")
    print(f"OS identity: {'found' if report['os_identity'] else 'not found'}")
    print(f"Kernel: {report['kernel']} ({report['architecture']})")
    print(f"Desktop session: {'detected' if report['desktop_session'] else 'not detected'}")
    for name, present in report["commands"].items():
        print(f"{name}: {'available' if present else 'not found'}")
    disk = report["root_disk"]
    print(f"Root disk: {disk['free_percent']}% free ({disk['free_bytes']} bytes)")
    memory = report["memory"]
    if memory:
        print(f"Memory: {memory['available_bytes']} bytes available of {memory['total_bytes']}")
    else:
        print("Memory: unavailable")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
