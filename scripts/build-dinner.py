"""Build the offline Track B dinner planner: one page per station plus a zip.

python scripts/build-dinner.py           write the files
python scripts/build-dinner.py --check   fail if the committed files are stale
"""
import io
import json
from pathlib import Path
import re
import sys
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
KIT = ROOT / "examples/dinner"
SRC = KIT / "src"
LOCALES = {"zh-TW": "", "zh-Hans": ".zh-Hans", "en": ".en"}
STEPS = (1, 2, 3, 5)


def text(path):
    return path.read_text(encoding="utf-8")


def page(locale, step, *, lab=False):
    words = json.loads(text(SRC / f"{locale}.json"))
    rows = [*words["people"][:3], words["last"]] if step >= 2 else words["people"]
    words["people"] = [{"name": name, "replies": replies} for name, *replies in rows]
    words["footer"] = words["footer"][str(step)]
    # Every page keeps its own replies, so an import in B3 does not show up when B2 is opened again.
    words["store"] += "-lab" if lab else f"-b{step}"

    # Each station only contains the features its readers have built so far.
    def keep(mark):
        return lab if mark == "lab" else step == 1 if mark == "1only" else int(mark) <= step

    source = re.sub(r"^<!--\[(\w+)-->\n(.*?)^<!--\1\]-->\n",
                    lambda m: m[2] if keep(m[1]) else "",
                    text(SRC / "page.html"), flags=re.M | re.S)

    def fill(match):
        value = words[match[1]]
        return value if isinstance(value, str) else json.dumps(value, ensure_ascii=False)

    source = re.sub(r"\{\{(\w+)\}\}", fill, source)
    if lab:
        # Two mistakes for the find-the-bug exercise: replies are counted twice, and
        # anything that is not a clear "no" passes for a "yes".
        for right, wrong in (
            ("if (same) same.replies = replies; else people.push", "people.push"),
            ('? "no" : "wait";', '? "no" : word ? "yes" : "wait";'),
        ):
            if source.count(right) != 1:
                raise ValueError(f"The find-the-bug exercise no longer matches the page: {right}")
            source = source.replace(right, wrong)
    return source


def files(locale):
    src = lambda name: text(SRC / locale / name)
    replies, none = src("replies.csv"), src("replies-none.csv")
    return {
        "START.txt": src("start.txt"),
        "LICENSE": text(ROOT / "LICENSE"),
        "B1/plan.txt": src("plan.txt"),
        "B1/index.html": page(locale, 1),
        # Whoever joins halfway copies one folder, so each one also holds what came before.
        **{f"B{step}/{name}": body for step in (2, 3) for name, body in {
            "index.html": page(locale, step),
            "plan.txt": src("plan-done.txt"),
            "AGENTS.md": src("rules.md"),
            "CLAUDE.md": "@AGENTS.md\n",
            "check-dinner/SKILL.md": src("SKILL.md"),
        }.items()},
        "B3/replies.csv": replies,
        "B4/flow.md": src("flow.md"),
        "B4/notice.txt": src("notice.txt"),
        "B4/replies.csv": replies,
        "B4/replies-tie.csv": src("replies-tie.csv"),
        "B4/replies-none.csv": none,
        "loop/check.py": src("check.py"),
        "loop/notice.txt": src("notice-wrong.txt"),
        "loop/replies.csv": replies,
        "loop/replies-none.csv": none,
        "B5/index.html": page(locale, 5),
        "B5/cases.csv": src("cases.csv"),
        "B5/guide.txt": src("guide.txt"),
        "lab/index.html": page(locale, 5, lab=True),
        "lab/cases.csv": src("cases.csv"),
        "demo/inbox/replies.csv": replies,
        "demo/private.txt": src("private.txt"),
    }


def outputs(locale):
    suffix, content = LOCALES[locale], files(locale)
    packed = io.BytesIO()
    with ZipFile(packed, "w") as archive:
        for name, body in content.items():
            entry = ZipInfo(f"dinner-pack/{name}", (2026, 1, 1, 0, 0, 0))
            entry.compress_type, entry.external_attr = ZIP_DEFLATED, 0o644 << 16
            entry.create_system = 3  # the same bytes on Windows as on Linux and macOS
            # Excel only reads Chinese correctly when a CSV starts with a byte order mark.
            archive.writestr(entry, body.encode("utf-8-sig" if name.endswith(".csv") else "utf-8"))
    pages = {f"B{step}/index{suffix}.html": content[f"B{step}/index.html"].encode() for step in STEPS}
    return {**pages, f"dinner{suffix}.zip": packed.getvalue()}


if __name__ == "__main__":
    stale = []
    for locale in LOCALES:
        for name, body in outputs(locale).items():
            target = KIT / name
            if target.exists() and target.read_bytes() == body:
                continue
            stale.append(str(target.relative_to(ROOT)))
            if "--check" not in sys.argv:
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(body)
    print("\n".join(stale) or "Up to date.")
    sys.exit(bool(stale) and "--check" in sys.argv)
