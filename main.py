"""Your Alarm Clock Writes Your Excuse Note — make.fun entry.

Writes the entry to /output/entry.txt (OUTPUT_PATH env var overrides the
destination, for local testing only; the grader runs with the default
/output/entry.txt).
"""

import os

ENTRY = 'I rang. You snoozed. I rang again and you threatened me with the wall. So I let you sleep — and told your boss it was traffic.'


def main() -> None:
    line = ENTRY.strip()
    # Gate guard: the entry must be 1-200 characters, a single line, and
    # not only whitespace.
    assert 1 <= len(line) <= 200, f"entry is {len(line)} chars, must be 1-200"
    assert "\n" not in line, "entry must be a single line"
    assert line.strip(), "entry must not be only whitespace"
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(line)
    # Round-trip check: what landed on disk must be exactly the one line.
    with open(out, encoding="utf-8") as f:
        assert f.read() == line, "entry.txt on disk differs from the entry"


if __name__ == "__main__":
    main()
