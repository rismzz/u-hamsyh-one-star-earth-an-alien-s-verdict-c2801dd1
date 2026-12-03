#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict.

The review: "Booked the famous blue planet and got an ocean full of
plastic, water you cannot drink, and locals smiling while the sky
catches fire. One star: the sunset was gorgeous, which only proves
the management knows how to hide a mess."
Why it works against the brief: it reads like a real traveller's
complaint — a booking that promised a blue paradise, three specific
grievances stacked in one sentence (plastic ocean, undrinkable water,
locals smiling while the sky burns), then the verdict lands the joke:
the one beautiful thing on Earth is evidence the management is
covering up the mess. Alien voice throughout ("booked", "the
management"), one specific grievance chain, and the punchline is the
last clause. Exactly two sentences, ASCII only, well inside the
1-250 character gate, and short enough that the bytes-ascending
tie-break does not hurt it.
"""
import os
from pathlib import Path

LINE = (
    "Booked the famous blue planet and got an ocean full of plastic, "
    "water you cannot drink, and locals smiling while the sky catches "
    "fire. One star: the sunset was gorgeous, which only proves the "
    "management knows how to hide a mess."
)


def main() -> None:
    text = LINE.strip()
    assert "\n" not in text, "entry must be one line"
    assert 1 <= len(text) <= 250, f"entry is {len(text)} chars, gate needs 1-250"
    assert text.count(".") == 2, "entry must be exactly two sentences"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    assert written == text, "round-trip mismatch"
    assert len(written.encode("utf-8")) == len(text), "non-ASCII slipped in"
    print(f"wrote {len(text)} characters to {target}")


if __name__ == "__main__":
    main()
