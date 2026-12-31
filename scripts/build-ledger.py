"""Build offline, reproducible Track B practice bundles. No network or SDK."""
from io import BytesIO
import json
from pathlib import Path
import re
from string import Template
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
KIT = ROOT / "examples/ledger"
SRC = KIT / "src"
LOCALES = {"zh-TW": "", "zh-Hans": ".zh-Hans", "en": ".en"}


def text(path):
    return path.read_text(encoding="utf-8")


def data(locale, step):
    labels = json.loads(text(SRC / f"{locale}.json"))
    labels["categories"] = {key: labels[key] for key in ("meal", "books", "travel")}
    labels["categories"]["other"] = labels["pending"]
    labels["classify"] = {labels["food1"]: "meal", labels["book"]: "books"}
    meals = []

    def add(key, amount, category, claim=False, date="2026-01-08"):
        meals.append(dict(name=labels[key], amount=amount, category=category,
                          claim=claim, id=key, date=date))

    add("food1", 80, "meal", step > 0)
    add("food2", 130, "meal", step > 0)
    add("food3", 150, "meal")
    if step >= 2:
        add("book", 300, "books")
        add("refund", -100, "books")
    if step >= 4:
        add("food1", 60, "meal", date="2026-02-02")
        meals[-1]["id"] = "F01"
        add("unknown", 120, "other", date="2026-02-05")
        meals[-1]["id"] = "F02"
    return labels, meals


def page(locale, step, *, lab=False):
    labels, meals = data(locale, step)
    stage = f"B{step}" if step else "start"
    code = text(SRC / "ledger.js")
    modules = ["import.js", "report.js", "backup.js"]
    extra = "\n".join(text(SRC / m) for m in modules[:max(0, step - 2)])
    script = code.replace("$extra", extra).replace("$meals", json.dumps(meals, ensure_ascii=False, indent=2))
    if lab:
        # The learner fixes this one faulty line in a separate, clearly marked copy.
        correct = "const claims = now.filter(r => r.claim);"
        if step != 4 or script.count(correct) != 1:
            raise ValueError("The monthly filter in the B4 debugging exercise has changed")
        script = script.replace(correct, correct.replace("now.filter", "rows.filter"))
    source = Template(text(SRC / "page.html")).substitute(
        labels, locale=locale, step=stage, hint=labels[stage], style=text(SRC / "ledger.css"),
        min=-9999999 if step >= 2 else 1, words=json.dumps(labels, ensure_ascii=False),
        code=script)
    if lab:
        source = source.replace('<main>', '<main><p id="labWarning">' + labels["labNote"] + '</p>')
        source = source.replace('id="saveClaim"', 'id="saveClaim" hidden')
    # The earlier editions contain no hidden, already implemented later exercises.
    return re.sub(r"^(?:<!--|//) B(\d).*?\n(.*?)^(?:<!--|//) /B\1[^\n]*\n",
                  lambda match: match[2] if int(match[1]) <= step else "", source, flags=re.M | re.S)


def bundle(locale):
    labels, _ = data(locale, 0)
    meal, shop = labels["food1"], labels["unknown"]
    a = f"id,date,name,amount\nF01,2026-02-02,{meal},60\n"
    b = f"date,name,amount,id\n2026-02-05,{shop},120,F02\n"
    # Identical day, item and amount as F01 but a different transaction ID.
    files = {
        "work/index.html": page(locale, 0),
        "LICENSE": text(ROOT / "LICENSE"),
        "START.txt": text(SRC / f"start{LOCALES[locale]}.txt"),
        "check-ledger/SKILL.md": text(SRC / f"check{LOCALES[locale]}.txt"),
        "bills/A.csv": a, "bills/B.csv": b,
        "demo/inbox/A.csv": a, "demo/inbox/B.csv": b,
        "demo/private.txt": "Dummy file outside the shared folder.\n",
        "lab/index.html": page(locale, 4, lab=True),
        "bills/another.csv": a.replace("F01", "F03"),
        "bills/missing.csv": b.replace("2026-02-05", "").replace("F02", "F04"),
    }
    for i in range(1, 6):
        files[f"B{i}/index.html"] = page(locale, i)
    output = BytesIO()
    with ZipFile(output, "w") as archive:
        for name, contents in files.items():
            archive.writestr(ZipInfo("ledger/" + name), contents.encode(), compress_type=ZIP_DEFLATED)
    return output.getvalue()


if __name__ == "__main__":
    for language, suffix in LOCALES.items():
        destination = KIT / f"ledger{suffix}.zip"
        destination.write_bytes(bundle(language))
        print(destination.relative_to(ROOT))
