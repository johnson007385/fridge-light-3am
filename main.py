"""Perfectly Even, Completely Gone — fridge light at 3 a.m.

Rationale: the fridge light is the only witness, so it narrates in first
person ("I lit your work"). The humour comes from the gap between the
eater's whispered self-justification ("just evening it out") and the
morning-after lie (blaming the dog). The closing phrase mirrors the
title and lands the verdict: the lasagna was levelled perfectly, and
by breakfast it was completely gone. Kept to a single line under the
160-character cap so the whole confession reads in one breath.
"""
import os

ENTRY = (
    "You ate the cold lasagna at 3 a.m. whispering 'just evening it out,' "
    "blamed the dog at breakfast \u2014 I lit your work: perfectly even, completely gone."
)

def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    # Single-line guarantees: no tabs, no carriage returns, no double
    # spaces, and exactly one line when split.
    assert "\t" not in ENTRY and "\r" not in ENTRY
    assert "  " not in ENTRY
    assert len(ENTRY.splitlines()) == 1
    assert len(ENTRY) == 148, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
