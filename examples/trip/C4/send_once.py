"""
中斷了再跑一次，每個朋友還是只收到一則

    python send_once.py crash    寄到一半斷電
    python send_once.py          再跑一次，接著寄

照練習 3 寫完的 my_send.py 就像這樣，卡住時可以對照。不會真的寄，只存進 outbox.txt。
"""

import json
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = Path(__file__).parent
OUTBOX, PROGRESS = HERE / "outbox.txt", HERE / "progress.json"
FRIENDS = ["小安", "阿哲", "美玲"]
TEXT = "週日晚上 7 點去星光館看星星吧！"


def read(file):
    return file.read_text(encoding="utf-8") if file.exists() else ""


def send(number, friend):
    """同一個編號只寄一次。真的寄信時，由收件的服務幫你認編號。"""
    if any(line.startswith(f"{number}｜") for line in read(OUTBOX).splitlines()):
        print(f"{friend}：寄過了，跳過")
        return
    with OUTBOX.open("a", encoding="utf-8") as file:
        file.write(f"{number}｜{friend}｜{TEXT}\n")
    print(f"{friend}：寄出了")


def send_all(trip="看星星", crash_at=None):
    done = json.loads(read(PROGRESS) or "[]")
    for friend in FRIENDS:
        number = f"{trip}-{friend}"
        if number in done:
            continue
        send(number, friend)
        if friend == crash_at:
            sys.exit("斷電了！這一則寄了，可是還沒記下來")
        done.append(number)
        beside = PROGRESS.with_suffix(".tmp")  # 先寫到旁邊再換名字，寫到一半斷電也不會壞
        beside.write_text(json.dumps(done, ensure_ascii=False), encoding="utf-8")
        beside.replace(PROGRESS)


if __name__ == "__main__":
    send_all(crash_at="阿哲" if "crash" in sys.argv else None)
    for friend in FRIENDS:
        print(f"{friend}收到 {read(OUTBOX).count(f'｜{friend}｜')} 則")
