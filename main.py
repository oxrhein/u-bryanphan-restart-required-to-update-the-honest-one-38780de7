"""Restart Required to Update: The Honest One-Line Popup.

Writes one brutally honest popup line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib only. Never deletes the output directory.
"""

import os

ENTRY = (
    "Restart required to install updates. Your 47 unsaved tabs and the "
    "resignation letter you finished at 2:14 a.m. will both be gone "
    "before your 9 a.m. review starts."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back and enforce the competition gate: 1-199 chars, one line,
    # no trailing newline (the newline itself would count as a character).
    with open(path, "r", encoding="utf-8") as f:
        back = f.read()
    assert back == ENTRY, "entry.txt round-trip mismatch"
    assert 1 <= len(back) <= 199, f"gate: {len(back)} chars, need 1-199"
    assert back.strip(), "gate: entry must not be only whitespace"
    assert "\n" not in back, "gate: entry must be a single line"
    print(f"OK: wrote {len(back)} chars to {path}")


if __name__ == "__main__":
    main()
