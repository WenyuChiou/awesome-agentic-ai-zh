# Stage 0 — 開始使用 AI Agent 前，你需要知道的事

> **繁體中文** | [简体中文](./00-foundations.zh-Hans.md) | [English](./00-foundations.en.md)

<a id="stage-0--基礎準備foundations"></a>

<div class="aaz-stage-start" markdown="1">

請助手算三餐花了多少錢，它卻要連你的銀行帳戶。你會同意嗎？

先想三件事。它需要哪些資料？你允許它做什麼？怎麼知道它算對了？打開手機裡的助手，用三筆虛構的餐費試試。

<div class="aaz-start-actions">
<a class="aaz-primary" href="#expense-practice">用三筆餐費試試</a>
</div>
</div>

<a id="何時可以跳過這個階段"></a>

## 我該從哪裡開始？

- 想先試試現成的助手？[把一則訊息整理成提醒草稿](../branches/for-everyday-users.md#reminder-practice)。
- 想找現成的開源工具？[先看怎麼找使用說明](#find-a-project)。
- 想用電腦跑程式？[認識開發工具](#developer-tools) 或[直接執行範例](#first-local-exercise)。
- 想先了解 AI 怎麼回答？到 [Stage 1](01-llm-basics.md) 認識語言模型。

<a id="-學習目標"></a>

## <img class="course-symbol" src="../resources/ui/course/goal.webp" width="28" height="28" alt=""> 學習目標

- 說清楚你想請 AI 做什麼。
- 用三筆支出，檢查新增、修改和刪除後的總額。
- 看懂助手想讀取哪些資料，判斷要不要同意。
- 留一份原始明細，方便改錯時還原。

<a id="-核心名詞"></a>

## <img class="course-symbol" src="../resources/ui/course/key.webp" width="28" height="28" alt=""> 核心名詞

- **提示詞（Prompt）** 是你給 AI 的要求，例如「幫我列出今天的支出」。
- **測試資料** 是拿來試用的例子。這次用三筆虛構的餐費就夠了。
- **權限** 決定助手可以看什麼、做什麼，例如讀取你選的檔案。
- **備份** 是另外留一份原本的資料。改錯時，可以用這份資料還原。

<a id="expense-practice"></a>
<a id="-動手練習做一個記帳本"></a>

## <img class="course-symbol" src="../resources/ui/course/tools.webp" width="28" height="28" alt=""> 動手練習：核對三筆餐費

打開平常用的 AI 助手，開一個新對話，貼上這段話。

```text
請幫我做個記帳本。
我想新增、修改和刪除支出。
每次都列出明細和今天的總額。

先記三筆：
早餐 80 元
午餐 120 元
晚餐 150 元

如果不能直接試用，
就在這裡用表格記帳。
只用我提供的資料，
不要連接其他帳號。
```

看到記帳本或表格就可以開始。若只看到程式碼，請回覆「先在對話裡用表格列出三筆支出和總額」。

### 怎麼知道它算對了？

先確認三筆加起來是 350 元。把原始明細複製到筆記裡，留一份備份。

每改一次都核對總額。用表格練習的話，把下面的要求一句句貼回同一個對話。

<div align="center" markdown="1">

| 試試看 | 總額 |
|:---|---:|
| 確認三筆餐費都在 | 350 元 |
| 把午餐從 120 元改成 130 元 | 360 元 |
| 刪掉晚餐那一筆 | 210 元 |

</div>

總額不對？先數一數還剩幾筆。改完午餐應該還是三筆。如果新舊金額都在，跟助手說「午餐只留 130 元那筆，請重算」。

### 要讓助手讀取我的檔案嗎？

三筆餐費已經夠了。如果助手要連接銀行帳戶或讀取整個資料夾，請拒絕。練習時也不用上傳真實帳單。

想把明細存成檔案？可以請助手「把剩下兩筆整理成試算表能開啟的檔案」。如果有下載選項，看看檔案存在哪個資料夾，再打開核對總額。

<details markdown="1">
<summary>下載後，檔名最後幾個字母代表什麼？</summary>

- **CSV（Comma-Separated Values，逗號分隔值）** 可用試算表開啟，適合核對每筆支出。
- **HTML（HyperText Markup Language，超文字標記語言）** 用來製作網頁，瀏覽器能顯示內容。
- **PDF（Portable Document Format，可攜式文件格式）** 能保留報表的版面。
- **Markdown** 用純文字標出標題和清單，常見的副檔名是 `.md`。

</details>

<a id="-完成檢查"></a>

## <img class="course-symbol" src="../resources/ui/course/check.webp" width="28" height="28" alt=""> 完成檢查

- [ ] 刪掉晚餐後，只剩早餐和午餐，合計 210 元。
- [ ] 我知道這次練習為什麼不必連接銀行帳戶。
- [ ] 如果助手改錯了，我知道去哪裡找原本的明細。

只用 App 的話，做到這裡就可以往下學了。到 [Stage 1](01-llm-basics.md) 看看，三個人只有兩個回覆，助手能確定開會時間嗎？

下面三段按需要選讀。也可以直接看[精選學習資源](#learning-resources)。

[看懂專案頁](#find-a-project) · [練習寫程式](#developer-tools) · [一起改文件](#share-changes)

<a id="find-a-project"></a>
<a id="-怎麼找現成的開源工具"></a>

## <img class="course-symbol" src="../resources/ui/course/reading.webp" width="28" height="28" alt=""> 選修：點開推薦的工具，怎麼看它適不適合我？

後面各章會推薦開源工具。點進去，常會看到一頁檔案清單。這是 **GitHub** 上的專案頁，大家在這裡分享程式、教材和工具。

拿[這份教材的首頁](../README.md) 試試。只想用現成的助手，先看第一項就好。

1. **README** 是專案說明。找到「我該從哪裡開始？」，看看哪條路線不用寫程式。
2. **License（授權條款）** 說明你能怎麼使用、修改和分享作品。公開看得到的程式不一定是開源的。[看看這份教材的授權](../README.md#license)。

<a id="developer-tools"></a>

## <img class="course-symbol" src="../resources/ui/course/terminal.webp" width="28" height="28" alt=""> 選修：在電腦上執行程式

想自己做助手，可以先練習讓程式查資料。Stage 3 會用天氣當例子。這裡先查一個公開的 GitHub 帳號有幾位追蹤者，看看程式拿到什麼、存在哪裡。

<a id="開發工具與協作名詞"></a>

### 執行範例會用到什麼？

熟悉這些工具，可以[直接跑範例](#first-local-exercise)。其餘名詞遇到再查。

<div class="reader-core-terms" role="region" tabindex="0" aria-label="基礎核心名詞">
<table align="center">
  <thead><tr><th scope="col">分類</th><th scope="col">名詞</th><th scope="col">白話解釋</th><th scope="col">本章用途或界線</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">程式與執行</th><td><strong>Python</strong></td><td>程式語言；用它寫出指令，再執行程式。</td><td>程式練習用 Python 取得資料。</td></tr>
    <tr><td><strong>Terminal（終端機）</strong></td><td>讓你輸入和查看文字指令的視窗。</td><td>在這裡執行程式練習。</td></tr>
    <tr><td><strong>CLI（Command-Line Interface，命令列介面）</strong></td><td>用文字指令與程式互動的介面。</td><td>例如輸入 Python 指令。</td></tr>
    <tr><td><strong>Shell（指令解讀器）</strong></td><td>解讀並執行輸入的指令，例如 PowerShell 或 Bash。</td><td>它通常在終端機中運作。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">資料與介面</th><td><strong>API（Application Programming Interface，應用程式介面）</strong></td><td>讓程式依規則與另一個程式或服務互動的介面。</td><td>不只用於網站。</td></tr>
    <tr><td><strong>JSON（JavaScript Object Notation）</strong></td><td>以文字表示結構化資料的格式。</td><td>程式練習讀取 API 回傳的資料；不是程式腳本。</td></tr>
    <tr><td><strong>YAML（YAML Ain’t Markup Language）</strong></td><td>另一種文字資料格式，常用於設定。</td><td>縮排有意義；不是程式腳本。</td></tr>
    <tr><td><strong>API token</strong></td><td>讓程式證明身分的秘密憑證，像一把鑰匙。</td><td>不要公開或上傳；程式練習不需要。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">平台與專案</th><td><strong>GitHub</strong></td><td>分享程式碼、工具、教材與線上資源的平台，許多開源專案在這裡協作。</td><td>公開不代表一定是開源；要查看授權。</td></tr>
    <tr><td><strong>Git</strong></td><td>記錄檔案版本的工具，可以在自己的電腦上使用。</td><td>Git 與 GitHub 是不同的東西。</td></tr>
    <tr><td><strong>Repository（Repo）</strong></td><td>儲存庫用來保存專案的檔案和版本紀錄。</td><td>你正在讀的這份教材就放在一個 repository 裡。</td></tr>
  </tbody>
</table>
</div>

<a id="first-local-exercise"></a>

<a id="-動手練習做一個-github-資料小工具"></a>

## <img class="course-symbol" src="../resources/ui/course/tools.webp" width="28" height="28" alt=""> 動手練習：做一個 GitHub 資料小工具

用程式查 `torvalds` 的追蹤者人數，存進 `result.txt`，再用 Git 保存版本。全程在自己的電腦上操作，不用註冊、付費或上傳檔案。

安裝 [Python](https://www.python.org/downloads/) 和 [Git](https://git-scm.com/install/)。用 `python --version` 和 `git --version` 檢查。若只找得到 `python3`，這一題就把 `python` 改成 `python3`。

**Commit** 是一筆留在電腦上的版本紀錄。下次改了程式，就有上一版可以比對。

先看[專案歷史](https://github.com/WenyuChiou/awesome-agentic-ai-zh/commits/main/)，找一筆 commit 的作者、時間和修改內容。等一下你也會留下一筆紀錄。

### 1. 建立程式

建立一個新資料夾，並把下面內容存成 `github_profile.py`：

```python
import json
import sys
from pathlib import Path
from urllib.request import Request, urlopen

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

url = "https://api.github.com/users/torvalds"
request = Request(url, headers={"User-Agent": "stage-0-practice"})

with urlopen(request, timeout=10) as response:
    profile = json.load(response)

result = f"{profile['login']} 有 {profile['followers']} 位追蹤者"
print(result)
Path("result.txt").write_text(result + "\n", encoding="utf-8")
```

GitHub 回傳一份 JSON 資料。程式讀取 `login`（帳號）和 `followers`（追蹤者人數）。

### 2. 執行程式

在終端機進入該資料夾，執行：

```bash
python github_profile.py
```

畫面和 `result.txt` 會顯示帳號與追蹤者數。人數會變動。

### 3. 用 Git 保存成果

```bash
git init
git add github_profile.py result.txt
git commit -m "Add GitHub profile checker"
```

<a id="first-commit-author"></a>

<details markdown="1">
<summary>如果 Git 顯示 <code>Author identity unknown</code></summary>

在剛才提交失敗的 Git 專案裡執行下面兩行。把範例姓名與信箱換成你自己的資料。這兩行只設定這個專案。

Git 會把這個信箱寫進提交紀錄。推送到公開存放庫後，其他人也能查到。想保留私人信箱，可以在 GitHub 的 Settings → Emails 找到自己的 `noreply` 地址，填在下一段指令裡。 [GitHub 信箱設定說明](https://docs.github.com/en/account-and-profile/how-tos/email-preferences/setting-your-commit-email-address)

```bash
git config --local user.name "Lin"
git config --local user.email "lin@example.com"
```

回到剛才出錯的步驟，再執行一次同一行 `git commit`。

</details>

提交成功後，執行 `git log -1 --oneline`。你會看到短版編號和剛寫的提交說明。

<a id="program-check"></a>

### 程式練習完成檢查

- [ ] 終端機顯示 GitHub 帳號與追蹤者數量。
- [ ] `result.txt` 有相同的結果。
- [ ] `git log --oneline` 顯示剛才的 commit。
- [ ] 程式與 commit 裡沒有密碼或 API token。

畫面上的人數和檔案裡的一樣嗎？如果不同，先確認你開的是剛才執行程式的資料夾。

<details markdown="1">
<summary>程式練習要準備什麼？</summary>

**時間**：完全不熟時預留 1–2 週，約 5–15 小時；已經會其中幾項，只補不熟的部分即可。

**環境**：準備仍受支援的 Python 3、Git、文字編輯器與終端機。終端機就是輸入文字指令的視窗。Windows 可使用 PowerShell；macOS 或 Linux 可使用系統終端機。

先確認工具可以執行：

```bash
python --version
git --version
```

想參加開源專案時，再練習複製專案（clone）、開分支（branch）和上傳（push）。兩個人改了同一行，Git 可能會請你決定要保留哪些內容。這叫**合併衝突（merge conflict）**。

</details>

<details markdown="1">
<summary>展開 Python、Git、命令列與 YAML／JSON 補充練習</summary>

只做你還不熟的項目：

1. **Python**：把程式練習網址中的 `torvalds` 換成自己的 GitHub 帳號或其他公開帳號，確認程式仍能讀出 `login` 與 `followers`。
2. **Git** 練習。開一條新分支（branch），修改輸出文字，再提交一次（commit）。把自己的遠端儲存庫設為 `origin`，第一次上傳這條分支時用 `git push -u origin HEAD`。
3. **命令列**：建立 `src`、`tests`、`docs` 三個資料夾，從不同路徑執行程式練習，並找出 `result.txt` 實際寫到哪裡。
4. **JSON**：把 API 回應存成檔案，找出 `name`、`public_repos` 與 `followers` 三個欄位。
5. **YAML**　在設定檔裡分三行寫下 `username: Xiaomei`、`output_file: notes.txt` 和 `send_reminder: false`。前兩個值是文字，叫做字串。第三個值是布林值，只能填 `true` 或 `false`。縮排請用空格，別用 Tab。

遇到錯誤時，先讀最後一行錯誤訊息，再確認目前資料夾、檔名與 Python 版本。一次只改一件事，才知道哪個修改有效。

</details>

<details markdown="1">
<summary>展開選修：安全地體驗 GitHub API 驗證</summary>

程式練習不需要 token。Token 是一串讓 GitHub 認出你的秘密文字。只有想理解「登入後的 API」時才做這一題。

1. 依 [GitHub 官方說明](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens) 建立 fine-grained personal access token。Fine-grained 表示你可以只開需要的權限。
2. 使用最短的有效期限，不加入額外權限。`GET /user` 對 fine-grained token 不要求任何權限。
3. 把 token 放進環境變數 `GITHUB_TOKEN`。環境變數是電腦暫時保管資料、讓程式讀取的位置。不要把 token 寫進 Python、Markdown、截圖、終端機歷史或 Git commit。
4. 呼叫 `https://api.github.com/user` 兩次。第一次不帶 token，應看到 `401`，意思是尚未登入。第二次帶 token，應看到 `200`，意思是 GitHub 接受了請求。
5. 練習結束後，回到 GitHub 設定頁撤銷 token，並清除環境變數。

Bash 可以這樣避免把輸入顯示在畫面上：

```bash
read -s GITHUB_TOKEN && export GITHUB_TOKEN
curl -sS -o /dev/null -w "No token: %{http_code}\n" \
  -H "Accept: application/vnd.github+json" \
  https://api.github.com/user
curl -sS -o /dev/null -w "With token: %{http_code}\n" \
  -H "Authorization: Bearer $GITHUB_TOKEN" \
  -H "Accept: application/vnd.github+json" \
  https://api.github.com/user
unset GITHUB_TOKEN
```

PowerShell 7.1 以上可以這樣做：

```powershell
$env:GITHUB_TOKEN = Read-Host -MaskInput "Paste token"
$withoutToken = Invoke-WebRequest -Uri https://api.github.com/user `
  -Headers @{ Accept = "application/vnd.github+json" } `
  -SkipHttpErrorCheck
$withToken = Invoke-WebRequest -Uri https://api.github.com/user -Headers @{
  Authorization = "Bearer $env:GITHUB_TOKEN"
  Accept = "application/vnd.github+json"
} -SkipHttpErrorCheck
"No token: $($withoutToken.StatusCode)"
"With token: $($withToken.StatusCode)"
Remove-Item Env:GITHUB_TOKEN
```

Token 就像程式使用的臨時鑰匙。拿到它的人可能以你的身分操作，所以權限越少、期限越短越安全。

</details>

<details markdown="1">
<summary>展開名詞與 Agent 全景補充</summary>

- **CLI（命令列介面）**：在終端機輸入文字指令來操作電腦。
- **API（應用程式介面）**：讓兩個程式用固定規則交換資料的入口。
- **JSON／YAML**：用文字保存結構化資料的兩種格式；JSON 常見於 API，YAML 常見於設定檔。
- **Git**：記錄檔案版本的工具；commit 是一次有說明的版本快照。

看到其他不懂的詞，先查 [術語表](../resources/glossary.md)。想知道 agent 為什麼可能出現在終端機、聊天軟體或裝置上，再看 [Agent 全景地圖](../resources/agent-paradigms.md)。這兩份都不是開始程式練習前的必讀內容。

</details>

<a id="share-changes"></a>

## <img class="course-symbol" src="../resources/ui/course/branches.webp" width="28" height="28" alt=""> 選修：和別人一起改文件

假設你在這份教材裡發現一個錯字。只想告訴作者，可以在專案的 **Issue** 留言。想自己改好交給作者看，才需要下面的協作步驟。

<details markdown="1">
<summary>專案頁和協作常用的名詞</summary>

<div class="reader-core-terms" role="region" tabindex="0" aria-label="專案頁和協作常用的名詞">
<table align="center">
  <thead><tr><th scope="col">分類</th><th scope="col">名詞</th><th scope="col">白話解釋</th><th scope="col">本章用途或界線</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">認識專案</th><td><strong>README</strong></td><td>專案的介紹文件，通常說明用途和如何開始。</td><td>先讀它，找到學習入口。</td></tr>
    <tr><td><strong>License</strong></td><td>授權文件，說明別人可以如何使用、修改或分享作品。</td><td>是否開源與使用條件要看實際授權。</td></tr>
    <tr><td><strong>Issue</strong></td><td>專案中用來討論問題、建議或待辦事項的頁面。</td><td>先觀察，不必發表。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">修改與協作</th><td><strong>Branch</strong></td><td>你可以在自己的分支上修改檔案，不會影響大家共用的主分支（通常叫 <strong>main</strong>）。</td><td>例如，先在自己的分支上改錯字。</td></tr>
    <tr><td><strong>Commit</strong></td><td>像替專案拍一張有說明的快照，保存選定的修改與作者、時間、說明、識別碼（hash）。</td><td>編輯器的儲存不等於 commit；歷史可以分支。</td></tr>
    <tr><td><strong>Push</strong></td><td>把本機的版本紀錄上傳到 GitHub 的對應分支。</td><td>上傳到自己的分支，main 不會跟著改。</td></tr>
    <tr><td><strong>Pull Request（PR）</strong></td><td>提出一組修改，讓其他人檢查並討論是否接受。</td><td>提出 PR 不代表修改已合併。</td></tr>
    <tr><td><strong>Merge</strong></td><td>把一個分支上的修改合併到另一個分支。</td><td>等大家看過並同意修改，再合併到 main。</td></tr>
  </tbody>
</table>
</div>

**History（版本歷史）** 記錄專案有哪些版本，也能看出分支從哪裡分開。點開一筆 Commit，看 **Diff（差異）** 就知道哪幾行變了。作者、時間、說明和識別碼能幫你找回這筆修改。光看作者名稱，無法確認本人的身分。

</details>

![Git 與 GitHub 的修改流程：Branch 和 Commit 在本機保存修改，Push 上傳，PR 請人檢查，Merge 合併；每筆 Commit 留下可追查的紀錄。](../resources/diagrams/github-change-flow.png)

想繼續查閱，可看 [GitHub 官方入門](https://docs.github.com/en/get-started/using-github/hello-world)、[授權說明](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository)與 [Git 版本歷史](https://git-scm.com/book/en/v2/Git-Basics-Viewing-the-Commit-History)。

### 把改好的文件放上 GitHub

例如你改好了文件裡的一個錯字，要怎麼請大家一起看？

1. <strong>Branch（分支）</strong>　先建立自己的分支，這樣改錯字時就不會動到 `main`。
2. <strong>修改與存檔</strong>：改好文件，存檔並檢查。
3. <strong>git add／Staging Area（暫存區）</strong>：選出這次要記錄的修改。
4. <strong>Commit（版本紀錄）</strong>：在電腦留下一筆修改紀錄。
5. <strong>Push（上傳）</strong>：把版本送到 GitHub 的分支。
6. <strong>PR → Review → Merge</strong>：提出修改、檢查，確認後合進 `main`。
7. <strong>Pull（取得更新）</strong>：把 GitHub 的更新帶回電腦。

<details markdown="1">
<summary>想自己試一次？看指令</summary>

先在自己的[練習專案](https://docs.github.com/en/get-started/using-github/hello-world)操作，照[設定指南](https://docs.github.com/en/get-started/git-basics/set-up-git)裝好 Git 並連上 GitHub。

<strong>Clone（複製專案）</strong>：把檔案與版本歷史下載到電腦，見[官方步驟](https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository)。

<strong>origin</strong> 是這個例子中 GitHub 儲存庫的名稱。先在終端機進入專案資料夾，從 `main` 開始。

```bash
git switch -c docs/my-first-update
```

開好分支後，修改 `README.md` 並存檔，再依序執行：

```bash
git status
git diff
git add README.md
git commit -m "docs: clarify the introduction"
```

如果 Git 要求姓名或信箱，請跳到[設定作者資料](#first-commit-author)，展開說明照做。提交成功後，再把分支傳到 GitHub。

```bash
git push -u origin docs/my-first-update
```

到 GitHub 開 PR：來源選 `docs/my-first-update`，目標選 `main`。<strong>Review（審查）</strong>就是檢查修改。自己的練習專案可自行檢查；合作專案依它的批准規則。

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

![Commit：一筆修改紀錄](../resources/diagrams/github-commit-example.png)

- <strong>① 版本編號（SHA）</strong>：找回這一筆版本。
- <strong>② 作者與撰寫時間</strong>：作者欄記下的名字與日期。
- <strong>③ 修改說明（Message）</strong>：這次改了什麼。
- <strong>④ 分支（Branch）</strong>：這裡顯示 main 分支。
- <strong>⑤ 變更檔案數</strong>：這筆改了 10 個檔案。
- <strong>⑥ 前後差異（Diff）</strong>：綠色＋是新增的文字。

**2. PR：請人檢查修改。** [PR #343 原頁](https://github.com/WenyuChiou/awesome-agentic-ai-zh/pull/343)

![PR：請人檢查修改](../resources/diagrams/github-pr-example.png)

- <strong>① PR 標題與編號</strong>：這個修改提案的編號。
- <strong>② 來源分支（from）</strong>：修改從這條分支來。
- <strong>③ 目標分支（into）</strong>：修改要合進 main。
- <strong>④ 討論、版本、檢查、差異</strong>　切換分頁，看看大家討論了什麼、提交了哪些修改、檢查有沒有通過，以及檔案改了哪幾行。
- <strong>⑤ 已合併（Merged）</strong>　紫色的 Merged 表示這次修改已經合併到目標分支。

**3. Issue：提出問題。** [Issue #314 原頁](https://github.com/WenyuChiou/awesome-agentic-ai-zh/issues/314)

![Issue：提出問題](../resources/diagrams/github-issue-example.png)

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

## <img class="course-symbol" src="../resources/ui/course/reading.webp" width="28" height="28" alt=""> 精選學習資源

這 18 份資源都可以選讀。想補哪個主題，就從那一組挑一份來看。

`推薦度` 告訴你先看哪一份，和 GitHub 上的人氣無關。⭐⭐⭐⭐⭐ 留給做練習時一定會用到的教材。下表都是補充資料，建議先看 ⭐⭐⭐⭐（強烈推薦），有需要再查 ⭐⭐⭐（參考資料）。

<table align="center">
  <thead><tr><th scope="col">主題</th><th scope="col">資源</th><th scope="col">適合誰</th><th scope="col">推薦度</th><th scope="col">為什麼推薦／備註</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">Python</th><td><a href="https://github.com/ehmatthes/pcc_3e">Python Crash Course</a></td><td>想跟著一本書從頭練習</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>程式碼免費；完整教材需購買書本。</td></tr>
    <tr><td><a href="https://realpython.com/">Real Python</a></td><td>學過一點，想查一個問題</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>文章按主題分開，遇到問題時容易查找。</td></tr>
    <tr><td><a href="https://www.youtube.com/c/Coreyms">Corey Schafer YouTube</a></td><td>喜歡看英文影片</td><td align="center" valign="middle">⭐⭐⭐</td><td>用影片從基礎語法帶到實際應用。</td></tr>
    <tr><td><a href="https://www.boot.dev/">Boot.dev</a></td><td>喜歡一邊操作一邊學</td><td align="center" valign="middle">⭐⭐⭐</td><td>部分內容免費；完整後端路線需付費。</td></tr>
    <tr><td><a href="https://docs.python.org/zh-tw/3/tutorial/">Python 官方繁體中文教學</a></td><td>做完第一次練習，想查正確語法</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>官方參考資料；它預期你已懂一點程式設計。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Git</th><td><a href="https://git-scm.com/book/en/v2">Pro Git book</a></td><td>想完整理解 Git</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>免費的官方完整參考書。</td></tr>
    <tr><td><a href="https://www.atlassian.com/git/tutorials">Atlassian Git Tutorials</a></td><td>想用圖看懂 branch、merge 與做事順序</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>用圖解說明常見工作流程。</td></tr>
    <tr><td><a href="https://git-scm.com/book/en/v2/Git-Basics-Undoing-Things">Pro Git — Undoing Things</a></td><td>Git 操作出錯，想安全復原</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>先說明哪些操作會丟失資料，再教你如何復原。</td></tr>
    <tr><td><a href="https://github.com/k88hudson/git-flight-rules">git-flight-rules</a></td><td>基本方法不夠，想查更多問題</td><td align="center" valign="middle">⭐⭐⭐</td><td>收錄較多 Git 問題與處理方式。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">CLI／Shell</th><td><a href="https://github.com/jlevy/the-art-of-command-line">The Art of Command Line</a></td><td>想有順序地學命令列</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>從新手指令一路介紹到較進階的操作。</td></tr>
    <tr><td><a href="https://learn.microsoft.com/en-us/training/modules/introduction-to-powershell/">Microsoft Learn — PowerShell</a></td><td>使用 Windows，想從第一步開始</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>Microsoft 官方的 PowerShell 入門教材。</td></tr>
    <tr><td><a href="https://github.com/tldr-pages/tldr">tldr pages</a></td><td>只想先看一個指令怎麼用</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>用短小、可複製的例子解釋常用指令。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">REST API</th><td><a href="https://developer.mozilla.org/en-US/docs/Web/HTTP">MDN — HTTP</a></td><td>想知道 API 背後怎麼傳資料</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>Mozilla 維護的 HTTP 參考資料。</td></tr>
    <tr><td><a href="https://learning.postman.com/">Postman Learning Center</a></td><td>想用圖形介面試 API</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>不必先寫程式，也能看到送出與收到的資料。</td></tr>
    <tr><td><a href="https://github.com/httpie/cli">HTTPie</a></td><td>想從命令列呼叫 API</td><td align="center" valign="middle">⭐⭐⭐</td><td>指令通常比原始 curl 寫法容易閱讀。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">YAML／JSON</th><td><a href="https://yaml.org/">YAML 官網</a></td><td>需要查 YAML 的正確寫法</td><td align="center" valign="middle">⭐⭐⭐</td><td>語法與正式規格的官方入口。</td></tr>
    <tr><td><a href="https://www.json.org/json-en.html">JSON 介紹</a></td><td>第一次接觸 JSON</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>用短例子說明 JSON 怎麼裝資料。</td></tr>
    <tr><td><a href="https://github.com/jqlang/jq">jq</a></td><td>想從命令列整理 JSON</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>可以篩選與整理 API 傳回的資料。</td></tr>
  </tbody>
</table>

<small>學習資源與 GitHub 驗證指引查核：2026-08-27 UTC</small>

## 下一步

記帳本能照著規則加總。換成三個人的留言，怎麼找出大家都有空的時間？到 [Stage 1](01-llm-basics.md) 試試看。
