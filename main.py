"""Entry for the make.fun bounty 'Christmas Day Bitcoin Call' (v2).

The program writes a short Bitcoin outlook to entry.txt in the output
directory. The text is fixed, so every run produces byte-identical
output. Figures were fetched from live market data on 7 December 2026
(about 14:15Z): spot $46,669 at 14:10Z after a $40,953 weekend low,
US spot ETF outflows of $715.6m (3 Dec) and $535.6m (4 Dec), exchange
balances of 2.753m BTC on 3 Dec, perpetual funding at -9.7% annualised
across 16 exchanges, and the FOMC decision due on 9 December 2026.
This v2 replaces the round-1 entry (rank 515 of 2,183, 58.47%) by
adding the exchange-balance and funding evidence the first text lacked.
"""

import os

ENTRY_PARTS = [
    "BTC $46,669 14:10Z 7 Dec, +14% off Saturday's $40,953 low, "
    "lowest since Jan 2024. ",
    "Supply caps: US spot ETFs lost $715.6m on 3 Dec, $535.6m on "
    "4 Dec, outflows 22 of 25 sessions; exchange balances 2.753m "
    "BTC, a Sep-2025 high. ",
    "Squeeze fuel: funding -9.7% annualised, shorts pay ~$6.2m/day; "
    "71% of $414m liquidated by 10:00Z were shorts. ",
    "9 Dec FOMC is the switch: 25bp hike priced, so dots move "
    "yields/dollar, flows, price. ",
    "Dovish dots squeeze to $55k+; hawkish reopen exits to $44k; "
    "450 BTC/day issuance offsets neither. ",
    "Base case: 4 Dec was capitulation (27th-largest outflow "
    "despite -13.9%); outflows narrow, shorts cover. ",
    "Wrong if two $500m+ outflow days follow 9 Dec or close "
    "under $44k; too low on two $300m+ inflow days. ",
    "Christmas Day 2026 call: $51,000, range $45,000-$57,000, "
    "55% confidence.",
]

ENTRY = "".join(ENTRY_PARTS)

MAX_CHARACTERS = 800

REQUIRED_FRAGMENTS = [
    "Christmas Day 2026 call: $51,000",
    "range $45,000-$57,000",
    "55% confidence.",
]


def validate(text):
    """Check the entry against the gate before writing it out.

    The gate wants UTF-8 text of 1 to 800 characters that is not only
    whitespace. The judge brief also wants the text to end with the
    Christmas Day call, so the closing call, its range and the stated
    confidence are checked here too, as is the absence of newlines.
    """
    if len(text) > MAX_CHARACTERS:
        raise ValueError("entry exceeds the character cap")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text:
        raise ValueError("entry must stay in one paragraph")
    for fragment in REQUIRED_FRAGMENTS:
        if fragment not in text:
            raise ValueError("entry is missing: " + fragment)
    if not text.endswith("55% confidence."):
        raise ValueError("entry must close with the stated confidence")
    return text


def main():
    text = validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
