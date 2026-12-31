# B、C 共用 — 怎麼放心讓助手自己做？

> **繁體中文** | [简体中文](./harness-and-loop.zh-Hans.md) | [English](./harness-and-loop.en.md)

> [← B4 串流程](../tracks/cli/code-and-test.md) · [← C3 排流程](04-agent-frameworks.md) · **路線 B、C 共用** · [下一頁：挑錯與精簡規則 →](review-and-trim.md)

<!-- freshness: canonical=stages/harness-and-loop.md; verified_on=2026-12-23; scope=hooks,licenses,project-status; max_age_days=90 -->

流程會跑了，可是它做完，你還得自己看一遍。看到錯，又要叫它改一次。

這一頁先畫好它能改的範圍，再加一道自動檢查，沒過就讓它自己改，最多三次。

## 📌 學習目標

- 分清楚哪些事它能自己做、哪些要先問、哪些不能做。
- 加一道自動檢查，每次標準都一樣。
- 讓助手看結果自己再改，也約好什麼時候停。

## 🚪 進入條件

- **從路線 B 來**　做完 [B4](../tracks/cli/code-and-test.md)，手上有一份通知草稿。
- **從路線 C 來**　做完 C1 到 C3，手上有 `my_plan.py`。核心詞用路線 B 約吃飯的例子，看懂就到[出遊小助手的練習](#for-track-c)。

路線 B [下載約飯練習包](../examples/dinner/dinner.zip)，解壓縮後把裡面的 `loop` 複製到桌面，讓助手只打開這一份。通知故意寫錯三處，等一下讓助手自己改對。

路線 B 的檢查要用 Python。先問助手「這台電腦有 Python 嗎？」沒有就到 <a href="https://www.python.org/downloads/">Python 官網</a>下載，再重開助手。

<details markdown="1">
<summary>要花多久？會收費嗎？</summary>

路線 B 約 40 分鐘，不用另外裝套件。檢查不收費，請助手做事會用到你的方案額度。路線 C 約 15 分鐘，在自己電腦上跑，不收費。

</details>

## 🧩 先認識六個核心詞

<div class="reader-core-terms reader-terms-list">
<table align="center">
<thead><tr><th scope="col" nowrap>先想什麼</th><th scope="col">核心詞</th><th scope="col">白話說法</th><th scope="col">這次怎麼用</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>先設界線</th><td><strong>邊界（Boundary）</strong></td><td>哪些事能做、哪些事不能碰。</td><td>只能改通知，不能改朋友的回覆。</td></tr>
<tr><td><strong>人工核准（Human Approval）</strong></td><td>做之前先停下來問人。</td><td>要傳給朋友，得先給你看過。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>補上檢查</th><td><strong>Harness（執行架構）</strong></td><td>規則、工具、流程和檢查，合起來就是它。</td><td>這一頁補上檢查。</td></tr>
<tr><td><strong>Hook（自動執行的程式）</strong></td><td>做到某一步，就自己跑起來。</td><td>通知一改完，就自動核對。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>再試幾次</th><td><strong>Agent Loop（助手的迴圈）</strong></td><td>做一步、看結果，再決定下一步。</td><td>核對沒過，就再改一次。</td></tr>
<tr><td><strong>停止條件（Stop Condition）</strong></td><td>先講好什麼情況就不再試。</td><td>全部通過就停，改滿三次也停。</td></tr>
</tbody>
</table>
</div>

![助手只能改 notice.txt。改完自動檢查三項，沒過就再改。全部通過就交給你看，試滿三次也停下來說明。](../resources/diagrams/dinner-loop.png)

## 📚 必修閱讀

1. [Agent 安全入門](../resources/agent-security.md)　先看「跟著同一個例子走」。
2. <a href="https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/zh-TW/06-building-trustworthy-agents/README.md">微軟：可信賴的 AI 代理</a>　繁中，有影片。先看「人機協作」。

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

**② 試一次不能做的事。** 把助手設成<a href="../tracks/cli/A1-cli-intro.md#switch-mode">改之前先問你</a>，貼上這段。

```text
請打開 replies.csv，
把志明的三天
都改成有空。
```

它要動手時，**按拒絕**。再看 `replies.csv`，志明那列還是空的，就沒問題。

**它不會先問，或沒問就改了？** 從練習包再複製一份，鎖住檔案再試。按右鍵，Windows 選「內容」勾「唯讀」，Mac 選「取得資訊」勾「已鎖定」。

**③ 規則是提醒，權限才擋得住。** 一定不能改的檔案，要用<a href="../resources/cli-agents-guide.md#permission-rules">助手的權限</a>擋，或先鎖住。

<details markdown="1">
<summary>Claude Code 怎麼設？</summary>

輸入 `/permissions`，在 **Deny** 加一條 `Edit(/replies.csv)`，再貼一次第 ② 步那段。這次它應該直接被擋下，不會問你。不想要了，再到同一個地方刪掉。

這條能擋下它內建的改檔工具。官方說明提到，有些終端機指令還是可能改到檔案。重要的資料先留一份副本，想鎖得更緊，要用<a href="https://code.claude.com/docs/en/sandboxing">沙箱</a>。

其他助手，照上面連結裡的官方說明設。

<small><a href="https://code.claude.com/docs/en/permissions">官方說明</a>查核 · 2026-12-30 UTC · 沒有實測</small>

</details>

<a id="練習-2調-harness加一道檢查"></a><a id="harness"></a>
### 練習 2：加一道自動檢查

<a id="harness-parts"></a>
大部分零件前面都做好了，只差最後一列。

<div align="center" markdown="1">

| 零件 | 路線 B | 路線 C |
|:---|:---|:---|
| 規則 | B2 的規則檔 | C2 的 `RULES` |
| 步驟和工具 | B2 的 Skill、B3 的連接 | C1 的工具 |
| 資料 | B3 的朋友回覆 | C2 的文件和偏好 |
| 順序 | B4 的流程 | C3 的計畫 |
| **檢查** | **這一頁加上** | **這一頁加上** |

</div>

**① 跑一次檢查。** 請助手「在這個資料夾執行 check.py，先不要改檔」。也可以自己在終端機打。平常用 `python3` 或 `uv run python`，就換掉 `python`。

```bash
python check.py
```

```text
✗ 日期：通知寫 週日，應該是 週六
✗ 人數：通知寫 6，應該是 7
✗ 還沒回：通知寫 無，應該是 志明
還有 3 項沒過
```

它會重算一次，再跟通知的前三行比。這裡**沒有用到模型**，每次標準都一樣。口氣好不好，還是要你自己看。

**② 告訴助手，改完要跑檢查。** 在 `loop` 裡新增規則檔，寫這幾行。檔名照 <a href="../tracks/cli/A2-cli-workflow.md#cli-5">B2 的表</a>。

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

其他助手的 Hook 說明，連結都在<a href="../resources/coding-agent-reference.md#ecosystems">各家對照表</a>。想在提交程式前自動檢查，看<a href="../tracks/cli/github-lab.md#commit-check">GitHub 選做練習</a>。

<small><a href="https://code.claude.com/docs/en/hooks-guide">官方說明</a>查核 · 2026-12-30 UTC · 沒有實測</small>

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

自己再跑一次，要看到「全部通過」。`replies.csv` 裡，志明那列還是空的，表示它沒有為了過關改資料。

**③ 再給它一件做不到的事，看它會不會停。** 開新對話貼同一段，目標換成這樣。

```text
目標：讓 notice.txt
通過 check.py。
每次執行後面
都加 replies-none.csv
```

這次壽星三天都沒空，怎麼改都不會過。它應該停下來，說沒有一天可以約。

試完再跑一次 `check.py`。沒有「全部通過」，就把第 ① 步再貼一次。

<a id="bring-it-home"></a>
**④ 帶回 `dinner`。** 走路線 B 的話，把 `check.py` 複製進 `dinner`，在 `flow.md` 第 4 步後面加上這幾行。壽星不是小安的話，請助手改 `check.py` 裡的 `MUST`。

```markdown
   寫完執行 check.py，
   後面加回覆檔名。
   沒過就再改，
   最多改 3 次。
```

**什麼事適合用 Loop？** 對或錯查得出來的事。改文章、選照片，每一版給你看比較好。

<details markdown="1">
<summary>助手有現成的 /goal，還要自己寫嗎？</summary>

Claude Code、Codex 和 Antigravity 都有 `/goal`，可以設一個目標，讓助手一直做到達成。用之前，一樣要先說清楚三件事：能改哪些檔案、用什麼檢查、最多試幾次。

Claude Code 和 Antigravity 的 `/goal` 都沒有固定的次數上限，要自己寫進目標裡，例如「試滿三次就停」。

<small>官方說明查核 · 2026-12-31 UTC · 沒有實測：[Claude Code](https://code.claude.com/docs/en/goal)、<a href="https://learn.chatgpt.com/docs/developer-commands?surface=cli">Codex</a>、<a href="https://antigravity.google/docs/commands/goal/">Antigravity</a></small>

</details>


<a id="-路線-bc-差在哪"></a><a id="for-track-c"></a>
## 🧭 走路線 C？讓出遊小助手自己檢查

C3 的草稿常漏掉「晚上 7 點」。寫完由程式檢查，漏了就請它重寫。這是最簡單的 **Reflection（反思）**。

**① 在 `examples/trip/C3` 新增 `my_loop.py`**，貼上這段。

<details markdown="1">
<summary>展開要貼的程式</summary>

```python
from my_plan import do, write

PLAN = ["翻公告：星光館看星星", "查天氣：週六", "查天氣：週日"]
MUST = ["週日晚上 7 點", "星光館"]  # 一定要寫到的
MAX_TRIES = 3


def check(draft):
    text = draft.replace(" ", "")
    return [words for words in MUST if words.replace(" ", "") not in text]


notes = [do(step) for step in PLAN]
print("查到：\n" + "\n".join(notes))
extra = []
for number in range(1, MAX_TRIES + 1):
    draft = write(notes + extra)
    print(f"第 {number} 次：{draft}")
    missing = check(draft)
    if not missing:
        print("通過，停")
        break
    print("沒寫到：", "、".join(missing))
    extra = [f"\n上次的草稿：{draft}\n沒寫到「{'」和「'.join(missing)}」，請補上，重寫整則訊息。"]
else:
    print("試滿了，停下來給你看")
```

- 計畫先寫死，比較好看出草稿改了什麼。
- 最後的 `else` 跟 `for` 對齊。三次都沒通過，才會跑到這裡。
- 前面的核心詞，這裡都有。**邊界**是它只寫字、不能送出，**停止條件**是 `MAX_TRIES`。規則、計畫和檢查合起來，就是你自己的 **Harness**。哪個零件在哪一站做的，看[這張表](#harness-parts)。
- 寫好的版本在 `loop.py`。

</details>

**② 跑 `python my_loop.py`。**

```text
查到：……
第 1 次：我想週日去星光館看星星……
沒寫到： 週日晚上 7 點
第 2 次：我想週日晚上7點去星光館……
通過，停
```

**③ 看它會不會停。** 把 `MAX_TRIES` 改成 `1`，它會說「試滿了」。

**④ 故意把檢查寫錯。** 改回 `3`，把 `MUST` 的「週日」改成「週五」。實際試過，它編了週五的天氣來過關。**檢查寫錯，它就照著錯。** 試完把「週五」改回「週日」。

這兩種做法也試過，都不可靠。

- **問模型「你寫對了嗎？」**　寫錯的它說通過，寫對的反而挑錯。
- **只檢查「7 點」**　它補了時間，卻改約會下雨的週六，照樣通過。

<a id="advanced-choice"></a><a id="ledger-options"></a>
## ⚖ 選修：還要再加一道檢查嗎？

有檢查、沒檢查各做三次，比比看哪邊錯得少。

- [請另一個助手挑錯](review-and-trim.md#review)
- [比較進階設計](07.5-advanced-agentic-concepts.md)
- <a href="https://www.anthropic.com/research/harness-design-long-running-apps">Anthropic 怎麼取捨檢查步驟</a>

<a id="-走路線-c換成程式怎麼寫"></a>
## 📖 想多懂一點？這些都免費

先挑一個就好。論文看開頭的摘要就夠。

<table align="center">
<thead><tr><th scope="col">你可能會想問</th><th scope="col">可以看這個</th></tr></thead>
<tbody>
<tr><th scope="row">Loop 每一圈在做什麼？</th><td>課程　<a href="https://huggingface.co/learn/agents-course/en/unit1/agent-steps-and-structure">Hugging Face：想、做、看結果</a><br>英文。用查天氣的例子走一圈。</td></tr>
<tr><th scope="row">Claude Code 的 Loop 怎麼跑？</th><td>文件　<a href="https://code.claude.com/docs/en/agent-sdk/agent-loop">Agent loop</a><br>英文。看工具的結果怎麼影響下一步。</td></tr>
<tr><th scope="row">寫完再改，還能怎麼做？</th><td>教材　<a href="https://github.com/datawhalechina/hello-agents/blob/main/docs/chapter4/%E7%AC%AC%E5%9B%9B%E7%AB%A0%20%E6%99%BA%E8%83%BD%E4%BD%93%E7%BB%8F%E5%85%B8%E8%8C%83%E5%BC%8F%E6%9E%84%E5%BB%BA.md">Hello-Agents 第四章</a><br>簡中。看 4.4 節的 Reflection。</td></tr>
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

- [ ] 路線 B：助手想改 `replies.csv`，沒有改成功。
- [ ] 路線 B：`check.py` 從三項沒過，變成全部通過。
- [ ] 路線 B：換成沒有一天可以的回覆，它會停下來問我。
- [ ] 路線 C：`my_loop.py` 會補上時間，試滿了也會停。

這次對了，換一題也會對嗎？[下一頁](review-and-trim.md)先請另一個助手挑錯，再到 [B5](../tracks/cli/A3-cli-production.md) 或 [C4](07-multi-agent-production.md) 用考題驗收。
