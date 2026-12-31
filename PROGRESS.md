# 學習進度追蹤 / Progress Tracker

> **繁體中文** | [简体中文](./PROGRESS.zh-Hans.md) | [English](./PROGRESS.en.md)

從 Stage 0 開始，再選一條路線。想用手機交代小事選 **路線 A**，想請助手改檔案或寫程式選 **路線 B**，想自己做 Agent 選 **路線 C**。

**怎麼用這份清單**

1. 第一次接觸 AI 代理人？從 [Stage 0](stages/00-foundations.md) 開始。想直接試用 App？先[整理下週的訊息](tracks/personal/A1-read-messages.md)。
2. 看這一章的**學習目標**和進入條件，做第一個練習。
3. 把清單複製到自己的筆記，或在 GitHub 複製專案（Fork）。通過章末的**自我檢查**，就在自己的副本打勾。**進度留給自己看，不用交作業。**

> 還沒決定？比較[三條學習路線](README.md#-課程地圖)，或挑一個[跟工作有關的練習](#依角色挑練習)。有問題可以到 [Discussion](https://github.com/WenyuChiou/awesome-agentic-ai-zh/discussions) 提問。

---

<a id="共用基礎兩條軌道都要"></a>
<a id="共用基礎終端機和開發課程"></a>

## 共用基礎

這四章用手機就能學。想寫程式，再看當中的程式範例。

- [ ] [**Stage 0 — 認識 AI 代理人**](stages/00-foundations.md)　我能舉例說明什麼是個人助手，也用三筆餐費算出花了多少、能報多少。
- [ ] [**Stage 1 — 認識語言模型**](stages/01-llm-basics.md)　我能說明為什麼提到下雨，模型更容易想到雨傘，也知道休館日要去哪裡查。
- [ ] [**Stage 2 — 提示詞設計**](stages/02-prompt-engineering.md)　我用提示詞排過東京行程，改了一個條件，再核對結果。
- [ ] [**Stage 3 — 工具、連接、技能與記憶**](stages/tools-and-skills.md)　我知道助手什麼時候要用工具、連帳號，什麼時候該先問我。換一道菜，也能照著同一份步驟清單找出缺的食材。

---

<a id="track-a--只用-app"></a>
<a id="路線-a--直接用-ai-agent"></a>
## 路線 A · 用 Personal Agent

- [ ] 我能[把一堆訊息整理成下週清單](tracks/personal/A1-read-messages.md)，沒寫的標「待確認」。（A1）
- [ ] 我會[跟行事曆對時間](tracks/personal/A2-check-calendar.md)，也知道怎麼把權限收回來。（A2）
- [ ] 我能[把做法存成 Skill](tracks/personal/A3-save-the-method.md)，換一週的訊息也能用。（A3）
- [ ] 我[設好每週日的排程或鬧鐘](tracks/personal/A4-every-sunday.md)，也知道怎麼暫停。（A4）

做完 A1 就可以做專題，[用助手比價](CAPSTONE.md#track-a-project)，不用學終端機。

---

<a id="track-a--cli-power-user"></a>

<a id="track-a--讓助手讀檔和檢查修改"></a>
<a id="路線-b--用-coding-agent-開發"></a>
## 路線 B · 用 Coding Agent

從 B1 開始，跟助手一起做同一個約飯網頁。Git 是選做。

- [ ] **[B1](tracks/cli/A1-cli-intro.md)** 我請助手問完問題，做出約飯網頁的草稿，也記下還缺哪三樣。
- [ ] **[B2](tracks/cli/A2-cli-workflow.md)** 開新對話不用重講，它也知道沒回覆不算有空。草稿的三個缺口都補好了，還有一個核對用的 Skill。
- [ ] **[B3](stages/05-claude-code-ecosystem.md)** 我匯入 `replies.csv`，看到 4、7、6 人。助手讀資料時，沒有照著備註裡的話去改。自己設 MCP 連線選做。
- [ ] **[B4](tracks/cli/code-and-test.md)** 我交代一次，它就把回覆做成通知草稿。遇到同票，它會停下來問我。
- [ ] **[B、C 共用](stages/harness-and-loop.md)** 我知道助手能改哪些檔案，也看過它自己檢查、自己改，試滿三次就停。
- [ ] **[B、C 共用（第二頁）](stages/review-and-trim.md)** 我請另一個助手找出可能漏掉的情況，也自己核對過。
- [ ] **[B5](tracks/cli/A3-cli-production.md)** 六題考題全部通過。朋友沒有問我，也用得起來。GitHub 選做。
- [ ] **[操作網頁](stages/08-agent-interfaces.md)**（選修，建議在 B5 後學）我能說出助手操作瀏覽器時，哪些步驟要先問我。

---

<a id="track-b--agent-builder"></a>
<a id="路線-c--自己建一套-agentic-workflow"></a>
## 路線 C · 自己做 Agent

> 想自己打造助手？先讓它用一個工具，再試著把幾個步驟接成工作流程。

- [ ] [**C1 — 工具與迴圈**](stages/03-tool-use-and-hello-agent.md)　我寫的助手會自己查週六和週日的天氣，查完就停。
- [ ] [**C2 — 查資料、記偏好**](stages/06-memory-rag.md)　我的助手先找公告再回答，也只存我同意的偏好。
- [ ] [**C3 — 排流程**](stages/04-agent-frameworks.md)　我的助手先列步驟再做，沒等到我的 `y` 就不送出。
- [ ] **[B、C 共用](stages/harness-and-loop.md)** 我能替自己的流程寫好邊界、檢查和停下來的條件。
- [ ] **[B、C 共用（第二頁）](stages/review-and-trim.md)** 我請另一個助手挑過錯，也試過少寫一句系統提示。
- [ ] [**C4 — 上線**](stages/07-multi-agent-production.md)　每次改完都用六題重考，也查得到哪一步出錯。斷電重跑，朋友還是只收到一則。
- [ ] [**B3 — 分工查資料（取自路線 B，在這裡可選做）**](resources/coding-agent-reference.md#track-b-start)　請另一個助手查資料前，我知道要先確認哪三件事。
- [ ] [**進階設計（選修，B、C 共用）**](stages/07.5-advanced-agentic-concepts.md)　我能說出多加一道檢查值不值得。
- [ ] [**操作網頁與電腦（選修）**](stages/08-agent-interfaces.md)　我知道哪些網頁操作要先問我，也看得懂執行紀錄。

---

<a id="選一條-audience-branch對應你的身分"></a>

## 依角色挑練習

> 挑一個跟你工作或生活有關的角色，試著把剛學到的方法用在自己的事情上。

- [ ] <img class="course-symbol" src="resources/ui/course/researcher.webp" width="28" height="28" align="absmiddle" alt=""> [**研究人員**](branches/for-researcher.md)
- [ ] <img class="course-symbol" src="resources/ui/course/developer.webp" width="28" height="28" align="absmiddle" alt=""> [**開發者**](branches/for-developer.md)
- [ ] <img class="course-symbol" src="resources/ui/course/reading.webp" width="28" height="28" align="absmiddle" alt=""> [**學生、自學的人**](branches/for-student.md)
- [ ] <img class="course-symbol" src="resources/ui/course/teacher.webp" width="28" height="28" align="absmiddle" alt=""> [**教師**](branches/for-teacher.md)
- [ ] <img class="course-symbol" src="resources/ui/course/knowledge-worker.webp" width="28" height="28" align="absmiddle" alt=""> [**知識工作者**](branches/for-knowledge-worker.md)
- [ ] <img class="course-symbol" src="resources/ui/course/everyday-users.webp" width="28" height="28" align="absmiddle" alt=""> [**日常使用者**](branches/for-everyday-users.md)

---

## 結業專題 / Capstone

結業專題選一條路線就好。[看題目和評分表](CAPSTONE.md)

- [ ] **路線 A、B 專題** — 我核對了兩批信和商品頁，更新同一份 Excel，能說明兩版週報為什麼不同。[看題目](CAPSTONE.md#track-a-project)
- [ ] **路線 C 專題** — 我做了一個比價工具。它會等我確認才改表。更新失敗能回到上一版。別人照著做也能得到一樣的結果。[看題目](CAPSTONE.md#track-b-project)

---

<a id="一條最短可行路線如果你只想要一個建議"></a>

## 建議的學習順序

路線 A 讀完 Stage 0 就能先做 A1，做 A3 前再讀 Stage 3。路線 B、C 建議先讀完共用基礎 `Stage 0 → 1 → 2 → 3`。

- **路線 A**（用 Personal Agent）　`A1 → A2 → A3 → A4`。做完 A1 就能做專題「用助手比價」，A1–A4 都做過會更順。
- **路線 B**（用 Coding Agent）　`B1 → B2 → B3 → B4 → B、C 共用 → B5`。通過 B5 就能做專題「用助手比價」。
- **路線 C**（自己做 Agent）　`C1 → C2 → C3 → B、C 共用 → C4`。進階設計選修。

想讓助手操作網頁，三條路線都可以選修[最後一章](stages/08-agent-interfaces.md)。

可以挑一個角色練習，也可以直接看[結業專題（Capstone）](CAPSTONE.md)。

---

> 如果某一項還做不到，回到那一章，對照自我檢查再練一次。
