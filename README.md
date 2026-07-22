# CachyOS kernel patches

A hardware-focused collection of Linux kernel patches and source-pinned
compatibility notes for CachyOS. Current areas are:

- Gigabyte X870E AORUS MASTER X3D ICE platform support
- An exact-board ALC1220 independent-output fix
- Carefully vetted KVM compatibility improvements
- Desktop component dispositions that prevent duplicate DKMS/in-tree patches

## Status

The ALC1220 patch cleanly applies to CachyOS 7.1.4-2 and its changed object
compiles through kbuild with Clang. It has not been packaged, installed, or
runtime-validated because that requires a full build and booting the patched
kernel. Every patch must be reviewed against the selected target source before
application.

## Layout

The current catalog is organized as:

    patches/
      INDEX.md
      audio/
        0001-alsa-hda-realtek-add-x870e-independent-outputs.patch
      desktop/
      networking/mt7927/
      superio/
      kvm/
        builder-candidates.md
        userspace-references.md
      excluded-stealth/
        MANIFEST.md

Start with [`patches/INDEX.md`](patches/INDEX.md). Only Linux entries listed in
an active patch document can become CachyOS Kernel Manager inputs. Desktop,
networking, and SuperIO documents explain why most hardware should remain
in-tree, DKMS-managed, or userspace-only. QEMU and libvirt references target
userspace, while `patches/excluded-stealth/` is a non-applyable quarantine.

## Applying a patch

When an approved Linux patch file is added, apply it from a kernel source tree:

    cd /usr/src/linux
    patch -p1 < /path/to/patches/<category>/0001-description.patch

Or with `git am` if the patch carries a proper mail header:

    git am /path/to/patches/<category>/0001-description.patch

Always verify the patch applies without fuzz and that the result builds
cleanly before running the patched kernel.

For the board audio fix, use the remote `.patch` URL in
[`patches/audio/README.md`](patches/audio/README.md). The KVM document contains
upstream candidates, not a default desktop series. Check whether each commit is
already present in the selected source first. Never add files or URLs from
`patches/excluded-stealth/` to a build.

## License

Original repository material and Linux kernel patches are licensed under the
GNU General Public License, version 2 only (GPL-2.0-only), consistent with the
Linux kernel itself. See LICENSE for the full text. Quarantined third-party
artifacts retain their upstream licenses and include adjacent provenance and
license notices; they are not relicensed by this repository.
