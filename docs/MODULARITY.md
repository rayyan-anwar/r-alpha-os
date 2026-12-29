# Modularity and user control

## User-facing levels

### Standard
Install/remove applications, themes, widgets, optional AI, and supported extensions.

### Advanced
Choose desktop shell, optional services, network tools, developer packages and supported system profiles.

### Image builder
Compose custom images, choose supported system components, configure kernel and drivers, and create a fork/distribution.

## Component manifest (concept)
Each component should declare:
- unique ID and version
- supported platform and release
- dependencies and conflicts
- required permissions
- data access and network behaviour
- install, update and uninstall hooks
- rollback/recovery behaviour
- license and source URL
- maintainer and security contact

## Safety
The package manager must prevent removal of required dependencies, warn about loss of functionality, preserve recovery options, and refuse unsigned or untrusted privileged system components by default.
