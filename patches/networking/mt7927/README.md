# MT7927 Wi-Fi

**Runtime:** linux-cachyos 7.1.4-1  
**Source:** linux-cachyos 7.1.4-2

---

## Status

The MT7927 upstream driver series targets **v7.2** and is **absent from v7.1**. v7.2 is not yet released. Do not add any commit from this series as a Kernel Manager patch while building against v7.1 source. The correct disposition for v7.1 is the DKMS package.

---

## Recommended disposition

Use `mediatek-mt7927-dkms 2.13-1` for v7.1 builds.

```sh
# Confirm installed version (read-only)
pacman -Q mediatek-mt7927-dkms

# Check DKMS build status
dkms status | grep mt7927

# Check the DKMS-provided driver stack is loaded
lsmod | grep -E 'mt7925e|mt792x|mt76'

# Check the device is enumerated and bound to the module
lspci -k | grep -A2 -i mediatek
```

---

## Upstream series (v7.2 target)

21 commits. The series runs from first to last:

- First: [`9f1accf3069a0cd42c14ca6c7d44d5b17cc48a80`](https://github.com/torvalds/linux/commit/9f1accf3069a0cd42c14ca6c7d44d5b17cc48a80)
- Last: [`bef8367b48e94cc16f033d0a37711e38d401f739`](https://github.com/torvalds/linux/commit/bef8367b48e94cc16f033d0a37711e38d401f739)

Key commits within the series:

| Commit | Purpose |
|--------|---------|
| [`35a5dcc71735eb42606be34e313f9eb8148b6a42`](https://github.com/torvalds/linux/commit/35a5dcc71735eb42606be34e313f9eb8148b6a42) | PCI device ID |
| [`3be5a0d417da36ce7445a3738c9c161aaf769123`](https://github.com/torvalds/linux/commit/3be5a0d417da36ce7445a3738c9c161aaf769123) | Firmware paths |
| [`b0dddf55af8147699182d002af1f7ff017dc5cfd`](https://github.com/torvalds/linux/commit/b0dddf55af8147699182d002af1f7ff017dc5cfd) | Disable ASPM and runtime PM |

These commits are recorded here as upstream reference for a future v7.2 build. They are not candidates for Kernel Manager while v7.1 is the build target.

---

## Mutual exclusion

`mediatek-mt7927-dkms` and the Kernel Manager MT7927 patch series must **not** be active at the same time. The DKMS module and an in-tree driver built from the patch series export the same symbols. Loading both produces a conflict; one or the other fails to load, and the result is unpredictable.

When a v7.2 build becomes available and the series is in-tree, remove the DKMS package before switching. Until then, keep the DKMS package and add nothing from this series to the Kernel Manager patch list.

---

## Bluetooth (MT6639)

Bluetooth support for this chipset was merged separately and is already present in v7.1:

- [`28b7c5a6db74e9305c6cbcbe52f259ff1cf85158`](https://github.com/torvalds/linux/commit/28b7c5a6db74e9305c6cbcbe52f259ff1cf85158)

No Bluetooth patch is needed for this build.

The remaining MT6639 work is firmware blob packaging, handled by `linux-firmware` updates through the normal package feed. No USB ID quirk patch is needed: the current machine has no enumerated MediaTek Bluetooth USB function.

```sh
# Confirm no MediaTek BT USB device is enumerated
lsusb | grep -i mediatek

# Check Bluetooth controller state
rfkill list
```
