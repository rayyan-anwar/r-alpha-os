# R-Alpha OS

**Your System. Your Rules.**  
Open source. Infinite possibilities.

R-Alpha OS is a proposed open-source, modular computing ecosystem for desktop and mobile devices. The initial implementation uses an upstream Linux distribution for desktop and AOSP for mobile. A custom kernel is a long-term research track, not a prerequisite for the first release.

## Project status

**Pre-alpha foundation.** The repository contains architecture and governance documents, a module-manifest specification, and a small Python validator with tests. It is not yet a bootable operating system and does not include a kernel, installer, desktop shell, or mobile system image.

## Principles

- Open source and fork-friendly
- User choice and modularity
- Privacy and security by default
- Offline-capable core experience
- Accessible and hardware-conscious
- Community contributions with transparent review
- No forced AI or mandatory cloud account

## Planned editions

- Desktop: Linux-based
- Mobile: AOSP-based
- Hybrid: adaptive desktop/tablet experience
- Optional profiles: Developer, Gaming, Education, Privacy and AI

## Repository map

- `docs/` architecture, roadmap and decisions
- `desktop/` future desktop integration and shell
- `mobile/` future AOSP integration
- `core/` shared services and contracts
- `ai/` optional AI services
- `applications/` first-party apps
- `sdk/` developer interfaces
- `community/` contribution and governance documents
- `scripts/` development helpers

## First milestone

Create a reproducible desktop image based on an upstream Linux LTS distribution, boot it in a VM, document supported hardware, and publish checksums and build instructions.

## Licensing

Original code in this project is intended to use Apache-2.0 unless a subdirectory states otherwise. Third-party components retain their upstream licenses. See `LICENSE` and `docs/LICENSING.md`.
