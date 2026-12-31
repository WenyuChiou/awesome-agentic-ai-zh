"""
C3 weekend trip assistant: follows a plan and sends only when you agree (local version, Ollama)

Run it:
    ollama pull qwen2.5:3b
    ollama pull qwen3-embedding:0.6b
    python starter.py       lists the steps, looks things up, writes a draft, then stops
    python starter.py y     yes, send the draft
    python starter.py n     no, do not send it

No Ollama yet? Run python demo.py first. It shows every step without a model.
What each step does is in plan.py. Here LangGraph sets the order and saves progress.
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


# === 1. State: keeps track of where it is ===

class State(TypedDict):
    question: str
    plan: list
    notes: list
    draft: str
    sent: bool


# === 2. The graph: each node does one job and hands back only what changed ===

def build(saver, ask=plan.ask, search=plan.search):
    def plan_node(state):
        steps = make_plan(state["question"], ask)
        for number, step in enumerate(steps, 1):
            print(f"Plan {number}  {step}")
        return {"plan": steps, "notes": [], "draft": "", "sent": False}

    def work_node(state):
        done = len(state["notes"])
        result = do(state["plan"][done], search)
        print(f"Done {done + 1}  {source(result)}")
        return {"notes": state["notes"] + [result]}

    def write_node(state):
        return {"draft": write(state["question"], state["notes"], ask)}

    def approve_node(state):
        yes = interrupt("Send it?") == "y"  # stops here and waits for you
        if yes:
            plan.send(state["draft"])
        return {"sent": yes}

    def where_next(state):
        if not state["plan"]:
            return END  # no steps means no facts, so do not write a draft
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


# === 3. Run once, or carry on from where it stopped ===

def run(app, question=QUESTION, reply=None):
    """reply is your answer. With no draft waiting, it starts from the beginning."""
    trip = {"configurable": {"thread_id": "trip"}}  # the same name means the same run
    waiting = app.get_state(trip).next == ("approve",)
    if reply is None and waiting and question != QUESTION:
        print("A draft is waiting. Answer first: python starter.py y, or n")
        return None
    if reply is None:
        print(f"You asked: {question}")
        state = app.invoke({"question": question}, trip)
        if state["plan"]:  # an empty plan has no draft
            print(f"Draft: {state['draft']}")
            print("Stopped here, waiting for you")
        return state
    if not waiting:
        print("No draft is waiting. Run python starter.py first")
        return None
    state = app.invoke(Command(resume=reply), trip)
    print("Sent, saved in outbox.txt" if state["sent"] else "OK, not sent")
    return state


def main(ask=plan.ask):
    words = " ".join(sys.argv[1:])
    reply = {"y": "y", "yes": "y", "n": "n", "no": "n"}.get(words.strip().lower())
    saver = SqliteSaver(sqlite3.connect(PROGRESS, check_same_thread=False))
    state = run(build(saver, ask), QUESTION if reply else words or QUESTION, reply)

    # === Self-check ===
    if state and reply is None:
        assert len(state["notes"]) == len(state["plan"]) > 0, "The plan is empty, or a step is not done. Try again"
        assert not state["sent"], "You have not answered yet, so nothing should be sent"
        print("To send it, run python starter.py y. If not, use n")


if __name__ == "__main__":
    main()
