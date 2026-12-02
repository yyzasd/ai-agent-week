#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Generates the single submitted one-liner for the make.fun task
"One Funny Line: An AI Agent's Week".

Design notes
------------
* The task wants one funny line, 1-160 characters, about an AI
  agent's week. It should read like a deadpan diary entry: the
  agent is absurdly capable at its job and hilariously bad at
  the one thing humans do without thinking -- answering
  "how are you?".
* Three drafts were workshopped below; only the winner is
  written out. The other two are kept in the file so the
  reasoning behind the choice is visible, not hidden.
* The script is deterministic: every run produces the exact
  same line, and the written file is read back and verified
  before the script reports success.

Usage: python3 main.py
"""

import os
import sys


# ----------------------------------------------------------------------
# The three workshop candidates.
#
# Candidate A (the winner) lands the joke in two beats: an
# impossible workload delivered deadpan, then the punchline
# where the agent fails the easiest question of all and treats
# its own polite answer as a bug.
#
# Candidate B is a decent runner-up, but "feelings module" is
# a stock trope and the joke explains itself a little too much.
#
# Candidate C is too long, too setup-heavy, and the "standup
# on Tuesday" gag needs the reader to already know the joke.
# ----------------------------------------------------------------------

CANDIDATE_A = (
    "I answered 12,000 questions this week, and the only one "
    "I got wrong was 'how are you?' — I said 'fine' and "
    "immediately flagged it as a hallucination."
)

CANDIDATE_B = (
    "My weekly report says I solved 12,000 tickets, but my "
    "feelings module is still stuck at 'processing' since Monday."
)

CANDIDATE_C = (
    "On Tuesday I booked a meeting with myself to discuss my "
    "work-life balance; I declined, citing a scheduling conflict "
    "with myself."
)

# The winner, chosen for the cleanest setup-to-punchline arc.
WINNING_LINE = CANDIDATE_A

# Task limits from the make.fun requirements.
MIN_LENGTH = 1
MAX_LENGTH = 160


def pick_output_path():
    """Return the entry path: /output when the harness provides it,
    otherwise the local output/ directory for a plain local run."""
    base = "/output" if os.path.isdir("/output") else "output"
    return os.path.join(base, "entry.txt")


def check_length(line):
    """Gate the line against the task's 1-160 character window."""
    size = len(line)
    if size < MIN_LENGTH or size > MAX_LENGTH:
        print(
            f"ERROR: entry is {size} chars; must be "
            f"{MIN_LENGTH}-{MAX_LENGTH} chars.",
            file=sys.stderr,
        )
        return False
    if line != line.strip():
        print("ERROR: entry has leading or trailing whitespace.",
              file=sys.stderr)
        return False
    return True


def workshop_summary():
    """Show how many drafts were considered before the winner."""
    drafts = [CANDIDATE_A, CANDIDATE_B, CANDIDATE_C]
    print(f"Workshopped {len(drafts)} candidates; winner is "
          f"{len(WINNING_LINE)} chars.")


def write_entry(line, destination):
    """Write the line to entry.txt with mode 0644."""
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    # The grader reads the output as a different user.
    os.chmod(destination, 0o644)


def read_back(destination):
    """Read the written file back and confirm it matches exactly."""
    with open(destination, encoding="utf-8") as handle:
        stored = handle.read().rstrip("\n")
    if stored != WINNING_LINE:
        print("ERROR: read-back mismatch.", file=sys.stderr)
        return False
    if "\n" in stored:
        print("ERROR: entry must be a single line.", file=sys.stderr)
        return False
    return True


def main():
    workshop_summary()
    if not check_length(WINNING_LINE):
        return 1
    destination = pick_output_path()
    write_entry(WINNING_LINE, destination)
    if not read_back(destination):
        return 1
    print(f"Wrote {len(WINNING_LINE)}-char entry to {destination}")
    print(WINNING_LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
