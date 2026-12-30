#!/usr/bin/env python3
"""R-Alpha TimeFlow: save and restore user-approved application workspaces.

Snapshots contain executable names and argument arrays only. Commands are never
passed through a shell. Restoring launches only executables present on PATH.
This is an application-session helper, not a full desktop-state backup.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

NAME = re.compile(r"^[a-zA-Z0-9][a-zA-Z0-9._-]{0,47}$")
MAX_APPS = 64
MAX_ARGS = 64
MAX_ARG_LENGTH = 2048


def validate_snapshot(data):
    errors = []
    if not isinstance(data, dict):
        return ["snapshot must be a JSON object"]
    if data.get("schema") != 1:
        errors.append("unsupported snapshot schema")
    apps = data.get("applications")
    if not isinstance(apps, list) or len(apps) > MAX_APPS:
        errors.append(f"applications must be an array with at most {MAX_APPS} entries")
        return errors
    for index, app in enumerate(apps):
        if not isinstance(app, dict) or set(app) != {"executable", "args"}:
            errors.append(f"applications[{index}] must contain executable and args only")
            continue
        exe, args = app["executable"], app["args"]
        if not isinstance(exe, str) or not exe or "/" in exe or "\\" in exe:
            errors.append(f"applications[{index}].executable must be a command name, not a path")
        if not isinstance(args, list) or len(args) > MAX_ARGS:
            errors.append(f"applications[{index}].args must be an array of at most {MAX_ARGS} strings")
        elif any(not isinstance(a, str) or len(a) > MAX_ARG_LENGTH or "\x00" in a for a in args):
            errors.append(f"applications[{index}].args contains an invalid argument")
    return errors


def snapshot_path(directory, name):
    if not NAME.fullmatch(name):
        raise ValueError("snapshot name must be 1-48 letters, numbers, dots, underscores or hyphens")
    return directory / f"{name}.json"


def save_snapshot(directory, name, applications):
    path = snapshot_path(directory, name)
    data = {"schema": 1, "name": name,
            "created_at": datetime.now(timezone.utc).isoformat(),
            "applications": applications}
    errors = validate_snapshot({"schema": 1, "applications": applications})
    if errors:
        raise ValueError("; ".join(errors))
    directory.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix=f".{name}.", suffix=".tmp", dir=directory)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as stream:
            stream.write(json.dumps(data, indent=2) + "\n")
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
    except BaseException:
        try:
            os.unlink(temporary)
        except FileNotFoundError:
            pass
        raise
    return path


def load_snapshot(directory, name):
    path = snapshot_path(directory, name)
    data = json.loads(path.read_text(encoding="utf-8"))
    errors = validate_snapshot(data)
    if errors:
        raise ValueError("; ".join(errors))
    return data


def restore_snapshot(data, dry_run=True):
    errors = validate_snapshot(data)
    if errors:
        raise ValueError("; ".join(errors))
    results = []
    for app in data["applications"]:
        executable = shutil.which(app["executable"])
        if not executable:
            results.append((app["executable"], "missing"))
            continue
        if dry_run:
            results.append((app["executable"], "ready"))
            continue
        try:
            subprocess.Popen([executable, *app["args"]],
                             stdin=subprocess.DEVNULL,
                             stdout=subprocess.DEVNULL,
                             stderr=subprocess.DEVNULL,
                             start_new_session=True)
            results.append((app["executable"], "launched"))
        except OSError:
            results.append((app["executable"], "failed"))
    return results


def main(argv=None):
    parser = argparse.ArgumentParser(description="Save and safely restore R-Alpha application workspaces.")
    parser.add_argument("--directory", type=Path,
                        default=Path(os.environ.get("XDG_CONFIG_HOME", Path.home() / ".config")) / "ralpha" / "timeflow")
    sub = parser.add_subparsers(dest="command", required=True)
    save = sub.add_parser("save", help="save a workspace from a JSON application list")
    save.add_argument("name")
    save.add_argument("applications_json", type=Path, help="JSON array of executable/args objects")
    listing = sub.add_parser("list", help="list saved workspaces")
    show = sub.add_parser("show", help="show a saved workspace")
    show.add_argument("name")
    restore = sub.add_parser("restore", help="validate and restore a saved workspace")
    restore.add_argument("name")
    restore.add_argument("--execute", action="store_true", help="launch applications; default is a safe dry run")
    delete = sub.add_parser("delete", help="delete a saved workspace")
    delete.add_argument("name")
    args = parser.parse_args(argv)
    try:
        if args.command == "save":
            applications = json.loads(args.applications_json.read_text(encoding="utf-8"))
            path = save_snapshot(args.directory, args.name, applications)
            print(f"Saved workspace: {path}")
        elif args.command == "list":
            args.directory.mkdir(parents=True, exist_ok=True)
            for path in sorted(args.directory.glob("*.json")):
                print(path.stem)
        elif args.command == "show":
            print(json.dumps(load_snapshot(args.directory, args.name), indent=2))
        elif args.command == "restore":
            data = load_snapshot(args.directory, args.name)
            results = restore_snapshot(data, dry_run=not args.execute)
            for executable, status in results:
                print(f"{status}: {executable}")
            if any(status in {"missing", "failed"} for _, status in results):
                return 1
        elif args.command == "delete":
            path = snapshot_path(args.directory, args.name)
            path.unlink()
            print(f"Deleted workspace: {args.name}")
        return 0
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"TimeFlow error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
