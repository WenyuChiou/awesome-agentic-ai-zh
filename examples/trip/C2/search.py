"""
翻公告：切成小段，找出意思最接近問題的兩段，再照著回答

跑法：
    ollama pull qwen2.5:3b
    ollama pull qwen3-embedding:0.6b
    python search.py "可以帶便當去星光館嗎？"

照練習 2 寫完的 my_search.py 就像這樣，卡住時可以對照。
"""

import os
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

MODEL = os.environ.get("MODEL", "qwen2.5:3b")
EMBED_MODEL = os.environ.get("EMBED_MODEL", "qwen3-embedding:0.6b")
RULES = "你是出遊小助手，用一句繁體中文回答。只看下面的公告。公告沒提到，就只回答「公告沒寫」，不要猜。"


def load_chunks(folder=Path(__file__).parent / "notices"):
    """每個小標題切一段。公告名稱留在每一段，才知道講的是哪一館。"""
    chunks = []
    for file in sorted(folder.glob("*.md")):
        name, *parts = file.read_text(encoding="utf-8").split("\n## ")
        if not name.startswith("# "):
            sys.exit(f"{file.name} 的第一行要寫公告名稱，例如 # 星光館參觀公告")
        chunks += [name.strip("# \n") + "｜" + part.strip() for part in parts]
    return chunks


CHUNKS = load_chunks()


def connect():
    from openai import OpenAI

    return OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")


def embed(texts):
    """每段文字換成一串數字。意思越像，數字越接近。"""
    reply = connect().embeddings.create(model=EMBED_MODEL, input=texts)
    return [row.embedding for row in reply.data]


def search(question, top=2, embed=embed):
    """找出最接近問題的幾段，最接近的排前面。"""
    asked, *known = embed([question] + CHUNKS)
    scores = [sum(a * b for a, b in zip(asked, one)) for one in known]
    order = sorted(range(len(CHUNKS)), key=lambda i: scores[i], reverse=True)
    return [CHUNKS[i] for i in order[:top]]


def source(chunk):
    """一段公告的第一行就是出處。"""
    return chunk.split("\n")[0]


def prepare(question):
    """這次要給模型看的：規則、找到的公告、你的問題。"""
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
    question = " ".join(sys.argv[1:]) or "星光館週日幾點開門？"
    print("你問：", question)
    answer(question)
