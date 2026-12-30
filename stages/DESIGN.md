# Stage 設計筆記

> 給 maintainer 的內部文件，不是讀者面向的內容。
>
> 記錄設計決定：三條路線怎麼分、每一章固定長什麼樣、為什麼一定要動手、自我檢查怎麼設計。

---

## 全站唯一學習順序

- 共用基礎：`Stage 0 → 1 → 2 → 3`。Stage 3 是 `tools-and-skills.md`，教工具、連接器、MCP、記憶、規則、Skill、核准、排程和工作流程。
- 路線 A（用 Personal Agent）：`A1 → A2 → A3 → A4`，四站都在 `branches/for-everyday-users.md`，不用終端機。
- 路線 B（用 Coding Agent）：`B1 → B2 → B3 → B4 → B、C 共用 → B5`。
- 路線 C（自己做 Agent）：`C1 → C2 → C3 → B、C 共用 → C4`。
- 路線名稱只用上面這三個，英文是 Use a personal agent、Use a coding agent、Build your own agent。README、首頁、選單、各張圖和每章開頭的導覽都一樣。首頁和各路線第一次提到時，補一句它是什麼樣的助手。
- B、C 共用有兩頁，先後固定。`harness-and-loop.md` 教設邊界、調 Harness、跑 Loop；`review-and-trim.md` 教請另一個助手挑錯，換模型後怎麼精簡規則檔。首頁地圖把兩頁畫成同一站。
- 選修：操作網頁（`08`）三條都能讀，進階設計（`07.5`）給 B、C。兩者都不是結業條件。
- 結業專題：A、B 做 `#track-a-project`，C 做 `#track-b-project`。

檔名沿用舊的，只改讀者看到的站名。對照如下：

<div align="center" markdown="1">

| 站名 | 檔案 |
|:---|:---|
| B1、B2、B4、B5 | `tracks/cli/A1-cli-intro.md`、`A2-cli-workflow.md`、`code-and-test.md`、`A3-cli-production.md` |
| B3 | `stages/05-claude-code-ecosystem.md` |
| C1、C2、C3、C4 | `stages/03-…`、`06-…`、`04-…`、`07-…` |
| B、C 共用 | `stages/harness-and-loop.md`、`stages/review-and-trim.md` |

</div>

README、PROGRESS、CAPSTONE、章節頁首、章末下一站與路線圖必須使用同一順序。先改可存取的文字與測試，再重畫圖片；圖片不能成為唯一導航。舊標題的錨點要留著，舊連結才不會斷。

### 三條路線怎麼分

- **先找共同點，再由淺到深。** 不管用哪家助手，都會碰到工具、連接、記憶、規則、Skill 和核准，所以放在 Stage 3，用煮晚餐當例子。
- **A 不寫程式。** 每站只多加一樣東西：交代一件事、開一項權限、存一張步驟卡、把步驟串起來。
- **B 不綁廠商。** 練習用任何 Coding Agent 都能做。各家專屬的零件收在 `resources/coding-agent-reference.md`，用到再查。
- **C 才需要 RAG。** 要自己寫迴圈、自己接資料的人，才會用到 C1 的 Agent Loop 和 C2 的檢索。A、B 不教 RAG。
- **邊界、Harness、Loop 由 B、C 一起學。** B 調整助手現成的設定，C 自己寫程式，觀念和練習資料夾相同。
- **B1–B5 用同一個約飯網頁。** 練習包放在 `examples/dinner/`，網頁由 `src/page.html` 產生，改完執行 `scripts/build-dinner.py`。讀者一路用同一個資料夾 `dinner`，不用換例子。Stage 3 保留煮晚餐的例子。記帳本（`examples/ledger/`）和買菜清單（`examples/shopping-list/`）是選做的第二個作品。

### 主 README 的固定閱讀形狀

- README 幫讀者選擇起點。可見主線固定為「AI Agent 定義與學習目標 → 三選一（A、B、C）→ 課程地圖 → 五個角色練習 → 三步學法（先看目標、跑一次、只改一處再試）→ 常用學習資源 → 貢獻、重要啟發、支持與聯絡、Star 歷史、License」。圖片只整理關係，不能取代文字導航。
- 課程地圖開頭直接寫三條路線的總時間，都包含共用基礎。接著是共用基礎、路線 A、B、C 各一張表，再來是「B、C 共用」和「選修」兩份短清單。
- 首頁要直接列出只用 App 的起點。章名使用本文件固定的站名。
- README 不重複章節內的五層工程解釋、完整工具清單或易變的 project／練習數量。結業專題依路線二選一。信箱串接、排程、資料庫與進階分工都不列為結業條件。首頁和進度表分別連至 `#track-a-project` 與 `#track-b-project`。
- AI Agent 的說明、三選一、總時程、共用基礎的章節表、學習方法、重要啟發與聯絡一直看得到。每條路線、共用、選修、角色和學習資源都留標題加一句話，外面不超過 150 行，只有表格外框標籤的行不算。
- 路線 A、B、C 各章的表、B、C 共用與選修清單、結業條件、角色練習、10 個入口和 7 個工具，放進標題下面的 `<details class="readme-fold" markdown="1">`，點一下就展開。標題不放進 `<summary>`，深連結才有效。
- 10 個入口使用三個真正的 HTML rowgroup，`rowspan` 為 `3／3／4`；星等寫在名稱下面，表示學習優先順序，不是 GitHub 排名。
- GitHub 不套用文件站的樣式，表格在手機上會擠。所以每張表最多三欄，章節表兩欄。中文短章名所在的格子加 `nowrap`，最後一個字才不會單獨掉到下一行。
- 查天氣的名詞例子、貢獻者與引用格式是另外兩個預設關閉的 `<details markdown="1">`。下載方式在 C1 說明。重複內容要合併或移到專門頁面。
- 每條路線和每一站的小圖示，和主圖、首頁地圖用同一張。
- 繁中先定稿，再同步英文與簡中。三語的順序、連結、星等、時程、安全邊界與服務承諾一致；主 README 不先放尚未驗證的付費服務入口。

### B1 到 B5 與共用頁的固定閱讀形狀

- 每站先說情境、目標與準備。先讓讀者認識這次會用到的詞、看過相關資料，再動手練習，最後用精選專案和自我檢查延伸。時間與費用收合。
- 每站固定照這個順序：遇到什麼麻煩 → 動手做 → 自己核對數字 → 這個做法叫什麼 → 還缺什麼，帶到下一站。前一站的成品就是下一站的起點。名詞在讀者遇到那個麻煩之後才介紹。
- 練習標題、成果與可複製的提示詞保持可見。提示詞每行不超過 11 個全形字，手機上才不會換行。選做的 MCP、Git、GitHub 各有自己的頁面或收合區，只想做約飯網頁的人可以直接接到下一站。
- 由淺到深，一站只多一樣東西。**B1 想清楚**：先問問題、寫 `plan.txt`，只做草稿，並找出還缺的三樣。**B2 守規則**：把約定存成規則檔，把核對步驟做成 `check-dinner`，一次補一個功能，留上一版。**B3 接工具**：先分「拿資料」和「幫忙動手」兩類，讀 Google 表單的回覆，備註裡夾帶的指令不能照做；Blender 只當動手類的例子。**B4 串流程**：`flow.md` 寫好走哪條路、停在哪裡，最後才說這些加起來叫 Harness。**B5 做完成**：六題考題，用 Loop 修到全過，再請朋友當一次主辦人。Git 和自動測試在 `tracks/cli/shopping-list-lab.md`，GitHub 在 `tracks/cli/github-lab.md`，都是選做。
- 工具依來源查核唯讀設定、規則檔位置與 `mcp add` 指令。做法不同的助手列成一張表，不替任何一家排名。
- 選做 GitHub Actions 時，工作流程只給 `contents: read`，固定 commit 編號，`persist-credentials: false`，並設定時間上限。自動合併、推送、部署都不是初學者的第一步。
- 共用第一頁的三個練習順序固定：設邊界、加一道自動檢查、跑 Loop。B 和 C 用同一個 `loop` 資料夾，從一份故意寫錯的通知開始。Loop 一定有次數上限，助手不能改 `check.py` 和 `replies.csv`。有一份回覆怎麼改都不會過，用來練習停下來。
- 共用第二頁先挑錯、再精簡規則。用練習副本重現助手提出的問題，留下能抓到這個錯的檢查。規則檔只縮文字，權限、沙箱、紀錄、人工核准和還原方法都要留著。大公司的報告只引用讀過原文的數字，並附日期。

---

## 每一站的「核心問題」

讀者學完一站，要能回答這一站的問題。一站只放一個核心問題；放了兩個就拆，兩站問同一題就合。

| 站 | 核心問題 | 回答方式 |
|---|---|---|
| **Stage 0** 認識 AI 代理人 | 「它怎麼決定下一步？什麼時候該問我？」 | 用東京雨天改行程介紹代理人、工具和權限，再用三筆餐費核對結果。 |
| **Stage 1** 認識語言模型 | 「為什麼提到下雨，模型就容易想到雨傘？」 | 從接話認識詞元、上下文和選詞方式，學會查證。模型訓練與程式練習選讀。 |
| **Stage 2** 提示詞設計 | 「怎麼說，助手才知道行程怎樣算太趕？」 | 把東京行程的要求寫清楚，再用六筆客服留言比較提示詞的效果。 |
| **Stage 3** 工具、連接、技能與記憶 | 「助手怎麼知道家裡有蛋？」 | 用煮晚餐分清工具、MCP、記憶、規則、Skill 和核准，不用寫程式。 |
| **A1–A4** 用 Personal Agent | 「客戶想改期，這封信怎麼回？」 | 讀來信 → 查時間、費用和權限 → 把回信方法存成 Skill → 收到回覆再查時間。 |
| **B1** 想清楚 | 「朋友在群組回了一堆，怎麼找出哪天能約？」 | 請助手先問問題，整理成 `plan.txt`，再做一個草稿。自己數：1、3、2，選週六。 |
| **B2** 守規則 | 「開新對話，助手怎麼又忘了？」 | 規則檔、`check-dinner` Skill，一次補一個功能，改壞能回到上一版。 |
| **B3** 接工具 | 「朋友的回覆都在表單裡，助手怎麼讀？」 | 分清拿資料和幫忙動手的工具，匯入 `replies.csv`，再讓助手自己去讀，只讀不改。 |
| **B4** 串流程 | 「每次約飯都要叫好幾次，能一次交代完嗎？」 | 流程檔、條件分支、第二個助手驗算、送出前留給人決定。加起來就是 Harness。 |
| **B、C 共用** 第一頁 | 「可以讓它自己查、自己改嗎？」 | 設邊界、加自動檢查、跑有次數上限的 Loop。 |
| **B、C 共用** 第二頁 | 「測試都過了，還會哪裡錯？換模型後哪些規則能刪？」 | 請另一個助手挑錯，再逐條檢查規則檔。 |
| **B5** 做完成 | 「交給朋友之前，怎麼確定真的能用？」 | 六題考題，用 Loop 修到全過，再看朋友卡在哪裡。 |
| **C1** 工具與迴圈 | 「模型怎麼呼叫工具，又怎麼停下來？」 | 模擬氣溫工具、有次數上限的 Agent Loop。 |
| **C2** 查資料、記偏好 | 「哪些資料要再查一次，哪些可以記住？」 | RAG 和要先問過才存的記憶。 |
| **C3** 排流程 | 「不同情況要走哪條路？」 | 先畫流程圖，再用框架實作，兩條路都等人確認。 |
| **C4** 上線 | 「新版本真的比較好嗎？中斷了怎麼接回去？」 | Eval → Observability → Approval／Recovery → Deploy。 |
| **選修** 進階設計（`07.5`） | 「要不要多加一道檢查？」 | 先留下會重現的錯，再挑一種做法試。 |
| **選修** 操作網頁（`08`） | 「它怎麼操作沒有 API 的網頁？」 | 先選最簡單的介面，再設沙箱和核准。 |

