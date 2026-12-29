# R-Alpha Doctor

`ralpha-doctor` is a read-only, offline system diagnostic included in the desktop image.

## Usage

```bash
ralpha-doctor
ralpha-doctor --json
```

It reports the R-Alpha identity marker, kernel and architecture, whether a graphical session is detected, availability of selected system commands, root filesystem capacity and memory information.

## Privacy and safety

- No network requests, telemetry, uploads or background service.
- No administrator privileges required.
- Does not modify files, packages, settings or services.
- JSON output is intended for local troubleshooting and can be attached manually to a support request after reviewing it for system details.

This is a first diagnostic utility, not a full hardware compatibility or security audit.
