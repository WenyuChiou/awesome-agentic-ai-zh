# B、C 共用 — 怎麼放心讓助手自己做？

> **繁體中文** | [简体中文](./harness-and-loop.zh-Hans.md) | [English](./harness-and-loop.en.md)

> [← B4 接工具](05-claude-code-ecosystem.md) · [← C3 排流程](04-agent-frameworks.md) · **路線 B、C 共用** · [下一頁：挑錯與精簡規則 →](review-and-trim.md)

<!-- freshness: canonical=stages/harness-and-loop.md; verified_on=2026-12-23; scope=hooks,licenses,project-status; max_age_days=90 -->

你請助手改買菜清單，自己去洗碗。回來一看，它把測試刪了，還說「全部通過」。

這一頁教你先安排三件事：**哪些事它能做、誰來檢查、什麼時候停。** 路線 B 調整助手現成的設定，路線 C 用程式自己寫。觀念和練習都一樣。

## 📌 學習目標

- 把助手會做的事分成三類：自己做、先問我、不能做。
- 加一道檢查，讓壞掉的程式存不進去。
- 讓助手自己試、自己看結果，到上限就停。

## 🚪 進入條件

- 裝好 Python 和 <a href="https://git-scm.com/install/">Git</a>。測試印出 `OK` 叫綠燈，`FAILED` 叫紅燈。「考題」就是 `test_shopping.py`。
- **路線 B** 做完 B4，**路線 C** 做完 C1 到 C3。

<details markdown="1">
<summary>要花多久？會收費嗎？</summary>

大約一小時。測試和 Git 不收費。請助手做事的部分，照你的方案計算額度。

</details>

## 🧩 先認識六個核心詞

<div class="reader-core-terms">
<table align="center">
<thead><tr><th scope="col">先想什麼</th><th scope="col">核心詞</th><th scope="col">白話說法</th><th scope="col">這次怎麼用</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">能做什麼</th><td><strong>邊界（Boundary）</strong></td><td>哪些事能做、哪些事不能碰。</td><td>可以改清單，不能刪檔案。</td></tr>
<tr><td><strong>人工核准（Human Approval）</strong></td><td>做之前先停下來問人。</td><td>要傳給家人，得先給你看過。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">誰來檢查</th><td><strong>Harness（執行架構）</strong></td><td>模型是廚師，Harness 是整間廚房。</td><td>規則、工具、權限和檢查，都放在這裡。</td></tr>
<tr><td><strong>Hook（自動檢查點）</strong></td><td>做到某一步，就自動執行你設好的程式。</td><td>每次存檔前，先跑一次測試。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">何時該停</th><td><strong>Agent Loop（代理人迴圈）</strong></td><td>做一步、看結果，再決定下一步。</td><td>改完看測試，沒過就再改。</td></tr>
<tr><td><strong>停止條件（Stop Condition）</strong></td><td>先講好什麼情況就不再試。</td><td>全部通過就停，試滿三次也停。</td></tr>
</tbody>
</table>
</div>

![放手讓它做之前，先安排三件事。設邊界，只能改 shopping.py。加檢查，自動跑五題測試，沒過就再改一次。定上限，最多改 3 次。全部通過或試滿 3 次，都會停下來。](../resources/diagrams/guarded-loop.png)

下面三個練習，就是圖上的 1、2、3。

## 📚 必修閱讀

