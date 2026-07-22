# AutoVirt AMD QEMU patch (quarantined)

This directory is an **archival/reference-only** copy of the upstream
AutoVirt AMD QEMU patch. It is excluded from every builder series and must
never be selected, renamed, or treated as an applyable CachyOS Kernel Manager
patch.

## Upstream provenance

- Project: [Scrut1ny/AutoVirt](https://github.com/Scrut1ny/AutoVirt)
- Source commit:
  [`dc67aee3787c86f1504d32c769c3480c7fdedef3`](https://github.com/Scrut1ny/AutoVirt/commit/dc67aee3787c86f1504d32c769c3480c7fdedef3)
- Source artifact:
  [`patches/QEMU/AMD-v11.0.0.patch`](https://raw.githubusercontent.com/Scrut1ny/AutoVirt/dc67aee3787c86f1504d32c769c3480c7fdedef3/patches/QEMU/AMD-v11.0.0.patch)
- Upstream Git blob SHA-1: `8bc7927ca9230d9eb43de0830a6ede1bce2616b1`
- Local archival filename: `AMD-v11.0.0.patch.disabled`
- Local SHA-256: `dd1a19cf918aa218df16855a0484a398940581d497186fd48fdd73243fde5dee`

The bytes in `AMD-v11.0.0.patch.disabled` are the verbatim source artifact at
the commit above. The `.patch.disabled` suffix is deliberate: it prevents
CachyOS Kernel Manager from discovering it as an applyable patch.

## Scope and licensing

Upstream labels this artifact for **QEMU 11.0.x, AMD**. Attribution remains
with the upstream AutoVirt authors and repository. AutoVirt supplies the GNU
General Public License, version 3, in `LICENSE`; its verbatim text is preserved
here as `COPYING.GPL-3.0` (SHA-256
`3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986`).

This third-party GPL-3.0 artifact is not relicensed by this repository's
GPL-2.0 license. Retention here establishes provenance and review context only;
it does not make the patch an endorsed, supported, or builder-eligible change.
