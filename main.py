#!/usr/bin/env python3
"""Write one original line about opening the fridge at midnight.

The entry is deliberately deterministic: every run produces exactly the
same single sentence, so the judged text never depends on timing,
randomness, arguments, or environment.
"""

from pathlib import Path

LINE = (
    "I opened the fridge at midnight only to prove I wasn't hungry, "
    "then ate the leftovers standing in its light, because a seated "
    "snack would have looked like intent."
)


def main() -> None:
    # Guard the competition gate locally: one sentence, 1-280 characters.
    assert 1 <= len(LINE) <= 280
    assert LINE.endswith(".") and LINE.count(".") == 1

    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
