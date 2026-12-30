"""
寫完自己檢查，沒過就重寫，最多三次

跑法：python loop.py

B、C 共用那一頁的練習，寫完就像這樣。資料先固定，比較好看出草稿改了什麼。
"""

from plan import QUESTION, ask, do, write

PLAN = ["翻公告：星光館看星星", "查天氣：週六", "查天氣：週日"]
MUST = ["週日晚上 7 點", "星光館"]  # 訊息一定要寫到的
MAX_TRIES = 3


def check(draft):
    """由程式檢查，不問模型「你寫對了嗎」。回傳還沒寫到的。"""
    text = draft.replace(" ", "")
    return [words for words in MUST if words.replace(" ", "") not in text]


def write_until_ok(notes, ask=ask):
    """通過就停，試滿三次也停。回傳（草稿, 有沒有通過）。"""
    extra = []
    for number in range(1, MAX_TRIES + 1):
        draft = write(QUESTION, notes + extra, ask)
        print(f"第 {number} 次：{draft}")
        missing = check(draft)
        if not missing:
            print("通過，停")
            return draft, True
        print("沒寫到：", "、".join(missing))
        extra = [f"\n上次的草稿：{draft}\n沒寫到「{'」和「'.join(missing)}」，請補上，重寫整則訊息。"]
    print("試滿了，停下來給你看")
    return draft, False


if __name__ == "__main__":
    notes = [do(step) for step in PLAN]
    print("查到：\n" + "\n".join(notes))
    write_until_ok(notes)
