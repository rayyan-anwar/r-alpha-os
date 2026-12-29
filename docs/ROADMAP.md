# Roadmap

All dates are estimates and depend on contributors, hardware, and testing capacity.

## Milestone 0: Project foundation
- [x] Product direction and initial architecture
- [x] Open-source governance scaffold
- [x] Create public GitHub repository
- [ ] Review license and governance with contributors
- [x] Add architecture decision records

## Milestone 1: Desktop bootable prototype
- [x] Select Ubuntu 26.04.1 LTS / Kubuntu desktop baseline
- [x] Add first livecd-rootfs image build script (package snapshot still unpinned)
- [ ] Run the first image build and boot it in a virtual machine
- [ ] Basic R-Alpha branding
- [ ] Publish checksums and build instructions

## Milestone 2: Desktop experience
- [ ] Login and lock screen
- [ ] Shell and launcher
- [ ] Settings and control centre
- [ ] File manager integration
- [ ] App installation and removal

## Milestone 3: Modular system
- [ ] Component manifest format
- [ ] Dependency-aware module manager
- [ ] Safe uninstall and rollback
- [ ] Community extension review

## Milestone 4: Security and maintenance
- [ ] Signed updates
- [ ] Recovery and rollback
- [ ] Permission model
- [ ] SBOM and dependency scanning
- [ ] Security response process

## Milestone 5: AI services
- [ ] Optional assistant
- [ ] Local/cloud model routing
- [ ] Permission-scoped actions
- [ ] Offline behaviour

## Milestone 6: Mobile research and prototype
- [ ] Select supported device
- [ ] Build AOSP image
- [ ] Verify boot, calls, Wi-Fi, camera, sensors and OTA
- [ ] Integrate R-Alpha interface

## Milestone 7: Universal ecosystem
- [ ] Device Connect
- [ ] Optional sync and backup
- [ ] SDK and app catalog
- [ ] Stable release qualification


## Milestone 0.1: Module format foundation
- [x] Define module manifest v0.1
- [x] Add machine-readable JSON Schema
- [x] Add example theme manifest
- [x] Add standard-library Python validator
- [x] Add five validator tests
- [ ] Confirm GitHub Actions workflow run


## Current build caveats
- The desktop image pipeline is committed but has not yet completed a hosted build.
- The build uses Canonical's livecd-rootfs entrypoints; the first output must be inspected and boot-tested before release.
- No physical-device compatibility, Secure Boot signing, OTA update system, or mobile image is claimed.
