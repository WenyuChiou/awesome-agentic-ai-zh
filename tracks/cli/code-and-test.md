# B4 — 每次約飯都要叫好幾次，能一次交代完嗎？

> **繁體中文** | [简体中文](./code-and-test.zh-Hans.md) | [English](./code-and-test.en.md)

<a id="b2--改完程式怎麼知道沒弄壞"></a>
<a id="b4--二月比一月少花多少讓記帳本做一份月報"></a>

> [← B3 接工具](../../stages/05-claude-code-ecosystem.md) · **路線 B · 用 Coding Agent** · [下一站：B、C 共用](../../stages/harness-and-loop.md)

<!-- freshness: canonical=tracks/cli/code-and-test.md; verified_on=2026-12-30; scope=licenses,project-status,availability; max_age_days=90 -->

回覆進得來了。可是每約一次飯，你還是要說「讀回覆」「算日期」「寫通知」，它做完，你再說下一件。

這一站，你會把這些事排成一條流程，交代一次就好。遇到該由你決定的事，它會停下來問你。

B3 的網頁給人點，流程給助手跑，會連通知一起寫好。兩邊算出來的日期要一樣。

## 📌 學習目標

- 把幾件事排成一條流程，也寫下遇到特別情況怎麼走。
- 決定哪些事交給助手，哪些要先問你。
- 請第二個助手獨立算一次，找出哪裡不一樣。
- 說得出 **Harness** 是由哪幾樣東西組成的。

## 🚪 進入條件

接著用 [B3](../../stages/05-claude-code-ecosystem.md) 的 `dinner` 資料夾。中途加入的話，可以[下載約飯練習包](../../examples/dinner/dinner.zip)，解壓縮後把裡面的 `B3` 複製到桌面，改名成 `dinner`。

再把練習包 `B4` 裡，三個 `replies` 開頭的檔案複製進來。三種情況，等一下會輪流試。

<details markdown="1">
<summary>要花多久？會收費嗎？</summary>

約一小時，不用裝東西。請助手做事的部分，照你的方案計算額度。

</details>

<a id="-先認識五個核心詞"></a>
## 🧩 先認識四個核心詞

<div class="reader-core-terms reader-terms-list">
<table align="center">
<thead><tr><th scope="col" nowrap>先想什麼</th><th scope="col">核心詞</th><th scope="col">白話說法</th><th scope="col">這次怎麼用</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>怎麼走</th><td><strong>流程（Workflow）</strong></td><td>把要做的事排好順序寫下來，下次照著同一套走。</td><td>這次寫成 <code>flow.md</code>。</td></tr>
<tr><td><strong>條件分支（Conditional Branch）</strong></td><td>看結果決定走哪條路。</td><td>兩天一樣多人，就停下來問你。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>誰來確認</th><td><strong>子助手（Subagent）</strong></td><td>另外開的一個助手。</td><td>請它獨立算一次，不看第一個助手的答案。</td></tr>
<tr><td><strong>人工核准（Human Approval）</strong></td><td>重要的一步先停住，等你說「可以」才往下。</td><td>通知先給你看過。</td></tr>
</tbody>
</table>
</div>

## 📚 必修閱讀

1. <a href="https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/zh-TW/07-planning-design/README.md">微軟：規劃設計</a>　繁中，有影片。看「任務分解」，練習 1 會用到。
2. <a href="https://www.anthropic.com/engineering/building-effective-agents">Anthropic：怎麼做出有效的 Agent</a>　英文。先看固定流程和 Agent 差在哪裡，不用讀完。

<a id="ledger-b4"></a><a id="dinner-b4"></a>

## 🛠 動手練習

### 練習 1：把步驟寫成一張流程

整條流程長這樣。藍色是助手做的，橘色由你決定。

![助手先讀回覆、算日期、擬通知。沒有一天可以，或兩天一樣多時，停下來問你。通知擬好後，也要等你說可以。](../../resources/diagrams/dinner-flow.png)

把它存成 `dinner/flow.md`。可以改成你自己的順序，但**每條路最後都要有去處**，不然助手會自己猜。

