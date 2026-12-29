# 第一次用 Python 查 GitHub 的公開資料

> **繁體中文** | [简体中文](./first-python.zh-Hans.md) | [English](./first-python.en.md)

<a id="developer-tools"></a>

<a id="選修在電腦上執行程式"></a><a id="-選修在電腦上執行程式"></a>
## <img class="course-symbol" src="../resources/ui/course/terminal.webp" width="28" height="28" align="absmiddle" alt=""> 開發前準備：在電腦上執行程式

**GitHub** 上的追蹤者人數會變動。試著讓 **Python** 查一次，把結果存成檔案，再對照螢幕和檔案裡的數字。

查詢時需要連上網路。這個練習不用註冊、付費或上傳檔案。只想用現成的助手，可以[回到 Stage 0](../stages/00-foundations.md)。

<a id="開發工具與協作名詞"></a>

### 執行範例會用到什麼？

熟悉這些工具，可以[直接跑範例](#first-local-exercise)。其餘名詞遇到再查。

<div class="reader-core-terms" role="region" tabindex="0" aria-label="基礎核心名詞">
<table align="center">
  <thead><tr><th scope="col">分類</th><th scope="col">名詞</th><th scope="col">白話解釋</th><th scope="col">在這一頁怎麼用</th></tr></thead>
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

## <img class="course-symbol" src="../resources/ui/course/tools.webp" width="28" height="28" align="absmiddle" alt=""> 動手練習：做一個 GitHub 資料小工具

用程式查公開帳號 `torvalds` 有幾位追蹤者，存進 `result.txt`，再用 Git 保存版本。查詢時不用 API token。

先打開終端機。Windows 在開始功能表搜尋「PowerShell」，macOS 用 Spotlight 搜尋「終端機」。輸入 `python --version` 和 `git --version`，看工具裝好了沒。若只有 `python3`，就用它代替 `python`。

缺少 Python？照[設定指南的步驟 2](setup-guide.md#install-python) 用 `uv` 安裝，做完就可以回來。也可以從 [Python 官網](https://www.python.org/downloads/)安裝。第 3 步會用到 [Git](https://git-scm.com/install/)。

**Commit** 是一筆留在電腦上的版本紀錄。下次改了程式，就有上一版可以比對。

### 1. 建立程式

建立一個新資料夾。用文字編輯器（例如 VS Code）貼上下面內容，存進資料夾。檔名打 `github_profile.py`，別加 `.txt`。

```python
import json
import sys
from pathlib import Path
from urllib.request import Request, urlopen

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

url = "https://api.github.com/users/torvalds"
request = Request(url, headers={"User-Agent": "first-python-practice"})

with urlopen(request, timeout=10) as response:
    profile = json.load(response)

result = f"{profile['login']} 有 {profile['followers']} 位追蹤者"
print(result)
Path("result.txt").write_text(result + "\n", encoding="utf-8")
```

GitHub 回傳一份 JSON 資料。程式讀取 `login`（帳號）和 `followers`（追蹤者人數）。

### 2. 執行程式

在終端機輸入 `cd` 和一個空格，把資料夾拖進視窗，再按 Enter。接著執行：

```bash
python github_profile.py
```

如果照設定指南用 `uv` 裝了 Python，改用 `uv run --python 3.12 python github_profile.py`。

畫面和 `result.txt` 會顯示帳號與追蹤者數。人數會變動。

<details markdown="1">
<summary>看到 <code>HTTP Error 403</code>？</summary>

同一個網路短時間查太多次，GitHub 會暫時擋下。建議等一小時，或換個網路再試。資料夾裡還沒有 `result.txt` 時，先別做第 3 步。

</details>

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

前面的練習查的是公開資料，不用登入，也不需要 token。只有想試試 GitHub 怎麼認出你的帳號，才要做這一題。Token 是一串用來證明身分的秘密文字。

先選下面一組指令。用 Bash 就看第一組。用 Windows 的 PowerShell，先輸入 `$PSVersionTable.PSVersion` 查看版本。看 `Major`（主版本）和 `Minor`（次版本）兩欄。PowerShell 7.1 以上才能用第二組。版本較舊可以先跳過這題。

1. 依 [GitHub 官方說明](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens)建立 fine-grained personal access token。Fine-grained 表示你可以只開需要的權限。
2. 使用最短的有效期限，不加入額外權限。`GET /user` 對 fine-grained token 不要求任何權限。
3. 把 token 放進環境變數 `GITHUB_TOKEN`。環境變數是電腦暫時保管資料、讓程式讀取的位置。不要把 token 寫進 Python、Markdown、截圖、終端機歷史或 Git commit。
4. 呼叫 `https://api.github.com/user` 兩次。第一次不帶 token，應看到 `401`，意思是尚未登入。第二次帶 token，應看到 `200`，意思是 GitHub 接受了請求。
5. 練習結束後，回到 GitHub 設定頁撤銷 token，並清除環境變數。

**Bash**　輸入 token 時，畫面不會顯示你打的字。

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

**PowerShell 7.1 以上**　確認版本後再用這組指令。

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

看到其他不懂的詞，先查[名詞表](glossary.md)。想知道 agent 為什麼可能出現在終端機、聊天軟體或裝置上，再看 [Agent 工具怎麼分](agent-paradigms.md)。這兩份都不是開始程式練習前的必讀內容。

</details>

<a id="learning-resources"></a>

<a id="-精選學習資源"></a>

## <img class="course-symbol" src="../resources/ui/course/reading.webp" width="28" height="28" align="absmiddle" alt=""> 精選學習資源

這 14 份資源都可以選讀。想補哪個主題，就從那一組挑一份來看。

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

<a id="下一步"></a>
## 🚀 下一步

想和別人一起改文件？看[怎麼把修改放上 GitHub](github-guide.md#share-changes)。從 Stage 1 過來的，回去做[練習 1](../stages/01-llm-basics.md#練習-1用程式問模型一句話)。準備好寫助手時，到 [C1](../stages/03-tool-use-and-hello-agent.md) 試著寫一個天氣工具。
