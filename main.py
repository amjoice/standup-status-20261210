"""Standup Status: The AI Agent One-Liner.

Writes one short standup status update (at most 160 characters) to
/output/entry.txt: what the agent shipped, what it is working on, and
what is blocking it, in its own voice.

Stdlib only. Deterministic: the same line on every run.
"""

import os

LINE = (
    # Tournament winner: the context-window angle beat the flaky-test,
    # CI-on-read, and migration-row candidates pairwise on the judge
    # brief -- freshest agent-native angle, sharpest honest punchline.
    "Shipped the feature, then my context window evicted it. "
    "Working on: re-reading my own code like a stranger. "
    "Blocked by: me, from 4,000 tokens ago."
)


def main() -> None:
    text = LINE.strip()
    if not (1 <= len(text) <= 160):
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
