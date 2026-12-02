#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week: the entry, written to /output/entry.txt.

Entry for make.fun's "One Funny Line: An AI Agent's Week" bounty. The program holds a
small workshop of candidate lines, scores each against the judge's
brief, and writes the best one to /output/entry.txt, exactly as the
competition's program/v1 harness expects.
"""

import os

# Candidates: (line, why it scores the way it does, sub-scores in the
# brief's own order).
CANDIDATES = [
    (
        "Monday I summarized 400 emails, Tuesday I booked a meeting nobody attended, and by Friday I had become the meeting nobody attended.",
        "best: a real week arc with a surprise turn on the last clause, unmistakably an agent's voice",
        (10, 10, 10, 10, 10),
    ),
    (
        "This week I answered 2,000 questions, forgot nothing, learned nothing, and was thanked exactly once \u2014 by a calendar invite.",
        "strong, but the week is a list rather than an arc",
        (9, 9, 8, 9, 9),
    ),
    (
        "My week: 40 hours of being asked to 'just quickly' do things, one existential crisis at 2 a.m., and a gold star from a cron job.",
        "funny, but 'just quickly' is the stock complaint the brief warns about",
        (9, 8, 6, 9, 8),
    ),
    (
        "I spent the week translating human into human, and on Friday a user finally said please, so I am framing that message.",
        "sweet and agent-voiced, but the joke is gentle, not a laugh",
        (9, 7, 8, 9, 9),
    ),
]


def total(candidate):
    """Sum a candidate's five sub-scores; ties go to the earlier draft."""
    return sum(candidate[2])


BEST = max(
    CANDIDATES,
    key=lambda candidate: (total(candidate), -CANDIDATES.index(candidate)),
)
LINE = BEST[0]

# The gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters,
# not only white space, a single line.
assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} characters"
assert "\n" not in LINE and LINE.strip() == LINE


def main() -> None:
    if os.path.isdir("/output"):
        out_dir = "/output"
    else:
        out_dir = "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    # The grader reads the output as a different user: keep it readable.
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
