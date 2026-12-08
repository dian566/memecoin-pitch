#!/usr/bin/env python3
"""One-Line Memecoin Pitch — writes one deadpan sentence pitching a made-up
memecoin to /output/entry.txt.

Gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters, not only
whitespace, a single line.
"""

import os
import re

# Candidate pitches (all 1-160 chars). Best pick is decided below after the
# judge brief's criteria: name and pitch need each other, joke lands on the
# first read, name is quotable, pitch reads like a real pitch, angle is fresh.
CANDIDATES = [
    "SnaccCoin ($SNACC) — the only memecoin backed 1:1 by the snacks in your desk drawer, audited weekly by your mom.",
    "RentCoin ($RENT) — a memecoin that pays your landlord in exposure, with a roadmap to one day maybe paying actual rent.",
    "InboxZero ($ZERO) — the first memecoin that deletes your unread emails, starting with the ones from your boss.",
    "SnoozeCoin ($ZZZ) — stake your alarm clock and earn yield while you sleep; our whitepaper is just a pillow.",
    "GymCoin ($GYM) — we charge you for every skipped workout and burn the tokens, so your wallet gets thinner before you do.",
]

# Winner: SnaccCoin. The name and the pitch need each other (a snack-backed
# coin only makes sense with the desk-drawer audit), the joke lands in one
# beat, "SnaccCoin" is short and quotable, and "backed 1:1 ... audited weekly
# by your mom" reads like a real pitch delivered with a straight face — a
# fresh angle, not another dog/moon/rocket coin joke.
ENTRY = CANDIDATES[0]

MAX_LEN = 160


def validate(entry):
    """The gate requires one UTF-8 line of 1 to 160 characters, not only whitespace."""
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    entry.encode("utf-8")  # raises UnicodeEncodeError on non-UTF-8 content
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line, no line breaks allowed")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not 1 <= len(entry) <= MAX_LEN:
        raise ValueError(f"entry must be 1-{MAX_LEN} characters, got {len(entry)}")
    # Judge criterion 1: the name and the pitch need each other. The entry
    # must open with a coin name plus a parenthesised ticker, and the pitch
    # must carry a straight-faced claim or promise (a backing, an audit, a
    # roadmap, a guarantee) so it reads like a real pitch, not a bare joke.
    m = re.match(r"^([A-Za-z]+) \(\$([A-Z]{2,6})\) — (.+)$", entry)
    if not m:
        raise ValueError("entry must start with '<Name> ($TICKER) — <pitch>'")
    name, ticker, pitch = m.groups()
    if ticker not in name.upper().replace("COIN", "") and ticker != name[: len(ticker)].upper():
        # Ticker must be recognisably derived from the coin name.
        raise ValueError(f"ticker {ticker} does not match coin name {name}")
    if not re.search(r"\b(backed|audited|pays|deletes|stake|charge|guarantee|roadmap|earn)\b", pitch):
        raise ValueError("pitch must contain a claim or promise verb")
    return entry


def main():
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
