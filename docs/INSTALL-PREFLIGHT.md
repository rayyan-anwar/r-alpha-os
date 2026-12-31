# Installation preflight

The image includes `ralpha-install-preflight`, a read-only preliminary check for the current desktop prototype.

Run:

```bash
ralpha-install-preflight
ralpha-install-preflight --json
```

It checks x86_64 architecture, at least 4 GiB detected RAM, at least 25 GiB free on the inspected filesystem, and whether the current environment exposes a UEFI firmware interface. Missing UEFI is a warning rather than an automatic failure.

**Safety boundary:** this is not an installer. It does not inspect every hardware device, validate partitions, resize disks, change firmware settings, or write to storage. A passing result is not a compatibility guarantee and does not make the image safe for physical installation. Back up important data and use the disposable-VM boot checklist first.
