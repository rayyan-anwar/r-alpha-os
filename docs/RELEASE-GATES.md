# R-Alpha OS Desktop Release Gates

A release label or percentage must never substitute for evidence. Each gate requires a recorded artifact or test result.

## Gate A: Build integrity
- Build on a clean supported runner from a tagged source revision.
- Record the exact base image, package repository state and package versions.
- Produce ISO and SHA-256 checksum.
- Verify ISO filesystem and boot catalog.
- Generate and retain an SBOM.
- Publish build logs and known limitations.

## Gate B: Virtual-machine boot
- Boot the ISO in a clean UEFI VM.
- Confirm live session, graphics, keyboard, pointer, storage, networking and audio.
- Test shutdown and reboot.
- Capture logs and screenshots for the release record.
- Test installation only on disposable virtual disks.

## Gate C: Installation and recovery
- Installer must clearly identify target disks and destructive operations.
- Require explicit confirmation before partition changes.
- Test install, first boot, update, rollback and recovery.
- Never advertise physical installation as safe until tested on supported hardware.

## Gate D: Security
- Verify package signatures and update repository trust.
- Review default services, firewall posture and user privileges.
- Verify encrypted storage option and recovery-key handling.
- Run dependency and vulnerability scans.
- Publish threat model, SBOM and security contact.

## Gate E: Usability and hardware
- Test supported hardware matrix, suspend/resume, display scaling, Wi-Fi, Bluetooth, audio, camera and input.
- Test accessibility, localization and keyboard-only operation.
- Measure idle memory, boot time and common workload performance.
- Publish known issues and minimum/recommended requirements.

## Gate F: Release
- Reproducible or documented repeatable build.
- Signed release checksums and provenance.
- Upgrade and rollback tests.
- Documentation, support policy and release notes.
- No unresolved critical/high severity security findings.

Until all gates pass, the image remains an experimental pre-alpha build.
