# R-Alpha OS

**Your System. Your Rules.**  
Open source. Infinite possibilities.

R-Alpha OS is an open-source, modular operating-system project. **The desktop is the primary product and first-release priority.** The initial desktop is Linux-based; mobile is a separate future AOSP edition and does not block desktop development.

## Project status

**Experimental pre-alpha image built; VM boot and installation are not yet qualified.** The repository contains architecture and governance documents, a module-manifest specification and validator, six APT-backed profile presets, an initial KDE Plasma panel layout package, and a hosted amd64 desktop image build. The ISO checksum, El Torito boot-catalog and SBOM checks passed in GitHub Actions. This does not establish a successful live boot or safe installation. [Download the latest pre-alpha artifact](https://github.com/rayyan-anwar/r-alpha-os/actions/runs/52791304013/artifacts/18258738182) (temporary GitHub Actions artifact, expires 2027-01-06).

## Product direction

- **Desktop first:** a polished, fast, privacy-first KDE/Linux desktop.
- **Mobile later:** separate AOSP-based device project after desktop stability.
- **Hybrid long term:** adaptive experience for tablets and convertible PCs.
- **Open source:** users can customize, replace, remove and contribute optional components.
- **Protected foundations:** boot, kernel, essential drivers, storage, security, verified updates and recovery are protected from casual removal.
- **No forced cloud or AI:** core computing works offline; AI and cloud services are optional.

## Experience goals

R-Alpha aims to combine useful workflows familiar from macOS, Windows and Linux: dock/taskbar, global search, window snapping, virtual desktops, polished settings, file management, app catalog, notification controls, privacy dashboard, accessibility tools and deep customization. The interface, branding and implementation will be original, not a copy of another operating system.

The first original-feature prototype, [R-Alpha TimeFlow](docs/TIMEFLOW.md), provides validated named application-workspace snapshots with dry-run restore. It is not yet a full session or backup system. See [Original Features](docs/ORIGINAL-FEATURES.md) for implementation contracts.

See [Desktop Experience](docs/DESKTOP-EXPERIENCE.md) for the product specification, [UEFI VM Boot Test](docs/VM-BOOT-TEST.md) for the first runtime qualification procedure, and [Project Status](docs/STATUS.md) for evidence-based completion estimates and release gates.

## Foundation

R-Alpha deliberately reuses the maintained Kubuntu/Ubuntu and KDE foundations instead of rebuilding a kernel, driver stack or package manager. The upstream reuse, attribution and licensing policy is documented in [Upstream Foundation](docs/UPSTREAM-FOUNDATION.md).

- Desktop target: Kubuntu 26.04 LTS / KDE Plasma / Wayland, x86_64.
- Mobile research target: AOSP on explicitly supported devices, later.
- Module manifest v0.1 is metadata only; `ralpha-module` validates manifests, plans dependencies and stores local enable/disable preferences with dependency-safety checks. It does not install or execute modules.
- `ralpha-doctor` provides offline, read-only system diagnostics without telemetry.
- `ralpha-security-check` provides a limited read-only local security posture snapshot; it is not a security certification. See [Security Check](docs/SECURITY-CHECK.md).
- Original project code is intended to use Apache-2.0; third-party components retain their upstream licenses.

## First milestone

Build the desktop image, boot it in a virtual machine, validate basic hardware and networking, then publish checksums and build instructions. Do not call it a release until those checks pass.

## Repository map

- `docs/` architecture, product experience, roadmap and decisions
- `desktop/` desktop image and future shell integration
- `mobile/` future AOSP integration
- `core/` shared services and contracts
- `ai/` optional AI services
- `applications/` first-party apps
- `sdk/` developer interfaces
- `scripts/` development helpers

## Build status

See [Roadmap](docs/ROADMAP.md) and [Desktop README](desktop/README.md). The experimental image build requires a compatible Ubuntu 26.04 environment and must be VM-tested before use on physical hardware.
