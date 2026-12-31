"""
写完自己检查，没过就重写，最多三次

跑法：python loop.py

B、C 共用那一页的练习，写完就像这样。资料先固定，比较好看出草稿改了什么。
"""

from plan import QUESTION, ask, do, write

PLAN = ["翻公告：星光馆看星星", "查天气：周六", "查天气：周日"]
MUST = ["周日晚上 7 点", "星光馆"]  # 消息一定要写到的
MAX_TRIES = 3


def check(draft):
    """由程序检查，不问模型“你写对了吗”。返回还没写到的。"""
    text = draft.replace(" ", "")
    return [words for words in MUST if words.replace(" ", "") not in text]


def write_until_ok(notes, ask=ask):
    """通过就停，试满三次也停。返回（草稿, 有没有通过）。"""
    extra = []
    for number in range(1, MAX_TRIES + 1):
        draft = write(QUESTION, notes + extra, ask)
        print(f"第 {number} 次：{draft}")
        missing = check(draft)
        if not missing:
            print("通过，停")
            return draft, True
        print("没写到：", "、".join(missing))
        extra = [f"\n上次的草稿：{draft}\n没写到“{'”和“'.join(missing)}”，请补上，重写整条消息。"]
    print("试满了，停下来给你看")
    return draft, False


if __name__ == "__main__":
    notes = [do(step) for step in PLAN]
    print("查到：\n" + "\n".join(notes))
    write_until_ok(notes)
