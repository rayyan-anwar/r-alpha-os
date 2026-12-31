# UEFI virtual-machine boot test

This is the first runtime qualification gate for the experimental desktop image. It must be completed on a real VM; ISO checksum and boot-catalog checks are not substitutes.

## Host preparation (Windows 11)

1. Download the current ISO artifact from the latest successful [R-Alpha OS desktop build](https://github.com/rayyan-anwar/r-alpha-os/actions/workflows/build-desktop.yml).
2. Extract the ZIP and keep the ISO and its SHA-256 file together.
3. Install a current VirtualBox release or use another UEFI-capable hypervisor.
4. Verify the ISO before booting:
   - Open PowerShell in the folder containing the ISO.
   - Run `Get-FileHash .\r-alpha-os-desktop-0.1.0-prealpha-amd64.iso -Algorithm SHA256`.
   - Compare the hash with the value in the adjacent `.iso.sha256` file (ignore the filename portion of that file).

## VirtualBox profile

- Name: R-Alpha OS Pre-Alpha
- Type: Linux
- Version: Ubuntu (64-bit)
- Memory: 4096 MB (close other applications on an 8 GB host)
- CPUs: 2
- Virtual disk: 30 GB, dynamically allocated (do not install to it during the first boot test)
- System: enable EFI; optical drive first in boot order
- Display: VMSVGA, 128 MB video memory
- Network: NAT
- Attach the downloaded ISO to the optical drive.

## First boot

1. Start the VM and select the live/try option. Do not start installation.
2. Wait for the desktop session to load.
3. Check display, keyboard, pointer, terminal, virtual disk visibility, network and audio.
4. Open a terminal and run:
   ```bash
   ralpha-doctor --json
   ralpha-security-check --json
   ralpha-profile --list
   ralpha-module --catalog /usr/share/ralpha-os/modules list
   ```
   The last command is expected to report an error if the image does not ship a module catalog; this is not a boot failure. Do not invent or create a catalog just to make this command pass.
5. Test shutdown and reboot.
6. Record the VM application/version, VM firmware mode, ISO SHA-256, results, screenshots and relevant logs.

## Result recording

| Check | Result | Notes |
|---|---|---|
| UEFI boot | Not yet tested | |
| Live desktop | Not yet tested | |
| Display / scaling | Not yet tested | |
| Keyboard / pointer | Not yet tested | |
| Storage detection | Not yet tested | |
| Network | Not yet tested | |
| Audio | Not yet tested | |
| Diagnostics commands | Not yet tested | |
| Shutdown / reboot | Not yet tested | |

## Safety

- Do not install to a physical disk.
- Do not attach host folders or personal data during the first test.
- If the image fails to boot, record the exact screen/error and VM settings; do not describe the image as boot-tested.
- A successful VM boot does not qualify physical hardware, installer, dual-boot, encryption, updates or recovery.