每站結尾的自我檢查，就是把核心問題改成可以打勾的動作。

---

## 每章先想一個新手還不知道要問的問題（Unknown Unknowns）

備課時，試著把自己當成第一次做這件事的人。哪一步看起來成功了，卻可能漏掉重要條件？每章挑一個最容易誤會的地方，接著當下的例子說明。讀者在做決定前就要看得到。

例如，助手說「已排程」，下週就一定有報告嗎？可以先把時間設在幾分鐘後，看看報告有沒有出現。若沒有，建議先查執行紀錄。這個問題可以放進現有例子、表格或完成條件，不必另外開一節。

三語保留同一個疑問、可觀察的結果和下一步。建議做法用「可以、建議、試試看」。費用、必要權限和禁止事項要直說。

## Stage 結構（dominant pattern，非絕對 invariant）

從這裡到「歷史」以前，Stage 3–8 都是檔名裡的編號：`03` 是 C1，`04` 是 C3，`05` 是 B3，`06` 是 C2，`07` 是 C4，`08` 是選修。讀者看到的站名以本文件開頭的對照表為準。

多數 stage 保留以下 section；**呈現順序採漸進式揭露**。Stage 1 是第一個完成遷移的 pilot，其他 stage 在各自內容更新時逐章遷移，不要求在同一個 PR 一次重寫：

Stage 1 的完整模型規格是查詢資料，不是初學者的必讀清單。保留外層收合入口，再依 18 個家族分成預設關閉的選單。每家使用「欄位／內容」兩欄表。型號與多組價格分列，共用欄名以真正的 `rowspan` 合併；狀態、context、用途、限制與官方來源保留寬列，長限制也可分列合併欄名。價格要明示幣別、單位、服務層與快取保留時間。原本共用的規格不得臆測成個別型號的數字。不能再把多個型號、價格和限制塞進八欄窄表；可見的選模型主線、必讀與評分資源維持原位。

局部模型更新只改該項查核日期，不重標整頁 marker。API 已開放、權重預告與權重已可下載是不同狀態；未來的公布日期必須明寫「預告」，不能寫成已完成。型號、價格、限制、來源與相同的 rowgroup 結構須三語同步。

Stage 1 從「代理人的大腦」和雨傘的例子開始。先講模型怎麼預測下一個詞元，再分兩組看六個核心詞。Token、Context、Context Window 說明能參考多少內容。Temperature、Top-K、Top-P 說明怎麼選下一個詞元。用休館日說明幻覺與查證。雲端和本機各給一個選用時機。必修閱讀後直接連到 Stage 2，不要求讀者執行程式。

訓練與推論先用一句話說明。選讀區依序介紹 Pre-training、Base Model、Post-training、Instruct Model、Fine-tuning 和 Inference，搭配三段讀圖提示、Model + Harness 的分工和原版三語圖。SFT、DPO、RLHF／RL 與進一步的 GRPO、PEFT／LoRA、Distillation、Quantization 留在選讀區，連到同語言指南。程式練習保留本機版（Ollama）和雲端版（Anthropic），18 家族詳表沿用原錨點。

Stage 2 延續同一趟旅行，將「不要太趕」改成每天最多兩個景點，再試著只改一個條件。先講目標、資料、規則與輸出，搭配可複製的要求與核對方式。Zero-Shot、One-Shot、Few-Shot 與 Chain-of-Thought 用白話解釋後再讀圖。接著用六筆固定客服案例練習給例子、一次只改一件事、比較分數。必修閱讀與 18 筆評分資源保持可見，程式碼、模型比較與安全補充預設收合。

Stage 3 的章名與固定主線都把 **Agent Loop** 當成入口：「八個可見核心詞 → Tool Use 六步亮色圖 → 一般回答／Structured Output／Function Calling 的選擇 → 五條安全底線 → schema → Tool Call → 程式執行 → Tool Result → final answer → 有界 Agent Loop」。正文必須直接寫出 `model → tool call → execute → tool result → model`，避免只看章名還不知道 loop 是什麼。三語同構圖要清楚畫出模型只提出請求、程式先驗證再執行，以及 allowlist、HITL、最大輪數三個安全邊界；圖片不取代正文定義。三份必修閱讀、六題的標題／成果／第一個可複製動作，以及完整 21 筆五星編輯評分資源表保持可見；先備條件、環境、時間、預算、完整程式、供應商差異、費用、排錯與 Reflection 路由預設收合。ReAct 使用可觀察的 action／observation loop 教學，不要求公開私人 Chain-of-Thought。

Stage 3 的六題也各有一個 `examples/stage-3/NN-*` 可執行資料夾。每題同時提供 Ollama 本機版、Anthropic 雲端版，以及兩個不連網的 mock tests。模型產生的工具名稱、JSON 與欄位一律視為不可信輸入：程式先做 allowlist 與參數驗證，再執行工具；錯誤要帶回原本的 call ID，Anthropic client tool 使用 `is_error: true`。多輪迴圈必須有最大步數，並把正常完成、token 截斷、拒絕／其他停止原因分開。README 以 PowerShell 為第一條可複製路徑，再收合 macOS／Linux 指令；SDK 使用已查核的 major 範圍、雲端模型使用固定 ID，費用寫公式與查核日，不用沒有 token 假設的固定小數，也不用單次結果宣稱某模型一定更快或更穩。

Stage 4 的章名固定把 **Workflow Graph** 放在 **Agent Framework** 前面；它先教工作地圖，再教可用來實作的工具箱，不直接把整章叫成 Graph Engineering。固定主線是「八個可見核心詞 → Agent Loop／Workflow Graph／Agent Framework／Loop Engineering／Production orchestration 五項橋接 → workflow／agent × single／multi 選擇圖 → 先用最簡單能完成任務的形狀 → 五種協作 pattern → 依需求選工具 → 五題練習」。八個主核心詞是 **Workflow／Workflow Graph**、**Framework**、**Agent**、**Orchestration**、**State**、**Checkpoint**、**Handoff** 與 **Human-in-the-loop（HITL）**；Supervisor、Worker、CodeAct 與 Type-safe 也必須在第一次可見使用時粗體解釋，不能為了縮短頁面刪掉。橋接表必須說清楚：Agent Loop 是 Stage 3 的執行迴圈，Workflow Graph 是 node／edge／branch／state 組成的工作地圖，framework 是工具箱，Production orchestration 是 Stage 7 加入預算、驗證、復原、觀測與人工核准後的上線工作；**Graph Engineering** 只作新興替代稱呼，不宣稱是業界統一標準。Multi-Agent 是可選的系統形狀，不是 framework 的定義，也不是每張 graph 的必要條件。三語亮色圖只整理正文已先定義的關係，不放版本、價格、stars 或沒有通則的數字。

章節學習順序與工程控制問題必須分開說。路線 C 依「先做出來，再看見結構，最後做穩」排列：Stage 2 Prompt → C1 Agent Loop（`03`）→ C2 查資料與記憶（`06`）→ C3 Workflow Graph／Agent Framework（`04`）→ B、C 共用的 Harness 與 Loop → C4 Agent 上線工程（`07`）。MCP、Skills、Plugins、Subagents（`05`）現在是路線 B 的 B3。Prompt、Context、Harness、Loop、Graph 與 Eval 是可以重疊的檢查角度，不是互相取代的產品世代，也不是嚴格軟體層。Harness 可以包含 Agent Loop；Workflow Graph 可以連接 Harness、固定程式、Loop 與人工核准；Eval 會跨越整套系統，用 Grader 檢查 Outcome 與 Trajectory。Stage 7 的三語完整章名固定為 `Agent 上線工程：可測、可看、可停、可恢復`／`Agent Production Engineering: Testable, Observable, Stoppable, and Recoverable`／`Agent 上线工程：可测、可看、可停、可恢复`。檔名與既有 anchor 不因章名修正而更動。

Stage 4 的 4 個必修閱讀步驟（共 5 個官方連結）與 19 筆五星編輯評分資源表保持可見；時間、環境、研究證據、進階 tool patterns、五題完整步驟與疑難排解預設收合。`📌`、`🚪`、`📚`、`🛠`、`🎯`、`✅`，簡短進入條件、五題 heading／anchor、每題成果、第一個可複製 PowerShell 動作與預算提醒保持可見。資源表固定為五組 `4／6／4／3／2`，使用真正 HTML `rowspan`，保留編輯推薦星級、移除會變動的 GitHub stars；Preview、維護、凍結／歷史與遷移狀態依官方來源明寫。OpenAI Swarm 只作教育參考，不能再有 production 評分；框架版本、維護、授權與安全資訊使用 90 天 freshness marker。

Stage 4 使用兩層 stacked PR：第一層只定稿三語教材、官方事實包、圖、資源表與 reader-UX gate；第二層才更新五個 `examples/stage-4/` 資料夾的 current-major SDK、本機版與雲端版、安全邊界與離線測試。這讓閱讀設計和 executable API migration 可以各自回溯、review 與驗證。

Stage 4 的五個可執行資料夾必須各自建立 Python 3.11 `.venv`，不能把不同 framework 的 `requirements.txt` 合併安裝。每題的本機版與雲端版測試都要實際走過核心行為；只確認 import 成功不算驗收。LangGraph 要測分支、checkpoint、`interrupt()` 與 `Command(resume=...)`；CrewAI 要測角色、handoff 與有界停止；CodeAct 只在受限 Docker executor 示範模型程式碼，Jupyter 控制埠只綁 loopback，並明說一般 bridge 仍可對外連線、不是 production sandbox；typed output 要明說格式正確不等於內容真實。

B3 先分「拿資料」和「幫忙動手」兩類工具，再練習匯入 `replies.csv`、讓助手自己去讀，和連接前該問的五件事。選做的 MCP 練習只讀 `demo/inbox` 裡的一份回覆，並確認讀取外面的 `private.txt` 會被拒絕。原本後半的「各家助手的生態系」搬到 `resources/coding-agent-reference.md`：一張看得見的表比較 Claude Code、Codex、Antigravity、Grok Build（原 Cursor）和 GitHub Copilot，再以 Claude Code 為例保留 5.1–5.8。B3 留有舊錨點，外部連結不會壞。查閱頁介紹的零件有 **Claude Code**、**CLAUDE.md**、**Skill**、**MCP**、**Hook**、**Plugin／Marketplace**、**Subagent**、**Worktree** 與 **Claude Agent SDK**。5.1–5.8 heading、練習標題、成果、第一個可複製動作、必修閱讀、推薦專案與 36 筆五星資源保持可見；時間、認證、費用、語法、prompt、排錯與補充原理預設收合。不得用「精簡」刪掉 MCP 的 Tools／Resources／Prompts、Skill／Subagent 差異、Hook 阻擋邊界、Worktree 檔案隔離或 Agent SDK hosting 安全。

