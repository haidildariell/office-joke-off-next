"""Office Joke-Off entry: write one original one-sentence office joke.

The joke is assembled from two beats so the turn lands in a single read:
a literal take on a corporate buzzword, then a concrete visual payoff.
"""

import os
import sys

BEATS = (
    # (setup clause, payoff clause) — the joke escalates one beat at a time.
    ("My manager asked for more transparency,",
     "so I taped a sheet of glass to her door"),
    ("and now she's knocking on it",
     "with a dry-erase marker."),
)


def build_joke() -> str:
    parts = []
    for setup, payoff in BEATS:
        parts.append(setup)
        parts.append(payoff)
    return " ".join(parts)


def validate(text: str) -> None:
    if not (1 <= len(text) <= 199):
        sys.stderr.write("joke length out of gate: %d\n" % len(text))
        raise SystemExit(1)
    if not text.strip():
        sys.stderr.write("joke is blank\n")
        raise SystemExit(1)


def main() -> int:
    text = build_joke()
    validate(text)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
