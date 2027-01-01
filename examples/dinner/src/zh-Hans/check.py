"""核对 notice.txt 和 replies.csv 对不对得上。不改任何文件。

python check.py                      检查这次的回复
python check.py replies-none.csv     换一份回复检查
"""
import csv
import sys
from pathlib import Path

for stream in (sys.stdout, sys.stderr):
    if hasattr(stream, "reconfigure"):
        stream.reconfigure(encoding="utf-8", errors="replace")

MUST = "小安"  # 这次一定要到的人，没有就留空
HERE = Path(__file__).parent
ANSWERS = ("有空", "没空")


def read_replies(path):
    with open(path, encoding="utf-8-sig", newline="") as file:
        rows = [{key.strip(): (value or "").strip() for key, value in row.items() if key} for row in csv.DictReader(file)]
    return {row["名字"]: row for row in rows if row.get("名字")}


def days_of(people):
    """有人填过有空或没空的字段，就是日期。换了日期也不用改程序。"""
    names = next(iter(people.values()), {})
    return [name for name in names if any(row[name] in ANSWERS for row in people.values())]


def best_days(people):
    counts = {day: sum(row[day] == "有空" for row in people.values()) for day in days_of(people)}
    if MUST:
        counts = {day: n for day, n in counts.items() if people.get(MUST, {}).get(day) == "有空"}
    most = max(counts.values(), default=0)
    return {day: n for day, n in counts.items() if n == most and n > 0}


def read_notice(path):
    """同一项写了两次，只看第一次。后面多写一行，也盖不过前面。"""
    items = {}
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        key, found, value = line.partition("：")
        if found:
            items.setdefault(key.strip(), value.strip())
    return items


def check(people, notice):
    """返回每一项的结果：(有没有通过, 说明)。"""
    if not people:
        return [(False, "回复：找不到任何人，请看第一行有没有“名字”")]
    if MUST and MUST not in people:
        return [(False, f"回复：找不到“{MUST}”，请先问组织者。一定要到的人换了，才改 check.py 最上面的 MUST")]
    best = best_days(people)
    if not best:
        return [(False, "日期：没有一天可以约，请先问组织者")]
    day = notice.get("日期", "")
    waiting = {name for name, row in people.items() if not all(row[day] in ANSWERS for day in days_of(people))}
    listed = {name for name in notice.get("还没回", "").split("、") if name and name != "无"}
    people_count = str(best.get(day, max(best.values())))
    wanted = (
        ("日期", day, day if day in best else "或".join(best)),
        ("人数", notice.get("人数", ""), people_count),
        ("还没回", "、".join(sorted(listed)) or "无", "、".join(sorted(waiting)) or "无"),
    )
    return [(got == want, f"{item}：{want}" if got == want else f"{item}：通知写 {got or '无'}，应该是 {want}")
            for item, got, want in wanted]


if __name__ == "__main__":
    replies = HERE / (sys.argv[1] if len(sys.argv) > 1 else "replies.csv")
    try:
        results = check(read_replies(replies), read_notice(HERE / "notice.txt"))
    except (OSError, ValueError, csv.Error) as problem:
        results = [(False, f"文件读不出来：{problem}")]
    failed = sum(not passed for passed, _ in results)
    # 没过或读不出来就用 2 结束，助手的 Hook 才会把消息交还给助手
    out = sys.stderr if failed else sys.stdout
    for passed, message in results:
        print("✓" if passed else "✗", message, file=out)
    print("全部通过" if not failed else f"还有 {failed} 项没过", file=out)
    sys.exit(2 if failed else 0)
