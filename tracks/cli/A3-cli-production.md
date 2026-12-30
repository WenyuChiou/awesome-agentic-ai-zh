# B5 — 換台電腦，記帳本還能接著用嗎？

> **繁體中文** | [简体中文](./A3-cli-production.zh-Hans.md) | [English](./A3-cli-production.en.md)

<!-- freshness: canonical=tracks/cli/A3-cli-production.md; verified_on=2026-12-30; scope=firefly-iii-license; max_age_days=90 -->

<a id="b5--從一個需求跑到可以合併"></a>
<a id="a3--讓-github-自動檢查連結"></a><a id="a3--把-cli-agent-接進安全的團隊流程"></a>

> [← B、C 共用](../../stages/review-and-trim.md) · **路線 B · 用 Coding Agent** · 下一站：[結業專題](../../CAPSTONE.md#track-a-project)

下個月打開記帳本，最怕上個月的明細不見了。這次加上備份和還原，再看看它分不分得出「重複匯入」和「真的買了兩次」。

## 📌 學習目標

- 匯出備份，在另一個視窗還原。
- 核對同一份帳單和另一筆同額消費。
- 分辨助手說它做了什麼，和你實際看到的結果。
- 把不含私人資料的副本交給別人試用。
- 選做：用 GitHub 一起改程式。

<a id="開始前助手可以讀哪些檔案"></a>
## 🚪 進入條件

沿用 [B4](code-and-test.md#ledger-b4) 的網頁，先確認二月是 180 元。改完重開網頁若少了二月，就把 A 和 B 各匯入一次。網頁免費，助手按方案計費。可以先看[權限設定](../../stages/harness-and-loop.md)。

[下載記帳練習包](../../examples/ledger/ledger.zip) · [從哪一版開始？](../../examples/ledger/README.md)

<a id="ledger-b5"></a>

## 先試試第二份早餐

**備份**會把明細另存成一個檔案。**還原**時，你可以從這個檔案把明細找回來。先看[練習包的資料說明](../../examples/ledger/README.md)，再請助手加這兩個功能。

```text
只改 index.html。
我想下載一份完整備份，
在另一個視窗載入。
取代明細前請先問我。
讀不到時保留原資料。
請不要上傳任何檔案。
```

![下載完整備份，在新視窗載入，確認後才取代明細](../../examples/ledger/screens/B5.png)

1. **核對（Verification）**　再選一次 `A.csv`。編號 F01 已經有了，二月還是 **180 元**。
2. **測試（Testing）**　再匯入 `another.csv`。這次是 F03，同一天又買了一份 60 元的早餐，二月變成 **240 元**。選缺日期的 `missing.csv`，應有提示，金額不變。
3. 下載備份。在另一個視窗打開同一份網頁，載入備份。先取消，確認原本的資料還在。再載入並確認，二月應回到 **240 元**，一月仍是 **560 元**。

**審查（Review）** 可以找另一個人或開新對話，看看自己漏了什麼。把重複匯入、退款、還原這幾個例子留下來，每次改版都用同一組標準評估助手的成果，就是**評測（Evaluation，簡稱 Eval）**。

```text
請照 check-ledger
先看有沒有 F03。
用模擬帳單檢查記帳本。
列出預期和實際結果。
沒測過的也請寫清楚。
```

## 換個人試試看

可以只交給朋友 `index.html`、`LICENSE`、模擬帳單和一份自己寫的使用說明。先檢查網頁裡沒有私人明細，不附備份。朋友能不開助手就匯入帳單、看月報，再自己備份和還原嗎？沒有人方便試，可以自己另開空資料夾練一次。

想自己加功能？可以試著匯出 Excel，或參考 [Firefly III](https://github.com/firefly-iii/firefly-iii) 如何管理多個帳戶。AGPL-3.0 license（傳染性開源）— 修改後散布的衍生產品需遵守條款。做到這裡就能看[精選資源](#b5-resources)和[完成條件](#b5-check)。

<small>Firefly III 授權查核 · 2026-12-30 UTC</small>

<a id="ledger-options"></a>
## 選做｜用另一個專案練習程式測試

以下使用 [B4 選做練習](code-and-test.md#save-point) 修好的 `shopping-list`，不用動記帳本。

<details markdown="1">
<summary>選做｜改一下食材的到期日，清單會跟著變嗎？</summary>

<a id="verify-list"></a>

<p align="center"><img src="../../resources/ui/course/goal.webp" width="26" height="26" align="absmiddle" alt=""> 先算一次 &nbsp; → &nbsp; <img src="../../resources/ui/course/terminal.webp" width="26" height="26" align="absmiddle" alt=""> 請助手跑 &nbsp; → &nbsp; <img src="../../resources/ui/course/check.webp" width="26" height="26" align="absmiddle" alt=""> 對照結果</p>

**換一個日期試試**

**① 先算給自己看。** 奶奶要 3 顆番茄、4 顆蛋。假設今天是 10 月 8 日，蛋一樣過期了。這次把番茄的到期日從 12 日改成 1 日。你覺得要買幾顆？

**② 再讓助手算一次。** 可以在 B4 的資料夾開個新對話，貼上這段。

```text
請用 shopping.py 的
to_buy 算兩次。
食譜要 3 顆番茄和
4 顆蛋。
第一次用原本的庫存，
第二次只在試算時把
番茄到期日改成
2026-10-01。
請列出指令和兩次結果，
不要改檔案。
不能執行的話請告訴我。
```

| 番茄到期日 | 要買的番茄 | 要買的蛋 |
|:---|:---|:---|
| 10 月 12 日 | 1 顆 | 4 顆 |
| 10 月 1 日 | 3 顆 | 4 顆 |

**③ 對照執行紀錄。** 第二次多買 2 顆番茄，因為原本那 2 顆也過期了。若答案是 2 顆番茄、3 顆蛋，先看它是不是用了程式內建的食譜。

只看到一段解釋，找不到執行紀錄？目前只能說數字算對了。可以用 [B4 的指令](code-and-test.md#red-light) 另查原食譜，奶奶這份仍要分開試。

**想自己用 Python 驗算嗎？**

可以在 B4 修好的資料夾裡新增 `check_recipe.py`，貼上這段，執行 `python check_recipe.py`。程式只改記憶體裡的副本，會依序印出兩份清單。

```python
from copy import deepcopy
from shopping import FRIDGE, TODAY, to_buy

recipe = {"番茄": 3, "蛋": 4}
fridge = deepcopy(FRIDGE)
print(to_buy(recipe, fridge, TODAY))
fridge["番茄"]["expires"] = "2026-10-01"
print(to_buy(recipe, fridge, TODAY))
```


</details>

<a id="github-practice"></a>
## 選做｜跟別人一起改程式

家人問「番茄明天就到期了，清單能不能提醒先用掉？」這次就拿這個需求，練習在 GitHub 一起看修改。

這裡改用程式內建的食譜。先完成 [B4 的 Git 練習](code-and-test.md#save-point)和[提交前檢查](../../stages/harness-and-loop.md#harness)。確認 4 項測試通過，把要分享的規則檔和 Skill 逐一檢查、提交，再往下做。

有 GitHub 帳號。第一次用？先看[開源專案入門](../../resources/github-guide.md)。

<details markdown="1">
<summary>要花多久？會收費嗎？</summary>

大約一小時。範例很小，每次檢查通常不到一分鐘。私人專案會用到 GitHub Actions 的免費分鐘數，先到帳號的 Billing 頁看剩多少。請助手做事的部分，照你的方案計算額度。

</details>

<a id="-先認識三個核心詞"></a>
## 🧩 先認識四個核心詞

- **分支（Branch）** 專案的一份分身。在上面改，不會動到正式版 `main`。
- **合併請求（Pull Request，PR）** 把修改攤開來給人看，同意了才放進正式版本。
- **持續整合（Continuous Integration，CI）** 每次有人送出修改，就自動檢查一次。這裡用 **GitHub Actions** 跑測試。
- **審查（Review）** 合併前，由人看過差異和檢查結果，再決定要不要收。

## 📚 必修閱讀

這份書單搭配選做練習。

1. [GitHub：關於合併請求](https://docs.github.com/en/pull-requests/get-started/about-pull-requests)　知道 PR 頁面上每個分頁在看什麼。
2. [GitHub Actions 安全使用](https://docs.github.com/en/actions/reference/security/secure-use)　先看「只給需要的權限」。

## 🛠 動手練習

<a id="put-online"></a>
### 練習 1：把專案放上 GitHub

**① 先看一眼要上傳什麼。** 請只分享練習檔，確認沒有密碼、電話或地址。也可以用 [B2 的分享前檢查](A2-cli-workflow.md#cli-6) 再看一次。

**② 建立 GitHub 儲存庫。** 名稱填 `shopping-list`，選 **Private**，其餘留空。建立後選 **HTTPS**，複製結尾是 `.git` 的網址。

**③ 把資料夾送上去。** 把 `你的網址` 換成剛才那個網址。

```bash
git branch -M main
git remote add origin 你的網址
git push -u origin main
```

重新整理頁面，看到 `shopping.py` 就成功了。

<details markdown="1">
<summary>要你登入？照這樣做</summary>

- **跳出瀏覽器**　照畫面登入就好。
- **終端機問 Username 和 Password**　GitHub 不收帳號密碼。建議裝 [GitHub CLI](https://cli.github.com/)，執行 `gh auth login` 照畫面做，再 push 一次。

密碼和金鑰不要貼給助手。

</details>

<a id="cli-10"></a>
### 練習 2：請 GitHub 也跑一次測試

上一站的檢查只裝在你的電腦上。換一台電腦，或在網頁上直接改，它就管不到。

**① 新增檢查檔。** 在 GitHub 專案頁選 **Add file → Create new file**，檔名填 `.github/workflows/tests.yml`，貼上這段。

```yaml
name: Tests
on: pull_request
permissions:
  contents: read
jobs:
  test:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false
      - run: python3 -m unittest
```

意思是：有人開 PR，就在一台乾淨的電腦上跑測試。`contents: read` 只讓它讀檔案，`timeout-minutes` 讓它最多跑五分鐘。

**② 按 Commit changes**，直接存到 `main`。

**③ 抓回自己的電腦。**

```bash
git pull
```

<a id="plan-first"></a>
### 練習 3：先看計畫，再同意動手

<details markdown="1">
<summary>看這次的需求和可以複製的提問</summary>

把助手[設成唯讀](A1-cli-intro.md#permission-modes)，貼上家人的需求。

```text
家人想要這個功能：
食材今天或明天到期，
清單就提醒「先用掉」。
後天以後的不用提醒，
已經過期的也不用。

先列計畫：
1. 要加哪些考題
2. 要改哪些檔案
3. 怎樣算做完
先不要改檔。
```

看計畫時，問自己三件事。

- **考題有沒有分清楚四種日子？** 過期、今天、明天、後天，各有不同答案。
- **只動了該動的檔案嗎？** 應該只有 `shopping.py` 和 `test_shopping.py`。
- **看得懂嗎？** 看不懂就請它用白話再說一次，別急著同意。

</details>

<a id="run-the-flow"></a>
### 練習 4：放手讓它做完，再交給你

<details markdown="1">
<summary>核對修改和測試，再上傳分支</summary>

計畫沒問題，就[切回可以改檔的模式](A1-cli-intro.md#switch-mode)，在**同一個對話**貼上這段。換模式會重開對話的話，先複製計畫，再一起貼上。

```text
照計畫做。
1. 開新分支 use-soon。
2. 先加考題，確認
   測試亮紅燈。
3. 改程式，跑測試。
   沒過最多改 3 次。
4. 綠燈後，做一次
   分享前檢查。
5. 列出改了哪些檔案、
   改了幾次、還有什麼
   不確定的地方。
不要提交，也不要上傳。
```

分享前檢查可能會列出兩個尚未提交的檔案。剛才請助手把修改留給你看，所以這很正常。

**它停下來之後，換你驗收。** 先執行 `python -m unittest`。再打開 `shopping.py`，把番茄的到期日改成 `2026-10-09`，按儲存後執行一次。

```bash
python shopping.py
```

```text
要買：蛋 3 顆
先用掉：番茄
```

用詞和數量可能不太一樣，有提醒番茄就好。看完把日期改回 `2026-10-12`，再用 `git diff` 確認差異裡只剩新功能。

**都對了，再提交、上傳。** 先執行 `git branch --show-current`，要看到 `use-soon`。看到 `main` 的話，先執行 `git switch -c use-soon`。

```bash
git add shopping.py test_shopping.py
git commit -m "Remind me to use food soon"
git push -u origin use-soon
```

</details>

<details markdown="1">
<summary>助手已經自己提交了？</summary>

這時 `git diff` 是空的，改用 `git diff origin/main` 看它改了什麼。沒問題就直接執行最後一行。之後回 [B2](A2-cli-workflow.md#cli-5) 看規則，把提交改成要先問你。

</details>

<a id="open-pr"></a>
### 練習 5：開 PR，確認檢查真的有用

**① 開 PR。** 回到 GitHub 頁面，按 **Compare & pull request**。說明欄寫清楚三件事，再按 **Create pull request**。

```text
改了什麼：
今天或明天到期的食材，
會提醒先用掉。
怎麼確認：
加了考題，全部通過。
請幫我看：
提醒的文字清楚嗎？
```

往下捲，等到 **Tests** 旁邊出現綠色勾勾。

<details markdown="1">
<summary>看不到 Tests，或它是紅色的？</summary>

- **看不到**　檢查檔要在 `main` 裡，路徑是 `.github/workflows/tests.yml`。先存好檢查檔，再開 PR。
- **自己電腦上綠燈，GitHub 紅燈**　點進去看是哪一題。常見原因是提交時漏了檔案。

</details>

**② 故意弄壞一次。** 在 PR 頁點標題下方的 `use-soon`，直接用網頁編輯 `shopping.py`，最後加一行 `oops`，前面不要有空格，存到同一個分支。

你電腦上的檢查管不到網頁，所以存得進去。但是過一會兒，PR 會變成**紅色叉叉**。點進去看，能找到 `NameError`。

**③ 改回來。** 再編輯一次，刪掉 `oops`。等它變回綠燈。

**只看過綠燈，還不知道檢查有沒有用。** 看過它亮紅燈，才能放心。

<a id="you-decide"></a>
### 練習 6：由你決定要不要合併

**綠燈就能合併嗎？** 可以先在 PR 打開 **Files changed**，看看有沒有改錯地方。

- [ ] 只改了 `shopping.py` 和 `test_shopping.py`。
- [ ] 原本的考題都還在，也沒有被改答案。
- [ ] 看得懂每一段新程式在做什麼，或請助手解釋過。
- [ ] 最後一次檢查是綠燈，不是前面那次。

都打勾了，就按 **Merge pull request**。有一項不確定就先不要合併，留言問清楚。

最後回到自己的電腦，拿到合併後的版本。

```bash
git switch main
git pull
```

<a id="動手練習-cli-11看一次執行的收據"></a><a id="cli-11"></a>
<a id="練習-7留一張收據"></a>
### 練習 7：這次請助手幫忙，花了多少時間？

<details markdown="1">
<summary>比較自己做和請助手做花了多久</summary>

等助手比較久，還是自己檢查比較久？把兩段時間都記下來，下次就能比較。

```text
需求：提醒先用快到期的
改了幾次才過：
等助手處理了幾分鐘：
我花了幾分鐘檢查：
助手用了多少額度：
我發現了哪些問題：
```

查不到的可以寫「未確認」。想知道省了多少時間，可以自己做一次類似的事，比較兩次各花了多久。

</details>

<a id="動手練習-cli-12把-skill-安全交給隊友"></a><a id="cli-12"></a>
### 練習 8：交給另一個人試試

規則、Skill 和檢查都存在專案裡，拿到專案的人就有同一套。

請家人或同事幫忙，先在 GitHub 專案的 **Settings → Collaborators** 邀請他。只有自己一個人？先執行 `cd ..` 離開這個資料夾，再假裝是新來的人。

```bash
git clone 你的網址 new-friend
cd new-friend
git config core.hooksPath hooks
```

第三行要自己執行一次。Git 不會自動打開別人的檢查檔，這是為了保護你。

開啟助手，設成唯讀，問它：

```text
我第一次用這個專案。
請讀專案規則和說明檔，
告訴我：
1. 這個專案做什麼
2. 改檔要遵守什麼
3. 怎麼確認沒改壞
只回答，不要改檔。
```

三題都答得出來，交接就完成了。答不出來，代表說明還缺了什麼，回去補上。

<a id="先走安全階梯"></a><a id="只記得這個-production-安全迴圈"></a><a id="要多開一項權限嗎先問三個問題"></a>
## 🔑 想讓它做更多？先問三個問題

- **它能碰到什麼？** 多開一個資料夾、一個帳號，都算。
- **從哪裡查它做過什麼？** 差異、測試結果和 PR 都是紀錄。
- **做錯了怎麼還原？**

有一題答不出來，就先維持原來的權限。助手升級後，也建議先在練習專案重跑一次練習 5，確認檢查還擋得住，再看看[規則能不能刪短](../../stages/review-and-trim.md#trim)。

<a id="動手練習-cli-10讓-pr-多一個只讀檢查員"></a><a id="ai-in-ci"></a>
### 選做：讓 AI 也看一次 PR

測試只會抓到考過的題目。可以再請另一個助手讀差異，挑出可疑的地方。它只提供意見，決定的還是你。

最簡單的做法，是另開一個唯讀的新對話，跟[上一頁的練習 1](../../stages/review-and-trim.md#review) 一樣。

```text
請看 use-soon 分支
和 main 的差異。
找出可能出錯的地方，
附上檔名和行號。
沒有把握就說沒把握。
不要改檔。
```

<details markdown="1">
<summary>想讓 AI 在 GitHub 上自動審查？先看風險</summary>

Claude Code 和 Codex 都有官方的 GitHub Action，可以在 PR 上留言。設定方式請看 [Claude Code 官方文件](https://code.claude.com/docs/en/github-actions)或 [Codex 官方文件](https://learn.chatgpt.com/docs/github-action)。用 GitHub Copilot 或 Grok Build 的話，入口在[上一頁](../../stages/review-and-trim.md#review)。動手前先確認這幾件事。

- 只在自己的練習專案和自己開的分支測試。別人送來的 PR 可能藏著要助手照做的指令。
- 金鑰存在 GitHub 的 **Secrets**，不寫進檔案、提示詞或紀錄。
- 工作流程只給 `contents: read`。需要留言時，再單獨加上那一項權限。
- 不要用 `pull_request_target` 去下載陌生人的程式來執行。
- 把第三方 Action 固定在完整的 commit SHA。版本標籤可能會被移到別的內容。
- 設定時間上限和每月花費上限。模型費用和 GitHub Actions 分鐘數要分開看。

</details>

<a id="-playbook-4派遣-subagent-跑獨立任務"></a>
<a id="動手練習-cli-9只連一個-mcp-server"></a><a id="cli-9"></a>
### 還想學什麼？

- **接外部資料**　回到 [B3](../../stages/05-claude-code-ecosystem.md#connect-recipes)，練習只讀一個資料夾。
- **請兩個助手分工**　一個查資料、一個改檔案，看 [B3 的 5.5](../../stages/05-claude-code-ecosystem.md#track-b-start) 和[派工範例集](../../resources/subagent-cookbook.md)。
- **比較很多次的結果**　先看 [C4 的評測和紀錄](../../stages/07-multi-agent-production.md)，再挑下面的工具。
- **用手機接著看**　做法收在下面。小螢幕上看不懂的指令，先不要按同意。

<a id="from-your-phone"></a>
<details markdown="1">
<summary>想離開電腦，用手機接著看？</summary>

助手還在做，你可以先離開座位。用手機就能看進度、補一句話，或決定要不要讓它執行。

- **Claude Code**　在 Claude Code 的對話裡輸入 `/remote-control`，用手機的 Claude App 掃 QR code。要有付費方案，只有 API 金鑰不能用。[官方說明](https://code.claude.com/docs/en/remote-control)
- **Codex**　打開 ChatGPT 桌面版的 **Settings → Connections → Control this Mac or PC**，用手機掃 QR code。官方步驟寫的是 iOS 版 ChatGPT。[官方說明](https://learn.chatgpt.com/docs/mobile)
- **Antigravity**　用桌面版，到 **Settings → Environments → Remote Control** 打開，再用手機 App 掃 QR code。用 CLI，輸入 `/remote-control`，再用手機打開它印出的連結，終端機視窗不要關。手機和電腦要登入同一個 Google 帳號。手機 App 在歐洲經濟區、英國和瑞士還不能用。[設定步驟](https://antigravity.google/docs/remote-control/) · [適用地區](https://antigravity.google/docs/mobile/overview/)

**電腦要開著，也要連網。** 上面三種都是在你的電腦上做事，電腦一睡著就停住。想關掉電腦，就改用它們的雲端版，工作會在廠商的機器上跑。用公司帳號的話，可能要管理員先開啟。

**小螢幕上，看清楚再按同意。** 指令看不懂，或差異沒看完，就先不要同意，回到電腦再決定。合併 PR 也一樣。

<small>官方文件查核 · 2026-12-26 UTC · 未實測</small>

</details>

<a id="b5-resources"></a>
## 🎯 精選 Projects

星號代表本教材的推薦度。五星是優先閱讀的入口。安裝前先確認來源和權限。

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="CLI 工具與學習資源">
<table align="center">
<thead><tr><th scope="col">分類</th><th scope="col">專案／文件</th><th scope="col">評分</th><th scope="col">用途</th><th scope="col">來源</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">安全連接 MCP</th><td><div data-field="entry"><strong>MCP Connect to local servers</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 怎麼只開放指定的資料夾</div><div data-field="when"><strong>適用：</strong> 第一次接自己電腦上的工具</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://modelcontextprotocol.io/docs/2026-07-28/develop/connect-local-servers">官方文件</a></div></td></tr>
<tr><td><div data-field="entry"><strong>MCP Security Best Practices</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 只給需要的權限，保護登入憑證</div><div data-field="when"><strong>適用：</strong> 要連帳號或遠端服務前</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices">官方文件</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>github-mcp-server</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> <code>--read-only</code>，還有怎麼挑要開的工具</div><div data-field="when"><strong>適用：</strong> 讓助手讀 GitHub 的 PR 和 issue</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/github/github-mcp-server">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>servers</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 官方示範用的伺服器，寫明不適合直接上線</div><div data-field="when"><strong>適用：</strong> 想看 MCP 伺服器怎麼寫</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/modelcontextprotocol/servers">GitHub repo</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="6" align="center" valign="middle" width="80">驗證與審查</th><td><div data-field="entry"><strong>GitHub Actions Secure Use</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 權限給最少、小心外人寫的內容、固定版本</div><div data-field="when"><strong>適用：</strong> 檢查流程要用到金鑰前</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://docs.github.com/en/actions/reference/security/secure-use">官方文件</a></div></td></tr>
<tr><td><div data-field="entry"><strong>Claude Code GitHub Actions</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 怎麼設定、要給哪些權限</div><div data-field="when"><strong>適用：</strong> 在 GitHub 上用 Claude Code 檢查</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://code.claude.com/docs/en/github-actions">官方文件</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>claude-code-action</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 官方範例和可以填的欄位</div><div data-field="when"><strong>適用：</strong> 想從現成範本開始</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/anthropics/claude-code-action">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong>Codex GitHub Action</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 權限、什麼時候啟動、結果在哪裡看</div><div data-field="when"><strong>適用：</strong> 在 GitHub 上用 Codex 檢查</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://learn.chatgpt.com/docs/github-action">OpenAI 官方文件</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>codex-action</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> <code>:read-only</code> 和安全設定</div><div data-field="when"><strong>適用：</strong> 查最新的欄位和範例</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/openai/codex-action">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong>Playwright CLI</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 從終端機開網頁、點按鈕、截圖</div><div data-field="when"><strong>適用：</strong> 改完網頁，確認按鈕還能用</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/microsoft/playwright-cli">GitHub repo</a> · Apache-2.0<br><small>查核：2026-11-19 UTC</small></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">觀察與評估</th><td><div data-field="entry"><strong><code>langfuse</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 每次執行的步驟、用量和分數</div><div data-field="when"><strong>適用：</strong> 想把多次執行放在一起看</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/langfuse/langfuse">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>phoenix</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 怎麼記錄步驟、怎麼打分數</div><div data-field="when"><strong>適用：</strong> 想在本機觀察執行過程</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/Arize-ai/phoenix">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>helicone</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 請求會先經過它，看清楚資料送去哪裡</div><div data-field="when"><strong>適用：</strong> 想記錄每一次模型呼叫</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/Helicone/helicone">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>promptfoo</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 怎麼寫考題、怎麼每次自動跑</div><div data-field="when"><strong>適用：</strong> 比較修改前後有沒有退步</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/promptfoo/promptfoo">GitHub repo</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle" width="80">分享 Skill／plugin</th><td><div data-field="entry"><strong>Claude Code Plugins</strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 外掛的結構、安裝和上架</div><div data-field="when"><strong>適用：</strong> 把 Skill 打包給 Claude Code 使用者</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://code.claude.com/docs/en/plugins/overview">官方文件</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>claude-plugins-official</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 官方管理的外掛目錄</div><div data-field="when"><strong>適用：</strong> 想看正式的範例</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/anthropics/claude-plugins-official">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>superpowers-marketplace</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 一個外掛市集最少要有什麼</div><div data-field="when"><strong>適用：</strong> 想自己整理外掛清單</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/obra/superpowers-marketplace">GitHub repo</a></div></td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">目錄與完整範例</th><td><div data-field="entry"><strong><code>awesome-mcp-servers</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 照分類找，再逐一查來源和權限</div><div data-field="when"><strong>適用：</strong> 官方清單沒有你要的工具時</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/wong2/awesome-mcp-servers">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>superpowers</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> Skill、規則和步驟怎麼搭在一起</div><div data-field="when"><strong>適用：</strong> 做完這一站，想看完整例子</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/obra/superpowers">GitHub repo</a></div></td></tr>
</tbody>
</table>
</div>

找到想用的工具後，先別急著安裝。先確認來源、需要的權限、最近有沒有更新，以及怎麼移除。

<a id="a3-check"></a>

<a id="-track-a-完成檢查"></a>

<a id="b5-check"></a>

## ✅ 路線 B 完成檢查

- [ ] 我能說明兩份同額早餐為什麼都該算，重複匯入同一筆卻不能算。
- [ ] 我還原過備份，核對二月 240 元，也知道怎麼交給別人用。

- [ ] 選做 GitHub 練習時，我看過測試從紅燈變綠燈，也看過修改才決定是否合併。

- 想把整套流程用在工作上，就做[結業專題](../../CAPSTONE.md#track-a-project)「用助手比價」。
- 想讓助手操作網頁，看[選修：操作網頁](../../stages/08-agent-interfaces.md)。
- 想自己寫一個助手，從 [C1](../../stages/03-tool-use-and-hello-agent.md) 開始。
