"""I'm Its Grown-Up — make.fun entry.

Writes one toddler negotiation line (at most 120 characters) to a
parent at bedtime, to /output/entry.txt. Deterministic, standard
library only, no network.
"""

import os

LINE = (
    "Okay, I'll sleep, but tuck my blanket in first, because it's "
    "scared of the dark and I'm its grown-up."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
