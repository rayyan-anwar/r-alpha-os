# R-Alpha Security Check

`ralpha-security-check` is a read-only local configuration snapshot tool included in the desktop image.

## Run

```bash
ralpha-security-check
ralpha-security-check --json
```

## Checks

- Firmware Secure Boot state, when `mokutil` is available.
- AppArmor kernel support, when `aa-status` is available.
- UFW status only. Other firewall managers are deliberately not inferred.
- Root device-mapper encryption only when `findmnt` and `cryptsetup` positively identify an active crypt mapping.
- The conventional `ssh.service` unit only.

The checker uses fixed argument arrays, never a shell, and applies a five-second timeout to each external command. It does not change settings, start or stop services, write files, access network resources, collect telemetry or upload results.

## Interpretation

- `enabled`, `active`, `encrypted`: the specific local check positively observed that state.
- `disabled`, `inactive`, `not-detected`: the specific check observed the corresponding negative state.
- `unknown`: the check was unavailable, inconclusive or failed. Unknown is not a pass.
- The tool does not inspect all firewall managers, all SSH implementations, all encryption layouts or application sandbox policies.

This is not a penetration test, vulnerability scan, policy enforcement system or security certification. It must not be used as a release-security sign-off.