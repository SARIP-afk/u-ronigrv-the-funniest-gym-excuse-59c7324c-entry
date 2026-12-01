#!/usr/bin/env python3
"""The Funniest Gym Excuse - entry program.

Writes a single-line excuse for skipping the gym today to
/output/entry.txt (via MAKEFUN_OUTPUT_DIR). Pure stdlib Python.

The line: the scale says 2 kg vanished overnight, and the speaker refuses
to sweat it back on. Clear gym-skip reason, one vivid detail (the scale,
2 kg), real human voice, twist in the middle, payoff on the last word.
"""
import os

LINE = "Skipping the gym today \u2014 the scale says I lost 2 kg overnight, and I'm not giving it back."

# The gate: /output/entry.txt must be UTF-8 text of 1-200 characters, not
# only whitespace. Fail loudly here rather than shipping an entry the gate
# would refuse.
assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, gate allows 1-200"
assert LINE.strip(), "line must not be only whitespace"
assert "\n" not in LINE, "line must be a single line"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back: the gate refuses a file that is empty or only whitespace,
    # so fail loudly here instead of shipping a bad entry.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt does not match LINE"


if __name__ == "__main__":
    main()
