# Architecture Decision Records

## ADR-001: Linux-first desktop
**Status:** Accepted  
Use an upstream Linux LTS base for the first desktop release to inherit hardware support and security maintenance.

## ADR-002: AOSP mobile, deferred
**Status:** Accepted  
Use AOSP for mobile rather than porting desktop userspace to phones. Mobile work must not delay the desktop release.

## ADR-003: Modular optional components
**Status:** Accepted  
Optional applications and services must be independently installable/removable. Core boot and security foundations are protected.

## ADR-004: Apache-2.0 for original code
**Status:** Proposed  
Use Apache-2.0 for original R-Alpha code, while preserving all upstream licenses and notices.

## ADR-005: AI is optional and permission-scoped
**Status:** Accepted  
AI cannot receive unrestricted root access and must request confirmation for sensitive operations.

## ADR-006: Kubuntu 26.04 LTS desktop baseline
**Status:** Proposed  
Use Kubuntu 26.04 LTS with KDE Plasma on Wayland as the initial desktop base. Pin exact package versions and image artifacts before publishing an ISO.

## ADR-007: Desktop-first release strategy
**Status:** Accepted  
Prioritize a stable, polished desktop operating system. Defer AOSP mobile implementation until desktop installation, recovery, updates, security and hardware qualification are in place.

## ADR-008: Original cross-platform desktop experience
**Status:** Accepted  
Use familiar capability patterns from established desktop operating systems (dock/taskbar, search, window snapping, workspaces, settings and file management) while keeping R-Alpha branding, visual design, code and interaction details original. See [Desktop Experience](DESKTOP-EXPERIENCE.md).
