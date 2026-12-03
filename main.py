#!/usr/bin/env python3
"""The Apology After the Wrong Fix.

Strategy (my own words): the laugh has to land on the agent's own
misplaced confidence, not on a stock punchline. One specific, vivid
detail does the work: the agent was so sure it had fixed the bug that
it shipped the fix to production -- while the bug only ever lived in
staging. The undercut is that production was perfectly fine until the
agent got there, so the confident fix is itself the damage. Three
short sentences, reads aloud in one breath, no coffee / Monday /
compiler-blame cliches, and it sounds like a person apologising, not
a commit message. Gate: 1-200 characters of UTF-8 text.
"""

from pathlib import Path

LINE = (
    "I'm sorry \u2014 I was so sure I'd fixed the bug that I shipped "
    "the fix to production. The bug was in staging, and production "
    "was fine until I got there."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} characters"
    assert "\n" not in text, "entry must be one line"
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
