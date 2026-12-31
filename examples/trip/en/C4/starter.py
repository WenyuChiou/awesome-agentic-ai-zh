"""
C4 test your assistant: the same questions after every change (local version, Ollama)

Run it:
    ollama pull qwen2.5:3b
    ollama pull qwen3-embedding:0.6b
    python starter.py
    python starter.py "You are a trip assistant..."    test again with other rules

No Ollama yet? Run python demo.py first. It shows the grading without a model.
The questions are in cases.json. Each result is saved in last.json and compared next time.
"""

import json
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1] / "C2"))  # the assistant being tested is the one from C2
from search import MODEL, RULES, connect, search, source

HERE = Path(__file__).parent
CASES = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))
LAST = HERE / "last.json"


def answer(rules, found, question):
    """Same as C2: the rules plus the notices found, then ask the model."""
    reply = connect().chat.completions.create(
        model=MODEL, temperature=0,
        messages=[{"role": "system", "content": "\n\n".join([rules, *found])}, {"role": "user", "content": question}],
    )
    return reply.choices[0].message.content.strip()


def grade(case, found, reply):
    """Looks at the notice and the answer separately, so you know what to change. Returns what went wrong, or nothing if all is well."""
    text = reply.replace(" ", "").lower()
    if case["found in"] and case["found in"] not in [source(chunk) for chunk in found]:
        return "wrong notice"
    if not any(words.replace(" ", "").lower() in text for words in case["must say"]):
        return "wrong answer"
    return ""


def exam(rules=RULES, answer=answer, search=search, cases=CASES):
    """Asks every question. Returns {question: what went wrong}."""
    results = {}
    for case in cases:
        found = search(case["question"])
        reply = answer(rules, found, case["question"])
        wrong = grade(case, found, reply)
        results[case["question"]] = wrong
        print(f"{'✗ ' + wrong if wrong else '✓'}  {case['question']}\n    {reply}")
    print(f"\n{list(results.values()).count('')}/{len(results)} passed")
    return results


def compare(results, file=LAST):
    """Compare with last time, then save this one. The score can be the same while a different question fails."""
    before = json.loads(file.read_text(encoding="utf-8")) if file.exists() else {}
    for question, wrong in results.items():
        if question in before and bool(before[question]) != bool(wrong):
            print(f"Since last time  {'worse' if wrong else 'better'}: {question}")
    file.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")


def main(answer=answer):
    results = exam(" ".join(sys.argv[1:]) or RULES, answer)

    # === Self-check ===
    assert len(results) == len(CASES), "A question is repeated, or was not asked"
    assert grade(CASES[0], [], "9 am") == "wrong notice", "A lucky guess without the notice should not pass"

    compare(results)


if __name__ == "__main__":
    main()
