"""Write the one-sentence debugging-rule entry (169 of 200 chars) to entry.txt.

The output directory itself is never chmodded or removed — only the file this
program creates gets its permissions set, and even that is best-effort.
"""

import os

ENTRY = (
    "If the bug vanishes when you add a print, you're not debugging logic, "
    "you're debugging timing — log timestamps from two runs and diff them "
    "before you touch another line."
)
MAX_CHARS = 200


def main():
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, cap is {MAX_CHARS}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
