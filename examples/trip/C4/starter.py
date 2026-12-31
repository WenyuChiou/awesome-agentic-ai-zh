"""
C4 考考你的助手：同一組考題，每次改完都重考（本機版，用 Ollama）

跑法：
    ollama pull qwen2.5:3b
    ollama pull qwen3-embedding:0.6b
    python starter.py
    python starter.py "你是出遊小助手……"    換一套規則再考一次

還沒裝 Ollama？先跑 python demo.py，不用模型也看得到怎麼批改。
考題在 cases.json，每次的成績存在 last.json，下次會拿來比。
"""

import json
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1] / "C2"))  # 考的就是 C2 的助手
from search import MODEL, RULES, connect, search, source

HERE = Path(__file__).parent
CASES = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))
LAST = HERE / "last.json"


def answer(rules, found, question):
    """跟 C2 一樣：規則加上找到的公告，再問模型。"""
    reply = connect().chat.completions.create(
        model=MODEL, temperature=0,
        messages=[{"role": "system", "content": "\n\n".join([rules, *found])}, {"role": "user", "content": question}],
    )
    return reply.choices[0].message.content.strip()


def grade(case, found, reply):
    """結果和過程分開看，才知道要改哪裡。回傳錯在哪裡，全對就回傳空的。"""
    text = reply.replace(" ", "")
    if case["翻到"] and case["翻到"] not in [source(chunk) for chunk in found]:
        return "翻錯段"
    if not any(words.replace(" ", "") in text for words in case["要有"]):
        return "答錯"
    return ""


def exam(rules=RULES, answer=answer, search=search, cases=CASES):
    """每一題都考，回傳 {問題: 錯在哪裡}。"""
    results = {}
    for case in cases:
        found = search(case["問題"])
        reply = answer(rules, found, case["問題"])
        wrong = grade(case, found, reply)
        results[case["問題"]] = wrong
        print(f"{'✗ ' + wrong if wrong else '✓'}　{case['問題']}\n　　{reply}")
    print(f"\n{list(results.values()).count('')}/{len(results)} 題通過")
    return results


def compare(results, file=LAST):
    """跟上次比，再把這次存起來。總分一樣，錯的題可能不一樣。"""
    before = json.loads(file.read_text(encoding="utf-8")) if file.exists() else {}
    for question, wrong in results.items():
        if question in before and bool(before[question]) != bool(wrong):
            print(f"跟上次比　{'變差了' if wrong else '變好了'}：{question}")
    file.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")


def main(answer=answer):
    results = exam(" ".join(sys.argv[1:]) or RULES, answer)

    # === 自我驗證 ===
    assert len(results) == len(CASES), "有考題重複了，或沒有考到"
    assert grade(CASES[0], [], "9 點") == "翻錯段", "沒翻到公告，猜對也不能算過"

    compare(results)


if __name__ == "__main__":
    main()
