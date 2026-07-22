# Excluded stealth-related material

This directory is a quarantine boundary for researched third-party material
that alters virtualization-identification behavior or otherwise targets
guest-side anti-detection. It is **archival/reference-only**. Nothing beneath
this directory is part of a CachyOS Kernel Manager builder series, an active
patch queue, or a supported kernel or QEMU configuration.

## Boundary rules

- Quarantined code must use a non-applyable extension such as
  `.patch.disabled`; do not rename it to a filename ending in `.patch`.
- Preserve upstream provenance, the pin, and license information beside any
  archived bytes.
- Do not copy artifacts whose redistribution license has not been verified.
  Record their upstream raw URL in `MANIFEST.md` instead.
- A checksum identifies each copied artifact. Re-check it before any archival
  refresh.
- This repository's GPL-2.0 license does not relicense third-party material.
  The AutoVirt archive remains GPL-3.0 as documented in `autovirt/`.

`MANIFEST.md` is the exclusion memo: it records the sources researched, their
pinned provenance where available, target layer, licensing state, known raw
artifact form, and why each remains excluded.
