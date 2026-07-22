#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.13"
# dependencies = []
# ///

# --- How to run ---
# 1. Install uv (if not installed):
#      curl -LsSf https://astral.sh/uv/install.sh | sh
# 2. Run directly (no venv, no pip install needed):
#      uv run tests/verify_alc1220_x870e_independent.py /path/to/source
# 3. Or make executable and run:
#      chmod +x tests/verify_alc1220_x870e_independent.py && ./tests/verify_alc1220_x870e_independent.py /path/to/source
# ------------------

from __future__ import annotations

import re
import sys
from pathlib import Path


REQUIRED_FILES: tuple[str, ...] = (
    "sound/hda/codecs/realtek/alc882.c",
    "sound/hda/codecs/generic.c",
    "sound/hda/codecs/generic.h",
)


def fail(message: str) -> None:
    print(f"FAIL: missing contract: {message}")
    raise SystemExit(1)


def pass_msg(message: str) -> None:
    print(f"PASS: {message}")


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def compact(text: str) -> str:
    return re.sub(r"\s+", " ", text)


def require(condition: bool, message: str) -> None:
    if not condition:
        fail(message)
    pass_msg(message)


def check_contains(text: str, needle: str, label: str) -> None:
    require(needle in text, label)


def main(argv: list[str]) -> int:
    if len(argv) != 2 or argv[1] in {"-h", "--help"}:
        print("Usage: uv run tests/verify_alc1220_x870e_independent.py /path/to/source")
        return 2

    root = Path(argv[1]).resolve()
    if not root.exists():
        fail(f"source root not found: {root}")

    sources: dict[str, str] = {}
    for rel in REQUIRED_FILES:
        path = root / rel
        if not path.is_file():
            fail(f"missing required file: {rel}")
        sources[rel] = read_text(path)

    alc882 = compact(sources["sound/hda/codecs/realtek/alc882.c"])
    generic_c = compact(sources["sound/hda/codecs/generic.c"])
    generic_h = compact(sources["sound/hda/codecs/generic.h"])

    require(
        re.search(
            r'dmi_match\(DMI_BOARD_VENDOR, "Gigabyte Technology Co\., Ltd\."\)'
            r'.*?dmi_match\(DMI_BOARD_NAME, "X870E AORUS MASTER X3D ICE"\)',
            alc882,
        )
        is not None,
        "alc882.c: exact X870E AORUS MASTER X3D ICE DMI helper is present",
    )
    require(
        re.search(
            r"SND_PCI_QUIRK\(0x1458, 0xa0d5, .*?ALC1220_FIXUP_GB_X570\)",
            alc882,
        )
        is not None,
        "alc882.c: Gigabyte X570S Aorus Master stays mapped to ALC1220_FIXUP_GB_X570",
    )
    require(
        re.search(r"static const hda_nid_t preferred_pairs\[\] = \{ 0x14, 0x02, 0x1b, 0x03, 0 \};", alc882) is not None,
        "alc882.c: preferred_dacs sequence is {0x14,0x02,0x1b,0x03,0}",
    )
    require(
        re.search(r"preferred_pairs\[\] = \{[^}]*0x0[cd]", alc882) is None,
        "alc882.c: preferred_dacs contains converter NIDs, not mixer NIDs",
    )
    require(
        re.search(r"if \(action == HDA_FIXUP_ACT_PRE_PROBE\) \{ .*?snd_hda_override_conn_list\(codec, 0x14, ARRAY_SIZE\(conn1\), conn1\);", alc882)
        is not None,
        "alc882.c: PRE_PROBE always overrides 0x14 to 0x0c",
    )
    require(
        re.search(r"spec->gen\.preferred_dacs = preferred_pairs; .*?spec->gen\.indep_hp = 1;", alc882) is not None,
        "alc882.c: exact-board branch sets preferred_dacs and indep_hp",
    )
    require(
        re.search(r"snd_hda_override_conn_list\(codec, 0x1b, ARRAY_SIZE\(conn1\), conn1\);", alc882) is not None,
        "alc882.c: fallback still overrides 0x1b to 0x0c",
    )
    require(
        re.search(r"case HDA_FIXUP_ACT_INIT: .*?alc_process_coef_fw\(codec, gb_x570_coefs\);", alc882) is not None,
        "alc882.c: INIT still calls alc_process_coef_fw(codec, gb_x570_coefs)",
    )

    check_contains(
        generic_c,
        "create_indep_hp_ctls",
        "generic.c: create_indep_hp_ctls exists",
    )
    check_contains(
        generic_c,
        "spec->alt_dac_nid = dac;",
        "generic.c: create_indep_hp_ctls assigns alt_dac_nid",
    )
    check_contains(
        generic_c,
        "spec->pcm_rec[2] = info;",
        "generic.c: snd_hda_gen_build_pcms creates pcm_rec[2]",
    )
    check_contains(
        generic_c,
        '" Alt Analog"',
        "generic.c: snd_hda_gen_build_pcms names the third PCM Alt Analog",
    )
    check_contains(
        generic_h,
        "pcm_rec[3]",
        "generic.h: pcm_rec array still has 3 slots",
    )

    pass_msg("all static contracts satisfied")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
