"""
不用模型，也看得到每一步

    python demo.py      翻到公告，照着回答
    python demo.py 2    公告没写票价
    python demo.py 3    记一项偏好，会先问你

“翻到哪几段”和“模型的回复”是事先写好的。公告、检查、问你要不要记，都是真的在跑。
示范记下的偏好放在临时文件夹，结束就删掉。
"""

import json
import sys
import tempfile
from pathlib import Path
from types import SimpleNamespace as Obj

import memory
from search import CHUNKS
from starter import QUESTION, ask


def pages(*titles):
    """假装找到这几段公告。"""
    return lambda question: [chunk for title in titles for chunk in CHUNKS if chunk.startswith(title)]


def wants(name, **args):
    """模型说：请帮我用这个工具。"""
    call = Obj(id="call_0", function=Obj(name=name, arguments=json.dumps(args, ensure_ascii=False)))
    return Obj(content="", tool_calls=[call], model_dump=lambda **_: {"role": "assistant", "content": ""})


def says(text):
    """模型说：这是我的回答。"""
    return Obj(content=text, tool_calls=None)


def after_you_answer():
    """你刚才同意了吗？照实回答。"""
    return says("好，下次只说地铁怎么走。" if memory.load() else "好，这次先不记。")


HOURS, STARS = "星光馆参观公告｜开放时间", "星光馆参观公告｜屋顶星空台"
WAY, FOOD = "星光馆参观公告｜怎么去", "星光馆参观公告｜吃东西"
SCRIPTS = {
    "1": (QUESTION, pages(HOURS, STARS), [says("星光馆周日开放时间是上午 9 点到下午 5 点。")]),
    "2": ("星光馆门票多少钱？", pages(HOURS, FOOD), [says("公告没写")]),
    "3": ("请记住，我都坐地铁。", pages(WAY), [wants("remember", note="都坐地铁"), after_you_answer]),
}


class FakeModel:
    """照稿子回话，用来代替真的模型。"""

    def __init__(self, script):
        self.lines = iter(script)
        self.asked = []  # 每次收到的对话，测试会用到
        self.chat = Obj(completions=self)

    def create(self, messages, **_):
        self.asked.append(list(messages))
        line = next(self.lines)
        return Obj(choices=[Obj(message=line() if callable(line) else line)])


if __name__ == "__main__":
    pick = sys.argv[1] if len(sys.argv) > 1 else "1"
    if pick not in SCRIPTS:
        sys.exit("请填 1、2 或 3，例如 python demo.py 2")
    question, find, script = SCRIPTS[pick]
    print("（这次没有用模型，它的回复是事先写好的）")
    print(f"你问：{question}")
    with tempfile.TemporaryDirectory() as folder:
        memory.FILE = Path(folder) / "demo.json"
        ask(question, FakeModel(script), find)
        if pick == "3":
            print(f"存下来的内容：{memory.load()}")
