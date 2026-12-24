# 开源项目入门

> [繁體中文](./github-guide.md) | **简体中文** | [English](./github-guide.en.md)

看懂项目页，再和别人一起改文档。

<a id="find-a-project"></a>
<a id="-怎么找现成的开源工具"></a>

## <img class="course-symbol" src="../resources/ui/course/reading.webp" width="28" height="28" align="absmiddle" alt=""> 选修：点开推荐的工具，怎么看它适不适合我？

**GitHub** 是大家分享代码和教材的网站。查看公开项目不用注册。

打开[首页](../README.zh-Hans.md)，读 **README** 找出不用写代码的路线。想修改教材再分享？先看 [**License**（许可条款）](../README.zh-Hans.md#license)。

只想使用工具，可以[回到 Stage 0](../stages/00-foundations.zh-Hans.md)。

<a id="share-changes"></a>

## <img class="course-symbol" src="../resources/ui/course/branches.webp" width="28" height="28" align="absmiddle" alt=""> 选修：和别人一起改文档

发现错字？看看在哪里可以告诉作者，或自己动手修改。

<div class="reader-core-terms" role="region" tabindex="0" aria-label="GitHub 协作术语">
<table align="center">
  <thead><tr><th scope="col">先处理什么</th><th scope="col">正式核心词</th><th scope="col">通俗解释</th><th scope="col">这里怎么用</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">看懂项目</th><td><strong>README</strong></td><td>介绍项目的用途和开始使用的方法。</td><td>找不用写代码的路线。</td></tr>
    <tr><td><strong>License</strong></td><td>列出使用、修改和分享作品的条件。</td><td>公开不一定等于开源。</td></tr>
    <tr><td><strong>Issue</strong></td><td>让大家反馈问题或讨论建议的地方。</td><td>找找有没有人提过。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="5" align="center" valign="middle">一起修改</th><td><strong>Branch</strong></td><td>分支让你单独修改，不会直接改动主线。</td><td>在自己的分支上改错字。</td></tr>
    <tr><td><strong>Commit</strong></td><td>记录选定的修改、作者、时间、说明和编号。</td><td>保存文件后还要提交。</td></tr>
    <tr><td><strong>Push</strong></td><td>把电脑上的版本记录上传到远程分支。</td><td>上传不会自动合并。</td></tr>
    <tr><td><strong>Pull Request（PR）</strong></td><td>请别人看过你的修改，再决定是否接受。</td><td>可以先讨论。</td></tr>
    <tr><td><strong>Merge</strong></td><td>把一条分支的修改合并到另一条分支。</td><td>例如合并到主分支 main。</td></tr>
  </tbody>
</table>
</div>

在 **History（版本历史）** 找到一条 Commit，点开看 **Diff（差异）**，就知道改了哪几行。作者名称无法证明身份。

![先在电脑开分支（Branch），记下修改（Commit），再上传（Push）到 GitHub。请人看过修改（PR）才合并（Merge），最后把更新拿回电脑（Pull）。](diagrams/github-change-flow.zh-Hans.png)

想继续查阅，可看 [GitHub 官方入门](https://docs.github.com/en/get-started/using-github/hello-world)、[授权说明](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository)与 [Git 版本历史](https://git-scm.com/book/en/v2/Git-Basics-Viewing-the-Commit-History)。

### 把改好的文件放上 GitHub

图上是五个重点，这里拆成七步。

1. <strong>Branch（分支）</strong>　先创建自己的分支，这样改错字时就不会动到 `main`。
2. <strong>修改与保存</strong>：改好文件，保存并检查。
3. <strong>git add／Staging Area（暂存区）</strong>：选出这次要记录的修改。
4. <strong>Commit（版本记录）</strong>：在电脑留下一笔修改记录。
5. <strong>Push（上传）</strong>：把版本送到 GitHub 的分支。
6. <strong>PR → Review → Merge</strong>：提出修改、检查，确认后合进 `main`。
7. <strong>Pull（获取更新）</strong>：把 GitHub 的更新带回电脑。

<details markdown="1">
<summary>想自己试一次？看命令</summary>

先在自己的[练习项目](https://docs.github.com/en/get-started/using-github/hello-world)操作，照 [GitHub 官方的说明](https://docs.github.com/en/get-started/git-basics/set-up-git)装好 Git 并连上 GitHub。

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

如果 Git 要求提供姓名或邮箱，请跳到[设置作者信息](first-python.zh-Hans.md#first-commit-author)，展开说明照做。提交成功后，再把分支推送到 GitHub。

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

![Commit：一笔修改记录](diagrams/github-commit-example.zh-Hans.png)

- <strong>① 版本编号（SHA）</strong>：找回这一笔版本。
- <strong>② 作者与编写时间</strong>：作者栏记录的名字与日期。
- <strong>③ 修改说明（Message）</strong>：这次改了什么。
- <strong>④ 分支（Branch）</strong>：这里显示 main 分支。
- <strong>⑤ 更改文件数</strong>：这笔改了 10 个文件。
- <strong>⑥ 前后差异（Diff）</strong>：绿色＋是新增的文字。

**2. PR：请人检查修改。** [PR #343 原页](https://github.com/WenyuChiou/awesome-agentic-ai-zh/pull/343)

![PR：请人检查修改](diagrams/github-pr-example.zh-Hans.png)

- <strong>① PR 标题与编号</strong>：这个修改提案的编号。
- <strong>② 来源分支（from）</strong>：修改从这条分支来。
- <strong>③ 目标分支（into）</strong>：修改要合进 main。
- <strong>④ 讨论、版本、检查、差异</strong>　切换标签页，看看大家讨论了什么、提交了哪些修改、检查有没有通过，以及文件改了哪几行。
- <strong>⑤ 已合并（Merged）</strong>　紫色的 Merged 表示这次修改已经合并到目标分支。

**3. Issue：提出问题。** [Issue #314 原页](https://github.com/WenyuChiou/awesome-agentic-ai-zh/issues/314)

![Issue：提出问题](diagrams/github-issue-example.zh-Hans.png)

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

## <img class="course-symbol" src="../resources/ui/course/reading.webp" width="28" height="28" align="absmiddle" alt=""> 精选学习资源

星星表示建议阅读顺序。⭐⭐⭐⭐⭐ 必读、⭐⭐⭐⭐ 推荐、⭐⭐⭐ 备查。

<table align="center">
  <thead><tr><th scope="col">主题</th><th scope="col">资源</th><th scope="col">适合谁</th><th scope="col">推荐度</th><th scope="col">为什么推荐／备注</th></tr></thead>
<tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">Git</th><td><a href="https://git-scm.com/book/en/v2">Pro Git book</a></td><td>想完整理解 Git</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>免费的完整参考书。</td></tr>
    <tr><td><a href="https://www.atlassian.com/git/tutorials">Atlassian Git Tutorials</a></td><td>想用图看懂 branch、merge 和操作顺序</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>用图解说明常见工作流程。</td></tr>
    <tr><td><a href="https://git-scm.com/book/en/v2/Git-Basics-Undoing-Things">Pro Git — Undoing Things</a></td><td>Git 操作出错，想安全恢复</td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>先说明哪些操作可能丢失数据，再教你如何恢复。</td></tr>
    <tr><td><a href="https://github.com/k88hudson/git-flight-rules">git-flight-rules</a></td><td>基本方法不够，想查更多问题</td><td align="center" valign="middle">⭐⭐⭐</td><td>收录更多 Git 问题与处理方式。</td></tr>
  </tbody>
</table>

<small>学习资源核查：2026-08-27 UTC</small>

<a id="下一步"></a>
## 🚀 下一步

想自己查资料？试试[用 Python 查 GitHub 账号的追踪者人数](first-python.zh-Hans.md#first-local-exercise)。也可以[回到 Stage 0](../stages/00-foundations.zh-Hans.md)，或到 [C1](../stages/03-tool-use-and-hello-agent.zh-Hans.md) 看助手怎么使用天气工具。
