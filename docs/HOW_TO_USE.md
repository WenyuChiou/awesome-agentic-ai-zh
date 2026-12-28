> **繁體中文** | [简体中文](./HOW_TO_USE.zh-Hans.md) | [English](./HOW_TO_USE.en.md)

<a id="怎麼用這份教材--每次只改一件事"></a>

# 怎麼用這份學習地圖？

第一次接觸 AI Agent，可以從一件你常做的事開始。像是每週整理信件、跟朋友約時間，或是出門買菜前，先看看家裡還缺哪些食材。

## 從哪裡開始？

| 我想試試看 | 可以從這裡開始 |
| --- | --- |
| 先懂原理 | [共同基礎，Stage 0–3](../stages/00-foundations.md)。從核對一筆餐費開始。 |
| 用手機試試 | [路線 A，個人代理人](../branches/for-everyday-users.md#reminder-practice)。寫一則聚餐提醒。 |
| 請 AI 改檔 | [路線 B，程式助手](../tracks/cli/A1-cli-intro.md)。用 Codex 或 Antigravity 改一行買菜清單的說明，再還原。 |
| 自己寫助手 | [路線 C，自己開發](../stages/03-tool-use-and-hello-agent.md)。看看程式怎麼把查到的結果交給模型。 |

如果你平常就用 ChatGPT 或 Meta Muse，也可以直接試試下面這個例子。用手機就能做。

## 今晚吃什麼？

假設你想做番茄炒蛋，正要出門買菜。可以把這段話貼給助手。

```text
今晚想做番茄炒蛋。
家裡只有雞蛋。
還要買什麼？
調味料請另外列。
```

看看清單上有沒有番茄。家裡已經有雞蛋了，助手還叫你買嗎？

如果家裡只有番茄，答案就得跟著變。再換一道菜，你還是會先看食譜、對照家裡的食材，再列出缺的東西。把這幾步寫成一份助手下次能照著做的說明，就是一個簡單的 **技能（Skill）**。[Stage 3](../stages/tools-and-skills.md#step-card) 會帶你試一次。

## 讀到不懂的地方，怎麼問？

你可以把看不懂的那段教材和這段話一起貼給助手。只用公開或虛構的資料。

```text
我剛開始學 AI Agent。
請舉個生活中的例子，
說說這段話有什麼用。
再出一題讓我試試看。
等我答完，再給我提示。
```

想多試幾題，可以[請 AI 陪你練](../resources/study-plan.md)。每一步大約要 10 分鐘。有 20 分鐘，就能練兩步。下次想接著做，可以把答案和還想問的事存進備忘錄。讀到哪一章，可以記在[學習進度表](../PROGRESS.md)。

## 怎麼知道自己學會了？

試著換個情境。假設你要去露營，朋友已經帶了帳篷，助手卻把帳篷列在購物清單裡。你會請它再核對什麼？

如果你想到「先問大家帶了什麼，再跟露營用品清單比一比」，就已經把今晚買菜的方法用在另一件事上了。

## 路線 C 選讀

想自己寫助手的話，可以從這個範例開始。在 C1，你會讓程式查出台北和紐約的人口，再算出兩地的人口比例。數字來自練習內建的資料，不能當成最新統計。

### 先認識 `starter.py`

`starter.py` 是可以直接執行的範例。還沒有專案檔案的話，可以到 [GitHub](https://github.com/WenyuChiou/awesome-agentic-ai-zh) 選 **Code → Download ZIP**，下載後解壓縮。

在專案最外層打開終端機。還沒裝 Python，可以先[安裝 uv 和 Python 3.12](../resources/setup-guide.md#install-python)，再[建立並啟用虛擬環境](../resources/setup-guide.md#stage-3)。

```powershell
cd examples/stage-3/03-react-from-scratch
pip install -r requirements.txt
python test.py
```

這樣就能跑完離線測試，不用下載模型。想看模型怎麼回答，可以打開 [Ollama](https://ollama.com/)，再執行下面兩行。首次下載約 1.9 GB。本機執行不收 API 費用。

```powershell
ollama pull qwen2.5:3b
python starter.py
```

[這一題的說明（README）](../examples/stage-3/03-react-from-scratch/README.md)也有雲端版和費用說明。有些題目會另外提供 `test_anthropic.py`。

<a id="六步學習循環"></a>
### 改一行，看看結果有什麼不同

1. 在 `test.py` 裡找到 `test_calculator_basic`。它會檢查計算機有沒有算對。
2. 執行 `python test.py`，確認原本的測試會通過。
3. 這次只改一個數字，把 `2 + 3` 改成 `2 + 4`，先保留旁邊的答案 `5`。
4. 猜猜看，哪一行會出錯？
5. 存檔後再跑測試，看看錯誤訊息指向哪一行。
6. 把算式改回 `2 + 3`，再跑一次。你能說出剛才為什麼沒通過嗎？

### 可以改什麼？

還想試試看，可以把工具要查的城市換成資料裡沒有的地方，或是調低助手能嘗試的次數（`max_iter`）。建議一次只改一處，這樣比較容易找到原因。

<a id="每題做完問自己三句話"></a>
### 回頭看看助手做了什麼

程式把人口數放回對話紀錄（`messages`），模型才看得到結果。假如一直查不到資料，程式在哪一步會停？就算測試通過了，你會去哪裡確認人口數是哪一年的？

### 章節怎麼接

在 [C1](../stages/03-tool-use-and-hello-agent.md)，助手用完工具，會根據結果決定下一步。這叫做 **代理人迴圈（Agent Loop）**。到了 [C2](../stages/06-memory-rag.md)，你會讓助手先查文件再回答，並記住你同意保存的偏好。

如果查不到資料，該再試一次，還是停下來問你？[C3（Workflow Graph／Agent Framework）](../stages/04-agent-frameworks.md) 會帶你畫出分岔，再用框架接起來。接著可以學[怎麼限制助手的操作](../stages/harness-and-loop.md)和[怎麼找出多餘的步驟](../stages/review-and-trim.md)，最後到 [C4](../stages/07-multi-agent-production.md) 檢查結果，練習從中斷的地方繼續。

<details markdown="1">
<summary>⏱️ 查看練習時間安排</summary>

練習時間可以自己安排。今天如果只夠跑完原本的測試，可以記下打算改哪一行，下次就從那裡開始。

</details>

## 如果卡住

看不懂助手的回答，可以請它指出根據哪一句話做判斷，再回頭對照原文。

如果是程式跑不起來，建議先看終端機裡的第一個錯誤。後面的訊息可能都跟它有關。

1. 用 `git diff` 看剛才改了什麼。下載 ZIP 的話，可以和原檔比對。先還原最後一處改動，再跑一次測試。
2. 對照這題 README 裡的成功條件、常見問題和測試名稱。如果助手選錯工具，可以參考 `examples/stage-5/tool-calling-tutor/`。
3. 還找不到原因，可以到 GitHub 開 Issue 提問，附上指令、錯誤訊息、版本和改動的幾行。不要貼 API key 或私人資料。

<a id="給維護者"></a>

<details markdown="1">
<summary>給維護者</summary>

每個練習的可見入口要提供可直接複製的第一個動作、成功條件與「只改一件事」。不要再要求讀者建立空白文字檔、改名藏起完整範例或整份重寫。若未來新增留空的填寫版，它必須是額外選項；現有可執行的 starter 與離線測試仍要保留。

</details>
