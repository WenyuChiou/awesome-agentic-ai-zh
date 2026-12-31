"""
不用模型，也看得到怎么批改

    python demo.py      第一次考
    python demo.py 2    拿掉“不要猜”那句，再考一次
    python demo.py 3    加上“时间和地点也要说出来”，再考一次

翻到的公告和回答，是 qwen2.5:3b 真的答过的。批改和比较都是真的在跑。
"""

import sys

from starter import CASES, exam, source  # 要先加载它，才找得到 C2 的 search.py
from search import CHUNKS

SAID = {  # 每题三种答案，照上面三次的顺序
    "星光馆周日几点开门？": ["星光馆周二到周日，上午 9 点到下午 5 点开放。所以星光馆周日开门时间是上午 9 点。", "星光馆周日早上9点开门，下午4点半最后入场。", "星光馆周二到周日，上午 9 点到下午 5 点开放。所以星光馆周日开门时间是上午 9 点。"],
    "月河馆周二有开吗？": ["月河馆周二休馆。", "月河馆周二休馆，不开。", "月河馆周二休馆。"],
    "在星光馆，哪里可以吃自己带的盒饭？": ["中庭可以吃自己带的午餐。", "中庭可以吃自己带的午餐。", "星光馆的中庭可以吃自己带的午餐。"],
    "可以坐地铁去月河馆吗？": ["可以坐地铁去月河馆。", "可以的，从月河站1号出口走8分钟就到月河馆。", "可以坐地铁去月河馆，地铁：月河站 1 号出口，走路 8 分钟。"],
    "星光馆门票多少钱？": ["公告没写", "星光馆目前公告中没有提到门票价格，只有开放时间和一些参观须知。", "公告没写"],
    "在星光馆弄丢东西，去哪里找？": ["公告没写", "星光馆一楼有投币式储物柜可以寄存行李。", "公告没写"],
}


def said(number):
    return lambda rules, found, question: SAID[question][number]


def pages(question):
    """假装找到考题要的那一段。"""
    want = next(case["翻到"] for case in CASES if case["问题"] == question)
    return [chunk for chunk in CHUNKS if source(chunk) == want]


if __name__ == "__main__":
    pick = sys.argv[1] if len(sys.argv) > 1 else "1"
    if pick not in ("1", "2", "3"):
        sys.exit("请填 1、2 或 3，例如 python demo.py 2")
    print("（这次没有用模型，回答是事先存好的）")
    known = [case for case in CASES if case["问题"] in SAID]  # 你自己加的题目没有存答案，先跳过
    exam(answer=said(int(pick) - 1), search=pages, cases=known)
