# cachyos-kernel-patches

A personal collection of custom Linux kernel patches intended for use with
CachyOS. Currently focused on:

- Gigabyte X870E AORUS MASTER X3D ICE platform support
- HDA audio fixes and quirks
- Carefully vetted KVM compatibility improvements

## Status

No active patch is currently published for general use. Each candidate must
be reviewed against the target kernel version before application. What works
on one kernel release may not apply cleanly, or may be superseded, on another.

## Layout

The current catalog is organized as:

    patches/
      INDEX.md
      kvm/
        builder-candidates.md
        userspace-references.md
      excluded-stealth/
        MANIFEST.md

Start with [`patches/INDEX.md`](patches/INDEX.md). Only Linux entries listed in
[`patches/kvm/builder-candidates.md`](patches/kvm/builder-candidates.md) can
become CachyOS Kernel Manager inputs. QEMU and libvirt references target
userspace, while `patches/excluded-stealth/` is a non-applyable quarantine.

## Applying a patch

When an approved Linux patch file is added, apply it from a kernel source tree:

    cd /usr/src/linux
    patch -p1 < /path/to/patches/<category>/0001-description.patch

Or with `git am` if the patch carries a proper mail header:

    git am /path/to/patches/<category>/0001-description.patch

Always verify the patch applies without fuzz and that the result builds
cleanly before running the patched kernel.

For Kernel Manager, use the remote `.patch` URLs in
[`patches/kvm/builder-candidates.md`](patches/kvm/builder-candidates.md). Check
whether each commit is already present in the selected kernel source first.
Never add files or URLs from `patches/excluded-stealth/` to a build.

## License

Original repository material and Linux kernel patches are licensed under the
GNU General Public License, version 2 only (GPL-2.0-only), consistent with the
Linux kernel itself. See LICENSE for the full text. Quarantined third-party
artifacts retain their upstream licenses and include adjacent provenance and
license notices; they are not relicensed by this repository.
