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
