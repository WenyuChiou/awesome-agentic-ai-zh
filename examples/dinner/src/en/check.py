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
        rows = [{key.strip(): (value or "").strip() for key, value in row.items() if key} for row in csv.DictReader(file)]
    return {row["Name"]: row for row in rows if row.get("Name")}


def days_of(people):
    """A column where someone answered Free or Busy is a day, so new dates need no code change."""
    names = next(iter(people.values()), {})
    return [name for name in names if any(row[name] in ANSWERS for row in people.values())]


def best_days(people):
    counts = {day: sum(row[day] == "Free" for row in people.values()) for day in days_of(people)}
    if MUST:
        counts = {day: n for day, n in counts.items() if people.get(MUST, {}).get(day) == "Free"}
    most = max(counts.values(), default=0)
    return {day: n for day, n in counts.items() if n == most and n > 0}


def read_notice(path):
    """If an item appears twice, the first one counts, so an extra line can't hide a wrong one."""
    items = {}
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        key, found, value = line.partition(":")
        if found:
            items.setdefault(key.strip(), value.strip())
    return items


def check(people, notice):
    """Return one (passed, message) pair for each item."""
    if not people:
        return [(False, "Replies: nobody found. Does the first row say Name?")]
    if MUST and MUST not in people:
        return [(False, f"Replies: {MUST} is not in the file. Ask the organizer first. Change MUST at the top of check.py only if someone else must come")]
    best = best_days(people)
    if not best:
        return [(False, "Day: no day works, so ask the organizer first")]
    day = notice.get("Day", "")
    waiting = {name for name, row in people.items() if not all(row[day] in ANSWERS for day in days_of(people))}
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
    try:
        results = check(read_replies(replies), read_notice(HERE / "notice.txt"))
    except (OSError, ValueError, csv.Error) as problem:
        results = [(False, f"Could not read the files: {problem}")]
    failed = sum(not passed for passed, _ in results)
    # Exit with 2 on any failure, so a hook hands the message back to the assistant
    out = sys.stderr if failed else sys.stdout
    for passed, message in results:
        print("✓" if passed else "✗", message, file=out)
    print("All passed" if not failed else f"{failed} not passed yet", file=out)
    sys.exit(2 if failed else 0)
