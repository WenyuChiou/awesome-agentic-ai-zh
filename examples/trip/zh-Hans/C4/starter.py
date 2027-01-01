"""
C4 考考你的助手：同一组考题，每次改完都重考（本地版，用 Ollama）

跑法：
    ollama pull qwen2.5:3b
    ollama pull qwen3-embedding:0.6b
    python starter.py
    python starter.py "你是出游小助手……"    换一套规则再考一次

还没装 Ollama？先跑 python demo.py，不用模型也看得到怎么批改。
考题在 cases.json，每次的成绩存在 last.json，下次会拿来比。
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
    """跟 C2 一样：规则加上找到的公告，再问模型。"""
    reply = connect().chat.completions.create(
        model=MODEL, temperature=0,
        messages=[{"role": "system", "content": "\n\n".join([rules, *found])}, {"role": "user", "content": question}],
    )
    return reply.choices[0].message.content.strip()


def grade(case, found, reply):
    """结果和过程分开看，才知道要改哪里。返回错在哪里，全对就返回空的。"""
    text = reply.replace(" ", "")
    if case["翻到"] and case["翻到"] not in [source(chunk) for chunk in found]:
        return "翻错段"
    if not any(words.replace(" ", "") in text for words in case["要有"]):
        return "答错"
    return ""


def exam(rules=RULES, answer=answer, search=search, cases=CASES):
    """每一题都考，返回 {问题: 错在哪里}。"""
    results = {}
    for case in cases:
        found = search(case["问题"])
        reply = answer(rules, found, case["问题"])
        wrong = grade(case, found, reply)
        results[case["问题"]] = wrong
        print(f"{'✗ ' + wrong if wrong else '✓'}　{case['问题']}\n　　{reply}")
    print(f"\n{list(results.values()).count('')}/{len(results)} 题通过")
    return results


def compare(results, file=LAST):
    """跟上次比，再把这次存起来。总分一样，错的题可能不一样。"""
    before = json.loads(file.read_text(encoding="utf-8")) if file.exists() else {}
    for question, wrong in results.items():
        if question in before and bool(before[question]) != bool(wrong):
            print(f"跟上次比　{'变差了' if wrong else '变好了'}：{question}")
    file.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")


def main(answer=answer):
    results = exam(" ".join(sys.argv[1:]) or RULES, answer)

    # === 自我验证 ===
    assert len(results) == len(CASES), "有考题重复了，或没有考到"
    assert grade(CASES[0], [], "9 点") == "翻错段", "没翻到公告，猜对也不能算过"

    compare(results)


if __name__ == "__main__":
    main()
