# R-Alpha OS Architecture

## Product model

R-Alpha is a desktop-first ecosystem with distinct platform foundations:
- **Desktop (priority):** upstream Linux distribution, Linux kernel, Wayland, KDE Plasma and R-Alpha shell integrations.
- **Mobile (later):** AOSP and Android-compatible Linux kernel, Android framework and HAL.
- **Hybrid (long term):** adaptive desktop/tablet experience, not a separate kernel.
- **Profiles:** Everyday, Developer, Gaming, Education, Privacy and AI presets.

## Layer model

1. Hardware and firmware
2. Kernel and drivers
3. Platform runtime (Linux userspace or Android framework)
4. Core services
5. Security and permission boundary
6. R-Alpha shared services and APIs
7. Shell and user experience
8. Applications and extensions

## Core vs optional

Core: boot chain, kernel, essential drivers, storage, networking primitives, identity/permission enforcement, update verification and recovery.

Optional: AI assistant, cloud sync, browser, media tools, widgets, developer tools, office apps and third-party extensions.

Users can remove or replace optional components through a dependency-aware package manager. Core changes require an advanced image-building workflow, clear warnings, recovery media and a rollback path.

## Desktop baseline

Initial target: Kubuntu 26.04 LTS, KDE Plasma and Wayland, systemd, and Flatpak for desktop apps. The base is an upstream starting point, not a claim that the R-Alpha shell or full OS is implemented. Pin exact package versions and image artifacts before a reproducible release build.

## Desktop experience

The planned launcher, dock/taskbar, window management, workspaces, search, settings, file management, notifications, privacy and accessibility capabilities are specified in [DESKTOP-EXPERIENCE.md](DESKTOP-EXPERIENCE.md).

## Mobile baseline

AOSP on a small set of explicitly supported devices only after the desktop reaches stability. Device support requires device trees, kernel sources, vendor interfaces and a maintainable update path. Do not promise universal Android app or hardware compatibility.

## Shared services

Optional identity, update metadata, app catalog, device pairing, sync, notifications, backup and AI orchestration. Cloud services remain optional; core computing must work offline.

## AI boundary

AI is an optional service. It uses scoped system APIs, explicit permissions, audit logs for privileged actions, and confirmation for destructive or sensitive operations. No unrestricted root shell.

## Custom kernel strategy

Use upstream kernels first; maintain configuration and targeted patches; contribute fixes upstream; keep independent kernel research in a separate experimental track. Production adoption requires measurable benefits and a full driver, security, power and compatibility plan.
