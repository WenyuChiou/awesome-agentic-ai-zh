<div align="right">
  <strong>繁體中文</strong> | <a href="./README.zh-Hans.md">简体中文</a> | <a href="./README.en.md">English</a>
</div>

# Stage 2 練習：改一件事，再看分數

請模型替**同一組六則訊息**分類。提示詞只改一個地方，加上三個例子，看看哪些答案跟著變了。

```text
同一組六題 → 跑原版 → 加三個例子 → 再跑一次 → 比分數
```

## 第一步：先跑不用模型的版本

在專案的 `examples/stage-2/01-prompt-eval-loop` 資料夾執行：

```powershell
python starter.py
```

用 `uv` 裝 Python 的話，把 `python` 換成 `uv run --python 3.12 python`。第二步也一樣。

程式內建兩組固定答案，原版答對 `3/6`，加例子後答對 `6/6`。看看第二則訊息「發票上的金額不對」，它的分類怎麼從 `other` 變成了 `billing`？

**換成真實模型，分數可能持平或下降。** 假如兩次都答對四題，錯的是同兩題嗎？挑一題，對照兩次的回答和正確標籤。

## 第二步：確認程式沒有算錯

```powershell
python test.py
python test_anthropic.py
```

兩個測試都不需要 API key，也不會連上模型。看到 `4/4 passed` 和 `2/2 passed` 就完成了。

> 🎓 **學習模式**：先執行提供的 `starter.py`（`python starter.py`），再只改一個小地方，然後重新執行既有測試：`python test.py` 和 `python test_anthropic.py`。如果測試失敗，就撤銷或修正這一個改動，再試一次。不需要改名檔案，也不需要整份解答重寫。完整方法看[怎麼用這份教材](../../../docs/HOW_TO_USE.md)。

<details markdown="1">
<summary>選做｜在電腦上用 Ollama 比較兩種問法</summary>

先打開 Ollama。需要手動啟動時，**另開一個終端機**執行 `ollama serve`，讓那個視窗保持開著，再回到原來的視窗。

```powershell
pip install -r requirements.txt
ollama pull gemma4:e4b
python starter.py --live
```

用 `uv` 裝 Python 的話，跳過 `pip` 那行，把 `python` 都換成 `uv run --python 3.12 --with-requirements requirements.txt python`。

程式會呼叫本機模型 12 次：六題跑原版，再用同六題跑改良版。API 費用是 `$0`，但會使用你的電腦時間與電力。小模型的分數每次可能不同，這正是要用固定題目重測的原因。

</details>

<details markdown="1">
<summary>選做｜用 Anthropic 的雲端模型比較兩種問法</summary>

直接執行 `starter_anthropic.py` 會用內建的範例答案，不會收費。加上 `--live` 才會把六題各問兩次，共發出 12 次請求，預設使用 `claude-haiku-4-5`。[Haiku 4.5](https://platform.claude.com/docs/en/models/haiku-4-5/overview) 的[標準費率](https://platform.claude.com/docs/en/about-claude/pricing)是每百萬個輸入 token 1 美元、每百萬個輸出 token 5 美元。

假設每次輸入 500 個 token、輸出 10 個，單次約 `(500 × 1 + 10 × 5) ÷ 1,000,000 = US$0.00055`，12 次約 US$0.0066。兩種問法長度不同，實際用掉的 token 數也會跟著變。第一次可以先抓 US$0.05 的預算。換模型時，記得重查單價。

<small>模型 ID 與標準費率核對 · 2026-12-29 UTC</small>

```powershell
pip install -r requirements.txt
```

依你用的終端機選一組。看到提示後再貼上金鑰，按 Enter。畫面上不會顯示金鑰。

**PowerShell**

```powershell
$env:ANTHROPIC_API_KEY = [Net.NetworkCredential]::new('', (Read-Host 'Anthropic API key' -AsSecureString)).Password
```

**Bash** 用 Mac 的話，可以先輸入 `bash` 再按 Enter，切換到 Bash。

```bash
read -r -s -p 'Anthropic API key: ' ANTHROPIC_API_KEY && export ANTHROPIC_API_KEY
```

在同一個終端機視窗執行練習。

```powershell
python starter_anthropic.py --live
```

用 `uv` 裝 Python 的話，跳過 `pip` 那行，把 `python` 都換成 `uv run --python 3.12 --with-requirements requirements.txt python`。

</details>

<details markdown="1">
<summary>程式怎麼計分？遇到問題可以看哪裡？</summary>

| 部分 | 白話說明 |
|---|---|
| `CASES` | 六則固定訊息，每則都有正確標籤 |
| `build_prompt()` | 原版與改良版只差三個例子 |
| `evaluate()` | 每答對一題得 1 分 |
| `--live` | 把內建答案換成真正的模型回答 |

常見卡點：

- 回答是 `billing，因為……`：本練習會判錯，因為輸出規則要求只回一個標籤。
- Ollama 連不上：先確認 `ollama serve` 還在執行。
- Anthropic 報認證錯誤：確認 key 放在環境變數，不要寫進程式或 commit。
- 想再試一次，先記下這次的分數和答錯的題目，再改一個地方。

> 📚 **想多練一點？** 可以先跟著 [Anthropic Prompt Engineering Overview](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) 訂好成功標準，再調整提示詞。想知道怎麼評分，可以看 [OpenAI Evals 指南](https://developers.openai.com/api/docs/guides/evals)。想一次跑完一批題目，可以試試 [promptfoo](https://github.com/promptfoo/promptfoo)。更多資源見 [Stage 2 精選 Projects](../../../stages/02-prompt-engineering.md#-精選-projects)。

</details>
