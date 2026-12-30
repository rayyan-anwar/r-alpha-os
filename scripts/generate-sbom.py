#!/usr/bin/env python3
"""Create a minimal CycloneDX SBOM from a Debian dpkg status database."""

import json
import sys
from datetime import datetime, timezone
from email.parser import Parser
from pathlib import Path
from uuid import uuid4\nfrom urllib.parse import quote


def components_from_status(text):
    components = []
    for paragraph in text.split("\n\n"):
        if not paragraph.strip():
            continue
        record = Parser().parsestr(paragraph)
        status = record.get("Status", "")
        if status.split()[-1:] != ["installed"]:
            continue
        name = record.get("Package", "").strip()
        version = record.get("Version", "").strip()
        architecture = record.get("Architecture", "").strip()
        if not name or not version or not architecture:
            raise ValueError("installed package record is missing Package, Version or Architecture")
        components.append({
            "type": "library",
            "name": name,
            "version": version,
            "purl": f"pkg:deb/ubuntu/{quote(name, safe=\"-._~\")}@{quote(version, safe=\"-._~\")}?arch={quote(architecture, safe=\"-._~\")}",
            "properties": [{"name": "ralpha:architecture", "value": architecture}],
        })
    if not components:
        raise ValueError("no installed packages found in dpkg status database")
    return sorted(components, key=lambda item: (item["name"], item["version"], item["purl"]))


def build_sbom(status_path):
    text = Path(status_path).read_text(encoding="utf-8")
    components = components_from_status(text)
    return {
        "bomFormat": "CycloneDX",
        "specVersion": "1.5",
        "serialNumber": f"urn:uuid:{uuid4()}",
        "version": 1,
        "metadata": {"timestamp": datetime.now(timezone.utc).isoformat(), "component": {
            "type": "operating-system",
            "name": "R-Alpha OS desktop image",
            "version": "0.1.0-prealpha",
        }},
        "components": components,
    }


def main():
    if len(sys.argv) != 3:
        print("Usage: generate-sbom.py dpkg-status output.json", file=sys.stderr)
        return 2
    try:
        sbom = build_sbom(sys.argv[1])
        Path(sys.argv[2]).write_text(json.dumps(sbom, indent=2) + "\n", encoding="utf-8")
    except (OSError, UnicodeError, ValueError) as exc:
        print(f"Cannot generate SBOM: {exc}", file=sys.stderr)
        return 1
    print(f"Generated CycloneDX SBOM with {len(sbom['components'])} installed packages: {sys.argv[2]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
