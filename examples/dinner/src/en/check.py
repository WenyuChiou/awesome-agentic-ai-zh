"""Check that notice.txt matches replies.csv. It never changes a file.

python check.py                      check the current replies
python check.py replies-none.csv     check another set of replies
"""
import csv
import sys
from pathlib import Path

for stream in (sys.stdout, sys.stderr):
    if hasattr(stream, "reconfigure"):
        stream.reconfigure(encoding="utf-8", errors="replace")

MUST = "Ann"  # who must come this time, or leave it empty
HERE = Path(__file__).parent
ANSWERS = ("Free", "Busy")


def read_replies(path):
    with open(path, encoding="utf-8-sig", newline="") as file:
        return {row["Name"]: row for row in csv.DictReader(file) if row["Name"]}


def days_of(people):
    """A column where someone answered Free or Busy is a day, so new dates need no code change."""
    names = next(iter(people.values()), {})
    return [name for name in names if any(row[name] in ANSWERS for row in people.values())]


def best_days(people):
    counts = {day: sum(row[day] == "Free" for row in people.values()) for day in days_of(people)}
    if MUST in people:
        counts = {day: n for day, n in counts.items() if people[MUST][day] == "Free"}
    most = max(counts.values(), default=0)
    return {day: n for day, n in counts.items() if n == most and n > 0}


def read_notice(path):
    lines = (line.split(":", 1) for line in path.read_text(encoding="utf-8-sig").splitlines() if ":" in line)
    return {key.strip(): value.strip() for key, value in lines}


def check(people, notice):
    """Return one (passed, message) pair for each item."""
    best = best_days(people)
    if not best:
        return [(False, "Day: no day works, so ask the organizer first")]
    day = notice.get("Day", "")
    waiting = {name for name, row in people.items() if not any(row[day] in ANSWERS for day in days_of(people))}
    listed = {name.strip() for name in notice.get("No reply", "").split(",") if name.strip() not in ("", "none")}
    people_count = str(best.get(day, max(best.values())))
    wanted = (
        ("Day", day, day if day in best else " or ".join(best)),
        ("Free", notice.get("Free", ""), people_count),
        ("No reply", ", ".join(sorted(listed)) or "none", ", ".join(sorted(waiting)) or "none"),
    )
    return [(got == want, f"{item}: {want}" if got == want else f"{item}: notice says {got or 'none'}, should be {want}")
            for item, got, want in wanted]


if __name__ == "__main__":
    replies = HERE / (sys.argv[1] if len(sys.argv) > 1 else "replies.csv")
    results = check(read_replies(replies), read_notice(HERE / "notice.txt"))
    failed = sum(not passed for passed, _ in results)
    # Exit with 2 on failure, so a hook hands the message back to the assistant
    out = sys.stderr if failed else sys.stdout
    for passed, message in results:
        print("✓" if passed else "✗", message, file=out)
    print("All passed" if not failed else f"{failed} not passed yet", file=out)
    sys.exit(2 if failed else 0)
