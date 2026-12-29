# Desktop Hardware Qualification Plan

This document defines proposed targets and tests. It is not a compatibility certification.

## Provisional hardware targets

| Tier | CPU / memory | Storage | Intended use |
|---|---|---|---|
| Minimum target | 64-bit x86 CPU, 4 GB RAM | 30 GB free | Basic desktop session and browser |
| Recommended target | 4+ CPU threads, 8 GB RAM | SSD, 50 GB free | Everyday productivity and development |
| Performance target | Modern 6+ core CPU, 16 GB+ RAM | NVMe SSD | Gaming, virtualization and local AI workloads |

These are engineering targets, not vendor requirements or verified minimums. Final requirements must be based on measured clean-install, idle-memory, update and workload tests.

## First candidate test profile

- AMD Ryzen 3 3250U
- Integrated Radeon Vega 3 graphics
- 8 GB RAM
- SSD storage

This is a candidate test configuration only. No compatibility claim is made until the live image and installed system have been tested on the actual machine.

## Qualification matrix

| Area | Test | Release gate |
|---|---|---|
| Firmware | UEFI boot; Secure Boot on/off | Documented pass/fail |
| Graphics | Native resolution, scaling, external display, suspend/resume | No blocking display failure |
| Input | USB keyboard/mouse, touchpad, function keys | All essential input works |
| Storage | SATA/NVMe detection, install, reboot | No data loss; correct boot entry |
| Network | Ethernet, Wi-Fi, Bluetooth | Supported adapters connect reliably |
| Audio | Speakers, headphones, microphone, mute keys | Basic playback/recording works |
| Power | Battery reporting, suspend, resume, shutdown | No critical wake or power regression |
| Updates | Download, verify, install, reboot, rollback | Recovery path proven |
| Accessibility | Keyboard-only navigation, scaling, contrast, screen reader | No release-blocking barrier |
| Performance | Idle RAM, boot time, app launch, thermals | Publish measured results |

## Hardware support policy

- Publish exact tested device models and firmware versions.
- Distinguish tested, community-reported and unsupported hardware.
- Prefer upstream Linux drivers and firmware packages.
- Do not promise that every Wi-Fi, fingerprint, GPU, printer or laptop hotkey works.
- Collect logs only with user consent and redact serial numbers, MAC addresses and other identifiers.
- Do not recommend installing a pre-alpha image over a user's main operating system.
