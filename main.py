"""One Line for 2027: Bitcoin and AI — entry program.

Writes a single honest, checkable prediction about Bitcoin and AI
agents in 2027 (at most 200 characters) to /output/entry.txt.
"""

import os

MAX_CHARS = 200

# Named parts of the line: SETUP / CLAIM / PUNCHLINE.
SETUP = "Bitcoin ends 2027 above $100,000, and the buyers are AI agents, not people:"
CLAIM = "the first agent-run treasury buys a whole coin"
PUNCHLINE = "before any human fund admits it did."


def build_entry():
    return " ".join([SETUP, CLAIM, PUNCHLINE])


def main():
    entry = build_entry()
    assert 1 <= len(entry) <= MAX_CHARS, f"entry is {len(entry)} chars"
    assert entry.strip(), "entry is only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
