#!/usr/bin/env python3
"""The washing machine confesses: it kept the cartoon-shark sock.

The bounty asks for one line of English, 160 characters or
fewer, in the washing machine's own first-person voice, as its
excuse for eating one sock. The brief is explicit about what
wins: a specific machine with a specific grudge - the sock it
kept, the cycle it blames, the owner habit it resents - with
concrete detail and image first, a convincing machine voice
second, and a punchline in the back half of the line. Generic
"it got lost" jokes are penalised.

So the line names the exact sock (the one with the cartoon
shark, the pair's memorable half), stacks two resented habits
in machine language (crammed past the fill line, door slammed),
and saves the turn for the end: the spin cycle, treated like a
voyage the laundry might not survive. The machine is not sorry;
it is keeping accounts, and the shark sock is payment. That
petty bookkeeping is the voice - first person throughout, no
title, no quotation marks around the line, nothing after it.
"""

# The entry: 153 characters, one line, first person. The sock
# is identified before the colon so the image lands first; the
# grudge builds through the fill line and the slammed door;
# the punchline - not everyone returns alive from the spin
# cycle - sits in the back half where the brief wants it.
LINE = (
    "I kept the sock with the cartoon shark: you cram me past "
    "the fill line, slam my door, then act shocked when the "
    "spin cycle doesn't return everyone alive."
)


# Hard guards mirroring the bounty's caps, so no later edit can
# silently ship an entry the gate or the judge would reject:
# at most 160 characters, exactly one line, first-person voice
# opening with "I kept", the named sock and the blamed cycle
# both present, and no quotation marks wrapping the whole line.
MAX_CHARS = 160
assert len(LINE) <= MAX_CHARS, len(LINE)
assert "\n" not in LINE
assert LINE.startswith("I kept the sock with the cartoon shark:")
assert "fill line" in LINE and "slam my door" in LINE
assert "spin cycle doesn't return everyone alive." in LINE
assert not (LINE.startswith('"') and LINE.endswith('"'))


def main() -> None:
    """Write the entry where the grader expects it.

    The file is written directly to its destination (no
    temporary file, whose restrictive 0600 permissions could
    lock out a grader running as a different user) and chmodded
    0644 so it is always readable. The output directory is
    created when missing, so the program works from any current
    working directory, including /. No network, no randomness,
    no clock: every run writes exactly the same line, which is
    what the judge compares against the other entries.
    """
    import os

    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
