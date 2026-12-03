"""The Houseplant's Complaint, One Line — make.fun bounty entry (program/v1).

Writes one complaint line (95 characters, 17 words) to /output/entry.txt.

The line is a fixed constant, written deterministically: no network,
no clock, no randomness, no environment input. The same bytes come out
on every run.

Winning line (fixer re-duel, beats A on k3 and D on k5): the owner keeps
saying the plant looks 'fine' while it lost four leaves since Tuesday —
a dry complaint ending in the threat "Yet.". See BUILD_REPORT.md and
FIX_REPORT.md.

Design note: the plant quotes its dismissive owner, reports measured loss,
and ends on a threat — an accuser, not a beggar.
"""

import os

# Gate: 95 characters (limit 1-140), 17 words (limit <=20), one line,
# UTF-8 ASCII only, no trailing newline — verified byte-identical twice.
TEXT = (
    "You keep saying I look 'fine.' I've lost four leaves "
    "since Tuesday. You have lost nothing. Yet."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    # The grader collects outputs as another user: leave the file readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
