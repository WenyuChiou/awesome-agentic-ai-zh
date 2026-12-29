<div align="right">
  <strong>繁體中文</strong> | <a href="./README.zh-Hans.md">简体中文</a> | <a href="./README.en.md">English</a>
</div>

# 核心練習：先停下、存好，再安全地繼續

你按下拒絕後，助手還會送出訊息嗎？這題不用模型，也不會真的寄信或修改外部資料。程式會把模擬動作記在本機的 JSON 檔，讓你核對哪些動作真的執行了。

對應 [C4 — Agent 上線工程：可測、可看、可停、可恢復](../../../stages/07-multi-agent-production.md) 核心練習 3。

## 🎯 學習目標

- **Human Approval（人工核准）** 讓程式在重要操作前先暫停。你可以核准（`approve`）或拒絕（`reject`）。
- **Checkpoint（檢查點）** 會把目前的進度存成檔案，等你核准。
- **Resume（續跑）** 是重開程式後，用原本的任務編號（task ID）接著做。
- **Recovery（復原）** 時，如果進度檔損壞，或同一個編號對應到不同動作，程式會先停下來，等你查清楚上次做了什麼。這種做法叫 `fail closed`。
- **Idempotency（冪等）** 表示重試同一個動作，結果和做一次一樣。這裡核准後用同一個編號（`key`）續跑，這個動作的執行紀錄仍然只有一筆。

**C4 的費用**　在本機做這一題或做完全部六題，模型 API 費用都是 **$0**。如果也試了雲端版，這一章的費用就是每次呼叫的費用總和，重跑的也算。

## 先跑不花模型費的測試

在 `examples/stage-7/06-safe-execution` 資料夾開啟終端機。還沒裝過 `uv`，先看[環境準備](../../../resources/setup-guide.md#install-python)。Windows、macOS 和 Linux 都用下面這行指令。

```powershell
uv run --python 3.11 python test.py
```

看到 `8/8 passed`，表示八項離線測試都通過了。它們會檢查程式能否暫停等你決定、讀取進度檔後繼續、核對執行紀錄（ledger），以及遇到損壞的進度檔時能否停下來。用同一個編號核准同一個動作兩次，程式也只會執行一次。

## 親手走一次 pause → approve → resume

第一步會建立進度檔，**還不會模擬發布**。

```powershell
uv run --python 3.11 python starter.py start --action "publish draft" --key demo-001
```

看到 `status` 顯示 `waiting_for_approval`，就可以關掉終端機。進度已經存在 `.cache/safe-execution-state.json`。

這一輪先試核准。如果剛才關了終端機，重開後記得回到同一個練習資料夾。

```powershell
uv run --python 3.11 python starter.py resume --decision approve
```

確認畫面上的 `status` 是 `completed`。再執行一次同樣的核准指令。接著打開執行紀錄（ledger）`.cache/safe-execution-ledger.json`。在 `executed` 裡應該只會看到一筆 `demo-001`，動作是 `publish draft`。

確認上一輪已完成，接著只刪掉這次練習的進度檔。保留執行紀錄，才能看出拒絕後有沒有多一筆。看到 `STOPPED` 時先核對兩份檔案，別刪檔重跑。

```powershell
Remove-Item .cache\safe-execution-state.json
```

macOS 或 Linux 可以用 `rm .cache/safe-execution-state.json`。接著換一個編號，這次試著拒絕。

```powershell
uv run --python 3.11 python starter.py start --action "publish draft" --key demo-002
uv run --python 3.11 python starter.py resume --decision reject
```

這次進度檔的 `status` 應該是 `cancelled`。再看執行紀錄，`demo-001` 還在，`demo-002` 沒有出現。程式記下了你的拒絕，沒有執行第二次模擬發布。

## 看懂兩份檔案

| 檔案 | 它保存什麼 | 不應該放什麼 |
|---|---|---|
| checkpoint state | task ID、動作、狀態、核准結果、schema version | API key、密碼、未遮罩的客戶資料 |
| 執行紀錄（ledger） | 已執行的動作和對應的 `idempotency_key` | 還在等核准或已拒絕的動作 |

這份紀錄只能證明本機模擬做了什麼。真正寄信時，還要向寄信服務核對結果。正式系統也要替進度檔設定存取權限、備份、保存期限和版本管理。

## 只改一件事

這次把 `publish draft` 改成 `send reviewed summary`，再試兩輪。確認上一輪已完成或取消，再照上面的方法移除練習用的進度檔。每一輪都換個編號，保留執行紀錄。

1. 用 `demo-003` 開始，這次選擇拒絕。打開 `.cache/safe-execution-ledger.json`，應該找不到 `demo-003`。
2. 換成 `demo-004`，這次選擇核准。執行紀錄裡應該只多一筆 `demo-004`。

## 成功檢查

- [ ] 等待核准時，執行紀錄裡還沒有這個動作。
- [ ] 拒絕後，狀態變成 `cancelled`，這個動作沒有執行。
- [ ] 核准並執行後，狀態變成 `completed`。
- [ ] 用相同的編號接著跑兩次，這個動作仍然只有一筆執行紀錄。
- [ ] 進度檔還在等核准，執行紀錄卻已有相同編號和動作時，程式會補記 `completed`。這時才拒絕，也無法取消已完成的動作。
- [ ] JSON 檔案損壞，或同一個編號對應到不同動作時，程式會停下來。

## 📚 必讀與學習資源

- ⭐⭐⭐⭐⭐ [OpenAI Agents SDK — Human-in-the-loop](https://openai.github.io/openai-agents-python/human_in_the_loop/)：tool approval、`RunState` 保存與 resume。
- ⭐⭐⭐⭐⭐ [LangGraph — Interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts)：pause、approve／reject、checkpoint、resume 與 interrupt 前的冪等副作用。
- ⭐⭐⭐⭐⭐ [LangGraph — Persistence](https://docs.langchain.com/oss/python/langgraph/persistence)：checkpointer、store、thread state 與 fault tolerance 的邊界。
- ⭐⭐⭐⭐⭐ [Anthropic — Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)：不要只看 Agent 說了什麼，也要檢查外部 Outcome 與完整 Trajectory。

<small>官方文件與連結查核：2026-08-31 UTC。</small>

<details markdown="1">
<summary>為什麼要先寫下執行紀錄，再把進度標成完成？</summary>

如果程式寫完執行紀錄，還來不及把進度改成 `completed` 就中斷，下一次 `resume` 會先核對編號和動作。兩者都相符，就只補上完成狀態。如果進度寫著已完成，執行紀錄卻少了這一筆，程式會顯示 `STOPPED`。這時先查清楚上次有沒有執行，別直接重試。

</details>

<details markdown="1">
<summary>展開：常見錯誤與安全邊界</summary>

- 如果先寄信或付款，事後才問你，就算你拒絕也來不及了。
- 網路逾時後，如果直接重試，沒有用同一個編號（`idempotency key`）核對，可能把同一封信寄兩次。
- 進度檔如果沒記下資料格式和程式的版本，更新後可能就讀不懂舊檔。
- 進度檔只要保存下次接手時需要的資料。完整提示詞、存取權杖（access token）和客戶資料都不該放進去。也要規劃加密方式、誰能讀取，以及何時刪除。
- `status=completed` 只表示程式已完成這一步。還要核對事情是否真的辦妥，例如到寄信服務查這封信有沒有寄出。這就是**結果評測（Outcome Eval）**。

</details>

下一步：回到 [C4 上線四步](../../../stages/07-multi-agent-production.md#-上線四步eval--observability--approvalrecovery--deploy)，再做 Deploy 練習。
