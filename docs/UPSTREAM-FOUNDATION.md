# Upstream Foundation and Reuse Policy

R-Alpha OS is a derivative Linux distribution assembled from existing, openly
licensed components. It does not copy proprietary operating systems or claim
ownership of upstream work.

## First desktop base

The first desktop image uses the Kubuntu live system as its upstream foundation:

- Ubuntu LTS base, repositories, kernel packages and security maintenance.
- KDE Plasma desktop, KWin compositor, Qt libraries and KDE applications.
- Ubuntu/Kubuntu hardware enablement, firmware packaging and device drivers.
- Ubuntu live image tooling and installer components supplied by the selected
  Kubuntu release.
- APT/dpkg for system packages; Flatpak may be offered for optional desktop apps.

R-Alpha-owned code is layered on top: branding, Plasma defaults, profile
presets, setup utilities, module metadata, first-party applications and later
the original shell/services. The initial release must remain compatible with
the upstream package and update model.

## Reuse rules

1. Prefer upstream packages and supported integration points over forking.
2. Keep each upstream license and required copyright/attribution notices.
3. Record the exact upstream release, image source, package versions and build
   inputs for every release candidate.
4. Do not remove security updates or essential boot, storage, networking,
   accessibility, recovery and hardware-support packages from user profiles.
5. Keep optional features removable through supported package boundaries.
6. Never bundle proprietary assets, fonts, logos, firmware or applications
   without redistribution rights.
7. A derivative distribution must not imply endorsement by Ubuntu, Canonical,
   KDE or Kubuntu.

## Release engineering

The build pipeline must pin a supported upstream release and use its official
repositories and image-building entrypoints. Every candidate needs a software
bill of materials, license inventory, checksum, build provenance, successful
UEFI boot test and installation/recovery test before it is called installable.

## Why this approach

Reusing a maintained distribution gives R-Alpha a working kernel, driver
ecosystem, package infrastructure and desktop foundation. Engineering effort
can then go into original user experience and services rather than rebuilding
mature operating-system infrastructure.
