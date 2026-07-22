#!/bin/sh
set -eu

fail() {
    printf '%s\n' "FAIL: $1"
    exit 1
}

pass() {
    printf '%s\n' "PASS: $1"
}

card=
for codec in /proc/asound/card*/codec*; do
    [ -r "$codec" ] || continue
    if grep -q 'Vendor Id: 0x10ec1220' "$codec" && grep -q 'Subsystem Id: 0x1458a0d5' "$codec"; then
        card=${codec#/proc/asound/card}
        card=${card%%/*}
        break
    fi
done

[ -n "$card" ] || fail "could not find ALC1220 codec 0x10ec1220:0x1458a0d5"
pass "found target codec on card $card"

aplay_output=$(aplay -l 2>/dev/null || true)

printf '%s\n' "$aplay_output" | grep -E "card $card: .*device 0: .*Analog" >/dev/null || fail "card $card is missing device 0: Analog"
pass "device 0 Analog present"

printf '%s\n' "$aplay_output" | grep -E "card $card: .*device 1: .*Digital" >/dev/null || fail "card $card is missing device 1: Digital"
pass "device 1 Digital present"

printf '%s\n' "$aplay_output" | grep -E "card $card: .*device 2: .*Alt Analog" >/dev/null || fail "card $card is missing device 2: Alt Analog"
pass "device 2 Alt Analog present"

[ -r "/proc/asound/card$card/pcm2p/info" ] || fail "card $card has no pcm2p/info"
pass "pcm2p/info exists"

amixer -c "$card" cget name='Independent HP' >/dev/null 2>&1 || fail "Independent HP control is absent on card $card"
pass "Independent HP control is readable"

pass "runtime contracts satisfied"
