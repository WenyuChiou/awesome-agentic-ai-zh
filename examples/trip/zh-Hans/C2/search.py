"""
翻公告：切成小段，找出意思最接近问题的两段，再照着回答

跑法：
    ollama pull qwen2.5:3b
    ollama pull qwen3-embedding:0.6b
    python search.py "可以带盒饭去星光馆吗？"

照练习 2 写完的 my_search.py 就像这样，卡住时可以对照。
"""

import os
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

MODEL = os.environ.get("MODEL", "qwen2.5:3b")
EMBED_MODEL = os.environ.get("EMBED_MODEL", "qwen3-embedding:0.6b")
RULES = "你是出游小助手，用一句简体中文回答。只看下面的公告。公告没提到，就只回答“公告没写”，不要猜。"


def load_chunks(folder=Path(__file__).parent / "notices"):
    """每个小标题切一段。公告名称留在每一段，才知道讲的是哪一馆。"""
    chunks = []
    for file in sorted(folder.glob("*.md")):
        name, *parts = file.read_text(encoding="utf-8").split("\n## ")
        if not name.startswith("# "):
            sys.exit(f"{file.name} 的第一行要写公告名称，例如 # 星光馆参观公告")
        chunks += [name.strip("# \n") + "｜" + part.strip() for part in parts]
    return chunks


CHUNKS = load_chunks()


def connect():
    from openai import OpenAI

    return OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")


def embed(texts):
    """每段文字换成一串数字。意思越像，数字越接近。"""
    reply = connect().embeddings.create(model=EMBED_MODEL, input=texts)
    return [row.embedding for row in reply.data]


def search(question, top=2, embed=embed):
    """找出最接近问题的几段，最接近的排前面。"""
    asked, *known = embed([question] + CHUNKS)
    scores = [sum(a * b for a, b in zip(asked, one)) for one in known]
    order = sorted(range(len(CHUNKS)), key=lambda i: scores[i], reverse=True)
    return [CHUNKS[i] for i in order[:top]]


def source(chunk):
    """一段公告的第一行就是出处。"""
    return chunk.split("\n")[0]


def prepare(question):
    """这次要给模型看的：规则、找到的公告、你的问题。"""
    found = search(question)
    for chunk in found:
        print("翻到：", source(chunk))
    return [
        {"role": "system", "content": RULES + "\n\n" + "\n\n".join(found)},
        {"role": "user", "content": question},
    ]


def answer(question):
    reply = connect().chat.completions.create(model=MODEL, messages=prepare(question), temperature=0)
    print("回答：", reply.choices[0].message.content)


if __name__ == "__main__":
    question = " ".join(sys.argv[1:]) or "星光馆周日几点开门？"
    print("你问：", question)
    answer(question)
