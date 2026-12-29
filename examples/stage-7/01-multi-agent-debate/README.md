<div align="right">
  <strong>繁體中文</strong> | <a href="./README.zh-Hans.md">简体中文</a> | <a href="./README.en.md">English</a>
</div>

# 進階選修：兩個 Agent 辯論，第三個裁決

你會做出三個角色：PRO 說「贊成」、CON 說「反對」，Judge 看完兩邊再選一邊。

這是 [C4 — Agent 上線工程：可測、可看、可停、可恢復](../../../stages/07-multi-agent-production.md)的選修 A。想先試辯論，可以從下面的離線測試開始。要比較分工有沒有幫助，先用單一 Agent 走完 C4 的評測、觀測、核准與復原、部署四步。

## 🎯 學習目標

- 說清楚 **Multi-Agent**：多個 Agent 分工完成同一件事。
- 讓 PRO 與 CON 各自作答，避免一開始就互相帶答案。
- 用嚴格格式讀 Judge 結果；格式錯了就停止，不偷偷猜。

## 先跑不花模型費的測試

第一行用 `uv` 建立這題專用的 Python 3.11 環境。還沒裝過 `uv`，先照[環境準備](../../../resources/setup-guide.md#install-python)安裝，重開終端機後執行 `uv --version`，看看有沒有出現版本號。

在 `examples/stage-7/01-multi-agent-debate` 資料夾開啟 PowerShell。接著依序執行以下指令。macOS／Linux 請用[另一組指令](#macos-linux)。

```powershell
uv venv --python 3.11 --seed .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe test.py
.\.venv\Scripts\python.exe test_anthropic.py
```

兩份測試都出現 `🎉`，表示程式能依序呼叫三個角色、拒絕空白回覆並檢查 Judge 的格式。測試用的是模擬回覆。評審的理由是否站得住腳，要讀過兩邊的論點才能判斷。

**C4 的費用**　在本機做這一題或做完全部六題，模型 API 費用都是 **$0**。如果也試了雲端版，這一章的費用就是每次呼叫的費用總和，重跑的也算。

<details markdown="1">
<summary>本機版｜用 Ollama 看正反兩方怎麼回答</summary>

1. 安裝 [Ollama](https://ollama.com/) 並打開。需要手動啟動時，**另開一個終端機**執行 `ollama serve`，讓那個視窗保持開著。
2. 回到原來的視窗，下載模型並執行：

   ```powershell
   ollama pull qwen3.5:4b
   .\.venv\Scripts\python.exe starter.py
   ```

Ollama 不收模型 API 費，但下載時間、電力與電腦硬體仍有成本。模型較慢時，請等它完成，不要用固定秒數判斷失敗。

</details>

<details markdown="1">
<summary>雲端版｜改用 Anthropic 辯論，估算費用</summary>

一場辯論會問模型三次。先聽正方，再聽反方，最後請它選出較有說服力的一方。三次都會計費。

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

```text
估算費用 = (input_tokens × $1 / 1M) + (output_tokens × $5 / 1M)
```

金鑰存在這個終端機的環境變數裡，從這裡啟動的程式也能讀取。練習結束後，建議關閉這個視窗。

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

</details>

## 三個重要詞

- **PRO / CON**：同一題的贊成方與反對方。
- **Judge**：讀完兩邊答案，再選出較符合題目與證據的一邊。
- **Output contract** 是約定好的回答格式。這題要先寫贏家，再附上理由，例如 `WINNER=PRO. 理由` 或 `WINNER=CON. 理由`。

PRO 與 CON 都只看原題。Judge 才會看到原題和兩份論點：

```text
題目 ─┬─> PRO ─┐
      └─> CON ─┴─> Judge ─> WINNER + 理由
```

這只能提供第二個視角，不保證答案正確。醫療、法律或高風險決策仍要交給合格的人檢查。

## 只改一件事

如果先讓評審看到反方，它還會選同一邊嗎？想試試看，可以先開啟 Ollama，在練習資料夾用下面的指令。依你用的系統選一行就好。

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe starter.py --compare-order
```

**macOS / Linux**

```bash
./.venv/bin/python starter.py --compare-order
```

程式先請正反兩方各寫一次，再讓同一個模型評兩次。第一次先看正方（`PRO → CON`），第二次先看反方（`CON → PRO`）。兩次的題目、論點和評審指示都相同。

評審兩次都選同一方嗎？理由有沒有變？即使順序不變，模型也可能給出不同答案。只比一次，還看不出是不是順序造成的。

## 成功檢查

- [ ] PRO 與 CON 都不是空白。
- [ ] Judge 只輸出一個 Winner，並附上理由。
- [ ] 亂回 `Maybe WINNER=PRO` 時，測試會拒絕它。
- [ ] 你知道多 Agent 是分工方法，不是正確答案保證。

<details markdown="1">
<summary>程式怎麼走、常見問題與延伸</summary>

1. `llm_call()` 先拒絕空字串。
2. `debate()` 分別取得 PRO、CON、Judge 三份文字。
3. `parse_winner()` 用 `fullmatch()` 檢查整份 Judge 回覆，不做子字串猜測。

常見問題：

- 兩邊說得太像：把角色、要保護的目標與限制寫得更明確。
- Judge 格式錯誤：保留錯誤並重試一次，不要默默選一邊。
- 想用同一組論點比較兩種順序，可以加上 `--compare-order`。每次重新執行程式，正反兩方都會重新寫論點，所以要看同一次執行裡的兩個結果。

延伸方向：把兩邊改成「工程師／使用者」、加入人工核准，或把多個題目交給 [promptfoo](https://github.com/promptfoo/promptfoo) 批次評測。

</details>

## 📚 必讀與學習資源

- ⭐⭐⭐⭐⭐ [hello-agents](https://github.com/datawhalechina/hello-agents) 的 **6.4 節** 用兩個助手合寫一本書。和這題的辯論比一比，合作寫作時兩邊各要知道什麼？
- ⭐⭐⭐⭐⭐ [Anthropic：Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)：先判斷單 Agent 是否已足夠，再增加協作。
- ⭐⭐⭐⭐ [Microsoft AutoGen](https://github.com/microsoft/autogen)：已封存，適合查舊有多 Agent 設計。

完整清單見 [C4 精選 Projects](../../../stages/07-multi-agent-production.md#-精選-projects)。

<small>套件與連結查核：2026-08-28 UTC。AutoGen：2026-11-21 UTC。</small>
