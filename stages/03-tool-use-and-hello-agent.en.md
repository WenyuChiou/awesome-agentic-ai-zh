# C1 — Which day is good for a trip? Write an assistant that checks

> [繁體中文](./03-tool-use-and-hello-agent.md) | [简体中文](./03-tool-use-and-hello-agent.zh-Hans.md) | **English**

<a id="stage-3--tool-use--your-first-agent-loop-"></a>
<a id="c1--tool-use--your-first-agent-loop-"></a>

<!-- freshness: canonical=stages/03-tool-use-and-hello-agent.md; verified_on=2026-12-16; scope=models,pricing,tool-apis,security; max_age_days=90 -->

> [← Stage 3 Tools and skills](tools-and-skills.en.md) · **Track C · Build your own agent** · [Next: C2 Look things up and remember preferences](06-memory-rag.en.md)

“Which day this weekend is better for a trip?” Ask a model directly and the answer may sound very sure, even though it never saw a forecast.

So let it check first. You’ll write a small assistant in a few dozen lines of Python. **It looks up the weather, then stops.** Here is a run.

```text
You asked: Saturday or Sunday, which is better for a walk?
Round 1  request: get_weather {"day": "Saturday"}
         result: {"day": "Saturday", "temperature": 26, "rain_chance": 80}
Round 1  request: get_weather {"day": "Sunday"}
         result: {"day": "Sunday", "temperature": 29, "rain_chance": 10}
Round 2  answer: Sunday. The chance of rain is only 10%, and Saturday has 80%.
```

The weather is made up, so you can check the answer. You can also <a href="#trip-run">start building right away</a>.

<a id="-learning-objectives"></a>
## 📌 Learning goals

- Tell which steps the model does and which your program does.
- Write the tool, its description and the loop from an empty file.
- Block a request that was filled in wrong, and stop after too many tries.
- Read what it looked up before you trust the answer.

![C1 checks the weather, C2 reads notices, C3 follows a plan, the shared chapter checks its own work, and C4 goes to friends.](../resources/diagrams/trip-roadmap.en.png)

Track C builds one trip assistant, with one new skill per station.

<a id="-entry-conditions"></a>
## 🚪 Entry requirements

Finish the <a href="../README.en.md#shared-foundation-stages-03">shared foundation, Stages 0–3</a>, then get two things ready.

1. Run the examples in <a href="../resources/first-python.en.md">your first Python program</a>, so a function and a dictionary (`dict`) look familiar.
2. Do <a href="01-llm-basics.en.md#exercise-1-ask-a-model-from-code">coding Exercise 1 in Stage 1</a>, so you have asked a model from code once.

In Stage 3 you saw other people’s tools. This time you write one.

**Already write code?** Take this shorter route, and come back for the rest later.

1. <a href="#trip-build">Exercise 2</a> in C1. Write a tool and the loop.
2. <a href="04-agent-frameworks.en.md#stage4-plan">Exercises 2</a> and <a href="04-agent-frameworks.en.md#stage4-graph">3</a> in C3. List the steps, then stop for your approval.
3. <a href="07-multi-agent-production.en.md#core-exercise-1-eval">Exercises 1</a> and <a href="07-multi-agent-production.en.md#stage7-send">3</a> in C4. Test it, and never send twice after a power cut.

You can skip C2, because there is a ready-made `search.py` to copy. Still run the install line at the start of each station, and download these two models with <a href="https://ollama.com/download">Ollama</a> first.

```powershell
ollama pull qwen2.5:3b
ollama pull qwen3-embedding:0.6b
```

No project files yet? On <a href="https://github.com/WenyuChiou/awesome-agentic-ai-zh">GitHub</a>, choose **Code → Download ZIP** and unzip it. First <a href="../resources/setup-guide.en.md#install-python">install uv and Python 3.12</a>, then <a href="../resources/setup-guide.en.md#stage-3">activate the project’s virtual environment</a>.

<details markdown="1">
<summary>How long does it take? Does it cost anything?</summary>

**Time**: about 2 hours for Exercises 1–3. Doing all the optional ones takes about 4–6 hours more.

**The local version** uses Ollama with `qwen2.5:3b`, a download of about 1.9 GB. **The API cost is `$0`**. It only uses your computer and electricity.

**The cloud version** uses Anthropic and is optional. This is how the cost adds up.

