"""Entry for the make.fun bounty 'Christmas Day Bitcoin Call' (v3).

The program writes a short Bitcoin outlook to entry.txt in the output
directory. The text is fixed, so every run produces byte-identical
output. Figures use the latest verified print on 8 December 2026:
spot $47,466 at 00:05:42Z (Binance via Finnhub), inside the 7 December
range of $45,868-$48,767 and 15.9% above the $40,953 weekend low.
Weekly US spot ETF outflows were $1.8bn with net assets of $56bn,
open interest fell 2.9% in BTC terms as price rose, and the FOMC
decision is due on 9 December 2026 with a 25bp hike 96-98% priced.
The scenario centre is $51.4k (0.40x56 + 0.40x50 + 0.20x45), so the
$51,000 call sits 7.4% above spot with 17 days to Christmas Day.
This v3 replaces the round-2 entry (rank 32 of 2,628, 66.97%) with
fresher figures and an explicit scenario-weighted derivation of the
$51,000 call. The call itself is unchanged from v2.
"""

import os

ENTRY_PARTS = [
    "BTC $47,466 00:05Z 8 Dec, +15.9% off Sat $40,953 low "
    "(7 Dec $45,868-$48,767), held on short covering, not "
    "leverage: open interest fell 2.9% in BTC terms as price "
    "rose. ",
    "Capitulation: ETFs lost $1.8bn last week, 2nd-worst ever; "
    "assets $56bn, lowest since Oct 2024; Fear & Greed 6. ",
    "Washout caps forced selling; exchange balances cap "
    "rallies. ",
    "9 Dec FOMC: 25bp hike 96-98% priced, so 2027 dots "
    "decide. ",
    "Sep 2027 dot 4.1%; markets price ~2 more 2027 hikes, yet "
    "Nov payrolls -6k vs +90k expected. ",
    "Scenarios: pause dots 40% $55-57k; as-priced grind 40% "
    "$48-52k; hawkish dots 20% $44-46k. ",
    "Centre $51.4k; $51k +7.4% in 17 days. ",
    "Wrong if two $500m+ outflow days follow 9 Dec or a close "
    "under $44k; too low on two $300m+ inflow days. ",
    "Christmas Day 2026 call: $51,000, range $45,000-$57,000, "
    "55% confidence.",
]

ENTRY = "".join(ENTRY_PARTS)

MAX_CHARACTERS = 800

REQUIRED_FRAGMENTS = [
    "BTC $47,466 00:05Z 8 Dec",
    "Centre $51.4k",
    "Christmas Day 2026 call: $51,000",
    "range $45,000-$57,000",
    "55% confidence.",
]


def validate(text):
    """Check the entry against the gate before writing it out.

    The gate wants UTF-8 text of 1 to 800 characters that is not only
    whitespace. The judge brief also wants the text to end with the
    Christmas Day call, so the fresh spot print, the scenario centre,
    the closing call, its range and the stated confidence are checked
    here too, as is the absence of newlines.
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
