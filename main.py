#!/usr/bin/env python3
"""One-Line Memecoin Pitch — entry writer.

Writes the chosen one-line pitch for the invented memecoin $TYPING to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt), then verifies
the written bytes match exactly.

The entry is a fixed constant: 92 characters, one line. The gate requires
UTF-8 text of 1-160 characters, not only whitespace, so this program
validates length, single-line shape and whitespace content before
writing anything.
"""

import os
import sys

ENTRY = (
    "$TYPING — the only asset that moons every time someone types "
    "for ten minutes and sends 'ok'."
)


def validate(text: str) -> None:
    """Enforce the competition gate: 1-160 chars, single line, not blank.

    Design note: the entry is deliberately a fixed constant, not generated
    or read from anywhere else — the rules require everything the entry
    runs to live in this repository, and a fixed string keeps the output
    byte-identical on every run. The trailing-whitespace check below
    guards the punchline: the judge reads the entry exactly as written,
    so a stray space or newline at the end would be part of the text
    and could dull the final word ("'ok'.").
    """
    if not (1 <= len(text) <= 160):
        raise ValueError(f"entry length {len(text)} outside 1-160 chars")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip() or text.strip() == "":
        raise ValueError("entry must not be only whitespace or padded")
    if text != text.rstrip():
        raise ValueError("entry must not end with trailing whitespace")
    # The judge's first criterion is that the name and the pitch need
    # each other: the coin name must be inside the pitched sentence, and
    # the sentence must read as a pitch (a claim about the coin), not as
    # a bare name or a joke that would work for any coin. Guard both.
    if "$TYPING" not in text:
        raise ValueError("entry must pitch the coin by name")
    if "only asset" not in text:
        raise ValueError("entry must read as a pitch with a claim")
    # The gate reads bytes as UTF-8: prove the text round-trips cleanly
    # before anything is written, so a stray non-UTF-8 byte can never
    # reach /output/entry.txt.
    text.encode("utf-8").decode("utf-8")


def main() -> int:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        raise RuntimeError("written bytes differ from entry")
    print(f"wrote {len(data)} bytes to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
