<div align="right">
  <strong>繁體中文</strong> | <a href="./README.zh-Hans.md">简体中文</a> | <a href="./README.en.md">English</a>
</div>

# `examples/` — 可以直接執行的小練習

> [← 回主路線](../README.md)

<!-- freshness: canonical=examples/README.md; verified_on=2026-12-16; scope=example-inventory,local-model-tags,download-sizes,sdk-entry-points; max_age_days=90 -->

在章節裡讀過一個觀念，來這裡動手試一次。先挑一題，從它的 README 開始。只裝這題需要的工具就好。

**走路線 C？** 四站的程式都在 [`trip/`](trip/C1/README.md)，從 C1 開始。

**走路線 B？** 先看[約飯練習包](dinner/README.md)，每一站做好的網頁都能直接打開。想再做一個，還有[開源記帳本](ledger/README.md)。

> **雲端範例相容性**：範例保留 Haiku 4.5 相容性基準。使用雲端前先看該題預算；換新模型不能只改型號。離線測試不代表真實模型品質。

<a id="newer-model"></a>
<details markdown="1">
<summary>改用 Haiku 5.5 前要檢查什麼</summary>

**想換成 Haiku 5.5？** 範例先用 **Haiku 4.5**，它是相容性基準，不代表最新或最低價的型號。新型號的固定 ID 是 `claude-haiku-5-5`。不能只換 ID，先看 [Haiku 5.5 遷移指南](https://platform.claude.com/docs/en/models/haiku-5-5/migration-guide)，再改這幾處。

- 它預設會先思考（adaptive thinking，自適應思考）。只取 `type == "text"` 的內容當回答。
- 拿掉 `temperature`、`top_p`、`top_k`。
- 重新計算詞元（tokens）、輸出上限和預算。
- 有工具的迴圈，要原樣保留 thinking 區塊，歷史只往後加。

離線測試通過，不代表真的模型也答得好。

</details>

## 🧩 先分清五個詞

<div align="center" markdown="1">

| 核心詞 | 白話解釋 | 正確意思 |
|:---|:---|:---|
| **Example（範例）** | 一盒配好的積木 | 一個資料夾，裡面有說明、程式和測試 |
| **Starter（起始程式）** | 盒子裡先拼好的那一座 | 可以直接跑的一小段程式，通常是 `starter.py`。先跑一次，再改一個地方 |
| **本機版／雲端版** | 同一題的兩種跑法 | 本機版用你電腦上的模型，雲端版用雲端模型 |
| **Mock（模擬答案）** | 先用玩具電話練習 | 不連真實模型，先檢查程式邏輯 |
| **Live call（真實呼叫）** | 真的把電話打出去 | 連本機或雲端模型，結果、時間與費用都可能改變 |

</div>

## 🎯 你會學會什麼

- 先用 **Mock** 找程式錯誤，再做 **Live call** 看模型行為。
- 知道 Ollama、Anthropic API 與測試各自負責什麼。
- 從 Stage 索引找到正確資料夾，不用猜檔名。
- 看懂測試結果、diff 與限制，不把「有輸出」誤認成「已經正確」。

<a id="-必讀閱讀"></a>
## 📚 必修閱讀

1. [安裝與環境設定](../resources/setup-guide.md)：先讓 Python、Git 和你選的模型能用。
2. [Stage 1：認識語言模型](../stages/01-llm-basics.md)：選模型、看費用與理解 Context。
3. [CLI 助手指南](../resources/cli-agents-guide.md)：分清 Coding Agent、Router 與 Local Runtime。

<a id="first-run"></a>
## 🛠 第一次執行：先跑不花模型費的測試

從專案最外層開啟終端機。以下範例有完整的 `test.py`，先跑這三行。照設定指南用 `uv` 裝 Python 的話，要先[建立並啟用虛擬環境](../resources/setup-guide.md#stage-3)。

```powershell
cd examples/stage-3/01-function-calling
python -m pip install -r requirements.txt
python test.py
```

測試通過，代表程式能處理這些固定案例。模型會怎麼回答，還要實際試一次。

多數題目有兩種跑法。**本機版**用你電腦上的 Ollama，**雲端版**用雲端 API。建議先跑本機版，想比較雲端模型的回答，再跑雲端版。

<div align="center" markdown="1">

| 怎麼跑 | 誰真的產生答案 | 先做什麼 | 適合什麼時候 |
|:---|:---|:---|:---|
| **離線測試（Mock）** | 固定的假答案 | `python test.py` | 第一個步驟；先找程式錯誤 |
| **本機版：Ollama** | 你電腦上的模型 | 安裝 Ollama、pull 該題指定模型 | 練習真實模型行為，不產生供應商模型 API 帳單 |
| **雲端版：Anthropic** | Anthropic 雲端模型 | 設定 `ANTHROPIC_API_KEY` | 想用同一題比較雲端品質時 |

</div>

<details markdown="1">
<summary>本機版怎麼用 Ollama 跑？</summary>

<a id="path-aollama"></a><a id="本機版ollama"></a>**本機版：Ollama**

先開啟 Ollama。若用指令啟動服務，在另一個終端機執行 `ollama serve` 並保持開啟。回到剛才跑測試的終端機，執行下面兩行。

```powershell
ollama pull qwen2.5:3b
python starter.py
```

本機執行不會產生供應商模型 API 帳單，但仍會使用下載空間、記憶體、電力與時間。檔案、log 和工具權限仍要保護。

</details>

<a id="cloud-key"></a>

<a id="path-banthropic-api"></a><a id="雲端版anthropic-api"></a>

**雲端版｜怎麼設定 Anthropic API 金鑰？**

程式會用你的 **API 金鑰** 呼叫 Claude，費用會算在你的帳戶上。還沒有金鑰的話，可以參考 [Claude 官方入門指南](https://platform.claude.com/docs/en/get-started)，在 Claude Console 建立一把。

第一次試用前，可以看看還剩多少額度，估算一次要花多少錢。金鑰只在終端機提示時輸入，別貼進程式或提交到 Git。

依你用的終端機選一組。看到提示後再貼上金鑰，按 Enter。畫面上不會顯示金鑰。

**PowerShell**

```powershell
$env:ANTHROPIC_API_KEY = [Net.NetworkCredential]::new('', (Read-Host 'Anthropic API key' -AsSecureString)).Password
```

**Bash** 用 Mac 的話，可以先輸入 `bash` 再按 Enter，切換到 Bash。

```bash
read -r -s -p 'Anthropic API key: ' ANTHROPIC_API_KEY && export ANTHROPIC_API_KEY
```

設定好就可以回到原來的練習，在同一個視窗執行程式。

金鑰會放在這個終端機的環境變數裡。從這裡啟動的程式可以讀到它。練習結束後，建議關閉這個視窗。

**選做**　如果你還在前面測試工具的資料夾（`01-function-calling`），可以執行下面這行，看看 Claude 怎麼回答。這一步會使用帳戶額度。

```powershell
python starter_anthropic.py
```

## 🧭 依 Stage 找範例

先在表格左欄找你正在讀的章節，再看右欄的資料夾。C1–C4 的主要練習放在 `trip/`。`stage-3/`、`stage-4/`、`stage-6/`、`stage-7/` 是選做練習，沿用早期編號。**做 `stage-4/` 時，每一題都要另建一個 Python 3.11 環境。** 有些短練習直接放在章節裡。

<div align="center" markdown="1">

| Stage | 這一關在學什麼 | 可執行資料夾 |
|:---|:---|:---|
| [Stage 1](../stages/01-llm-basics.md) | 認識語言模型、處理錯誤 | `stage-1/`：2 個 |
| [Stage 2](../stages/02-prompt-engineering.md) | 提示詞設計與小型評測迴圈 | `stage-2/`：1 個 |
| [C1](../stages/03-tool-use-and-hello-agent.md) | **工具與迴圈** | [`trip/C1`](trip/C1/README.md)。選做：`stage-3/`，6 個 |
| [C3](../stages/04-agent-frameworks.md) | **排流程** | [`trip/C3`](trip/C3/README.md)。選做：`stage-4/`，5 個，各用自己的 Python 3.11 環境 |
| [B3](../stages/05-claude-code-ecosystem.md) | 接工具、Claude Code 零件與 Skill | `stage-5/`：1 個；其餘是章內練習 |
| [C2](../stages/06-memory-rag.md) | **查資料、記偏好** | [`trip/C2`](trip/C2/README.md)。選做：`stage-6/`，5 個 |
| [C4](../stages/07-multi-agent-production.md) | **上線** | [`trip/C4`](trip/C4/README.md)。選做：`stage-7/`，6 個，可以照 Eval → Observability → Safe Execution → Deploy 的順序做 |
| [B1–B5](../tracks/cli/A1-cli-intro.md) | 用 Coding Agent 做約飯網頁 | [約飯練習包](dinner/README.md)。選做：[離線記帳本](ledger/README.md)、[買菜清單](shopping-list/shopping-list.zip) |
| [選修：操作網頁](../stages/08-agent-interfaces.md) | 請助手買一盒蛋，停在付款前 | [練習步驟](../stages/08-agent-interfaces.md#s8-read)，網頁在 `practice-shop/`，不用安裝 |

</div>

## 🧠 本機模型怎麼選

先用題目指定的 tag。下表是 Ollama 官方標籤頁在 **2026-12-16 UTC** 顯示的下載大小，執行時需要的記憶體會因設定而異。

<div align="center" markdown="1">

| 範圍 | 預設 tag | 官方顯示下載大小 | 為什麼 |
|:---|:---|---:|:---|
| Stage 1–2 | [`gemma4:e4b`](https://ollama.com/library/gemma4:e4b) | 9.5 GB | 純對話與 Prompt 練習 |
| C1–C4 | [`qwen2.5:3b`](https://ollama.com/library/qwen2.5:3b) | 1.9 GB | 出遊小助手和工具呼叫練習 |
| C2–C4 | [`qwen3-embedding:0.6b`](https://ollama.com/library/qwen3-embedding:0.6b) | 639 MB | 找出意思相近的公告（2026-12-30 查核） |
| C4 選做 | [`qwen3.5:4b`](https://ollama.com/library/qwen3.5:4b) | 4.0 GB | `stage-7/` 的評測、觀測與部署；`06-safe-execution` 不需要模型 |

</div>

**C2 的選做練習**，前三題練習文字向量、檢索與切分，第 4 題才用語言模型生成答案。第 1 題的雲端版用 OpenAI 向量 API，請先看該題的金鑰和費用說明。

完整的現行模型、價格、Context 與替代方案只在 [Stage 1](../stages/01-llm-basics.md) 維護，避免兩頁講成不同版本。

## ✅ 資料夾不是都長一樣

先開該題的 `README`。檔名會跟著要學的事情改，不要因為沒看到 `starter.py` 就以為檔案壞了。

<div align="center" markdown="1">

| 形狀 | 實際資料夾 | 你會看到什麼 |
|:---|:---|:---|
| 本機版＋雲端版 | 多數 Python 練習 | `starter.py`、`starter_anthropic.py`、兩個離線測試、三語 README、`requirements.txt` |
| Provider 切換 | `stage-1/04-cross-provider/` | 三家各用自己的 SDK，一個檔案比完，所以只有 `starter.py` 與 `test.py` |
| Schema 好壞比較 | `stage-3/06-schema-design/` | `starter_bad*` 與 `starter_good*`，不是一般 starter 檔名 |
| Framework／部署加碼 | `stage-4/01-same-agent-two-frameworks/`<br>`stage-4/04-codeact-vs-json-tool/`<br>`stage-7/05-deploy/` | 在本機版和雲端版之外，再加 CrewAI、Docker smoke test 或 `Dockerfile` |
| Safe Execution | `stage-7/06-safe-execution/` | 只有 `starter.py`、`test.py` 與三語 README；用本機 JSON 假動作教 approval、checkpoint、resume 與 idempotency，不呼叫模型 |
| Skill 套件 | `stage-5/tool-calling-tutor/` | `SKILL.md`、references、translations 與三語 README；它不是 Python starter 專案 |

</div>

**想補充範例嗎？** 建議起始程式只放練習需要的部分。Python 的固定邏輯要能離線測試，Skill 套件則要通過專案的檔案結構檢查。需要金鑰時，可以沿用上面的輸入方式，讓讀者等提示出現再貼上。測試真實模型時，可以用固定題目比較結果。有些步驟會在指定時機自動執行（Hook）。請保留必要的 Hook 和核准步驟。

<details markdown="1">
<summary>展開 Windows 編碼、貢獻規則與排錯</summary>

- Windows 的 `starter.py`／`test.py` 需把 stdout 設為 UTF-8，避免 cp950 無法輸出中文或 emoji。
- 一個 starter 原則上不超過 80 LOC；更深的完整教學改連官方文件或 canonical tutorial。
- 跑不過時先記錄資料夾、Python 版本、完整錯誤、執行命令，還有你跑的是本機版還是雲端版，再開 issue。
- 不要把真實 API key、`.env`、私人資料、模型回覆 log 一起上傳。

</details>

## 🎯 精選 Projects 與學習資源

星星是本學習地圖的閱讀優先度，不是 GitHub stars，也不是工具總排名。

<div class="reader-reference-table" role="region" tabindex="0" aria-label="精選學習資源">
<table align="center">
<thead><tr><th scope="col">分類</th><th scope="col">資源</th><th scope="col">先學什麼</th><th scope="col">評分</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">模型執行</th><td><a href="https://github.com/ollama/ollama">ollama</a></td><td>先在本機跑一個模型，再讓 starter 呼叫它</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/vllm-project/vllm">vllm</a></td><td>需要伺服器級吞吐量時再學</td><td align="center" valign="middle">⭐⭐⭐</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Python SDK</th><td><a href="https://github.com/openai/openai-python">openai-python</a></td><td>理解 OpenAI-compatible client 與 response shape</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/anthropics/anthropic-sdk-python">anthropic-sdk-python</a></td><td>比較 Anthropic messages 與 tool schema</td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">驗證與資料</th><td><a href="https://github.com/pytest-dev/pytest">pytest</a></td><td>從小型 assert 走到可重複的測試</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
<tr><td><a href="https://github.com/pydantic/pydantic">pydantic</a></td><td>驗證工具輸入、結構化輸出與錯誤</td><td align="center" valign="middle">⭐⭐⭐⭐</td></tr>
</tbody>
</table>
</div>

## ✅ 完成檢查

- [ ] 我能從 Stage 索引找到一個真的存在的資料夾。
- [ ] 我先跑 Mock，再決定要不要做 Live call。
- [ ] 我知道 Ollama 在我的電腦上跑模型，雲端 API 在服務商那邊跑。
- [ ] 我沒有把 key 或私人資料寫進 repo。
- [ ] 我用測試與 diff 判斷結果，不只看「程式有輸出」。

<small>範例目錄、模型 tag 與官方入口查核：2026-12-16 UTC。</small>
