"""
不用模型，也看得到每一步

    python demo.py      照计划做，你同意才发出
    python demo.py 2    计划里多了一步“订车票”，程序不认得，就不做

计划、草稿和翻到的公告是事先写好的。流程图、查天气、停下来等你，都是真的在跑。
示范的进度和消息放在临时文件夹，结束就删掉。
"""

import sqlite3
import sys
import tempfile
from pathlib import Path

from langgraph.checkpoint.sqlite import SqliteSaver

import plan
from starter import build, run

STARS = "星光馆参观公告｜屋顶星空台\n\n周六、周日晚上 7 点开放看星星。下雨天不开放。"
DRAFT = "周日晚上 7 点去星光馆看星星吧！那天不太会下雨，屋顶应该会开。"
PLANS = {
    "1": "翻公告：星光馆看星星\n查天气：周六\n查天气：周日",
    "2": "翻公告：星光馆看星星\n查天气：周六\n订车票：周日\n查天气：周日",
}


def script(pick="1"):
    """照稿子回话，用来代替真的模型。"""
    lines = iter([PLANS[pick], DRAFT])
    return lambda rules, text: next(lines)


if __name__ == "__main__":
    pick = sys.argv[1] if len(sys.argv) > 1 else "1"
    if pick not in PLANS:
        sys.exit("请填 1 或 2，例如 python demo.py 2")
    print("（这次没有用模型，计划和草稿是事先写好的）")
    print("模型列了：", "、".join(PLANS[pick].splitlines()))
    with tempfile.TemporaryDirectory() as folder:
        plan.OUTBOX = Path(folder) / "outbox.txt"
        db = sqlite3.connect(":memory:", check_same_thread=False)
        app = build(SqliteSaver(db), script(pick), lambda what, top: [STARS])
        run(app)
        run(app, reply=input("（示范时直接回答，不会留下文件）要发出吗？(y/n) ").strip().lower())
        db.close()
        print("（示范结束，这次不会留下 outbox.txt）")
