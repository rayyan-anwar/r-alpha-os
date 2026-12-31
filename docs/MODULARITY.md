# Modularity and user control

## User-facing levels

### Standard
Install/remove applications, themes, widgets, optional AI, and supported extensions.

### Advanced
Choose desktop shell, optional services, network tools, developer packages and supported system profiles.

### Image builder
Compose custom images, choose supported system components, configure kernel and drivers, and create a fork/distribution.

## Component manifest
Each component declares:
- unique ID and version
- supported platform and release
- dependencies and conflicts
- required permissions
- data access and network behaviour
- install, update and uninstall hooks
- rollback/recovery behaviour
- license and source URL
- maintainer and security contact

## Current implementation boundary

scripts/ralpha-module validates local manifests and resolves dependency order. Its enable and disable commands now persist per-user activation preferences in ~/.config/ralpha-os/modules.json (or $XDG_CONFIG_HOME/ralpha-os/modules.json). The state file is written atomically with owner-only permissions. Modules are enabled by default until explicitly disabled. Enabling a module also enables its dependency chain. Disabling a dependency is refused while an enabled module depends on it.

These commands change preferences only. They do not install packages, stop/start services, load plugins, execute module code, or grant permissions. The graphical manager and runtime enforcement are not implemented yet.

## Safety

The eventual package manager must prevent removal of required dependencies, warn about loss of functionality, preserve recovery options, and refuse unsigned or untrusted privileged system components by default. Core boot, kernel, essential drivers, storage, security and recovery components must remain protected.
