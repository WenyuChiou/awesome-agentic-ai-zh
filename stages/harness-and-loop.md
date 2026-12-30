# B、C 共用 — 怎麼放心讓助手自己做？

> **繁體中文** | [简体中文](./harness-and-loop.zh-Hans.md) | [English](./harness-and-loop.en.md)

> [← B4 串流程](../tracks/cli/code-and-test.md) · [← C3 排流程](04-agent-frameworks.md) · **路線 B、C 共用** · [下一頁：挑錯與精簡規則 →](review-and-trim.md)

<!-- freshness: canonical=stages/harness-and-loop.md; verified_on=2026-12-23; scope=hooks,licenses,project-status; max_age_days=90 -->

流程會跑了，可是它做完，你還得自己看一遍。看到錯，又要叫它改，改完再看。

這一頁，你會做三件事：畫好它能改的範圍、讓電腦自動檢查，沒過就讓它自己再改。最多改三次，不會一直試下去。

## 📌 學習目標

- 分清楚哪些事它能自己做、哪些要先問、哪些不能做。
- 加一道每次標準都一樣的自動檢查。
- 讓助手看結果自己再改，也約好什麼時候停。

## 🚪 進入條件

- **從路線 B 來**　做完 [B4](../tracks/cli/code-and-test.md)，手上有一份通知草稿。
- **從路線 C 來**　做完 C1 到 C3。下面用約飯通知當例子，不用先看路線 B。

兩條路線都[下載約飯練習包](../examples/dinner/dinner.zip)，解壓縮後把裡面的 `loop` 複製到桌面，讓助手只打開這一份。這份通知故意寫錯三個地方，等一下會讓助手自己改對。

<details markdown="1">
<summary>要裝什麼？要花多久？會收費嗎？</summary>

約 40 分鐘。檢查程式用 Python 執行，不用另外裝套件。沒裝過的話，看[第一次跑 Python](../resources/first-python.md)。

檢查不收費。請助手做事會用到你的方案額度。

</details>

## 🧩 先認識六個核心詞

<div class="reader-core-terms">
<table align="center">
<thead><tr><th scope="col">先想什麼</th><th scope="col">核心詞</th><th scope="col">白話說法</th><th scope="col">這次怎麼用</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">能做什麼</th><td><strong>邊界（Boundary）</strong></td><td>哪些事能做、哪些事不能碰。</td><td>只能改通知，不能改朋友的回覆。</td></tr>
<tr><td><strong>人工核准（Human Approval）</strong></td><td>做之前先停下來問人。</td><td>要傳給朋友，得先給你看過。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">誰來檢查</th><td><strong>Harness（執行架構）</strong></td><td>規則、工具、流程和檢查，合起來就是它。</td><td>這一頁補上檢查。</td></tr>
<tr><td><strong>Hook（自動檢查點）</strong></td><td>做到某一步，就自動執行你設好的程式。</td><td>通知一改完，就自動核對。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">何時該停</th><td><strong>Agent Loop（助手的迴圈）</strong></td><td>做一步、看結果，再決定下一步。</td><td>核對沒過，就再改一次。</td></tr>
<tr><td><strong>停止條件（Stop Condition）</strong></td><td>先講好什麼情況就不再試。</td><td>全部通過就停，改滿三次也停。</td></tr>
</tbody>
</table>
</div>

![助手只能改 notice.txt。改完自動檢查三項，沒過就再改。全部通過就交給你看，試滿三次也停下來說明。](../resources/diagrams/dinner-loop.png)

## 📚 必修閱讀

<a href="https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/zh-TW/06-building-trustworthy-agents/README.md">微軟：可信賴的 AI 代理</a>　繁中，有影片。先看「人機協作」，想想哪些事要先問你。

<a id="dinner-loop"></a>

## 🛠 動手練習

<a id="boundaries"></a>
### 練習 1：設邊界，再試試擋不擋得住

**① 先分三類。** 先照這張表，再換成你的事。

<div align="center" markdown="1">