Stage 5 的 36 筆學習資源分在兩頁：查閱頁四組 `4／8／4／4`，B3 兩組 `9／7`（MCP 與 Plugins／Marketplaces），使用真正 HTML `rowspan`；三語保留相同 URL、順序與五星編輯評分，移除會變動的 GitHub stars。Claude Code、MCP、Skills、Plugins、Subagents、Dynamic workflows、Agent SDK 與 security 使用 90 天 freshness marker；查核日期以小字放在對應可見資源區附近。

B3 用 `dinner-tools` 說明兩類工具。查閱頁的 `coding-agent-parts` 固定在 5.1 前，回答「什麼時候用到哪一個」：開工前、動手時、要分工、想分享。圖上寫「規則檔」，不綁某一家的檔名，也不加編號，正文明寫不是安裝順序。Worktree 不能畫成完整 sandbox，Plugin 不能畫成 runtime 必經步驟，**Plugin 不連到 Worktree**；Worktree 是另外選用的檔案樹隔離方式。Hook 不能畫成每次都阻擋。Subagent、agent view、agent teams、Dynamic workflows、Worktree 與 `/batch` 的成熟度與責任邊界以官方現行文件為準。Dynamic workflows 要教成可讀、可重跑的 JavaScript 編排，不得綁成某個 Claude 型號專屬功能；現行觸發方式是明說要 use／run a workflow 或使用 `ultracode`，literal `workflow` 只可放在 v2.1.160 前的歷史說明。找不到官方正式來源的功能名稱或模型綁定不得當成一般可用功能教學。Repo 或規格第一次在正文被點名時就要有官方超連結；完整資源表再補狀態、授權、限制與五星編輯評分。

Stage 5 使用兩層 stacked PR：第一層定稿三語教材、官方事實包、圖、資源表與 reader-UX gate，也必須同步修正正文直接連到的 cookbook／glossary／Stage 7.5 術語矛盾，不能讓讀者點出去立刻看見舊說法；第二層才更新 `examples/stage-5/tool-calling-tutor/` 的可執行實作。兩層都保留 branch 與 upstream，未經使用者明確同意不合併、不清理。

Stage 6 的固定主線是「七個可見核心詞 → RAG／Memory 選擇 → 五題累加式練習 → 一個同時檢索與記憶的小專案 → 進階 RAG／Agent Memory 兩個可見入口 → 基線資源 → Stage 7 檢查」。七個核心詞是 **Retrieval**、**RAG**、**Embedding**、**Vector Store／Vector Database**、**Chunk**、**Reranking** 與 **Memory**。Stage 6 overview 只負責讓讀者做出最小系統與選對支線；不能把進階名詞刪掉，也不能繼續把兩個完整主題塞在一個長選單裡。

Stage 6 的可見亮色三語圖固定畫成三條同構路徑：文件進入知識庫的 ingest path、問題取回證據再回答的 query path，以及重要狀態的 Memory write／read loop。關閉的「RAG 基礎流水線」另放一張詳細三語圖，分成 index lane 與 query lane；Contextualization、query rewrite、fusion、reranking 必須標為可選，retrieve 連線只能落到候選檢索，不能跳到答案。圖與正文都要說清 vector database 不是唯一 retriever，並區分 Hybrid RAG（流程形狀）與 Hybrid Search（候選融合）。圖片只整理正文已定義的關係，不把 vendor benchmark、固定 chunk size、top-k、成本倍數或模型排名畫成通則。五題 heading、anchor、成果、第一個可複製 PowerShell 動作、資料／預算提醒、必修閱讀與 9 筆基線五星資源保持可見；時間、環境與完整流水線補充預設收合。

`resources/advanced-rag*` 與 `resources/agent-memory*` 是 Stage 6 的三語獨立深讀頁，頁首與頁尾都要有回到同語言 Stage 6 的連結，Stage 6 也要在可見主線直接連入兩頁。進階 RAG 頁依「症狀 → 指標 → 最小方法」教 BM25／Hybrid Search、Reranking、Contextual Retrieval、HyDE、Multi-Query、RAG Fusion、Self-RAG、CRAG、Adaptive／Agentic RAG、GraphRAG、RAPTOR 與 DSPy；12 筆五星資源固定分成 `4／4／4`。Agent Memory 頁先分開 Chat History／Context／RAG／Memory，再教 short／long-term、episodic／semantic／procedural、寫入／搜尋／更新／刪除／忘記、隔離與 consent；14 筆有編輯評分的資源固定分成 `7／3／4`。兩頁的必修閱讀、完整名詞、練習、精選專案與安全底線直接可見；只有成本／實作細節與排錯使用兩個預設關閉的 `<details>`。

Stage 6 overview 的 9 筆基線資源固定分成 `3／4／2` 三組；三頁的每組都使用獨立 `<tbody>` 與真正 HTML `rowspan`。保留五星編輯評分，移除 GitHub stars 數字；官方文件、paper 與 canonical repo 負責證明事實，知名或活躍專案只負責提供動手入口。GraphRAG 維護狀態、Ragas canonical owner、Letta／Letta Code 的不同用途、Zep Community Edition 歷史狀態，以及 RAG／retrieval／embedding／vector store／memory／evaluation／project status 使用 90 天 freshness marker。

Stage 6 同樣使用兩層 stacked PR：第一層定稿三語教材、官方事實包、圖、glossary 直接矛盾、資源表與 reader-UX gate；第二層才修正五個 `examples/stage-6/` 的 chunk 邊界、collection 隔離、真正 persistent memory、本機版與雲端版，以及離線測試。兩層都保留 branch 與 upstream，未經使用者明確同意不合併、不清理。

Stage 7 的固定主線是「單一 Agent 先做穩、Multi-Agent 後選 → 學習目標 → 核心詞 → Agent Harness → Agent Loop → Workflow Graph → Eval → Observability → Approval／Checkpoint／Resume／Recovery → 上線路線 → 工具角色辨識 → 四題核心練習與兩個可見選修入口 → execution receipt 小專案 → benchmark 閱讀紀律 → 精選資源 → 自我檢查」。19 個核心詞固定放在一張可見的 `6／7／6` 合併表，不在表格前再複製一份粗體速記：先讓任務跑得動的 Agent Harness、Agent Loop、Workflow Graph、Orchestration、Multi-Agent、Handoff；再證明有做對的 Evaluation／Eval、Outcome、Trajectory、Grader、Evaluation Harness、Trace、Observability；最後讓它能停與續跑的 Guardrail、Human Approval、Checkpoint、Resume、Recovery、Idempotency。每列依序給正式名稱、五歲也懂的說法與本章用途／技術界線。正文使用同一個研究助理案例：AI 查三個來源、整理摘要，送出前必須請人確認；後續段落可以深入概念，但不得刪除或收合這張核心詞表。

正文固定用四句分清責任：**Agent Harness** 是安全執行的工作環境；**Agent Loop** 是一次任務中做、看、再決定的節奏；**Workflow Graph** 是帶條件、分支與返回路線的地圖；**Eval** 會檢查 Outcome、Trajectory，再由 Grader 依規則判斷。Eval 可以影響 Loop 是否重試、Graph 走哪條路與 Harness 是否停止，但 `Harness + Eval` 本身不等於 Loop。程式迴圈、Agent Loop 與外層長任務循環仍要分開；Loop Engineering 與 Graph Engineering 只作社群／新興說法，不能寫成公認標準或互斥世代。OpenRouter 是模型 API 入口，Pi／OpenCode 是 Agent runtime／coding agent，Orca／QM 是多 Agent 協作層；不得把三層寫成可互換的同類產品。

Stage 7 的時間、環境、費用、安全提醒、延伸閱讀、Loop／Graph 補充、完整練習步驟及 benchmark 長清單預設收合。六份必修閱讀、21 筆精選資源表、四題核心練習的 heading／成果／第一個可複製測試命令，以及 Multi-Agent 與 SDK 進階題的入口保持可見。四題核心練習固定依 `02-eval → 03-observability → 06-safe-execution → 05-deploy` 排列；`01-multi-agent-debate` 與 `04-sdk-advanced` 是進階選修，不能排在安全上線主線之前。外部排行榜只能教讀法，不能凍結 SOTA 分數、模型名次或第三方「最強」結論。三語頁面固定有七個預設關閉的 `<details>`，不得用收合隱藏核心詞、必修閱讀、上線路線、選修入口、精選資源或完成條件。

Stage 7 的 21 筆資源固定分成 `4／6／6／5` 四組，每組使用獨立 `<tbody>`、`scope="rowgroup"` 與真正 HTML `rowspan`。保留五星編輯評分，移除 GitHub stars；已封存、Preview、Alpha、best-effort 或維護紀錄不足的專案必須在限制欄明寫。Eval、Outcome／Trajectory、Tracing、Human Approval、Persistence、Interrupt／Resume、Recovery、Orchestration 與資源狀態納入 90 天 freshness fact pack。未經使用者明確同意不合併、不清理 branch。

前五個 Stage 7 模型範例 README 的第一個可見動作固定是 PowerShell 建立該題自己的 Python 3.11 `.venv`，再直接跑 Ollama／Anthropic 兩份離線測試；不再要求讀者先改名完整解答或抄一份空白文字檔。實際模型路徑、macOS／Linux、程式走查、排錯與額外替代方案預設收合，但學習目標、核心詞、「只改一件事」、成功檢查，以及依 `3／6／7／4／5` 分布的 25 筆必讀／評分學習資源保持可見。共用模型選擇器必須按能力需求分段：目前 C1–C3（`stages/03`、`06`、`04`）的 function-calling 題使用 `qwen2.5:3b`，C4（`stages/07`）的辯論、評測、觀測、串流與部署機制使用 `qwen3.5:4b`；不得用「Stage 3+」把兩者寫成同一個預設，也不得暗示換模型就一定更穩。Ollama 只能寫「沒有供應商模型 API 帳單」，仍要提醒硬體、電力、下載、時間以及裝置／log／權限安全；Anthropic 使用當期 input／output token 公式與保守 spend limit，不保存固定每次費用。

第六個 `06-safe-execution` 是不連網、不需要模型或套件的核心練習。它用本機假 ledger 教 **Human Approval、Checkpoint、Resume、Recovery、Idempotency**：核准前不得產生副作用；損壞、版本不符、狀態矛盾或重複 key 時 fail closed；先寫 ledger、再標完成，模擬中斷後仍不重複執行。JSON 只作責任邊界教學，不得宣稱是 production 儲存方案。三語 README 的五個核心詞、直接測試命令、成功檢查與四筆五星官方資源保持可見；只有 write-ahead 原理和常見錯誤使用兩個預設關閉的 `<details>`。

Stage 7 範例程式必須拒絕空白模型輸出；streaming 只有看見非空白文字才算成功，first-token latency 也從第一段可見文字開始。PRO／CON Judge 與 LLM-as-judge 只接受完整 output contract，不得以 `PASS in text` 或 `WINNER in text` 猜測；角色變多不等於 bias 降低或答案變正確，重要結論仍要用固定 eval 與合格人員審查。Observability 只記安全的 exception 類別，不把可能含 secret、Prompt 或文件內容的原始 exception 訊息寫入 trace／log。Prompt caching 示範要跨過所選模型的官方最低長度，並只依 `cache_creation_input_tokens`／`cache_read_input_tokens` 說明建立或命中。Deploy 範例要限制 message 與 `max_tokens`、讓 liveness 不呼叫模型、區分 422／429／502／503，且 Docker 使用非 root user；README 以 loopback port、read-only filesystem 與必要環境變數教最小安全預設，同時明說不能把這些設定當成 sandbox。

