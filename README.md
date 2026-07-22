# cachyos-kernel-patches

A personal collection of custom Linux kernel patches intended for use with
CachyOS. Currently focused on:

- Gigabyte X870E AORUS MASTER X3D ICE platform support
- HDA audio fixes and quirks
- Carefully vetted KVM compatibility improvements

## Status

These patches are not yet published for general use. Each patch must be
reviewed against the target kernel version before application. What works
on one kernel release may not apply cleanly, or may be superseded, on
another.

## Layout

Once patches exist, they will be organized as:

    patches/
      <category>/
        0001-short-description.patch
        0002-short-description.patch

Categories will correspond to subsystem or hardware area (e.g., `audio`,
`kvm`, `platform`).

## Applying a patch

From a kernel source tree:

    cd /usr/src/linux
    patch -p1 < /path/to/patches/<category>/0001-description.patch

Or with `git am` if the patch carries a proper mail header:

    git am /path/to/patches/<category>/0001-description.patch

Always verify the patch applies without fuzz and that the result builds
cleanly before running the patched kernel.

## License

All patches in this repository are licensed under the GNU General Public
License, version 2 only (GPL-2.0-only), consistent with the Linux kernel
itself. See LICENSE for the full text.
