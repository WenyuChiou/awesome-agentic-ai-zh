"""
不用模型，也看得到每一步

    python demo.py      正常查完
    python demo.py 2    它填了沒有的日子
    python demo.py 3    它一直查，停不下來

「模型」的回覆是事先寫好的。檢查、查天氣、停下來，都是 starter.py 真的在跑。
"""

import json
import sys
from types import SimpleNamespace as Obj

from starter import QUESTION, ask


def wants(*days):
    """模型說：請幫我查這幾天。"""
    calls = [
        Obj(id=f"call_{i}", function=Obj(name="get_weather", arguments=json.dumps({"day": day}, ensure_ascii=False)))
        for i, day in enumerate(days)
    ]
    return Obj(content="", tool_calls=calls, model_dump=lambda **_: {"role": "assistant", "content": ""})


def says(text):
    """模型說：這是我的回答。"""
    return Obj(content=text, tool_calls=None)


SCRIPTS = {
    "1": (QUESTION, [wants("週六", "週日"), says("週日。降雨機率只有 10%，週六有 80%。")]),
    "2": ("週五適合出門嗎？", [wants("週五"), says("我只查得到週六和週日，沒有週五的天氣。")]),
    "3": (QUESTION, [wants("週六")] * 99),
}


class FakeModel:
    """照稿子回話，用來代替真的模型。"""

    def __init__(self, script):
        self.lines = iter(script)
        self.asked = []  # 每次收到的對話，測試會用到
        self.chat = Obj(completions=self)

    def create(self, messages, **_):
        self.asked.append(list(messages))
        return Obj(choices=[Obj(message=next(self.lines))])


if __name__ == "__main__":
    pick = sys.argv[1] if len(sys.argv) > 1 else "1"
    if pick not in SCRIPTS:
        sys.exit("請填 1、2 或 3，例如 python demo.py 2")
    question, script = SCRIPTS[pick]
    print("（這次沒有用模型，它的回覆是事先寫好的）")
    print(f"你問：{question}")
    ask(question, FakeModel(script))
