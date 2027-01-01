# Roadmap

Dates are estimates and depend on contributors, hardware and testing capacity. **Desktop is the primary release track. Mobile is intentionally deferred.** A checkbox is marked complete only when the work exists and has been verified.

## Milestone 0: Open-source foundation
- [x] Product direction and initial architecture
- [x] Open-source governance scaffold
- [x] Public GitHub repository
- [x] Architecture decision records
- [x] Module manifest v0.1, schema, example and validator
- [ ] Review license and governance with contributors
- [x] Confirm validator and profile-tool CI run

## Milestone 1: Desktop bootable prototype
- [x] Select Kubuntu 26.04 LTS / KDE Plasma / Wayland baseline
- [x] Add experimental live image build script and workflow
- [x] Verify hosted image build succeeds on GitHub Actions (run 52791304013; ISO and SBOM verification passed)
- [x] Inspect generated ISO filesystem, SHA-256 and El Torito boot catalog (VM boot remains a separate pending gate)
- [ ] Boot ISO in a clean VM (UEFI and legacy where supported)
- [ ] Verify display, keyboard, pointer, storage, networking, audio and suspend
- [ ] Publish build instructions and known limitations

## Milestone 2: Desktop identity and shell
- [ ] R-Alpha branding, boot splash, login and lock screen
- [x] Initial Plasma launcher/taskbar and system tray layout package
- [ ] Full custom R-Alpha launcher, dock and shell
- [ ] Window snapping, overview and virtual desktops
- [ ] Search and keyboard shortcut system
- [ ] Settings/control centre and theme controls
- [ ] File manager integration and notifications
- [ ] Accessibility and localization baseline

## Milestone 3: Reliable desktop platform
- [ ] Installer and partitioning safety
- [ ] Recovery environment and rollback
- [ ] Update strategy, signing and verification
- [ ] App catalog and package integration
- [x] Local module dependency planning and dependency-safe activation preferences (no install/uninstall runtime yet)
- [x] Initial KDE graphical module preference and permission-review manager (no install/uninstall runtime yet)
- [ ] Signed module catalog, transactional installation and safe uninstall
- [x] Draft hardware qualification matrix and test plan
- [ ] Run hardware compatibility and performance tests

## Milestone 4: Security and maintenance
- [x] Initial desktop threat model and permission-boundary design documented
- [ ] Implement and test the full permission model
- [ ] Signed updates and trusted keys
- [x] Generate and publish CycloneDX SBOM from the built image's installed package inventory (run 52791304013; checksum and JSON validation passed)
- [ ] Vulnerability/dependency scanning and policy-based release blocking
- [ ] Security response process and disclosure channel
- [ ] Backup/restore and recovery tests

## Milestone 5: Optional AI and profiles
- [x] Initial Everyday, Developer, Gaming, Education, Privacy and AI package presets
- [x] Add a graphical profile manager for optional APT package profiles (profile UI; broader settings integration remains open)
- [ ] Optional assistant with scoped permissions
- [ ] Local/cloud model routing
- [ ] Confirmation for sensitive actions
- [ ] Offline behaviour and privacy controls

## Milestone 6: Stable desktop release
- [ ] Supported hardware list
- [ ] Accessibility and usability qualification
- [ ] Installation, upgrade and rollback test matrix
- [ ] Reproducible build and release checksums
- [ ] Documentation, support and release signing

## Milestone 7: Mobile research (after desktop stability)
- [ ] Select supported device
- [ ] Build AOSP image
- [ ] Verify boot, calls, Wi-Fi, camera, sensors and OTA
- [ ] Integrate R-Alpha interface

## Milestone 8: Universal ecosystem
- [ ] Device Connect
- [ ] Optional sync and backup
- [ ] SDK and app catalog
- [ ] Cross-device handoff
- [ ] Stable ecosystem qualification

## Current build caveats

- Hosted amd64 ISO build run 52791304013 completed. ISO SHA-256 and El Torito checks passed; SBOM checksum and JSON checks passed. [Latest artifact](https://github.com/rayyan-anwar/r-alpha-os/actions/runs/52791304013/artifacts/18258738182). This still does not establish successful VM boot.
- The generated ISO still requires UEFI live-session, installation, recovery and hardware qualification before release.
- No physical-device compatibility, Secure Boot signing, OTA update system, installer or mobile image is claimed.
- The module manifest is metadata only; the CLI validates/plans and stores safe local activation preferences, but does not install or execute modules.


## Implemented desktop foundations (not release qualification)
- [x] Add TimeFlow CLI prototype for named application-workspace snapshots, validation and dry-run restore
- [x] Add TimeFlow safety tests and usage documentation
- [ ] Integrate TimeFlow with KDE window/session APIs and add a graphical history interface
- [x] Add six optional APT package profiles (Everyday, Developer, Gaming, Education, Privacy and AI tooling)
- [x] Add profile validation and installation CLI
- [x] Add initial KDE Plasma panel layout package and user-run setup command
- [x] Run project validation workflow successfully after profile-tool changes
- [x] Confirm desktop ISO build succeeds and publish its artifact (run 52791304013; temporary artifact)
- [ ] Apply and verify Plasma layout in the generated image
