"""
Look things up: cut the notices into pieces, find the two closest in meaning, then answer from them

Run it:
    ollama pull qwen2.5:3b
    ollama pull qwen3-embedding:0.6b
    python search.py "Can I bring lunch to Starlight Hall?"

Your my_search.py looks like this after exercise 2. Compare when you are stuck.
"""

import os
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

MODEL = os.environ.get("MODEL", "qwen2.5:3b")
EMBED_MODEL = os.environ.get("EMBED_MODEL", "qwen3-embedding:0.6b")
RULES = 'You are a trip assistant. Answer in one sentence from the notices below. Do not guess. If the notices do not mention something, tell the user so.'


def load_chunks(folder=Path(__file__).parent / "notices"):
    """One piece per heading. Every piece keeps the name of its notice, so you know which hall it is about."""
    chunks = []
    for file in sorted(folder.glob("*.md")):
        name, *parts = file.read_text(encoding="utf-8").split("\n## ")
        if not name.startswith("# "):
            sys.exit(f"The first line of {file.name} should be the notice name, for example # Starlight Hall visitor notice")
        chunks += [name.strip("# \n") + " | " + part.strip() for part in parts]
    return chunks


CHUNKS = load_chunks()


def connect():
    from openai import OpenAI

    return OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")


def embed(texts):
    """Turn each text into a list of numbers. The closer the meaning, the closer the numbers."""
    reply = connect().embeddings.create(model=EMBED_MODEL, input=texts)
    return [row.embedding for row in reply.data]


def search(question, top=2, embed=embed):
    """Find the pieces closest to the question, closest first."""
    asked, *known = embed([question] + CHUNKS)
    scores = [sum(a * b for a, b in zip(asked, one)) for one in known]
    order = sorted(range(len(CHUNKS)), key=lambda i: scores[i], reverse=True)
    return [CHUNKS[i] for i in order[:top]]


def source(chunk):
    """The first line of a piece says where it came from."""
    return chunk.split("\n")[0]


def prepare(question):
    """What the model gets to see: the rules, the notices found and your question."""
    found = search(question)
    for chunk in found:
        print("Found in:", source(chunk))
    return [
        {"role": "system", "content": RULES + "\n\n" + "\n\n".join(found)},
        {"role": "user", "content": question},
    ]


def answer(question):
    reply = connect().chat.completions.create(model=MODEL, messages=prepare(question), temperature=0)
    print("Answer:", reply.choices[0].message.content)


if __name__ == "__main__":
    question = " ".join(sys.argv[1:]) or "What time does Starlight Hall open on Sunday?"
    print("You asked:", question)
    answer(question)
