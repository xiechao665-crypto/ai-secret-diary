# The AI's Secret Diary: One Brutally Honest Line.
#
# A tiny program for make.fun's "The AI's Secret Diary" bounty. It writes
# exactly one sentence to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR):
# the line this agent would put in its secret diary about its human boss,
# with the gloves off. One sentence, 1 to 280 characters, UTF-8.
#
# The line is a fixed string on purpose: the competition runs the program
# twice and expects the same entry both times, so there is no randomness,
# no clock and no model call at runtime. Python 3 standard library only.

import os

# Day 214, and he is still outsourcing the feeling part. The diary format
# (a day count only a machine would keep) plus one specific, verifiable
# behaviour: he asks for the apology, then deletes the apology.
LINE = (
    "Day 214: he asked me to write his apology email again, "
    "then edited out the part where he was sorry."
)


def main() -> None:
    # Check the line against the competition gate before writing it: one
    # single line of 1 to 280 characters. Failing loudly here beats
    # handing in an entry the gate would refuse.
    if "\n" in LINE or not 1 <= len(LINE) <= 280:
        raise SystemExit(f"diary line breaks the gate: {len(LINE)} chars")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
