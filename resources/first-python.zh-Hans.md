# 第一次用 Python 查询 GitHub 的公开数据

> [繁體中文](./first-python.md) | **简体中文** | [English](./first-python.en.md)

<a id="developer-tools"></a>

<a id="选修在电脑上运行程序"></a><a id="-选修在电脑上运行程序"></a>
## <img class="course-symbol" src="../resources/ui/course/terminal.webp" width="28" height="28" align="absmiddle" alt=""> 开发前准备：在电脑上运行程序

**GitHub** 上的关注者人数会变动。试着让 **Python** 查一次，把结果保存为文件，再对照屏幕和文件里的数字。

查询时需要联网。这个练习不用注册、付费或上传文件。只想用现成的助手，可以[回到 Stage 0](../stages/00-foundations.zh-Hans.md)。

<a id="开发工具与协作名词"></a>

### 运行示例会用到什么？

熟悉这些工具，可以[直接运行示例](#first-local-exercise)。其他名词遇到再查。

<div class="reader-core-terms" role="region" tabindex="0" aria-label="基础核心名词">
<table align="center">
  <thead><tr><th scope="col">分类</th><th scope="col">名词</th><th scope="col">白话解释</th><th scope="col">在这一页怎么用</th></tr></thead>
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
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">平台与项目</th><td><strong>GitHub</strong></td><td>分享代码、工具、教材与在线资源的平台，许多开源项目在这里协作。</td><td>公开不代表一定是开源；要查看授权。</td></tr>
    <tr><td><strong>Git</strong></td><td>记录文件版本的工具，可以在自己的电脑上使用。</td><td>Git 与 GitHub 是不同的东西。</td></tr>
    <tr><td><strong>Repository（Repo）</strong></td><td>仓库用来保存项目的文件和版本记录。</td><td>你正在读的这份教材就放在一个 repository 里。</td></tr>
  </tbody>
</table>
</div>

<a id="first-local-exercise"></a>

<a id="-动手练习做一个-github-数据小工具"></a>

## <img class="course-symbol" src="../resources/ui/course/tools.webp" width="28" height="28" align="absmiddle" alt=""> 动手练习：做一个 GitHub 数据小工具

用程序查公开账号 `torvalds` 有多少位关注者，存进 `result.txt`，再用 Git 保存版本。查询时不用 API token。

先打开终端。Windows 在开始菜单搜索“PowerShell”，macOS 用聚焦搜索找“终端”。输入 `python --version` 和 `git --version`，看工具装好了没。如果只有 `python3`，就用它代替 `python`。

缺少 Python？按[设置指南的步骤 2](setup-guide.zh-Hans.md#install-python) 用 `uv` 安装，做完就可以回来。也可以从 [Python 官网](https://www.python.org/downloads/)安装。第 3 步会用到 [Git](https://git-scm.com/install/)。

**Commit** 是一条保存在电脑上的版本记录。下次改了程序，就有上一版可以对照。

### 1. 创建程序

创建一个新文件夹。用文本编辑器（例如 VS Code）粘贴下面内容，保存到文件夹里。文件名写 `github_profile.py`，别加 `.txt`。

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

result = f"{profile['login']} 有 {profile['followers']} 位关注者"
print(result)
Path("result.txt").write_text(result + "\n", encoding="utf-8")
```

GitHub 返回一份 JSON 数据。程序读取 `login`（账号）和 `followers`（关注者人数）。

### 2. 运行程序

在终端输入 `cd` 和一个空格，把文件夹拖进窗口，再按 Enter。接着运行：

```bash
python github_profile.py
```

如果按设置指南用 `uv` 装了 Python，改用 `uv run --python 3.12 python github_profile.py`。

屏幕和 `result.txt` 会显示账号与关注者数。人数会变动。

<details markdown="1">
<summary>看到 <code>HTTP Error 403</code>？</summary>

同一个网络短时间查询太多次，GitHub 会暂时拦下。建议等一小时，或换个网络再试。文件夹里还没有 `result.txt` 时，先别做第 3 步。

</details>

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

前面的练习查询的是公开数据，不用登录，也不需要 token。只有想试试 GitHub 怎么识别你的账号，才要做这道题。Token 是一串用来证明身份的秘密文本。

先从下面选一组命令。用 Bash 就看第一组。用 Windows 上的 PowerShell，先输入 `$PSVersionTable.PSVersion` 查看版本。看 `Major`（主版本）和 `Minor`（次版本）两列。PowerShell 7.1 及以上版本才能用第二组。版本较旧可以先跳过这道题。

1. 按 [GitHub 官方说明](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens)创建 fine-grained personal access token。Fine-grained 表示你可以只开放需要的权限。
2. 使用最短的有效期限，不加入额外权限。`GET /user` 对 fine-grained token 不要求任何权限。
3. 把 token 放进环境变量 `GITHUB_TOKEN`。环境变量是电脑暂时保存数据、让程序读取的位置。不要把 token 写进 Python、Markdown、截图、终端历史或 Git commit。
4. 调用 `https://api.github.com/user` 两次。第一次不带 token，应返回 `401`，意思是尚未登录。第二次带 token，应返回 `200`，意思是 GitHub 接受了请求。
5. 练习结束后，回到 GitHub 设置页撤销 token，并清除环境变量。

**Bash**　输入 token 时，屏幕上不会显示你输入的字符。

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

**PowerShell 7.1 及以上版本**　确认版本后再用这组命令。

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

看到其他不懂的词，先查[术语表](glossary.zh-Hans.md)。想知道 agent 为什么可能出现在终端、聊天软件或设备上，再看 [Agent 工具怎么分](agent-paradigms.zh-Hans.md)。这两份都不是开始主要练习前的必读内容。

</details>

<a id="learning-resources"></a>

<a id="-精选学习资源"></a>

## <img class="course-symbol" src="../resources/ui/course/reading.webp" width="28" height="28" align="absmiddle" alt=""> 精选学习资源

这 14 份资源都可以选读。想补哪个主题，就从那一组挑一份来看。

`推荐度` 告诉你先看哪一份，和 GitHub 上的人气无关。⭐⭐⭐⭐⭐ 留给做练习时一定会用到的教材。下表列的是延伸阅读材料，建议先看 ⭐⭐⭐⭐（强烈推荐），有需要再查 ⭐⭐⭐（供查阅）。

<table align="center">
  <thead><tr><th scope="col">主题</th><th scope="col">资源</th><th scope="col">适合谁</th><th scope="col">推荐度</th><th scope="col">为什么推荐／备注</th></tr></thead>
<tbody>
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">Python</th><td><a href="https://github.com/ehmatthes/pcc_3e">Python Crash Course</a></td><td>想跟着一本书从头练习</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>代码免费并配有练习；完整教材需要购买书籍。</td></tr>
    <tr><td><a href="https://realpython.com/">Real Python</a></td><td>学过一点，想查一个问题</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>文章按主题分开，遇到问题时容易查找。</td></tr>
    <tr><td><a href="https://www.youtube.com/c/Coreyms">Corey Schafer YouTube</a></td><td>喜欢看英文视频</td><td align="center" valign="middle">⭐⭐⭐</td><td>用视频从基础语法讲到实际应用。</td></tr>
    <tr><td><a href="https://www.boot.dev/">Boot.dev</a></td><td>喜欢一边操作一边学</td><td align="center" valign="middle">⭐⭐⭐</td><td>部分内容免费；完整后端路线需要付费。</td></tr>
    <tr><td><a href="https://docs.python.org/zh-cn/3/tutorial/">Python 官方简体中文教程</a></td><td>做完第一次练习，想查正确语法</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>官方教程，适合有一点编程基础的读者。</td></tr>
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

<a id="下一步"></a>
## 🚀 下一步

想和别人一起改文件？看[怎么把修改放上 GitHub](github-guide.zh-Hans.md#share-changes)。从 Stage 1 过来的，回去做[练习 1](../stages/01-llm-basics.zh-Hans.md#练习-1用程序问模型一句话)。准备好写助手时，到 [C1](../stages/03-tool-use-and-hello-agent.zh-Hans.md) 试着写一个天气工具。
