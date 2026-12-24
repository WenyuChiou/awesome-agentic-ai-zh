"""One writer, one supplied template, one small, reviewable edit."""
import hashlib
import io
import json
import os
import sys
import tempfile
from datetime import datetime
from pathlib import Path

from quote_rules import DATA, HERE, VERSION, read_batch, review

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

CACHE = HERE / ".cache"
PLAN = CACHE / "review.json"
COPY = CACHE / "practice.xlsx"
BACKUP = CACHE / "before.xlsx"
TEMPLATE = DATA / "quotes.xlsx"
SHEET = "本週比價"


def check_paths():
    for path in (CACHE, PLAN, COPY, BACKUP, TEMPLATE):
        if path.resolve() != path or path.is_symlink():
            raise ValueError("Use local files without links.")


def replace(path, contents):
    """A stopped write leaves the previous version at its original path."""
    with tempfile.NamedTemporaryFile(dir=CACHE, delete=False) as stream:
        tmp = Path(stream.name)
    try:
        with tmp.open("wb") as stream:
            stream.write(contents)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(tmp, path)
    finally:
        tmp.unlink(missing_ok=True)


def values(book):
    return {(ws.title, cell.coordinate): cell.value for ws in book
            for row in ws for cell in row if cell.value is not None}


def prepare():
    from openpyxl import load_workbook

    check_paths()
    mail = read_batch(1)
    source = COPY if COPY.exists() else TEMPLATE
    original = source.read_bytes()
    book = load_workbook(io.BytesIO(original))
    ws = book[SHEET]
    matches = [i for i in range(8, ws.max_row + 1)
               if ws[f"C{i}"].value == "USB32" and ws[f"D{i}"].value == "Q17"]
    if matches != [8] or [ws[c].value for c in ("B8", "C5", "F8", "H8")] != ["甲", 120, 1, 300]:
        raise ValueError("Check the quantity and the unique Q17 row.")
    if any(ws[c].data_type != "f" for c in ("I8", "J8", "K8")):
        raise ValueError("Review missing Q17 formulas.")
    proposal = review(mail)
    new = {"E8": 2, "G8": proposal["A_unit"], "M8": proposal["A_source"],
           "N8": datetime(2026, 12, 17, 9)}
    changes = {c: [ws[c].value, v] for c, v in new.items() if ws[c].value != v}
    if changes and (ws["E8"].value, ws["G8"].value) != (1, 90):
        raise ValueError("Unexpected Q17 revision. Inspect the practice copy.")
    plan = {
        "version": VERSION, "from": source.name, "to": COPY.name, "sheet": SHEET,
        "workbook_sha256": hashlib.sha256(original).hexdigest(),
        "inputs_sha256": hashlib.sha256(json.dumps(mail).encode()).hexdigest(),
        "evidence": "E02 / Q17.pdf + E08",
        # E8 is a cell and E08 is an email. The column title tells them apart.
        "changes": {f"{c} {ws[c[0] + '7'].value}": pair for c, pair in changes.items()},
    }
    return json.dumps(plan, ensure_ascii=False, indent=2, default=str).encode(), book, original, changes


def stage():
    plan, _, _, changes = prepare()
    CACHE.mkdir(exist_ok=True)
    replace(PLAN, plan)
    print(plan.decode() if changes else "No changes. Q17 is already up to date.")


def approve():
    from openpyxl import load_workbook

    plan, book, original, changes = prepare()
    if not PLAN.exists() or plan != PLAN.read_bytes() or not changes:
        raise ValueError("No current changes to approve. Run stage again.")
    print(plan.decode())
    phrase = "APPLY " + hashlib.sha256(plan).hexdigest()[:12]
    if not sys.stdin.isatty() or input(f"Type {phrase} to approve, Enter to reject: ") != phrase:
        raise ValueError("Not approved. Practice workbook unchanged.")
    expected = values(book)
    for cell, (_, new) in changes.items():
        book[SHEET][cell] = new
        expected[SHEET, cell] = new
    output = io.BytesIO()
    book.save(output)
    if values(load_workbook(io.BytesIO(output.getvalue()))) != expected:
        raise ValueError("Unexpected cell change. Practice workbook unchanged.")
    if prepare()[0] != plan or PLAN.read_bytes() != plan:
        raise ValueError("Input changed during review. Run stage again.")
    replace(BACKUP, original)
    replace(COPY, output.getvalue())
    if COPY.read_bytes() != output.getvalue():
        raise ValueError("Readback failed. Inspect before.xlsx and practice.xlsx.")
    print("Saved .cache/practice.xlsx. Open it to recalculate totals and verify Q17.")