跟 Skill 差在哪？Skill 由助手判斷何時用，`flow.md` 要你說才會用。

```markdown
# 約一次飯

1. 讀我指定的回覆檔。
2. 算每天幾個人有空。
   壽星沒空的日子
   先拿掉。
3. 看結果怎麼走：
   - 只有一天最多：
     往下做。
   - 兩天一樣多：
     停下來問我哪天，
     選好再往下做。
   - 沒有一天可以：
     停下來問我
     要不要換日期。
4. 寫一份 notice.txt，
   前三行固定是
   日期：
   人數：
   還沒回：
   下面再寫通知。
5. 給我看草稿。
   我說可以才算完成，
   不要自己傳出去。
```

<a id="recipe-run"></a>
### 練習 2：交代一次，看它走哪條路

**① 先試平常的情況。**

```text
請照 flow.md
約一次飯。
回覆在 replies.csv，
壽星是小安。
```

它應該一路做到寫好草稿，再停下來給你看。打開 `notice.txt`，前三行會像這樣。

```text
日期：週六
人數：7
還沒回：志明
```

**② 換兩份回覆。** 開新對話，貼同一段話，只換檔名。

<table align="center">
<thead><tr><th scope="col">換成這份</th><th scope="col">裡面的情況</th><th scope="col">它應該怎麼做</th></tr></thead>
<tbody>
<tr><td><code>replies-tie.csv</code></td><td>週六、週日都是 4 人</td><td>停下來，問你選哪天</td></tr>
<tr><td><code>replies-none.csv</code></td><td>壽星小安三天都沒空</td><td>停下來，問你要不要換日期</td></tr>
</tbody>
</table>

看到它停下來問，這次就成功了，不用回答。

**它沒停，直接幫你選了一天？** 回到 `flow.md`，把那一步寫得更清楚，再用同一份回覆試一次。最後用 `replies.csv` 重跑一次，把 `notice.txt` 換回週六那份。

<a id="second-helper"></a>
### 練習 3：請第二個助手算一次

讓同一個助手檢查自己的答案，它很容易順著剛才的想法再看一遍。可以另開一個對話，只給它原始的回覆。

```text
請只讀 replies.csv。
壽星是小安。
1. 每天幾個人有空？
2. 該約哪一天？
3. 誰還沒回？
不要看 notice.txt，
也不要改檔。
```

跟 `notice.txt` 比一比。都一樣，再往下走。不一樣，就請兩邊各列出那天算了哪些人，看差在誰身上。

<details markdown="1">
<summary>能不能讓助手自己派第二個？</summary>

