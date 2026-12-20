# Stage 0 — 开始使用 AI Agent 前，你需要知道的事

> [繁體中文](./00-foundations.md) | [English](./00-foundations.en.md) | **简体中文**

<a id="stage-0--基础准备foundations"></a>

<div class="aaz-stage-start" markdown="1">

请助手算三餐花了多少钱，它却要连接你的银行账户。你会同意吗？

先想三件事。它需要哪些数据？你允许它做什么？怎么知道它算对了？打开手机里的助手，用三笔虚构的餐费试试。

<div class="aaz-start-actions">
<a class="aaz-primary" href="#expense-practice">用三笔餐费试试</a>
</div>
</div>

<a id="何时可以跳过这个阶段"></a>

## 我该从哪里开始？

- 想先试试现成的助手？[把一条消息整理成提醒草稿](../branches/for-everyday-users.zh-Hans.md#reminder-practice)。
- 想找现成的开源工具？[先看怎么找使用说明](#find-a-project)。
- 想在电脑上运行程序？[先认识开发工具](#developer-tools)，或[直接运行示例](#first-local-exercise)。
- 想先了解 AI 怎么回答？到 [Stage 1](01-llm-basics.zh-Hans.md) 认识语言模型。

<a id="-学习目标"></a>

## <img class="course-symbol" src="../resources/ui/course/goal.webp" width="28" height="28" alt=""> 学习目标

- 说清楚你想请 AI 做什么。
- 用三笔支出，检查添加、修改和删除后的总额。
- 看懂助手想读取哪些数据，判断要不要同意。
- 留一份原始明细，方便改错时还原。

<a id="-核心名词"></a>

## <img class="course-symbol" src="../resources/ui/course/key.webp" width="28" height="28" alt=""> 核心名词

- **提示词（Prompt）** 是你给 AI 的要求，例如“帮我列出今天的支出”。
- **测试数据** 是用来试一试的例子。这次用三笔虚构的餐费就够了。
- **权限** 决定助手可以看什么、做什么，例如读取你选的文件。
- **备份** 是另外保留的一份原始数据。改错时，可以用它恢复。

<a id="expense-practice"></a>
<a id="-动手练习做一个记账本"></a>

## <img class="course-symbol" src="../resources/ui/course/tools.webp" width="28" height="28" alt=""> 动手练习：核对三笔餐费

打开常用的 AI 助手，新建一个对话，粘贴下面这段话。

```text
请帮我做个记账本。
我想添加、修改和删除支出。
每次都列出明细和今天的总额。

先记三笔：
早餐 80 元
午餐 120 元
晚餐 150 元

如果不能直接试用，
就在这里用表格记账。
只用我提供的数据，
不要连接其他账号。
```

看到记账本或表格就可以开始。如果只看到代码，请回复“先在对话里用表格列出三笔支出和总额”。

### 怎么知道它算对了？

先确认三笔加起来是 350 元。把原始明细复制到笔记里，留一份备份。

每改一次都核对总额。用表格练习的话，把下面的要求逐条发到同一个对话里。

<div align="center" markdown="1">

| 试试看 | 总额 |
|:---|---:|
| 确认三笔餐费都在 | 350 元 |
| 把午餐从 120 元改成 130 元 | 360 元 |
| 删掉晚餐那一笔 | 210 元 |

</div>

总额不对？先数一数还剩几笔。改完午餐应该还是三笔。如果新旧金额都在，跟助手说“午餐只留 130 元那笔，请重新计算”。

### 要让助手读取我的文件吗？

三笔餐费已经够了。如果助手要连接银行账户或读取整个文件夹，请拒绝。练习时也不用上传真实账单。

想把明细保存为文件？可以请助手“把剩下两笔整理成电子表格软件能打开的文件”。如果可以下载，看看文件存在哪个文件夹，再打开核对总额。

<details markdown="1">
<summary>下载后，文件名最后几个字母代表什么？</summary>

- **CSV（Comma-Separated Values，逗号分隔值）** 可以用电子表格软件打开，方便核对每笔支出。
- **HTML（HyperText Markup Language，超文本标记语言）** 用来制作网页，浏览器能显示内容。
- **PDF（Portable Document Format，便携式文档格式）** 能保留报表的排版。
- **Markdown** 用纯文本标出标题和列表，常见的扩展名是 `.md`。

</details>

<a id="-完成检查"></a>

## <img class="course-symbol" src="../resources/ui/course/check.webp" width="28" height="28" alt=""> 完成检查

- [ ] 删掉晚餐后，只剩早餐和午餐，合计 210 元。
- [ ] 我知道这次练习为什么不必连接银行账户。
- [ ] 如果助手改错了，我知道去哪里找原来的明细。

只用 App 的话，做到这里就可以往下学了。到 [Stage 1](01-llm-basics.zh-Hans.md) 看看，三个人只有两个人回复，助手能确定开会时间吗？

下面三段按需选读。也可以直接看[精选学习资源](#learning-resources)。

[看懂项目页](#find-a-project) · [练习编程](#developer-tools) · [一起改文档](#share-changes)

<a id="find-a-project"></a>
<a id="-怎么找现成的开源工具"></a>

## <img class="course-symbol" src="../resources/ui/course/reading.webp" width="28" height="28" alt=""> 选修：点开推荐的工具，怎么看它适不适合我？

后面各章会推荐开源工具。点进去，常会看到一页文件列表。这是 **GitHub** 上的项目页，大家在这里分享代码、教材和工具。

拿[这份教材的首页](../README.zh-Hans.md) 试试。只想用现成的助手，先看第一项就好。

1. **README** 是项目说明。找到“我该从哪里开始？”，看看哪条路线不用写代码。
2. **License（许可条款）** 说明你能怎么使用、修改和分享作品。公开可见的代码不一定是开源的。[看看这份教材的许可证](../README.zh-Hans.md#license)。

<a id="developer-tools"></a>

## <img class="course-symbol" src="../resources/ui/course/terminal.webp" width="28" height="28" alt=""> 选修：在电脑上运行程序

想自己做助手，可以先练习让程序查数据。Stage 3 会用天气作例子。这里先查一个公开的 GitHub 账号有多少位关注者，看看程序拿到了什么、存在哪里。

<a id="开发工具与协作名词"></a>

### 运行示例会用到什么？

熟悉这些工具，可以[直接运行示例](#first-local-exercise)。其他名词遇到再查。

<div class="reader-core-terms" role="region" tabindex="0" aria-label="基础核心名词">
<table align="center">
  <thead><tr><th scope="col">分类</th><th scope="col">名词</th><th scope="col">白话解释</th><th scope="col">本章用途或界线</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">程序与执行</th><td><strong>Python</strong></td><td>编程语言；用它写出指令，再执行程序。</td><td>编程练习用 Python 取得数据。</td></tr>
    <tr><td><strong>Terminal（终端）</strong></td><td>让你输入和查看文字指令的窗口。</td><td>在这里执行编程练习。</td></tr>
    <tr><td><strong>CLI（Command-Line Interface，命令行界面）</strong></td><td>用文字指令与程序互动的接口。</td><td>例如输入 Python 指令。</td></tr>
    <tr><td><strong>Shell（命令解释器）</strong></td><td>解读并执行输入的指令，例如 PowerShell 或 Bash。</td><td>它通常在终端中运作。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">数据与接口</th><td><strong>API（Application Programming Interface，应用程序接口）</strong></td><td>让程序依规则与另一个程序或服务互动的接口。</td><td>不只用于网站。</td></tr>
    <tr><td><strong>JSON（JavaScript Object Notation）</strong></td><td>以文字表示结构化数据的格式。</td><td>编程练习读取 API 返回的数据；不是脚本。</td></tr>
    <tr><td><strong>YAML（YAML Ain’t Markup Language）</strong></td><td>另一种文字数据格式，常用于配置。</td><td>缩进有意义；不是脚本。</td></tr>
    <tr><td><strong>API token</strong></td><td>让程序证明身份的秘密凭证，像一把钥匙。</td><td>不要公开或上传；编程练习不需要。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">平台与项目</th><td><strong>GitHub</strong></td><td>分享程序码、工具、教材与线上资源的平台，许多开源项目在这里协作。</td><td>公开不代表一定是开源；要查看授权。</td></tr>
    <tr><td><strong>Git</strong></td><td>记录文件版本的工具，可以在自己的电脑上使用。</td><td>Git 与 GitHub 是不同的东西。</td></tr>
    <tr><td><strong>Repository（Repo）</strong></td><td>仓库用来保存项目的文件和版本记录。</td><td>你正在读的这份教材就放在一个 repository 里。</td></tr>
  </tbody>
</table>
</div>

<a id="first-local-exercise"></a>

<a id="-动手练习做一个-github-数据小工具"></a>

## <img class="course-symbol" src="../resources/ui/course/tools.webp" width="28" height="28" alt=""> 动手练习：做一个 GitHub 数据小工具

用程序查 `torvalds` 的关注者人数，存进 `result.txt`，再用 Git 保存版本。全程在自己的电脑上操作，不用注册、付费或上传文件。

安装 [Python](https://www.python.org/downloads/) 和 [Git](https://git-scm.com/install/)。用 `python --version` 和 `git --version` 检查。若只找得到 `python3`，这道题就把 `python` 换成 `python3`。

**Commit** 是一条保存在电脑上的版本记录。下次改了程序，就有上一版可以对照。

先看[项目历史](https://github.com/WenyuChiou/awesome-agentic-ai-zh/commits/main/)，找一条 commit 的作者、时间和修改内容。等一下你也会留下一条记录。

### 1. 创建程序

创建一个新文件夹。把下面内容保存为 `github_profile.py`：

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

result = f"{profile['login']} 有 {profile['followers']} 位关注者"
print(result)
Path("result.txt").write_text(result + "\n", encoding="utf-8")
```

GitHub 返回一份 JSON 数据。程序读取 `login`（账号）和 `followers`（关注者人数）。

### 2. 运行程序

在终端进入该文件夹，然后运行：

```bash
python github_profile.py
```

屏幕和 `result.txt` 会显示账号与关注者数。人数会变动。

### 3. 用 Git 保存成果

```bash
git init
git add github_profile.py result.txt
git commit -m "Add GitHub profile checker"
```

<a id="first-commit-author"></a>

<details markdown="1">
<summary>如果 Git 显示 <code>Author identity unknown</code></summary>

在刚才提交失败的 Git 项目里运行下面两行。把示例姓名和邮箱换成你自己的信息。这两行只设置这个项目。

Git 会把这个邮箱写进提交记录。推送到公开仓库后，其他人也能查到。想保留私人邮箱，可以在 GitHub 的 Settings → Emails 找到自己的 `noreply` 地址，填在下面的命令里。 [GitHub 邮箱设置说明](https://docs.github.com/en/account-and-profile/how-tos/email-preferences/setting-your-commit-email-address)

```bash
git config --local user.name "Lin"
git config --local user.email "lin@example.com"
```

回到刚才出错的步骤，再运行一次同一行 `git commit`。

</details>

提交成功后，运行 `git log -1 --oneline`。你会看到一串简短的提交编号和刚写的提交说明。

<a id="program-check"></a>

### 编程练习完成检查

- [ ] 终端显示 GitHub 账号和关注者数量。
- [ ] `result.txt` 中有相同结果。
- [ ] `git log --oneline` 显示刚才的 commit。
- [ ] 程序和 commit 中没有密码或 API token。

屏幕上的人数和文件里的一样吗？如果不同，先确认打开的是刚才运行程序的文件夹。

<details markdown="1">
<summary>编程练习要准备什么？</summary>

**时间：** 完全不熟时预留 1–2 周，约 5–15 小时。已经会其中几项的话，只补不熟的部分。

**环境：** 准备仍受支持的 Python 3、Git、文本编辑器和终端。终端就是输入文字指令的窗口。Windows 可以使用 PowerShell。macOS 或 Linux 可以使用系统终端。

先确认工具可以运行：

```bash
python --version
git --version
```

想参加开源项目时，再练习克隆项目（clone）、创建分支（branch）和推送（push）。两个人改了同一行，Git 可能会请你决定要保留哪些内容。这叫**合并冲突（merge conflict）**。

</details>

<details markdown="1">
<summary>展开 Python、Git、命令行与 YAML／JSON 补充练习</summary>

只做你还不熟的项目：

1. **Python：** 把主要练习 URL 里的 `torvalds` 换成自己的 GitHub 账号或其他公开账号。确认程序仍能读出 `login` 和 `followers`。
2. **Git** 练习。新建一个分支（branch），修改输出文字，再提交一次（commit）。把自己的远程仓库设为 `origin`，首次上传这个分支时用 `git push -u origin HEAD`。
3. **命令行：** 创建 `src`、`tests`、`docs` 三个文件夹。从不同路径运行主要练习，并找出 `result.txt` 实际写到哪里。
4. **JSON：** 把 API 响应保存成文件，找出 `name`、`public_repos` 和 `followers` 三个字段。
5. **YAML**　在配置文件里分三行写下 `username: Xiaomei`、`output_file: notes.txt` 和 `send_reminder: false`。前两个值是文本，叫作字符串。第三个值是布尔值，只能填 `true` 或 `false`。缩进请用空格，别用 Tab。

遇到错误时，先读最后一行错误信息。再确认当前文件夹、文件名和 Python 版本。一次只改一件事。这样才能知道哪个修改有效。

</details>

<details markdown="1">
<summary>展开选修：安全地体验 GitHub API 验证</summary>

主要练习不需要 token。Token 是一串让 GitHub 认出你的秘密文字。只有想理解“登录后的 API”时才做这一题。

1. 按 [GitHub 官方说明](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens) 创建 fine-grained personal access token。Fine-grained 表示你可以只开放需要的权限。
2. 使用最短的有效期限，不加入额外权限。`GET /user` 对 fine-grained token 不要求任何权限。
3. 把 token 放进环境变量 `GITHUB_TOKEN`。环境变量是电脑暂时保存数据、让程序读取的位置。不要把 token 写进 Python、Markdown、截图、终端历史或 Git commit。
4. 调用 `https://api.github.com/user` 两次。第一次不带 token，应返回 `401`，意思是尚未登录。第二次带 token，应返回 `200`，意思是 GitHub 接受了请求。
5. 练习结束后，回到 GitHub 设置页撤销 token，并清除环境变量。

Bash 可以这样避免把输入显示在屏幕上：

```bash
read -s GITHUB_TOKEN && export GITHUB_TOKEN
curl -sS -o /dev/null -w "无 token: %{http_code}\n" \
  -H "Accept: application/vnd.github+json" \
  https://api.github.com/user
curl -sS -o /dev/null -w "有 token: %{http_code}\n" \
  -H "Authorization: Bearer $GITHUB_TOKEN" \
  -H "Accept: application/vnd.github+json" \
  https://api.github.com/user
unset GITHUB_TOKEN
```

PowerShell 7.1 以上可以这样做：

```powershell
$env:GITHUB_TOKEN = Read-Host -MaskInput "Paste token"
$withoutToken = Invoke-WebRequest -Uri https://api.github.com/user `
  -Headers @{ Accept = "application/vnd.github+json" } `
  -SkipHttpErrorCheck
$withToken = Invoke-WebRequest -Uri https://api.github.com/user -Headers @{
  Authorization = "Bearer $env:GITHUB_TOKEN"
  Accept = "application/vnd.github+json"
} -SkipHttpErrorCheck
"无 token: $($withoutToken.StatusCode)"
"有 token: $($withToken.StatusCode)"
Remove-Item Env:GITHUB_TOKEN
```

Token 就像程序使用的临时钥匙。拿到它的人可能以你的身份操作。所以权限越少、期限越短越安全。

</details>

<details markdown="1">
<summary>展开名词与 Agent 全景补充</summary>

- **CLI（命令行接口）：** 在终端输入文字指令来操作电脑。
- **API（应用程序接口）：** 让两个程序按固定规则交换数据的入口。
- **JSON／YAML：** 用文本保存结构化数据的两种格式。JSON 常见于 API。YAML 常见于配置文件。
- **Git：** 记录文件版本的工具。commit 是一次带说明的版本快照。

看到其他不懂的词，先查[术语表](../resources/glossary.zh-Hans.md)。想知道 agent 为什么可能出现在终端、聊天软件或设备上，再看[Agent 全景地图](../resources/agent-paradigms.zh-Hans.md)。这两份都不是开始主要练习前的必读内容。

</details>

<a id="share-changes"></a>

## <img class="course-symbol" src="../resources/ui/course/branches.webp" width="28" height="28" alt=""> 选修：和别人一起改文档

假设你在这份教材里发现一个错字。只想告诉作者，可以在项目的 **Issue** 里留言。想自己改好交给作者看，才需要下面的协作步骤。

<details markdown="1">
<summary>项目页和协作常用的名词</summary>

<div class="reader-core-terms" role="region" tabindex="0" aria-label="项目页和协作常用的名词">
<table align="center">
  <thead><tr><th scope="col">分类</th><th scope="col">名词</th><th scope="col">白话解释</th><th scope="col">本章用途或界线</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">认识项目</th><td><strong>README</strong></td><td>项目的介绍文件，通常说明用途和如何开始。</td><td>先读它，找到学习入口。</td></tr>
    <tr><td><strong>License</strong></td><td>授权文件，说明别人可以如何使用、修改或分享作品。</td><td>是否开源与使用条件要看实际授权。</td></tr>
    <tr><td><strong>Issue</strong></td><td>项目中用来讨论问题、建议或待办事项的页面。</td><td>先观察，不必发表。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">修改与协作</th><td><strong>Branch</strong></td><td>你可以在自己的分支上修改文件，不会影响大家共用的主分支（通常叫 <strong>main</strong>）。</td><td>例如，先在自己的分支上改错字。</td></tr>
    <tr><td><strong>Commit</strong></td><td>像替项目拍一张有说明的快照，保存选定的修改与作者、时间、说明、识别码（hash）。</td><td>编辑器的储存不等于 commit；历史可以分支。</td></tr>
    <tr><td><strong>Push</strong></td><td>把本地的版本记录推送到 GitHub 的对应分支。</td><td>推送到自己的分支，main 不会跟着改。</td></tr>
    <tr><td><strong>Pull Request（PR）</strong></td><td>提出一组修改，让其他人检查并讨论是否接受。</td><td>提出 PR 不代表修改已合并。</td></tr>
    <tr><td><strong>Merge</strong></td><td>把一个分支上的修改合并到另一个分支。</td><td>等大家看过并同意修改，再合并到 main。</td></tr>
  </tbody>
</table>
</div>

**History（版本历史）** 记录项目有哪些版本，也能看出分支从哪里分开。点开一条 Commit，看 **Diff（差异）** 就知道哪几行变了。作者、时间、说明和识别码能帮你找回这条修改。光看作者名称，无法确认本人的身份。

</details>

![Git 与 GitHub 的修改流程：Branch 和 Commit 在本机保存修改，Push 上传，PR 请人检查，Merge 合并；每笔 Commit 留下可追查的记录。](../resources/diagrams/github-change-flow.zh-Hans.png)

想继续查阅，可看 [GitHub 官方入门](https://docs.github.com/en/get-started/using-github/hello-world)、[授权说明](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository)与 [Git 版本历史](https://git-scm.com/book/en/v2/Git-Basics-Viewing-the-Commit-History)。

### 把改好的文件放上 GitHub

例如你改好了文档里的一个错别字，要怎么请大家一起看？

1. <strong>Branch（分支）</strong>　先创建自己的分支，这样改错字时就不会动到 `main`。
2. <strong>修改与保存</strong>：改好文件，保存并检查。
3. <strong>git add／Staging Area（暂存区）</strong>：选出这次要记录的修改。
4. <strong>Commit（版本记录）</strong>：在电脑留下一笔修改记录。
5. <strong>Push（上传）</strong>：把版本送到 GitHub 的分支。
6. <strong>PR → Review → Merge</strong>：提出修改、检查，确认后合进 `main`。
7. <strong>Pull（获取更新）</strong>：把 GitHub 的更新带回电脑。

<details markdown="1">
<summary>想自己试一次？看命令</summary>

先在自己的[练习项目](https://docs.github.com/en/get-started/using-github/hello-world)操作，按[设置指南](https://docs.github.com/en/get-started/git-basics/set-up-git)装好 Git 并连上 GitHub。

<strong>Clone（克隆项目）</strong>：把文件与版本历史下载到电脑，见[官方步骤](https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository)。

<strong>origin</strong> 是这个例子中 GitHub 仓库的名称。先在终端进入项目文件夹，从 `main` 开始。

```bash
git switch -c docs/my-first-update
```

开好分支后，修改 `README.md` 并保存，再依次执行：

```bash
git status
git diff
git add README.md
git commit -m "docs: clarify the introduction"
```

如果 Git 要求提供姓名或邮箱，请跳到[设置作者信息](#first-commit-author)，展开说明照做。提交成功后，再把分支推送到 GitHub。

```bash
git push -u origin docs/my-first-update
```

到 GitHub 开 PR：来源选 `docs/my-first-update`，目标选 `main`。<strong>Review（审查）</strong>就是检查修改。自己的练习项目可自行检查；合作项目按它的批准规则。

PR 合并后，用 `git status` 确认没有未提交的修改，再执行：

```bash
git switch main
git pull --ff-only
```

没有别人项目的写入权限？先 <strong>Fork</strong>，在自己账号创建副本，见[官方教程](https://docs.github.com/en/get-started/exploring-projects-on-github/contributing-to-a-project)。

</details>

### 看一笔真实修改

看本项目的截图，按红框编号找位置。手机可打开原图放大。

**1. Commit：一笔修改记录。** [Commit 原页](https://github.com/WenyuChiou/awesome-agentic-ai-zh/commit/2956dc0b4960f6fecf5d3ab00f8b89bacc886e18)

![Commit：一笔修改记录](../resources/diagrams/github-commit-example.zh-Hans.png)

- <strong>① 版本编号（SHA）</strong>：找回这一笔版本。
- <strong>② 作者与编写时间</strong>：作者栏记录的名字与日期。
- <strong>③ 修改说明（Message）</strong>：这次改了什么。
- <strong>④ 分支（Branch）</strong>：这里显示 main 分支。
- <strong>⑤ 更改文件数</strong>：这笔改了 10 个文件。
- <strong>⑥ 前后差异（Diff）</strong>：绿色＋是新增的文字。

**2. PR：请人检查修改。** [PR #343 原页](https://github.com/WenyuChiou/awesome-agentic-ai-zh/pull/343)

![PR：请人检查修改](../resources/diagrams/github-pr-example.zh-Hans.png)

- <strong>① PR 标题与编号</strong>：这个修改提案的编号。
- <strong>② 来源分支（from）</strong>：修改从这条分支来。
- <strong>③ 目标分支（into）</strong>：修改要合进 main。
- <strong>④ 讨论、版本、检查、差异</strong>　切换标签页，看看大家讨论了什么、提交了哪些修改、检查有没有通过，以及文件改了哪几行。
- <strong>⑤ 已合并（Merged）</strong>　紫色的 Merged 表示这次修改已经合并到目标分支。

**3. Issue：提出问题。** [Issue #314 原页](https://github.com/WenyuChiou/awesome-agentic-ai-zh/issues/314)

![Issue：提出问题](../resources/diagrams/github-issue-example.zh-Hans.png)

- <strong>① 问题标题与编号</strong>：用一句话说出问题。
- <strong>② 状态（Closed）</strong>：已结束跟踪，不一定修好了。
- <strong>③ 问题描述</strong>：做了什么？发生了什么？
- <strong>④ 受影响的文件</strong>：指出出问题的文件。

<details markdown="1">
<summary>再认识几个小区别</summary>

- <strong>作者（Author）</strong>是修改的作者；<strong>提交者（Committer）</strong>是记录版本的人，两者可能不同。
- Commit 时间不是 Push 上传时间。
- 红框是教学标记；Diff 的红色减号才表示删除。
- Checks 看自动检查；Conversation 看讨论；Files changed 看差异。
- PR 编号与 Commit 的版本编号是不同的东西。

</details>

<a id="learning-resources"></a>

<a id="-精选学习资源"></a>

## <img class="course-symbol" src="../resources/ui/course/reading.webp" width="28" height="28" alt=""> 精选学习资源

这 18 份资源都可以选读。想补哪个主题，就从那一组挑一份来看。

`推荐度` 告诉你先看哪一份，和 GitHub 上的人气无关。⭐⭐⭐⭐⭐ 留给做练习时一定会用到的教材。下表列的是延伸阅读材料，建议先看 ⭐⭐⭐⭐（强烈推荐），有需要再查 ⭐⭐⭐（供查阅）。

<table align="center">
  <thead><tr><th scope="col">主题</th><th scope="col">资源</th><th scope="col">适合谁</th><th scope="col">推荐度</th><th scope="col">为什么推荐／备注</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">Python</th><td><a href="https://github.com/ehmatthes/pcc_3e">Python Crash Course</a></td><td>想跟着一本书从头练习</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>代码免费并配有练习；完整教材需要购买书籍。</td></tr>
    <tr><td><a href="https://realpython.com/">Real Python</a></td><td>学过一点，想查一个问题</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>文章按主题分开，遇到问题时容易查找。</td></tr>
    <tr><td><a href="https://www.youtube.com/c/Coreyms">Corey Schafer YouTube</a></td><td>喜欢看英文视频</td><td align="center" valign="middle">⭐⭐⭐</td><td>用视频从基础语法讲到实际应用。</td></tr>
    <tr><td><a href="https://www.boot.dev/">Boot.dev</a></td><td>喜欢一边操作一边学</td><td align="center" valign="middle">⭐⭐⭐</td><td>部分内容免费；完整后端路线需要付费。</td></tr>
    <tr><td><a href="https://docs.python.org/zh-tw/3/tutorial/">Python 官方繁体中文教程</a></td><td>做完第一次练习，想查正确语法</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>官方教程，适合有一点编程基础的读者。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Git</th><td><a href="https://git-scm.com/book/en/v2">Pro Git book</a></td><td>想完整理解 Git</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>免费的完整参考书。</td></tr>
    <tr><td><a href="https://www.atlassian.com/git/tutorials">Atlassian Git Tutorials</a></td><td>想用图看懂 branch、merge 和操作顺序</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>用图解说明常见工作流程。</td></tr>
    <tr><td><a href="https://git-scm.com/book/en/v2/Git-Basics-Undoing-Things">Pro Git — Undoing Things</a></td><td>Git 操作出错，想安全恢复</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>先说明哪些操作可能丢失数据，再教你如何恢复。</td></tr>
    <tr><td><a href="https://github.com/k88hudson/git-flight-rules">git-flight-rules</a></td><td>基本方法不够，想查更多问题</td><td align="center" valign="middle">⭐⭐⭐</td><td>收录更多 Git 问题与处理方式。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">CLI／Shell</th><td><a href="https://github.com/jlevy/the-art-of-command-line">The Art of Command Line</a></td><td>想有顺序地学命令行</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>从新手指令一路介绍到较进阶的操作。</td></tr>
    <tr><td><a href="https://learn.microsoft.com/en-us/training/modules/introduction-to-powershell/">Microsoft Learn — PowerShell</a></td><td>使用 Windows，想从第一步开始</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>Microsoft 官方的 PowerShell 入门教材。</td></tr>
    <tr><td><a href="https://github.com/tldr-pages/tldr">tldr pages</a></td><td>只想先看一个指令怎么用</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>用短小、可复制的例子解释常用指令。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">REST API</th><td><a href="https://developer.mozilla.org/en-US/docs/Web/HTTP">MDN — HTTP</a></td><td>想知道 API 背后怎么传数据</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>Mozilla 维护的 HTTP 参考文档。</td></tr>
    <tr><td><a href="https://learning.postman.com/">Postman Learning Center</a></td><td>想用图形界面试 API</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>不用先写程序，也能看到发送的内容和收到的数据。</td></tr>
    <tr><td><a href="https://github.com/httpie/cli">HTTPie</a></td><td>想从命令行调用 API</td><td align="center" valign="middle">⭐⭐⭐</td><td>指令通常比原始 curl 写法更容易阅读。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">YAML／JSON</th><td><a href="https://yaml.org/">YAML 官网</a></td><td>需要查 YAML 的正确写法</td><td align="center" valign="middle">⭐⭐⭐</td><td>语法和正式规范的官方入口。</td></tr>
    <tr><td><a href="https://www.json.org/json-en.html">JSON 介绍</a></td><td>第一次接触 JSON</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>用短例子说明 JSON 怎么装数据。</td></tr>
    <tr><td><a href="https://github.com/jqlang/jq">jq</a></td><td>想从命令行整理 JSON</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>可以筛选和整理 API 返回的数据。</td></tr>
  </tbody>
</table>

<small>学习资源与 GitHub 验证指引核查：2026-08-27 UTC</small>

## 下一步

记账本能按规则算出总额。换成三个人的留言，怎么找出大家都有空的时间？到 [Stage 1](01-llm-basics.zh-Hans.md) 试试看。
