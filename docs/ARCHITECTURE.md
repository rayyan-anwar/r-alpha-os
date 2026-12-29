# R-Alpha OS Architecture

## Product model
A shared product identity and service contract across distinct platform foundations:
- Desktop: upstream Linux distribution, Linux kernel, Wayland, desktop shell.
- Mobile: AOSP and Android-compatible Linux kernel, Android framework and HAL.
- Hybrid: adaptive UI and device integration, not a separate kernel.
- Optional profiles: Developer, Gaming, Education, Privacy and AI.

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
Initial evaluation target: Ubuntu LTS or another well-supported upstream LTS base; KDE Plasma and Wayland; systemd; Flatpak for desktop apps. The exact base release and package strategy must be pinned in an Architecture Decision Record before image builds.

## Mobile baseline
AOSP on a small set of explicitly supported devices. Device support requires available device trees, kernel sources, vendor interfaces and a maintainable update path. Do not promise universal Android app or hardware compatibility.

## Shared services
Identity (optional account), update metadata, app catalog, device pairing, sync, notifications, backup and AI orchestration. Cloud services remain optional; core computing must work offline.

## AI boundary
AI is an optional service. It uses scoped system APIs, explicit permissions, audit logs for privileged actions, and confirmation for destructive or sensitive operations. No unrestricted root shell.

## Custom kernel strategy
Use upstream kernels first; maintain configuration and targeted patches; contribute fixes upstream; keep independent kernel research in a separate experimental track. Production adoption requires measurable benefits and a full driver, security, power and compatibility plan.
