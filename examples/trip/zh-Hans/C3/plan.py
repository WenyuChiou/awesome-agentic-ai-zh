"""
先列步骤，再照着做，最后问你要不要发出

跑法：
    ollama pull qwen2.5:3b
    ollama pull qwen3-embedding:0.6b
    python plan.py

照练习 2 写完的 my_plan.py 就像这样，卡住时可以对照。
"""

import os
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1] / "C2"))  # 翻公告，直接用 C2 的 search.py
from search import connect, search, source

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

MODEL = os.environ.get("MODEL", "qwen2.5:3b")
QUESTION = "想去星光馆看星星，周六还是周日好？"
OUTBOX = Path(__file__).parent / "outbox.txt"
RAIN = {"周六": 80, "周日": 10}  # 练习用的降雨概率
STEPS = ("翻公告：", "查天气：")  # 只认得这两种步骤
PLANNER = """你负责列计划，先不要回答。一行写一步，只有这两种步骤：
翻公告：哪一馆的什么事
查天气：周六 或 周日

例如“周六还是周日去月河馆拍照好？”的计划是：
翻公告：月河馆拍照
查天气：周六
查天气：周日"""
WRITER = "根据查到的资料，写一条邀请朋友的消息，最多三句。只约天气比较好的那一天，不要提另一天。写出星期几、几点、去哪里、为什么选这天。"


def ask(rules, text):
    """问模型一次：规则放前面，这次的内容放后面。"""
    reply = connect().chat.completions.create(
        model=MODEL, temperature=0,
        messages=[{"role": "system", "content": rules}, {"role": "user", "content": text}],
    )
    return reply.choices[0].message.content


def make_plan(question, ask=ask):
    """请模型列步骤。认不得的那几行不要，最多留 5 步。"""
    lines = [line.strip() for line in ask(PLANNER, question).splitlines()]
    return [line for line in lines if line.startswith(STEPS)][:5]


def do(step, search=search):
    """做一步，由程序动手，不用问模型。"""
    kind, what = step.split("：", 1)
    if kind == "翻公告":
        return search(what, top=1)[0]
    if what not in RAIN:
        return f"{what}：查不到这天的天气"
    return f"{what}：{'很可能' if RAIN[what] >= 50 else '不太会'}下雨，降雨概率 {RAIN[what]}%"


def write(question, notes, ask=ask):
    """步骤都做完了，再请模型写消息。"""
    return ask(WRITER, f"问题：{question}\n\n查到的资料：\n" + "\n".join(notes)).strip()


def send(draft):
    """练习时不真的发。存进 outbox.txt，就当作发出了。"""
    with OUTBOX.open("a", encoding="utf-8") as file:
        file.write(draft + "\n---\n")


if __name__ == "__main__":
    question = " ".join(sys.argv[1:]) or QUESTION
    print("你问：", question)
    plan = make_plan(question)
    for step in plan:
        print("计划：", step)
    notes = []
    for step in plan:
        notes.append(do(step))
        print("查到：", source(notes[-1]))
    draft = write(question, notes)
    print("草稿：", draft)
    if input("要发出吗？(y/n) ").strip().lower() == "y":
        send(draft)
        print("发出了，存在 outbox.txt")
    else:
        print("好，没有发出")
