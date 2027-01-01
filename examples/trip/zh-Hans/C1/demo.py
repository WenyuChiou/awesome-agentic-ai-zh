"""
不用模型，也看得到每一步

    python demo.py      正常查完
    python demo.py 2    它填了没有的日子
    python demo.py 3    它一直查，停不下来

“模型”的回复是事先写好的。检查、查天气、停下来，都是 starter.py 真的在跑。
"""

import json
import sys
from types import SimpleNamespace as Obj

from starter import QUESTION, ask


def wants(*days):
    """模型说：请帮我查这几天。"""
    calls = [
        Obj(id=f"call_{i}", function=Obj(name="get_weather", arguments=json.dumps({"day": day}, ensure_ascii=False)))
        for i, day in enumerate(days)
    ]
    return Obj(content="", tool_calls=calls, model_dump=lambda **_: {"role": "assistant", "content": ""})


def says(text):
    """模型说：这是我的回答。"""
    return Obj(content=text, tool_calls=None)


SCRIPTS = {
    "1": (QUESTION, [wants("周六", "周日"), says("周日。降雨概率只有 10%，周六有 80%。")]),
    "2": ("周五适合出门吗？", [wants("周五"), says("我只查得到周六和周日，没有周五的天气。")]),
    "3": (QUESTION, [wants("周六")] * 99),
}


class FakeModel:
    """照稿子回话，用来代替真的模型。"""

    def __init__(self, script):
        self.lines = iter(script)
        self.asked = []  # 每次收到的对话，测试会用到
        self.chat = Obj(completions=self)

    def create(self, messages, **_):
        self.asked.append(list(messages))
        return Obj(choices=[Obj(message=next(self.lines))])


if __name__ == "__main__":
    pick = sys.argv[1] if len(sys.argv) > 1 else "1"
    if pick not in SCRIPTS:
        sys.exit("请填 1、2 或 3，例如 python demo.py 2")
    question, script = SCRIPTS[pick]
    print("（这次没有用模型，它的回复是事先写好的）")
    print(f"你问：{question}")
    ask(question, FakeModel(script))
