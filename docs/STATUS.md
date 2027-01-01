# Project Status

**Last reviewed:** 2027-01-01  
**Overall estimate:** 20% toward a qualified R-Alpha OS ecosystem. This is an engineering estimate, not a measured code-coverage figure.

## Scope

The first product milestone is a desktop-first Linux distribution. Mobile AOSP is a separate later track and is not allowed to delay desktop delivery. A 100% ecosystem score requires the desktop and mobile editions, their release engineering, security, recovery, documentation and qualification to be complete.

## Workstream estimates

| Workstream | Estimate | Evidence / remaining gate |
|---|---:|---|
| Open-source foundation and governance | 100% | Public repository, Apache-2.0 license, contribution and security docs |
| Desktop image pipeline | 40% | First amd64 ISO built successfully; SHA-256 and El Torito boot-catalog checks passed in GitHub Actions. UEFI VM boot, installation and hardware remain unverified |
| Desktop experience | 10% | Plasma panel layout, desktop setup command and KDE graphical module preference manager; full original shell, settings, window management and visual system remain |
| Modularity and profiles | 43% | Manifest/schema/validator, six APT profiles, dependency planner, atomic activation preferences, permission review, graphical module manager and graphical APT profile installer; no signed catalog, sandbox or transactional module installer |
| Security and maintenance | 5% | Security principles and permission boundaries documented; hardening, signed updates and threat tests remain |
| Installer, recovery and rollback | 3% | Read-only hardware/firmware preflight is implemented and bundled; disk partitioning, installation, recovery and rollback are not implemented |
| AI services | 0% | Architecture only; no assistant/runtime implemented |
| QA and release qualification | 14% | 84 automated Python tests passed in [validation run 53177478522](https://github.com/rayyan-anwar/r-alpha-os/actions/runs/53177478522), including graphical profile-manager confirmation/cancellation and image-staging tests. Desktop build [53177461153](https://github.com/rayyan-anwar/r-alpha-os/actions/runs/53177461153) is building the image with the graphical profile manager and explicitly staged pkexec dependency. VM boot, hardware, install, upgrade and recovery tests remain |
| Mobile edition | 0% | Deferred until desktop reaches stability |

## Verified in the repository

- Module manifest validator and its tests.\n- Initial KDE graphical module preference manager (`ralpha-module-manager`) is available from the application launcher.
- KDE graphical software profile manager (`ralpha-profile-manager`) previews package lists, requires explicit confirmation, and delegates APT installation through `pkexec`; three regression tests cover confirmed install, cancellation and invalid profile selection. The current desktop image build is integrating its launcher, script and pkexec package.
- Graphical module preference manager (`ralpha-module-manager`) lists validated catalog entries, shows declared-permission reviews, and changes dependency-safe local activation preferences using the existing CLI. It does not install, remove, sandbox or execute module code.
- Six profile definitions and the APT-backed profile command.
- Initial KDE Plasma global-theme layout package and setup command.
- R-Alpha distribution identity metadata is staged into the image as `/etc/ralpha-os-release`, retaining the upstream `/etc/os-release` compatibility identity.
- Upstream reuse and attribution policy is documented in `docs/UPSTREAM-FOUNDATION.md`.
- Profile test import failure was fixed; Project validation passed at commit `d6f3e1355d0f5aa84fb3e2af1ec3c00436145a7a`.
- `ralpha-security-check` provides read-only local checks for Secure Boot, AppArmor, UFW, root-device encryption detection and the conventional SSH service. Unknown or unsupported states remain unknown; this is not a penetration test, enforcement mechanism or security certification.
- `ralpha-doctor` provides read-only offline diagnostics for OS identity, kernel, architecture, desktop session, selected commands, root disk and memory. It sends no telemetry and makes no changes; tests cover its parser and JSON output.
- `ralpha-module` validates a local catalog, resolves dependency-first plans, and stores per-user enable/disable preferences atomically with owner-only file permissions. Enabling a module enables its dependencies; disabling a dependency is blocked while an enabled module needs it. Preference changes do not install, start, stop or execute modules. It rejects invalid manifests, missing dependencies and cycles.
- Project validation passed at commit `6ee0e02720f5292487fb75d6ffe5a6fad5e2573a`, including 23 Python tests, module planner smoke test, diagnostics JSON smoke test, profile CLI, build-script syntax, Plasma metadata and layout syntax.
- TimeFlow hardening: snapshots are written atomically with owner-only `0600` permissions; restore returns a non-zero exit when an application is missing. Regression tests cover both behaviours.
- The build pipeline generates a CycloneDX 1.5 SBOM from the built image's installed dpkg inventory and publishes its checksum. The SBOM inventory is not a vulnerability scan or signature. The image staging script now includes the read-only security checker. The planner rejects a missing or non-directory catalog path instead of reporting an empty catalog. Module activation preference storage now has regression coverage for default-enabled behaviour, persistence, file permissions and corrupt-state rejection. [Validation run 53007044315](https://github.com/rayyan-anwar/r-alpha-os/actions/runs/53007044315) passed all 45 Python tests, the module enable/disable CLI smoke test, and the remaining CI checks.
- Project validation at commit `45d2800ee25492ae115c95a6c6ce8853db94dc24` passed all 34 Python tests, module manifest validation, diagnostics JSON, profile CLI, script syntax, Plasma metadata and layout syntax. [Validation run](https://github.com/rayyan-anwar/r-alpha-os/actions/runs/52658993597).
- A read-only security posture checker and five regression tests were added. Validation run [52790244383](https://github.com/rayyan-anwar/r-alpha-os/actions/runs/52790244383) passed all 39 Python tests, the security-checker JSON smoke test, and all existing validation steps. The desktop image build at [run 52791304013](https://github.com/rayyan-anwar/r-alpha-os/actions/runs/52791304013) completed successfully. ISO and SBOM checksum/JSON verification passed, and the artifact was published at [artifact 18258738182](https://github.com/rayyan-anwar/r-alpha-os/actions/runs/52791304013/artifacts/18258738182). This build used commit `d0ead0f0a4d199a6baf6cceba1845bd669ba2cf1` and therefore predates the dependency-safety change now in `main`.
- Hosted desktop build run [52554609143](https://github.com/rayyan-anwar/r-alpha-os/actions/runs/52554609143) completed successfully for commit `fcfa2dcdf360ae3ee418a284717c8cd0af484ded`.
- Generated artifact: `r-alpha-os-desktop-0.1.0-prealpha-amd64.zip` (5,081,779,457 bytes; contains the ISO and `.sha256` file). [Download artifact](https://github.com/rayyan-anwar/r-alpha-os/actions/runs/52554609143/artifacts/18161545985). GitHub artifact retention is 7 days from upload (expires 2027-01-05 16:08 UTC).
- ISO SHA-256 recorded by the build: `ef61cda3249e126981c1e252f783ea137cbb6b1f6e38a2677d62786f8b3d1287`. The workflow ran `sha256sum --check`, `file` ISO 9660 recognition and `xorriso -report_el_torito`; all passed.
- The uploaded ZIP has a separate artifact digest: `sha256:aa1863882e9fea438f6dd4034c81a3de7e4e4e068f2c26c16497d37d8059acc0`.
- This proves image generation and basic ISO structure only. It does not prove a successful live boot, GUI startup, install, recovery or physical hardware compatibility.
- Build logs contain non-fatal ISO volume-label and Joliet-symlink warnings; review and clean these up in a later build rather than treating them as boot failures.

## Definition of 100%

- Reproducible, signed desktop ISO with installer, recovery and rollback.
- Fully implemented R-Alpha desktop experience with accessible settings, launcher, dock/taskbar, search, window management, file manager, notifications and theme system.
- Secure update pipeline, threat model, permissions, SBOM, vulnerability handling and security response process.
- Signed, dependency-aware module manager with install/update/remove/rollback.
- First-party app set, profiles and SDK.
- Hardware compatibility matrix and automated plus physical-device qualification.
- AOSP mobile edition on supported devices, with verified core hardware functions and OTA updates.
- Cross-device integration, release documentation and maintainers/community process.

## Latest image evidence

- [Build run 52791304013](https://github.com/rayyan-anwar/r-alpha-os/actions/runs/52791304013) succeeded. ISO SHA-256: `635d9a7c1df5bf862beb9247fbcbe62b8ad2ee001ce9ee058abfd372fcdcc2c9`.
- CycloneDX SBOM contains 2,283 installed-package entries. SBOM SHA-256: `67b70f854a4d73bb5b022ed97f6a5b15c151d140a7c9431b6c6e3af6377da747`.
- Artifact ZIP digest: `sha256:16bbc038481b6cf5da3ef2713f6cf225553f9c82fe2026291aa3040f78807ee1`; size 5,081,839,693 bytes; expires 2027-01-06 16:49 UTC.
- [Download artifact](https://github.com/rayyan-anwar/r-alpha-os/actions/runs/52791304013/artifacts/18258738182).
- The previous desktop image build, including build provenance and the graphical module preference manager, is [run 53165425106](https://github.com/rayyan-anwar/r-alpha-os/actions/runs/53165425106), from commit `7c587f6e26c83146b39776bfcee5ee24619db928`. It completed ISO, SBOM and artifact checks successfully. [Artifact 18413626157](https://github.com/rayyan-anwar/r-alpha-os/actions/runs/53165425106/artifacts/18413626157) is available until 2027-01-08. The previous image build [53173379961](https://github.com/rayyan-anwar/r-alpha-os/actions/runs/53173379961) includes the System Center and its KDE dialog dependency; its artifact is published. The current image build [53177461153](https://github.com/rayyan-anwar/r-alpha-os/actions/runs/53177461153) adds the graphical software profile manager, fixed privileged executable path and pkexec package; it is still running.

## Immediate release gates

1. Download the latest artifact before its 2027-01-06 expiry and follow [the UEFI VM boot procedure](VM-BOOT-TEST.md).
2. Record live-session, graphics, keyboard, pointer, storage, network, audio, shutdown and reboot results.
3. Fix any boot blockers and review non-fatal ISO volume-label/Joliet warnings.
4. Implement and test the desktop shell in vertical slices.
5. Add installer, recovery, signing and update flows before any public alpha installation recommendation.

**Do not interpret a green documentation/test workflow as proof that the operating system boots.**
