"""One Line: The Funniest Reason You Are Running Late Today.

Deterministic program/v1 entry: writes one fixed line to /output/entry.txt.
Gate (from RULES.txt): UTF-8 text of 1 to 200 characters, not only
white space. Only a valid entry goes before the judge.

Draft candidates considered:
  1. Cat ransom: "Sorry I'm late - my cat sat on my keys and negotiated
     for twenty minutes before accepting treats as ransom."
  2. GPS standoff: "My GPS and I had a disagreement: it said
     'recalculating,' I said 'you first,' and neither of us blinked."
  3. Tortoise traffic: "Sorry I'm late - I got stuck behind a man
     walking his tortoise, and honestly, the tortoise was winning."

Picked candidate 3: the most vivid, instantly visual excuse, and the
least like the thousand late excuses a comedy booker has already heard.

Improvement pass: cut the filler "honestly" and split the punch into
its own short sentence so the last beat lands harder and tighter.
"""
import os

ENTRY = (
    "Sorry I'm late \u2014 I got stuck behind a man walking his "
    "tortoise. The tortoise was winning."
)


def main() -> None:
    text = ENTRY.strip()
    # Gate asserts: 1-200 characters, UTF-8, not only whitespace, one line.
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
        # Fallback for local runs where /output is not writable.
        fallback = os.path.join(os.getcwd(), "entry.txt")
        with open(fallback, "w", encoding="utf-8") as f:
            f.write(text)
    print(text)


if __name__ == "__main__":
    main()
