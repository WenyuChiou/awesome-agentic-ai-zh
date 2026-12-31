"""
Stop halfway, run it again, and every friend still gets one message

    python send_once.py crash    the power goes out halfway
    python send_once.py          run it again and it carries on

Your my_send.py looks like this after exercise 3. Compare when you are stuck. Nothing is really sent, it only saves to outbox.txt.
"""

import json
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = Path(__file__).parent
OUTBOX, PROGRESS = HERE / "outbox.txt", HERE / "progress.json"
FRIENDS = ["Ann", "Leo", "Mia"]
TEXT = "Let's go stargazing at Starlight Hall on Sunday at 7 pm!"


def read(file):
    return file.read_text(encoding="utf-8") if file.exists() else ""


def send(number, friend):
    """Sends each number only once. With real email, the service that takes your message checks the number for you."""
    if any(line.startswith(f"{number} | ") for line in read(OUTBOX).splitlines()):
        print(f"{friend}: already sent, skipped")
        return
    with OUTBOX.open("a", encoding="utf-8") as file:
        file.write(f"{number} | {friend} | {TEXT}\n")
    print(f"{friend}: sent")


def send_all(trip="stars", crash_at=None):
    done = json.loads(read(PROGRESS) or "[]")
    for friend in FRIENDS:
        number = f"{trip}-{friend}"
        if number in done:
            continue
        send(number, friend)
        if friend == crash_at:
            sys.exit("Power cut! This one was sent, but not written down yet")
        done.append(number)
        beside = PROGRESS.with_suffix(".tmp")  # write beside it, then rename, so a power cut cannot leave half a file
        beside.write_text(json.dumps(done, ensure_ascii=False), encoding="utf-8")
        beside.replace(PROGRESS)


if __name__ == "__main__":
    send_all(crash_at="Leo" if "crash" in sys.argv else None)
    for friend in FRIENDS:
        print(f"{friend} got {read(OUTBOX).count(f' | {friend} | ')}")
