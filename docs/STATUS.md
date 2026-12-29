# Project Status

**Last reviewed:** 2026-12-29  
**Overall estimate:** 18% toward a qualified R-Alpha OS ecosystem. This is an engineering estimate, not a measured code-coverage figure.

## Scope

The first product milestone is a desktop-first Linux distribution. Mobile AOSP is a separate later track and is not allowed to delay desktop delivery. A 100% ecosystem score requires the desktop and mobile editions, their release engineering, security, recovery, documentation and qualification to be complete.

## Workstream estimates

| Workstream | Estimate | Evidence / remaining gate |
|---|---:|---|
| Open-source foundation and governance | 100% | Public repository, Apache-2.0 license, contribution and security docs |
| Desktop image pipeline | 22% | Build script now stages release identity, diagnostics, profile tooling, Plasma layout and module planner; successful ISO build and VM boot are not yet verified |
| Desktop experience | 7% | Initial Plasma panel layout and read-only offline system diagnostics; full shell, settings, window management and visual system remain |
| Modularity and profiles | 32% | Manifest/schema/validator, six APT profiles and a tested local dependency planner; no signed catalog, permission UI or transactional installer |
| Security and maintenance | 5% | Security principles and permission boundaries documented; hardening, signed updates and threat tests remain |
| Installer, recovery and rollback | 0% | Not implemented |
| AI services | 0% | Architecture only; no assistant/runtime implemented |
| QA and release qualification | 5% | Automated checks pass; ISO boot, hardware, install, upgrade and recovery tests remain |
| Mobile edition | 0% | Deferred until desktop reaches stability |

## Verified in the repository

- Module manifest validator and its tests.
- Six profile definitions and the APT-backed profile command.
- Initial KDE Plasma global-theme layout package and setup command.
- R-Alpha distribution identity metadata is staged into the image as `/etc/ralpha-os-release`, retaining the upstream `/etc/os-release` compatibility identity.
- Upstream reuse and attribution policy is documented in `docs/UPSTREAM-FOUNDATION.md`.
- Profile test import failure was fixed; Project validation passed at commit `d6f3e1355d0f5aa84fb3e2af1ec3c00436145a7a`.
- `ralpha-doctor` provides read-only offline diagnostics for OS identity, kernel, architecture, desktop session, selected commands, root disk and memory. It sends no telemetry and makes no changes; tests cover its parser and JSON output.
- `ralpha-module` validates a local catalog and resolves dependency-first install plans. It rejects invalid manifests, missing dependencies and cycles. It is read-only and never executes or installs module code.
- Project validation passed at commit `6ee0e02720f5292487fb75d6ffe5a6fad5e2573a`, including 23 Python tests, module planner smoke test, diagnostics JSON smoke test, profile CLI, build-script syntax, Plasma metadata and layout syntax.
- A hosted desktop ISO build was started for commit `fcfa2dc` and remains in progress; ISO generation, checksum/boot-catalog verification and clean VM boot are not yet confirmed.

## Definition of 100%

- Reproducible, signed desktop ISO with installer, recovery and rollback.
- Fully implemented R-Alpha desktop experience with accessible settings, launcher, dock/taskbar, search, window management, file manager, notifications and theme system.
- Secure update pipeline, threat model, permissions, SBOM, vulnerability handling and security response process.
- Signed, dependency-aware module manager with install/update/remove/rollback.
- First-party app set, profiles and SDK.
- Hardware compatibility matrix and automated plus physical-device qualification.
- AOSP mobile edition on supported devices, with verified core hardware functions and OTA updates.
- Cross-device integration, release documentation and maintainers/community process.

## Immediate release gates

1. Complete the current GitHub Actions desktop image build.
2. Inspect the ISO, verify checksum and boot it in a clean UEFI VM.
3. Fix all build and boot blockers before adding more features.
4. Implement and test the desktop shell in vertical slices.
5. Add installer, recovery, signing and update flows before any public alpha installation recommendation.

**Do not interpret a green documentation/test workflow as proof that the operating system boots.**
