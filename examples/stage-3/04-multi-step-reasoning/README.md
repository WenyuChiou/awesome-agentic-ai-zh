<div align="right">
  <strong>繁體中文</strong> | <a href="./README.zh-Hans.md">简体中文</a> | <a href="./README.en.md">English</a>
</div>

# 練習 4：再多幾步，把倍數換成百分比

對應 [C1 — 工具使用與第一個 Agent Loop](../../../stages/03-tool-use-and-hello-agent.md) 練習 4。
> 🎓 **學習模式**：先執行提供的 `starter.py`（`python starter.py`），再只改一個小地方，然後重新執行既有測試 `python test.py`。如果測試失敗，就撤銷或修正這一個改動，再試一次。不需要改名檔案，也不需要整份解答重寫。完整方法看 [`docs/HOW_TO_USE.md`](../../../docs/HOW_TO_USE.md)。

> 📚 **先追蹤兩個人口數字。** 找到 `lookup_population` 的兩次查詢結果，再看送進 `divide` 的是哪兩個數字。哪個是分母？
>
> - [`datawhalechina/hello-agents`](https://github.com/datawhalechina/hello-agents)　分章節的中文教材。**本練習對應 hello-agents 的 planning / multi-step workflow 章節**
> - [Anthropic — Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents)（什麼時候該拆步驟、什麼時候不要）
> - 完整 references 見 [C1 精選 Projects](../../../stages/03-tool-use-and-hello-agent.md#-精選-projects)


## 為什麼這題重要

台北的人口是紐約的百分之幾？沿用練習 3 的 ReAct 迴圈，讓模型把任務拆成 **3–5 步**。例如，先用工具分別查兩地人口，再相除、換算成百分比。

比較不同模型時，請用相同的題目、提示詞和工具。逐步記錄哪裡成功、哪裡失敗，有沒有漏掉步驟或提早停止。這就是這一題的評測（Eval）。

<a id="怎麼跑--兩條路徑"></a>
## 怎麼跑 — 兩種版本

<a id="path-a默認本機免費"></a>
### 本機版（預設、免費）

先打開 Ollama。需要手動啟動時，**另開一個終端機**執行 `ollama serve`，讓那個視窗保持開著，再回到原來的視窗。

```powershell
pip install -r requirements.txt
ollama pull qwen2.5:3b
python starter.py
```

預算：**$0 API 費用**；不包含硬體、記憶體與電力成本。

<a id="path-banthropic雲端比較"></a>
### 雲端版（Anthropic、拿來比較）

```powershell
pip install -r requirements.txt
$env:ANTHROPIC_API_KEY = "your-key"
python starter_anthropic.py
```

預算：每次先保留 **$0.10**。實際費用依 `輸入 tokens × $1 / 1,000,000 + 輸出 tokens × $5 / 1,000,000` 計算，Tool Use 還會加入 prompt tokens；價格查核日：`2026-08-27`。

預期看到（本機版，理想 4 步走完）：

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

## 不花錢驗證程式邏輯（mock-based）

```powershell
python test.py # 測本機版 starter.py
python test_anthropic.py # 測雲端版 starter_anthropic.py
```

兩支測試都用 `unittest.mock`，不會呼叫真的 API，費用是 $0。本機版的回應是 OpenAI 相容格式，雲端版是 Anthropic 的 content blocks。

## 觀念提醒

多步任務的核心不是「模型很會算」、而是把複雜任務拆成可靠的小步：

- **每個工具只做一件事。** `divide(a, b)` 負責除法。當 `b=0`，它會回報 `division_by_zero` 錯誤。
- **LLM 負責規劃**：決定下一步要呼叫哪個工具、何時停
- **`max_iter=8` 是必要安全網**：避免模型一直要求工具而沒收尾
- **每輪 messages 一直長**：assistant response + tool_result 都接回去、LLM 才看得到歷史

<a id="兩個-path-觀察重點"></a>
## 兩種版本的觀察重點

| 觀察項 | Anthropic Claude haiku | Ollama qwen2.5:3b |
|---|---|---|
| 走完 4 步 | 用固定 eval 測量 | 用固定 eval 測量 |
| 中間步驟順序 | 用固定 eval 測量 | 用固定 eval 測量 |
| 收尾判斷 | 用固定 eval 測量 | 用固定 eval 測量 |
| 預算預留 | $0.10 | $0 API 費用 |

這恰好是 C1 練習 4 的教學重點——**同樣 ReAct loop、不同 model、在哪一步開始崩**。Production 選 model 時，用固定 eval 測量行為與成本。

## 想看更聰明的答案？

預設用固定 ID `claude-haiku-4-5-20251001`。想比較 sonnet 時：

```powershell
$env:MODEL = "claude-sonnet-5"; python starter_anthropic.py
```

或在本機版換更大 model：

```powershell
$env:MODEL = "qwen2.5:7b"; python starter.py
$env:MODEL = "mistral-nemo:12b"; python starter.py
```

`MODEL` 會一直留在這個終端機。想換回預設，執行 `Remove-Item Env:MODEL`（macOS／Linux 用 `unset MODEL`）。

## 延伸

- **加更多 tool**：在 `TOOLS_SPEC`、`TOOL_IMPL` 和 `TOOL_ARGUMENTS` 各補一筆
- **加 retry / error handling**：看 [`../05-error-handling/`](../05-error-handling/) 怎麼處理 tool 失敗
- **schema 設計**：看 [`../06-schema-design/`](../06-schema-design/) 比較 bad / good schema
