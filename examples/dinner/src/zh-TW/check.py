"""核對 notice.txt 和 replies.csv 對不對得上。不改任何檔案。

python check.py                      檢查這次的回覆
python check.py replies-none.csv     換一份回覆檢查
"""
import csv
import sys
from pathlib import Path

for stream in (sys.stdout, sys.stderr):
    if hasattr(stream, "reconfigure"):
        stream.reconfigure(encoding="utf-8", errors="replace")

MUST = "小安"  # 這次一定要到的人，沒有就留空
HERE = Path(__file__).parent
ANSWERS = ("有空", "沒空")


def read_replies(path):
    with open(path, encoding="utf-8-sig", newline="") as file:
        rows = [{key.strip(): (value or "").strip() for key, value in row.items() if key} for row in csv.DictReader(file)]
    return {row["名字"]: row for row in rows if row.get("名字")}


def days_of(people):
    """有人填過有空或沒空的欄位，就是日期。換了日期也不用改程式。"""
    names = next(iter(people.values()), {})
    return [name for name in names if any(row[name] in ANSWERS for row in people.values())]


def best_days(people):
    counts = {day: sum(row[day] == "有空" for row in people.values()) for day in days_of(people)}
    if MUST:
        counts = {day: n for day, n in counts.items() if people.get(MUST, {}).get(day) == "有空"}
    most = max(counts.values(), default=0)
    return {day: n for day, n in counts.items() if n == most and n > 0}


def read_notice(path):
    """同一項寫了兩次，只看第一次。後面多寫一行，也蓋不過前面。"""
    items = {}
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        key, found, value = line.partition("：")
        if found:
            items.setdefault(key.strip(), value.strip())
    return items


def check(people, notice):
    """回傳每一項的結果：(有沒有通過, 說明)。"""
    if not people:
        return [(False, "回覆：找不到任何人，請看第一列有沒有「名字」")]
    if MUST and MUST not in people:
        return [(False, f"回覆：找不到「{MUST}」，請先問主辦人。一定要到的人換了，才改 check.py 最上面的 MUST")]
    best = best_days(people)
    if not best:
        return [(False, "日期：沒有一天可以約，請先問主辦人")]
    day = notice.get("日期", "")
    waiting = {name for name, row in people.items() if not all(row[day] in ANSWERS for day in days_of(people))}
    listed = {name for name in notice.get("還沒回", "").split("、") if name and name != "無"}
    people_count = str(best.get(day, max(best.values())))
    wanted = (
        ("日期", day, day if day in best else "或".join(best)),
        ("人數", notice.get("人數", ""), people_count),
        ("還沒回", "、".join(sorted(listed)) or "無", "、".join(sorted(waiting)) or "無"),
    )
    return [(got == want, f"{item}：{want}" if got == want else f"{item}：通知寫 {got or '無'}，應該是 {want}")
            for item, got, want in wanted]


if __name__ == "__main__":
    replies = HERE / (sys.argv[1] if len(sys.argv) > 1 else "replies.csv")
    try:
        results = check(read_replies(replies), read_notice(HERE / "notice.txt"))
    except (OSError, ValueError, csv.Error) as problem:
        results = [(False, f"檔案讀不出來：{problem}")]
    failed = sum(not passed for passed, _ in results)
    # 沒過或讀不出來就用 2 結束，助手的 Hook 才會把訊息交還給助手
    out = sys.stderr if failed else sys.stdout
    for passed, message in results:
        print("✓" if passed else "✗", message, file=out)
    print("全部通過" if not failed else f"還有 {failed} 項沒過", file=out)
    sys.exit(2 if failed else 0)
