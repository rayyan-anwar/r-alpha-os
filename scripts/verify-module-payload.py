#!/usr/bin/env python3
"""Verify every file declared by an R-Alpha module payload manifest.

The verifier is read-only. It rejects path traversal, symlinks, duplicate entries,
missing files, non-regular files and SHA-256 mismatches.
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path, PurePosixPath


def verify_payload(root: Path, manifest_path: Path):
    root = root.resolve(strict=True)
    if not root.is_dir():
        raise ValueError("payload root is not a directory")
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read payload manifest: {exc}") from exc
    if not isinstance(manifest, dict) or manifest.get("schema_version") != 1:
        raise ValueError("unsupported or invalid payload manifest schema_version")
    entries = manifest.get("files")
    if not isinstance(entries, list) or not entries:
        raise ValueError("payload manifest files must be a non-empty array")

    seen = set()
    verified = []
    for index, entry in enumerate(entries):
        if not isinstance(entry, dict) or set(entry) != {"path", "sha256"}:
            raise ValueError(f"files[{index}] must contain exactly path and sha256")
        relative = entry["path"]
        digest = entry["sha256"]
        if not isinstance(relative, str) or not relative or "\\" in relative:
            raise ValueError(f"files[{index}] has an invalid relative path")
        posix = PurePosixPath(relative)
        if posix.is_absolute() or any(part in ("", ".", "..") for part in relative.split("/")):
            raise ValueError(f"files[{index}] path must be a normalized relative path: {relative}")
        if relative in seen:
            raise ValueError(f"duplicate payload path: {relative}")
        seen.add(relative)
        if not isinstance(digest, str) or not re.fullmatch(r"[0-9a-f]{64}", digest):
            raise ValueError(f"files[{index}] has an invalid lowercase SHA-256 digest")
        candidate = root.joinpath(*posix.parts)
        # Check every component, not only the final path, to prevent symlink escapes.
        current = root
        for part in posix.parts:
            current = current / part
            if current.is_symlink():
                raise ValueError(f"symlinks are not permitted in payload paths: {relative}")
        try:
            resolved = candidate.resolve(strict=True)
        except FileNotFoundError as exc:
            raise ValueError(f"payload file is missing: {relative}") from exc
        if not resolved.is_relative_to(root):
            raise ValueError(f"payload path escapes root: {relative}")
        if not resolved.is_file():
            raise ValueError(f"payload path is not a regular file: {relative}")
        actual = hashlib.sha256(resolved.read_bytes()).hexdigest()
        if actual != digest:
            raise ValueError(f"SHA-256 mismatch: {relative}")
        verified.append({"path": relative, "sha256": actual})
    return {"schema_version": 1, "verified_files": len(verified), "files": verified}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True, help="extracted module payload directory")
    parser.add_argument("--manifest", type=Path, required=True, help="payload-files.json")
    parser.add_argument("--json", action="store_true", help="emit machine-readable result")
    args = parser.parse_args()
    try:
        result = verify_payload(args.root, args.manifest)
    except (OSError, ValueError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(result, indent=2, sort_keys=True))
    else:
        print(f"Verified {result['verified_files']} payload file(s). No files were changed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
