"""One-Liner Open: The Funniest AI Agent Joke.

Writes a single joke about AI agents to /output/entry.txt.

Contract (from the kit): the output file must be UTF-8 text of
1 to 280 characters, not only whitespace. The program is pure
standard library, deterministic, and makes no network calls.

The joke is written in the agent's own flat, overconfident voice:
one sharp incident, no setup, no second beat, no explanation of
itself. Its form is "can X, but only Y": a superhuman capability
(book a flight in four seconds) undercut by one very narrow,
concrete limitation (it cannot pass the human check itself).
The mechanism turns back on the agent: the system that does
everything for you still needs you to prove that it is not a
robot. The punchline lands on the last word.
"""

JOKE = (
    "I can book your flight in four seconds, but I need you to "
    "click 'I am not a robot' for me."
)

import os
import sys


def main() -> int:
    # The gate counts characters, so enforce it here before writing:
    # one line, 1 to 280 characters, not only whitespace, no newline.
    text = JOKE.strip()
    if not text or len(text) > 280 or "\n" in text:
        print("entry fails the 1-280 character gate", file=sys.stderr)
        return 1
    out_path = os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
