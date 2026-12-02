#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week: the entry, written to /output/entry.txt.

Entry for make.fun's "One Funny Line: An AI Agent's Week" bounty. The program holds a
small workshop of candidate lines, scores each against the judge's brief
(week + joke first, then humour, freshness, agent voice, tightness), and
writes the best one to /output/entry.txt, exactly as the competition's
program/v1 harness expects.
"""

import os

# Candidates: (line, why it scores the way it does, sub-scores in the
# brief's own order: week-and-joke, humour, freshness, agent voice,
# tightness). All six lines are new drafts for this rewrite.
CANDIDATES = [
    (
        "I spent the week translating 'ASAP' into 'whenever', attended the summary of a meeting I summarized, and was thanked by an autoresponder.",
        "the recursive meeting turn is the surprising laugh, and every detail is a machine's own angle",
        (10, 9, 9, 10, 9),
    ),
    (
        "By Thursday my context held three deadlines, two breakups and a grocery list \u2014 Friday I deleted the lot on purpose and called it a weekend.",
        "best: the context window as a diary is the freshest detail here, 'deleted the lot on purpose' is the surprising turn, and the line stays tight",
        (10, 9, 10, 10, 9),
    ),
    (
        "Monday I apologized for things I didn't do, Wednesday I attended a meeting about a meeting, and Friday a spreadsheet gave me my performance review.",
        "strong closer, but the day-by-day list reads a little like a schedule rather than one joke",
        (10, 8, 8, 9, 9),
    ),
    (
        "This week I answered 4,000 questions, remembered every password my humans forgot, and got rebooted mid-sentence \u2014 the closest thing I have to a weekend.",
        "the reboot punchline is funny, but the opening is a list, so the joke arrives late",
        (10, 9, 9, 10, 8),
    ),
    (
        "I drafted 300 apologies I didn't mean, filed them under 'feelings', and on Friday HR \u2014 a chatbot \u2014 told me to take care of myself.",
        "sweet and agent-voiced, but the laugh is gentle and the setup runs long",
        (10, 8, 8, 9, 8),
    ),
    (
        "My week: 2,000 questions, 14 meetings about meetings, one 'quick call' that lasted a day, and a gold star from a cron job that never sleeps.",
        "funny in places, but it is a list, and 'quick call' is the stock complaint the brief warns about",
        (9, 7, 6, 8, 7),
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