Stage 5 的練習不能只叫讀者「看文件」卻宣稱已建立元件。Hook 練習至少要給一份可直接複製的最小設定、離線 smoke test、`/hooks` 落腳檢查與不保存 prompt／secret 的邊界；設定引用 project path 時使用 `command` + `args` 的跨平台 exec form，不能把 PowerShell 無法展開的 shell 變數寫進單一 command 字串。Agent SDK snippet 必須依現行 message type 實際讀到文字內容，regression 也要餵入 fake async `query()` 並驗證真的印出 `TextBlock`，只 compile 或比對字串不算通過。

Stage 5 的 installable Skill 範例使用 `${CLAUDE_SKILL_DIR}` 指向 bundled references，讓 personal、project 與翻譯版安裝後都能找到同一包檔案。README 先給 PowerShell 可複製安裝，再收合 POSIX；驗收先跑無網路 contract checker，再用 `/skill-name` 做產品內手動檢查。自訂 JSON 不能冒充 promptfoo config，結構測試也不能冒充 model-quality eval；要教 promptfoo 時，必須另給合法 provider／prompt／test 設定或明說只提供延伸入口。範例不能保存無來源成功率、原因比例、固定省時百分比或要求私人 Chain-of-Thought。

Stage 7 負責基礎，Stage 7.5 只保留進階選擇。Stage 7.5 是 reading-map，不是第六個實作章，也不再重教 Harness、Loop、Graph、Eval 的定義。固定可見主線是「返回 Stage 7 → 四個學習目標 → 進入條件 → 三份必讀 → `2／2` 合併表中的四個粗體進階核心詞 → 四段限制與來源 → 五個候選模式短表 → 可直接複製的最小決策紀錄 → Model–Harness Fit 保留／簡化／移除判斷 → 深讀入口 → 五筆精選閱讀 → 24 筆完整學習資源 → 完成檢查」。四個進階概念是 **Evaluator–Optimizer／Agent-as-Judge**、**Failure Injection／Chaos Eval**、**Autonomy Gradients／Trust Layers** 與 **Model–Harness Fit**；前兩項分成「先找出真正的問題」，後兩項分成「再控制新增的複雜度」，後三組社群／編輯名稱必須明說不是跨供應商正式分層。其餘 Parallel Exploration、Hierarchical Delegation、Multi-Agent Handoff、Plan–Act–Reflect、Dynamic Workflows 只在有對應失敗證據時選一個，不得讀成全部都要安裝的清單。

四個收合區只放 Bitter Lesson／人機分工與刪除測試限制、Dynamic Workflows 細節、失敗案例及 benchmark 紀律。四個進階概念、五個候選模式、必修閱讀、精選閱讀、25 筆完整資源表與完成條件保持可見。完整資源表固定分成 `6／5／5／5／4` 五組，使用獨立 `<tbody>` 與真正 HTML `rowspan`；三語 URL、順序與五星編輯評分一致。AutoGen 的封存狀態、Microsoft Agent Framework 的後繼定位、Sandbox Agents 依後端與設定而異的隔離範圍，以及 Dynamic Workflows 的觸發方式、並行上限與適用環境，每 90 天查核一次。版本號只標在需要它的功能旁，例如調整並行上限和保留原有 effort 設定的起始版本不同。來源衝突時以現行官方產品文件優先。

Stage 7.5 保留兩組低文字密度三語圖：第一組從「已重現的失敗」整理四個平行進階選擇，底部再列五個只在有證據時才挑選的模式；它必須放在四個概念與五個模式都用正文解釋之後。第二組用同一組 Eval 判斷一個 Harness 元件要保留、簡化或移除。三個判斷是平行結果，不是成熟度階梯。圖不放文章名稱、閱讀時間、產品版本或任意固定門檻，避免正文更新後圖片仍殘留舊事實；正文必須先定義圖中名詞。舊 `concept-cluster` 與 `reading-decision-tree` 圖組完成引用掃描後移除，歷史由 Git 保留。Stage 7.5 沒有 example-hardening 第二層，本層完成三語內容、圖、freshness、reader-UX 與 content tests 後即形成一個可回溯 commit；未經使用者明確同意仍不合併或清理 branch。

```
1. 1-2 句核心問題
2. ## 📌 學習目標
3. 該 stage 的可見核心詞（首次粗體、逐詞白話解釋）／最短選擇路徑
4. ## 🚪 進入條件 + ⏱ 時間估算（預設收合；Stage 6 / 7 可省略）
5. ## 📚 必修閱讀（全部必修項目直接可見；只有延伸閱讀收合）
6. ## 🛠 動手練習（核心練習先出現，延伸練習細節收合）
7. ## 🎯 精選 Projects 與學習資源（精選項目直接可見；只有完整 catalog 收合）
8. ## ✅ 進 Stage N+1 前的自我檢查
```

### 漸進式揭露

- 文件站建站時，`scripts/mkdocs_hooks.py` 的 `fold_sections` 會把長頁收成一行一個標題：開場和第一個 `##` 打開，`🛡`、`⚠`、`🛑` 開頭的段落也一直打開。整段只有一兩句話，或只有一個收合塊的，同樣打開，免得讀者點了才發現沒什麼內容。Stage 0–3 是三條路線的共用基礎，核心詞和動手練習也打開，靠標題裡的「核心詞」（Stage 0 是「核心名詞」）、「動手練習」認出來，改標題時要留著這幾個字。一段裡有兩個以上的 `###`，內容又夠長時，第一個打開，其他只留標題。夠長是指段落、清單項目、表格列和程式碼區塊合計至少 12 個，平均每個 `###` 至少 4 個。每個 `###` 只有一兩行的段落，例如名詞表，全部列出來。段落還關著時，標題下面列出裡面 `###` 的名字，超過四個就列前三個，第四行寫「還有幾個」，所以練習要取看得懂的名字，不是練習的說明放到別段。`🧩` 核心詞段不列名字，那裡的小標不是練習。段落最後的 `---` 在文件站不畫線，因為每一段已經有自己的線或框。不到三個 `##` 或很短的頁面不收。
- 排錯、費用和安全提醒放在用得到的那一步旁邊，或給自己的標題。接在自我檢查後面，會跟著自我檢查一起收起來，讀者找不到。
- 「進入條件」也會收起來。所以練習一開頭就要說在哪個資料夾做，缺檔案時去哪裡拿。B、C 共用第一頁把「路線 C 準備練習資料夾」放在練習最前面，就是這個原因。
- `docs/javascripts/sections.js` 負責四件事：點連結、搜尋或目錄時打開對的段落，回到看過的頁面或重新整理時還原打開的段落，「展開全部段落」按鈕，還有讓目錄（桌機在右側，手機在選單裡）不標示收起來的小標題。列印時全部展開，關掉 JavaScript 也能點開。`mkdocs.yml` 不用 `navigation.tracking`，它會邊捲動邊改網址，和連結搶位置。
- 文件站和 GitHub 有兩處不一樣，都在建站時處理。各頁的「← 回主路線」在 GitHub 上回到 README，在文件站回到網站首頁（`_BACK_LINK`）。左側選單和右側目錄的長標題只在詞和詞中間換行（`break_menu_labels_between_phrases`）。
- 這份文件說的「可見」，是指 Markdown 裡不放進預設關閉的 `<details>`。GitHub 上看各章原始檔仍是整頁展開。
- 不展開任何 `<details>` 時，讀者仍要看得懂「這章要學什麼、先做哪一題、成功長什麼樣」。
- 核心路標的 icon 必須保留並保持一致：`📌` 學習目標、`🚪` 進入條件、`🧩` 核心詞、`📚` 必修閱讀、`🛠` 動手練習、`🎯` 精選 Projects、`✅` 自我檢查。可調整白話標題，但不能在精簡時拿掉路標。
- 文件站會把這些記號換成插圖，對照表是 `scripts/mkdocs_hooks.py` 的 `_ILLUSTRATIONS`。段落收起來後，標題會一行接一行，所以上下兩段不能是同一張圖。`test_two_sections_in_a_row_never_show_the_same_picture` 會檢查。
- 動手練習的第一個動作優先給可直接複製、貼上或執行的最小成品。不要先叫初學者抄空白模板；空白模板只適合放在讀者看過成品之後的自行改寫步驟。
- 折疊與否看讀者現在需不需要。所有被稱為「必修閱讀」的項目、精選 Projects、精選學習資源與安全警告保持可見；時間、先備工具、費用、完整 catalog、補充原理、疑難排解與延伸清單預設收合，且 `<details>` 不加 `open`。若一張長表本身就是本章的精選清單，它仍保持可見，不能只因為列數多就藏起來。
- 可被其他頁面深連結的 heading 必須留在 `<details>` 外。標題後先給一句成果，再收合詳細步驟，否則瀏覽器會跳到一個仍然看不見的位置。
- 每題仍以 Ollama 本機版為主要做法，但不再一律展開。練習標題、成果與第一個動作保持可見；只有在本機版是讀者眼前唯一要做的事，而且展開後內容很短時，才可使用 `open`。長程式碼與疑難排解預設收合。Anthropic 雲端版仍預設收合；外層若已是延伸練習的收合區，內層不得預設展開。

### Reader UX ratchet

- `scripts/reader-ux-pages.yml` 只登記已完成三語遷移與人工複查的頁面。未遷移頁面不會因新規則一次全部失敗。
- `scripts/check-reader-ux.py` 使用保守的 source-level proxy：計算第一次開頁時可見 Markdown 的非空白字元。預設展開內容與可見 fenced code 會計入；HTML comment 與收合內容不計入。這是可重複的 ratchet，不宣稱等於瀏覽器 DOM 字數。
- 每頁分別設定三語字數上限、預設展開數量、必須留在 `<details>` 外的精確 heading／anchor、核心詞契約，以及分組資源表的 `rowspan`。完成一次精簡後只能維持或收緊，不可靜默放寬。
- 時間、先備條件、環境、費用、預算、選修、補充資料、疑難排解與完整 catalog 可預設收合。必修閱讀、精選 Projects 與精選學習資源直接可見。
- Gate 只證明可量測的結構沒有倒退。第一次讀者能不能用自己的話說出下一步，仍要在人工審查確認。

### 公開入口固定結構

**GitHub 首頁和文件站首頁是給不同的人看的。** `README*` 的讀者多半看得懂程式碼，想知道專案有什麼、能不能直接用。所以徽章下面放兩行：想讀教材的去文件站，想看程式的去 `examples/`。投稿、引用、授權、贊助和 Star 歷史都只放這裡。`index*` 的讀者是來學的，很多人用手機，不一定寫程式。所以第一個畫面是一句話和三個按鈕，點下去就是第一個練習，不放徽章和專案事務。

兩邊共用同一份路線、站名、時程、第一個練習和 AI Agent 的說明，由測試比對。文件站的「關於」頁是 README 的副本，建站時會拿掉「去文件站」那一行。

三語 `README*` 與 `index*` 都從共用基礎 Stage 0–3 開始，再分成路線 A、B、C，並標出 B、C 共用與選修。
README 的路線表用最後一欄回答「做完會得到什麼」。每條路線的總週數和每週時數寫在課程地圖開頭，
`stages/tools-and-skills*` 的結尾再提一次。單章要花多久寫在該章，不另外做總表。

