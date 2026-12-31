"""
C1 周末出游小助手：会自己查天气，查完就停（本地版，用 Ollama）

跑法：
    ollama pull qwen2.5:3b
    python starter.py
    python starter.py "台北周六几度？"

还没装 Ollama？先跑 python demo.py，不用模型也看得到每一步。
云端版在 starter_anthropic.py，工具完全一样，只换了问模型的方式。
"""

import json
import os
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

MODEL = os.environ.get("MODEL", "qwen2.5:3b")
MAX_STEPS = 5  # 最多问模型几次，到了就停
QUESTION = "周六和周日，哪天比较适合出门走走？"
RULES = "你是出游小助手。只根据查到的天气，用简体中文简短回答。"

# === 1. 工具：一个普通的函数，只读资料 ===

WEATHER = {  # 练习用的台北天气，改数字试试看
    "周六": {"气温": 26, "降雨概率": 80},
    "周日": {"气温": 29, "降雨概率": 10},
}


def get_weather(day):
    if day not in WEATHER:
        raise ValueError(f"没有{day}的天气，只有{'和'.join(WEATHER)}")
    return {"日子": day, **WEATHER[day]}


# === 2. 工具说明：告诉模型有什么工具、要填什么 ===

TOOLS = {
    "get_weather": {
        "run": get_weather,
        "description": "查台北某一天的气温和降雨概率，一次查一天",
        "schema": {
            "type": "object",
            "properties": {"day": {"type": "string", "description": "想查星期几，例如 周六"}},
            "required": ["day"],
            "additionalProperties": False,
        },
    },
}


# === 3. 先检查，再动手 ===

def use_tool(name, args):
    """返回（结果文字, 有没有拦下）。拦下时，把原因写清楚还给模型。"""
    if name not in TOOLS:
        return f"没有 {name} 这个工具", True
    fields = TOOLS[name]["schema"]["required"]
    if not isinstance(args, dict) or set(args) != set(fields) or not all(isinstance(v, str) for v in args.values()):
        return f"要填的字段是 {'、'.join(fields)}，都填文字", True
    try:
        return json.dumps(TOOLS[name]["run"](**args), ensure_ascii=False), False
    except ValueError as problem:
        return str(problem), True


# === 4. 循环：问模型 → 用工具 → 把结果交回去，直到它回答 ===

def ask(question, client):
    messages = [{"role": "system", "content": RULES}, {"role": "user", "content": question}]
    tools = [
        {"type": "function", "function": {
            "name": name, "description": tool["description"], "parameters": tool["schema"]}}
        for name, tool in TOOLS.items()
    ]
    for step in range(1, MAX_STEPS + 1):
        reply = client.chat.completions.create(
            model=MODEL, messages=messages, tools=tools, temperature=0,  # 0：回答比较固定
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
            result, blocked = use_tool(call.function.name, args)
            print(f"第 {step} 轮　请求：{call.function.name} {call.function.arguments}")
            print(f"　　　　{'拦下' if blocked else '结果'}：{result}")
            messages.append({"role": "tool", "tool_call_id": call.id, "content": result})
    print(f"停：问了 {MAX_STEPS} 次还没有答案，先停下来。")
    return None


if __name__ == "__main__":
    from openai import OpenAI

    question = " ".join(sys.argv[1:]) or QUESTION
    print(f"你问：{question}")
    answer = ask(question, OpenAI(base_url="http://localhost:11434/v1", api_key="ollama"))

    # === 自我验证 ===
    assert answer, "还没有答案。再跑一次，或看看停在哪一轮"
    assert use_tool("get_weather", {"day": "周五"})[1], "没有周五的资料，应该拦下"
    assert use_tool("send_email", {})[1], "清单上没有的工具，应该拦下"
