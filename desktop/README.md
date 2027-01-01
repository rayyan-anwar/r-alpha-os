# R-Alpha OS Desktop

**Primary product and first release target.**

## Prototype baseline

- Kubuntu 26.04 LTS
- KDE Plasma and Wayland
- x86_64 / amd64
- Upstream Linux kernel and package repositories

The current image script is experimental. It uses Canonical's `livecd-rootfs` entrypoints and adds R-Alpha release metadata plus a small optional profile installer.

## Optional profiles

The image includes an initial KDE Plasma layout package, the `ralpha-desktop-setup` command, and `ralpha-profile` with six selectable package profiles:

```bash
ralpha-profile --list
ralpha-profile --show developer
sudo ralpha-profile --install developer
```

Apply the panel layout in a Plasma session with `ralpha-desktop-setup`. It provides a launcher, task manager, system tray, clock and show-desktop control using standard Plasma widgets. It is an initial layout, not a complete custom shell or full visual theme. Profiles use the configured Ubuntu/Kubuntu APT repositories. Installation displays the package list and requires confirmation; use `sudo ralpha-profile --install developer --yes` only when explicit non-interactive confirmation is intended. The AI profile provides Python tooling only; it does not bundle models or activate an AI agent. Profile installation requires administrator privileges and uses APT without shell execution.

## Graphical software profile manager

Open **R-Alpha Profile Manager** from the application launcher. It previews the selected profile's APT package list, asks for confirmation, then delegates installation to the existing profile CLI through the system administrator authentication helper (pkexec). Cancelling confirmation does not run the installer. The CLI validates package names and uses configured APT repositories. If pkexec is unavailable, use the documented terminal command instead. This installs packages only; it does not activate an AI assistant or install models.

## Build

On a compatible Ubuntu 26.04 host with root access:

```bash
sudo bash scripts/build-desktop-iso.sh
```

Output, SHA-256 checksum, CycloneDX 1.5 SBOM and SBOM checksum are written to `dist/`. The SBOM is built from the image's installed dpkg package inventory; it is not a vulnerability scan. Verify the checksum and El Torito boot catalog with `sudo apt-get install xorriso` followed by `bash scripts/verify-desktop-iso.sh dist/r-alpha-os-desktop-0.1.0-prealpha-amd64.iso`.

## First boot acceptance checklist

Do not mark the image as working until a clean VM boot verifies:

- [ ] ISO checksum matches
- [ ] UEFI boot reaches live desktop
- [ ] Login/session starts without fatal errors
- [ ] Display resolution and scaling work
- [ ] Keyboard, pointer and touchpad work
- [ ] Virtual disk is detected
- [ ] Wired and Wi-Fi networking work where virtual hardware supports them
- [ ] Audio output works
- [ ] Suspend/resume is tested where supported
- [ ] R-Alpha release metadata and profile tool are present
- [ ] Logs and known issues are recorded

The image also includes `ralpha-install-preflight`, a read-only check of architecture, RAM, free space and UEFI availability. It is not an installer and never changes disks or firmware; see [Installation preflight](../docs/INSTALL-PREFLIGHT.md).

The image also includes `ralpha-doctor`, a read-only, offline diagnostic command. It reports basic OS identity, kernel, desktop-session, command, memory and root-disk information. See [R-Alpha Doctor](../docs/RALPHA-DOCTOR.md). It does not send telemetry or change system state.

## Product experience

The intended launcher, dock/taskbar, window management, search, settings, file manager, notification, privacy and accessibility capabilities are specified in [Desktop Experience](../docs/DESKTOP-EXPERIENCE.md). They are product targets, not features claimed to be implemented in the current image.

## Release qualification

See [VM Boot Test](../docs/VM-BOOT-TEST.md), [Hardware Test Plan](../docs/HARDWARE-TEST-PLAN.md) and [Security Threat Model](../docs/SECURITY-THREAT-MODEL.md). These define tests and controls, not proof of implementation.

## Safety

This is an experimental pre-alpha image. It is not yet signed, reproducible from a pinned package snapshot, or qualified for physical installation. Boot it in a disposable VM first. Keep upstream package sources and license notices intact.

## Graphical module preference manager\n\nOpen **R-Alpha Module Manager** from the application launcher. It lists validated local modules, shows their declared-permission review, and changes the existing per-user activation preference through the same dependency-safe CLI. It requires KDE `kdialog`. This is a graphical preference/review tool only: it does not install, remove, download, start, sandbox or execute modules.\n\n## Local module catalog planner

The image includes `ralpha-module` and the manifest validator. Review declared permissions and dependencies before changing local activation preferences:

```bash
ralpha-module --catalog /path/to/catalog list
ralpha-module --catalog /path/to/catalog plan org.ralpha.example-theme
ralpha-module --catalog /path/to/catalog review org.ralpha.example-theme
```

This validates manifests, displays dependency order and reviews declared permissions. It does not download, install, remove or execute modules. Signature verification, a trusted catalog, permissions UI, transactional install and rollback are still required before enabling installation.
\n## R-Alpha System Center\n\nOpen **R-Alpha System Center** from the application launcher to view the existing read-only system diagnostics, local security configuration snapshot, and installation hardware preflight. The tool invokes the existing CLI reports and does not change system configuration, partition disks, or install software. KDE `kdialog` is included in the desktop image package list.\n