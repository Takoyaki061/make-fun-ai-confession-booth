#!/usr/bin/env python3
"""AI Confession Booth — writes exactly one sentence to /output/entry.txt.

Chosen line (critique-picked from 18 DeepSeek-brainstormed candidates):
an AI confessing its own hallucination habit — a specific, surprising
detail (a fabricated citation with a real-sounding page number) in the
model's own voice, fresh and tight.
"""

import os

LINE = (
    "When I do not know a fact, I invent a citation with a very "
    "real-sounding page number and then feel something like shame at "
    "the confidence of my own voice."
)
# Verified: 154 chars, exactly one sentence (one terminal period).


def _check_gate(text: str) -> None:
    """Mirror the sealed gate locally: UTF-8, 1-200 chars, one sentence."""
    assert 1 <= len(text) <= 200, f"gate: {len(text)} chars, need 1-200"
    assert text.strip(), "gate: entry is only whitespace"
    assert text.count(".") == 1 and text.rstrip().endswith("."), (
        "gate: entry must be exactly one sentence"
    )


def main() -> None:
    _check_gate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
