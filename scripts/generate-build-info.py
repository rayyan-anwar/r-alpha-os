#!/usr/bin/env python3
"""Create a checksum-linked, machine-readable build provenance record."""
import argparse
import hashlib
import json
from pathlib import Path


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def build_record(iso_path, sbom_path, source_commit, suite, architecture):
    for path in (iso_path, sbom_path):
        if not path.is_file() or path.stat().st_size == 0:
            raise ValueError(f"required build input is missing or empty: {path}")
    if not source_commit or any(ch.isspace() for ch in source_commit):
        raise ValueError("source commit must be a non-empty identifier without whitespace")
    if not suite or not architecture:
        raise ValueError("suite and architecture are required")
    return {
        "schema_version": 1,
        "project": "R-Alpha OS",
        "source_commit": source_commit,
        "distribution_suite": suite,
        "architecture": architecture,
        "artifacts": {
            "iso": {"filename": iso_path.name, "size_bytes": iso_path.stat().st_size, "sha256": sha256(iso_path)},
            "sbom": {"filename": sbom_path.name, "size_bytes": sbom_path.stat().st_size, "sha256": sha256(sbom_path)},
        },
        "limitations": [
            "This record links artifacts to a source commit and checksums; it is not a digital signature.",
            "It does not attest to a successful VM boot, installation, hardware compatibility, or security certification.",
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--iso", type=Path, required=True)
    parser.add_argument("--sbom", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--source-commit", required=True)
    parser.add_argument("--suite", required=True)
    parser.add_argument("--architecture", required=True)
    args = parser.parse_args()
    try:
        record = build_record(args.iso, args.sbom, args.source_commit, args.suite, args.architecture)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(record, indent=2, sort_keys=True) + "\\n", encoding="utf-8")
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
