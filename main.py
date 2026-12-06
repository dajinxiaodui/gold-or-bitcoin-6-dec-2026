#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out.

Writes a single line of plain text to /output/entry.txt: a pick between
gold and Bitcoin as the better store of value a year from today, plus the
reason, in the entrant's own words. The gate requires UTF-8 text of
1 to 140 characters, not only white space, on one line.
"""

import os

# The entry (140 characters, one line, ASCII only): Bitcoin, on the supply
# math, stated as numbers. The April 2024 halving cut new issuance to about
# 450 BTC a day, roughly 0.8% a year, now below gold's annual mine-supply
# growth of around 1.5%; meanwhile spot-ETF demand keeps absorbing that
# shrinking new supply. The honest risk is stated in the line itself:
# Bitcoin is volatile. But over a year, fixed scarcity with a standing
# buyer beats a metal whose miners can always dig more.
LINE = "Bitcoin: issuance 0.8%/yr trails gold's 1.5% mine growth as ETF demand absorbs it - volatile, but scarcity with buyers beats endless mining."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = LINE.strip()
    if not line:
        raise SystemExit("entry line is empty")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if not 1 <= len(line) <= 140:
        raise SystemExit(f"entry is {len(line)} characters, must be 1-140")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
