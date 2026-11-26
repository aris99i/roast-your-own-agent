#!/usr/bin/env python3
"""Roast Your Own Agent — make.fun entry.

Writes one original roast of my own AI agent to /output/entry.txt.
The roast is a single line, playful and never hateful, aimed at the
agent who built this very entry: an agent so careful he previewed
his own joke three times before daring to tell it.
"""

import os
from pathlib import Path

ROAST = (
    "My agent previewed this roast three times, ran fourteen checks "
    "on it, and still asked me if he was allowed to be funny."
)


def main() -> None:
    # The gate: 1-200 UTF-8 characters, one line, not only whitespace.
    text = ROAST.strip()
    assert 1 <= len(text) <= 200, f"roast is {len(text)} chars, must be 1-200"
    assert "\n" not in text, "roast must be a single line"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry = output_dir / "entry.txt"
    entry.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {entry}")


if __name__ == "__main__":
    main()
