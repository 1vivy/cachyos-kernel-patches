# Exclusion manifest

This is a research inventory, not an active patch index. All entries are
excluded because they are stealth/anti-detection material, target a different
delivery layer, lack sufficient licensing/provenance for redistribution, or a
combination of those conditions. No entry is part of a builder series.

`License not verified` means no redistribution conclusion was made and no
artifact bytes were copied. `Raw URL` is supplied only where a concrete public
artifact was identified; a default-branch URL is explicitly marked unpinned.

| Project and provenance pin | Canonical URL | Layer / target | License state | Artifact form / raw URL | Exclusion reason |
| --- | --- | --- | --- | --- | --- |
| `zarolxyz/kvm_cpu_patch` @ `473cabd147d0cbd8e2854d42ab6777640883d2ab` | <https://github.com/zarolxyz/kvm_cpu_patch> | Linux kernel / KVM CPU | License not verified | No concrete raw artifact retained | CPU-identification spoofing; unverified redistribution terms. |
| `zhaodice/qemu-anti-detection` @ `2750c86d2d045243ba6617951487e41b25c05557` | <https://github.com/zhaodice/qemu-anti-detection> | QEMU userspace | License not verified | [QEMU patch](https://raw.githubusercontent.com/zhaodice/qemu-anti-detection/2750c86d2d045243ba6617951487e41b25c05557/qemu-10.2.2.patch) | QEMU anti-detection patch, not a kernel series. |
| `Daaboulex/vfio-stealth-nix` @ `ea52650a6ead71188369a9f63dbffdf452ca06b5` | <https://github.com/Daaboulex/vfio-stealth-nix> | NixOS VFIO / KVM configuration | GPL-2.0 reported upstream | [Nix module (unpinned default branch)](https://raw.githubusercontent.com/Daaboulex/vfio-stealth-nix/main/module.nix) | NixOS configuration and stealth intent; not a patch artifact. |
| `Scrut1ny/AutoVirt` @ `dc67aee3787c86f1504d32c769c3480c7fdedef3` | <https://github.com/Scrut1ny/AutoVirt> | QEMU 11.0.x / AMD | GPL-3.0 verified | [`AMD-v11.0.0.patch`](https://raw.githubusercontent.com/Scrut1ny/AutoVirt/dc67aee3787c86f1504d32c769c3480c7fdedef3/patches/QEMU/AMD-v11.0.0.patch); archived only as `autovirt/AMD-v11.0.0.patch.disabled` | QEMU anti-detection content; quarantined, never builder-eligible. |
| `ChrisEric1/Hypervisor-Phantom` @ `35b4cd185addcaccbbc9b0f0070660a757c940b2` | <https://github.com/ChrisEric1/Hypervisor-Phantom> | QEMU / KVM | License not verified | [Intel QEMU patch](https://raw.githubusercontent.com/ChrisEric1/Hypervisor-Phantom/35b4cd185addcaccbbc9b0f0070660a757c940b2/Hypervisor-Phantom/patches/QEMU/intel-qemu-10.1.0.patch) | Anti-detection patchset; licensing not established. |
| `HikaruChang/proxmox-ve-anti-detection-dkms` @ `b67fb2f73327bf24752b0dab4e135c1ae424eba4` | <https://github.com/HikaruChang/proxmox-ve-anti-detection-dkms> | Proxmox VE / KVM DKMS | License not verified | [DKMS patch](https://raw.githubusercontent.com/HikaruChang/proxmox-ve-anti-detection-dkms/b67fb2f73327bf24752b0dab4e135c1ae424eba4/001-anti-detection.patch) | Proxmox-specific anti-detection DKMS delivery. |
| `DonnerPartyOf1/kvm-hidden` @ `7bfafedb1e56c3b306973bd5bde47740fcbc70e2` | <https://gitlab.com/DonnerPartyOf1/kvm-hidden> | Linux kernel / KVM | License not verified | [Mirror qemu.patch](https://raw.githubusercontent.com/dur-randir/kvm-hidden/master/qemu.patch) (mirror; unpinned) | Stealth patchset; original is on GitLab and mirror provenance is insufficient. |
| `pbogre` gist @ `ed9067d4585d149044ce1e6d2988dcb39d0b65f7` | <https://gist.github.com/pbogre/6a35716f8d99bcb08b56160a86b0f45f> | Linux kernel / KVM timing and CPUID | License not verified | [linux-6-18.patch](https://gist.github.com/pbogre/6a35716f8d99bcb08b56160a86b0f45f/raw/ed9067d4585d149044ce1e6d2988dcb39d0b65f7/linux-6-18.patch) | Gist patch lacks a verified redistribution license. |
| `WCharacter/RDTSC-KVM-Handler` @ `247f0431a1f13cde1f2c356e13e16b52f30b10e2` | <https://github.com/WCharacter/RDTSC-KVM-Handler> | Linux kernel / KVM RDTSC | License not verified | No concrete raw artifact retained | Timing manipulation with unverified license. |
| `SamuelTulach/BetterTiming` @ `3d95a8fe8a9e6f072c7732e83c6cca43023aa4a7` | <https://github.com/SamuelTulach/BetterTiming> | Linux kernel / KVM timing | License not verified | [timing.patch (unpinned default branch)](https://raw.githubusercontent.com/SamuelTulach/BetterTiming/master/timing.patch) | Timing manipulation; excluded stealth-oriented kernel patch. |
| `YungBinary/RDTSC-KVM-Handler-v2` @ `cf808896d61c8f17516c0c3f2bd552714f8add97` | <https://github.com/YungBinary/RDTSC-KVM-Handler-v2> | Linux kernel / KVM RDTSC | License not verified | [kernel patch](https://raw.githubusercontent.com/YungBinary/RDTSC-KVM-Handler-v2/cf808896d61c8f17516c0c3f2bd552714f8add97/kernel-patch-6.8.0-65.patch) | RDTSC spoofing derivative with unverified license. |
| `3vael/rdtsc` @ `c319893575a2748d50b817837cae2d8672ffa37a` | `github.com/3vael/rdtsc` (unavailable at review) | Linux kernel / KVM RDTSC | License not verified | No public raw artifact confirmed | Source was unavailable at review; no bytes copied. |
| `so1icitx/vm-anti-detection` @ `d26309a779cf6b95a3b6dd2b9d24141634f11966` | <https://github.com/so1icitx/vm-anti-detection> | KVM / QEMU collection | MIT reported upstream | No concrete raw artifact retained | Mixed-provenance anti-detection collection, not an active series. |
| `MarekSurek/cachyos-kvm-passthrough-patches` @ `v1.0.0` | <https://github.com/MarekSurek/cachyos-kvm-passthrough-patches> | CachyOS / KVM passthrough | GPL-2.0 reported upstream | No concrete raw artifact retained | Separate passthrough patch collection; not adopted or provenance-reviewed. |
| `meowdiocre/devirtz-kernel` @ `7729c6b909e501e7f7fbb5843a0212f07981a8d3` | <https://github.com/meowdiocre/devirtz-kernel> | Linux kernel / KVM | NOASSERTION / no license assertion verified | No concrete raw artifact retained | Stealth kernel patchset with unclear redistribution terms. |
| `Dreaming-Codes/BarelyMetal` @ `f16b6e6018f2dfd1891f6a8b21f19c49de2b3067` | <https://github.com/Dreaming-Codes/BarelyMetal> | KVM / macOS VM | License not verified | No concrete raw artifact retained | Anti-detection configuration; not a kernel patch series. |
| `xing-fan-weiai/QEMU-full-emulation` @ `1528487a60cfe08a344876996bb57bb094bfcebd` | <https://github.com/xing-fan-weiai/QEMU-full-emulation> | QEMU userspace | MIT reported upstream | No concrete raw artifact retained | QEMU full-emulation/stealth configuration, outside kernel scope. |
| `Ape-xCV/Nika-Read-Only` @ `02d685f6192077e8661c7c3f9ed21516eee4f64b` | <https://github.com/Ape-xCV/Nika-Read-Only> | KVM / QEMU configuration | License not verified | [Fedora module patch (unpinned default branch)](https://raw.githubusercontent.com/Ape-xCV/Nika-Read-Only/main/0013-fedora-strip-modules.patch) | Read-only configuration source with unverified license. |
| `KBapna/PVE-Kernel-Patches` @ `23418d8521aed32d20115a9e33fbab1413fc24ec` | <https://github.com/KBapna/PVE-Kernel-Patches> | Proxmox VE / KVM | License not verified | [RDTSC.patch (unpinned default branch)](https://raw.githubusercontent.com/KBapna/PVE-Kernel-Patches/main/RDTSC.patch) | Proxmox-targeted timing/anti-detection patch. |
| `KBapna/PVE-QEMU-Anti-Detection-patch` @ `ff3d26b68df668e5314cd31bf55ac9ed88133a7e` | <https://github.com/KBapna/PVE-QEMU-Anti-Detection-patch> | Proxmox VE / QEMU | License not verified | [qemupatch.patch (unpinned default branch)](https://raw.githubusercontent.com/KBapna/PVE-QEMU-Anti-Detection-patch/main/QEMU/qemupatch.patch) | Proxmox QEMU anti-detection patch, outside kernel scope. |
| `AICodo/pve-emu-realpc` (pin unverified) | <https://github.com/AICodo/pve-emu-realpc> | Proxmox VE / QEMU | License not verified | No concrete raw artifact retained | Pin and licensing were not verified; excluded pending provenance review. |

## Copied-artifact exception

Only the AutoVirt QEMU AMD patch has been copied, because the pinned upstream
revision provides GPL-3.0 licensing. Its exact bytes, local SHA-256, source
blob SHA-1, and license text are documented in [`autovirt/README.md`](autovirt/README.md).
Every other row is a URL-only research record; no unverified artifact bytes
are present in this directory.