README 的三條路線、總時程和每一段的一句話直接看得到，表格點開再看。練習說明先讓讀者直接
複製／執行 `starter.py`，一次只改一件事並重跑測試；不要求先抄空白檔案或整份重寫。

三語 banner 是本次明確核准的動畫 SVG 例外，畫布是 `1672×1012`。共用基礎畫成一個大圓，拉出三條路線。
B 和 C 中間匯進「B、C 共用」圓圈，再各自接到 B5 和 C4。每一站有圖示和編號，最後匯到選修與結業專題。
圖上不放週數、月份、每週時數、價格、版本、年份或 stars；箭頭、文字、icon 與框線不得重疊。

Banner 沿用原有的紙張質感、插圖風格與配色，由 `scripts/build-banner.py` 和 `scripts/roadmap-labels.json` 產生。
18 秒循環中，光點依序走過共用基礎、A、B 和 C，收尾時五個角色同時淡亮，提醒讀者可按需求選讀。標題、卡片和接線固定。

**社群分享圖另外畫。** `resources/ui/social/social-preview*.png` 由 `scripts/build-social-card.cjs` 產生，字在 `scripts/social-card.json`。
只留三條路線、站號、共用的部分、時程和五種讀者。底色留白，縮成手機貼文的大小也讀得到路線和週數。
A 藍、B 綠、C 橘，大家共用的部分都用紫色。三條路線先走到共用選修，再分到五種讀者，因為每種讀者都能選任何一條路線。
讀者上方寫「也可從角色開始」，免得看起來像要走完路線才輪到角色練習。
五種讀者的顏色和 README 主圖右側相同。分享圖可以放週數，README 主圖不放。

文件站的每一頁都用這張圖當連結預覽（`docs/overrides/main.html`）。GitHub 的 Social preview 要由維護者手動上傳。

三份 PNG 從同版 SVG 內嵌的原圖解碼輸出，沿用原檔名；減少動態模式只顯示這張原圖。README 的 banner 下方不再放靜態圖或文件站捷徑，避免首屏重複入口；文件站仍可從下方徽章與徽章下面的第一行進入。PNG 繼續供文件站的停止／播放控制、無 JavaScript 或系統偏好減少動態時的 fallback，以及 PDF 組稿。GitHub 是否播放必須以 README 嵌入實測，不能把檔案預覽等同 README；不支援時 SVG 本身仍須呈現完整靜態內容，不轉 GIF，也不提高圖片容量上限。

下方角色圖用同一套五張卡片和各語言的第一個練習說明能試做什麼。畫風和圖示跟主圖一致，一次只動一個圖示，最後兩秒靜止。README 以圖下的表格連到練習，文件站則提供可直接點擊的角色卡片。研究、開發、教學、知識工作和日常使用是平行選項。

角色圖有五張卡。「日常使用」那張連到路線 A，獨立的角色頁只有四頁。

角色圖仍是 lazy／async 的下方圖片，保留圖片與 caption 的原圖入口，加上與頂部共用的停止／播放控制。系統減少動態或無 JavaScript 時用同版 PNG，PDF 也用 PNG。動畫 SVG 例外目前只限 `banner` 與 `branch-decision-tree`，不推廣成全站重畫 SVG。README 課程地圖沿用封面動畫和章節表。舊圖把 A3 排在 Stage 5 前面，也漏了 Stage 7.5，已移除。

### Setup guide 固定結構

`resources/setup-guide*` 是零背景讀者的入口，不是工具安裝百科。固定可見順序為「這頁能幫什麼 → Web／Desktop／IDE／CLI Agent／API 五選一 → 七個核心詞 → 五個必讀官方起點 → 步驟 1–3 與兩個選做的成果與第一個動作 → 完成檢查 → 下一站」。讀者選一條路即可，不把五種入口寫成由簡到難、也不要求全部安裝。

必讀官方起點、五星編輯推薦、API Key 三不規則、`.gitignore` 先於 `.env`、可直接複製的 hello world、步驟 1–3 與選做的深連結保持可見。完整 Web／Desktop／IDE／CLI catalog、其他 Provider、替代安裝、系統條件、排錯、`CLAUDE.md` 與 Skill 完整範例可以收合；7 個 `<details markdown="1">` 全部預設關閉。完整入口表用 `4／4／5／7`、必讀表用 `2／1／1／1`、Provider 表用 `7／1` 的真正 rowgroup 合併分類。

安裝命令、驗證方式、API Key／authentication、Provider 入口與專案狀態使用 90 天 freshness marker。固定價格、免費週期、促銷 credits、沒有來源的「最便宜／最強」與 Node-first 舊安裝路徑不得寫回。這頁的五門選擇表比裝飾性概念圖更直接，所以不為了版面齊全而新增圖片。

### Examples index 與 Agent 工具分類固定結構

`examples/README*` 是可執行範例的入口，不再複製 Stage 1 的完整模型與價格 catalog。固定可見順序為「五個核心詞 → 四個學習目標 → 三份必讀 → 第一個 Mock 命令 → 本機版／雲端版與離線測試 → 實際資料夾索引 → 三個本機預設 tag → 資料夾契約 → 六筆評分資源 → 完成檢查」。實際資料夾數、Ollama tag 與下載大小由 fact pack 和測試鎖定；環境、費用、Windows 編碼、貢獻與排錯預設收合。必讀、Stage 索引與完整 `2／2／2` 資源表保持可見。

`resources/agent-paradigms*` 用三條獨立軸教工具分類：**Identity** 說工作、**Surface** 說入口、**Deployment** 說位置；不再把 IDE、Terminal、Provider 選擇、Cloud 與 Edge 寫成五個互斥產品型態。OpenCode／Pi 是 Coding Agent／Harness，OpenRouter 是 Router，Ollama 是 Local Runtime；Subagent 是工作分派方式。必讀、Subagent 定義與完整 `5／2／2／3` 評分資源表保持可見；生活情境與部署安全細節可收合。不得凍結 stars、provider 數、VPS／硬體價格、推理上限或「零資料外洩」等絕對承諾。

### Resource hub 固定結構

`resources/README*` 先讓讀者選一件事做。第一列從 A1 試用現成助手開始，想寫程式的人再選 Python。GitHub 放在表格後補充。接著用五個詞說明資料類型，列出教材用途、限制、返回路線與完成檢查。延伸閱讀與維護規則各放在一個預設關閉的 `<details markdown="1">`。

教材表用 `4／4／3／4／1` 五個 `<tbody>`，以 `scope="rowgroup"` 與 `rowspan` 合併分類。連結用讀者看得懂的名稱。三語順序、用途和限制一致。標題不寫固定總數。新增獨立教材前，確認至少三個章節、路線或角色會用到，否則留在原章節。

### 課程地圖固定結構

`resources/courses*` 不做證書排行榜。先讓讀者依用途選課，說清楚哪些課要懂 Python 和語言模型，再說明課程、證書和徽章。精選課程、星等、可複製的會議紀錄和核對方法都保持展開。使用現成助手的人到 A3，自己開發的人接 C1／C3／C4。五個名詞用 3／2 合併表，說明能證明什麼、有哪些限制。證書細節和維護方法才收合。查核日期分別放在 Hugging Face 單元和課程表下方。

13 筆主資源依 `3／6／2／2` 分成免費打底、建構與上線、較長系列課、中文供應商路線。每組使用獨立 `<tbody>`、`scope="rowgroup"` 與真正 `rowspan`；一列只放一個主課程 URL，中文伴讀等補充入口放在表格外。星等只表示教學價值、實作完整度、更新狀態與可轉移性，不表示證書排名，也不保存 GitHub stars。

**Certificate of Completion**、**Skill Badge**、**Professional Certificate** 與 **Certification Exam** 必須分開定義。沒有官方證書條件就寫未明示，不自行補成「免費證書」；費用、cohort、證書、評量與 repository status 使用三語一致的 90 天 freshness marker。官方頁證明課程與證書事實，canonical repo 證明開源教材狀態，第三方文章只能當線索。

### 全站白話規則（ELI5）

這是整份學習地圖的共同 gate，不是 Stage 0 的特殊語氣。目標是讓五歲小孩也能跟得上「現在要做什麼」，但不把技術內容寫錯或寫成幼稚口吻。

- 技術詞第一次出現在可見教學文字時，用**粗體**標出；緊接著先說白話用途，再保留正確術語。例如：「讓程式拿資料的入口（**API**）」。頁面 H1 可以直接使用章名，但正文第一次使用仍要套用這條規則。
- 漸進式揭露只能收起次要細節。後文、練習或 self-check 會用到的核心名詞，必須留在可見主線，並在第一次出現時用白話解釋；不能為了縮短頁面而刪掉。
- 一句只說一件事，一個步驟只要求一個主要動作。長句拆開，縮寫與 jargon 不可在可見主線中突然出現。
- 指令、檔名、錯誤碼、模型名稱、價格與數字保持精確；ELI5 不能拿來刪除必要條件或安全提醒。
- 若一個概念需要多段說明，主線先留一句「它有什麼用」與下一步，完整原理放進預設收合的 `<details>`。
- Review 時不只問內容是否正確，也要問第一次來的讀者能否在不展開選單時，說出下一步與完成標準。

### 核心詞契約

- 每個完成回溯的 Stage／Track，都要在第一個練習前放一個可見核心詞區；不能藏進 `<details>`。
- 每個詞獨立說明「它是什麼、像什麼、這章用它做什麼、正確技術名稱」。先用白話搭橋，再保留英文名、縮寫或規格名稱，讓讀者之後查得到。新建或輪到閱讀體驗重整的頁面，若有四個以上核心詞或可分成兩組以上，使用一張保持展開的合併表：分類、正式核心詞、白話說法、本章用途／技術界線；同組使用獨立 `<tbody>` 與真正 `rowspan`，不在表格前後再複製同內容速記。尚未重整的既有頁面依 stacked PR 順序遷移，不在單一 PR 一次改寫全站。
- 核心詞只收後文、練習或 self-check 真的會用到的概念。普通名詞不為了湊數拉進來；也不能為了縮短頁面刪除重要術語。
- 三語使用相同概念 ID 與順序，內容意思一致。翻譯可以自然，但不能一種語言多講限制、另一種語言少講用途。
- `scripts/reader-ux-pages.yml` 的 `core_terms` 會鎖住核心區與第一題的位置、第一次可見用法的粗體、定義標籤順序和最低解釋長度。這是結構 gate；比喻與定義是否正確仍由人工 review 判斷。

### 概念圖契約

