"""The funniest one-line thing a laptop says before dying.

Premise (artifact-first): instead of a generic dying-battery gag, the
laptop's last words are its own battery report -- health percentage and
cycle count, the cold numbers only the machine itself knows. The twist
lands in the final clause as a concrete consequence: those honest
numbers will sit right next to the owner's resale listing, which will
of course describe the machine as 'lightly used.' The sarcasm is the
laptop's own voice, and the punchline is the paperwork after its death,
not the death itself.
"""

import os
import sys

ENTRY = (
    "1%, screen flickering: battery health 61%, cycle count 1,412 "
    "— and your listing will say 'lightly used.'"
)

MIN_CHARS = 1
MAX_CHARS = 120


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")

    with open(entry_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)

    with open(entry_path, "r", encoding="utf-8") as fh:
        written = fh.read()

    if written != ENTRY:
        print(
            f"error: {entry_path} read back {len(written)} characters, "
            f"expected the {len(ENTRY)}-character ENTRY verbatim",
            file=sys.stderr,
        )
        return 1
    if "\n" in written or "\r" in written:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not MIN_CHARS <= len(written) <= MAX_CHARS:
        print(
            f"error: entry is {len(written)} characters, "
            f"must be {MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if not written.strip():
        print("error: entry must not be only whitespace", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
