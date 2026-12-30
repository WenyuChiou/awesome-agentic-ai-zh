"""
C2 周末出游小助手：会翻公告，也记得你的偏好（本地版，用 Ollama）

跑法：
    ollama pull qwen2.5:3b
    ollama pull qwen3-embedding:0.6b
    python starter.py
    python starter.py "请记住，我都坐地铁。"

还没装 Ollama？先跑 python demo.py，不用模型也看得到每一步。
公告每次都先找好（search.py）。天气和记偏好，用 C1 学过的工具。
"""

import json
import os
import sys

import memory
from search import RULES, search, source

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

MODEL = os.environ.get("MODEL", "qwen2.5:3b")
MAX_STEPS = 5  # 最多问模型几次，到了就停
QUESTION = "星光馆周日几点开门？"
TOOL_RULES = "天气用工具查。用户说到自己的习惯或喜好，先用工具记下来。"

# === 1. 工具：天气跟 C1 一样，多了记偏好 ===

WEATHER = {  # 练习用的台北天气
    "周六": {"气温": 26, "降雨概率": 80},
    "周日": {"气温": 29, "降雨概率": 10},
}


def get_weather(day):
    if day not in WEATHER:
        raise ValueError(f"没有{day}的天气，只有{'和'.join(WEATHER)}")
    return {"日子": day, **WEATHER[day]}


def one_text(name, description):
    """工具只要填一格文字时，用这个写工具说明。"""
    return {
        "type": "object",
        "properties": {name: {"type": "string", "description": description}},
        "required": [name],
        "additionalProperties": False,
    }


TOOLS = {
    "get_weather": {
        "run": get_weather,
        "description": "查台北某一天的气温和降雨概率，一次查一天",
        "schema": one_text("day", "想查星期几，例如 周六"),
    },
    "remember": {
        "run": memory.remember,
        "description": "用户说到自己的习惯或喜好时，用这个记下来，下次才记得",
        "schema": one_text("note", "用户的习惯或喜好，例如 不吃辣"),
    },
}


def use_tool(name, args):
    """返回（结果文字, 有没有拦下）。跟 C1 一样，先检查再动手。"""
    if name not in TOOLS:
        return f"没有 {name} 这个工具", True
    fields = TOOLS[name]["schema"]["required"]
    if not isinstance(args, dict) or set(args) != set(fields) or not all(isinstance(v, str) for v in args.values()):
        return f"要填的字段是 {'、'.join(fields)}，都填文字", True
    try:
        return json.dumps(TOOLS[name]["run"](**args), ensure_ascii=False), False
    except ValueError as problem:
        return str(problem), True


# === 2. 这次要给模型看什么：规则、找到的公告、你的偏好 ===

def prepare(question, find=search):
    found, notes = find(question), memory.load()
    for chunk in found:
        print(f"翻到：{source(chunk)}")
    text = "\n\n".join([RULES, *found, TOOL_RULES])
    if notes:
        print(f"记得：{'、'.join(notes)}")
        text += f"\n\n用户的偏好：{'、'.join(notes)}。照偏好回答，其他的不用说。"
    return text


# === 3. 循环：跟 C1 一样 ===

def ask(question, client, find=search):
    messages = [{"role": "system", "content": prepare(question, find)}, {"role": "user", "content": question}]
    tools = [
        {"type": "function", "function": {
            "name": name, "description": tool["description"], "parameters": tool["schema"]}}
        for name, tool in TOOLS.items()
    ]
    for step in range(1, MAX_STEPS + 1):
        reply = client.chat.completions.create(
            model=MODEL, messages=messages, tools=tools, temperature=0,
        ).choices[0].message
        if not reply.tool_calls:
            print(f"第 {step} 轮　回答：{reply.content}")
            return reply.content
        messages.append(reply.model_dump(exclude_none=True))
        for call in reply.tool_calls:
            try:
                args = json.loads(call.function.arguments)
            except json.JSONDecodeError:
                args = None
            print(f"第 {step} 轮　请求：{call.function.name} {call.function.arguments}")
            result, blocked = use_tool(call.function.name, args)
            print(f"　　　　{'拦下' if blocked else '结果'}：{result}")
            messages.append({"role": "tool", "tool_call_id": call.id, "content": result})
    print(f"停：问了 {MAX_STEPS} 次还没有答案，先停下来。")
    return None


if __name__ == "__main__":
    from search import connect

    question = " ".join(sys.argv[1:]) or QUESTION
    print(f"你问：{question}")
    answer = ask(question, connect())

    # === 自我验证 ===
    assert answer, "还没有答案。再跑一次，或看看停在哪一轮"
    if question == QUESTION:
        assert "开放时间" in source(search(QUESTION)[0]), "问几点开门，第一段应该是开放时间"
    assert use_tool("send_email", {})[1], "清单上没有的工具，应该拦下"