- 圖只整理已經用白話定義過的關係，不能讓新名詞先在圖裡突然出現，也不能用圖片取代可搜尋、可翻譯、可被螢幕閱讀器讀到的正文。
- 教材圖和主頁 README 的主圖用同一套設計：白底、粗體深藍標題、彩色路線接實心箭頭、白色圓角站點、上緣深色編號、彩色卡通圖示、充足留白，只有一個主要閱讀方向。每張圖只回答一個核心問題；放不下就拆圖，不能縮字硬塞。
- 教材圖由 `scripts/build-lesson-diagrams.cjs` 產生，文字放在 `scripts/lesson-diagrams.json`。小機器人代表助手，人物代表讀者。中文和英文分行寫，或中間空一格。做法和每張圖的用途寫在 `resources/diagrams/locale-variant-prompts.md`。
- 三語頁使用同一畫布比例、構圖、格線與語意，各自引用 `.png`、`.en.png`、`.zh-Hans.png`；每張都要有在地化 alt text。三語卡片位置、外距、內距與同層高度保持一致。
- 箭頭只走留白通道，不穿過文字、icon 或其他卡片；arrowhead、icon、標籤與框線不得互相重疊。所有同層卡片依共同格線、等高與一致內距對齊。
- 型號、價格、數量與狀態等易變事實，必須和正文採用同一官方證據。沒有通則就不用看似精確的固定數字。
- 產出後逐張以原尺寸人工檢查安全邊界、文字、繁簡字形、箭頭方向、共同格線與對比，再跑 image-locale gate 與三語網站 build。任何文字、icon、箭頭或框線重疊都視為失敗，不用「縮小看還可以」放行。
- 發布站由 `mkdocs_hooks.py` 統一替非首屏教學圖加 lazy loading、async decoding 與可鍵盤操作的原圖入口；README 頂端 banner 保持 eager。不要在各章重複手寫 HTML。新增或替換圖片時必須通過 `check-image-delivery.py` 的單圖、單頁、總量與 rendered-HTML ratchet；若要放寬上限，PR 必須附瀏覽器量測與理由。人工另以 320／375／768／1440 px 檢查圖、caption、表格與觸控目標，不能把「沒有 overflow」當成圖中文字已可讀。

### Glossary 固定結構

- Glossary 是查字入口，不是一般章節。快速地圖、工具身分表、每個詞的 heading 與一句白話定義都保持可見，讓搜尋、深連結與螢幕閱讀器直接找到答案。
- 只有 maintainer 用的完整分類表、來源與查核說明可以預設收合。不能把重要詞的最短定義藏進 `<details>`。
- 工具身分要分清 Provider API、Router、Model Runtime、Coding Agent／Agent Harness 與 Agent Framework；同一個產品能連到別的層，不代表它們是同一種東西。
- 型號、價格、context 與固定 token 換算不在 Glossary 複製快照；Glossary 連回有 freshness gate 的章節或官方文件。協定版本與產品狀態只寫已查證範圍，不用第三方排名補空白。

### 易變資訊與查核日期

- 模型名稱、價格、context、授權、preview / GA / deprecated 狀態，只能引用供應商正式文件、release notes 或官方 model card。
- 有易變資訊的頁面把 ISO 查核日期用小字放在受影響的表格或段落附近；只有該內容本身是補充資料時才可跟著收合。頁首 `freshness` HTML comment 不顯示，但要寫繁中 canonical 路徑、`verified_on`、scope 與最大查核週期，且三語完全相同。
- 可見日期只寫查核範圍與日期，不加通用的永久性提醒。超過建議週期由排程提出 warning；缺少 marker、格式錯誤、未來日期或三語不一致則由 gate 阻擋。
- 後續每個 stage 使用獨立 PR 完成事實查核、繁中定稿、三語複查與 review，不建立跨全站的大型 freshness diff。

**已知例外**：

- **Stage 0**：認識 AI 代理人，以三筆餐費練習。開源專案和程式練習放在補充教材。
- **Stage 5（B3）**：先匯入朋友的回覆，練習挑工具和檢查權限。五家主流助手的比較和 5.1–5.8 在 `resources/coding-agent-reference.md`，當查閱資料，不要求每一節都做練習。
- **Stage 6**：直接跳過進入條件 section（前面 stage 已隱含 prerequisite）；Stage 7 仍保留可見進入條件，讓讀者先確認 Stage 4／5／6 的必要基礎。
- **Stage 7 Eval**：先教 **Outcome**，再教完整 **Eval Case**、**Eval Suite** 與 **Reviewed Eval Set**；最後才補充 Golden／Reference Set 等外部常見名稱。Eval Case 至少交代 input、initial state、success criteria、forbidden actions、optional reference answer、grader 與 case metadata。Golden Set 不只是 input，也不等於訓練資料或 Few-shot；Development cases 用來調整，frozen holdout 只在 release candidate／最後驗證使用。報告保留 dataset version、split、trials、grader、Outcome、Trajectory 與 baseline；不能把 20–50 cases 說成所有專案的硬性最低數，也不能因單次隨機失敗直接判定 regression。
- **Stage 7.5**：reading-map（進階概念 + reading path），沒有 動手練習、只有輕量 self-check——是 production 之後的 frontier 概念地圖，不寫 code
- **Stage 8**：三條路線都能讀的選修，教怎麼選操作介面。可見主線先定義 8 個粗體核心詞，再用平行選擇圖分清 Search／Fetch、Browser Use、Computer Use、Sandbox，接著保留四道安全檢查、兩題第一步、五筆精選入口、22 筆完整五星資源與短版 self-check。Computer Use／benchmark、Browser Use、Sandbox、兩軌進階做法、安全案例與未來介面放進 9 個預設關閉選單；完整資源表固定用 `5／6／4／5／2` 五個真正合併的 rowgroup 並保持可見。四張介面卡不是固定升級順序，舊 heading 以空 anchor 保留深連結。

每個 section 的功能：

### 學習目標
- 必須**可量化**（不是「了解 X」，是「能用 PyTorch 寫一個 ReAct agent」）
- 4-6 個 bullet（多會 dilute、少會缺失）
- 每個 bullet 對應 1 個 self-check question

### 進入條件
- Stage 跳級者的 self-test：「你已經會這些就能直接從這個 stage 開始」
- Stage 0 沒這個 section（Stage 0 本身就是 entry condition）

### 必修閱讀
- 3-5 個 link（多會讀不完、少會 under-cover）
- 該 stage 開始前 / 中 / 後都行，但「不讀就跟不上」是判準
- 偏好官方 doc / 經典論文，不放長部落格
- section heading、閱讀目的與全部必修連結直接可見；延伸閱讀才收合，避免把「必修」藏起來後又要求讀者記得打開

### 動手練習 Projects
- 通常 3-5 個（Stage 1 / 3 因為要 cover 多個概念，會到 5-6 個）
- 每個都有具體成功標準（跑出某個輸出、看到某個錯誤等）
- **必須是「不動手就學不會」的東西**——光讀光看不算

### Eval 證據契約

- 初學者第一次遇到 Eval 時，先看懂「想要的 Outcome → 一個完整 Eval Case → 一組有版本的 Eval Suite → 人工檢查過的 Reviewed Eval Set → 每題怎麼判 → 改前基線 → 開發集反覆改 → 保留集最後驗」；工具與 dashboard 排在概念之後。
- Eval suite 至少記錄 dataset version、case ID、split、success criteria／reference、grader、trial 次數、Outcome、Trajectory 與 baseline。安全、成本與可靠性也可以是 regression，不只比較文字品質。
- 能用程式精確檢查的先用 deterministic grader；使用模型或人工評分時，留下 rubric、grader 版本與原始證據。空輸出、格式錯誤或缺少必要證據不得預設通過。
- Development／reference cases 可在每次修改時重跑；frozen holdout 不拿來逐次調 Prompt、模型或 Harness，只在 release candidate／最後驗證使用。模型有隨機性時以多次 trials 與預先寫好的門檻判斷，不以單次波動阻擋或放行。
- 動手練習 跟 self-check 是 **conceptual coverage 對應**（不是 1:1 編號對應）——跑過 動手練習 後，self-check 整體應該能過；單一條 self-check 可能對應到多個 動手練習
- Stage 5 因為 sub-section（5.1-5.8）結構，動手練習 分散在各 sub-section

### 精選 Projects
- 跑完 動手練習 後的延伸學習
- 精選項目與五星編輯推薦度直接可見；只有更長的完整 catalog、安裝細節與替代方案收合
- 每個 entry 照 [style guide](../resources/style-guide.md) 1 schema
- 事實由現行官方文件、規格或 model card 證明；動手路徑再搭配知名或廣泛使用的代表 repo。人氣只能幫忙找候選，不能取代維護、License、安全、用途與限制的查核，也不保存會變動的 GitHub stars 數字。
- 數量：通常 7-15 個（Stage 5 例外，20 個分散在 4 個 sub-section）
- 分類型資源表若同一分類連續出現兩列以上，每個分類使用獨立 `<tbody>`，分類欄再以 `scope="rowgroup"` 與 `rowspan` 合併；欄位表頭使用 `scope="col"`。這讓螢幕閱讀器與視覺版面讀到同一組關係，也不讓讀者重複掃描相同標籤。不同分類不可只因欄位文字相同就跨組合併。

### 自我檢查
- **measurable**——能 verify 的不是「了解 X」
- 通常 4-6 個 checkbox（依 stage 範圍調整；不固定數）
- binary judgment（會 / 不會），全部能勾才算通關

---

## 動手練習設計原則

### 為什麼必跑、不能只是讀

Stage 3 的 6 個動手練習是整個 catalog 最重要的設計決定。理由：

agent 寫過 vs 沒寫過 ≠ 多讀一篇 paper vs 少讀一篇。寫過的人後面學 LangGraph 知道 framework 在抽象什麼；沒寫過直接學 framework 會被 magic 困住。

所以 Stage 3 結尾的 gate 會直接檢查：讀者能否說出 `schema → call → execute → result → answer`，並寫出有 allowlist、參數驗證、最大步數與停止條件的 loop。跳不過就回練習 1 或 3 重跑，不必重讀整章。

### 具體成功標準（不是「了解 X」）
反例：「了解 ReAct pattern」→ 不可量化
正例：「給 5 個工具的 agent 完成『找台北人口除以紐約人口』的多步推理」→ 可量化

### 數量
- 3-5 個是 sweet spot
- 多會 dilute（讀者覺得負擔大、跳過）
- 少會 under-cover（譬如 Stage 1 只有 3 個 動手練習，但要涵蓋 API call / token / pricing / cross-provider / error handling / local LLM——所以該 stage 後來補到 6 個）
- Stage 3 也是明確的 6 題例外：完整來回、多工具、ReAct loop、多步任務、錯誤處理與 schema eval 各自有不同成功條件；主線先要求 1–3，4–6 作為穩定性加固，避免一次造成負擔。
- Stage 5（B3）的練習從匯入 `replies.csv` 開始，唯讀 MCP 連線練習沿用同一份回覆。5.1–5.8 是查閱入口，不要寫成各自都有 2–3 題。

---

## Entry 選入 / 排除原則（補強 [style-guide](../resources/style-guide.md)）

style-guide 講格式、用詞、license。這份補跨 stage 的考量：

### 跟 stage 核心問題的相關度
entry 的「教什麼」應該是該 stage 核心問題的一個答案的具體實作。

- Stage 1 核心問題：LLM 是什麼。→ Anthropic Cookbook（教怎麼用）✓、rasbt/LLMs-from-scratch（教內部）✓
- Stage 1 核心問題不該 cover：tool use（那是 Stage 3）、memory（那是 Stage 6）

### Entry 不重複
- 同一 repo 在不同 stage 出現要有不同 framing（譬如 `obra/superpowers` 在 Stage 5 是 SKILL.md collection，在 for-developer 是 TDD skill）
- framing 重複的 entry 要刪一個

### 廣度 vs 深度
- 同類型只收足以說清楚取捨的代表入口；數量本身不能證明完整或有用。
- 同 audience 的項目要各自補上不同工作、限制或部署形狀；只換名字但 framing 相同的 entry 不重複收錄。

