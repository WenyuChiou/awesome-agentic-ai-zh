"""
Remember preferences: asks you before saving, and you can look or delete any time

    python memory.py            see what is saved
    python memory.py forget 1   delete number 1

They are kept in my_memory.json in this folder. You can open it, read it and edit it.
"""

import json
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

FILE = Path(__file__).parent / "my_memory.json"


def load():
    text = FILE.read_text(encoding="utf-8").strip() if FILE.exists() else ""
    try:
        notes = json.loads(text or "[]")  # no file yet, or an empty one, both mean nothing is saved
    except ValueError:
        notes = None
    if not isinstance(notes, list) or not all(isinstance(note, str) for note in notes):
        sys.exit(f'{FILE.name} is not readable. Make it look like ["No spicy food"], or delete the file')
    return notes


def save(notes):
    FILE.write_text(json.dumps(notes, ensure_ascii=False, indent=2), encoding="utf-8")


def remember(note):
    """The model can only suggest. Nothing is saved until you answer y."""
    if note in load():
        return "Already saved"
    if input(f'         Remember "{note}"? (y/n) ').strip().lower() != "y":
        return "The user said no, so nothing was saved"
    save(load() + [note])
    return "Saved"


def forget(number):
    notes = load()
    if not 1 <= number <= len(notes):
        raise ValueError(f"There is no number {number}")
    gone = notes.pop(number - 1)
    save(notes)
    return gone


if __name__ == "__main__":
    if len(sys.argv) > 1:
        if sys.argv[1] != "forget" or len(sys.argv) != 3 or not sys.argv[2].isdigit():
            sys.exit("Say which one to delete, for example python memory.py forget 1")
        try:
            print("Deleted:", forget(int(sys.argv[2])))
        except ValueError as problem:
            sys.exit(str(problem))
    for number, note in enumerate(load(), 1):
        print(number, note)
    if not load():
        print("Nothing is saved yet")
