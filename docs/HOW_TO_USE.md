> **繁體中文** | [简体中文](./HOW_TO_USE.zh-Hans.md) | [English](./HOW_TO_USE.en.md)

<a id="怎麼用這份教材--每次只改一件事"></a>

# 怎麼用這份學習地圖？

第一次接觸 AI Agent？可以從一件常做的事開始，像是約朋友吃飯，或看看晚餐還缺哪些食材。

<a id="從哪裡開始"></a>

## <img class="course-symbol" src="../resources/ui/course/branches.webp" width="28" height="28" align="absmiddle" alt=""> 從哪裡開始？

| 入口 | 想先試什麼？ |
| :---: | --- |
| [<img class="course-symbol" src="../resources/ui/course/setup.webp" width="28" height="28" align="absmiddle" alt=""><br>Stage&nbsp;0](../stages/00-foundations.md) | **共同基礎（Stage 0–3）**　核對一筆餐費時，AI 代理人會做哪些事？ |
| [<img class="course-symbol" src="../resources/ui/course/everyday-users.webp" width="28" height="28" align="absmiddle" alt=""><br>A1](../branches/for-everyday-users.md#reminder-practice) | **路線 A**　用手機讀一封改期信，找出客戶想問的兩件事。 |
| [<img class="course-symbol" src="../resources/ui/course/terminal.webp" width="28" height="28" align="absmiddle" alt=""><br>B1](../tracks/cli/A1-cli-intro.md) | **路線 B**　你可以請 Codex 或 Antigravity 改一行買菜清單的說明，再還原。 |
| [<img class="course-symbol" src="../resources/ui/course/tools.webp" width="28" height="28" align="absmiddle" alt=""><br>C1](../stages/03-tool-use-and-hello-agent.md) | **路線 C**　自己寫助手時，程式怎麼把工具查到的結果交給模型？ |

如果你平常用 ChatGPT 或 Meta Muse，現在就可以用手機試試下面這題。

<a id="今晚吃什麼"></a>

## <img class="course-symbol" src="../resources/ui/course/everyday-users.webp" width="28" height="28" align="absmiddle" alt=""> 今晚吃什麼？

準備出門買菜時，你可以這樣問助手。

```text
今晚想做番茄炒蛋。
家裡只有雞蛋。
還要買什麼？
調味料請另外列。
```

清單上有番茄嗎？如果家裡只有番茄，這次該買什麼？

下次換一道菜，你還是會對照食譜和家裡的食材，看看少了什麼。把這個方法寫下來，讓助手下次也能照著做，就是一個簡單的 **技能（Skill）**。你可以[到 Stage 3 試試看](../stages/tools-and-skills.md#step-card)。

<a id="讀到不懂的地方怎麼問"></a>

## <img class="course-symbol" src="../resources/ui/course/prompt.webp" width="28" height="28" align="absmiddle" alt=""> 讀到不懂的地方，怎麼問？

你可以把看不懂的那段教材和下面這段話一起貼給助手。練習只用公開或虛構的資料。

```text
我剛開始學 AI Agent。
這段話在生活中
什麼時候用得上？
能舉個例子，
再出一題讓我試試嗎？
我想先自己回答，
需要提示時我會問你。
```

如果想多練一題，可以[請 AI 陪你練](../resources/study-plan.md)。有 10 分鐘就能練一步，有 20 分鐘可以練兩步。讀到哪裡，也可以記在[學習進度表](../PROGRESS.md)。

<a id="怎麼知道自己學會了"></a>

## <img class="course-symbol" src="../resources/ui/course/check.webp" width="28" height="28" align="absmiddle" alt=""> 怎麼知道自己學會了？

假設你週末要去露營，朋友說他會帶帳篷，助手卻把帳篷列在購物清單裡。你會請它再核對什麼？

如果你想到「先問大家帶了什麼，再跟露營用品清單比一比」，就已經把今晚買菜的方法用在另一件事上了。

<a id="路線-c-選讀"></a>

## <img class="course-symbol" src="../resources/ui/course/terminal.webp" width="28" height="28" align="absmiddle" alt=""> 路線 C 選讀

在 C1，你會先做一個回傳固定氣溫的工具。這裡用同章的另一個範例。助手會從練習資料找台北和紐約的人口，再把兩個數字相除。

### 先認識 `starter.py`

`starter.py` 是可以直接執行的範例。還沒有專案檔案的話，可以到 [GitHub](https://github.com/WenyuChiou/awesome-agentic-ai-zh) 選 **Code → Download ZIP**，下載後解壓縮。

你可以在專案的根目錄（最外層資料夾）開啟終端機。如果還沒裝 Python，可以先[安裝 uv 和 Python 3.12](../resources/setup-guide.md#install-python)，再[建立並啟用虛擬環境](../resources/setup-guide.md#stage-3)。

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

1. 助手查到兩座城市的人口，還要算出台北人口占紐約人口的比例。可以先看 `test.py` 裡的 `test_calculator_basic`，確認它用的計算機算得對不對。
2. 改程式前，可以先跑一次 `python test.py`。如果測試都通過，最後一行會看到 `all pass`。
3. 這次可以只改一個數字，把 `2 + 3` 改成 `2 + 4`，旁邊的答案 `5` 先留著。
4. 你覺得哪一行會出錯？
5. 存檔後再跑測試，錯誤訊息指向的那一行跟你想的一樣嗎？
6. 如果把算式改回 `2 + 3` 再跑一次，結果會怎麼變？你能說出剛才為什麼沒通過嗎？

### 可以改什麼？

還想試試看，可以把工具要查的城市換成資料裡沒有的地方，或是調低助手能嘗試的次數（`max_iter`）。建議一次只改一處，這樣比較容易找到原因。

<a id="每題做完問自己三句話"></a>
### 回頭看看助手做了什麼

程式把人口數放回對話紀錄（`messages`），模型才看得到結果。假如一直查不到資料，程式在哪一步會停？就算測試通過了，你會去哪裡確認人口數是哪一年的？

### 章節怎麼接

在 [C1](../stages/03-tool-use-and-hello-agent.md)，助手用完工具，會根據結果決定下一步。這叫做 **代理人迴圈（Agent Loop）**。到了 [C2](../stages/06-memory-rag.md)，你會讓助手先查文件再回答，並記住你同意保存的偏好。

如果查不到資料，該再試一次，還是停下來問你？[C3（Workflow Graph／Agent Framework）](../stages/04-agent-frameworks.md) 會帶你畫出分岔，再用框架接起來。接著可以學[怎麼限制助手的操作](../stages/harness-and-loop.md)和[怎麼找出多餘的步驟](../stages/review-and-trim.md)，最後到 [C4](../stages/07-multi-agent-production.md) 檢查結果，練習從中斷的地方繼續。

<details markdown="1">
<summary><img class="course-symbol" src="../resources/ui/course/goal.webp" width="28" height="28" align="absmiddle" alt=""> 查看練習時間安排</summary>

練習時間可以自己安排。今天如果只夠跑完原本的測試，可以記下打算改哪一行，下次就從那裡開始。

</details>

<a id="如果卡住"></a>
<a id="-如果卡住"></a>
<a id="看不懂回答或是程式跑不起來"></a>

## <img class="course-symbol" src="../resources/ui/course/key.webp" width="28" height="28" align="absmiddle" alt=""> 看不懂回答，或是程式跑不起來？

看不懂助手的回答，可以請它指出根據哪一句話做判斷，再回頭對照原文。

如果是程式跑不起來，建議先看終端機裡的第一個錯誤。後面的訊息可能都跟它有關。

1. 你可以用 `git diff` 看剛才改了什麼。如果下載的是 ZIP，也可以跟原檔比對。還原最後一處改動後，測試能通過嗎？
2. 這題的 README 列出了成功條件、常見問題和測試名稱。你問台北幾度，助手卻沒查天氣就回答了？[Claude Code 的工具呼叫助教](../examples/stage-5/tool-calling-tutor/README.md)可以帶你找原因。
3. 如果還找不到原因，可以到 GitHub 開 Issue 提問。附上指令、錯誤訊息、版本和改過的幾行，別人比較容易幫忙。不要貼 API key 或私人資料。

<a id="給維護者"></a>

<details markdown="1">
<summary>給維護者</summary>

每個練習的可見入口要提供可直接複製的第一個動作、成功條件與「只改一件事」。不要再要求讀者建立空白文字檔、改名藏起完整範例或整份重寫。若未來新增留空的填寫版，它必須是額外選項；現有可執行的 starter 與離線測試仍要保留。

</details>
