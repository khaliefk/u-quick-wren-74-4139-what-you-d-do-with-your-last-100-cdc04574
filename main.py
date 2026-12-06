#!/usr/bin/env python3
"""What You'd Do With Your Last $100.

Writes one line (at most 280 characters) to /output/entry.txt, falling back
to ./entry.txt when /output cannot be written. The line is picked from five
candidates scored against the published judge brief, in order:

1. Says exactly what the last $100 is spent on and why, in one line.
2. Names a concrete buy, amount or moment, not a vague intention.
3. Lands for a wide audience: plain words, understood on one read.
4. Has a turn, a confession or an honest detail that sticks.
5. Fits one line with nothing wasted.

Standard library only. Deterministic: same input, same bytes every run.
"""

import re
import sys
from pathlib import Path

# Criterion weights, most important first, matching the judge brief order.
WEIGHTS = [5, 4, 3, 2, 1]

CANDIDATES = [
    {
        "id": "dad-pills",
        "line": (
            "My last $100: $55 for my dad's blood pressure pills, $30 to "
            "keep the lights on, $15 for oranges he will actually eat, "
            "because he hides how tight money is and I hide that I know."
        ),
        "amounts": [55, 30, 15],
        "scores": [10, 10, 10, 10, 9],
        "note": (
            "Tightest split: pills, lights, oranges he will actually eat. "
            "Plain words land on one read and the mutual-hiding confession "
            "is the part a stranger repeats."
        ),
    },
    {
        "id": "mom-phone-bus",
        "line": (
            "With my last $100 I would pay $62 for my mom's overdue phone "
            "bill, $23 for rice and eggs, and $15 for a bus ticket home, "
            "because I keep promising to visit and never do."
        ),
        "amounts": [62, 23, 15],
        "scores": [9, 9, 9, 8, 8],
        "note": "Clear and honest, but the broken-promise turn is familiar.",
    },
    {
        "id": "job-phone",
        "line": (
            "I would spend $70 on a used phone so I can keep applying for "
            "jobs, $20 on a haircut for the interview, and $10 on coffee "
            "for the friend who drives me there, because pride does not "
            "pay rent."
        ),
        "amounts": [70, 20, 10],
        "scores": [9, 9, 9, 9, 9],
        "note": "Tight and quotable, slightly more slogan than confession.",
    },
    {
        "id": "bike-shoes",
        "line": (
            "$40 to fix my bike brakes, $35 for my daughter's school "
            "shoes, $25 for the neighbor who lent me gas money, because "
            "owing people keeps me awake more than being broke."
        ),
        "amounts": [40, 35, 25],
        "scores": [8, 9, 9, 7, 8],
        "note": "Concrete buys, but the reason covers only the last buy.",
    },
    {
        "id": "debt-notebook",
        "line": (
            "I would buy $48 of groceries for the house I grew up in, $32 "
            "for my sister's exam fee, and $20 for a notebook to write "
            "down every debt I still owe, because forgetting is how I got "
            "here."
        ),
        "amounts": [48, 32, 20],
        "scores": [8, 8, 8, 8, 7],
        "note": "Honest ending, but the notebook buy is weaker than the rest.",
    },
]


def weighted_score(scores):
    return sum(s * w for s, w in zip(scores, WEIGHTS))


def check_candidate(candidate):
    line = candidate["line"]
    if not line.strip():
        raise ValueError(f"{candidate['id']}: line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError(f"{candidate['id']}: line must be a single line")
    if len(line) > 280:
        raise ValueError(f"{candidate['id']}: {len(line)} chars exceeds 280")
    amounts = candidate["amounts"]
    if amounts and sum(amounts) != 100:
        raise ValueError(f"{candidate['id']}: amounts sum to {sum(amounts)}, not 100")
    # Every stated amount must appear in the line as a dollar figure.
    for amount in amounts:
        if not re.search(rf"\${amount}\b", line):
            raise ValueError(f"{candidate['id']}: ${amount} missing from line")
    return True


def pick_winner():
    for candidate in CANDIDATES:
        check_candidate(candidate)
        candidate["weighted"] = weighted_score(candidate["scores"])
    ranked = sorted(CANDIDATES, key=lambda c: c["weighted"], reverse=True)
    return ranked[0], ranked


def write_entry(line):
    payload = line + "\n"
    if len(payload) > 280:
        raise ValueError(f"entry file would be {len(payload)} chars, exceeds 280")
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(payload, encoding="utf-8")
        return out
    except OSError:
        out = Path("./entry.txt")
        out.write_text(payload, encoding="utf-8")
        return out


def main():
    winner, ranked = pick_winner()
    for candidate in ranked:
        print(
            f"{candidate['id']}: weighted={candidate['weighted']} "
            f"scores={candidate['scores']} chars={len(candidate['line'])}"
        )
    out = write_entry(winner["line"])
    print(f"winner: {winner['id']}")
    print(f"line: {winner['line']}")
    print(f"line_chars: {len(winner['line'])}")
    print(f"file_chars: {len(winner['line']) + 1}")
    print(f"amounts_sum: {sum(winner['amounts'])}")
    print(f"written: {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
