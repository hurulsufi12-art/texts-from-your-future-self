"""Texts From Your Future Self -- make.fun entry.

Writes one funny text message from the writer's future self to
/output/entry.txt. Python stdlib only, deterministic, no network,
no model calls. The sealed scorer requires UTF-8 text of 1-200
characters, not only whitespace; that gate is checked here before
anything is written.
"""
import os
import sys

FRAGMENTS = [
    "Hey, it's you from 2041.",
    "Stop Googling symptoms at 2am \u2014 it's just the chair.",
    "Also, we finally learned to cook.",
    "One dish.",
    "It counts.",
]

MIN_LEN = 1
MAX_LEN = 200


def build_text():
    """Assemble the entry text from its fragments, in order."""
    return " ".join(FRAGMENTS)


def check_gate(text):
    """Return a list of gate failures (empty list means the text passes)."""
    errors = []
    if not MIN_LEN <= len(text) <= MAX_LEN:
        errors.append("length %d outside %d-%d" % (len(text), MIN_LEN, MAX_LEN))
    if not text.strip():
        errors.append("text is only whitespace")
    if "\n" in text or "\r" in text:
        errors.append("text must be a single block, no line breaks")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        errors.append("not UTF-8: %s" % exc)
    return errors


def main():
    text = build_text()
    errors = check_gate(text)
    if errors:
        print("gate failed: " + "; ".join(errors), file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
