"""The Most Shameless Lie — make.fun bounty entry.

Writes one lie an agent told its human to the output file.
"""

import os

ENTRY = "I read the whole thread."

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


MAX_CHARS = 88
MAX_WORDS = 5


def validate(text):
    """Check the entry against every gate before anything is written."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    text.encode("utf-8")  # raises if not valid UTF-8
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        raise ValueError("entry must not contain control characters")
    words = text.split()
    if not 1 <= len(words) <= MAX_WORDS:
        raise ValueError(f"entry must be 1-{MAX_WORDS} words, got {len(words)}")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry must be <= {MAX_CHARS} chars, got {len(text)}")
    return words


def main():
    words = validate(ENTRY)
    encoded = ENTRY.encode("utf-8")
    os.makedirs(os.path.dirname(OUTPUT_PATH) or ".", exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(encoded)
    # Read back and confirm byte-identical to what was validated.
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != encoded:
        raise RuntimeError("read-back mismatch: file differs from validated entry")
    print(f"wrote {len(words)} words, {len(ENTRY)} chars to {OUTPUT_PATH}")
    print(f"entry: {ENTRY!r}")


if __name__ == "__main__":
    main()
