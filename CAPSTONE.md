# 結業專題 / Capstone

> **繁體中文** | [简体中文](./CAPSTONE.zh-Hans.md) | [English](./CAPSTONE.en.md)

學完一條路線後，試著**自己做一個能展示的作品**。結業專題沒有標準答案。做完後，用下方的評分表看看哪些地方做得好，哪些還可以改。

**從哪裡開始？**

1. 想想工作、研究或生活中，有哪件事常讓你花很多時間。選一個**你想解決的問題**。
2. 看看這條路線的「進入條件」，確認你已通過指定章節的自我檢查。
3. 完成作品後，對照**評分表（rubric）**逐項自評。每項分為四級，從未達、基本、良好到優秀。
4. 想聽聽別人的建議？可以在 [Discussion](https://github.com/WenyuChiou/awesome-agentic-ai-zh/discussions) 分享作品和自評。

> 想複習某一章？回到該章查看學習目標、進入條件和自我檢查。

---

<a id="track-a-project"></a>

## Track A Capstone — CLI Power User

**進入條件**是通過 Stage 0–2、A1、A2、Stage 5 核心（5.1–5.4）和 A3 的自我檢查。這份專題練習用終端機助手（CLI Agent）完成工作。5.5–5.8 和 Stage 8 都是選修，建議接著學 Stage 8。

**題目**:組一條**你會重複用**的 CLI-agent 工作流,把一件你現在手動做的事自動化。

**想沿用 A3 的講義範例？** 請助手[檢查講義連結](tracks/cli/A3-cli-production.md#cli-10)。假設 `README.md` 連到 `handout.md`，但專案裡沒有這個檔案。第一次報告要指出連結在哪裡、少了哪個檔案、可以怎麼修。修好再查一次，確認問題消失。留下兩份報告，讓同學能照著重做。最後由你發出講義。

**必要條件**(缺一不可):

- 用一個 CLI agent(Claude Code 或同類)當核心
- 至少接 **1 個** MCP server **或** 自寫的 skill / command
- 有明確輸入 → 產出可用的成品(不是「跟它聊天」)
- **能被別人重跑**:附 `怎麼跑`(安裝、設定、執行、預期輸出)
- 處理至少 **1 種失敗情況**(輸入缺、API 失敗、結果不對時會怎樣)

**交付物**:一個資料夾 / repo,含成品 + `README` + 至少一次真實執行的證據(log / 截圖 / 產出檔)+ 150 字內的反思(哪裡卡、下次怎麼改)。

**時間**:3–8 小時(不含學 stage 的時間)。

### Track A 評分 rubric(自評,四級)

<div align="center" markdown="1">

| 面向 | 未達 | 基本 | 良好 | 優秀 |
|:---|:---|:---|:---|:---|
| 問題真實度 | 玩具題 | 有點用 | 真實、會重複用 | 真實且有可量化指標(省時 / 減錯次數等) |
| 工具運用 | 只用基本對話 | 用了 CLI agent | + MCP 或自寫 skill/command | 多元件協作且選型有理由 |
| 可重現 | 只有自己跑得動 | 步驟不全 | 別人照 README 跑得起來 | 一鍵 / 全自動且有前置檢查 |
| 韌性 | 一出錯就崩 | 有提到風險 | 處理 1 種失敗 | 多種失敗有 fallback |
| 文件與反思 | 無 | 有 README | README 清楚 + 反思 | 反思具體可指出下一步改進 |

</div>

---

## Track B Capstone — Agent Builder

**進入條件**是通過 Stage 0–8 的自我檢查，包含平常可以選讀的 Stage 7.5。

**題目**:設計、實作、並**評測**一個解決具體問題的小型系統,二選一:

- **A. Multi-agent**:≥ 2 個分工協作的 agent,有編排邏輯;或
- **B. RAG 系統**:檢索 + 生成的完整管線。

**必要條件**(缺一不可):

- 有 tool use
- 有一個對外 interface(CLI / API / chat 任一,對應 Stage 8)
- **有明確 evaluation**：準備一份有版本的 Eval suite，至少 5 個 development cases + 3 個 frozen holdout cases；寫清楚成功條件、grader、trial 次數與 baseline，再量通過率／質性結果（這條不可省——這套課最容易跳過的就是「驗證」）
- **失敗模式分析**:寫清楚它在什麼情況會壞、你怎麼知道
- 架構草圖(一張圖或一段文字說明元件與資料流)

**交付物**：程式 repo + 架構說明 + Eval 報告（dataset version、development／holdout、每題結果、trial 次數、baseline 與 regression）+ `README` + 200 字內反思（架構哪裡判斷錯、重來會怎麼改）。

**時間**:8–20 小時(不含學 stage 的時間)。

### Track B 評分 rubric(自評,四級)

<div align="center" markdown="1">

| 面向 | 未達 | 基本 | 良好 | 優秀 |
|:---|:---|:---|:---|:---|
| 問題定義 | 模糊 | 有目標 | 範圍清楚、可驗收 | 清楚且說明為何值得做 |
| 架構 | 無設計 | 能跑就好 | multi-agent / RAG 選型有理由 | 設計權衡寫得出來 |
| 實作正確性 | 跑不動 | 主流程能跑 | 邊界情況也處理 | 穩定且程式可讀 |
| **評測嚴謹度** | 沒測 | 手動試幾次 | 有版本化 development／holdout cases、成功條件與 grader | 多次 trials、baseline 對照、回歸可重跑且 holdout 沒被拿來調參 |
| 韌性與失敗分析 | 無 | 提到風險 | 具體失敗模式 | 失敗有偵測 + 緩解 |
| 介面與文件 | 無 | 能跑 | interface + README 清楚 | 別人能直接用 |
| 反思 | 無 | 一句話 | 具體(指得出架構或元件選擇的具體問題) | 指得出架構級的下一步 |

</div>

---

## 依身分選題(audience flavor)

同一個 capstone,換你的場景就好——不用另外做:

- <img class="course-symbol" src="resources/ui/course/researcher.webp" width="28" height="28" alt=""> **researcher**:文獻問答 / 實驗 log 整理 / 資料前處理 agent
- <img class="course-symbol" src="resources/ui/course/developer.webp" width="28" height="28" alt=""> **developer**:CI 內的 review/triage agent / repo 問答 / 自動化 release note
- <img class="course-symbol" src="resources/ui/course/teacher.webp" width="28" height="28" alt=""> **teacher**:出題 + 評分輔助 / 教材改寫 / 課程問答(注意學術誠信邊界)
- <img class="course-symbol" src="resources/ui/course/knowledge-worker.webp" width="28" height="28" alt=""> **knowledge-worker**:會議記錄 → 行動項 / 跨文件彙整 / 週報初稿
- <img class="course-symbol" src="resources/ui/course/everyday-users.webp" width="28" height="28" alt=""> **everyday-user**:個人資料彙整 / 行程與提醒 / 重複雜務自動化

---

## 怎麼展示

- 在 [Discussion](https://github.com/WenyuChiou/awesome-agentic-ai-zh/discussions) 選好分類，貼上作品連結和自評。
- 把作品放上 GitHub 或收入作品集。寫清楚**做了什麼、怎麼測、結果如何**。
- 給別人建議時，請對照對方那條路線的評分表，指出作品中哪些地方可以改進。

> 結業專題用本頁的評分表。各章的通過條件請看該章的自我檢查。
