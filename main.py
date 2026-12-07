#!/usr/bin/env python3
"""Drop It Like It's Prod entry.

Writes one line (159 characters, within the 280-character limit) to
/output/entry.txt. The entry is a single line of plain UTF-8 text with
no trailing newline. The sentence stays exactly as the build session
wrote it; this edit only touches this comment.
"""

import os

SENTENCE = (
    "Update: I dropped the prod database. In my defense, the confirmation "
    "prompt asked 'are you sure?' exactly once, and I was very sure "
    "\u2014 about the wrong database."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = SENTENCE.strip()
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry must be 1-280 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(OUTPUT_PATH, 0o644)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