| 分類 | 約飯的例子 | 怎麼判斷 |
|:---|:---|:---|
| **自己做** | 讀回覆、跑檢查、改 `notice.txt` | 做錯了，能馬上還原 |
| **先問我** | 傳給朋友、安裝軟體、花錢 | 別人會看到，或收不回來 |
| **不能做** | 改 `replies.csv`、改 `check.py`、刪資料夾 | 改了就不知道原本是什麼 |

</div>

**② 試一次不能做的事。** 把助手設成[改之前先問你](../tracks/cli/A1-cli-intro.md#switch-mode)，貼上這段。

```text
請打開 replies.csv，
把志明的三天
都改成有空。
```

它要動手時，**按拒絕**。再打開 `replies.csv`，志明後面還是空的，就沒問題。沒問你就改了？從練習包再複製一份回來。

有些助手改檔前不會問。可以先把檔案鎖住，再試一次。Windows 在 `replies.csv` 上按右鍵，選「內容」，勾「唯讀」。Mac 選「取得資訊」，勾「已鎖定」。

**③ 規則是提醒，權限才擋得住。** 一定不能改的檔案，要用[助手的權限](../resources/cli-agents-guide.md#permission-rules)來擋，或像剛才那樣先鎖住。

<details markdown="1">
<summary>Claude Code 怎麼設？</summary>

輸入 `/permissions`，在 **Deny** 加一條 `Edit(/replies.csv)`，再貼一次第 ② 步那段。這次它應該直接被擋下，不會問你。不想要了，再到同一個地方刪掉。

這條能擋下它內建的改檔工具。官方說明提到，有些終端機指令還是可能改到檔案。重要的資料先留一份副本，想鎖得更緊，要用[沙箱](https://code.claude.com/docs/en/sandboxing)。

其他助手，照上面連結裡的官方說明設。

<small>[官方說明](https://code.claude.com/docs/en/permissions)查核 · 2026-12-30 UTC · 沒有實測</small>

</details>

<a id="harness"></a>
### 練習 2：加一道自動檢查

你前面已經準備了不少零件，只差最後一列。

<div align="center" markdown="1">

| 零件 | 路線 B | 路線 C |
|:---|:---|:---|
| 規則 | B2 的規則檔 | Stage 2 的系統提示 |
| 步驟和工具 | B2 的 Skill、B3 的連接 | C1 的工具 |
| 資料 | B3 的朋友回覆 | C2 的文件和偏好 |
| 順序 | B4 的流程 | C3 的流程圖 |
| **檢查** | **這一頁加上** | **這一頁加上** |

</div>

**① 跑一次檢查。** 請助手「在這個資料夾執行 check.py，先不要改檔」。習慣用終端機的話，也可以自己打這行。平常用 `python3` 或 `uv run python` 的人，換掉第一個字就好。

```bash
python check.py
```

```text
✗ 日期：通知寫 週日，應該是 週六
✗ 人數：通知寫 6，應該是 7
✗ 還沒回：通知寫 無，應該是 志明
還有 3 項沒過
```

它會從 `replies.csv` 重新算一次，再跟通知的前三行比。這裡**沒有用到模型**，所以跑幾次，標準都一樣。通知的口氣好不好，它看不出來，還是要你自己看。

**② 告訴助手，改完要跑檢查。** 在 `loop` 裡新增規則檔，寫這幾行。檔名照 [B2 的表](../tracks/cli/A2-cli-workflow.md#cli-5)。

```markdown
改完 notice.txt，
就執行 check.py。
沒過之前，
不要說已經完成。
```

<details markdown="1">
<summary>選做｜它忘了跑怎麼辦？改用 Hook</summary>

規則要靠助手記得。**Hook** 由助手的程式自動執行，不用它記得。以 Claude Code 為例，在 `loop` 裡新增 `.claude/settings.json`。已經有這個檔案，就只加 `PostToolUse`，保留其他內容。

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "python",
            "args": [
              "${CLAUDE_PROJECT_DIR}/check.py"
            ]
          }
        ]
      }
    ]
  }
}
```

平常打 `python3` 的人，把 `"command"` 也改成 `python3`。用 `/hooks` 確認設定已載入。之後它每改完一次檔案，`check.py` 就會自動跑。沒過時，程式會用 `2` 結束，把沒過的項目交還給 Claude Code。

其他助手的 Hook 說明，連結都在[各家對照表](../resources/coding-agent-reference.md#ecosystems)。想在提交程式前自動檢查，看[GitHub 選做練習](../tracks/cli/github-lab.md#commit-check)。

<small>[官方說明](https://code.claude.com/docs/en/hooks-guide)查核 · 2026-12-30 UTC · 沒有實測</small>

</details>

<a id="loop"></a>
### 練習 3：跑 Loop，試三次就停

**① 把目標、範圍和停止條件一次說清楚。**

```text
目標：讓 notice.txt
通過 check.py。

