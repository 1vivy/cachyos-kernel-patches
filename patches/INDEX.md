# Patch Catalog Index

**Review date:** 2026-07-21
**Repository license:** GPL-2.0-only. Third-party excluded material retains its own license.

The exact-board audio patch lives in [`patches/audio/`](audio/). Desktop
dispositions live in [`patches/desktop/`](desktop/), with detailed MT7927 and
SuperIO notes under [`patches/networking/`](networking/) and
[`patches/superio/`](superio/). KVM references live in [`patches/kvm/`](kvm/).
Excluded material remains in [`patches/excluded-stealth/`](excluded-stealth/).

---

## Legend

| Color | Meaning |
|-------|---------|
| Green | Trusted/retained source class. Not proof that any change is applied to the current kernel. |
| Yellow | Reference or review item. Not ready for direct inclusion. |
| Red | Excluded stealth/anti-detection source. Stored for audit reference only; never for inclusion. |

## Desktop baseline

| Area | Status | Kernel Manager action |
|------|--------|-----------------------|
| X870E ALC1220 independent outputs | Yellow: cleanly applies and patched object compiles; full package and reboot validation not performed | Add the single patch from [`audio/`](audio/) only after reviewing its status |
| MT7927 Wi-Fi on Linux 7.1 | DKMS | Keep `mediatek-mt7927-dkms`; add no kernel patch |
| MT7927 Bluetooth | In-tree driver plus external firmware | Add no kernel patch |
| IT8696E / IT87952 | DKMS | Keep `it87-dkms-git`; add no kernel patch |
| RTL8127 / RTL8126 | In-tree `r8169` | Add no patch or competing DKMS module |
| OpenRGB | Userspace | Add no kernel patch |
| Ryzen X3D, USB4, IOMMU | In-tree | Add no kernel patch |

The conservative configuration and mutual-exclusion rules are documented in
[`desktop/README.md`](desktop/README.md).

---

## Green: Retained Upstream Sources

> **All Linux kernel rows still require present-vs-backport analysis and a clean build verification** before any patch file is created or applied to a running system. QEMU and libvirt commits are **not** kernel patches and are **never** valid CachyOS Kernel Manager builder inputs; they are retained as userspace reference only.

### Linux kernel (torvalds/linux)

| Commit (full pin) | Target Project | CKM Applicable? |
|-------------------|---------------|-----------------|
| `5bb9ac1865123356337a389af935d3913ee917ed` | Linux kernel / KVM | Pending: needs backport check + build verification |
| `e800decd9c0ac4349bcd8f8f9b29fd21fe93165e` | Linux kernel / KVM | Pending: needs backport check + build verification |
| `4b3b8a8b0df1a5e7a1af04ff512df2c80db35dc8` | Linux kernel / KVM | Pending: needs backport check + build verification |
| `bb365a506b1e6fb050c0fceaad354fe395385ef0` | Linux kernel / KVM | Pending: needs backport check + build verification |

### QEMU userspace (qemu/qemu)

| Commit (full pin) | Target Project | CKM Applicable? |
|-------------------|---------------|-----------------|
| `f522d2acc549dd11f495048330aa5f3f424a7dfa` | QEMU (userspace) | No: userspace only, not a kernel patch |
| `5dacb3b8fab99f8b4ed52b8d0334ff4547a01ab5` | QEMU (userspace) | No: userspace only, not a kernel patch |
| `8e7b708bdd502de998a41d2cc4b46fc3b1b6da0d` | QEMU (userspace) | No: userspace only, not a kernel patch |
| `38a557bc852c8e76347b8f53a82658cc83f0bb48` | QEMU (userspace) | No: userspace only, not a kernel patch |

### libvirt (libvirt/libvirt)

| Commit (full pin) | Target Project | CKM Applicable? |
|-------------------|---------------|-----------------|
| `4b86336da83c163b9bf4dd1187b635da78f3725b` | libvirt (userspace) | No: userspace only, not a kernel patch |
| `216cb57ef6fd5d9d0d2d7eeb9431c5f704d076ec` | libvirt (userspace) | No: userspace only, not a kernel patch |

---

## Yellow: Reference / Review

| Source | Pin | Target Project | CKM Applicable? | Notes |
|--------|-----|---------------|-----------------|-------|
| kernalix7/winpodx | `2e4b2f57ee26f3d5fd646bcf16a2b91585f7c81c` | Windows VM configuration bundle | No | Narrow per-system config; no standalone .patch file; not a kernel-builder input |

---

## Red: Excluded Stealth Sources

