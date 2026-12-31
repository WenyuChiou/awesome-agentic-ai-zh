"""
中断了再跑一次，每个朋友还是只收到一条

    python send_once.py crash    发到一半断电
    python send_once.py          再跑一次，接着发

照练习 3 写完的 my_send.py 就像这样，卡住时可以对照。不会真的发，只存进 outbox.txt。
"""

import json
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = Path(__file__).parent
OUTBOX, PROGRESS = HERE / "outbox.txt", HERE / "progress.json"
FRIENDS = ["小安", "阿哲", "美玲"]
TEXT = "周日晚上 7 点去星光馆看星星吧！"


def read(file):
    return file.read_text(encoding="utf-8") if file.exists() else ""


def send(number, friend):
    """同一个编号只发一次。真的发邮件时，由收邮件的服务帮你认编号。"""
    if any(line.startswith(f"{number}｜") for line in read(OUTBOX).splitlines()):
        print(f"{friend}：发过了，跳过")
        return
    with OUTBOX.open("a", encoding="utf-8") as file:
        file.write(f"{number}｜{friend}｜{TEXT}\n")
    print(f"{friend}：发出了")


def send_all(trip="看星星", crash_at=None):
    done = json.loads(read(PROGRESS) or "[]")
    for friend in FRIENDS:
        number = f"{trip}-{friend}"
        if number in done:
            continue
        send(number, friend)
        if friend == crash_at:
            sys.exit("断电了！这一条发了，可是还没记下来")
        done.append(number)
        beside = PROGRESS.with_suffix(".tmp")  # 先写到旁边再换名字，写到一半断电也不会坏
        beside.write_text(json.dumps(done, ensure_ascii=False), encoding="utf-8")
        beside.replace(PROGRESS)


if __name__ == "__main__":
    send_all(crash_at="阿哲" if "crash" in sys.argv else None)
    for friend in FRIENDS:
        print(f"{friend}收到 {read(OUTBOX).count(f'｜{friend}｜')} 条")