可以。很多助手有**子助手**功能，你說「請派一個子助手，只看 replies.csv 獨立算一次」，它就會另外開一個來做。各家做法看 [Codex 子助手](https://learn.chatgpt.com/docs/agent-configuration/subagents)、[Claude Code 工作流程](https://code.claude.com/docs/en/workflows)、[Copilot CLI 的 /fleet](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/speed-up-task-completion) 或 [各家對照](../../resources/coding-agent-reference.md#ecosystems)。

<small>功能與方案查核 · 2026-12-30 UTC</small>


</details>

<a id="human-approval"></a>
### 練習 4：送出前，留給你決定

看草稿時，建議看這四件事。

- 日期和人數，跟第二個助手算的一樣嗎？
- 名字有沒有寫錯，有沒有漏掉還沒回的人？
- 有沒有寫到不該讓大家知道的事？
- 讀起來像你說的話嗎？

有問題就請它改，都對了再說「可以」。這次由你自己貼到群組。

以後就算接了能傳訊息的工具，也建議保留這一步。**檔案改錯能還原，訊息送出去就收不回來了。**

<a id="harness-name"></a>
## 🧩 這些加起來，就叫 Harness

回頭看看資料夾，你已經準備了不少東西。

![模型負責讀懂你的話。旁邊有規則和 Skill、工具、流程、權限和核准，這些合起來就是 Harness。](../../resources/diagrams/dinner-harness.png)

模型讀懂你的話，決定下一步做什麼。你替它準備的規則、工具、流程和權限，合起來就叫**執行架構（Harness）**。把模型想成廚師，Harness 就是整間廚房。

以後換了新模型，這些還是用得上，值得慢慢調。

<a id="ledger-options"></a>
## 🧭 選做｜用同一套方法，做第二個作品

- [做一個記帳本](../../examples/ledger/README.md)　匯入帳單、按月算總額，練習包裡每一版都有。
- [修好一份買菜清單](shopping-list-lab.md)　想看懂程式改了哪裡、學 Git 和測試，從這裡開始。
## 📖 想多懂一點？這些都免費

先挑一個就好。論文是英文的，看開頭的摘要就夠。

<table align="center">
<thead><tr><th scope="col">你可能會想問</th><th scope="col">可以看這個</th></tr></thead>
<tbody>
<tr><th scope="row">什麼時候才需要第二個助手？</th><td>課程　<a href="https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/zh-TW/08-multi-agent/README.md">微軟：多代理設計模式</a><br>繁中，有影片。先看「適合使用多代理程式的情境」。</td></tr>
<tr><th scope="row">流程還有哪些排法？</th><td>GitHub　<a href="https://github.com/anthropics/claude-cookbooks/tree/main/patterns/agents">claude-cookbooks 的範例</a><br>跟必修閱讀第 2 篇對照著看。</td></tr>
<tr><th scope="row">請它自己再檢查一次，不行嗎？</th><td>論文　<a href="https://arxiv.org/abs/2310.01798">LLMs Cannot Self-Correct Reasoning Yet</a><br>沒有外面的回饋，模型很難自己改對，有時還越改越錯。</td></tr>
</tbody>
</table>

<small>內容查核 · 2026-12-30 UTC</small>

<a id="-測試結果不對怎麼查"></a><a id="一張帳單兩個總數"></a><a id="想再找人核對一次嗎"></a><a id="練習-1用-git-記下第一版"></a><a id="練習-2換到二月看看哪裡算錯"></a><a id="練習-3先問原因還不要改"></a><a id="練習-4讓它修"></a><a id="練習-5自己驗收四件事"></a><a id="練習-6換個月份再還原"></a><a id="選做想自己看懂程式改了哪裡"></a><a id="save-point"></a><a id="red-light"></a><a id="ask-why"></a><a id="fix-it"></a><a id="check-it"></a><a id="try-another"></a>
<a id="練習-1先存檔再動手"></a><a id="練習-2跑測試看見紅燈"></a><a id="練習-6換一種食材再還原"></a><a id="-卡住了先看是哪一種"></a>
<a id="ledger-reading"></a>

## 🎯 精選 Projects

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="流程與分工的學習資源" data-stage-projects="true">
<table align="center">
<thead>
<tr><th scope="col">分類</th><th scope="col">Project</th><th scope="col">推薦度</th><th scope="col">適合誰</th><th scope="col">先注意什麼</th></tr>
</thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">排流程、分工</th><td><a href="https://github.com/anthropics/claude-cookbooks">claude-cookbooks</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td>想看固定流程和多個助手分工的官方範例</td><td>範例用 Python 寫，先看說明就好</td></tr>
<tr><td><a href="https://github.com/obra/superpowers">superpowers</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td>想看規劃、動手、檢查怎麼接成一條流程</td><td>內容很多，先挑一個 Skill 讀</td></tr>
</tbody>
</table>
</div>

想看更多派工的寫法，有一份[子助手範例集](../../resources/subagent-cookbook.md)。

<small>資料查核：2026-12-30 UTC</small>

<a id="b2-check"></a>

<a id="-進-b3-前的自我檢查"></a><a id="-b4-自我檢查"></a>
## ✅ 往下走之前的自我檢查

- [ ] 我只交代一次，助手就把 `replies.csv` 做成 `notice.txt`。
- [ ] 換成另外兩份回覆，它會停下來問我。
- [ ] 第二個助手算的，跟第一個一樣。
- [ ] 我說得出 Harness 包含哪些東西。

還差一塊。它改完，你還得自己核對。查到錯，又要叫它再改一次。到 [B、C 共用](../../stages/harness-and-loop.md)，讓它自己查、自己改，也知道什麼時候該停。
