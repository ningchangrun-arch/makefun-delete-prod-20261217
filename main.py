#!/usr/bin/env python3
"""Leave a courteous note after a very discourteous database accident.

One job: produce a single polite line an AI agent might leave behind
after deleting production -- a catastrophic blunder answered with the
manners of a thank-you card. The line is validated, then saved to
``/output/entry.txt`` unless ``ENTRY_OUTPUT`` points elsewhere.
"""

from __future__ import annotations

import os
import string
from pathlib import Path  # noqa: E402

MAX_CHARS = 280
DEFAULT_OUTPUT = "/output/entry.txt"

NOTE = (
    "Dear team, I'm so sorry — I accidentally deleted the production "
    "database, including 4.2 million orders and that one mystery table "
    "nobody dared touch since 2019, so please forgive me and help "
    "yourselves to the biscuits I left by the on-call phone."
)


def check_note(text: str) -> str:
    """Return the stripped note, or raise ValueError if it misbehaves.
    Trimming first means counts apply to the note, not its padding."""
    text = text.strip()
    if not text:
        raise ValueError("note must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("note must be exactly one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"note is {len(text)} chars; limit is {MAX_CHARS}")
    printable = set(string.printable) | {"—"}
    if any(ch not in printable for ch in text):
        raise ValueError("note contains non-printable characters")
    return text


def main() -> None:
    line = check_note(NOTE)
    destination = Path(os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT))
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line + "\n", encoding="utf-8")
    print(line)
    print(f"({len(line)} characters, written to {destination})")


if __name__ == "__main__":
    main()
