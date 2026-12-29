# R-Alpha Original Desktop Features

This document distinguishes product concepts from working software. A feature becomes implemented only when code, tests and desktop integration exist.

## Product identity

R-Alpha should combine a familiar desktop foundation with original, user-controlled workflows. The following names are R-Alpha product concepts; they are not claims of global uniqueness or patent novelty.

## Feature contracts

### Living Desktop
A profile-aware desktop that switches between user-selected layouts (Everyday, Developer, Gaming, Education, Privacy and AI). Switching must be reversible, previewable and must not uninstall applications without confirmation.

### Intent Engine
A local-first command interface that maps explicit user intents to a small allowlisted action catalogue. It must display a preview and request confirmation for file changes, network actions, installation, power operations or privileged tasks. No unrestricted root shell.

### TimeFlow
A named workspace history and restore experience. The first command-line prototype is implemented in `desktop/tools/ralpha-timeflow.py`. It stores application launch recipes and offers dry-run restore. Full window/session restoration remains future work.

### System Composer
A graphical composer for optional modules and profiles. It must resolve dependencies, show disk/network impact, reject unsigned or incompatible packages, preserve protected foundations and support rollback. Current module manifest validation is groundwork only; no package installer is implemented.

### Privacy Mirror
A unified view of application permissions, network activity and background services. It must use platform security interfaces and clearly distinguish observed facts from estimates. No telemetry collection by R-Alpha is required for the initial version.

### App Passport
A per-application transparency record: package origin, signature status where available, declared permissions, update source and resource usage. It must not label an app "safe" solely because it is installed from a repository.

### Continuity Mesh
Optional, end-to-end encrypted device-to-device transfer of user-selected files and workspace metadata. No mandatory cloud account. Device pairing, key rotation, revocation and conflict handling are required before release.

### Device DNA
A local hardware capability and compatibility report that recommends suitable profiles and settings. It must explain recommendations and never silently overclock, disable security or change firmware settings.

## Delivery sequence

1. Bootable image and virtual-machine qualification.
2. Desktop shell identity and profile-aware layout.
3. TimeFlow GUI and integration with KDE workspaces.
4. Privacy Mirror and App Passport based on auditable Linux interfaces.
5. System Composer with safe dependency handling and rollback.
6. Intent Engine with scoped actions and explicit confirmations.
7. Continuity Mesh and Device DNA after security review.

## Release rule

A concept, mock-up, README, or package list is not a completed feature. Completion requires implementation, automated tests, integration tests, user documentation and a documented security review where relevant.
