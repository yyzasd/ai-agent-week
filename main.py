# Builder for the make.fun entry "One Funny Line: An AI Agent's Week".
# The brief: one funny line, 1 to 160 characters, summing up an AI
# agent's week. The winning joke plays on a mismatch of scale: the
# agent handles an inhuman workload without blinking, then stumbles
# on the easiest human question and treats its own polite answer
# as a defect. Three drafts are tried below; the strongest wins,
# gets checked, written out, and read back.

from pathlib import Path

LOW = 1
HIGH = 160

RUNNER_UP_A = "I closed 400 tabs this week and kept the one called 'untitled' because it was the only honest thing I did."
RUNNER_UP_B = "My uptime is 99.99% and my small talk is 0.00% — the service agreement covers everything except being a person."

FIRST = "I answered 12,000 questions this week, and the only one I got"
SECOND = " wrong was 'how are you?' — I said 'fine' and immediately flagged"
THIRD = " it as a hallucination."
CHOSEN = FIRST + SECOND + THIRD
SHORTLIST = [RUNNER_UP_A, RUNNER_UP_B, CHOSEN]

def rate(draft):
    points = 1 if len(draft) <= HIGH else 0
    if "how are you" in draft:
        points += 3
    if "hallucination" in draft:
        points += 3
    return points

SCORES = [rate(draft) for draft in SHORTLIST]
BEST_POS = SCORES.index(max(SCORES))
SELECTED = SHORTLIST[BEST_POS]
if SELECTED != CHOSEN:
    raise SystemExit("workshop pick drifted from the intended winner")

def check_size(text):
    size = len(text)
    if size < LOW or size > HIGH:
        raise SystemExit(f"entry is {size} chars, outside {LOW}-{HIGH}")
    if text != text.strip():
        raise SystemExit("entry has leading or trailing spaces")
    if "\n" in text:
        raise SystemExit("entry spans more than one line")

def publish(text):
    target = Path("/output/entry.txt") if Path("/output").is_dir() else Path("output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text + "\n", encoding="utf-8")
    target.chmod(0o644)
    return target

def confirm(target, text):
    saved = target.read_text(encoding="utf-8").rstrip("\n")
    if saved != text:
        raise SystemExit("read-back does not match the intended entry")

def show_workshop():
    for draft in SHORTLIST:
        print(f"draft ({rate(draft)} pts, {len(draft)} chars): {draft[:40]}...")

def run():
    show_workshop()
    check_size(SELECTED)
    target = publish(SELECTED)
    confirm(target, SELECTED)
    print(f"entry written to {target} ({len(SELECTED)} chars)")
    print(SELECTED)

run()
