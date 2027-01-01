# R-Alpha module manifest v0.1

This document defines metadata for independently managed R-Alpha components. It does not execute module code.

## Required fields
- `id`: stable reverse-domain identifier, for example `org.ralpha.example-theme`.
- `version`: semantic version.
- `name` and `description`: user-facing metadata.
- `platform`: `desktop`, `mobile`, or `both`.
- `type`: `application`, `theme`, `widget`, `service`, or `ai`.
- `license`: SPDX license identifier.
- `source`: source repository URL.
- `permissions`: explicit permission list. Empty means no declared privileged access.
- `dependencies`: module IDs required by this module.

## Security rules
1. A manifest is metadata, not proof that a package is trustworthy.
2. Never run install, update, or uninstall hooks as root merely because a manifest requests them.
3. Core boot, kernel, storage, driver, identity, update-verification and recovery components are not ordinary removable modules.
4. Privileged permissions require review, user consent and auditability.
5. Reject unknown permissions by default.
6. Uninstall must preserve user data unless the user explicitly confirms deletion.
7. Package signatures, provenance, dependency resolution and rollback are required before a production module manager can install modules.

See `sdk/module-manifest.schema.json` for the machine-readable format.

## Local dependency planner (pre-alpha)

The `ralpha-module` command can inspect a local directory containing one folder per module, with each folder holding a `module.json` file:

```bash
ralpha-module --catalog ./my-module-catalog list
ralpha-module --catalog ./my-module-catalog plan org.ralpha.example-theme
```

The planner validates manifests and calculates a dependency-first order. It rejects invalid manifests, missing dependencies and dependency cycles. It is deliberately read-only: it does not download packages, execute module code, install files or grant permissions. The command is a foundation for a future signed module manager, not a production installer.

## Permission review (pre-alpha)

Review a module and all of its dependencies before considering it for use:

```bash
ralpha-module --catalog ./my-module-catalog review org.ralpha.example-theme
ralpha-module --catalog ./my-module-catalog review org.ralpha.example-theme --json
```

The review displays declared permissions, a conservative low/medium/high risk label, dependency order and local activation preferences. It is read-only. Risk labels are a review aid, not a security verdict: the tool cannot detect undeclared behavior, verify signatures, inspect package contents, or enforce sandboxing. No permissions are granted and no code is executed.


## Payload file integrity verification (pre-alpha)

A signed module manifest alone does not prove that the extracted payload matches the reviewed source. A publisher can provide a separate `payload-files.json` containing a SHA-256 digest for every regular file:

```json
{
  "schema_version": 1,
  "files": [
    {
      "path": "bin/example",
      "sha256": "<64-character lowercase SHA-256 digest>"
    }
  ]
}
```

Verify an already extracted payload without modifying it:

```bash
python scripts/verify-module-payload.py --root ./extracted-module --manifest ./payload-files.json
python scripts/verify-module-payload.py --root ./extracted-module --manifest ./payload-files.json --json
```

The verifier rejects absolute and traversal paths, duplicate entries, symlinks, missing/non-regular files and digest mismatches. This is an integrity check, not publisher authentication: the payload manifest itself must be authenticated by signed publisher metadata. It does not extract archives, install files, enforce runtime sandboxing or provide rollback.
