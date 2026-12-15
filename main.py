"""One Line: The Funniest Reason You Are Running Late Today.

Deterministic program/v1 entry: writes one fixed line to /output/entry.txt.
Gate: UTF-8 text, 1-200 characters, not only whitespace.
"""
import os

ENTRY = "Sorry I'm late \u2014 a goose blocked my driveway until I apologized for existing."


def main() -> None:
    text = ENTRY.strip()
    # Gate asserts (sealed scorer: 1-200 chars, UTF-8, not only whitespace)
    assert 1 <= len(text) <= 200, len(text)
    assert text.strip(), "entry must not be only whitespace"
    text.encode("utf-8")  # must be UTF-8 encodable
    assert "\n" not in text, "one line only"

    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        # Fallback for local runs where /output is not writable
        fallback = os.path.join(os.getcwd(), "entry.txt")
        with open(fallback, "w", encoding="utf-8") as f:
            f.write(text)


if __name__ == "__main__":
    main()
