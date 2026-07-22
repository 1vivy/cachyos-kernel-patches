# SuperIO and Platform Devices

**Runtime:** linux-cachyos 7.1.4-1  
**Source:** linux-cachyos 7.1.4-2

---

## IT8696E / IT87952 (fan control, hardware monitor)

These chips are working via DKMS. No kernel patch is needed or authored.

**Current DKMS package:** `it87-dkms-git 332.20f2f2f`  
Upstream: https://github.com/frankcrawford/it87

### Resource conflict handling

If `dmesg` shows an ACPI resource conflict for the IT87 chip, the scoped module parameter is preferred:

```
it87.ignore_resource_conflict=1
```

Set it in `/etc/modprobe.d/it87.conf` or as a kernel parameter. Do not set `acpi_enforce_resources=lax`. That option relaxes ACPI enforcement globally across all drivers and is unnecessary here.

The current machine is already working. Do not change the configuration.

### Verification

```sh
# Confirm DKMS module is built and active
dkms status | grep it87

# Check sensor readout
sensors | grep -A5 it87

# Check for resource conflict messages
dmesg | grep -i "it87\|resource conflict" | head -20
```

---

## RTL8127 / RTL8126 (10G / 5G Ethernet)

These adapters use the in-tree **r8169** driver with current `linux-firmware`. No DKMS package and no kernel patch is needed.

Do not install `r8168-dkms` or `r8125-dkms`. They conflict with r8169 and provide no benefit for these chips on this kernel.

### Verification

```sh
# Confirm r8169 owns the interfaces
lsmod | grep r816

# Check driver binding per interface
for d in /sys/class/net/*/device/driver; do
  echo "$d -> $(readlink "$d")"
done | grep r816
```

---

## OpenRGB 1.0rc3

Userspace application. Not a kernel component and not a Kernel Manager input. RGB control runs through existing HID and i2c kernel interfaces already present in linux-cachyos. No patch is needed.

---

## What this directory does not contain

No `.patch` files live here. Everything above is either in-tree or DKMS. If a future kernel release breaks IT87 DKMS compatibility, a patch would be authored here and tracked the same way as the KVM candidates in [`../kvm/builder-candidates.md`](../kvm/builder-candidates.md).
