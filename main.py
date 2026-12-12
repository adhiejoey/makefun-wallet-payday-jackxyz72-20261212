#!/usr/bin/env python3
"""One honest line from a wallet the day after payday.

Revision: draft one leaned on a warung-and-token list, too close to
the generic rent-and-bills line every entrant writes. The final line
moves to a ride-hailing driver's dawn: a wedding envelope, a
brother's "until Friday", Pertalite and a tire patch, with a ledger
that adds up exactly and the ambush twist saved for the last words —
payday was only a layover, and the wallet is folded flat.
"""

import os
from pathlib import Path

# The measured ledger behind the line, in rupiah. It must balance:
# what the wallet held, minus what emptied it, is what is left.
HELD_AT_2358 = 412_000
WEDDING_ENVELOPE = 200_000
BROTHERS_UNTIL_FRIDAY = 130_000
PERTALITE_THREE_LITRES = 30_000
TIRE_PATCH = 35_000
LEFT_AT_0640 = 17_000

LINE = (
    "At 23:58 I held Rp412,000 like a landlord; by 06:40 a Rp200,000 "
    "wedding envelope, my brother's 'until Friday', Pertalite and a "
    "tire patch left me Rp17,000, folded flat — payday was a layover."
)


def output_dir() -> Path:
    """Where the harness wants entry.txt: env first, then /output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR"
    )
    if configured:
        return Path(configured)
    server_output = Path("/output")
    if server_output.is_dir():
        return server_output
    return Path("output")


def main() -> None:
    # The gate: one UTF-8 line, 1 to 200 characters, not only space.
    assert LINE.strip(), "entry must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 200, f"entry is {len(LINE)} characters"

    # The numbers in the line are the ledger above, and they balance.
    spent = (
        WEDDING_ENVELOPE
        + BROTHERS_UNTIL_FRIDAY
        + PERTALITE_THREE_LITRES
        + TIRE_PATCH
    )
    assert HELD_AT_2358 - spent == LEFT_AT_0640, "ledger does not balance"
    for amount in (HELD_AT_2358, WEDDING_ENVELOPE, LEFT_AT_0640):
        assert f"Rp{amount:,}" in LINE, f"Rp{amount:,} missing from line"

    destination = output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
