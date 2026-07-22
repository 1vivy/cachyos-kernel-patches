# KVM Userspace References

These are upstream **compatibility and configuration references** from QEMU and libvirt. They are not Kernel Manager inputs and cannot be applied to a kernel tree. They are tracked here because they pair with or depend on kernel-side KVM changes documented in `builder-candidates.md`.

---

## QEMU (github.com/qemu/qemu)

### 1. kvm: Enable -cpu option to hide KVM

- SHA: `f522d2acc549dd11f495048330aa5f3f424a7dfa`
- Commit: https://github.com/qemu/qemu/commit/f522d2acc549dd11f495048330aa5f3f424a7dfa

### 2. KVM: i386: Default disable ignore guest PAT quirk

- SHA: `5dacb3b8fab99f8b4ed52b8d0334ff4547a01ab5`
- Commit: https://github.com/qemu/qemu/commit/5dacb3b8fab99f8b4ed52b8d0334ff4547a01ab5

### 3. target: i386: HLT type that ignores EFLAGS.IF

- SHA: `8e7b708bdd502de998a41d2cc4b46fc3b1b6da0d`
- Commit: https://github.com/qemu/qemu/commit/8e7b708bdd502de998a41d2cc4b46fc3b1b6da0d

### 4. target/i386: query mshv accel for supported cpuids

- SHA: `38a557bc852c8e76347b8f53a82658cc83f0bb48`
- Commit: https://github.com/qemu/qemu/commit/38a557bc852c8e76347b8f53a82658cc83f0bb48

---

## libvirt (GitHub mirror)

The canonical libvirt GitLab host was not resolvable from the review
environment, so the source-pinned GitHub mirror is used below.

### 1. qemu: stop silently narrowing the guest CPU during live migration

- SHA: `4b86336da83c163b9bf4dd1187b635da78f3725b`
- Commit (GitHub mirror): https://github.com/libvirt/libvirt/commit/4b86336da83c163b9bf4dd1187b635da78f3725b

### 2. cpu_map: update vmx-* features

- SHA: `216cb57ef6fd5d9d0d2d7eeb9431c5f704d076ec`
- Commit (GitHub mirror): https://github.com/libvirt/libvirt/commit/216cb57ef6fd5d9d0d2d7eeb9431c5f704d076ec
