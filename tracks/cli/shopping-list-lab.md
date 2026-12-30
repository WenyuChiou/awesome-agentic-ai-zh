# 選做｜用買菜清單練習 Git 和自動測試

> **繁體中文** | [简体中文](./shopping-list-lab.zh-Hans.md) | [English](./shopping-list-lab.en.md)

這是路線 B 的選做練習。想知道程式改了一行，怎麼自動檢查其他地方有沒有跟著出錯？這裡用一份買菜清單，練習 Git 和自動測試。只想做約飯網頁，可以[回到 B4](code-and-test.md)。

## 📌 學習目標

改一行程式，看看其他食材的數量有沒有跟著變。

## 🚪 進入條件

這裡需要電腦、Python 和 Git。安裝說明在下面的練習裡。

<a id="recipe-run"></a>

<a id="ledger-options"></a>
## 選做｜想自己看懂程式改了哪裡？

可以[下載買菜清單](../../examples/shopping-list/shopping-list.zip)，解壓縮一份來改，保留原食譜。先把 `README.txt` 第 4 行改成 `python shopping.py`。

## 🧩 先認識五個核心詞

<div class="reader-core-terms reader-terms-list">
<table align="center">
<thead><tr><th scope="col" nowrap>什麼時候用</th><th scope="col">核心詞</th><th scope="col">白話說法</th><th scope="col">這次怎麼用</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle" nowrap>找出哪裡錯</th><td><strong>Bug（程式錯誤）</strong></td><td>程式照著寫的做，但寫的不是你要的。</td><td>只數有幾顆蛋，沒看到期日。</td></tr>
<tr><td><strong>測試（Test）</strong></td><td>一張考卷，題目和正確答案都先寫好。</td><td>四題買菜情況，跑一行指令就對完答案。</td></tr>
<tr><td><strong>紅燈、綠燈（Fail／Pass）</strong></td><td>有一題答錯就是紅燈，全對才是綠燈。</td><td>一開始是紅燈，修好後變綠燈。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>留一條後路</th><td><strong>Git（版本管理）</strong></td><td>像遊戲的存檔功能。</td><td>比對改了哪裡，也能回到之前的樣子。</td></tr>
<tr><td><strong>Commit（提交）</strong></td><td>把選好的修改記成一個版本。</td><td>修改前、測試通過後各提交一次。</td></tr>
</tbody>
</table>
</div>

## 📚 必修閱讀

這份書單搭配選做練習。

