# Desktop

The first desktop prototype targets Ubuntu 26.04 LTS using the Kubuntu live image build configuration, KDE Plasma and Wayland.

Run the image build on an Ubuntu 26.04 host with root access:

```bash
sudo bash scripts/build-desktop-iso.sh
```

The script uses Canonical's `livecd-rootfs` build entrypoints and adds `/etc/ralpha-os-release` to the live filesystem. Output and SHA-256 checksum are written to `dist/`.

This is an experimental pre-alpha image. It is not yet signed, reproducible from a pinned package snapshot, or qualified for installation on physical hardware. Boot-test it in a disposable VM first. Keep the upstream Kubuntu identity and package sources intact.
