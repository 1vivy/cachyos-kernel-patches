# ALC1220 independent front and rear playback

## Scope

This patch targets only:

- Board vendor: `Gigabyte Technology Co., Ltd.`
- Board name: `X870E AORUS MASTER X3D ICE`
- Codec: Realtek ALC1220 (`10ec:1220`)
- PCI subsystem: `1458:a0d5`
- Target source: CachyOS `7.1.4-2`
- Source archive SHA-256:
  `64e62a8f45ad45b29f4c10c72f1fd9f38a28870f7b4002557691b5502386b77b`

The board reuses an ID assigned to the existing Gigabyte X570/X570S fixup.
That fixup forces front pin `0x14` and rear pin `0x1b` through mixer `0x0c`
and DAC `0x02`, so ALSA exposes one analog playback PCM.

[`0001-alsa-hda-realtek-add-x870e-independent-outputs.patch`](0001-alsa-hda-realtek-add-x870e-independent-outputs.patch)
keeps the old behavior for every other board. On the exact X870E DMI match it
uses rear mixer `0x0d`/DAC `0x03`, keeps the front on `0x0c`/DAC `0x02`, and
enables the generic independent-headphone path.

## Verification status

- Source regression: passed against the CachyOS `7.1.4-2` archive identified
  above.
- Patch application: clean reverse/apply replay against that archive.
- Patched object compilation: passed with Clang `22.1.8` and LLD.
- Realtek module object link: passed for `snd-hda-codec-alc882.o`.
- Final `.ko` modpost: not claimed; a partial source build has no full-kernel
  `Module.symvers` and reports unresolved base-kernel symbols.
- Runtime after reboot: not performed.

The successful object build verifies the changed C code through kbuild. It is
not a full kernel/package build and does not prove physical routing. Runtime
success requires booting the patched kernel and observing both the control and
third PCM. This repository does not install or add the build to a boot path.

## Kernel Manager

Add this repository's raw patch URL as one remote patch entry. Kernel Manager
accepts individual URLs ending in `.patch`; no series file is required.

```text
https://raw.githubusercontent.com/1vivy/cachyos-kernel-patches/main/patches/audio/0001-alsa-hda-realtek-add-x870e-independent-outputs.patch
```

## Expected ALSA devices after reboot

- `ALC1220 Analog`, device 0: rear line-out
- `ALC1220 Digital`, device 1: S/PDIF
- `ALC1220 Alt Analog`, device 2: front headphones
- Mixer control: `Independent HP`

Run the read-only checks:

```sh
python tests/verify_alc1220_x870e_independent.py /path/to/kernel/source
sh tests/verify_alc1220_x870e_runtime.sh
```

## PipeWire and pavucontrol Pro Audio

The Pro Audio profile is the correct userspace routing layer after the kernel
exposes device 2. It cannot create that PCM on an unpatched kernel.

After booting the patched kernel:

1. Stop active playback and select `Off` for the card in pavucontrol's
   Configuration tab so PipeWire releases the PCM devices.
2. Discover the ALSA card number from `aplay -l` and enable the control:

   ```sh
   amixer -c CARD cset name='Independent HP' on
   ```

3. Select `Pro Audio` again in pavucontrol.
4. Route applications in the Playback tab to `ALC1220 Analog` for rear
   line-out or `ALC1220 Alt Analog` for front headphones.

Do not assume the card number remains 2. The generic control defaults off, and
the Alt Analog PCM cannot be opened until it is enabled.

## Rollback

Remove the patch from the Kernel Manager patch list and rebuild the stock
kernel. The nonmatching X570/X570S path is unchanged by the patch.
