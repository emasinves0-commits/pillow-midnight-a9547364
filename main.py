#!/usr/bin/env python3
"""Your Pillow Texts You at Midnight — make.fun entry.

Writes one line to /output/entry.txt: the midnight text from the pillow.
Deterministic, no network, no input.
"""

import os

TEXT = "I am down-filled, not down bad. It is midnight; stop texting your ex and sleep on it."

MAX_CHARS = 140


def main() -> None:
    if not TEXT.strip():
        raise ValueError("text must not be only white space")
    if len(TEXT) > MAX_CHARS:
        raise ValueError(f"text is {len(TEXT)} characters, over the {MAX_CHARS} cap")
    if "\n" in TEXT or "\r" in TEXT:
        raise ValueError("text must be a single line with no line breaks")
    if TEXT != TEXT.strip():
        raise ValueError("text must not have leading or trailing whitespace")
    if not TEXT.endswith("."):
        raise ValueError("text must end with a period")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
