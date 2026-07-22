# KVM Patch Candidates

This directory tracks upstream KVM patches for possible manual inclusion into a CachyOS kernel build via **CachyOS Kernel Manager**.

## How Kernel Manager consumes patches

Kernel Manager accepts patches as a **flat ordered list**. Each entry is one of:

- A local path: `file:///absolute/path/to/something.patch`
- A remote URL that ends in `.patch`

There is no series file. Order matters: patches apply top to bottom in the order you provide them.

## What belongs in each file

`builder-candidates.md` contains only patches against **linux** (torvalds/linux or a CachyOS linux fork). These are the only patches Kernel Manager can apply to a kernel tree.

`userspace-references.md` tracks related QEMU and libvirt upstream commits. Kernel Manager cannot consume these; they are recorded here as compatibility context.

## Kernel Manager source reference

The patch-list UI lives in `src/conf-window.cpp` of the CachyOS Kernel Manager:

- `conf-window.cpp` at commit `6b4a373e6a4e7295a0803034e597c4f2a055a411`:
  https://github.com/CachyOS/kernel-manager/blob/6b4a373e6a4e7295a0803034e597c4f2a055a411/src/conf-window.cpp

Target linux-cachyos tree at the time these candidates were identified:

- linux-cachyos commit `5ca2493c51b1cadec102c9c549345b43f669960b` ("7.1: update tag version"):
  https://github.com/CachyOS/linux-cachyos/commit/5ca2493c51b1cadec102c9c549345b43f669960b
