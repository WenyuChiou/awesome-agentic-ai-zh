"""
不用模型，也看得到每一步

    python demo.py      翻到公告，照著回答
    python demo.py 2    公告沒寫票價
    python demo.py 3    記一項偏好，會先問你

「翻到哪幾段」和「模型的回覆」是事先寫好的。公告、檢查、問你要不要記，都是真的在跑。
示範記下的偏好放在暫存資料夾，結束就刪掉。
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
    """假裝找到這幾段公告。"""
    return lambda question: [chunk for title in titles for chunk in CHUNKS if chunk.startswith(title)]


def wants(name, **args):
    """模型說：請幫我用這個工具。"""
    call = Obj(id="call_0", function=Obj(name=name, arguments=json.dumps(args, ensure_ascii=False)))
    return Obj(content="", tool_calls=[call], model_dump=lambda **_: {"role": "assistant", "content": ""})


def says(text):
    """模型說：這是我的回答。"""
    return Obj(content=text, tool_calls=None)


def after_you_answer():
    """你剛才同意了嗎？照實回答。"""
    return says("好，下次只說捷運怎麼走。" if memory.load() else "好，這次先不記。")


HOURS, STARS = "星光館參觀公告｜開放時間", "星光館參觀公告｜屋頂星空台"
WAY, FOOD = "星光館參觀公告｜怎麼去", "星光館參觀公告｜吃東西"
SCRIPTS = {
    "1": (QUESTION, pages(HOURS, STARS), [says("星光館週日開放時間是上午 9 點到下午 5 點。")]),
    "2": ("星光館門票多少錢？", pages(HOURS, FOOD), [says("公告沒寫")]),
    "3": ("請記住，我都搭捷運。", pages(WAY), [wants("remember", note="都搭捷運"), after_you_answer]),
}


class FakeModel:
    """照稿子回話，用來代替真的模型。"""

    def __init__(self, script):
        self.lines = iter(script)
        self.asked = []  # 每次收到的對話，測試會用到
        self.chat = Obj(completions=self)

    def create(self, messages, **_):
        self.asked.append(list(messages))
        line = next(self.lines)
        return Obj(choices=[Obj(message=line() if callable(line) else line)])


if __name__ == "__main__":
    pick = sys.argv[1] if len(sys.argv) > 1 else "1"
    if pick not in SCRIPTS:
        sys.exit("請填 1、2 或 3，例如 python demo.py 2")
    question, find, script = SCRIPTS[pick]
    print("（這次沒有用模型，它的回覆是事先寫好的）")
    print(f"你問：{question}")
    with tempfile.TemporaryDirectory() as folder:
        memory.FILE = Path(folder) / "demo.json"
        ask(question, FakeModel(script), find)
        if pick == "3":
            print(f"存下來的內容：{memory.load()}")
