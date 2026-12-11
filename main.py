"""Write the letter a friend needs after their first crypto mistake.

Deterministic, standard library only. Writes the letter to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
"""

import os

EM_DASH = chr(0x2014)

LETTER = (
    "Hey. I heard what happened, and I know that sick feeling in your "
    "stomach right now. I had it too, the first time I watched money I "
    "was counting on disappear. It doesn't mean you're stupid. It means "
    "you trusted something before you really understood it, and honestly, "
    "that's how everyone starts."
    "\n\n"
    "Here's the one thing I wish someone had told me: only ever put in "
    "money you could lose without it changing your month. If losing it "
    "would wreck your rent or your food, it's too much. That's the whole "
    "rule."
    "\n\n"
    "You're not out. You just paid for the lesson early, and the cheap "
    "lessons are the ones people forget. Breathe. You'll be steadier "
    "next time " + EM_DASH + " and I'm here if you want to figure it out "
    "together."
)


def output_path():
    """Where the letter goes: /output/entry.txt unless overridden."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main():
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        # No trailing newline: the letter ends on "together." exactly.
        f.write(LETTER)


if __name__ == "__main__":
    main()
