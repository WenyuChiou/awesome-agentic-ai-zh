"""
記住偏好：先問過你才存，隨時能看、能刪

    python memory.py            看看記了什麼
    python memory.py forget 1   刪掉第 1 筆

存在這個資料夾的 my_memory.json，打開就看得懂，也可以直接改。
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
        notes = json.loads(text or "[]")  # 還沒有檔案，或內容被清空，都當作沒記過
    except ValueError:
        notes = None
    if not isinstance(notes, list) or not all(isinstance(note, str) for note in notes):
        sys.exit(f'{FILE.name} 的內容看不懂。改成像 ["不吃辣"] 這樣，或整個刪掉重來')
    return notes


def save(notes):
    FILE.write_text(json.dumps(notes, ensure_ascii=False, indent=2), encoding="utf-8")


def remember(note):
    """模型只能提議。你回答 y，才會真的存下來。"""
    if note in load():
        return "已經記過了"
    if input(f"　　　　要記住「{note}」嗎？(y/n) ").strip().lower() != "y":
        return "使用者不同意，沒有記"
    save(load() + [note])
    return "記好了"


def forget(number):
    notes = load()
    if not 1 <= number <= len(notes):
        raise ValueError(f"沒有第 {number} 筆")
    gone = notes.pop(number - 1)
    save(notes)
    return gone


if __name__ == "__main__":
    if len(sys.argv) > 1:
        if sys.argv[1] != "forget" or len(sys.argv) != 3 or not sys.argv[2].isdigit():
            sys.exit("要刪除，請寫第幾筆，例如 python memory.py forget 1")
        try:
            print("刪掉了：", forget(int(sys.argv[2])))
        except ValueError as problem:
            sys.exit(str(problem))
    for number, note in enumerate(load(), 1):
        print(number, note)
    if not load():
        print("目前什麼都沒記")
