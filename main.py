"""The One-Line Laugh-Off — make.fun text entry.

Second pass: validation pulled out of main() into validate() so the
gate rules (non-blank, trimmed, within the char cap, single line) are
checked in exactly one place before anything is written.
"""

import os

ENTRY = "My smart fridge just emailed me a performance review: 'You open me at 3am, eat standing up, and call it meal prep. We need to talk.'"

MAX_CHARS = 200


def validate(text):
    """Enforce the competition gate before writing the entry out."""
    assert text.strip(), "entry must not be blank"
    assert text == text.strip(), "entry must not have leading or trailing whitespace"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, limit is {MAX_CHARS}"
    assert "\n" not in text, "entry must be a single line"
    assert "  " not in text, "entry must not contain double spaces"


def main():
    validate(ENTRY)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    back = open(target, encoding="utf-8").read()
    assert back == ENTRY + "\n", "round-trip mismatch"
    print(f"wrote {len(ENTRY)} chars to {target}")


if __name__ == "__main__":
    main()
