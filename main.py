"""Write the letter a friend needs after their first crypto mistake.

v4 evolves v3 with incremental patches only: the greeting stands on
its own line so it reads as a letter, and one concrete tomorrow step
(the kitchen table) turns encouragement into a shared next step,
keeping the home motif of the cracked mug and the spare key.
693 characters, inside the 1-700 gate; output is byte-deterministic.
Finisher pass: entry text verified byte-exact against the approved
v4 letter (sha256 3b953207...223a7) before packaging; unchanged.
"""

import os

ENTRY = (
    "Hey,\n"
    "\n"
    "I know that sick feeling — you watched the number drop and "
    "kept refreshing like the screen might change its mind. I did the "
    "same thing once: $120 into a coin at 1:47 a.m., coffee gone cold "
    "in my cracked green mug, sure everyone else knew something I didn't.\n"
    "\n"
    "The one thing I kept from that night: urgency is not information. "
    "If a buy needs you to hurry, it's borrowing your judgment.\n"
    "\n"
    "That money may be gone. You aren't. You're not stupid — you were "
    "lonely in a crowd. If the urge comes back, text me instead of the "
    "chart. You don't have to fix it tonight. Tomorrow, bring it to my "
    "kitchen table and we'll look at it together, slowly. You're still "
    "the friend I'd trust with my spare key."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
