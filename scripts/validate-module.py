#!/usr/bin/env python3
"""Validate required safety and metadata fields in an R-Alpha module manifest."""

import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

MODULE_ID = re.compile(r"^[a-z0-9]+(?:\\.[a-z0-9-]+)+$")
VERSION = re.compile(r"^(0|[1-9][0-9]*)\\.(0|[1-9][0-9]*)\\.(0|[1-9][0-9]*)(?:-[0-9A-Za-z.-]+)?$")
PLATFORMS = {"desktop", "mobile", "both"}
TYPES = {"application", "theme", "widget", "service", "ai"}
PERMISSIONS = {
    "network", "notifications", "filesystem:user", "camera", "microphone",
    "location", "clipboard", "device:bluetooth", "ai:local", "ai:cloud",
}
REQUIRED = {
    "id", "version", "name", "description", "platform", "type",
    "license", "source", "permissions", "dependencies",
}


def validate(data):
    errors = []
    if not isinstance(data, dict):
        return ["manifest must be a JSON object"]
    missing, extra = REQUIRED - data.keys(), data.keys() - REQUIRED
    if missing:
        errors.append("missing fields: " + ", ".join(sorted(missing)))
    if extra:
        errors.append("unknown fields: " + ", ".join(sorted(extra)))
    if "id" in data and (not isinstance(data["id"], str) or not MODULE_ID.fullmatch(data["id"])):
        errors.append("id must be a reverse-domain identifier")
    if "version" in data and (not isinstance(data["version"], str) or not VERSION.fullmatch(data["version"])):
        errors.append("version must be semantic major.minor.patch")
    for field, limit in (("name", 80), ("description", 500)):
        value = data.get(field)
        if not isinstance(value, str) or not value.strip():
            errors.append(field + " must be a non-empty string")
        elif len(value) > limit:
            errors.append(f"{field} must be at most {limit} characters")
    if "license" in data and (not isinstance(data["license"], str) or not data["license"].strip()):
        errors.append("license must be a non-empty string")
    if "platform" in data and (not isinstance(data["platform"], str) or data["platform"] not in PLATFORMS):
        errors.append("platform must be desktop, mobile, or both")
    if "type" in data and (not isinstance(data["type"], str) or data["type"] not in TYPES):
        errors.append("type is not supported")
    if "source" in data:
        parsed = urlparse(data["source"]) if isinstance(data["source"], str) else None
        if not parsed or parsed.scheme != "https" or not parsed.netloc:
            errors.append("source must be an HTTPS URL")
    for field in ("permissions", "dependencies"):
        value = data.get(field)
        if not isinstance(value, list) or any(not isinstance(item, str) for item in value):
            errors.append(field + " must be an array of strings")
        elif len(value) != len(set(value)):
            errors.append(field + " must not contain duplicates")
    permissions = data.get("permissions")
    if isinstance(permissions, list) and all(isinstance(item, str) for item in permissions):
        unknown = set(permissions) - PERMISSIONS
        if unknown:
            errors.append("unknown permissions: " + ", ".join(sorted(unknown)))
    dependencies = data.get("dependencies")
    if isinstance(dependencies, list) and all(isinstance(item, str) for item in dependencies):
        if any(not MODULE_ID.fullmatch(item) for item in dependencies):
            errors.append("dependencies must contain module IDs")
    return errors


def main():
    if len(sys.argv) != 2:
        print("Usage: python scripts/validate-module.py path/to/module.json", file=sys.stderr)
        return 2
    path = Path(sys.argv[1])
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Cannot read manifest: {exc}", file=sys.stderr)
        return 2
    errors = validate(data)
    if errors:
        print("\\n".join(f"ERROR: {error}" for error in errors), file=sys.stderr)
        return 1
    print(f"Valid module manifest: {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
