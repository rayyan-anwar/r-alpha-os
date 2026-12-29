# R-Alpha OS Desktop Experience

**Product direction:** Desktop-first. Mobile is a separate future edition and must not block the desktop milestone.

## Design goal

Build a distinctive desktop that combines the strongest workflow ideas found across established operating systems without copying proprietary interfaces, assets, names, or code. R-Alpha owns its visual language, interaction patterns, defaults, and accessibility behaviour.

## Experience principles

- Fast, predictable, keyboard-first, and usable with mouse, touch, and assistive technology.
- Calm visual hierarchy with light and dark themes, system-wide accent colour, readable typography, and consistent spacing.
- Progressive disclosure: simple defaults, advanced controls when requested.
- User control without making essential security and recovery components casually removable.
- Offline-first. No mandatory R-Alpha account, cloud sync, or AI service.

## Desktop shell capabilities

| Area | R-Alpha capability |
|---|---|
| Launcher | Search-first application launcher, pinned apps, categories, recent items |
| Taskbar / dock | Configurable bottom or side panel, pinned and running apps, tray, clock |
| Window management | Snap zones, tiling, maximize, overview, workspaces, keyboard shortcuts |
| Multitasking | Virtual desktops, per-workspace wallpapers, quick app switching |
| Search | Unified local app, file, settings and optional web search with source labels |
| Quick settings | Wi-Fi, Bluetooth, audio, brightness, power, accessibility and theme |
| Notifications | Grouping, quiet hours, per-app controls and notification history |
| Files | Tabs, split view, search, previews, archives, network locations and safe trash |
| Clipboard | Optional local clipboard history with sensitive-content exclusions |
| Settings | Searchable control centre with clear categories and reversible changes |
| Apps | Signed repository packages and Flatpak integration; source and permissions shown |
| Backup | User-controlled snapshots, restore points and recovery media |
| Accessibility | High contrast, scaling, keyboard navigation, screen reader support, reduced motion |
| Privacy | Permission dashboard, telemetry off by default, clear network and background activity controls |

## Familiarity without imitation

- From macOS-style workflows: dock, global search, polished settings, hot corners, spaces and consistent visual finish.
- From Windows-style workflows: taskbar, start/search launcher, window snapping, file management and broad peripheral support.
- From Linux desktops: choice of components, package transparency, scripting, multiple workspaces and deep configuration.
- R-Alpha additions: modular profiles, permission-first AI, privacy dashboard, offline-first setup and user-composable system images.

These are capability inspirations, not promises that every feature already exists.

## Profiles

Profiles are presets, not separate operating systems. Users can edit them after setup.

- Everyday: balanced defaults and common applications.
- Developer: terminal, editors, containers/VM tools and development libraries.
- Gaming: graphics stack, game launchers and controller support where hardware permits.
- Education: learning, document, accessibility and classroom tools.
- Privacy: stricter network, permissions and telemetry settings.
- AI: optional local/cloud AI tools, explicit scopes and action confirmations.

## Release sequencing

1. Bootable desktop image and VM smoke test.
2. Installer/recovery and update strategy.
3. Branded shell, launcher, taskbar and settings.
4. Window management, file manager and notifications.
5. App catalog, module management and signed updates.
6. Hardware qualification, accessibility, performance and security testing.
7. Stable desktop release.
8. Mobile research as a separate track.

## Non-goals for the first desktop release

- Replacing the Linux kernel.
- Reimplementing every desktop application.
- Guaranteeing all PC hardware or Windows software compatibility.
- Shipping unrestricted AI system control.
- Building a phone OS in parallel with the desktop alpha.

## Acceptance criteria

A feature is not complete because it is documented or appears in a mock-up. It must be implemented, tested on supported hardware or a VM, and have documented limitations. Security-sensitive features additionally require threat review and negative tests.
