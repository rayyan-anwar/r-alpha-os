# R-Alpha OS Desktop Threat Model

**Status:** Initial design baseline, not a completed security audit.

## Assets to protect

- Boot integrity and trusted system updates
- User files, credentials, encryption keys and browser data
- Package sources, module signing keys and release artifacts
- Microphone, camera, location and other device permissions
- Network identity and local service exposure
- Recovery media and rollback state

## Trust boundaries

1. Firmware and boot chain
2. Kernel and privileged system services
3. Package manager and signed repositories
4. User applications and optional modules
5. AI assistant and external model providers
6. Optional cloud sync and remote services

## Threats and required controls

| Threat | Required control before stable release |
|---|---|
| Tampered ISO or update | Signed release metadata, trusted signing keys, checksum verification and rollback protection |
| Malicious module | Repository review, signed provenance, explicit permissions, sandboxing and revocation |
| Privilege escalation | Least privilege, polkit policy review, no routine root sessions, AppArmor and security updates |
| Data theft | User consent, encrypted storage option, app permission controls and secret-safe logs |
| Malicious AI action | Scoped APIs, explicit confirmation for sensitive actions, audit trail and no unrestricted root shell |
| Compromised cloud account | Optional cloud services, MFA support, minimal stored data and account recovery |
| Physical device loss | Full-disk encryption option and recovery-key handling guidance |
| Vulnerable dependency | SBOM, automated scanning, upstream patch tracking and release blocking for critical issues |
| Downgrade attack | Signed monotonic update metadata and protected rollback policy |
| Denial of service | Resource limits for optional services and recovery boot path |

## Defaults

- No mandatory online account or telemetry.
- No AI service with unrestricted privileged access.
- No unsigned third-party module execution with elevated privileges.
- Core boot, storage, permission enforcement, update verification and recovery are protected components.
- Security-sensitive actions must be understandable, logged where appropriate and reversible when possible.
- Keep upstream security mechanisms enabled unless a documented compatibility issue requires a reviewed change.

## Release-blocking tests

- Reject tampered or unsigned update metadata.
- Reject a module that requests unknown permissions.
- Verify unprivileged applications cannot write protected system paths.
- Verify AI tools cannot invoke arbitrary root commands.
- Verify firewall and service exposure match documented defaults.
- Verify encrypted-install recovery and key-loss warnings.
- Verify rollback cannot silently install an older vulnerable release.
- Verify recovery media can restore a failed update without deleting user data.

## Scope limitation

This document defines intended controls and tests. It does not prove that any control is implemented, enabled or independently audited. The stable-release security gate requires code, automated negative tests and an external review.
