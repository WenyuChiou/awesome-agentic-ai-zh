"""
C3 周末出游小助手：照计划做，等你同意才发出（本地版，用 Ollama）

跑法：
    ollama pull qwen2.5:3b
    ollama pull qwen3-embedding:0.6b
    python starter.py       列步骤、查资料、写草稿，然后停下来
    python starter.py y     同意，发出草稿
    python starter.py n     不要发出

还没装 Ollama？先跑 python demo.py，不用模型也看得到每一步。
每一步在做什么写在 plan.py。这里用 LangGraph 排顺序、存进度。
"""

import sqlite3
import sys
from pathlib import Path
from typing import TypedDict

from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.graph import END, START, StateGraph
from langgraph.types import Command, interrupt

import plan
from plan import QUESTION, do, make_plan, source, write

PROGRESS = Path(__file__).parent / "progress.db"


# === 1. 状态：做到哪里，都记在这里 ===

class State(TypedDict):
    question: str
    plan: list
    notes: list
    draft: str
    sent: bool


# === 2. 流程图：每个节点做一件事，做完只交回改了什么 ===

def build(saver, ask=plan.ask, search=plan.search):
    def plan_node(state):
        steps = make_plan(state["question"], ask)
        for number, step in enumerate(steps, 1):
            print(f"计划 {number}　{step}")
        return {"plan": steps, "notes": [], "draft": "", "sent": False}

    def work_node(state):
        done = len(state["notes"])
        result = do(state["plan"][done], search)
        print(f"做完 {done + 1}　{source(result)}")
        return {"notes": state["notes"] + [result]}

    def write_node(state):
        return {"draft": write(state["question"], state["notes"], ask)}

    def approve_node(state):
        yes = interrupt("要发出吗？") == "y"  # 停在这里，等你回答
        if yes:
            plan.send(state["draft"])
        return {"sent": yes}

    def where_next(state):
        if not state["plan"]:
            return END  # 列不出步骤就停，不要用空的数据写草稿
        return "work" if len(state["notes"]) < len(state["plan"]) else "write"

    graph = StateGraph(State)
    graph.add_node("plan", plan_node)
    graph.add_node("work", work_node)
    graph.add_node("write", write_node)
    graph.add_node("approve", approve_node)
    graph.add_edge(START, "plan")
    graph.add_conditional_edges("plan", where_next, ["work", "write", END])
    graph.add_conditional_edges("work", where_next, ["work", "write"])
    graph.add_edge("write", "approve")
    graph.add_edge("approve", END)
    return graph.compile(checkpointer=saver)


# === 3. 跑一次，或接着上次停下来的地方 ===

def run(app, question=QUESTION, reply=None):
    """reply 是你的回答。没有草稿在等，就从头开始。"""
    trip = {"configurable": {"thread_id": "trip"}}  # 同一个名字，就是同一趟
    waiting = app.get_state(trip).next == ("approve",)
    if reply is None and waiting and question != QUESTION:
        print("有一份草稿在等你，先回答：python starter.py y 或 n")
        return None
    if reply is None:
        print(f"你问：{question}")
        state = app.invoke({"question": question}, trip)
        if state["plan"]:  # 计划是空的，就没有草稿
            print(f"草稿：{state['draft']}")
            print("停在这里等你")
        return state
    if not waiting:
        print("没有草稿在等你。先运行 python starter.py")
        return None
    state = app.invoke(Command(resume=reply), trip)
    print("发出了，存在 outbox.txt" if state["sent"] else "好，没有发出")
    return state


def main(ask=plan.ask):
    words = " ".join(sys.argv[1:])
    reply = {"y": "y", "yes": "y", "n": "n", "no": "n"}.get(words.strip().lower())
    saver = SqliteSaver(sqlite3.connect(PROGRESS, check_same_thread=False))
    state = run(build(saver, ask), QUESTION if reply else words or QUESTION, reply)

    # === 自我验证 ===
    if state and reply is None:
        assert len(state["notes"]) == len(state["plan"]) > 0, "计划是空的，或有步骤没做完。再跑一次看看"
        assert not state["sent"], "你还没回答，不应该发出"
        print("同意就运行 python starter.py y，不要就换成 n")


if __name__ == "__main__":
    main()
