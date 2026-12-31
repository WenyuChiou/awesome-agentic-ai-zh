"""
记住偏好：先问过你才存，随时能看、能删

    python memory.py            看看记了什么
    python memory.py forget 1   删掉第 1 条

存在这个文件夹的 my_memory.json，打开就看得懂，也可以直接改。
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
        notes = json.loads(text or "[]")  # 还没有文件，或内容被清空，都当作没记过
    except ValueError:
        notes = None
    if not isinstance(notes, list) or not all(isinstance(note, str) for note in notes):
        sys.exit(f'{FILE.name} 的内容看不懂。改成像 ["不吃辣"] 这样，或整个删掉重来')
    return notes


def save(notes):
    FILE.write_text(json.dumps(notes, ensure_ascii=False, indent=2), encoding="utf-8")


def remember(note):
    """模型只能提议。你回答 y，才会真的存下来。"""
    if note in load():
        return "已经记过了"
    if input(f"　　　　要记住“{note}”吗？(y/n) ").strip().lower() != "y":
        return "用户不同意，没有记"
    save(load() + [note])
    return "记好了"


def forget(number):
    notes = load()
    if not 1 <= number <= len(notes):
        raise ValueError(f"没有第 {number} 条")
    gone = notes.pop(number - 1)
    save(notes)
    return gone


if __name__ == "__main__":
    if len(sys.argv) > 1:
        if sys.argv[1] != "forget" or len(sys.argv) != 3 or not sys.argv[2].isdigit():
            sys.exit("要删除，请写第几条，例如 python memory.py forget 1")
        try:
            print("删掉了：", forget(int(sys.argv[2])))
        except ValueError as problem:
            sys.exit(str(problem))
    for number, note in enumerate(load(), 1):
        print(number, note)
    if not load():
        print("目前什么都没记")