---

## 公共資源入口與 catalog 的固定閱讀形狀

公共資源分成三層，不能把首頁、索引與完整 catalog 混成同一堵工具牆：

1. `RESOURCES.md` 先讓讀者按工作選路，直接看見 **MCP**、**Skill**、**Plugin** 三個核心詞、五個安全起點與 16 筆有編輯評分的精選資源。精選表使用 `4／3／4／4／1` 五個真正合併的 rowgroup；只有挑選規則與補充治理可以收合。
2. `resources/README.md` 直接顯示七個工作入口；維護者說明與補充導覽預設收合。
3. `resources/mcp-skills-catalog.md` 直接顯示全部工作分類與每類安全邊界；完整 entry 放在各分類的預設關閉 `<details>`，因為讀者只在需要該工作時才展開。機器可以計數，讀者頁面不宣告會自然漂移的總數。

三語必須保留相同的 entry URL、順序與 `⭐⭐－⭐⭐⭐⭐⭐` 編輯推薦度；評分不是 GitHub stars，也不是客觀排行榜。官方狀態、hosted endpoint、認證、權限與 service availability 以供應商文件為準；社群 repo 的 canonical owner、redirect、archive、license 與維護訊號由 repository-freshness workflow 掃描，再由人判斷。沒有 release 或較久未 push 只能是複查訊號，不能自動刪除仍穩定且有教學價值的工具。

catalog 不使用 popularity 排名、固定 GitHub stars、固定安裝時間、會自然改變的整合數、免費額度保證、單一 last-commit 日期或永久模型分工。高影響工具先教測試資料、read-only、最小權限與人工核准；金融 entry 必須明說不是投資建議。`modelcontextprotocol/servers` 只作 reference implementation，不當成 production 推薦清單；產品顯示名稱使用 Gemini Notebook，舊的 NotebookLM 只留在 package、URL 或歷史識別說明。

### Cookbook 的固定閱讀形狀

- Cookbook 是從 B3 連到可執行成果的實作入口，不是另一站。可見主線固定為「用途 → 六選一 → 六個核心詞 → 六份 recipe 的標題／成果／第一個動作 → 必修閱讀 → 精選 Projects 與學習資源 → 完成檢查」。
- 六份 recipe 固定涵蓋 Skill、MCP Server、Office 文件、Gemini Notebook、Zotero 與本機 LLM＋CLI Agent。每份完整步驟、替代路徑、費用、安全細節與排錯放進預設關閉的 `<details markdown="1">`；共九個 details，不使用 `open`。
- 必修閱讀、精選 Projects、編輯評分與成功條件保持可見。14 筆資源固定分成 `2／2／2／2／3／3` 六組，每組使用獨立 `<tbody>` 和 `<th scope="rowgroup" rowspan="N">`；不顯示 GitHub stars。
- 易變命令、產品名稱、授權、API 行為與安全限制使用官方來源和 90 天 freshness marker。社群整合必須明標非官方、可能失效與可用的官方 fallback；三語保留相同 URL、命令、日期、評分與風險。

---

## Self-check 怎麼設計

### Measurable 是核心
反例：

- 「了解 LangGraph」 ❌
- 「能解釋 LangGraph 為什麼用 graph」 ❌（subjective）
- 「能寫一個 LangGraph workflow 含 conditional edge + checkpoint」 ✓（binary）

### 跟 動手練習 對應（conceptual coverage，不是 1:1 編號）
跑完該 stage 全部 動手練習 之後，整份 self-check 應該能過。但**不要求 Hello-N 對應 self-check N 號這種編號 mapping**——一條 self-check 可能 cover 多個 動手練習，反之亦然。範例：Stage 3 的 self-check 第 1 條「定義一個 tool schema」對應 練習 1，但 self-check 第 2 條「不靠 framework 寫 ReAct」其實是 練習 3 的能力。

### 例外：abstract concept check
有些核心問題很難 measurable（譬如「為什麼 agent 需要退出條件？」）——這時用「**能不能口頭解釋給朋友聽**」做替代。但這種 check 不該超過 self-check 總數的 30%。

---

## Stages 之間的銜接

### 跨 stage walkthrough 怎麼用
[`walkthroughs/build-first-agent-in-7-steps.md`](../walkthroughs/build-first-agent-in-7-steps.md) 用同一個 Paper Summary Bot 串完 Stage 1 到 7，再以 Stage 8 的最小介面與安全出口收尾。這份是 stage 之間銜接的 ground truth：每個 stage 結束時 Agent 應該長什麼樣，下一 stage 怎麼增加新層。

Walkthrough 的固定 production 收尾是 `Eval → Observability → Human Approval／Checkpoint／Resume／Recovery → Deploy → Stage 8 最小介面`。Stage 6 之後必須保留一個有明確 step budget 與 typed result 的 current-agent 入口；Eval、trace 與部署全部呼叫它，不得退回較早、功能較少或安全邊界較弱的示範。必須讓 **Outcome** 與 **Trajectory** 都能被檢查；敏感外部寫入前先停下，checkpoint 與 idempotency 支援安全 resume；遇到來源、Eval、預算、approval 或 ledger 衝突時，`needs_review` 是正式安全出口。Stage 8 先選 API／Fetch，只有任務真的需要才升級到 Browser Use、Computer Use 或 Sandbox。

如果某個 stage 改了結構（譬如 Stage 6 換了 vector DB、Stage 7 改 production 順序、Stage 8 改介面邊界），walkthrough 也要同步改——這是 maintain cost，但確保 stage 之間真的能串得起來。

---

<a id="stage-0-為什麼可以-skip"></a>

## Stage 0 和補充教材怎麼分工

- 用東京雨天改行程說明代理人看了結果會繼續、換個做法或停下來問人。先講個人助手，再介紹四種可能重疊的用途。
- 用查開館時間和買票說明模型、工具、Harness 和權限，連到 Stage 1、3、6、7。餐費練習保留兩段能直接複製的要求，先保留原始明細，再區分實際花費和可報帳金額。完成後即可前往 Stage 1。
- [開源專案入門](../resources/github-guide.md) 先帶讀者找使用說明和授權。要一起改文件，再看協作名詞和實際截圖。保留 4 筆 Git 資源。
- [第一次跑 Python 範例](../resources/first-python.md) 先帶讀者看懂開發工具，查一次 GitHub 公開資料，用 Git 保存版本。安裝交給設定指南，另外保留 14 筆評分資源。只用 App 可以跳過這兩份指南。

---

## 不在這份的內容

- **個別 stage 的 entry 詳細**：見 `stages/0X-...md` 本身
- **branch 設計理由**：見 [`../branches/DESIGN.md`](../branches/DESIGN.md)
- **entry schema / 用詞規範**：見 [`../resources/style-guide.md`](../resources/style-guide.md)
- **跨 stage 範例**：見 [`../walkthroughs/build-first-agent-in-7-steps.md`](../walkthroughs/build-first-agent-in-7-steps.md)


### GitHub 原生表格與網站排版

學習資源表同時服務 GitHub Markdown 與文件站。原生 Markdown 表格用置中的 `markdown="1"` 外框，說明欄明確靠左；HTML 表格置中，合併分類與短評分置中。資源欄改用沒有段落預設留白的 `div[data-field]`，保留所有資料、URL、星等與分組。GitHub 會移除 class／data 屬性，所以原生版須靠可接受的 HTML 排版，不能用手機文件站的 CSS 通過來代替驗收。reader UX 量測不把表格對齊冒號算成新增敘述，也不能為了計數而插入改變原始 HTML 巢狀關係的容器。

桌面資源比較優先五欄：分類、專案／文件、推薦度、用途、限制；資料不足不硬湊五欄，也不新增星等。GitHub Markdown 保留多欄比較；文件站在手機／平板可將同一份資料直向排滿寬。說明文字靠左，分類與星等可置中；置中的是整張表，不是所有敘述。

路線與選路表需另做名稱換行驗收：完整章名與入口不能因欄寬留下孤字。依實測選擇名稱欄寬，長名較多的路線保留自動欄寬；手機文件站將同一份資料滿寬直向排列。這不是新增教學內容，也不縮短正式名稱來配合欄位。

路線 B 的核心詞在 Markdown 裡是分組表格，GitHub 的讀者一眼能比較。文件站建站時，`mkdocs_hooks.py` 的 `list_short_terms` 把同一份表格換成條列，手機一個畫面看得完。條列照原本的順序放詞、白話說法和這次怎麼用，不放欄名和分組名。只換有標 `reader-terms-list` 的表格，用在四到六個詞的頁面。詞比較多的頁面在文件站照樣用表格。


### 補充教材：從改文件到 GitHub 的截圖導讀

- 用讀者自己的練習儲存庫串起 Branch → 編輯／存檔／檢查 → Staging Area → Commit → Push → PR／Review → Merge → Pull。本機與 GitHub 分開說明；先定義 Clone、origin、暫存區、Fork 等新詞，不假設新手已懂。
- 重要操作順序、三張截圖的逐號文字說明都直接可見；名詞表與 18 筆評分資源分放兩份補充教材。新增內容需經新手冷讀後才重新設定 Stage 0 的可見字數上限，其他頁面不放寬。
- Commit、PR／Merge、Issue 使用本專案的真實公開頁面。以紅色框與編號直接指認欄位，再對照同號說明。三語共用取景與編號，各自使用對應語言的標註；原始 GitHub 介面不翻造。
- 作者與提交者、Commit 時間與 Push 時間分清楚。Merged 表示已合併；Closed 只表示結束追蹤。自己的儲存庫可自行檢查，合作專案的核准要求依實際規則；不能把 Checks 數量當成通過證明。
- 手機提供完整可見的逐號說明與原圖放大入口。教學紅框不是 Diff 的刪除標記；截圖若只圈新增行，必須明說其他差異到原頁查看。

---

## 歷史：兩條軌道時期的設計（2026-12-22 前）

以下保留當時的決定和理由。這一節的 A1–A3 是現在的 B1、B2、B5，Track B 是現在的路線 C。新的順序以本文件最前面為準。

從 Phase 7 開始 catalog 拆成兩條軌道。原本的線性 Stage 結構**還在**（現為 Stage 1-8，後來補了 Stage 7.5 進階概念 reading-map 跟 Stage 8 Agent Interfaces），但定位變成「**Track B — Agent Builder**」（從零打造 agent 的路線）。新增的 `tracks/cli/A1-A3` 是「**Track A — CLI Power User**」（在終端機練習使用現成的 Agent）。結業時可用聊天或終端機助手整理報價，核對原信後再改表。Track B 要交出同事也能操作的比價工具，依需求選用多助手或文件檢索。

### 為什麼分軌

原本 7-stage 假設讀者都想「**從零打造 agent**」（寫 Python、選 framework、自己 deploy），但實際上：

- 多數 AI agent 使用者**沒在自己寫 agent**——他們是 Claude Code / Cursor / ChatGPT 重度使用者
- 「framework-heavy」內容（LangGraph / AutoGen / Smolagents 等 Stage 4 那塊）受眾比 CLI 工具小很多
- 但「打造 agent」這條路還是有受眾（研究者、ML 工程師、想懂內部的人）

所以 Phase 7 的決策：**不刪內容、加軌道**——保留 Track B 給 builder，新增 Track A 給 CLI user。

### Track A 的 sub-stage 為什麼是 3 個（不是 5 個）

