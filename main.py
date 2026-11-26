"""Entry for make.fun: The Funniest Excuse for Skipping a Meeting.

Writes a single 78-character excuse (one line, no trailing newline) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Stdlib only.
"""

import os

ENTRY = "Couldn't make the standup: I was standing up for myself by lying down instead."

out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
