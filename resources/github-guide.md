# 開源專案入門

> **繁體中文** | [简体中文](./github-guide.zh-Hans.md) | [English](./github-guide.en.md)

看懂專案頁，再和別人一起改文件。

<a id="find-a-project"></a>
<a id="-怎麼找現成的開源工具"></a>

## <img class="course-symbol" src="../resources/ui/course/reading.webp" width="28" height="28" align="absmiddle" alt=""> 選修：點開推薦的工具，怎麼看它適不適合我？

**GitHub** 是大家分享程式和教材的網站。看公開專案不用註冊。

打開[首頁](../README.md)，讀 **README** 找出免寫程式的路線。想改教材再分享？先看 [**License**（授權條款）](../README.md#license)。

只想使用工具，可以[回到 Stage 0](../stages/00-foundations.md)。

<a id="share-changes"></a>

## <img class="course-symbol" src="../resources/ui/course/branches.webp" width="28" height="28" align="absmiddle" alt=""> 選修：和別人一起改文件

發現錯字？看看在哪裡可以告訴作者，或自己動手修改。

<div class="reader-core-terms" role="region" tabindex="0" aria-label="GitHub 協作名詞">
<table align="center">
  <thead><tr><th scope="col">先處理什麼</th><th scope="col">正式核心詞</th><th scope="col">白話說法</th><th scope="col">這裡怎麼用</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">看懂專案</th><td><strong>README</strong></td><td>介紹專案的用途和開始使用的方法。</td><td>找免寫程式的路線。</td></tr>
    <tr><td><strong>License</strong></td><td>列出使用、修改和分享作品的條件。</td><td>公開不一定等於開源。</td></tr>
    <tr><td><strong>Issue</strong></td><td>讓大家回報問題或討論建議的地方。</td><td>找找有沒有人提過。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">一起修改</th><td><strong>Branch</strong></td><td>分支讓你另外修改，不會直接改到主線。</td><td>在自己的分支上改錯字。</td></tr>
    <tr><td><strong>Commit</strong></td><td>記下選定的修改、作者、時間、說明和編號。</td><td>按儲存後還要提交。</td></tr>
    <tr><td><strong>Push</strong></td><td>把電腦上的版本紀錄上傳到遠端分支。</td><td>上傳不會自動合併。</td></tr>
    <tr><td><strong>Pull Request（PR）</strong></td><td>請別人看過你的修改，再決定是否接受。</td><td>可以先討論。</td></tr>
    <tr><td><strong>Merge</strong></td><td>把一條分支的修改合進另一條分支。</td><td>例如合進主分支 main。</td></tr>
  </tbody>
</table>
</div>

在 **History（版本歷史）** 找到一筆 Commit，點開看 **Diff（差異）**，就知道哪幾行改了。作者名稱無法證明身分。

![先在電腦開分支（Branch），記下修改（Commit），再上傳（Push）到 GitHub。請人看過修改（PR）才合併（Merge），最後把更新拿回電腦（Pull）。](diagrams/github-change-flow.png)

想繼續查閱，可看 [GitHub 官方入門](https://docs.github.com/en/get-started/using-github/hello-world)、[授權說明](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository)與 [Git 版本歷史](https://git-scm.com/book/en/v2/Git-Basics-Viewing-the-Commit-History)。

### 把改好的文件放上 GitHub

圖上是五個重點，這裡拆成七步。

1. <strong>Branch（分支）</strong>　先建立自己的分支，這樣改錯字時就不會動到 `main`。
2. <strong>修改與儲存</strong>：改好文件，按儲存並檢查。
3. <strong>git add／Staging Area（暫存區）</strong>：選出這次要記錄的修改。
4. <strong>Commit（版本紀錄）</strong>：在電腦留下一筆修改紀錄。
5. <strong>Push（上傳）</strong>：把版本送到 GitHub 的分支。
6. <strong>PR → Review → Merge</strong>：提出修改、檢查，確認後合進 `main`。
7. <strong>Pull（取得更新）</strong>：把 GitHub 的更新帶回電腦。

<details markdown="1">
<summary>想自己試一次？看指令</summary>

先在自己的[練習專案](https://docs.github.com/en/get-started/using-github/hello-world)操作，照 [GitHub 官方的說明](https://docs.github.com/en/get-started/git-basics/set-up-git)裝好 Git 並連上 GitHub。

<strong>Clone（複製專案）</strong>：把檔案與版本歷史下載到電腦，見[官方步驟](https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository)。

<strong>origin</strong> 是這個例子中 GitHub 儲存庫的名稱。先在終端機進入專案資料夾，從 `main` 開始。

```bash
git switch -c docs/my-first-update
```

開好分支後，修改 `README.md` 並儲存，再依序執行：

```bash
git status
git diff
git add README.md
git commit -m "docs: clarify the introduction"
```

如果 Git 要求姓名或信箱，請跳到[設定作者資料](first-python.md#first-commit-author)，展開說明照做。提交成功後，再把分支傳到 GitHub。

```bash
git push -u origin docs/my-first-update
```

到 GitHub 開 PR：來源選 `docs/my-first-update`，目標選 `main`。<strong>Review（審查）</strong>就是檢查修改。自己的練習專案可自行檢查；合作專案依它的核准規則。

PR 合併後，用 `git status` 確認沒有未提交的修改，再執行：

```bash
git switch main
git pull --ff-only
```

沒有別人專案的寫入權限？先 <strong>Fork</strong>，在自己帳號建立副本，見[官方教學](https://docs.github.com/en/get-started/exploring-projects-on-github/contributing-to-a-project)。

</details>

### 看一筆真實修改

看本專案的截圖，照紅框編號找位置。手機可開原圖放大。

**1. Commit：一筆修改紀錄。** [Commit 原頁](https://github.com/WenyuChiou/awesome-agentic-ai-zh/commit/2956dc0b4960f6fecf5d3ab00f8b89bacc886e18)

![Commit：一筆修改紀錄](diagrams/github-commit-example.png)

- <strong>① 版本編號（SHA）</strong>：找回這一筆版本。
- <strong>② 作者與撰寫時間</strong>：作者欄記下的名字與日期。
- <strong>③ 修改說明（Message）</strong>：這次改了什麼。
- <strong>④ 分支（Branch）</strong>：這裡顯示 main 分支。
- <strong>⑤ 變更檔案數</strong>：這筆改了 10 個檔案。
- <strong>⑥ 前後差異（Diff）</strong>：綠色＋是新增的文字。

**2. PR：請人檢查修改。** [PR #343 原頁](https://github.com/WenyuChiou/awesome-agentic-ai-zh/pull/343)

![PR：請人檢查修改](diagrams/github-pr-example.png)

- <strong>① PR 標題與編號</strong>：這個修改提案的編號。
- <strong>② 來源分支（from）</strong>：修改從這條分支來。
- <strong>③ 目標分支（into）</strong>：修改要合進 main。
- <strong>④ 討論、版本、檢查、差異</strong>　切換分頁，看看大家討論了什麼、提交了哪些修改、檢查有沒有通過，以及檔案改了哪幾行。
- <strong>⑤ 已合併（Merged）</strong>　紫色的 Merged 表示這次修改已經合併到目標分支。

**3. Issue：提出問題。** [Issue #314 原頁](https://github.com/WenyuChiou/awesome-agentic-ai-zh/issues/314)

![Issue：提出問題](diagrams/github-issue-example.png)

- <strong>① 問題標題與編號</strong>：用一句話說出問題。
- <strong>② 狀態（Closed）</strong>：已結束追蹤，不一定修好了。
- <strong>③ 問題描述</strong>：做了什麼？發生什麼？
- <strong>④ 受影響的檔案</strong>：指出出問題的檔案。

<details markdown="1">
<summary>再認識幾個小差別</summary>

- <strong>作者（Author）</strong>是修改的作者；<strong>提交者（Committer）</strong>是記錄版本的人，兩者可能不同。
- Commit 時間不是 Push 上傳時間。
- 紅框是教學標記；Diff 的紅色減號才表示刪除。
- Checks 看自動檢查；Conversation 看討論；Files changed 看差異。
- PR 編號與 Commit 的版本編號是不同的東西。

</details>

<a id="learning-resources"></a>

<a id="-精選學習資源"></a>

## <img class="course-symbol" src="../resources/ui/course/reading.webp" width="28" height="28" align="absmiddle" alt=""> 精選學習資源

星星表示建議閱讀順序。⭐⭐⭐⭐⭐ 必讀、⭐⭐⭐⭐ 推薦、⭐⭐⭐ 備查。

<table align="center">
  <thead><tr><th scope="col">主題</th><th scope="col">資源</th><th scope="col">適合誰</th><th scope="col">推薦度</th><th scope="col">為什麼推薦／備註</th></tr></thead>
<tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Git</th><td><a href="https://git-scm.com/book/en/v2">Pro Git book</a></td><td>想完整理解 Git</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>免費的官方完整參考書。</td></tr>
    <tr><td><a href="https://www.atlassian.com/git/tutorials">Atlassian Git Tutorials</a></td><td>想用圖看懂 branch、merge 與做事順序</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>用圖解說明常見工作流程。</td></tr>
    <tr><td><a href="https://git-scm.com/book/en/v2/Git-Basics-Undoing-Things">Pro Git — Undoing Things</a></td><td>Git 操作出錯，想安全復原</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>先說明哪些操作會丟失資料，再教你如何復原。</td></tr>
    <tr><td><a href="https://github.com/k88hudson/git-flight-rules">git-flight-rules</a></td><td>基本方法不夠，想查更多問題</td><td align="center" valign="middle">⭐⭐⭐</td><td>收錄較多 Git 問題與處理方式。</td></tr>
  </tbody>
</table>

<small>學習資源查核：2026-08-27 UTC</small>

<a id="下一步"></a>
## 🚀 下一步

想自己查資料？試試[用 Python 查 GitHub 帳號的追蹤者人數](first-python.md#first-local-exercise)。也可以[回到 Stage 0](../stages/00-foundations.md)，或到 [C1](../stages/03-tool-use-and-hello-agent.md) 看助手怎麼使用天氣工具。
