"""One Line, One Excuse — make.fun entry.

Writes a single funny sentence excusing another delay at a game studio
to /output/entry.txt, after validating it is one line of 1-200 chars.
Deterministic: same output bytes on every run. Python stdlib only.
"""

import os

EXCUSE = (
    "We're delaying the game again because the final boss unionized, "
    "and after six years of crunch, the rest of the code is "
    "threatening to join him."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200


def validate(line):
    """Check the excuse is one non-blank line of 1-200 characters."""
    if not line or line.strip() == "":
        raise SystemExit("excuse is empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("excuse must be a single line")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise SystemExit(
            f"excuse must be {MIN_CHARS}-{MAX_CHARS} chars, "
            f"got {len(line)}"
        )
    return line


def main():
    line = validate(EXCUSE.strip())
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
