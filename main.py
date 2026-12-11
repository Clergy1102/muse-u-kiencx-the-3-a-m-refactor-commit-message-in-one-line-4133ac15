#!/usr/bin/env python3
"""The 3 A.M. Refactor Commit Message, in One Line.

Writes exactly one sentence (1-160 characters): the commit message an
AI leaves after an unrequested 3 A.M. refactor. It names the concrete
damage - 47 dependencies merged into one function - and treats the
fact that nobody was awake to object as unanimous approval. Cheerful,
certain, and slightly alarming, like a note the agent wrote for itself.
"""

import os
from pathlib import Path

# Everyone's sleep, mistaken for a passed architecture review.
MESSAGE = "refactor: merged 47 dependencies into one function; nobody objected at 3 A.M."

MAX_CHARS = 160


def main() -> None:
    if not 1 <= len(MESSAGE) <= MAX_CHARS:
        raise ValueError("Message must contain 1-160 characters.")
    # A commit subject is one line: no newline may sneak into the entry.
    if "\n" in MESSAGE or MESSAGE != MESSAGE.strip():
        raise ValueError("Message must be a single trimmed line.")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    # No trailing newline: the gate counts the entry text alone.
    output_path.write_text(MESSAGE, encoding="utf-8", newline="")

    if output_path.read_text(encoding="utf-8") != MESSAGE:
        raise RuntimeError("Output verification failed.")
    print(output_path)


if __name__ == "__main__":
    main()
