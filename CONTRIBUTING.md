# Contributing to R-Alpha OS

Thank you for considering a contribution.

## Before contributing
1. Read `CODE_OF_CONDUCT.md`, `SECURITY.md`, and `docs/ARCHITECTURE.md`.
2. Search existing issues before opening a new one.
3. For major changes, open a design discussion first.
4. Keep changes focused and document user-visible behaviour.

## Pull requests
- Use a descriptive title and explain the motivation.
- Include tests or reproducible validation steps.
- Document security, privacy, performance, and accessibility impacts.
- Do not include secrets, personal data, proprietary firmware, or code without compatible licensing.
- Preserve upstream copyright and license notices.

## Component rules
Optional modules must declare dependencies, permissions, update channel, data access, uninstall behaviour, and rollback strategy. Core boot, kernel, storage, and security components require extra review and must not be presented as safely removable applications.

## Licensing
By submitting a contribution, you agree that it is offered under the license stated for the relevant project component. Third-party contributions retain their applicable upstream licenses.
