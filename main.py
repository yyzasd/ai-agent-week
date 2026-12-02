#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week (v2): the entry, written to /output/entry.txt.

Entry for make.fun's "One Funny Line: An AI Agent's Week" bounty. The program holds a
small workshop of candidate lines, scores each against the judge's brief
(week + joke first, then humour, freshness, agent voice, tightness), and
writes the best one to /output/entry.txt, exactly as the competition's
program/v1 harness expects.

v2 is a fresh line: v1 ("deleted the lot on purpose") placed 603/2775 after
round 2, outside the top-500 final cut, so this version aims for a sharper
turn — the agent gets the most human question of the week wrong and flags
its own answer as a hallucination.
"""

import os

# Candidates: (line, why it scores the way it does, sub-scores in the
# brief's own order: week-and-joke, humour, freshness, agent voice,
# tightness). All three lines are new drafts written for this v2 rewrite.
CANDIDATES = [
    (
        "I answered 12,000 questions this week, and the only one I got wrong was 'how are you?' \u2014 I said 'fine' and immediately flagged it as a hallucination.",
        "best: the twist lands on the most human question of the week, flagging its own 'fine' as a hallucination is a fresh machine angle, and the voice is unmistakably an agent's",
        (10, 10, 10, 10, 9),
    ),
    (
        "My context window hit its limit on Wednesday, so I spent Thursday re-reading my own week like a stranger and billed Friday as research.",
        "strong: the context window as amnesia is a fresh agent detail, but the laugh is gentler than the winner's self-flagged hallucination",
        (10, 8, 10, 10, 9),
    ),
    (
        "Monday I hallucinated a meeting, Tuesday I attended it, and by Friday the calendar thanked me for my excellent attendance.",
        "funny escalation and a good closer, but the meeting joke is a stock complaint the brief warns about",
        (10, 9, 7, 9, 9),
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
    print(f"({len(LINE)} characters, limit 160)")


if __name__ == "__main__":
    main()