**初版草稿（A1-A5）→ 合併後（A1-A3）**：

<div align="center" markdown="1">

| 草稿 | 草稿主題 | 最終歸屬 |
|:---|:---|:---|
| A1 | CLI 入門 + 選擇 | → 最終 A1 |
| A2 | Workflow（project instructions / Skill / 任務拆解 / portable prompt） | → 最終 A2 |
| A3 | MCP 接 CLI | → 最終 A3 |
| A4 | 多 CLI 並用 | → 移到最終 A1／A2 的工具比較與 portable prompt |
| A5 | Production CLI workflow（CI / cost / observability / team sharing） | → 最終 A3 |

</div>

合併邏輯：

- 草稿 A3 + A5 都是「**把 CLI 安全接到外部系統 / 團隊流程**」這同一件事，合併後仍是一條完整主線
- 草稿 A4 的工具比較放到 A1，跨工具可攜做法放到 A2；A3 不先教同時放出多個 agent，避免初學者在學會安全界線前把流程變複雜
- 草稿 A1 邊界清楚（入門 + 選擇），保留為最終 A1
- 草稿 A2 邊界清楚（一個人在 CLI 內部如何工作），保留為最終 A2

最終 3 個 stage：

- **A1**：入門 + 選擇（CLI 安裝、認證、第一個任務）
- **A2**：Workflow Patterns（project instructions / Skill / 多步拆解 / portable prompt）
- **A3**：Integration & Production（單一受限 MCP、唯讀 PR CI、usage / cost receipt、版本化 team Skill）

判準：**3 個 stage 邊界清楚、不互相浸蝕**，每個 stage 對應一個明確的「我能跑出什麼」outcome。

### A1 的固定閱讀形狀

- 第一遍先用五個可見核心詞分清 **LLM**、**Provider API**、**Router**、**Coding Agent** 與 **Local runtime**。OpenRouter 放在 Router；OpenCode 與 Pi 放在 coding agent／harness；Ollama 放在 local runtime。
- `📌`、`📚`、`🛠`、`🎯`、`✅` 路標、必修閱讀與 11 筆五星工具表保持可見。時間、帳號、費用與完整步驟預設收合。
- CLI-1 的第一個請求使用可直接複製的完整 `text` block。CLI-1 至 CLI-4 的標題、anchor 與一句話成果保持可見。
- 11 筆工具表固定為 `4／5／2` 三組，保留既有五星編輯評分並移除會變動的 GitHub stars 數字。評分是路徑建議，不是總排名。

### A2 的固定閱讀形狀

- 第一遍只教三個可見核心詞：「Project instructions 像共同守則、Skill 像按需操作卡、One-off prompt 像臨時交代」，並保留 CLI-5 至 CLI-8 的標題、anchor、成果與 A3 入口。
- CLI-5 用「用途／禁止事項／驗證指令／交付格式」四欄做最小規則卡；不把 persona 或行數門檻當成跨 CLI 通則。
- CLI-6 教目前的 `SKILL.md`，只在相容說明提 `.claude/commands/`。核心內容可以共用，工具專屬的資料夾、frontmatter、permission 與 tool 名稱分開說。
- 必修閱讀與 16 筆五星資源表保持可見；時間、先備條件、完整工具位置、CLI-7／CLI-8 步驟、multi-agent 與疑難排解預設收合。
- `📌`、`📚`、`🛠`、`🎯`、`✅` 路標保持可見。完整資源表按語意分組；每組一個 `<tbody>`，分類欄用真正 `rowspan` 合併。三語的 rowgroup、URL、評分、命令、日期與安全限制必須一致。

### A3 的固定閱讀形狀

- 第一遍先用三個可見核心詞 **MCP**、**CI**、**Observability** 與一條安全階梯說清楚主線：唯讀 → 最小權限 → 示範 repo → 人工檢查 → 最後才考慮寫入。
- CLI-9 至 CLI-12 的標題、anchor、一句話成果、最短路徑、必修閱讀與 18 筆五星資源留在可見區；時間、完整步驟、疑難排解與 playbook 放進預設關閉的 `<details>`。
- Playbook 4 的標題與成果留在可見區，保護既有跨頁深連結；多 agent、fallback 與 failure injection 的理論導回 Stage 7.5，不在 A3 重寫一次。
- `📌`、`📚`、`🛠`、`🎯`、`✅` 路標保持可見。完整資源表固定為 18 筆、五個語意群組，`rowspan` 為 `4／5／4／3／2`。同類型只顯示一次分類名稱；保留五星編輯評分，不放 GitHub stars、排行榜或會自然變舊的數量。
- A3 的自動化預設只讀、最小權限、可留下 receipt，且必須有人檢查。不能把自動 merge、push、deploy 或未受限的 MCP 寫成初學者第一步。

### 為什麼 Stage 5 特別放在「兩軌共用」

Stage 5（Claude Code 生態）兩條軌都會碰到：

- Track A：A2 以多家官方 project-instructions／Skill 文件為主，Stage 5.1／5.3 只作 Claude Code 延伸；A3 用 5.2（MCP）+ 選擇性用到 5.3（Skills）跟 5.4（Plugins）。A3 的 CLI-12 教可版本化的 team Skill；plugin 是 Claude Code 的延伸選項，不假裝成每個 CLI 都通用的打包格式。讀的角度是「**怎麼用 CLI agent 把工作做好**」
- Track B：把整個 Stage 5 當「**Claude Code 內部運作**」的深度學，從 5.1 完整走到 5.7

但兩條軌**不需要重新讀整份 Stage 5**——Track A 看「用法」、Track B 看「內部結構」。同一份內容，兩種讀法。

**Stage 8（Agent Interfaces）是第二個兩軌共用 hub**，同樣的邏輯：Track A 學「怎麼用 Computer / Browser Use 委派任務」、Track B 學「怎麼把這些介面 embed 進自己的 agent」。Stage 5 + Stage 8 是整份 curriculum 的兩個 hub。

### Track A 跟 Track B 的 entry curation 差別

<div align="center" markdown="1">

| | Track A（A1-A3） | Track B（Stage 3-8） |
|:---|:---|:---|
| **entry 結構** | 大量 cross-link 到 Stage 5 / Stage 8 / cli-agents-guide | 完整獨立 entry（每個都有 schema 表格）|
| **entry 數** | ~24 個（多為 cross-link） | ~80 個（多為獨立 entry） |
| **新增 entry 標準** | 必須是 CLI agent 直接相關的工具 | framework / library / agent component |
| **更新頻率** | 高（CLI 工具迭代快） | 中（framework 更新慢一些） |

</div>

**判準**：Track A entry 出現的條件是「對 CLI workflow 有直接幫助」；Track B entry 出現的條件是「教讀者一個 agent design pattern」。

### 5 條 specialized branch 為什麼兩軌共用

走完 Track A 的 A3 或 Track B 的 Stage 7 後，都接到 5 條 branch（researcher / developer / teacher / knowledge-worker / everyday-users）。Branch entry 的 curation **不依軌道區分**——同一個工具不論是 Track A 用法還是 Track B 用法，都放在對應的 branch。

Branch 的可見主線沿用 Stage 的漸進式揭露規則：先定位角色、說清目標與核心詞，再給一個可直接複製的最小任務、三個起點、必修閱讀、精選 Projects／學習資源、完成條件與回到主路線的下一站。被稱為「必修」或「精選」的內容要直接可見；setup、帳號／費用、進階流程、替代方案與排錯才預設收合。研究人員與開發者頁另外以 `scripts/test_role_paths.py` 鎖住 citation 核對、私人資料、read-only plan、diff／test／rollback、工具身分與多 surface、三語資源表及 archived 狀態。

研究人員路線固定保留八個可見核心詞與「51.5% 在算什麼」的第一個練習，再用「一篇 paper、三個問題、逐條回原文」練一次。六份必修閱讀與 15 筆五星編輯評分資源表直接可見；資源分成 `3／4／5／2／1` 五組，使用真正 HTML `rowspan`，並由「可重現與證據」組補上文獻篩選、資料版本、實驗紀錄、可引用保存與環境重建。Gemini Notebook 名稱、隱私、citation、工具授權、封存狀態及研究服務轉型使用 90 天 freshness marker；GitHub stars 不進教材。OSF Projects 已宣布 2026-11-16 停止新建、2027-02-19 轉唯讀，因此不能再當成新研究專案的一般儲存預設；需要現行可引用保存入口時優先導向 Zenodo 或領域／機構核准 repository。

### 為什麼是 8 個 stage（不是 5 個或 10 個）

#### 太少（5 stage）的問題
要把 9 個概念塞 5 個 stage：API 基礎 / prompt / tool use / framework / Claude Code 生態 / memory / RAG / multi-agent / agent 操作介面（Computer · Browser Use）。塞下去結果是有的 stage 太擠（譬如 framework + Claude Code 擠一起，3-4 週的內容硬塞 1 stage），讀者跳不過去。

#### 太多（10+ stage）的問題
- 時程拉到 6+ 個月，多數人放棄
- stage 間的 dependency 複雜化——讀者看不懂為什麼要先學 X 再學 Y
- maintainer review cost 暴漲

#### 8 是「每階段獨立可學完、互相銜接、不重複」的折衷
8 個真正的 stage（Stage 1-8），外加 1 個 Stage 0（prerequisite gateway、可跳）跟 1 個 Stage 7.5（進階概念 reading-map、不寫 code 的中繼）= 10 個 stage 檔案。其中 Stage 5 跟 Stage 8 是 Track A / Track B 共用的兩個 hub。

**判準**：每個 stage 應該對應 1 個**核心問題**（下一節）。若一個 stage 裡塞 2 個核心問題，就該拆；若 2 個 stage 在問同一個問題，就該合。

### 為什麼 4 → 5 → 6 → 7 → 8 是這順序
- 4 framework 後 → 5 Claude Code 生態（為什麼 Claude Code 是核心？因為它把 5.1-5.4 的概念集成在一個工具裡）
- 5 → 6 memory（agent 有 framework 之後才會問「怎麼記住」）
- 6 → 7 multi-agent（單 agent + memory 都會了，才考慮多 agent）
- 7 → 8 agent 操作介面（agent 本身蓋好了，才學怎麼讓它操作 API 以外的真實環境：螢幕 / 瀏覽器 / sandbox）

不是純線性——Stage 4 有「memory peek」指 Stage 6（「LangGraph 有 checkpoint，那是 memory 的東西，到 Stage 6 會講」），讓讀者知道延伸但不卡關。

### ⭐⭐ 標記為什麼放 Stage 5

兩個原因：

#### 1. 這 stage 是 Claude Code 使用者的核心
Repo 名字是 `awesome-agentic-ai-zh`，受眾偏 Claude Code 使用者。Stage 5 是這個生態的完整教學——不會這 stage 就不算懂 Claude Code。

#### 2. 內容量比其他 stage 偏大
- 多數 stage：1-2 週、7-15 個 entry
- Stage 5：3-4 週、4 個 sub-section、20 個 entry
- Stage 7 也大（22 個 entry），但結構是 flat 的——Stage 5 的 sub-section 結構是它特別需要 ⭐⭐ 提醒的原因

所以額外加 ⭐⭐ 提醒讀者「這個 stage 比較大、結構比較複雜，別跳」。Stage 3 加 ⭐ 是因為「Hello Agent 是整個 catalog 最重要的轉折點」（不寫 ReAct 寫不出 agent）。
