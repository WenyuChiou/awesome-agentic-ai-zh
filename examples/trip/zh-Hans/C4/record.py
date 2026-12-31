"""
把每一步记下来，出错时看得到是哪一步

    python record.py          跑一趟，每一步记一行
    python record.py show     只看记录

照练习 2 写完的 my_record.py 就像这样，卡住时可以对照。记录存在 record.jsonl。
"""

import json
import sys
import time
from datetime import datetime
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[1]
sys.path += [str(ROOT / "C3"), str(ROOT / "C2")]  # 用 C3 的小助手

FILE = Path(__file__).parent / "record.jsonl"


def record(trip, name, function, *args):
    """做一步，记一行：哪一趟、哪一步、花几秒、结果或错误。"""
    start = time.perf_counter()
    line = {"哪一趟": trip, "步骤": name}
    try:
        result = function(*args)
        line["结果"] = result
        return result
    except Exception as problem:
        line["错误"] = f"{type(problem).__name__}：{problem}"
        raise
    finally:
        line["秒"] = round(time.perf_counter() - start, 1)
        with FILE.open("a", encoding="utf-8") as file:
            file.write(json.dumps(line, ensure_ascii=False) + "\n")


def show():
    """打印最后一趟。"""
    lines = [json.loads(line) for line in FILE.read_text(encoding="utf-8").splitlines()]
    for line in lines:
        if line["哪一趟"] == lines[-1]["哪一趟"]:
            result = str(line.get("错误") or line["结果"]).replace("\n\n", "　")
            print(f"{line['秒']:>5} 秒　{line['步骤']}　→　{result}")


if __name__ == "__main__":
    if sys.argv[1:] != ["show"]:
        from plan import QUESTION, do, make_plan, write

        trip = datetime.now().strftime("%m-%d %H:%M:%S")
        notes = [record(trip, step, do, step) for step in record(trip, "列计划", make_plan, QUESTION)]
        record(trip, "写草稿", write, QUESTION, notes)
    if not FILE.exists():
        sys.exit("还没有记录。先运行 python record.py")
    show()
