# Desktop Baseline

**Runtime:** linux-cachyos 7.1.4-1  
**Source:** linux-cachyos 7.1.4-2

The **only kernel patch being authored in this pass** is a separate, board-specific HDA audio fix tracked in `patches/audio/`. Every other component on this platform either ships in-tree, runs through DKMS, or lives in userspace.

**The normal desktop baseline uses zero custom Kernel Manager patches.** DKMS modules stay installed and keep working as usual.

---

## Patch layers

| Layer | What it means | Kernel Manager input? |
|-------|--------------|----------------------|
| **In-tree** | Already merged into linux-cachyos. Nothing to do. | No |
| **DKMS module** | Built against running kernel headers at install time. Managed by pacman. | No |
| **Userspace** | Application or daemon running outside the kernel. | No |
| **Kernel patch** | A `.patch` file applied to kernel source before the build. | Yes |

If a component is already in-tree or covered by DKMS, adding it again as a Kernel Manager patch produces a duplicate symbol. The build fails, or the wrong module loads. Choose one layer per component, not both.

---

## Mutually exclusive choices

| Component | Correct disposition | Do not combine with |
|-----------|---------------------|---------------------|
| MT7927 Wi-Fi | `mediatek-mt7927-dkms 2.13-1` | Kernel Manager MT7927 patch series |
| IT8696E / IT87952 | `it87-dkms-git 332.20f2f2f` | Any in-tree or patched it87 variant |
| RTL8127 / RTL8126 | In-tree r8169 + current linux-firmware | r8168-dkms or r8125-dkms |

---

## Build settings

These are Kernel Manager configuration options, not patch files.

| Option | Value |
|--------|-------|
| Scheduler | EEVDF + CachyOS patches |
| HZ | 1000 |
| Tickrate | Idle (not full-tickless) |
| Preemption | Full |
| THP | madvise |
| CPU optimization | Native |
| LTO | Clang ThinLTO |
| RT | Off |
| Forced Zen4 | Off |
| AutoFDO / Propeller | Off unless locally generated profiles are present |

Idle tickless gives consistent desktop responsiveness. Full tickless trades that consistency for micro-latency gains that don't apply to a desktop workload, so leave it off.

Do not add X3D scheduler patches, ACS override patches, USB4 patches, IOMMU patches, or anything listed in [`../excluded-stealth/MANIFEST.md`](../excluded-stealth/MANIFEST.md) to a desktop build.

---

## Already working in-tree

- **Ryzen 9800X3D + amd-pstate:** No patch needed.
- **ASM4242 USB4:** No patch needed.
- **IOMMU:** No patch needed.
- **RTL8127 / RTL8126 Ethernet:** In-tree r8169 with current linux-firmware. Do not add r8168 or r8125 DKMS.

---

## Userspace, not kernel patches

- **OpenRGB 1.0rc3:** Userspace application. Not a Kernel Manager input.

---

## Verification

```sh
# Confirm running package version
pacman -Q linux-cachyos

# List active DKMS modules
dkms status

# Confirm amd-pstate is active
cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_driver
# expect: amd-pstate-epp

# Confirm r8169 owns ethernet (not r8168 or r8125)
lsmod | grep r816
```

---

## Related documents

- MT7927 Wi-Fi: [`../networking/mt7927/README.md`](../networking/mt7927/README.md)
- IT8696E / IT87952 SuperIO: [`../superio/README.md`](../superio/README.md)
- KVM candidates: [`../kvm/README.md`](../kvm/README.md)
- Excluded stealth material: [`../excluded-stealth/MANIFEST.md`](../excluded-stealth/MANIFEST.md)
