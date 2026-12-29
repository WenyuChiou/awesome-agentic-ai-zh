<div align="right">
  <strong>繁體中文</strong> | <a href="./README.zh-Hans.md">简体中文</a> | <a href="./README.en.md">English</a>
</div>

# 路線 C｜同事敢用你做的比價工具嗎？

<a id="路線-b同事敢用你做的比價工具嗎"></a>

在 GitHub 打開這份教材的專案首頁，選你正在讀的分支，再按 **Code → Download ZIP**。解壓縮後找到 `examples/capstone/quotation-review`。保留並排的 `materials` 和 `builder` 兩個資料夾。路線 A、B 的練習包只有資料。

三個語言版本共用同一支程式。它讀的是 `materials/zh-TW` 裡的繁中練習信和丙家商品頁。想看簡中或英文譯文，可以到 `materials/zh-Hans` 或 `materials/en` 找同一個信件編號。甲家 Q17 的原始條件已經有人先填好了。讀不到丙家商品頁時，預覽會顯示 `unavailable`。

在 `builder` 資料夾開終端機，用 Python 3.11 以上跑第一批。預覽和評分只用 Python 內建的標準函式庫。可以離線跑，不用申請帳號。

```powershell
python starter.py
python starter.py score --save
```

<details markdown="1">
<summary>macOS / Linux</summary>

```bash
python3 starter.py
python3 starter.py score --save
```

</details>

用 `uv` 裝 Python 的話，把 `python` 或 `python3` 換成 `uv run --python 3.12 python`。下一節的指令也一樣。

先看 [E08](../materials/zh-TW/batch-1/E08.txt)。甲家每支從 90 降到 85 元，120 支含運共 **10,500 元**。再找乙家的 `B_total`，畫面上還是 `null`，表示程式還沒算出總額。這就是起始程式答錯的第 `D2` 題。沿用上週的表格答對 **2/5**，起始程式答對 **4/5**。

`--save` 會把每題的答案存到 `.cache/dev-before.json`。只要在改程式前存一次。檔案已經在的話，程式會保留原檔。

## 先補乙家的報價

1. 在 `quote_rules.py` 找到兩個 `TODO`。先看 [E10](../materials/zh-TW/batch-1/E10.txt) 的「10 支一盒，每盒 800 元，免運」。要買 120 支，得買幾盒？算出含運總額 `B_total`。信裡只說今天可以出貨，所以 `B_arrival` 先留 `null`。
2. 再跑 `python starter.py preview --batch 2`（macOS / Linux 用 `python3 starter.py preview --batch 2`）。這條指令會一起讀兩批信。打開 [E18](../materials/zh-TW/batch-2/E18.txt)。乙家後來保證幾點能送到？讓新版保留原價，更新到貨時間。日期用台北時間 `YYYY-MM-DD HH:MM`。
3. 改好 `VERSION`，跑 `python starter.py score --compare --trials 2`（macOS / Linux 用 `python3 starter.py score --compare --trials 2`）。程式會跑兩次，每題都跟你剛存的答案比。記下哪題答錯、為什麼、怎麼改。

    原本答對，改完卻答錯，叫做**退步（regression，也叫回歸）**。例如你補了乙家的報價，卻忘了算甲家的折扣。這時第 `D1` 題就會顯示 `regression` 為 `true`。省略 `--compare` 時，對照的是上週的表格。

4. 改好程式，先存下這一版，再跑 `python starter.py score --split final`（macOS / Linux 用 `python3 starter.py score --split final`）。最後 3 題各用一組新信件。題目是公開的，如果看過題目才改程式，就換新題再測。這 8 題只評程式規則。

## 先拒絕一次，再試著核准

