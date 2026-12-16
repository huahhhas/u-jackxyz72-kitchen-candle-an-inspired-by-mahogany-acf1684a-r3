#!/usr/bin/env python3
"""Kitchen Candle: an inspired-by Mahogany Teakwood recipe.

Writes the recipe (max 1000 characters) to /output/entry.txt.
Original blend from public notes only: rich mahogany, black
teakwood, dark oak, frosted lavender. Amounts add up:
184 g soy wax + 16 g fragrance oils (8% load) = 200 g.
"""
import os

ENTRY = """Mahogany Teakwood Kitchen Candle (200 g, inspired-by)
An original blend from public notes only: rich mahogany, black teakwood, dark oak, frosted lavender.
Need: 184 g soy wax + 16 g fragrance oils (8% load: 6 g mahogany, 5 g black teakwood, 3 g dark oak, 2 g frosted lavender) = 200 g; one ECO 8 cotton wick; 200 ml / 70 mm heatproof jar.
1. Stick wick to jar centre, hold upright with a peg across rim. Warm jar in hot tap water, dry it.
2. Melt wax in a jug in simmering water (never direct heat) to 75°C; take off heat.
3. At 65°C stir in all oils slowly for 2 minutes, so lavender stays bright over warm woods.
4. Pour at about 60°C in one slow stream, leaving 12 mm headspace. Tap out bubbles; cool undisturbed 24 hours.
5. Trim wick to 6 mm, cure 7-10 days, first-burn 2-3 hours to a full melt pool. Deep woods soften cooking smells; lavender keeps it fresh.
Safety: burn on heatproof surface away from drafts, curtains and children; never leave unattended; stop when 12 mm wax remains."""


def main() -> None:
    # Gate: /output/entry.txt must be 1..1000 characters of UTF-8.
    assert 1 <= len(ENTRY) + 1 <= 1000, len(ENTRY) + 1
    os.makedirs("/output", exist_ok=True)
    tmp = "/output/.entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.replace(tmp, "/output/entry.txt")


if __name__ == "__main__":
    main()
