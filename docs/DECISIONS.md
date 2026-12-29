# Architecture Decision Records

## ADR-001: Linux-first desktop
**Status:** Proposed  
Use an upstream Linux LTS base for the first desktop prototype to inherit hardware support and security maintenance.

## ADR-002: AOSP mobile
**Status:** Proposed  
Use AOSP for mobile rather than attempting to port the desktop userspace to phones.

## ADR-003: Modular optional components
**Status:** Accepted as product principle  
Optional applications and services must be independently installable/removable. Core boot and security foundations are protected.

## ADR-004: Apache-2.0 for original code
**Status:** Proposed  
Use Apache-2.0 for original R-Alpha code, while preserving all upstream licenses and notices.

## ADR-005: AI is optional and permission-scoped
**Status:** Accepted as product principle  
AI cannot receive unrestricted root access and must request confirmation for sensitive operations.

## ADR-006: Ubuntu 26.04 LTS desktop baseline
**Status:** Proposed  
Use Ubuntu 26.04 LTS as the initial desktop base, with KDE Plasma on Wayland as the R-Alpha desktop experience. Prefer the LTS series over interim releases for the first prototype. Pin exact package versions and image artifacts in the build pipeline before publishing an ISO.
