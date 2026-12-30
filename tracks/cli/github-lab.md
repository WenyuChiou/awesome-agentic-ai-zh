# 選做｜用 GitHub 跟別人一起改

> **繁體中文** | [简体中文](./github-lab.zh-Hans.md) | [English](./github-lab.en.md)

> [← 回到 B5 做完成](A3-cli-production.md) · **路線 B 的選做練習** · [先做買菜清單](shopping-list-lab.md)

<!-- freshness: canonical=tracks/cli/github-lab.md; verified_on=2026-12-30; scope=github-actions; max_age_days=90 -->

家人問「番茄明天就到期了，清單能不能提醒先用掉？」這次就拿這個需求，練習在 GitHub 一起看修改。

這一頁會用到程式和 Git，**跳過也不影響完成路線 B**。

## 📌 學習目標

- 提交前、上傳後，各自動跑一次測試。
- 先看計畫，再讓助手動手。
- 看過差異和檢查結果，由你決定要不要收下修改。

## 🚪 進入條件

- 做完[買菜清單練習](shopping-list-lab.md#save-point)，四項測試都通過。
- 有 GitHub 帳號。第一次用？先看[開源專案入門](../../resources/github-guide.md)。

<details markdown="1">
<summary>要花多久？會收費嗎？</summary>

大約一到兩小時。範例很小，每次檢查通常不到一分鐘。私人專案會用到 GitHub Actions 的免費分鐘數，先到帳號的 Billing 頁看剩多少。請助手做事的部分，照你的方案計算額度。

</details>

<a id="-先認識三個核心詞"></a>
## 🧩 先認識四個核心詞

<div class="reader-core-terms reader-terms-list">
<table align="center">
<thead><tr><th scope="col" nowrap>什麼時候用</th><th scope="col">核心詞</th><th scope="col">白話說法</th><th scope="col">這次怎麼用</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>動手改</th><td><strong>分支（Branch）</strong></td><td>專案的一份分身。在上面改，不會動到正式版 <code>main</code>。</td><td>在 <code>use-soon</code> 加上到期提醒。</td></tr>
<tr><td><strong>合併請求（Pull Request，PR）</strong></td><td>把修改攤開來給人看，同意了才放進正式版本。</td><td>說明改了什麼、怎麼確認。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" nowrap>合併前</th><td><strong>持續整合（Continuous Integration，CI）</strong></td><td>每次有人送出修改，就自動檢查一次。</td><td>用 <strong>GitHub Actions</strong> 跑測試。</td></tr>
<tr><td><strong>審查（Review）</strong></td><td>由人看過差異和檢查結果，再決定要不要收。</td><td>這次由你來看。</td></tr>
</tbody>
</table>
</div>

## 📚 必修閱讀

這份書單搭配選做練習。

1. [GitHub：關於合併請求](https://docs.github.com/en/pull-requests/get-started/about-pull-requests)　知道 PR 頁面上每個分頁在看什麼。
2. [GitHub Actions 安全使用](https://docs.github.com/en/actions/reference/security/secure-use)　先看「只給需要的權限」。

## 🎒 開始前，先準備兩樣

<a id="commit-check"></a>
### 讓 Git 先擋一次

讓 Git 在測試失敗時擋下提交，保留修改。

**① 在 `shopping-list` 新增 `hooks` 資料夾**，裡面建立無副檔名的 `pre-commit`。

```sh
#!/bin/sh
python -m unittest
```

第二行的 `python` 可以換成你平常用的指令。

**② 叫 Git 使用它。**

```bash
git config core.hooksPath hooks
```

macOS 和 Linux 再多跑一行，讓檔案可以執行。

```bash
chmod +x hooks/pre-commit
```

**③ 試試看。** 在 `shopping.py` 最後另起一行，靠左寫 `oops` 再儲存。

`-am` 會一併提交已追蹤檔案的修改和刪除。先用 `git status --short` 確認只改了 `shopping.py`。新的 `hooks` 資料夾下一步才加入。

```bash
git commit -am "Break it"
```

`FAILED (errors=1)` 表示測試失敗，提交應該被擋下。看到 `1 file changed`？可以看下方的排錯說明。

**④ 還原，再提交檢查檔。**

```bash
git restore shopping.py
git add hooks
git commit -m "Check before commit"
```

看到 `OK`，就能提交檢查檔。

<details markdown="1">
<summary>測試沒過，為什麼還是提交成功了？</summary>

- **有錯的版本已經提交了？** 先照下面幾點找出原因，修好檢查檔。再打開 `shopping.py`，刪掉最後一行的 `oops`，按儲存後執行 `git commit -am "Remove oops"`。看到 `OK` 才會提交。接著重做第 ③ 步，這次會被擋下來。
- `oops` 前面有空格？Python 會把它當成上一段的一部分，測試跑不到那裡。把空格刪掉，再做一次第 ③ 步。
- 檔名要是 `pre-commit`，不能多出 `.txt`。
- macOS 和 Linux 看到 `hook was ignored`，代表忘了執行 `chmod`。
- 看到 `python: not found`，把檔案裡的 `python` 改成 `python3`。用 `uv` 裝 Python 的人，改成 `uv run python`。

加上 `--no-verify` 可以跳過這道檢查。別讓助手自動核准含有這個字的指令。等一下的練習 2，會請 GitHub 在每次開 PR 時再跑一次測試。本機漏掉了，那裡還會亮紅燈。

不想再檢查了，就執行 `git config --unset core.hooksPath`。要再開，重跑第 ② 步的第一行。

</details>

<a id="share-check"></a>
### 做一個分享前檢查的 Skill

**① 建立技能檔。** 先照 [B2 的表](A2-cli-workflow.md#cli-5)找到 Skill 資料夾，把缺少的補上。再建 `share-check`，打開後把下文存成 `SKILL.md`。

```markdown
---
name: share-check
description: >-
  要把專案分享給別人前，
  檢查檔案齊不齊、
  有沒有私人資料。
---

只讀，不改檔、不上傳。

1. 讀 README.txt。
   裡面提到的檔案，
   資料夾裡都有嗎？
2. 找找看有沒有密碼、
   電話或地址。
3. 執行
   git status --short
   還有哪些修改沒提交？

每一項都寫出結果，
附上檔名和行號。
有一項沒過或沒查到，
就不能說可以分享。
```

`name` 要和資料夾同名。`description` 說明**什麼時候要用**。

**② 只提交這份 Skill。** 範例用 `.agents/skills/`，請換成你的路徑。

```bash
git add .agents/skills/share-check/SKILL.md
git commit -m "Add share-check skill"
```

接著試試助手能不能找出漏掉的檔案。在 `README.txt` 最後加這一行，存檔就好，先別提交。

```text
換菜單請看 menu.txt。
```

**③ 開新對話，問一句話。** 先不提 Skill 的名字，看它會不會自己用。

```text
這個資料夾
可以分享給家人了嗎？
```

它應該說**還不行**，而且指出兩件事。

- `README.txt` 第 5 行提到 `menu.txt`，但找不到這個檔案。
- `README.txt` 有還沒提交的修改。

**用到 Skill 了嗎？** 看紀錄裡有沒有載入 `share-check` 或讀取 `SKILL.md`。沒紀錄就還不能確定。可以核對路徑和兩行 `---`，再指定 Skill 試試。

**④ 再試一次。** 執行 `git restore README.txt` 後，開新對話重問，三項都該通過。

## 🛠 動手練習

<a id="put-online"></a>
### 練習 1：把專案放上 GitHub

**① 先看一眼要上傳什麼。** 請只分享練習檔，確認沒有密碼、電話或地址。也可以用 [分享前檢查](#share-check) 再看一次。

可以先建一個 **Private** 儲存庫。上傳後，頁面會出現 `shopping.py`。

<details markdown="1">
<summary>建立儲存庫並上傳副本</summary>

**② 建立 GitHub 儲存庫。** 名稱填 `shopping-list`，選 **Private**，其餘留空。建立後選 **HTTPS**，複製結尾是 `.git` 的網址。

**③ 把資料夾送上去。** 把 `你的網址` 換成剛才那個網址。

```bash
git branch -M main
git remote add origin 你的網址
git push -u origin main
```

</details>

<details markdown="1">
<summary>要你登入？照這樣做</summary>

- **跳出瀏覽器**　照畫面登入就好。
- **終端機問 Username 和 Password**　GitHub 不收帳號密碼。建議裝 [GitHub CLI](https://cli.github.com/)，執行 `gh auth login` 照畫面做，再 push 一次。

密碼和金鑰不要貼給助手。

</details>

<a id="cli-10"></a>
### 練習 2：請 GitHub 也跑一次測試

本機檢查管不到別台電腦或網頁上的修改。

**①** 在 GitHub 選 **Add file → Create new file**，填 `.github/workflows/tests.yml`，貼上以下設定。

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

每個 PR 都會跑測試。`contents: read` 只允許讀取，`timeout-minutes` 限時五分鐘。

**② 按 Commit changes**，直接存到 `main`。

**③ 同步到電腦。**

```bash
git pull
```

<a id="plan-first"></a>
### 練習 3：先看計畫，再同意動手

可以[設成唯讀](A1-cli-intro.md#permission-modes)，先看計畫。

```text
食材今天或明天到期，
才在清單上提醒
「先用掉」。不改檔。
請列出測試、要改的檔案
和驗收方法。
```

計畫要涵蓋已過期、今天、明天和後天，只改 `shopping.py` 和 `test_shopping.py`。看不懂的地方可以先問。

<a id="run-the-flow"></a>
### 練習 4：放手讓它做完，再交給你

計畫沒問題，再[開放修改](A1-cli-intro.md#switch-mode)。換了對話的話，記得貼上計畫。

```text
請開分支 use-soon。
先寫測試，確認沒通過
再照計畫改。每改一次
就重測，最多改三次。
全過後做分享前檢查。
列出修改、次數和疑問。
不要提交或上傳。
```

測試應該全過，兩個檔案等你確認。

<details markdown="1">
<summary>核對提醒、還原日期，再提交和上傳</summary>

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

**①** 按 **Compare & pull request**，寫好說明，再按 **Create pull request**。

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

**②** 點 PR 標題下的 `use-soon`。在網頁編輯 `shopping.py`，最後另起一行寫 `oops`，不要縮排，存回同一分支。

本機檢查不會攔下網頁修改。點 PR 的**紅色叉叉**，找 `NameError`。

**③** 刪掉 `oops`，等檢查變回綠燈。

看過它亮紅燈，才知道它抓得到這個錯誤。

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

等助手比較久，還是自己檢查比較久？把兩段時間都記下來，下次就能比較。

<details markdown="1">
<summary>記錄時間和額度</summary>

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

<a id="ai-in-ci"></a>
## 🔎 選做｜讓 AI 也看一次 PR

測試只會抓到考過的題目。可以再請另一個助手讀差異，挑出可疑的地方。它只提供意見，決定的還是你。

最簡單的做法，是另開一個唯讀的新對話，跟[挑錯頁的練習 1](../../stages/review-and-trim.md#review) 一樣。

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

Claude Code 和 Codex 都有官方的 GitHub Action，可以在 PR 上留言。設定方式請看 [Claude Code 官方文件](https://code.claude.com/docs/en/github-actions)或 [Codex 官方文件](https://learn.chatgpt.com/docs/github-action)。用 GitHub Copilot 或 Grok Build 的話，入口在[挑錯頁](../../stages/review-and-trim.md#review)。動手前先確認這幾件事。

- 只在自己的練習專案和自己開的分支測試。別人送來的 PR 可能藏著要助手照做的指令。
- 金鑰存在 GitHub 的 **Secrets**，不寫進檔案、提示詞或紀錄。
- 工作流程只給 `contents: read`。需要留言時，再單獨加上那一項權限。
- 不要用 `pull_request_target` 去下載陌生人的程式來執行。
- 把第三方 Action 固定在完整的 commit SHA。版本標籤可能會被移到別的內容。
- 設定時間上限和每月花費上限。模型費用和 GitHub Actions 分鐘數要分開看。

</details>

<a id="verify-list"></a>
<details markdown="1">
<summary>選做｜改一下食材的到期日，清單會跟著變嗎？</summary>

<p align="center"><img src="../../resources/ui/course/goal.webp" width="26" height="26" align="absmiddle" alt=""> 先算一次 &nbsp; → &nbsp; <img src="../../resources/ui/course/terminal.webp" width="26" height="26" align="absmiddle" alt=""> 請助手跑 &nbsp; → &nbsp; <img src="../../resources/ui/course/check.webp" width="26" height="26" align="absmiddle" alt=""> 對照結果</p>

**換一個日期試試**

**① 先算給自己看。** 奶奶要 3 顆番茄、4 顆蛋。假設今天是 10 月 8 日，蛋一樣過期了。這次把番茄的到期日從 12 日改成 1 日。你覺得要買幾顆？

**② 再讓助手算一次。** 可以在 `shopping-list` 資料夾開個新對話，貼上這段。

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

只看到一段解釋，找不到執行紀錄？目前只能說數字算對了。可以用 [這行指令](shopping-list-lab.md#red-light) 另查原食譜，奶奶這份仍要分開試。

**想自己用 Python 驗算嗎？**

可以在修好的 `shopping-list` 裡新增 `check_recipe.py`，貼上這段，執行 `python check_recipe.py`。程式只改記憶體裡的副本，會依序印出兩份清單。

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

<a id="projects"></a>
## 🎯 精選 Projects

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="CLI 工具與學習資源">
<table align="center">
<thead><tr><th scope="col">分類</th><th scope="col">專案／文件</th><th scope="col">評分</th><th scope="col">用途</th><th scope="col">來源</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">練 Git</th><td><div data-field="entry"><strong><code>learnGitBranching</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 用動畫學 Git，先玩前兩關，有繁體中文</div><div data-field="when"><strong>適用：</strong> 想看懂存檔點和分支</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/pcottle/learnGitBranching">GitHub repo</a></div></td></tr>
<tr><td><div data-field="entry"><strong><code>pre-commit</code></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="read"><strong>先看：</strong> 怎麼把很多道檢查放在一起</div><div data-field="when"><strong>適用：</strong> 每次存檔前都想自動檢查</div></td><td><div data-field="sources"><strong>來源：</strong> <a href="https://github.com/pre-commit/pre-commit">GitHub repo</a></div></td></tr>
</tbody>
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
</table>
</div>

找到想用的工具後，先別急著安裝。先確認來源、需要的權限、最近有沒有更新，以及怎麼移除。

## ✅ 自我檢查

- [ ] 我看過測試從紅燈變綠燈，也知道是哪一行造成的。
- [ ] 我看過修改才決定要不要合併。
- [ ] 別人拿到專案，助手也讀得到同一套規則。

[回到 B5](A3-cli-production.md)，或開始[結業專題](../../CAPSTONE.md#track-a-project)。
