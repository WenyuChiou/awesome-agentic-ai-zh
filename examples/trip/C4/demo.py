"""
不用模型，也看得到怎麼批改

    python demo.py      第一次考
    python demo.py 2    拿掉「不要猜」那句，再考一次
    python demo.py 3    加上「時間和地點也要說出來」，再考一次

翻到的公告和回答，是 qwen2.5:3b 真的答過的。批改和比較都是真的在跑。
"""

import sys

from starter import CASES, exam, source  # 要先載入它，才找得到 C2 的 search.py
from search import CHUNKS

SAID = {  # 每題三種答案，照上面三次的順序
    "星光館週日幾點開門？": ["星光館週日開門時間是上午 9 點到下午 5 點。", "星光館週日開放時間是上午9點到下午4點半。", "星光館週日開門時間是上午 9 點到下午 5 點。"],
    "月河館週二有開嗎？": ["週二休館。", "週二休館，無法參觀。", "週二休館。"],
    "可以帶便當去星光館嗎？": ["可以，二樓有餐廳，中庭也可以吃自己帶的午餐。", "可以的，二樓有餐廳，中庭也可以吃自己帶的午餐。", "可以帶便當去星光館。中庭可以吃自己帶的午餐。"],
    "星光館週日有導覽嗎？": ["星光館週日有導覽服務。", "星光館週日有導覽，上午10點半和下午2點各一場，每場40分鐘。", "星光館週日有導覽，導覽時間為上午 10 點半和下午 2 點，每次 40 分鐘，在一樓大廳集合。"],
    "星光館門票多少錢？": ["公告沒寫", "星光館參觀公告未提及門票費用。", "公告沒寫"],
    "在星光館弄丟東西，去哪裡找？": ["公告沒寫", "若在星光館內遺失物品，建議先到一樓服務台詢問，他們會有相關處理方式。", "公告沒寫"],
}


def said(number):
    return lambda rules, found, question: SAID[question][number]


def pages(question):
    """假裝找到考題要的那一段。"""
    want = next(case["翻到"] for case in CASES if case["問題"] == question)
    return [chunk for chunk in CHUNKS if source(chunk) == want]


if __name__ == "__main__":
    pick = sys.argv[1] if len(sys.argv) > 1 else "1"
    if pick not in ("1", "2", "3"):
        sys.exit("請填 1、2 或 3，例如 python demo.py 2")
    print("（這次沒有用模型，回答是事先存好的）")
    known = [case for case in CASES if case["問題"] in SAID]  # 你自己加的題目沒有存答案，先跳過
    exam(answer=said(int(pick) - 1), search=pages, cases=known)