All entries below are stored in [`patches/excluded-stealth/`](excluded-stealth/) for audit reference. None are candidates for inclusion. Common grounds: anti-detection or spoofing intent, absent or incompatible license, unverifiable provenance, or being non-kernel configuration material.

Pins marked **unverified** were not resolved during the research pass; do not
assume any current commit hash.

| Source | Pin | Target Project | CKM Applicable? | Exclusion grounds |
|--------|-----|---------------|-----------------|-------------------|
| zhaodice/qemu-anti-detection | `2750c86d2d045243ba6617951487e41b25c05557` | QEMU (userspace) | No | Anti-detection fork; license and provenance concerns |
| Scrut1ny/AutoVirt | `dc67aee3787c86f1504d32c769c3480c7fdedef3` | KVM / QEMU scripts | No | Anti-detection configuration; not a kernel patch |
| Daaboulex/vfio-stealth-nix | `ea52650a6ead71188369a9f63dbffdf452ca06b5` | VFIO / KVM (NixOS config) | No | Stealth intent; NixOS module, not a discrete patch |
| ChrisEric1/Hypervisor-Phantom | `35b4cd185addcaccbbc9b0f0070660a757c940b2` | KVM / QEMU | No | Anti-detection patchset; provenance concerns |
| zarolxyz/kvm_cpu_patch | `473cabd147d0cbd8e2854d42ab6777640883d2ab` | Linux kernel / KVM | No | Stealth CPU ID spoofing; no standalone licensed patch |
| HikaruChang/proxmox-ve-anti-detection-dkms | `b67fb2f73327bf24752b0dab4e135c1ae424eba4` | Proxmox VE / KVM (DKMS) | No | Anti-detection DKMS; Proxmox-targeted, not CachyOS |
| DonnerPartyOf1/kvm-hidden | `7bfafedb1e56c3b306973bd5bde47740fcbc70e2` | Linux kernel / KVM | No | Stealth intent; license unclear |
| pbogre linux-6-18 gist | `ed9067d4585d149044ce1e6d2988dcb39d0b65f7` | Linux kernel / KVM | No | Ungated gist; stealth focus; no redistribution license |
| WCharacter/RDTSC-KVM-Handler | `247f0431a1f13cde1f2c356e13e16b52f30b10e2` | Linux kernel / KVM | No | RDTSC spoofing; no standalone licensed patch |
| SamuelTulach/BetterTiming | `3d95a8fe8a9e6f072c7732e83c6cca43023aa4a7` | Linux kernel / KVM | No | RDTSC/timing manipulation; license unclear |
| YungBinary/RDTSC-KVM-Handler-v2 | `cf808896d61c8f17516c0c3f2bd552714f8add97` | Linux kernel / KVM | No | RDTSC spoofing derivative; license unclear |
| 3vael/rdtsc | `c319893575a2748d50b817837cae2d8672ffa37a` | Linux kernel / KVM | No | RDTSC spoofing; source unavailable at review |
| so1icitx/vm-anti-detection | `d26309a779cf6b95a3b6dd2b9d24141634f11966` | KVM / QEMU | No | Anti-detection collection; mixed provenance |
| MarekSurek/cachyos-kvm-passthrough-patches | `v1.0.0` | CachyOS / KVM | No | Separate unverified stealth-adjacent patch collection |
| meowdiocre/devirtz-kernel | `7729c6b909e501e7f7fbb5843a0212f07981a8d3` | Linux kernel / KVM | No | Stealth kernel patchset; license unclear |
| Dreaming-Codes/BarelyMetal | `f16b6e6018f2dfd1891f6a8b21f19c49de2b3067` | KVM / macOS VM | No | Anti-detection; not a kernel patch |
| xing-fan-weiai/QEMU-full-emulation | `1528487a60cfe08a344876996bb57bb094bfcebd` | QEMU (userspace) | No | Full-emulation stealth config; not a kernel patch |
| Ape-xCV/Nika-Read-Only | `02d685f6192077e8661c7c3f9ed21516eee4f64b` | KVM / QEMU | No | Bundled binaries and game-oriented tooling; no license |
| KBapna/PVE-Kernel-Patches | `23418d8521aed32d20115a9e33fbab1413fc24ec` | Proxmox VE / KVM | No | Anti-detection focus; Proxmox-targeted, not CachyOS |
| KBapna/PVE-QEMU-Anti-Detection-patch | `ff3d26b68df668e5314cd31bf55ac9ed88133a7e` | Proxmox VE / QEMU | No | Anti-detection QEMU patch; not a kernel patch |
| AICodo/pve-emu-realpc | unverified | Proxmox VE / QEMU | No | Anti-detection emulation config; not a kernel patch |
