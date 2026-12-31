#!/usr/bin/env python3
"""Read-only hardware and firmware preflight for R-Alpha OS installation."""
import argparse
import json
import platform
import shutil
from pathlib import Path

GIB = 1024 ** 3

def read_memory_bytes(path):
    try:
        for line in Path(path).read_text(encoding="utf-8").splitlines():
            if line.startswith("MemTotal:"):
                return int(line.split()[1]) * 1024
    except (OSError, ValueError, IndexError):
        return None
    return None

def inspect_system(root=Path("/"), meminfo_path=Path("/proc/meminfo"),
                   disk_usage_fn=shutil.disk_usage, machine=None):
    root = Path(root)
    machine = machine or platform.machine()
    memory = read_memory_bytes(meminfo_path)
    disk = disk_usage_fn(str(root))
    uefi = (root / "sys/firmware/efi").is_dir()
    checks = [
        {"id": "architecture", "status": "pass" if machine.lower() in {"x86_64", "amd64"} else "fail",
         "detail": f"Detected architecture: {machine}; desktop prototype requires x86_64."},
        {"id": "memory", "status": "pass" if memory is not None and memory >= 4 * GIB else "fail",
         "detail": "At least 4 GiB RAM detected." if memory is not None and memory >= 4 * GIB else "Could not verify at least 4 GiB RAM."},
        {"id": "disk_space", "status": "pass" if disk.free >= 25 * GIB else "fail",
         "detail": f"Free space on inspected filesystem: {disk.free // GIB} GiB; at least 25 GiB required."},
        {"id": "uefi", "status": "pass" if uefi else "warning",
         "detail": "UEFI firmware interface detected." if uefi else "UEFI interface not detected; legacy boot may be in use."},
    ]
    failures = sum(item["status"] == "fail" for item in checks)
    warnings = sum(item["status"] == "warning" for item in checks)
    return {"schema_version": 1, "tool": "ralpha-install-preflight", "read_only": True,
            "result": "blocked" if failures else ("review" if warnings else "ready"),
            "checks": checks,
            "limitations": ["Basic preflight, not hardware compatibility certification.",
                            "Does not inspect every device, driver, partition, encryption state, or firmware setting.",
                            "Passing does not authorize or perform installation; back up data before using an installer."]}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="emit machine-readable JSON")
    args = parser.parse_args()
    report = inspect_system()
    if args.json:
        print(json.dumps(report, indent=2, sort_keys=True))
    else:
        print(f"R-Alpha installation preflight: {report['result'].upper()}")
        for check in report["checks"]:
            print(f"[{check['status'].upper()}] {check['id']}: {check['detail']}")
        print("Read-only check only. No disk or firmware changes were made.")
    return 1 if report["result"] == "blocked" else 0

if __name__ == "__main__":
    raise SystemExit(main())