第一次裝套件？先關閉 Excel。在這個資料夾建立獨立的 Python 環境。後面都用同一個終端機。用 `uv` 的話，第一行換成 `uv venv --python 3.12 --seed .venv`，其他幾行照打。

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install openpyxl==3.1.5
python starter.py stage
python starter.py approve
```

<details markdown="1">
<summary>macOS / Linux</summary>

```bash
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install openpyxl==3.1.5
python3 starter.py stage
python3 starter.py approve
```

</details>

建議一次只由一個人編輯這份檔案。執行 `stage` 後，可以打開 `.cache/review.json`。裡面列出甲家的版本（E8）、單價（G8）、來源（M8）和核對時間（N8）。`E8` 是儲存格，`E08` 是信件編號。

核准後，範例只會把這四格寫進練習副本。剛才算出的乙家總額和到貨時間仍只在預覽裡。接下來要由你補上乙家的寫入、歷次報價和週報，並記錄中斷後怎麼恢復。程式沒有連接信箱，也不會排程、寄信或下單。

1. 先按 Enter 拒絕。檢查原表有沒有變。
2. **試一次中斷。** 把 `.cache/review.json` 改名為 `paused.json`，再跑 `python starter.py approve`。找不到原清單時，程式應該停下來，不能寫表。記下錯誤訊息。
3. 再跑 `python starter.py stage` 產生新清單。執行 `python starter.py approve`，逐格核對後，照畫面輸入 `APPLY` 和本次識別碼。記下怎麼恢復，以及哪些格子變了。

如果信件或表格又有變動，請重跑 `stage`，再核對一次。

核准後，程式先驗證暫存內容，保留 `.cache/before.xlsx`，再一次替換 `.cache/practice.xlsx`。原始 `quotes.xlsx` 保持不變。中斷時先檢查副本再跑 `stage`，已完成會顯示 `No changes`。在 Excel 重開副本，核對 K8 重算結果和 O8 備註。

第一次拒絕時還沒有寫入副本，打開原表看 K8，應該仍是 11,100。核准後打開副本，等公式重算，K8 應為 10,500，O8 仍寫著「請送一樓收發室」。

## 選做｜請模型讀一封信

把 E10 貼給助手，再問它這個問題。

~~~text
只讀 E10，列出每盒支數、每盒價格和是否承諾到貨。哪句原文支持你的判斷？
~~~

程式用固定的 E10 片段要求 JSON，只顯示建議，與評分和寫入分開。

<details markdown="1">
<summary>本機版｜Ollama（預設）</summary>

```powershell
python -m pip install -r requirements.txt
ollama pull qwen3.5:4b
python starter.py suggest
```

<details markdown="1">
<summary>macOS / Linux</summary>

```bash
python3 -m pip install -r requirements.txt
ollama pull qwen3.5:4b
python3 starter.py suggest
```

</details>

先啟動 Ollama。離線流程和本機模型每次與全程的模型 API 費均為 $0，下載、運算與電力另計。

</details>

<details markdown="1">
<summary>雲端版｜選用 Anthropic 比較</summary>

先安裝 `requirements.txt`，在環境變數設定 `ANTHROPIC_API_KEY`。只在同意將這段虛構文字傳到雲端後，才執行 `python starter_anthropic.py`。每次呼叫 `claude-haiku-5-5` 一次，最多 512 個輸出 token，無自動重試。完整比較跑一次雲端，依帳戶的實際輸入與輸出計費，重跑另計。

**費用試算**　一輪只呼叫一次。假設輸入 500、輸出 512 個 token，單次約 US$0.000306，整輪也是 US$0.000306。依 [Anthropic 標準費率](https://platform.claude.com/docs/en/about-claude/pricing)，輸入不超過 100,000 個 token 時，每百萬輸入 US$0.10、輸出 US$0.50。

<small>Anthropic 模型代號與費率查核 · 2026-12-19 UTC</small>

第一次設定金鑰？[Stage 1 的雲端版說明](../../../../stages/01-llm-basics.md#想用程式問模型嗎選讀)有 PowerShell 和 macOS／Linux 的指令。在同一個終端機設好金鑰，確認願意傳送練習文字後，再執行下面兩行。

```powershell
python -m pip install -r requirements.txt
python starter_anthropic.py
```

<details markdown="1">
<summary>macOS / Linux</summary>

```bash
python3 -m pip install -r requirements.txt
python3 starter_anthropic.py
```

</details>

</details>

```powershell
python test.py
python test_anthropic.py
```

<details markdown="1">
<summary>macOS / Linux</summary>

```bash
python3 test.py
python3 test_anthropic.py
```

</details>

`python test.py` 和 `python test_anthropic.py` 用模擬回覆檢查格式，無法判斷真實模型品質。回到[專題要求](../../../../CAPSTONE.md#track-b-project)或參考 [C4 核准與復原](../../../stage-7/06-safe-execution/README.md)。
