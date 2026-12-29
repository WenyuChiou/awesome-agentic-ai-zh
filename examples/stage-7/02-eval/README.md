<div align="right">
  <strong>繁體中文</strong> | <a href="./README.zh-Hans.md">简体中文</a> | <a href="./README.en.md">English</a>
</div>

# 核心練習：用 Eval 檢查 Agent

**Eval（評測）** 像一張固定考卷：每次改 Prompt、模型或程式後，都用同一批題目再考一次。

對應 [C4 — Agent 上線工程：可測、可看、可停、可恢復](../../../stages/07-multi-agent-production.md) 核心練習 1。

## 🎯 學習目標

- 說清楚 **Eval case**：一題輸入、預期結果和評分方法。
- 把 5 題 **development split（開發組）** 和 3 題 **holdout set（保留集）** 分開。
- 保存 **Baseline（基線）**，看下一版是進步、相同，還是 **Regression（退步）**。
- 先用固定規則評分；需要 **LLM-as-judge** 時，只接受完整的 `PASS`／`FAIL`。

## 先跑不花模型費的測試

第一行用 `uv` 建立這題專用的 Python 3.11 環境。還沒裝過 `uv`，先照[環境準備](../../../resources/setup-guide.md#install-python)安裝，重開終端機後執行 `uv --version`，看看有沒有出現版本號。

在 `examples/stage-7/02-eval` 資料夾開啟 PowerShell，依序執行以下指令。macOS／Linux 請用[另一組指令](#macos-linux)。

```powershell
uv venv --python 3.11 --seed .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe test.py
.\.venv\Scripts\python.exe test_anthropic.py
```

兩份測試都出現 `🎉`，表示 8 題的資料格式和 5／3 分組都符合預期。重複評測、基線比較、空白回覆處理和 Judge 格式檢查也都通過了。這一步只用模擬回覆，不需要 API 金鑰。要看模型答對幾題，再跑下面的本機版。

**C4 的費用**　在本機做這一題或做完全部六題，模型 API 費用都是 **$0**。如果也試了雲端版，這一章的費用就是每次呼叫的費用總和，重跑的也算。

<details markdown="1">
<summary>本機版｜用 Ollama 回答測驗題</summary>

先打開 Ollama。需要手動啟動時，**另開一個終端機**執行 `ollama serve`，讓那個視窗保持開著，再回到原來的視窗。

```powershell
ollama pull qwen3.5:4b
.\.venv\Scripts\python.exe starter.py
```

第一次會跑 5 題開發組、每題 1 次，而且不寫檔。要保存可比較的基線，直接複製：

```powershell
.\.venv\Scripts\python.exe starter.py --split dev --trials 3 --save-report reports/dev-baseline.json
```

改完 Prompt 或程式後，再跑：

```powershell
.\.venv\Scripts\python.exe starter.py --split dev --trials 3 --baseline reports/dev-baseline.json --save-report reports/dev-current.json
```

準備發布時才跑保留集：

```powershell
.\.venv\Scripts\python.exe starter.py --split holdout --trials 3 --save-report reports/holdout.json
```

Ollama 不收模型 API 費，但電力、硬體、下載與等待時間仍有成本。這 8 題只是教學樣本，不能代表模型在你工作上的品質。

報告會保存 case ID 與模型輸出，題目則留在版本化資料集；不要放秘密、個資或客戶資料，也不要把敏感報告提交到 Git。`--trials` 限制為 1–20，避免手滑造成無上限的模型呼叫。

</details>

<details markdown="1">
<summary>雲端版｜用 Anthropic 回答同一組題目</summary>

預設會問五題。如果想把同一組題目試兩輪，加上 `--trials 2` 就會問十次，兩輪都會計費。

這題預設用 `claude-haiku-4-5-20251001`。按[標準費率](https://platform.claude.com/docs/en/about-claude/pricing)，每百萬個輸入 token 收 1 美元，每百萬個輸出 token 收 5 美元。

如果這個帳戶只用來練習，建議先設較低的[每月支出上限](https://platform.claude.com/docs/en/api/rate-limits)。例如帳戶允許的話，可以先設 1 美元。共用帳戶請先和管理員確認預算，以免調整上限影響其他人。

<small>模型與費率查核 · 2026-12-29 UTC</small>

**PowerShell** 看到提示後再貼上金鑰，按 Enter。畫面上不會顯示金鑰。

```powershell
$env:ANTHROPIC_API_KEY = [Net.NetworkCredential]::new('', (Read-Host 'Anthropic API key' -AsSecureString)).Password
```

```powershell
.\.venv\Scripts\python.exe starter_anthropic.py
```

雲端版也支援上面的 `--split`、`--trials`、`--save-report` 與 `--baseline`。

```text
估算費用 = (input_tokens × $1 / 1M) + (output_tokens × $5 / 1M)
```

</details>

<a id="macos-linux"></a>
<details markdown="1">
<summary>macOS／Linux 指令</summary>

先跑測試，再用 Ollama 試一次。本機版不花模型費。

```bash
uv venv --python 3.11 --seed .venv
./.venv/bin/python -m pip install -r requirements.txt
./.venv/bin/python test.py
./.venv/bin/python test_anthropic.py
ollama pull qwen3.5:4b
./.venv/bin/python starter.py
```

想換成 Claude 試試看，可以接著用下面的指令。這一步會按用量計費，費率在上方的雲端版說明裡。

**Bash** 用 Mac 的話，可以先輸入 `bash` 再按 Enter，切換到 Bash。 看到提示後再貼上金鑰，按 Enter。畫面上不會顯示金鑰。

```bash
read -r -s -p 'Anthropic API key: ' ANTHROPIC_API_KEY && export ANTHROPIC_API_KEY
```

```bash
./.venv/bin/python starter_anthropic.py
```

想存報告或跑保留集，把上面的 `.\.venv\Scripts\python.exe` 換成 `./.venv/bin/python`，後面照抄就好。

</details>

## 五個重要詞

- **Golden／Reference Set（黃金／參考集）** 是一組經過人工核對的評測題。每題記下輸入、成功條件和評分方法。把這些題目留給評測，別拿來訓練模型或當作 few-shot 提示範例。
- **Development split（開發組）**：改 Prompt 或程式時反覆使用的題目；失敗可以幫你修東西。
- **Holdout Set（保留集）**：像最後一張考卷。開發時先不看、不反覆跑；準備發布時才用來檢查是否只背熟開發題。
- **Baseline（基線）**：改東西以前保存的成績單，而且要記住資料版本、split、模型與每題結果。
- **Regression（退步）**：新版本在同一份考卷上比基線差；先看失敗題與多次 trials，再決定是否阻擋發布。

表格只收城市名稱。標準答案是「台北」，助手填了「台北今天晴天」。你會給分嗎？

**Deterministic evaluator（固定規則評分器）** 每次都按同一套規則評分。只要提到「台北」就算對（`substring`），這句話會通過。表格只收城市名，就要比對整個答案（`exact`），多了天氣就不通過。要檢查格式，也可以用正規表示式。

先決定要檢查什麼，再選評分規則。**LLM-as-judge** 能評開放式答案，但可能有偏差或格式錯誤，仍要人工抽查。

| 要檢查什麼 | 先用什麼 | 為什麼 |
|---|---|---|
| 答案必須提到 `9 a.m.`（上午 9 點開館） | substring | 快、便宜、結果固定 |
| 公告沒寫票價，要回 `NOT STATED`（沒寫） | exact | 先講好怎麼答，對錯就不用猜 |
| 必須符合 JSON schema | schema validator | 直接檢查結構 |
| 語氣是否清楚 | LLM-as-judge + 人工抽查 | 沒有單一固定字串 |

使用 Judge 時，程式只接受單獨的 `PASS` 或 `FAIL`，會忽略大小寫和頭尾空白。回覆 `PASS because...` 時，評測會停止並顯示 `Eval stopped`。

## 只改一件事

打開 `eval_cases.json`，先看 C2 星光館的兩題。開館時間只要提到 `9 a.m.` 就算答對。票價那題只能答 `NOT STATED`，多加一句解釋就不算。逐題對照題目（`input`）、成功條件（`success_criteria`）和評分規則（`grader`）。`note` 用中文說明考什麼，`source` 記下題目來源。

看完後，挑一題 `dev_` 開頭的，換成你的助手真的答錯過的問題。欄位照原本的填，`id` 別和其他題重複，也別放機密。題目改了，就把 `dataset_version` 也改掉。再跑：

```powershell
.\.venv\Scripts\python.exe test.py
```

看到 `🎉` 表示格式寫對了。出現錯誤時，先看最後一行，它會說哪裡沒寫對。

想看模型答得對不對，可以照上面的本機版說明執行 `starter.py`。沒通過的題目會列出 `id`。改過題目後，建議用新檔名另存一份基線，之後只比較同一版題目。

## 成功檢查

- [ ] 每一題都有穩定且唯一的 `id`。
- [ ] 改過題目、成功條件或 grader 後，`dataset_version` 也有更新。
- [ ] 你知道開發組可以反覆跑，holdout 不可邊改邊偷看。
- [ ] baseline 與目前報告的資料版本、split 和 case IDs 完全相同。
- [ ] 你能說明這題為什麼先用固定規則，而不是 LLM Judge。
- [ ] 空答案不會被算成通過。
- [ ] 報告保留 provider、model、trials、分類結果、失敗題與 improved／same／regressed。

<details markdown="1">
<summary>從 8 題教學資料走向真正的 Eval suite</summary>

教學流程是：

1. Agent 回答問題。
2. Evaluator 只看該題規則並打分。
3. Runner 保存每題結果與整體 pass rate。
4. 失敗時回到具體 case，不只看一個總分。

正式專案還要加入真實使用者案例、邊界條件、安全案例與人工標註。門檻應由你的 baseline 與風險決定，不要照抄別人的固定百分比。

常見問題：

- cases 都太簡單：加入過去真的答錯過的問題。
- expected 寫整句：只保留必要條件，避免同義句被誤殺。
- 同一模型回答又評分：至少加入固定規則或人工抽查，降低自我偏好。
- 只保存總分：同時保存失敗 `id`、模型 ID、Prompt 版本與日期。

</details>

## 📚 必讀與學習資源

- ⭐⭐⭐⭐⭐ [promptfoo](https://github.com/promptfoo/promptfoo)：可把 cases、providers 和 assertions 放進版本控制。
- ⭐⭐⭐⭐⭐ [Anthropic Console Evals](https://console.anthropic.com/workbench/evals)：用官方介面建立與比較測試集。
- ⭐⭐⭐⭐⭐ [hello-agents](https://github.com/datawhalechina/hello-agents) 的 **12.1 節** 介紹怎麼評估助手的表現。給分前可以先想想，答案裡有正確的城市名稱就夠了嗎？
- ⭐⭐⭐⭐ [LangSmith](https://smith.langchain.com/)：適合已使用 LangChain／LangGraph 的團隊。
- ⭐⭐⭐⭐ [Weights & Biases Weave](https://wandb.ai/site/weave)：把 traces、資料與評測放在同一套工作流。
- ⭐⭐⭐⭐ [Braintrust](https://www.braintrust.dev/)：適合做多版本實驗與結果追蹤。

完整清單見 [C4 精選 Projects](../../../stages/07-multi-agent-production.md#-精選-projects)。

<small>套件與連結查核：2026-09-13 UTC。</small>
