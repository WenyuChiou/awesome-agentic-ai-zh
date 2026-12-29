<div align="right">
  <strong>繁體中文</strong> | <a href="./README.zh-Hans.md">简体中文</a> | <a href="./README.en.md">English</a>
</div>

# 練習 4：再多幾步，把倍數換成百分比

對應 [C1 — 工具使用與第一個 Agent Loop](../../../stages/03-tool-use-and-hello-agent.md) 練習 4。
> 🎓 在專案最外層開終端機，先[啟用 `.venv`](../../../resources/setup-guide.md#stage-3)，再輸入 `cd examples/stage-3/04-multi-step-reasoning`。照下面的指令裝好套件，先執行離線測試。只改一個地方，再重新執行測試。檔案不需要改名，也不需要整份重寫。想看模型怎麼回答，再啟動本機模型。[怎麼用這份教材](../../../docs/HOW_TO_USE.md)

> 📚 **先追蹤兩個人口數字。** 找到 `lookup_population` 的兩次查詢結果，再看送進 `divide` 的是哪兩個數字。哪個是分母？
>
> - [hello-agents](https://github.com/datawhalechina/hello-agents) 的 **4.3 節** 介紹先列計畫、再一步步執行的做法（Plan-and-Solve）。你也可以先列出這題的計算步驟，再一步步算。
> - [Anthropic — Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents)（什麼時候該拆步驟、什麼時候不要）
> - 更多教材看 [C1 精選 Projects](../../../stages/03-tool-use-and-hello-agent.md#-精選-projects)


## 為什麼這題重要

台北的人口是紐約的百分之幾？沿用練習 3 的 ReAct 迴圈，讓模型把任務拆成 **3–5 步**。例如，先用工具分別查兩地人口，再相除、換算成百分比。

先用小數字試算。假設兩地的人口分別是 2 人和 8 人，`divide` 算出 `2 ÷ 8 = 0.25`。要知道每 100 人相當於多少人，`to_percentage` 會把 0.25 乘以 100，得到 25，也就是 25%。

比較不同模型時，請用相同的題目、提示詞和工具。逐步記錄哪裡成功、哪裡失敗，有沒有漏掉步驟或提早停止。這就是這一題的評測（Eval）。

<a id="怎麼跑--兩條路徑"></a>
## 怎麼跑 — 兩種版本

<a id="path-a默認本機免費"></a>
### 本機版（預設、免費）

先打開 Ollama。需要手動啟動時，**另開一個終端機**執行 `ollama serve`，讓那個視窗保持開著，再回到原來的視窗。

```powershell
pip install -r requirements.txt
python test.py
ollama pull qwen2.5:3b
python starter.py
```

預算：**$0 API 費用**；不包含硬體、記憶體與電力成本。

<a id="path-banthropic雲端比較"></a>
### 雲端版（Anthropic、拿來比較）

**預算提醒**　跑一次程式，可以先預留 US$0.10。[Haiku 4.5](https://platform.claude.com/docs/en/models/haiku-4-5/overview) 的[標準費率](https://platform.claude.com/docs/en/about-claude/pricing)是每百萬個輸入 token 1 美元、每百萬個輸出 token 5 美元。

按上面的單價，一次請求的費用（美元）約為 `(輸入 token 數 × 1 + 輸出 token 數 × 5) ÷ 1,000,000`。工具說明和系統提示也算輸入。

查人口、算比例再換成百分比，可能要分好幾輪。程式每輪問模型 1 次，預設最多跑 8 輪。跑了幾輪，就把那幾輪的費用加起來。

C1 第 1–6 題如果只用本機模型，API 費用是 US$0。第 7 題練習串接 MCP 工具，不會呼叫模型。想知道整章花了多少錢，可以把各題的雲端費用加起來，重試也要算進去。換模型時，記得用新模型的單價。

<small>模型 ID 與標準費率核對 · 2026-12-29 UTC</small>

```powershell
pip install -r requirements.txt
```

依你用的終端機選一組。看到提示後再貼上金鑰，按 Enter。畫面上不會顯示金鑰。

**PowerShell**

```powershell
$env:ANTHROPIC_API_KEY = [Net.NetworkCredential]::new('', (Read-Host 'Anthropic API key' -AsSecureString)).Password
```

<details markdown="1">
<summary>macOS／Linux 怎麼用 Bash 設定金鑰？</summary>

用 Mac 的話，可以先輸入 `bash` 再按 Enter，切換到 Bash。

```bash
read -r -s -p 'Anthropic API key: ' ANTHROPIC_API_KEY && export ANTHROPIC_API_KEY
```

</details>

在同一個終端機視窗執行練習。

```powershell
python starter_anthropic.py
```

預期看到（本機版，剛好 4 步做完時）：

```
❓ 問題：Find Taipei population divided by New York population, then express it as a percentage.（using Ollama qwen2.5:3b）
------------------------------------------------------------
[step 0] tool: lookup_population({'city': 'Taipei'}) → 2602000
[step 1] tool: lookup_population({'city': 'New York'}) → 8336000
[step 2] tool: divide({'a': 2602000, 'b': 8336000}) → 0.3121...
[step 3] tool: to_percentage({'ratio': 0.3121}) → 31.21
------------------------------------------------------------
✅ 最終答案：Taipei is about 31.21% of New York's population.
   共 5 輪
✅ 練習 4 通過 — 你已用本機 qwen2.5:3b 跑通多步 ReAct loop、$0/run
```

<a id="不花錢驗證程式邏輯mock-based"></a>
## 不花錢驗證程式邏輯

```powershell
python test.py # 測本機版 starter.py
python test_anthropic.py # 測雲端版 starter_anthropic.py
```

兩支測試都用 `unittest.mock`，不會呼叫真的 API，費用是 $0。本機版的回應是 OpenAI 相容格式，雲端版是 Anthropic 的 content blocks。

## 觀念提醒

這一題難的不是算術，是把一件大事拆成幾個小步：

- **每個工具只做一件事。** `divide(a, b)` 負責除法。當 `b=0`，它會回報 `division_by_zero` 錯誤。
- **模型負責安排。** 下一步要用哪個工具、什麼時候可以停，由它決定。
- **`max_iter=8` 一定要有。** 模型一直要用工具、卻不給答案時，做到第 8 輪就停。
- **`messages` 每一輪都會變長。** 模型的回答和工具的結果都要接回去，下一輪才看得到前面做了什麼。

<a id="兩個-path-觀察重點"></a>
## 兩種版本的觀察重點

先用這張表核對本機版。想比較雲端版，再用同一張表記錄結果。

| 看什麼 | 怎麼判斷 |
|---|---|
| 有沒有走完 4 步 | 本機版看 `tool:` 那幾行，雲端版看 `trace` 裡的工具名稱。少了哪一步？ |
| 順序對不對 | 先查兩地人口，再相除，最後換成百分比 |
| 有沒有自己停下來 | 有印出最終答案，不是做到第 8 輪才停 |
| 花多少錢 | 本機版是 $0 API 費用；雲端版每次先保留 $0.10 |

能指出兩個人口數字怎麼變成百分比，就完成了這題。想比較不同模型，可以用同一組題目，看看從哪一步開始出現差異，再比較費用。

<a id="想看更聰明的答案"></a>
## 選做：用另一個模型試試看

預設用固定的型號 `claude-haiku-4-5-20251001`。想比較 Sonnet 時：

```powershell
$env:MODEL = "claude-sonnet-5"; python starter_anthropic.py
```

如果電腦空間足夠，也可以先用 `ollama pull` 下載下列其中一個模型，再執行對應的那一行。

```powershell
$env:MODEL = "qwen2.5:7b"; python starter.py
$env:MODEL = "mistral-nemo:12b"; python starter.py
```

`MODEL` 會一直留在這個終端機。想換回預設，執行 `Remove-Item Env:MODEL`。macOS／Linux 用 `export MODEL="qwen2.5:7b"` 設定，用 `unset MODEL` 換回預設。

## 延伸

- **多加幾個工具**：在 `TOOLS_SPEC`、`TOOL_IMPL` 和 `TOOL_ARGUMENTS` 各補一筆
- **工具失敗時怎麼辦**：看 [`../05-error-handling/`](../05-error-handling/)
- **工具規格怎麼寫**：看 [`../06-schema-design/`](../06-schema-design/)，比較寫得清楚和不清楚的兩份