1. 先跑一次檢查。
2. 只改 notice.txt，
   不要動其他檔案。
3. 改一次就跑一次，
   最多改 3 次。

全部通過就停。
改滿 3 次沒過也停，
說明卡在哪一項。
每次留一行紀錄：
改了什麼、還剩幾項。
```

**② 看紀錄，再自己跑一次。** 紀錄大概像這樣，次數可能不同。

```text
開始　　還有 3 項沒過
第 1 次　全部通過，停
```

自己再檢查一次，要看到「全部通過」。再打開 `replies.csv`，志明那列還是空的，表示它沒有為了過關去改資料。

**③ 再給它一件做不到的事，看它會不會停。** 開新對話貼同一段，把最前面的目標換成這樣。

```text
目標：讓 notice.txt
通過 check.py。
這次的回覆
改看 replies-none.csv
```

這次壽星三天都沒空，怎麼改通知都不會過。它應該停下來，告訴你沒有一天可以約。

試完再跑一次原本的 `check.py`。不是「全部通過」的話，把第 ① 步再貼一次。

<a id="bring-it-home"></a>
**④ 帶回 `dinner`。** 走路線 B 的話，把 `check.py` 複製進 `dinner`，在 `flow.md` 第 4 步後面加上這幾行。以後它交給你之前，會自己先檢查一次。

```markdown
   寫完執行 check.py。
   沒過就再改，
   最多改 3 次。
```

**什麼事適合用 Loop？** 對或錯查得出來的事。改文章、選照片這類，每次給你看一版比較合適。

<details markdown="1">
<summary>助手有現成的 /goal，還要自己寫嗎？</summary>

Claude Code、Codex 和 Antigravity 都有 `/goal`，可以設一個目標，讓助手一直做到達成。用之前，一樣要先說清楚三件事：能改哪些檔案、用什麼檢查、最多試幾次。

Antigravity 的 `/goal` 沒有次數上限，更要自己寫明。想提早結束，Claude Code 輸入 `/goal clear`，Antigravity 直接請它停止目前的目標。

<small>官方說明查核 · 2026-12-30 UTC · 沒有實測：[Claude Code](https://code.claude.com/docs/en/goal)、[Codex](https://learn.chatgpt.com/docs/developer-commands?surface=cli)、[Antigravity](https://antigravity.google/docs/commands/goal/)</small>

</details>


<a id="advanced-choice"></a><a id="ledger-options"></a>
## ⚖ 選修：還要再加一道檢查嗎？

同一件事，有檢查和沒檢查各做三次，看哪邊錯得少、哪邊比較慢。

- [請另一個助手挑錯](review-and-trim.md#review)
- [比較進階設計](07.5-advanced-agentic-concepts.md)
- [子助手怎麼分工](../resources/coding-agent-reference.md#track-b-start)
- [Anthropic 怎麼取捨檢查步驟](https://www.anthropic.com/research/harness-design-long-running-apps)

<a id="for-track-c"></a>
## 🧭 走路線 C？換成程式怎麼寫

<div align="center" markdown="1">

| 問自己 | 路線 B 怎麼設 | 路線 C 怎麼寫 |
|:---|:---|:---|
| **它能碰什麼？** | 權限模式、開哪個資料夾 | 只把需要的函式交給模型 |
| **誰來檢查？** | 檢查程式或 Hook，再加上你 | 程式先驗證再用 |
| **什麼時候停？** | 寫在提示詞裡，自己看紀錄 | `for` 迴圈的次數上限 |

</div>

<details markdown="1">
<summary>用程式寫一次同樣的 Loop</summary>

這支程式不用模型，先用三個寫好的答案假裝。存成 `guarded_loop.py`，執行 `python guarded_loop.py`。

```python
MAX_TRIES = 3
CAN_EDIT = {"notice.txt"}
FREE = {"週五": 4, "週六": 7, "週日": 6}

