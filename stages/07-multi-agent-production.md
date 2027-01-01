# C4 — 朋友也想用，換個問題還準嗎？

> **繁體中文** | [简体中文](./07-multi-agent-production.zh-Hans.md) | [English](./07-multi-agent-production.en.md)

<a id="stage-7--agent-上線工程可測可看可停可恢復"></a>
<a id="c4--agent-上線工程可測可看可停可恢復"></a>

> [← B、C 共用](review-and-trim.md) · **路線 C · 自己做 Agent** · 下一站：[結業專題](../CAPSTONE.md#track-b-project)

<!-- freshness: canonical=stages/07-multi-agent-production.md; verified_on=2026-12-16; scope=evals,observability,human-approval,persistence,recovery,orchestration,resources; max_age_days=90 -->

小助手會查天氣、翻公告、照計畫做，送出前也會問你。你自己用，都很順。

朋友問的就不一樣了：「可以帶便當嗎？」「東西弄丟了去哪裡找？」你總不能每改一次，就把每個問題重問一遍。

這一站先**出六題考考它**，每次改完都重考。

```text
✓　星光館週日幾點開門？
　　星光館週日開門時間是上午 9 點到下午 5 點。
……
✗ 答錯　星光館週日有導覽嗎？
　　星光館週日有導覽服務。
✓　星光館門票多少錢？
　　公告沒寫
……
5/6 題通過
```

再替它**留下紀錄**，出錯時找得到是哪一步。最後讓它**斷電重跑，也不會多寄一則**。這一站還不會放到網路上，先確定它夠穩，可以交給別人用。[直接開始做](#stage7-practice)也可以。

<a id="-這一關在做什麼先定位"></a>

## 📌 學習目標

- 出一組考題，每次改完都重考，不用憑感覺。
- 結果和過程分開看，知道該改哪裡。
- 從紀錄找出哪一步出錯、哪一步最慢。
- 中斷了再跑一次，每個朋友還是只收到一則。

## 🚪 進入條件

做完 [C1](03-tool-use-and-hello-agent.md)、[C2](06-memory-rag.md)、[C3](04-agent-frameworks.md) 和 B、C 共用的[第一頁](harness-and-loop.md)、[第二頁](review-and-trim.md)。留著 C2 寫的 `my_search.py` 和 C3 寫的 `my_plan.py`，這一站要考的就是它們。

<details markdown="1">
<summary>要花多久？會收費嗎？</summary>

**時間**：練習 1–3 約 2 到 3 小時。選做的練習挑有興趣的就好。

**本機版**用 Ollama，**API 費用是 `$0`**。練習 1–3 的模型跟 C2 一樣，不用再下載。

**雲端版**用 Claude Haiku 5.5，選做。每百萬 tokens 的輸入和輸出費用是 `$0.10 / $0.50`，六題考一次先預留 `$0.01`。翻公告還是用你電腦上的 Ollama。

後面「想多練一點」有的題目要另外下載模型，約 4 GB。費用和預算寫在各自的說明裡。

<small>[標準費率](https://platform.claude.com/docs/en/about-claude/pricing)查核 · 2026-12-22 UTC</small>

</details>

<a id="-先認識核心詞"></a>
<a id="-先認識十九個核心詞"></a>
## 🧩 先認識七個核心詞

<div class="reader-core-terms reader-terms-list">
<table align="center">
<thead><tr><th scope="col" nowrap>什麼時候用</th><th scope="col">核心詞</th><th scope="col">白話說法</th><th scope="col">這次怎麼用</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle" nowrap>改完要重考</th><td nowrap><strong>Evaluation／Eval（評測）</strong></td><td>用同一組題目、同一套標準，反覆考它。</td><td>六題考題，每次改完都重考。</td></tr>
<tr><td nowrap><strong>Outcome（結果）</strong></td><td>最後給出的答案，到底對不對。</td><td>有沒有答出「9 點」。</td></tr>
<tr><td nowrap><strong>Trajectory（過程）</strong></td><td>它是怎麼做到的。</td><td>有沒有翻到對的那一段公告。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle" nowrap>出錯要找得到</th><td nowrap><strong>Trace（追蹤紀錄）</strong></td><td>一趟下來，每一步做了什麼、花多久、錯在哪裡。</td><td>一步記一行，存進 <code>my_record.jsonl</code>。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>斷了要接得回來</th><td nowrap><strong>Recovery（復原）</strong></td><td>出事之後，從哪裡接著做。</td><td>寄到第二位斷電，重跑時接著寄。</td></tr>
<tr><td nowrap><strong>Idempotency（冪等）</strong></td><td>同一件事做兩次，結果跟做一次一樣。</td><td>每則訊息有編號，寄過就跳過。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle" nowrap>交給別人</th><td nowrap><strong>Deploy（部署）</strong></td><td>放到別人也用得到的地方。</td><td>前面都過了，再交給朋友。</td></tr>
</tbody>
</table>
</div>

<a id="五層工程分工prompt--context--harness--loop--graph"></a>
<a id="-harnessloopgraph-各自管什麼"></a>
<a id="-harness-engineering--production-agent-runtime-的工程設計--本-stage-核心概念"></a>
<a id="agent-harness"></a>
<a id="-loop-engineering--讓-agent-做看改而且知道何時停"></a>
<a id="-graph-engineering--把步驟loop-與核准排成完整路線"></a>
<a id="-九個-eval-基礎積木先學會怎麼出考卷"></a>

## 📚 必修閱讀

建議先讀第 1 篇，後面兩篇邊做邊看。

1. <a href="https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents">Demystifying evals for AI agents</a> ⭐⭐⭐⭐⭐ — 英文。看結果和過程為什麼要分開看。
2. <a href="https://github.com/datawhalechina/hello-agents/blob/main/docs/chapter12/%E7%AC%AC%E5%8D%81%E4%BA%8C%E7%AB%A0%20%E6%99%BA%E8%83%BD%E4%BD%93%E6%80%A7%E8%83%BD%E8%AF%84%E4%BC%B0.md">Hello-Agents 第十二章</a> ⭐⭐⭐⭐⭐ — 簡中。先看 12.1 節就好。
3. <a href="https://docs.langchain.com/oss/python/langgraph/interrupts">LangGraph Interrupts</a> ⭐⭐⭐⭐⭐ — 英文，練習 3 會用到。看停下來再接著做時，為什麼有些事會做兩次。

<a id="-上線四步eval--observability--approvalrecovery--deploy"></a>
## 🛠 動手練習

<a id="stage7-practice"></a>
練習檔都放在 `examples/trip/C4`。打開[已啟用 `.venv`](../resources/setup-guide.md#stage-3) 的終端機，在看得到 `examples` 的那一層執行這兩行。

```powershell
cd examples/trip/C4
python -m pip install -r requirements.txt
```

<a id="核心練習-1eval"></a>
### 練習 1：出六題，每次改完都重考

**① 先不用模型，看三次成績。** 回答是真的模型答過、事先存好的。批改是真的在跑。

```powershell
python demo.py
python demo.py 2
python demo.py 3
```

第一次 5 題過，沒說導覽幾點。第二次拿掉規則裡有「不要猜」的那一句，**還是 5 題過，錯的卻換了一題**：公告沒寫失物去哪裡找，它編了一個服務台。

只看總分，會以為沒差。要看**是哪一題變了**。第三次六題全過，只多加了一句規則，④ 會自己做一次。

**② 看看考題長什麼樣。** 打開 `cases.json`，每題有三格。

- **`問題`**　朋友可能會問的話。
- **`要有`**　答案裡至少要出現其中一個。這是結果（Outcome）。
- **`翻到`**　該找到哪一段公告。這是過程（Trajectory）。

六題裡有兩題公告沒寫。它說「沒寫」才算對，編一個就不給分。

**③ 自己寫一個考官。** 把 C2 寫的程式和公告複製過來。

```powershell
cp ../C2/my_search.py .
cp -r ../C2/notices .
```

沒留著的話，第一行改用 `cp ../C2/search.py my_search.py`。

新增 `my_exam.py`，貼上這一段。

```python
import json
from pathlib import Path

from openai import OpenAI

from my_search import RULES, search

cases = json.loads(Path("cases.json").read_text(encoding="utf-8"))
client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")


def answer(rules, found, question):
    reply = client.chat.completions.create(
        model="qwen2.5:3b",
        temperature=0,
        messages=[
            {"role": "system", "content": "\n\n".join([rules, *found])},
            {"role": "user", "content": question},
        ],
    )
    return reply.choices[0].message.content


def grade(case, found, reply):
    titles = [chunk.split("\n")[0] for chunk in found]
    if case["翻到"] and case["翻到"] not in titles:
        return "翻錯段"
    text = reply.replace(" ", "")
    if not any(words.replace(" ", "") in text for words in case["要有"]):
        return "答錯"
    return ""


def exam(rules):
    right = 0
    for case in cases:
        found = search(case["問題"])
        reply = answer(rules, found, case["問題"])
        wrong = grade(case, found, reply)
        if not wrong:
            right += 1
        print("✗ " + wrong if wrong else "✓", case["問題"])
        print("　　", reply)
    print(f"{right}/{len(cases)} 題通過")


exam(RULES)
```

跑 `python my_exam.py`。你的分數可能差個一題，先記下是哪一題錯。

- **`answer`**　跟 C2 一樣，規則加上找到的公告，再問模型。
- **`grade`**　先看有沒有翻對，再看答案。**翻錯段**要改找法，**答錯**才改規則。
- **空格不算**　比對前先去掉空格，`9點` 和 `9 點` 都算對。

**④ 只改一句，再考一次。** 導覽那題有翻對，只是沒說幾點。把最後一行 `exam(RULES)` 換成這樣。

```python
exam(RULES + "公告寫到的時間和地點，也要說出來。")
```

實際試過，六題全過。別忘了看原本對的那幾題，**有沒有反而變錯**。

**⑤ 加一題你自己的。** 在 `cases.json` 照著格式加一題，再考一次。之後朋友問倒它，就把那一題也加進來。

- **`要有`** 可以放好幾種說法，例如 `["不能", "不可以"]`，中一個就算對。
- **`翻到`** 填「公告名稱｜小標題」。公告沒寫的事就留空。

**考題也會漏。** 回頭看 `python demo.py 2` 的第一題。它說開到下午 4 點半，公告寫的是 5 點，考官卻給過，因為 `要有` 只寫了「9 點」。改成「9 點到下午 5 點」，再跑一次就抓得到。看完改回來。

卡住時，可以對照 `starter.py`。它還會記住上次的成績，直接告訴你哪一題變好、哪一題變差。

<a id="核心練習-2observability"></a>
### 練習 2：留下紀錄，看是哪一步出錯

C3 的小助手跑一趟要五步。結果怪怪的時候，光看草稿猜不出是哪一步。

把你在 C3 寫的 `my_plan.py` 複製過來。

```powershell
cp ../C3/my_plan.py .
```

沒留著的話，這一題直接跑 `python record.py`，看寫好的版本。

**① 每做一步，就記一行。** 新增 `my_record.py`。

```python
import json
import time

from my_plan import QUESTION, do, make_plan, write


def record(name, function, *args):
    line = {"步驟": name}
    start = time.perf_counter()
    try:
        line["結果"] = function(*args)
        return line["結果"]
    except Exception as problem:
        line["錯誤"] = str(problem)
        raise
    finally:
        line["秒"] = round(time.perf_counter() - start, 1)
        print(line)
        with open("my_record.jsonl", "a", encoding="utf-8") as file:
            file.write(json.dumps(line, ensure_ascii=False) + "\n")


notes = []
for step in record("列計畫", make_plan, QUESTION):
    notes.append(record(step, do, step))
record("寫草稿", write, notes)
```

跑 `python my_record.py`，會看到五行。哪一步最慢？通常是要問模型的那兩步。

- **`record`**　不直接呼叫函式，交給它去叫，順便計時、記下來。這幾行就是一份 Trace。
- **`*args`**　要交給那個函式的東西，原封不動傳過去。
- **`finally`**　不管成功還是出錯，都會記一行。
- **`raise`**　記完還是要停下來，不要假裝沒事。

**② 故意弄錯一個地方，再從紀錄找出來。** 打開剛複製過來的 `my_plan.py`，把 `"週日": 10` 改成 `"週日": 90`，再跑一次 `my_record.py`。

草稿的理由變怪了。看紀錄，「查天氣：週日」那一行就已經寫著很可能下雨。**問題在資料，不用去改給模型的規則。** 看完改回 `10`。

**③ 再試一次真的出錯。** 關掉 Ollama 再跑一次。Windows 和 Mac 可以點工作列或選單列的 Ollama 圖示，選 Quit。

畫面會跳出一長串英文，最後一行有 `Connection error` 就對了。打開 `my_record.jsonl`，最後一行也有「錯誤」。試完把 Ollama 打開。

紀錄會留下你問的話和查到的資料。交給朋友用之前，先說清楚會記什麼，密碼和電話不要記進去。

<a id="核心練習-3approvalcheckpoint-與-recovery"></a>
<a id="stage7-send"></a>
### 練習 3：斷電再重跑，也只寄一次

草稿你同意了，要寄給三位朋友。寄到第二位，電腦剛好斷電。重跑一次，會怎樣？

**① 先寫一個會出錯的。** 新增 `my_send.py`。不會真的寄，只存進 `outbox.txt`。

```python
import json
import sys
from pathlib import Path

FRIENDS = ["小安", "阿哲", "美玲"]
TEXT = "週日晚上 7 點去星光館看星星吧！"
OUTBOX = Path("outbox.txt")
PROGRESS = Path("my_sent.json")


def read(file):
    return file.read_text(encoding="utf-8") if file.exists() else ""


def send(friend):
    with OUTBOX.open("a", encoding="utf-8") as file:
        file.write(f"{friend}｜{TEXT}\n")


done = json.loads(read(PROGRESS) or "[]")
for friend in FRIENDS:
    if friend in done:
        continue
    send(friend)
    if "crash" in sys.argv and friend == "阿哲":
        sys.exit("斷電了！這一則寄了，還沒記下來")
    done.append(friend)
    PROGRESS.write_text(json.dumps(done, ensure_ascii=False), encoding="utf-8")

for friend in FRIENDS:
    print(friend, "收到", read(OUTBOX).count(friend), "則")
```

先讓它斷在一半，再重跑一次。

```powershell
python my_send.py crash
python my_send.py
```

小安和美玲各 1 則，**阿哲收到 2 則**。訊息寄了，卻還沒記下來，重跑時就以為沒寄過。

**② 替每則訊息編號。** 把 `send` 換成這一段。

```python
def send(friend):
    number = f"看星星-{friend}"
    if f"{number}｜" in read(OUTBOX):
        print(friend, "寄過了，跳過")
        return
    with OUTBOX.open("a", encoding="utf-8") as file:
        file.write(f"{number}｜{TEXT}\n")
```

刪掉 `outbox.txt` 和 `my_sent.json`，照 ① 的兩行再跑一次。這次每人都是 1 則。

![沒有編號時，寄給阿哲後斷電，重跑又寄一次，阿哲收到兩則。每則有編號時，重跑會發現寄過了，跳過並接著寄下一位，阿哲只收到一則。](../resources/diagrams/trip-send-once.png)

**先記再寄，不就好了？** 換成記完才斷電，阿哲就一則都收不到。編號比較保險。

**真的寄信時，編號要給誰看？** 練習時是翻自己的 `outbox.txt`。真的寄信、付款時，是那個服務幫你認。挑服務時，找說明裡的「Idempotency Key」。

C3 的 `my_graph.py` 也一樣。剛送出就斷電，LangGraph 會把那一格整個重做，所以 `send` 也要認編號。

寫好的版本在 `record.py` 和 `send_once.py`。想跑 `send_once.py`，先刪掉你剛才的 `outbox.txt`。想從頭再來，連 `progress.json` 一起刪。

<details markdown="1">
<summary>跟寫的不一樣？先看這幾種</summary>

- **`No module named 'my_search'` 或 `'my_plan'`**　終端機不在 `examples/trip/C4`，或還沒把檔案複製過來。
- **有公告的題目都「翻錯段」**　`notices` 資料夾沒有一起複製。
- **看起來對，卻說「答錯」**　它換了一種說法。在 `要有` 多加一種寫法。
- **每次分數都差一點**　小模型會這樣。同一套規則多考兩次，常常錯的那一題才需要改。
- **改了 `cases.json` 就出錯**　每題之間要有逗號，最後一題後面不用。
- **沒有 crash 也收到 2 則**　上次的 `outbox.txt` 還在。兩個檔案都刪掉再試。
- **cmd 說不認得 `cp`**　改用檔案總管複製。
- **`Connection error`**　Ollama 還沒打開。
- **還是不行**　看這個資料夾的 [README](../examples/trip/C4/README.md)。

</details>

<details markdown="1">
<summary>想用雲端模型考一次？（Anthropic，先預留 <code>$0.01</code>）</summary>

照[金鑰設定範例](../examples/README.md#cloud-key)設好 `ANTHROPIC_API_KEY`，再執行這一行。翻公告還是用你電腦上的 Ollama，要先打開。

```powershell
python starter_anthropic.py
```

考題和批改都一樣，所以能直接比兩個模型差幾題。考題和找到的公告會送到 Anthropic。

想先確認程式沒寫壞，執行 `python test.py` 和 `python test_anthropic.py`，不用模型也不用金鑰。看到 `all pass` 就好。

</details>

<a id="核心練習-4deploy"></a>
## 🚀 交給朋友前，先過這四關

由上往下看，前一關沒過，就先不要交出去。

<div class="reader-reference-table" align="center" markdown="1">

| 順序 | 問自己 | 手上要有什麼 |
|:---|:---|:---|
| 1. **考題** | 改完之後，原本對的還對嗎？ | 這次和上次的成績 |
| 2. **紀錄** | 朋友說怪怪的，查得到是哪一步嗎？ | 每一步一行的紀錄 |
| 3. **停得下來** | 送出、付款、刪除前會先問嗎？斷了再跑，會不會做兩次？ | C3 的人工核准、練習 3 的編號 |
| 4. **部署** | 壞了怎麼關掉、怎麼換回舊版？ | 停止的方法、舊版的檔案 |

</div>

在自己電腦上，關掉終端機它就停了。改規則前先把 `my_search.py` 複製一份留著，那份就是舊版。

要給更多人用時，每一關該留下什麼證據，看[查閱頁的完整檢查表](../resources/agent-build-reference.md#production-checklist)。

<a id="-推薦小專案有收據的研究助理"></a>
<a id="-推薦小專案研究助理寄了幾次"></a>
## 🎒 推薦小專案：真的讓一位朋友用一次

1. 挑你在 C2 或 C3 換成自己資料的那一個。
2. 先出五題，公告或資料沒寫的至少一題。
3. 請朋友坐在旁邊問它五個問題，你只看，不要幫忙。朋友不在身邊，C2 那個可以做成[聊天網頁](../examples/trip/C4/README.md#chat-page)傳給他。
4. 答錯的，從紀錄或「翻到」找出是哪一步，再把那一題加進考題。
5. 改到新舊考題都過，再請朋友問一次。

建議先不要讓它替朋友送出東西。訊息先存成檔案，你看過再自己傳。朋友的個資不要留在考題和紀錄裡。

<a id="-進階選修入口保持可見"></a>
<a id="核心練習-1用-eval-檢查-agent"></a>
<a id="核心練習-2看見-agent-裡面發生什麼"></a>
<a id="核心練習-3先停下存好再安全地繼續"></a>
<a id="核心練習-4把-agent-放進-fastapi-與-docker"></a>
<a id="選修-a兩個-agent-辯論第三個裁決"></a>
<a id="選修-b一邊顯示答案一邊確認-cache"></a>
## 🔎 想多練一點？挑一題就好

都是選做。每題都有自己的說明，也能先跑不用模型的測試。

<a id="選修-amulti-agent-辯論"></a><a id="選修-bstreaming-與-prompt-caching"></a>
<table align="center">
<thead><tr><th scope="col">你可能會想問</th><th scope="col">練習</th></tr></thead>
<tbody>
<tr><th scope="row">考題變多，怎麼比新舊兩版？</th><td><a href="../examples/stage-7/02-eval/README.md">每題考好幾次，找出退步的那一題</a></td></tr>
<tr><th scope="row">怎麼看每一步花多少 tokens？</th><td><a href="../examples/stage-7/03-observability/README.md">記下時間、tokens 和錯誤</a></td></tr>
<tr><th scope="row">核准、存檔、復原，怎麼一起做？</th><td><a href="../examples/stage-7/06-safe-execution/README.md">先停下、存好，再安全地繼續</a>，不用模型</td></tr>
<tr><th scope="row">怎麼讓朋友用網址就能問？</th><td><a href="../examples/trip/C4/README.md#chat-page">做成聊天網頁，再把網址傳給朋友</a></td></tr>
<tr><th scope="row">想讓它一直開著呢？</th><td><a href="../examples/stage-7/05-deploy/README.md">放進 FastAPI 和 Docker</a></td></tr>
<tr><th scope="row">等太久，能不能邊想邊顯示？</th><td><a href="../examples/stage-7/04-sdk-advanced/README.md">串流輸出和提示詞快取</a></td></tr>
<tr><th scope="row">讓兩個助手吵一架，會更準嗎？</th><td><a href="../examples/stage-7/01-multi-agent-debate/README.md">兩個辯論，第三個裁決</a></td></tr>
</tbody>
</table>

<a id="-agent-benchmark-landscape怎麼看不要只看排行榜---reward-hacking-警告"></a>
<a id="-agent-harness先把安全工作間準備好"></a>
<a id="-agent-loop做一步看結果再決定"></a>
<a id="-approvalcheckpointresume-與-recovery先停再安全繼續"></a>
<a id="-eval先說要什麼再決定怎麼評"></a>
<a id="-harnessloopgraph-與-eval-怎麼合作"></a>
<a id="-observability出錯時看得見是哪一步"></a>
<a id="-openrouterpiopencodeorcaqm-到底差在哪"></a>
<a id="-workflow-graph遇到岔路時知道往哪走"></a>
<a id="-完整上線路線eval--observability--approvalrecovery--deploy"></a>
<a id="-排行榜agent-benchmark怎麼看"></a>
<a id="-進階選修"></a>
<a id="harness-的-8-個核心元件"></a>
## 📖 想多懂一點？

<table align="center">
<thead><tr><th scope="col">你遇到什麼</th><th scope="col">接著看</th></tr></thead>
<tbody>
<tr><th scope="row">想把考題出得更仔細</th><td><a href="../resources/agent-build-reference.md#eval-parts">查閱頁：考題怎麼出、怎麼比？</a></td></tr>
<tr><th scope="row">看到排行榜，不知道能不能信</th><td><a href="../resources/agent-build-reference.md#benchmarks">查閱頁：排行榜怎麼看？</a></td></tr>
<tr><th scope="row">不想自己管機器</th><td><a href="../resources/agent-build-reference.md#hosted-agents">查閱頁：交給廠商代管</a></td></tr>
<tr><th scope="row">想讓好幾個助手分工</th><td><a href="../resources/agent-build-reference.md#agent-patterns">查閱頁：一個做，還是分工做？</a></td></tr>
<tr><th scope="row">怕它做了危險的事</th><td><a href="../resources/agent-security.md">Agent 安全入門</a></td></tr>
<tr><th scope="row">上線後會不會變差？</th><td><a href="https://www.langchain.com/state-of-agent-engineering">LangChain 2026 年底的調查</a>，英文。87% 會用考題測，只有 12% 很有把握能很快發現變差</td></tr>
</tbody>
</table>

<a id="-精選-projects範本--sdk--工具-collection"></a>
## 🎯 精選 Projects

> 星等是這一章的閱讀建議，和 GitHub 的星數無關。先看五顆星的就好。

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="精選專案與學習資源" data-stage-projects="true">
<table align="center">
  <thead><tr><th scope="col">分類</th><th scope="col">Project</th><th scope="col">推薦度</th><th scope="col">先做什麼</th><th scope="col">狀態／授權</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>出考題</th><td><a href="https://github.com/promptfoo/promptfoo">promptfoo</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>考題變多時，用它跑同一組題目，直接看比較表。</td><td>MIT</td></tr>
    <tr><td><a href="https://adk.dev/evaluate/">Google ADK 的評測說明</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>看它怎麼一起檢查答案和用過的工具。</td><td>官方文件，英文</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>看紀錄</th><td><a href="https://github.com/langfuse/langfuse">Langfuse</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>想用網頁看每一步時看。</td><td>MIT，<code>ee/</code> 等企業目錄除外</td></tr>
    <tr><td><a href="https://github.com/Arize-ai/phoenix">Arize Phoenix</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想在自己電腦上看紀錄時看。</td><td>ELv2，不能拿來對外提供託管服務</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="1" align="center" valign="middle" nowrap>接著做</th><td><a href="https://github.com/temporalio/sdk-python">Temporal Python SDK</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>流程要跑好幾天、中斷也要接得回來時看。</td><td>MIT，要另外連上 Temporal 服務</td></tr>
  </tbody>
</table>
</div>

更多專案和文件，收在[查閱頁](../resources/agent-build-reference.md#projects)。

<small>專案狀態與授權查核於 2026-12-16 UTC。</small>

<a id="-stage-7-之後的自我檢查"></a>
## ✅ C4 之後的自我檢查

- [ ] 我改了一句規則，說得出哪一題變好、哪一題變差。
- [ ] 公告沒寫的事，它會說沒寫，不會編一個。
- [ ] 我能從紀錄看出是資料錯，還是模型寫錯。
- [ ] 斷電再重跑，三位朋友都只收到一則。
- [ ] 送出前會先問我。我知道怎麼關掉它，舊版也留著。

出遊小助手做完了，你手上有兩支程式。想到什麼問什麼，用 C2 的 `my_agent.py`，它記得你的偏好。照步驟寫好訊息、問過你才送出，用 C3 的 `my_graph.py`。

<a id="stage7-show"></a>
**想拿給別人看？留這三樣就很夠。**

1. **改之前和之後的成績**　同一組考題，哪一題從錯變對。
2. **一次出錯怎麼找到的**　貼上那一行紀錄，寫下你改了哪裡。
3. **送出前怎麼停下來**　截兩張畫面：停下來等你，還有重跑後每人還是 1 則。

放在作品 README 的最前面。金鑰和朋友的個資先拿掉。

接下來可以這樣走。

- **做一個自己的**　到[結業專題](../CAPSTONE.md#track-b-project)做一個比價工具，這一站的考題和「重跑不會多做一次」都用得到。
- **看完整的旅行助手**　讀 <a href="https://github.com/datawhalechina/hello-agents/blob/main/docs/chapter13/%E7%AC%AC%E5%8D%81%E4%B8%89%E7%AB%A0%20%E6%99%BA%E8%83%BD%E6%97%85%E8%A1%8C%E5%8A%A9%E6%89%8B.md">Hello-Agents 第十三章</a>，有地圖、有網頁，還有好幾個助手分工。
- **再往深處走**　選修[進階設計](07.5-advanced-agentic-concepts.md)和[操作網頁](08-agent-interfaces.md)。想換個題目再做一次，可以跟著[七步做一個讀論文的助手](../walkthroughs/build-first-agent-in-7-steps.md)，會用到付費 API。