1. [用 Git 提交和比較版本](../../resources/github-guide.md#share-changes)　找回舊版。
2. [Claude Code：讓助手能自己檢查](https://code.claude.com/docs/en/best-practices)　看為什麼要給助手測試。
3. [Python：unittest](https://docs.python.org/3/library/unittest.html)　只看開頭的範例。

## 🛠 動手練習

在終端機或 PowerShell 輸入 `cd` 和空格，拖入 `shopping-list`，按 Enter。

<details markdown="1">
<summary>還沒安裝 Python 或 Git？</summary>

還沒裝 Python 或 Git？看[安裝說明](../../resources/first-python.md#first-local-exercise)。必要時把 `python` 換成 `python3` 或 `uv run python`。

</details>

先執行 `ls`，看到 `shopping.py` 再往下。

<a id="save-point"></a>
<a id="練習-1先存檔再動手"></a>
### 練習 1：用 Git 記下第一版

在練習副本執行這行，再展開下面的步驟。提交後會看到 `4 files changed`。

```bash
git init
```

<details markdown="1">
<summary>選取四個檔案並提交</summary>

按「儲存」會更新檔案。**提交**才會把版本記到 Git。

```bash
git add .gitignore README.txt shopping.py test_shopping.py
git commit -m "Start"
```

出現 `Author identity unknown`？照[這裡的說明](../../resources/first-python.md#first-commit-author)填名字，再執行最後一行。

</details>

<a id="red-light"></a>
### 練習 2：跑測試，看見紅燈

先執行程式。

```bash
python shopping.py
```

它說「都夠了，不用買」。再讓測試對答案。

```bash
python -m unittest
```

只有過期那題會錯。

<details markdown="1">
<summary>怎麼讀這段錯誤訊息？</summary>

畫面很長，先找這幾行。

```text
FAIL: test_3_expired
- {}
+ {'蛋': 3} : 過期重買
FAILED (failures=1)
```

`-` 後面是程式給的答案，`{}` 表示什麼都不買。`+` 後面是正確答案，要買 3 顆蛋。四題錯一題，就是紅燈。

</details>

<a id="ask-why"></a>
### 練習 3：先問原因，還不要改

把助手[設成唯讀](A1-cli-intro.md#permission-modes)，貼上這段。

```text
請執行這行測試，
會有一題沒過：
python -m unittest
再讀 shopping.py
和 test_shopping.py。
用一句話說原因，
再說你打算改哪裡。
先不要改檔。
```

程式只算數量，沒看日期。

唯讀時不能執行？可以貼上練習 2 的錯誤訊息。

<a id="fix-it"></a>
### 練習 4：讓它修

[切回可改檔的模式](A1-cli-intro.md#switch-mode)，接著問。若換了對話，請附上剛才的回答。

```text
照你剛才說的修。
只改 shopping.py，
不要改測試，
也不要寫死「蛋」。
到期日當天還能用。
改完跑一次
python -m unittest
```

四題都要通過。

它要執行指令時，看清楚是 `python -m unittest` 再同意。

<details markdown="1">
<summary>沒通過，怎麼重試或還原？</summary>

**沒過？** 貼回錯誤，最多試三次。`HEAD` 是上次提交。先看 `git diff HEAD -- shopping.py`，確定要放棄這個檔案的所有修改才還原。

```bash
git restore --staged --worktree -- shopping.py
```

</details>

<a id="check-it"></a>
### 練習 5：自己驗收四件事

**①** `python -m unittest` 最後應該是 `OK`。

應該只改了 `shopping.py`，清單上只有 3 顆蛋。

<details markdown="1">
<summary>查看檔案、比對結果，再提交</summary>

**② 只改了該改的檔案嗎？**

```bash
git status --short
```

應該只有 `shopping.py`。如果測試也變了，先看 `git diff HEAD -- test_shopping.py`。確定要放棄測試檔的修改，才執行下一行。

```bash
git restore --staged --worktree -- test_shopping.py
```

再看一次 `git status --short`，只剩 `shopping.py` 就重跑測試。

**③ 改了什麼？**

```bash
git diff HEAD -- shopping.py
```

行首 `-` 是舊寫法，`+` 是新寫法。番茄過期也會重買嗎？

**④ 清單對了嗎？** 執行 `python shopping.py`，應該看到「要買：蛋 3 顆」。

四項都對就能提交。

```bash
git add shopping.py
git commit -m "Rebuy expired food"
```

</details>

<a id="try-another"></a>
### 練習 6：換一種食材，再還原

打開 `shopping.py`，把番茄的到期日改成 `2026-10-01`，按儲存後再執行。

```text
要買：番茄 2 顆
要買：蛋 3 顆
```

試完記得還原，清單應該只剩 3 顆蛋。

<details markdown="1">
<summary>怎麼還原？如果只買蛋呢？</summary>

**只買蛋？** 可能只修了蛋的判斷。用 `git restore shopping.py` 還原，請助手也處理其他過期食材，再做練習 5。

試完用 `git restore shopping.py` 還原。再跑一次，應該只買 3 顆蛋。

</details>

<details markdown="1">
<summary>選做｜先加一題考題，再改程式</summary>

蔥沒寫要幾根，買菜清單該怎麼辦？[Stage 3 的步驟清單](../../stages/tools-and-skills.md#step-card)會標「待確認」，這支程式還不會。

請助手**先加第五題考題**，寫清楚蔥要標「待確認」。跑一次測試，看它變紅燈。再請它改程式，讓五題都變綠燈。

先寫考題再改程式，叫**測試驅動開發（Test-Driven Development，TDD）**。

試完執行 `git restore --staged --worktree -- shopping.py test_shopping.py`。後面幾站都從四題開始。

</details>

<a id="-卡住了先看是哪一種"></a>

## 🙋 測試結果不對，怎麼查？

- **`Ran 0 tests`**　你可能不在 `shopping-list` 裡。
- **找不到 `python`**　改用 `python3`、`py` 或 `uv run python`。
- **找不到 `git`**　裝好後，重開終端機。
- **一開始就是綠燈**　檔案改過了，重新解壓一份。
## 🎯 精選 Projects

[買菜清單](../../examples/shopping-list/shopping-list.zip) 附上完整程式和四項測試，適合第一次練習除錯。

## ✅ 自我檢查

- [ ] 四項測試都通過，而且我能說明為什麼過期的蛋不能算進庫存。

[回到 B4](code-and-test.md) · [接著用 GitHub 一起改](github-lab.md)
