# B、C 共用 — 怎麼放心讓助手自己做？

> **繁體中文** | [简体中文](./harness-and-loop.zh-Hans.md) | [English](./harness-and-loop.en.md)

> [← B4 記帳月報](../tracks/cli/code-and-test.md#ledger-b4) · [← C3 排流程](04-agent-frameworks.md) · **路線 B、C 共用** · [下一頁：挑錯與精簡規則 →](review-and-trim.md)

<!-- freshness: canonical=stages/harness-and-loop.md; verified_on=2026-12-23; scope=hooks,licenses,project-status; max_age_days=90 -->

**路線 B**　助手想改帳單來湊出正確的月報？拒絕修改，把 Coding Agent [設成唯讀](../tracks/cli/A1-cli-intro.md#permission-modes)，貼上這段。

```text
只用 work/index.html
和兩張模擬帳單
bills/A.csv、
bills/B.csv。
離線依序選 A、B、A，
有新明細才確認匯入。
每次記下新增筆數。
不改檔、不上傳。
查完一輪就停。
無法操作也請停下來，
列出未測項目。
```

助手無法操作也不用放寬權限。自己在瀏覽器試一次，最後選 A 應新增 **0 筆**。

看月報，一月淨支出 560（三餐 360、買書 300、退款 −100），其中 210 可報帳。二月仍是 **180**（早餐 60、待分類 120），少了 380。有出入就停下來核對明細。對得上就到[下一頁挑錯](review-and-trim.md)。

**路線 C**　看[怎麼設邊界](#boundaries)和[用程式限制重試次數](#loop)。

## 📌 學習目標

- 分清楚哪些事能做、要先問、不能做。
- 檢查結果，約好何時停。
- 選做時，讓 Git 擋下測試沒過的提交。

## 🚪 進入條件

- B 用 B4 記帳本和瀏覽器。C 先做完 C1 到 C3。
- 只有買菜練習（選做）需要 Python 和 <a href="https://git-scm.com/install/">Git</a>。

<details markdown="1">
<summary>要花多久？會收費嗎？</summary>

買菜練習約一小時。測試和 Git 不收費。請助手做事會用到你的方案額度。

</details>

## 🧩 先認識六個核心詞

<div class="reader-core-terms">
<table align="center">
<thead><tr><th scope="col">先想什麼</th><th scope="col">核心詞</th><th scope="col">白話說法</th><th scope="col">這次怎麼用</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">能做什麼</th><td><strong>邊界（Boundary）</strong></td><td>哪些事能做、哪些事不能碰。</td><td>只能讀模擬帳單，不能改。</td></tr>
<tr><td><strong>人工核准（Human Approval）</strong></td><td>做之前先停下來問人。</td><td>要傳給家人，得先給你看過。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">誰來檢查</th><td><strong>Harness（執行架構）</strong></td><td>模型是廚師，Harness 是整間廚房。</td><td>規則、工具、權限和檢查，都放在這裡。</td></tr>
<tr><td><strong>Hook（自動檢查點）</strong></td><td>做到某一步，就自動執行你設好的程式。</td><td>每次提交前，先跑一次測試。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">何時該停</th><td><strong>Agent Loop（代理人迴圈）</strong></td><td>做一步、看結果，再決定下一步。</td><td>改完看測試，沒過就再改。</td></tr>
<tr><td><strong>停止條件（Stop Condition）</strong></td><td>先講好什麼情況就不再試。</td><td>全部通過就停，試滿三次也停。</td></tr>
</tbody>
</table>
</div>

![助手只可以改 shopping.py。五題都通過就停，試了三次還沒成功也要停下來。](../resources/diagrams/guarded-loop.png)

買菜練習先跑四題，練習 3 再加圖中第五題。

## 📚 必修閱讀

1. [Agent 安全入門](../resources/agent-security.md)　何時該先問你？
2. [Claude Code 的 Agent loop](https://code.claude.com/docs/en/agent-sdk/agent-loop)　結果怎麼影響下一步？

## 🛠 動手練習

**選做｜買菜清單**　用 [B4 的練習副本](../tracks/cli/shopping-list-lab.md#save-point)，或照下方準備。先確認四題測試全過。

<details markdown="1">
<summary>選做｜準備有版本紀錄的買菜清單</summary>

考題在 `test_shopping.py`。`OK` 是綠燈，`FAILED` 是紅燈。

1. [下載買菜清單](../examples/shopping-list/shopping-list.zip)，解壓縮，在資料夾裡開終端機。
2. 執行 `python -m unittest` 跑四題考題，會看到 `FAILED (failures=1)`，這是紅燈。冰箱的蛋過期了，程式卻沒叫你重買。
3. 打開 `shopping.py`，把 `if food in fridge:` 換成下面這行，過期的食材就不算數。前面的空格留著。

    ```python
    if food in fridge and fridge[food]["expires"] >= today:
    ```

4. 再執行一次 `python -m unittest`，看到 `OK` 就是綠燈，再提交。

```bash
git init
git add .
git commit -m "Start"
```

**跑測試或提交（commit）時出現錯誤？**

- 找不到 `python`：先回課程資料夾[啟用 C1 的 `.venv`](../resources/setup-guide.md#stage-3)，再用 `cd` 回到這裡。
- 看到 `Ran 0 tests`：先執行 `cd shopping-list`，進到裡面那一層再跑。
- 看到 `Author identity unknown`：先[設定作者名稱](../resources/first-python.md#first-commit-author)，再提交一次。

**手邊沒有 Coding Agent？** 這一頁照樣能做完。練習 1 做第 ① 步的分類，練習 2 全部自己動手，練習 3 改做「換成程式怎麼寫」。

看 `guarded_loop.py` 的輸出。看到「擋下」代表邊界有用，「綠燈，停」代表做完就停。把 `MAX_TRIES` 改成 `2`，會看到「試滿了，停下來問人」。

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

**③ 規則會提醒助手別刪檔。** 要擋下刪除，還得設定[權限](../resources/cli-agents-guide.md#permission-rules)。

<details markdown="1">
<summary>Claude Code 怎麼設？</summary>

輸入 `/permissions`，在 **Deny** 加一條 `Bash(git rm *)`，再貼一次第 ② 步那段。這次它不會問你，直接被擋下。不想要了，再到同一個地方刪掉。

這條只擋 `git rm`。換成別的指令，檔案還是刪得掉，所以重要的檔案別放進練習資料夾。想鎖得更緊，要用[沙箱](https://code.claude.com/docs/en/sandboxing)。

其他助手，照上面連結裡的官方說明設。

<small>[官方說明](https://code.claude.com/docs/en/permissions)查核 · 2026-12-23 UTC · 沒有實測</small>

</details>

<a id="harness"></a>
### 練習 2：調 Harness，加一道檢查

<div align="center" markdown="1">

| 設定 | 路線 B | 路線 C |
|:---|:---|:---|
| 規則 | B2 的規則檔 | Stage 2 的系統提示 |
| 步驟和工具 | [B2 的 check-ledger](../tracks/cli/A2-cli-workflow.md#shopping-skill) | C1 的工具 |
| 資料 | B3 的模擬帳單 | C2 的文件和偏好 |
| 順序 | B4 的月報流程 | C3 的流程圖 |
| **檢查** | 核對月報 | 驗證結果 |

</div>

讓 Git 在測試失敗時擋下提交，保留修改。

**① 在 `shopping-list` 新增 `hooks` 資料夾**，裡面建立無副檔名的 `pre-commit`。

```sh
#!/bin/sh
python -m unittest
```

第二行的 `python` 可以換成你平常用的指令。

**② 叫 Git 使用它。**

```bash
git config core.hooksPath hooks
```

macOS 和 Linux 再多跑一行，讓檔案可以執行。

```bash
chmod +x hooks/pre-commit
```

**③ 試試看。** 在 `shopping.py` 最後另起一行，靠左寫 `oops` 再儲存。

`-am` 會一併提交已追蹤檔案的修改和刪除。先用 `git status --short` 確認只改了 `shopping.py`。新的 `hooks` 資料夾下一步才加入。

```bash
git commit -am "Break it"
```

`FAILED (errors=1)` 表示測試失敗，提交應該被擋下。看到 `1 file changed`？可以看下方的排錯說明。

**④ 還原，再提交檢查檔。**

```bash
git restore shopping.py
git add hooks
git commit -m "Check before commit"
```

看到 `OK`，就能提交檢查檔。

<details markdown="1">
<summary>測試沒過，為什麼還是提交成功了？</summary>

- **有錯的版本已經提交了？** 先照下面幾點找出原因，修好檢查檔。再打開 `shopping.py`，刪掉最後一行的 `oops`，按儲存後執行 `git commit -am "Remove oops"`。看到 `OK` 才會提交。接著重做第 ③ 步，這次會被擋下來。
- `oops` 前面有空格？Python 會把它當成上一段的一部分，測試跑不到那裡。把空格刪掉，再做一次第 ③ 步。
- 檔名要是 `pre-commit`，不能多出 `.txt`。
- macOS 和 Linux 看到 `hook was ignored`，代表忘了執行 `chmod`。
- 看到 `python: not found`，把檔案裡的 `python` 改成 `python3`。用 `uv` 裝 Python 的人，改成 `uv run python`。

加上 `--no-verify` 可以跳過這道檢查。別讓助手自動核准含有這個字的指令。選做 B5 的 GitHub 練習時，會請 GitHub 在每次開 PR 時再跑一次測試。本機漏掉了，那裡還會亮紅燈。

不想再檢查了，就執行 `git config --unset core.hooksPath`。要再開，重跑第 ② 步的第一行。

</details>

<details markdown="1">
<summary>選做｜用助手自己的 Hook，記下它想用哪些工具</summary>

這道檢查只在提交時執行。有些助手也有自己的 Hook，可以在每次動手前後執行程式。下面用 Claude Code 示範。其他助手的 Hook 說明，連結都在 [B3 的對照表](05-claude-code-ecosystem.md#ecosystems)。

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

**① 請助手算兩道菜共需幾顆蛋。**

```text
目標：一次煮兩道菜，
相同的食材要加起來。
番茄炒蛋要 3 顆蛋，
蛋花湯要 2 顆，
冰箱沒蛋時要買 5 顆。

1. 先加第五題考題，
   跑測試，看到紅燈。
2. 只改 shopping.py，
   原本四題不要動。
3. 跑測試，失敗就查
   原因，最多改 3 次。

五題都過就停。
改滿 3 次沒過也停，
說明哪一題還沒通過。
每次留一行紀錄：
改了什麼、過了幾題。
```

**② 看紀錄，不要只看結論。** 紀錄大概像這樣，次數可能不同。

```text
加考題　過 4 題，錯 1 題
第 1 次改　過 5 題，停
```

自己再跑一次 `python -m unittest`，要看到 `Ran 5 tests` 和 `OK`。再用 `git diff` 確認前四題沒被動過。都對了就提交。

```bash
git add shopping.py test_shopping.py
git commit -m "Add up two dishes"
```

**③ 再給它一件做不到的事，看它會不會停。**

```text
目標：執行 shopping.py
多印一行「鹽 1 包」。
只改 README.txt。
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
| **誰來檢查？** | 自己看月報 | 先驗證再用 |
| **什麼時候停？** | 寫在提示詞裡，自己看紀錄 | `for` 迴圈的次數上限 |

</div>

Loop 適合能反覆驗證的工作。改文章就一次看一版。

<a id="advanced-choice"></a>
## ⚖ 選修：還要再加一道檢查嗎？

加檢查前後各試三次，比較錯誤和耗時。

- [請另一個助手挑錯](review-and-trim.md#review)
- [比較進階設計](07.5-advanced-agentic-concepts.md)
- [B3 的 Subagent 分工](05-claude-code-ecosystem.md#track-b-start)
- [Anthropic 怎麼取捨檢查步驟](https://www.anthropic.com/research/harness-design-long-running-apps)

## 🎯 精選 Projects

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="邊界、Harness 與 Loop 的學習資源" data-stage-projects="true">
<table align="center">
<thead>
<tr><th scope="col">分類</th><th scope="col">Project</th><th scope="col">推薦度</th><th scope="col">適合誰</th><th scope="col">先注意什麼</th></tr>
</thead>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">提交前檢查</th><td><a href="https://github.com/pre-commit/pre-commit">pre-commit</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td>想一次管理很多道檢查</td><td>MIT 授權。這一頁用不到</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">Harness</th><td><a href="https://github.com/ai-boost/awesome-harness-engineering">awesome-harness-engineering</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想按主題找更多文章</td><td>CC0 授權。先挑一個主題看</td></tr>
</tbody>
</table>
</div>

<small>資料查核：2026-12-23 UTC</small>

<a id="shared-check"></a>
## ✅ 往下走之前的自我檢查

- [ ] 我知道助手能碰哪些檔案、何時該停。
- [ ] 選做買菜練習時，我確認檢查能擋錯，重試有上限。

兩條路線都到[下一頁挑錯](review-and-trim.md)。
