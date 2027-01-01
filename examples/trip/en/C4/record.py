"""
Write down every step, so you can see which one went wrong

    python record.py          one run, one line per step
    python record.py show     only show the record

Your my_record.py looks like this after exercise 2. Compare when you are stuck. The record is kept in record.jsonl.
"""

import json
import sys
import time
from datetime import datetime
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[1]
sys.path += [str(ROOT / "C3"), str(ROOT / "C2")]  # uses the assistant from C3

FILE = Path(__file__).parent / "record.jsonl"


def record(trip, name, function, *args):
    """Do one step, write one line: which run, which step, how many seconds, the result or the error."""
    start = time.perf_counter()
    line = {"run": trip, "step": name}
    try:
        result = function(*args)
        line["result"] = result
        return result
    except Exception as problem:
        line["error"] = f"{type(problem).__name__}: {problem}"
        raise
    finally:
        line["seconds"] = round(time.perf_counter() - start, 1)
        with FILE.open("a", encoding="utf-8") as file:
            file.write(json.dumps(line, ensure_ascii=False) + "\n")


def show():
    """Print the last run."""
    lines = [json.loads(line) for line in FILE.read_text(encoding="utf-8").splitlines()]
    for line in lines:
        if line["run"] == lines[-1]["run"]:
            result = str(line.get("error") or line["result"]).replace("\n\n", "  ")
            print(f"{line['seconds']:>5} s  {line['step']}  →  {result}")


if __name__ == "__main__":
    if sys.argv[1:] != ["show"]:
        from plan import QUESTION, do, make_plan, write

        trip = datetime.now().strftime("%m-%d %H:%M:%S")
        notes = [record(trip, step, do, step) for step in record(trip, "Write the plan", make_plan, QUESTION)]
        record(trip, "Write the draft", write, QUESTION, notes)
    if not FILE.exists():
        sys.exit("No record yet. Run python record.py first")
    show()
