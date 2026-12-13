"""Perfectly Even, Completely Gone — fridge light at 3 a.m."""
import os

ENTRY = (
    "You ate the cold lasagna at 3 a.m. whispering 'just evening it out,' "
    "blamed the dog at breakfast \u2014 I lit your work: perfectly even, completely gone."
)

def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
