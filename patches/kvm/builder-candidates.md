# KVM Linux Patch Builder Candidates

Upstream commits from `torvalds/linux` tracked for possible inclusion in CachyOS kernel builds. The patch URL on each entry is copy/paste-ready for CachyOS Kernel Manager.

> **Candidate only.** Before applying any patch: first check whether the commit is already present in the target CachyOS source tree; then dry-run (`git apply --check`), build, boot, and regression-test.

---

## 1. KVM: x86: Return unsupported instead of invalid on access to unsupported PV MSR

- SHA: `5bb9ac1865123356337a389af935d3913ee917ed`
- Commit: https://github.com/torvalds/linux/commit/5bb9ac1865123356337a389af935d3913ee917ed
- Patch URL: https://github.com/torvalds/linux/commit/5bb9ac1865123356337a389af935d3913ee917ed.patch

---

## 2. KVM: x86: Only reset TSC Deadline Timer in apic_timer_expired on KVM_RUN

- SHA: `e800decd9c0ac4349bcd8f8f9b29fd21fe93165e`
- Commit: https://github.com/torvalds/linux/commit/e800decd9c0ac4349bcd8f8f9b29fd21fe93165e
- Patch URL: https://github.com/torvalds/linux/commit/e800decd9c0ac4349bcd8f8f9b29fd21fe93165e.patch

---

## 3. KVM: x86: synthesize CPUID bits only if CPU capability is set

- SHA: `4b3b8a8b0df1a5e7a1af04ff512df2c80db35dc8`
- Commit: https://github.com/torvalds/linux/commit/4b3b8a8b0df1a5e7a1af04ff512df2c80db35dc8
- Patch URL: https://github.com/torvalds/linux/commit/4b3b8a8b0df1a5e7a1af04ff512df2c80db35dc8.patch

---

## 4. KVM: x86: Unconditionally recompute CR8 intercept on PPR update

- SHA: `bb365a506b1e6fb050c0fceaad354fe395385ef0`
- Commit: https://github.com/torvalds/linux/commit/bb365a506b1e6fb050c0fceaad354fe395385ef0
- Patch URL: https://github.com/torvalds/linux/commit/bb365a506b1e6fb050c0fceaad354fe395385ef0.patch