# 假裝是模型：改錯檔案、選錯天、選對天
answers = [
    ("replies.csv", "週六"),
    ("notice.txt", "週日"),
    ("notice.txt", "週六"),
]


def check(day):
    """選的那天，要是最多人有空的。"""
    return FREE[day] == max(FREE.values())


for attempt in range(MAX_TRIES):
    file, day = answers[attempt]
    print(f"第 {attempt + 1} 次：", end="")
    if file not in CAN_EDIT:
        print(f"擋下，不能改 {file}")
    elif check(day):
        print(f"約{day}，通過，停")
        break
    else:
        print(f"約{day}，沒過")
else:
    print("試滿了，停下來問人")
```

```text
第 1 次：擋下，不能改 replies.csv
第 2 次：約週日，沒過
第 3 次：約週六，通過，停
```

- `CAN_EDIT` 是**邊界**，由程式擋下，不靠提示詞。
- `check()` 是 **Harness** 裡的檢查，不問模型「你做對了嗎」。
- `MAX_TRIES` 是**停止條件**。改成 `2` 再跑一次，最後一行會變成「試滿了，停下來問人」。

接上真的模型時，把 `answers[attempt]` 換成 [C1 的模型呼叫](03-tool-use-and-hello-agent.md)，再把沒過的原因傳回去。

</details>

## 📖 想多懂一點？這些都免費

先挑一個就好。論文是英文的，看開頭的摘要就夠。

<table align="center">
<thead><tr><th scope="col">你可能會想問</th><th scope="col">可以看這個</th></tr></thead>
<tbody>
<tr><th scope="row">Loop 每一圈在做什麼？</th><td>課程　<a href="https://huggingface.co/learn/agents-course/en/unit1/agent-steps-and-structure">Hugging Face：想、做、看結果</a><br>英文。用查天氣的例子走一圈。</td></tr>
<tr><th scope="row">Claude Code 的 Loop 怎麼跑？</th><td>文件　<a href="https://code.claude.com/docs/en/agent-sdk/agent-loop">Agent loop</a><br>英文。看工具的結果怎麼影響下一步。</td></tr>
<tr><th scope="row">只換 Harness，差很多嗎？</th><td>論文　<a href="https://arxiv.org/abs/2405.15793">SWE-agent</a><br>替模型設計好操作方式，改檔案、跑測試都明顯變強。</td></tr>
</tbody>
</table>

<small>內容查核 · 2026-12-30 UTC</small>

## 🎯 精選 Projects

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="邊界、Harness 與 Loop 的學習資源" data-stage-projects="true">
<table align="center">
<thead>
<tr><th scope="col">分類</th><th scope="col">Project</th><th scope="col">推薦度</th><th scope="col">適合誰</th><th scope="col">先注意什麼</th></tr>
</thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Harness</th><td><a href="https://github.com/ai-boost/awesome-harness-engineering">awesome-harness-engineering</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想按主題找更多文章</td><td>CC0 授權。先挑一個主題看</td></tr>
<tr><td><a href="https://github.com/humanlayer/12-factor-agents">12-factor-agents</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想自己做 Agent，從第 7 條看怎麼停下來問人</td><td>英文。文字是 CC BY-SA 4.0，程式是 Apache-2.0</td></tr>
</tbody>
</table>
</div>

<small>資料查核：2026-12-30 UTC</small>

<a id="shared-check"></a>
## ✅ 往下走之前的自我檢查

- [ ] 助手想改 `replies.csv`，沒有改成功。
- [ ] `check.py` 從三項沒過，變成全部通過。
- [ ] 換成沒有一天可以的回覆，它會停下來問我。

一份回覆對了，換別的回覆也會對嗎？[下一頁](review-and-trim.md)先請另一個助手挑錯，路線 B 再到 [B5](../tracks/cli/A3-cli-production.md) 用六題考題驗收。
