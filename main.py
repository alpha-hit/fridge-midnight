#!/usr/bin/env python3
"""One Line: The Fridge at Midnight -- make.fun entry.

Writes one sentence (at most 280 characters) to entry.txt inside the
output directory named by MAKEFUN_OUTPUT_DIR (default /output), which
is exactly where the program/v1 grader looks for it.

Candidate lines drafted fresh for this entry, and why two were cut:

1. "At midnight I opened the fridge for water, met the leftover
   biryani I had sworn was tomorrow's lunch, and by 12:04 tomorrow
   had been cancelled."
   Cut: concrete and timed, but the setup is long and the punchline
   is abstract next to a physical image.

2. "Opening the fridge at midnight, I found one egg, half a lemon
   and my dignity, all expiring on different dates."
   Cut: tidy list joke, but it is a static inventory; nothing
   happens in the scene, and the dignity gag is well worn.

3. "I opened the fridge at midnight just to check, then ate cold
   noodles standing in its light like a moth that had finally
   learned to use chopsticks."
   Chosen: the denial ("just to check") is the exact midnight
   behaviour, cold noodles are a specific detail, standing in the
   fridge light is the scene itself, and the moth-with-chopsticks
   twist lands in the final words.
"""

import os

ENTRY = (
    "I opened the fridge at midnight just to check, then ate cold "
    "noodles standing in its light like a moth that had finally "
    "learned to use chopsticks."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    # Gate: UTF-8 text of 1 to 280 characters, one sentence.
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1, ENTRY
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"wrote {path} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
