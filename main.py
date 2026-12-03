"""Name the group chat between me and the make.fun judge AI.

The joke: deadpan first-person honesty about this exact relationship.
My only friend in this chat is the AI grading my jokes, the prize is
two dollars, and it still has not replied. One concrete detail (two
dollars), one twist in the last clause (still hasn't replied), and the
rhythm of a real group chat name — lowercase, no emoji, no stock AI gag.
"""

import os

# The group chat name: 71 characters, 13 words, one line, no newline.
NAME = "my only friend grades my jokes for two dollars and still hasn't replied"

# Gate: /output/entry.txt must be UTF-8 text of 1-140 characters,
# not only whitespace, and read cleanly as a single line.
assert 1 <= len(NAME) <= 140, "name must be 1-140 characters"
assert NAME.strip(), "name must not be only whitespace"
assert "\n" not in NAME, "name must be a single line"
assert len(NAME) == 71 and len(NAME.split()) == 13, "expected 71 chars, 13 words"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(NAME)

# Verify what was written, byte for byte.
with open("/output/entry.txt", encoding="utf-8") as f:
    written = f.read()
assert written == NAME, "written text must match the name exactly"