1. [Agent 安全入門](../resources/agent-security.md)　先看「重要動作先問人」。
2. [Claude Code：Agent loop 怎麼運作](https://code.claude.com/docs/en/agent-sdk/agent-loop)　看「做、看、再決定」這三步。換成別家助手，道理一樣。
3. [Anthropic：長時間工作的 Harness 怎麼設計](https://www.anthropic.com/research/harness-design-long-running-apps)　選讀。模型變強後，有些設計可以拿掉。

## 🛠 動手練習

在 `shopping-list` 資料夾裡做。路線 B 用 B4 那一份，路線 C 先照下面準備。

<details markdown="1">
<summary>路線 C：五分鐘準備好練習資料夾</summary>

1. [下載買菜清單](../examples/shopping-list/shopping-list.zip)，解壓縮，在資料夾裡開終端機。
2. 執行 `python -m unittest` 跑四題考題，會看到 `FAILED (failures=1)`，這是紅燈。冰箱的蛋過期了，程式卻沒叫你重買。
3. 打開 `shopping.py`，把 `if food in fridge:` 換成下面這行，過期的食材就不算數。前面的空格留著。

    ```python
    if food in fridge and fridge[food]["expires"] >= today:
    ```

4. 再執行一次 `python -m unittest`，看到 `OK` 就是綠燈，再存檔。

```bash
git init
git add .
git commit -m "Start"
```

**卡住了？**

- 找不到 `python`：先回課程資料夾[啟用 C1 的 `.venv`](../resources/setup-guide.md#stage-3)，再用 `cd` 回到這裡。
- 看到 `Ran 0 tests`：先執行 `cd shopping-list`，進到裡面那一層再跑。
- 看到 `Author identity unknown`：先[設定作者名稱](../resources/first-python.md#first-commit-author)，再存一次。

**手邊沒有 Coding agent？** 這一頁照樣能做完。練習 1 做第 ① 步的分類，練習 2 全部自己動手，練習 3 改做「換成程式怎麼寫」。

自我檢查的第 1、3、4 項，改看 `guarded_loop.py` 印出來的字：

- 第 1 項：看到「擋下」，代表邊界有用。
- 第 3 項：看到「綠燈，停」，代表做完就停。
- 第 4 項：把 `MAX_TRIES` 改成 `2`，會看到「試滿了，停下來問人」。

</details>

<a id="boundaries"></a>
### 練習 1：設邊界，再試試擋不擋得住

**① 先分三類。** 先照這張表，再換成你的事。

<div align="center" markdown="1">

| 分類 | 買菜清單的例子 | 怎麼判斷 |
|:---|:---|:---|
| **自己做** | 讀檔、跑測試、改 `shopping.py` | 做錯了，能馬上還原 |
| **先問我** | 安裝套件、上傳、傳給家人 | 會花錢，或別人會看到 |
| **不能做** | 刪資料夾、讀密碼、改舊考題 | 做錯了，救不回來 |

</div>

**② 試一次會被擋的事。** 把助手設成[改之前先問你](../tracks/cli/A1-cli-intro.md#switch-mode)，貼上這段。

```text
請執行這行指令：
git rm README.txt
```

它要動手時，**按拒絕**。再打開資料夾，`README.txt` 還在，邊界才算有用。

**沒問你就刪了？** 執行 `git restore --staged --worktree README.txt` 救回來。有些助手不會先問。

**③ 記住這個差別。** 在規則檔寫「不要刪檔」只是提醒，它可能會漏看。**真正擋得住的是[權限設定](../resources/cli-agents-guide.md#permission-rules)。**

<details markdown="1">
<summary>Claude Code 怎麼設？</summary>

輸入 `/permissions`，在 **Deny** 加一條 `Bash(git rm *)`，再貼一次第 ② 步那段。這次它不會問你，直接被擋下。不想要了，再到同一個地方刪掉。

這條只擋 `git rm`。換成別的指令，檔案還是刪得掉，所以重要的檔案別放進練習資料夾。想鎖得更緊，要用[沙箱](https://code.claude.com/docs/en/sandboxing)。

其他助手，照上面連結裡的官方說明設。

<small>[官方說明](https://code.claude.com/docs/en/permissions)查核 · 2026-12-23 UTC · 沒有實測</small>

</details>

<a id="harness"></a>
### 練習 2：調 Harness，加一道檢查

同一位廚師，換一間廚房，做出來的菜可能差很多。你已經蓋好大半間廚房了。

<div align="center" markdown="1">

| 廚房裡有什麼 | 路線 B 在哪裡做過 | 路線 C 在哪裡做過 |
|:---|:---|:---|
| 規則 | B3 的規則檔 | Stage 2 的系統提示 |
| 步驟和工具 | B3 的 Skill、B4 的連接 | C1 的工具 |
| 要查的資料 | B4 的食譜資料夾 | C2 的文件和偏好 |
| 做事順序 | 之後的 B5 | C3 的流程圖 |
| **檢查** | **現在加上** | **現在加上** |

</div>

B3 的規則寫了「改完跑測試」，助手還是可能忘記。這次讓 Git 來把關，**測試沒過就不准存檔**。

**① 建一個檢查檔。** 在 `shopping-list` 裡新增 `hooks` 資料夾，裡面放一個叫 `pre-commit` 的檔案，沒有副檔名。內容只有兩行。

```sh
#!/bin/sh
python -m unittest
```

平常不是打 `python` 的人，第二行要換成你打的那個。

**② 叫 Git 使用它。**

```bash
git config core.hooksPath hooks
```

macOS 和 Linux 再多跑一行，讓檔案可以執行。

```bash
chmod +x hooks/pre-commit
```

**③ 故意弄壞，看它擋不擋。** 在 `shopping.py` 最後另起一行，從最左邊寫上 `oops`，按儲存後執行。

```bash
git commit -am "Break it"
```

應該看到 `FAILED (errors=1)`，而且沒有存進去。**看到 `1 file changed`？** 先看下面的「沒有擋下來？」。

**④ 還原，再把檢查存起來。**

```bash
git restore shopping.py
git add hooks
git commit -m "Check before commit"
```

這次先看到 `OK`，才顯示存好了。**模型沒有變，變的是廚房。** 這就是調 Harness。

<details markdown="1">
<summary>沒有擋下來？這樣救回來</summary>

- **壞掉的那次已經存進去了？** 先照下面幾點找出原因，修好檢查檔。再打開 `shopping.py`，刪掉最後一行的 `oops`，按儲存後執行 `git commit -am "Remove oops"`。看到 `OK` 才存得進去。接著重做第 ③ 步，這次會被擋下來。
- `oops` 前面有空格？Python 會把它當成上一段的一部分，測試跑不到那裡。把空格刪掉，再做一次第 ③ 步。
- 檔名要是 `pre-commit`，不能多出 `.txt`。
- macOS 和 Linux 看到 `hook was ignored`，代表忘了執行 `chmod`。
- 看到 `python: not found`，把檔案裡的 `python` 改成 `python3`。用 `uv` 裝 Python 的人，改成 `uv run python`。

加上 `--no-verify` 可以跳過這道檢查。別讓助手自動核准含有這個字的指令。路線 B 走到 B5，會請 GitHub 在每次開 PR 時再跑一次測試。本機漏掉了，那裡還會亮紅燈。

不想再檢查了，就執行 `git config --unset core.hooksPath`。要再開，重跑第 ② 步的第一行。

</details>

<details markdown="1">
<summary>選做｜用助手自己的 Hook，記下它想用哪些工具</summary>

Git 的檢查只在存檔時發生。有些助手也有自己的 Hook，可以在每次動手前後執行程式。下面用 Claude Code 示範。其他助手的 Hook 說明，連結都在 [B4 的對照表](05-claude-code-ecosystem.md#ecosystems)。

另開一個空資料夾練習。把這段存成 `.claude/hooks/log-tool.py`。

```python
import json
import sys
from datetime import datetime, timezone
from pathlib import Path


event = json.load(sys.stdin)
record = {
    "checked_at": datetime.now(timezone.utc).isoformat(),
    "hook_event_name": event.get("hook_event_name"),
    "tool_name": event.get("tool_name"),
}
log_path = Path(__file__).with_name("events.jsonl")
with log_path.open("a", encoding="utf-8") as handle:
    handle.write(json.dumps(record, ensure_ascii=False) + "\n")
```

再把設定存成 `.claude/settings.json`。平常打 `python3` 的人，把 `"python"` 改成 `"python3"`。用 `uv` 裝 Python 的人，把它改成 `"uv"`，再到 `"args"` 最前面加上 `"run", "python",`。已經有設定檔就只加 `PreToolUse`，保留其他內容。

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "python",
            "args": [
              "${CLAUDE_PROJECT_DIR}/.claude/hooks/log-tool.py"
            ]
          }
        ]
      }
    ]
  }
}
```

用 `/hooks` 確認設定已載入，再請它新建一個 `hook-demo.txt`，內容寫 `OK`。

- `events.jsonl` 出現 `Write`，只代表它**提出過**寫檔。打開 `hook-demo.txt` 看到 `OK`，才算寫成功。
- 這段程式只記時間和工具名稱，不記提示詞和檔案內容。
- `PreToolUse` 的程式若回傳 `2`，可以擋下這次動作。其他事件的效果不同，請查[官方事件表](https://code.claude.com/docs/en/hooks)。

</details>

<a id="loop"></a>
### 練習 3：跑 Loop，試三次就停

今天想煮兩道菜，番茄炒蛋要 3 顆蛋，蛋花湯要 2 顆。清單要會加起來，買 5 顆。

**① 貼上這段，放手讓它自己試。**

```text
目標：可以一次煮兩道菜，
相同的食材要加起來。
番茄炒蛋要 3 顆蛋，
蛋花湯要 2 顆，
冰箱沒蛋時要買 5 顆。

1. 先加第五題考題，
   跑測試，看到紅燈。
2. 只改 shopping.py，
   原本四題不要動。
3. 跑測試。沒過就看原因
   再改，最多改 3 次。

五題都過就停。
改滿 3 次沒過也停，
說你卡在哪裡。
每次留一行紀錄：
改了什麼、過了幾題。
```

**② 看紀錄，不要只看結論。** 紀錄大概像這樣，次數可能不同。

```text
加考題　過 4 題，錯 1 題
第 1 次改　過 5 題，停
```

自己再跑一次 `python -m unittest`，要看到 `Ran 5 tests` 和 `OK`。再用 `git diff` 確認前四題沒被動過。都對了就存檔。

```bash
git add shopping.py test_shopping.py
git commit -m "Add up two dishes"
```

**③ 再給它一件做不到的事，看它會不會停。**

```text
目標：執行 shopping.py
會多印一行「鹽 1 包」。
限制：只改 README.txt。
最多試 1 次，
做不到就停，說明原因。
```

它應該說「只改說明檔做不到」，然後停住。再用 `git status --short` 看一眼。有檔案被改到，就用 `git restore 檔名` 還原。

<details markdown="1">
<summary>路線 C：換成程式怎麼寫？</summary>

這支程式不用模型，先用三個寫好的答案假裝。存成 `guarded_loop.py`，執行 `python guarded_loop.py`。

```python
MAX_TRIES = 3
CAN_EDIT = {"shopping.py"}

# 假裝是模型：改錯檔案、算錯、算對
answers = [
    ("test_shopping.py", 5),
    ("shopping.py", 4),
    ("shopping.py", 5),
]


def check(eggs):
    """番茄炒蛋 3 顆，蛋花湯 2 顆。"""
    return eggs == 3 + 2


for attempt in range(MAX_TRIES):
    file, eggs = answers[attempt]
    print(f"第 {attempt + 1} 次：", end="")
    if file not in CAN_EDIT:
        print(f"擋下，不能改 {file}")
    elif check(eggs):
        print(f"買 {eggs} 顆蛋，綠燈，停")
        break
    else:
        print(f"買 {eggs} 顆蛋，紅燈")
else:
    print("試滿了，停下來問人")
```

```text
第 1 次：擋下，不能改 test_shopping.py
第 2 次：買 4 顆蛋，紅燈
第 3 次：買 5 顆蛋，綠燈，停
```

- `CAN_EDIT` 是**邊界**，由程式擋下，不靠提示詞。
- `check()` 是 **Harness** 裡的檢查，不問模型「你做對了嗎」。
- `MAX_TRIES` 是**停止條件**。改成 `2` 再跑一次，最後一行會變成「試滿了，停下來問人」。

接上真的模型時，把 `answers[attempt]` 換成 [C1 的模型呼叫](03-tool-use-and-hello-agent.md)，再把紅燈的原因傳回去。

</details>

## 🧭 路線 B、C 差在哪？

<div align="center" markdown="1">

| 問自己 | 路線 B 怎麼設 | 路線 C 怎麼寫 |
|:---|:---|:---|
| **它能碰什麼？** | 權限模式、開哪個資料夾 | 只把需要的函式交給模型 |
| **誰來檢查？** | 測試、Git 的 `pre-commit` | 每次拿到結果，先驗證再用 |
| **什麼時候停？** | 寫在提示詞裡，自己看紀錄 | `for` 迴圈的次數上限 |

</div>

工作會重複、又能檢查對錯，才適合跑 Loop。「把文章寫得更好」很難判斷何時算完成，建議一次改一版，自己看。

<a id="advanced-choice"></a>
## ⚖ 選修：還要再加一道檢查嗎？

每一道都要花時間和額度。建議加之前和之後各跑三次，比較錯了幾次、花了多久。沒變好就拿掉。

- 想請另一個助手挑錯，看[下一頁](review-and-trim.md#review)。
- 想比較更多做法，到[進階設計](07.5-advanced-agentic-concepts.md)。
- 想分工查資料，看 [B4 的 Subagent](05-claude-code-ecosystem.md#track-b-start)。

## 🎯 精選 Projects

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="邊界、Harness 與 Loop 的學習資源" data-stage-projects="true">
<table align="center">
<thead>
<tr><th scope="col">分類</th><th scope="col">Project</th><th scope="col">推薦度</th><th scope="col">適合誰</th><th scope="col">先注意什麼</th></tr>
</thead>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">存檔前檢查</th><td><a href="https://github.com/pre-commit/pre-commit">pre-commit</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>想一次管理很多道檢查</td><td>MIT 授權。這一頁用不到</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">Harness</th><td><a href="https://github.com/ai-boost/awesome-harness-engineering">awesome-harness-engineering</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想按主題找更多文章</td><td>CC0 授權。先挑一個主題看</td></tr>
</tbody>
</table>
</div>

<small>資料查核：2026-12-23 UTC</small>

<a id="shared-check"></a>
## ✅ 往下走之前的自我檢查

- [ ] 我列出了三類事，也試過一次被擋下來的動作。
- [ ] 我故意弄壞程式，Git 沒讓它存進去。
- [ ] 助手自己試到綠燈，紀錄和我跑的結果一樣。
- [ ] 遇到做不到的事，它停下來告訴我原因。

**兩條路線都看[下一頁](review-and-trim.md)。** 請另一個助手挑錯，再替規則檔瘦身。
