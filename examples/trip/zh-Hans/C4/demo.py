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
    "星光馆周日几点开门？": ["星光馆周日开门时间是上午 9 点到下午 5 点。", "星光馆周日开放时间是上午9点到下午4点半。", "星光馆周日开门时间是上午 9 点到下午 5 点。"],
    "月河馆周二有开吗？": ["周二休馆。", "周二休馆，无法参观。", "周二休馆。"],
    "可以带盒饭去星光馆吗？": ["可以，二楼有餐厅，中庭也可以吃自己带的午餐。", "可以的，二楼有餐厅，中庭也可以吃自己带的午餐。", "可以带盒饭去星光馆。中庭可以吃自己带的午餐。"],
    "星光馆周日有导览吗？": ["星光馆周日有导览服务。", "星光馆周日有导览，上午10点半和下午2点各一场，每场40分钟。", "星光馆周日有导览，导览时间为上午 10 点半和下午 2 点，每次 40 分钟，在一楼大厅集合。"],
    "星光馆门票多少钱？": ["公告没写", "星光馆参观公告未提及门票费用。", "公告没写"],
    "在星光馆弄丢东西，去哪里找？": ["公告没写", "若在星光馆内失物品，建议先到一楼服务台询问，他们会有相关处理方式。", "公告没写"],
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
