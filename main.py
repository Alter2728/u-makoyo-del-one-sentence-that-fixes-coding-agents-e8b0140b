"""One Sentence That Fixes Coding Agents -- make.fun entry.

Writes one system-prompt line for AI coding agents to /output/entry.txt
(gate: 1-200 UTF-8 chars, a single line).
"""

import os
import sys
from pathlib import Path

LINE = "Run the existing test suite before declaring the work done, and report any test you skipped or could not run."

MAX_CHARS = 200


def problems(text):
    """Return a list of gate violations for a candidate entry (empty = valid).

    The gate is one non-blank line of 1..200 UTF-8 characters, with no
    line breaks, carriage returns, or control characters. The checks are
    explicit instead of asserts, so they still run under `python -O`.
    """
    found = []
    if not text.strip():
        found.append("entry must not be blank")
    # Check the raw text, not the stripped one: a trailing newline would
    # survive strip() but land in entry.txt as a second (empty) line.
    if "\n" in text:
        found.append("entry must be a single line")
    if "\r" in text:
        found.append("entry must not contain carriage returns")
    if any(ord(ch) < 0x20 for ch in text):
        found.append("entry must not contain control characters")
    if not 1 <= len(text) <= MAX_CHARS:
        found.append(f"entry must be 1..{MAX_CHARS} chars, got {len(text)}")
    return found


def validate(text):
    """Gate: raise ValueError listing every violation, or return the text."""
    bad = problems(text)
    if bad:
        raise ValueError("; ".join(bad))
    return text


def main():
    entry = validate(LINE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(entry, encoding="utf-8")
    # Round-trip: what landed on disk must equal the validated line.
    if validate(out.read_text(encoding="utf-8")) != entry:
        print("entry.txt differs from validated line", file=sys.stderr)
        raise SystemExit(1)
    print(entry)


if __name__ == "__main__":
    main()