```text
cost = input tokens ÷ 1,000,000 × input price
     + output tokens ÷ 1,000,000 × output price
```

The trip assistant uses Claude Haiku 5.5, at `$0.10 / $0.50` per million input and output tokens (for prompts up to 100K tokens). One run asks the model about twice, so `$0.01` is enough.

The older optional exercises use Haiku 4.5, at `$1 / $5` per million tokens. Set aside `$0.05` to `$0.25` for each one, as noted in each guide. Before you switch one to a newer model, see [what else has to change](../examples/README.en.md#newer-model). `$1` covers the whole chapter.

<small>[Standard rates](https://platform.claude.com/docs/en/about-claude/pricing) checked · 2026-12-22 UTC</small>

</details>

<a id="-eight-core-terms-first"></a>
## 🧩 Six core terms first

<div class="reader-core-terms reader-terms-list">
<table align="center">
<thead><tr><th scope="col" nowrap>When</th><th scope="col">Core term</th><th scope="col">In plain words</th><th scope="col">This time</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" nowrap>Look it up once</th><td nowrap><a id="tool-use"></a><a id="function-calling"></a><strong>Tool Use</strong></td><td>The model cannot look things up, so it asks your program to. Also called <strong>Function Calling</strong>.</td><td>Your program checks whether it rains on Saturday.</td></tr>
<tr><td nowrap><a id="tool-schema"></a><strong>Tool Schema</strong></td><td>A blank form that says what the tool is called, what it does and what to fill in.</td><td><code>get_weather</code> checks the weather and needs a <code>day</code>.</td></tr>
<tr><td nowrap><a id="tool-call"></a><strong>Tool Call</strong></td><td>That form, filled in by the model. Nobody has looked anything up yet.</td><td>It filled in <code>{"day": "Saturday"}</code>.</td></tr>
<tr><td nowrap><a id="tool-result"></a><strong>Tool Result</strong></td><td>What your program found and handed back to the model.</td><td>26°C with an 80% chance of rain.</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>Keep going until done</th><td nowrap><a id="agent-loop"></a><strong>Agent Loop</strong></td><td>Ask the model, use the tool, hand back the result, then ask again until it answers.</td><td>Five tries at most, so it cannot run forever.</td></tr>
<tr><td nowrap><a id="react"></a><strong>ReAct (Reasoning + Acting)</strong></td><td>See a result first, then think about the next step.</td><td>It suggests Sunday only after seeing rain on Saturday.</td></tr>
</tbody>
</table>
</div>

One round trip looks like this.

![Six steps to check the weather once. The model notices something is missing and fills in a request. Your program checks the request, looks up the weather and sends the result back. The model then writes the answer.](../resources/diagrams/tool-use-loop.en.png)

The model on the top row only fills in the form. Your program on the bottom row does the looking up. If the form is wrong, your program blocks it and sends back the reason.

<a id="choose-the-right-method-first"></a>
<a id="-choose-the-right-method-first"></a>
<a id="-an-answer-a-fixed-format-or-a-tool"></a>
**Does everything need a tool?** To rewrite a letter or explain a word, just ask. You need a tool when the facts change, or when something has to be done.

## 📚 Required reading

Read these in order.

1. <a href="https://docs.ollama.com/capabilities/tool-calling">Ollama Tool Calling</a> ⭐⭐⭐⭐⭐ — See the one-tool example, then the one that keeps going until it is done.
2. <a href="https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works">Anthropic — How Tool Use Works</a> ⭐⭐⭐⭐⭐ — See where the model stops and your program takes over.
3. <a href="https://github.com/datawhalechina/hello-agents/blob/main/docs/chapter1/Chapter1-Introduction-to-Agents.md">Hello-Agents, Chapter 1</a> ⭐⭐⭐⭐⭐ — A free textbook. Section 1.3 also builds a travel assistant that checks the weather.

## 🛠 Hands-on exercises

<a id="trip-run"></a>
The files are in `examples/trip/en/C1`. Open a terminal with <a href="../resources/setup-guide.en.md#stage-3"><code>.venv</code> activated</a>, go to the folder that has `examples`, and run these two lines.

```powershell
cd examples/trip/en/C1
python -m pip install -r requirements.txt
```

<a id="exercise-1-function-calling-one-tool-one-call"></a><a id="exercise-1-let-the-model-check-the-weather-with-a-tool"></a>
### Exercise 1: Run it once. How many times did it ask the model?

**① Without a model first.** The replies are written in advance. The checks and look-up run for real.

```powershell
python demo.py
```

**② Now with a real model.** Open Ollama ([get it here](https://ollama.com/download)), then run these two lines. The first time, wait for the download.

```powershell
ollama pull qwen2.5:3b
python starter.py
```

If it suggests **Sunday**, it worked. The wording may differ.

**③ Look at the screen and find out who did what.**

<table align="center">
<thead><tr><th scope="col">On screen</th><th scope="col">Who did it</th><th scope="col">Its name</th></tr></thead>
<tbody>
<tr><th scope="row">request</th><td>Filled in by the model</td><td>Tool Call</td></tr>
<tr><th scope="row">result</th><td>Looked up by your program</td><td>Tool Result</td></tr>
<tr><th scope="row">Round 1, Round 2</th><td>Your program asked the model</td><td>Agent Loop</td></tr>
</tbody>
</table>

It asked the model **twice**. First the model said which two days to check. Then it read the results and answered.

**What if it checked only one day, or mixed the two up?** Small models do that sometimes. Look at what it checked first, then at what it said. If they disagree, trust the result.

<a id="trip-build"></a>
<a id="exercise-3-implement-react-from-scratch-no-framework"></a><a id="exercise-3-write-the-loop-yourself-react"></a>
### Exercise 2: Start from an empty file and write your own

Create `my_agent.py` in the same folder. After each step, run `python my_agent.py`.

**① Start with a plain function.** No AI yet.

```python
import json

WEATHER = {
    "Saturday": {"temperature": 26, "rain_chance": 80},
    "Sunday": {"temperature": 29, "rain_chance": 10},
}


def get_weather(day):
    return {"day": day, **WEATHER[day]}


print(get_weather("Saturday"))
```

It prints the weather for Saturday. Once you see it, delete the last `print`.

**② Write a description of the tool.** The model cannot see your program. This is all it sees. Add it at the end of the file. It prints nothing yet.

```python
TOOLS = [{
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "Get the temperature and rain chance in Taipei for one day",
        "parameters": {
            "type": "object",
            "properties": {
                "day": {"type": "string", "description": "The day to check, for example Saturday"},
            },
            "required": ["day"],
        },
    },
}]
```

JSON (JavaScript Object Notation) writes data as fields and values. When it says what goes in each field, it is called a **JSON Schema**.

**③ Ask the model once and see what comes back.** Add this at the end too.

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
messages = [
    {"role": "system", "content": "You are a trip assistant. Use only the weather you looked up. Answer briefly."},
    {"role": "user", "content": "Saturday or Sunday, which is better for a walk?"},
]


def ask_model():
    reply = client.chat.completions.create(model="qwen2.5:3b", messages=messages, tools=TOOLS, temperature=0)
    return reply.choices[0].message


reply = ask_model()
print("Answer:", reply.content)
for call in reply.tool_calls or []:
    print("Request:", call.function.name, call.function.arguments)
```

```text
Answer:
Request: get_weather {"day":"Saturday"}
Request: get_weather {"day":"Sunday"}
```

**The answer is empty.** It did not look anything up. It handed you two filled-in forms. Now it is your program’s turn.

**④ Add the loop.** Delete the last four lines from ③, starting at `reply = ask_model()`, and put this in their place.

```python
for step in range(5):
    reply = ask_model()
    if not reply.tool_calls:
        print("Answer:", reply.content)
        break
    messages.append(reply.model_dump(exclude_none=True))
    for call in reply.tool_calls:
        day = json.loads(call.function.arguments)["day"]
        result = get_weather(day)
        print("Found:", result)
        messages.append({
            "role": "tool",
            "tool_call_id": call.id,
            "content": json.dumps(result, ensure_ascii=False),
        })
else:
    print("Asked 5 times and still no answer, so it stops.")
```

Run it again. It checks both days, then answers, showing only “Found” and “Answer”. Seeing a result and then choosing the next step is ReAct. **This is your first agent.**

The new lines:

- **`messages.append(...)`** The model does not remember the last round, so send it the forms and results again.
- **`tool_call_id`** The number on each form, so the model knows which result belongs to which form.
- **`range(5)`** Ask 5 times at most.
- **The last `else`** It lines up with `for`. It is not a typo. It runs only after 5 tries without an answer.
- **`temperature=0`** From before. Makes answers steadier.

<details markdown="1">
<summary>Not sure what a line does?</summary>

- **`**WEATHER[day]`** Puts that day’s temperature and rain chance into the same dictionary.
- **`json.loads(...)`** The model’s form is plain text. This turns it into a dictionary, so you can get `day`.
- **`json.dumps(...)`** The other way round: turns the dictionary into text for the model.
- **`reply.model_dump(exclude_none=True)`** Turns the model’s reply into a dictionary and leaves out empty fields.

</details>

<a id="trip-guard"></a>
### Exercise 3: What happens if you ask about Friday?

**① Try another question.** Change the question in `messages` to “Is Friday good for a walk?” and run it again. The last line looks like this.

```text
KeyError: 'Friday'
```

The program crashed. Your data has no Friday, but the model filled it in.

**② Check before you act.** Paste this above `for step in range(5):`.

```python
def use_tool(name, args):
    if not isinstance(args, dict):
        return "Wrong format"
    if name != "get_weather":
        return f"There is no tool called {name}"
    if args.get("day") not in list(WEATHER):
        return "No weather for that day, only Saturday and Sunday"
    return get_weather(args["day"])
```

In the loop, replace the two lines `day = …` and `result = …` with these.

```python
        args = json.loads(call.function.arguments)
        result = use_tool(call.function.name, args)
```

**③ Ask about Friday again.** This time it prints “No weather for that day, only Saturday and Sunday”, and the model usually says it has nothing for Friday. When you block a request, tell the model why.

Then change the question back to “Saturday or Sunday, which is better for a walk?”

Letting the model use only the tools you list is called an **allowlist**. If it asks for `send_email`, nothing runs, because that is not on the list.

**④ See what it looks like when it never stops.** This time the model keeps asking for Saturday and never answers.

```powershell
python demo.py 3
```

After the 5th time, the program stops. With a cloud model you pay for every call, so set a limit.

> **It sounds right, but is it?** If you add `"enum": ["Saturday", "Sunday"]` to the description of `day`, the model can only pick those two. Ask about Friday and it may quietly check another day. So see which day it checked before you read the answer.

Stuck? Compare with `by_hand.py`. Keep your `my_agent.py`, because C2 builds on it.

<details markdown="1">
<summary>Want to try it with a cloud model? (Anthropic, set aside <code>$0.01</code>)</summary>

Set `ANTHROPIC_API_KEY` as shown in the [key setup example](../examples/README.en.md#cloud-key), then run this line. Type the key only in the terminal, never in your code.

```powershell
python starter_anthropic.py
```

The tools and checks are exactly the same. Only the way it asks the model is different. Open the file and you can find three differences.

- The fields of the tool description are called `input_schema`.
- When the model wants a tool, `stop_reason` is `tool_use`.
- A blocked result needs `"is_error": True`.

This uses Haiku 5.5. It thinks before it answers, so put its whole reply back into the conversation, not only the text.

To make sure the program itself is fine, run `python test.py` and `python test_anthropic.py`. They need no model and no key. Look for `all pass`. This checks the program, not whether the model is right every time.

</details>

<a id="-recommended-mini-project-a-safe-weather-helper"></a>
## 🎒 Recommended mini-project: put in your own tool

Is there something you always have to dig up yourself? Copy `my_agent.py` and swap the weather for your own data.

<table align="center">
<thead><tr><th scope="col">You want to ask</th><th scope="col">What the tool does</th><th scope="col">What to fill in</th></tr></thead>
<tbody>
<tr><th scope="row">Any eggs left in the fridge?</th><td>Checks your list of food</td><td>Name of the food</td></tr>
<tr><th scope="row">When does this bus come?</th><td>Checks the timetable you copied</td><td>Name of the stop</td></tr>
<tr><th scope="row">Where did I get my last haircut?</th><td>Checks your notes</td><td>A keyword</td></tr>
</tbody>
</table>

Change the data, the function, the tool description and the check together. Then ask one question it can look up, one it cannot, and one that has nothing to do with the tool.

The cloud version sends this data to the model company, so leave private things out.

<a id="-five-guardrails-before-writing-your-first-agent"></a>
**Look at these five things before you use a tool of your own.** Every later station needs them.

1. Run only the tools on your allowlist. Don’t use `eval()` on text from a model.
2. Check what the model filled in before you act on it.
3. If reading is enough, give it read access only.
4. Before anything is deleted, paid or sent, stop and ask a person. C3 shows how.
5. Limit how often it asks, how long it waits and how much it spends.

Text that a tool brings back is only data. Never treat it as a new instruction.

## 🔎 Want more practice? Pick just one

All optional, each with a local and a cloud version.

<a id="exercise-2-multi-tool-selection"></a><a id="exercise-2-three-tools-pick-the-right-one"></a>
<a id="exercise-4-multi-step-reasoning-task"></a><a id="exercise-4-add-more-steps-from-ratio-to-percentage"></a>
<a id="exercise-5-error-handling"></a><a id="exercise-5-what-if-a-tool-times-out"></a>
<a id="exercise-6-function-schema-design-fixing-a-bad-schema"></a><a id="exercise-6-does-a-clear-tool-description-help"></a>
<table align="center">
<thead><tr><th scope="col">You may wonder</th><th scope="col">Exercise</th></tr></thead>
<tbody>
<tr><th scope="row">What is the shortest version with one tool?</th><td><a href="../examples/stage-3/01-function-calling/README.en.md">Check the temperature in Taipei once</a></td></tr>
<tr><th scope="row">With three tools, will it pick the right one?</th><td><a href="../examples/stage-3/02-multi-tool-selection/README.en.md">Three tools, pick one</a></td></tr>
<tr><th scope="row">What if it has to calculate after looking up?</th><td><a href="../examples/stage-3/03-react-from-scratch/README.en.md">Look up the population, then divide</a><br><a href="../examples/stage-3/04-multi-step-reasoning/README.en.md">Turn the ratio into a percentage</a></td></tr>
<tr><th scope="row">What if a tool never answers?</th><td><a href="../examples/stage-3/05-error-handling/README.en.md">Timed out. Try again or not?</a></td></tr>
<tr><th scope="row">Does a clear description matter that much?</th><td><a href="../examples/stage-3/06-schema-design/README.en.md">One tool, two descriptions</a><br><a href="../resources/schema-design-cheatsheet.en.md">Tool description cheat sheet</a></td></tr>
</tbody>
</table>

<a id="weather-mcp"></a><a id="exercise-7-turn-the-weather-tool-into-an-mcp-server"></a>
### Optional: turn the weather tool into an MCP server

Right now only your program can use your tool. Rewrite it for **MCP** (Model Context Protocol, a shared way to connect tools), and assistants such as Claude Code and Codex can use it too. No model, no cost.

<details markdown="1">
<summary>Show the two files and the steps</summary>

**① Install the package.** Run this in a terminal with `.venv` activated.

```powershell
python -m pip install "mcp>=2.4,<3"
```

**② Write the tool as a server.** Make a new empty folder, `cd` into it in the terminal, and save this as `weather_server.py`.

```python
from mcp.server import MCPServer

WEATHER = {"Saturday": "26°C, 80% chance of rain", "Sunday": "29°C, 10% chance of rain"}
server = MCPServer("weather")


@server.tool()
def get_weather(day: str) -> str:
    """Get the temperature and rain chance in Taipei for one day, for example Saturday."""
    return WEATHER.get(day, "No weather for that day, only Saturday and Sunday")


if __name__ == "__main__":
    server.run()
```

The function name, types and description become the tool description other programs see. Write them clearly so the assistant knows when to use the tool.

**③ Pretend to be the assistant and connect to it.** Save this as `try_server.py` in the same folder, then run `python try_server.py`.

```python
import asyncio
import sys

from mcp import Client, StdioServerParameters

SERVER = StdioServerParameters(
    command=sys.executable, args=["weather_server.py"])


async def main():
    async with Client(SERVER) as client:
        for tool in (await client.list_tools()).tools:
            print("Tool:", tool.name)
        for day in ("Saturday", "Friday"):
            result = await client.call_tool(
                "get_weather", {"day": day})
            print(result.content[0].text)


asyncio.run(main())
```

```text
Tool: get_weather
26°C, 80% chance of rain
No weather for that day, only Saturday and Sunday
```

Look at the third line. **The tool itself says there is no data for Friday. The model does not have to remember it.**

**④ Connect it to a ready-made assistant.** The assistant starts it from another folder, so it needs full paths. Run this in the same terminal. It prints two lines: where Python is, and where the server is.

```powershell
python -c "import os, sys; print(sys.executable); print(os.path.abspath('weather_server.py'))"
```

Fill in the two lines. Here is Claude Code as an example:

```bash
claude mcp add weather -- "path from the first line" "path from the second line"
```

For other assistants, change the first half using the [setup table in B3](05-claude-code-ecosystem.en.md#connect-recipes) and name it `weather`.

If the table says to add a file for your assistant (VS Code, for example), enter the two lines separately. The first goes in `command`, the second goes inside the square brackets of `args`.

```json
{
  "mcpServers": {
    "weather": {
      "type": "stdio",
      "command": "path from the first line",
      "args": ["path from the second line"]
    }
  }
}
```

On Windows, write the path as `C:\\Users\\...`, with every backslash typed twice.

</details>

<a id="structured-output"></a>
<a id="structured-output-structured-outputs--json-mode--function-callings-twin"></a>
<a id="structured-outputs-put-the-answer-into-fixed-fields"></a>
### Optional reading: do I need a tool just to get a fixed format?

To pull a name and a date out of a letter, nothing has to be looked up. **Structured Output** is enough. It sets which fields the answer must have. The content can still be wrong.

<details markdown="1">
<summary>How do you set it up with each provider? What should you watch out for?</summary>

- **JSON mode** Only promises valid JSON, not that your fields are there.
- **Structured Output** Answers with the fields you set. Each provider supports different options, and the model may still refuse or get cut off, so your program has to check.
- **OpenAI strict mode** Every object needs `additionalProperties: false`, and every field has to be listed in `required`. With Chat Completions, you turn it on yourself.
- **Anthropic strict tool use** Also `strict: true`, with the fields described in `input_schema`.
- **Ollama and other compatible services** Support depends on the model and the version. The only way to know is to try the same questions a few times.

To define fields with Python classes, see [instructor](https://github.com/567-labs/instructor). To limit the output format on your own computer, see [outlines](https://github.com/dottxt-ai/outlines).

</details>

<details markdown="1">
<summary>Do I always have to write my own search tool? DeepSeek as an example</summary>

No. Some model services come with a search tool and do the searching for you. DeepSeek’s `deepseek-flash` works in two ways.

- **The model decides when to search** Use its web tools. There is no extra charge per call, you only pay for tokens.
- **Your program decides** Use the separate search and read API, at US$0.75 per 1,000 successful requests.

[Release notes](https://api-docs.deepseek.com/updates/?release=releasing-the-full-suite-of-application-apis) · [Web tools](https://api-docs.deepseek.com/guides/web_tools/) · [Search and read](https://api-docs.deepseek.com/guides/search/) · [Pricing](https://api-docs.deepseek.com/quick_start/pricing/)

<small>Official DeepSeek documentation checked · 2026-12-01 UTC, not tested by us.</small>

</details>

## 📖 Want to know more?

<a id="classic-agent-paradigms-thinking-patterns"></a>
<a id="-reflection-reflexion--self-refine--concept--routing"></a><a id="-reflection-reflexion--self-refine--look-at-the-result-then-improve-it"></a>
There are three classic ways to write an agent by hand. This station uses the first.

<table align="center">
<thead><tr><th scope="col">Way</th><th scope="col">When you need it</th><th scope="col">Where to learn it</th></tr></thead>
<tbody>
<tr><th scope="row">ReAct<br>Look, then think</th><td>You don’t know how many look-ups it takes</td><td>This station<br><a href="https://arxiv.org/abs/2210.03629">The paper</a>, just the abstract</td></tr>
<tr><th scope="row">Plan-and-Solve<br>Plan first</th><td>With many steps, some get skipped</td><td><a href="04-agent-frameworks.en.md">C3 Arrange the workflow</a></td></tr>
<tr><th scope="row">Reflection<br>Check afterwards</th><td>The first try is often not good enough</td><td><a href="harness-and-loop.en.md">Shared by B and C</a></td></tr>
</tbody>
</table>

<a href="https://github.com/datawhalechina/hello-agents/blob/main/docs/chapter4/Chapter4-Building-Classic-Agent-Paradigms.md">Hello-Agents, Chapter 4</a> has the full programs for all three.

## 🎯 Curated projects

> Stars show our reading advice for this chapter, not GitHub stars. Start with five stars.

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="Curated projects and learning resources" data-stage-projects="true">
<table align="center">
  <thead>
    <tr>
      <th scope="col">Category</th>
      <th scope="col">Resource</th>
      <th scope="col">Rating</th>
      <th scope="col">Do this first</th>
      <th scope="col">Status / license</th>
    </tr>
  </thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="6" align="center" valign="middle">Official docs</th><td><a href="https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works">Anthropic — How Tool Use Works</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>See where the model stops and waits for your program.</td><td>Official docs</td></tr>
    <tr><td><a href="https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls">Anthropic — Handle Tool Calls</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>When a tool fails, see how the result goes back to the model.</td><td>Official docs</td></tr>
    <tr><td><a href="https://docs.ollama.com/capabilities/tool-calling">Ollama — Tool Calling</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>Run the example once, then compare it with yours.</td><td>Official docs</td></tr>
    <tr><td><a href="https://developers.openai.com/api/docs/guides/function-calling">OpenAI — Function Calling</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>For switching to an OpenAI model.</td><td>Official docs</td></tr>
    <tr><td><a href="https://ai.google.dev/gemini-api/docs/function-calling">Google Gemini — Function Calling</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>For switching to Gemini.</td><td>Official docs</td></tr>
    <tr><td><a href="https://arxiv.org/abs/2210.03629">ReAct paper</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Just the abstract and the first figure.</td><td>Original paper; arXiv</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">Official courses and examples</th><td><a href="https://github.com/anthropics/claude-cookbooks/tree/main/tool_use">Anthropic Tool Use Cookbook</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>Go from one tool to several at once.</td><td>Maintained; MIT</td></tr>
    <tr><td><a href="https://github.com/anthropics/claude-quickstarts">Anthropic Quickstarts</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>For seeing how a complete app connects its tools.</td><td>Maintained; MIT</td></tr>
    <tr><td><a href="https://github.com/microsoft/ai-agents-for-beginners">Microsoft AI Agents for Beginners</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>For a different course, pick one chapter.</td><td>Maintained; MIT</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Write it yourself</th><td><a href="https://github.com/pguso/ai-agents-from-scratch">ai-agents-from-scratch</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>TypeScript with a local model, and a Python version too. Compare it with your loop.</td><td>Maintained; MIT</td></tr>
    <tr><td><a href="https://huggingface.co/learn/agents-course/en/unit1/tools">Hugging Face · Tools</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>What does a weather tool need to be told?</td><td>Free lesson that shows how tools work.</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Compare with a framework</th><td><a href="https://github.com/huggingface/smolagents">Hugging Face Smolagents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>Its assistant calls tools by writing code.</td><td>Maintained; Apache-2.0</td></tr>
    <tr><td><a href="https://github.com/google/adk-python">ADK Python</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>In the clock example, see how the tool reaches the assistant.</td><td>Apache-2.0. Examples first, source code later.</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Read chapter by chapter</th><td><a href="https://github.com/datawhalechina/hello-agents">hello-agents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>For reading a whole textbook in order. Start with Chapters 1 and 4.</td><td>Maintained; CC BY-NC-SA 4.0</td></tr>
    <tr><td><a href="https://github.com/datawhalechina/how-agentic">How-Agentic</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>A newer book by the same author. Chapter 1 builds a travel assistant.</td><td>Maintained; CC BY-NC-SA 4.0, available in English</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Fixed format</th><td><a href="https://github.com/567-labs/instructor">instructor</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>For answers that must have fixed fields.</td><td>Former <code>jxnl/instructor</code> redirects here; MIT</td></tr>
    <tr><td><a href="https://github.com/dottxt-ai/outlines">outlines</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>For limiting the output format on your own computer.</td><td>Maintained; Apache-2.0</td></tr>
  </tbody>
</table>
</div>

<small>Resources checked: 2026-12-16 UTC · How-Agentic 2026-12-30 UTC</small>

<a id="-self-check-before-stage-4"></a>
## ✅ Self-check before C2

- [ ] I can say which line on screen the model filled in and which one the program looked up.
- [ ] `my_agent.py` checks both days and usually picks Sunday.
- [ ] When I ask about Friday, it says there is no data instead of crashing.
- [ ] I know after how many tries it stops, and why it has to.
- [ ] I look at what it checked before I trust the answer.

It can check the weather now. But when does Starlight Hall open on Sunday? The answer sits in a long notice, and filling in a day will not find it. In <a href="06-memory-rag.en.md">C2</a>, you teach it to read notices.
