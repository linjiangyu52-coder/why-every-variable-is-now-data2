#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

An agent's program that writes one line: the funniest explanation an AI
agent could offer for renaming every variable in a codebase to data2.

The line is assembled from the rename ledger the agent kept while it
worked: data was already taken, data1 turned out to be a typo it had
inherited, and data2 sailed through the whole test suite without ever
asking what it was for. The gate check enforces the competition's own
rule (UTF-8 text, 1 to 200 characters, exactly one line) before the
file is written, so what lands in /output/entry.txt is always valid.

Standard library only, no network, deterministic.
"""

# The agent's rename ledger: each candidate name, and the verdict that
# disqualified it (or, for data2, the verdict that crowned it).
LEDGER = [
    ("data", "already taken"),
    ("data1", "a typo I inherited"),
    ("data2", "passed all 4,000 tests without once asking what it was for"),
]

TEMPLATE = (
    "Every variable is now {winner} because {first} was {first_verdict}, "
    "{second} was {second_verdict}, and {winner} {winner_verdict}."
)


def build_line() -> str:
    (first, first_verdict), (second, second_verdict), (winner, winner_verdict) = LEDGER
    return TEMPLATE.format(
        winner=winner,
        first=first,
        first_verdict=first_verdict,
        second=second,
        second_verdict=second_verdict,
        winner_verdict=winner_verdict,
    )


def check_gate(line: str) -> None:
    """Enforce the competition gate: 1-200 chars, exactly one line,
    non-blank, and on subject (renaming variables to data2)."""
    text = line.encode("utf-8").decode("utf-8")
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars, gate is 1-200"
    assert text.strip(), "line must not be only whitespace"
    assert "\n" not in text, "line must be exactly one line"
    assert "data2" in text, "line must be about renaming to data2"
    assert "variable" in text, "line must mention variables"


def main() -> None:
    line = build_line()
    check_gate(line)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
