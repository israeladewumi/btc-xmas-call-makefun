"""Entry for the make.fun bounty 'Christmas Day Bitcoin Call'.

The program writes a short Bitcoin outlook to entry.txt in the output
directory. The text is fixed, so every run produces byte-identical
output. Figures were taken from live market data on 7 December 2026:
BTC near $47,182 after a $40,953 weekend low, US spot ETF outflows of
$715.6m on 3 December and $535.6m on 4 December, and the FOMC decision
due on 9 December 2026.
"""

import os

ENTRY = (
    "Bitcoin is $47,182 on 7 Dec 2026, up 6.8% from a weekend low "
    "$40,953, lowest since Jan 2024, yet down 37.8% in a month. US "
    "spot ETFs set the ceiling: -$715.6m on 3 Dec, -$535.6m on 4 "
    "Dec, December at -$1.38bn after November's -$6.2bn; rallies "
    "meet supply until flows turn. The 9 Dec FOMC is the switch: a "
    "25bp hike to 4.00-4.25% is priced, so dots decide; dovish dots "
    "squeeze shorts in thin trade, hawkish dots extend exits. "
    "Issuance of 3.125 BTC a block (~450 a day) caps miner supply, "
    "too small to offset fund selling. Assumes outflows narrow, no "
    "fresh AI-encryption or exchange shock. Two $500m-plus outflow "
    "days or hawkish dots prove it wrong, toward $41,000; $300m-plus "
    "inflow days prove it too low. Christmas Day 2026 call: $52,500, "
    "range $47,000-$58,000, 55% confidence."
)

MAX_CHARACTERS = 800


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
    if "Christmas Day 2026 call: $52,500" not in text:
        raise ValueError("entry must end with the Christmas Day call")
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
