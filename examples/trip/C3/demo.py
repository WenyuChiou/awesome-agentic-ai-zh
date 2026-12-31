"""
不用模型，也看得到每一步

    python demo.py      照計畫做，你同意才送出
    python demo.py 2    計畫裡多了一步「訂車票」，程式不認得，就不做

計畫、草稿和翻到的公告是事先寫好的。流程圖、查天氣、停下來等你，都是真的在跑。
示範的進度和訊息放在暫存資料夾，結束就刪掉。
"""

import sqlite3
import sys
import tempfile
from pathlib import Path

from langgraph.checkpoint.sqlite import SqliteSaver

import plan
from starter import build, run

STARS = "星光館參觀公告｜屋頂星空台\n\n週六、週日晚上 7 點開放看星星。下雨天不開放。"
DRAFT = "週日晚上 7 點去星光館看星星吧！那天不太會下雨，屋頂應該會開。"
PLANS = {
    "1": "翻公告：星光館看星星\n查天氣：週六\n查天氣：週日",
    "2": "翻公告：星光館看星星\n查天氣：週六\n訂車票：週日\n查天氣：週日",
}


def script(pick="1"):
    """照稿子回話，用來代替真的模型。"""
    lines = iter([PLANS[pick], DRAFT])
    return lambda rules, text: next(lines)


if __name__ == "__main__":
    pick = sys.argv[1] if len(sys.argv) > 1 else "1"
    if pick not in PLANS:
        sys.exit("請填 1 或 2，例如 python demo.py 2")
    print("（這次沒有用模型，計畫和草稿是事先寫好的）")
    print("模型列了：", "、".join(PLANS[pick].splitlines()))
    with tempfile.TemporaryDirectory() as folder:
        plan.OUTBOX = Path(folder) / "outbox.txt"
        db = sqlite3.connect(":memory:", check_same_thread=False)
        app = build(SqliteSaver(db), script(pick), lambda what, top: [STARS])
        run(app)
        run(app, reply=input("（示範時直接回答，不會留下檔案）要送出嗎？(y/n) ").strip().lower())
        db.close()
        print("（示範結束，這次不會留下 outbox.txt）")
