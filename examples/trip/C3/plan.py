"""
先列步驟，再照著做，最後問你要不要送出

跑法：
    ollama pull qwen2.5:3b
    ollama pull qwen3-embedding:0.6b
    python plan.py

照練習 2 寫完的 my_plan.py 就像這樣，卡住時可以對照。
"""

import os
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1] / "C2"))  # 翻公告，直接用 C2 的 search.py
from search import connect, search, source

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

MODEL = os.environ.get("MODEL", "qwen2.5:3b")
QUESTION = "想去星光館看星星，週六還是週日好？"
OUTBOX = Path(__file__).parent / "outbox.txt"
RAIN = {"週六": 80, "週日": 10}  # 練習用的降雨機率
STEPS = ("翻公告：", "查天氣：")  # 只認得這兩種步驟
PLANNER = """你負責列計畫，先不要回答。一行寫一步，只有這兩種步驟：
翻公告：哪一館的什麼事
查天氣：週六 或 週日

例如「週六還是週日去月河館拍照好？」的計畫是：
翻公告：月河館拍照
查天氣：週六
查天氣：週日"""
WRITER = "根據查到的資料，用繁體中文寫一則約朋友的訊息，最多三句。寫出星期幾、幾點、去哪裡、為什麼選這天。只寫資料裡有的事。"


def ask(rules, text):
    """問模型一次：規則放前面，這次的內容放後面。"""
    reply = connect().chat.completions.create(
        model=MODEL, temperature=0,
        messages=[{"role": "system", "content": rules}, {"role": "user", "content": text}],
    )
    return reply.choices[0].message.content


def make_plan(question, ask=ask):
    """請模型列步驟。認不得的那幾行不要，最多留 5 步。"""
    lines = [line.strip() for line in ask(PLANNER, question).splitlines()]
    return [line for line in lines if line.startswith(STEPS)][:5]


def do(step, search=search):
    """做一步，由程式動手，不用問模型。"""
    kind, what = step.split("：", 1)
    if kind == "翻公告":
        return search(what, top=1)[0]
    if what not in RAIN:
        return f"{what}：查不到這天的天氣"
    return f"{what}：{'很可能' if RAIN[what] >= 50 else '不太會'}下雨，降雨機率 {RAIN[what]}%"


def write(question, notes, ask=ask):
    """步驟都做完了，再請模型寫訊息。"""
    return ask(WRITER, f"問題：{question}\n\n查到的資料：\n" + "\n".join(notes)).strip()


def send(draft):
    """練習時不真的寄。存進 outbox.txt，就當作送出了。"""
    with OUTBOX.open("a", encoding="utf-8") as file:
        file.write(draft + "\n---\n")


if __name__ == "__main__":
    question = " ".join(sys.argv[1:]) or QUESTION
    print("你問：", question)
    plan = make_plan(question)
    for step in plan:
        print("計畫：", step)
    notes = []
    for step in plan:
        notes.append(do(step))
        print("查到：", source(notes[-1]))
    draft = write(question, notes)
    print("草稿：", draft)
    if input("要送出嗎？(y/n) ").strip().lower() == "y":
        send(draft)
        print("送出了，存在 outbox.txt")
    else:
        print("好，沒有送出")
