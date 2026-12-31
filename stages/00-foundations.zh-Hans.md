# Stage 0 — 认识 AI 智能体

> [繁體中文](./00-foundations.md) | **简体中文** | [English](./00-foundations.en.md)

<a id="stage-0--基础准备foundations"></a>

<div class="aaz-stage-start" markdown="1">

和朋友去东京玩五天四夜。第三天下雨，原定的公园行程怎么改？

**AI 智能体（AI Agent）** 是能照着你的目标，一步步帮你做事的 AI 系统。每做完一步，它会看结果，再决定要继续、换个做法，还是停下来问你。

记错一笔餐费，助手会怎么改？你也能算算看。

<div class="aaz-start-actions">
<a class="aaz-primary" href="#expense-practice" target="_self">试着报销餐费</a>
</div>
</div>

<a id="何时可以跳过这个阶段"></a>
<a id="我该从哪里开始"></a>

## <img class="course-symbol" src="../resources/ui/course/branches.webp" width="28" height="28" align="absmiddle" alt=""> 我该从哪里开始？

新手请往下读。用过 AI 助手，可以先<a href="../tracks/personal/A1-read-messages.zh-Hans.md">整理下周的消息</a>，或<a href="01-llm-basics.zh-Hans.md"><strong>认识语言模型</strong></a>。

<a id="-学习目标"></a>

## <img class="course-symbol" src="../resources/ui/course/goal.webp" width="28" height="28" align="absmiddle" alt=""> 学习目标

- 举例说明个人助手怎么根据结果改变做法。
- 说出助手用什么 **工具** 查开馆时间，谁来检查 **权限**。
- 说明为什么查完票价，买票前还得先问你。
- 用三笔餐费，核对实际花费和能报销的金额。

<a id="agent-types"></a><a id="个人-ai-智能体也是-ai-agent-吗"></a>

## <img class="course-symbol" src="../resources/ui/course/everyday-users.webp" width="28" height="28" align="absmiddle" alt=""> 个人助手也算 AI Agent 吗？

是。**Meta Muse** 和 **Grok Bot** 都能当你的个人助手。一个助手可以有好几种用法。

<div class="reader-table-picker agent-examples" markdown="1">

| 常见用途、代表产品和问法 |
| :--- |
| <span class="agent-role"><strong>个人助手</strong> <span lang="en">Personal Agent</span></span><br /><span class="agent-task"><a class="agent-product" href="https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/"><img class="aaz-brand-icon" src="../resources/ui/brands/muse.webp" alt="" width="24" height="24" align="absmiddle" /> <strong>Meta Muse</strong></a><br class="product-break" /><a class="agent-product" href="https://docs.grok.com/grok-bot/overview"><img class="aaz-brand-icon" src="../resources/ui/brands/grok-bot.png" alt="" width="24" height="24" align="absmiddle" /> <strong>Grok Bot</strong></a><br />“如果下雨，就不去公园了。帮我找两家博物馆吧。”</span> |
| <span class="agent-role"><strong>聊天助手</strong> <span lang="en">Conversational Agent</span></span><br /><span class="agent-task"><a class="agent-product" href="https://help.openai.com/en/articles/20001275-agentic-tools-in-chatgpt"><picture class="aaz-brand-openai"><source media="(prefers-color-scheme: dark)" srcset="../resources/ui/brands/openai-dark.svg" /><img class="aaz-brand-icon" src="../resources/ui/brands/openai.svg" alt="" width="24" height="24" align="absmiddle" /></picture> <strong>ChatGPT</strong></a><br />找到两家博物馆后，还可以接着问“但我不想走太远，哪家离车站近？”</span> |
| <span class="agent-role"><strong>程序开发助手</strong> <span lang="en">Coding Agent</span></span><br /><span class="agent-task"><a class="agent-product" href="https://antigravity.google/"><img class="aaz-brand-icon" src="../resources/ui/brands/antigravity.svg" alt="" width="24" height="24" align="absmiddle" /> <strong>Google Antigravity</strong></a><br class="product-break" /><a class="agent-product" href="https://openai.com/codex/"><img class="aaz-brand-icon" src="../resources/ui/brands/codex.svg" alt="" width="24" height="24" align="absmiddle" /> <strong>Codex</strong></a><br />“这笔餐费怎么算了两次？帮我找出原因，修好后再测一次。”</span> |
| <span class="agent-role"><strong>企业流程助手</strong> <span lang="en">Business Workflow Agent</span></span><br /><span class="agent-task"><a class="agent-product" href="https://trailhead.salesforce.com/content/learn/modules/agentforce-deployment-quick-look/set-up-the-messaging-connection"><img class="aaz-brand-icon" src="../resources/ui/brands/salesforce.svg" alt="" width="24" height="24" align="absmiddle" /> <strong>Salesforce Agentforce</strong></a><br />“如果顾客的退款问题处理不了，就转给人工客服。”</span> |

</div>

如果想知道周一哪些馆开放，可以请 ChatGPT 用“<a href="https://openai.com/index/introducing-deep-research/">深度研究</a>”对比各馆公告，附上来源。这时它扮演的就是**研究助手（Research Agent）**。

那么，Meta Muse 会怎么改行程？

1. 查了附近的美术馆，发现那天闭馆。
2. 再查另一家博物馆。当天开放，但要买票。
3. 列出票价，问你愿不愿意花这笔钱。

做一步、看结果，再决定下一步。这样一圈一圈做下去，叫 **智能体循环（Agent Loop）**。

**查票价不等于买票。** 就算有购票权限，也要你同意才买。

<a id="-核心名词"></a>

## <img class="course-symbol" src="../resources/ui/course/key.webp" width="28" height="28" align="absmiddle" alt=""> 核心名词

<div class="reader-core-terms" role="region" tabindex="0" aria-label="安排行程的五个名词">
<table align="center">
  <thead><tr><th scope="col">先处理什么</th><th scope="col">正式核心词</th><th scope="col">通俗解释</th><th scope="col">在这一章怎么用</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">你想做什么？</th><td><strong>提示词（Prompt）</strong></td><td>你交代助手的话。</td><td>“下雨的话，帮我找室内景点。”</td></tr>
    <tr><td><strong>语言模型（Language Model）</strong></td><td>像智能体的大脑，读懂你的话，想出下一步。</td><td>它能建议去美术馆，开馆时间还得另外查。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">助手能做什么？</th><td><strong>工具（Tool）</strong></td><td>帮智能体做一件事的程序。</td><td>用浏览器查场馆官网的开馆公告。</td></tr>
    <tr><td><strong>记忆（Memory）</strong></td><td>像一本下次还能翻的笔记。</td><td>有些助手经你同意后，能记住你喜欢看展。</td></tr>
    <tr><td><strong>权限（Permission）</strong></td><td>规定助手可以读什么、做什么。</td><td>只开放查询，它就不能用你的账号买票。</td></tr>
  </tbody>
</table>
</div>

<a id="agent-harness"></a>

## <img class="course-symbol" src="../resources/ui/course/workflow.webp" width="28" height="28" align="absmiddle" alt=""> 模型和工具怎么分工？

模型建议查开馆时间。系统先检查权限，用浏览器查公告，再把结果交回模型。看到“闭馆”，模型就能提议再查别家。

安排这些步骤的程序和规则，合起来叫 **执行架构（Harness）**。只在对话里说“先问我”不够，权限要在设置里关。

**AI Agent ≈ 模型 + Harness**

<div class="agent-parts" role="region" tabindex="0" aria-label="安排行程时，模型和执行架构怎么分工？">
<table align="center">
<thead><tr><th scope="col">谁负责？</th><th scope="col">这一步做什么？</th></tr></thead>
<tbody>
<tr><td><img class="course-symbol" src="../resources/ui/course/model.webp" width="32" height="32" align="absmiddle" alt=""> <strong>模型</strong></td><td>提议查开馆时间 <a href="01-llm-basics.zh-Hans.md" target="_self">Stage 1</a></td></tr>
<tr><td><img class="course-symbol" src="../resources/ui/course/tools.webp" width="32" height="32" align="absmiddle" alt=""> <strong>Harness · 工具</strong></td><td>用浏览器查公告 <a href="tools-and-skills.zh-Hans.md" target="_self">Stage 3</a></td></tr>
<tr><td><img class="course-symbol" src="../resources/ui/course/check.webp" width="32" height="32" align="absmiddle" alt=""> <strong>Harness · 确认</strong></td><td>买票前等你同意 <a href="tools-and-skills.zh-Hans.md#tool-or-ask" target="_self">Stage 3</a></td></tr>
</tbody>
</table>
</div>

想让它记住偏好？看 <a href="tools-and-skills.zh-Hans.md#remember-and-forget" target="_self">Stage 3 的记忆练习</a>。

### 要让助手读取我的文件吗？

查开馆时间只要日期和场馆名称。要给它行程文件，先确认它能读取哪些文件。

<a id="expense-practice"></a>
<a id="动手练习试着报销餐费"></a>
<a id="-动手练习试着报销餐费"></a>
<a id="-动手练习做一个记账本"></a>

## <img class="course-symbol" src="../resources/ui/course/tools.webp" width="28" height="28" align="absmiddle" alt=""> 动手练习：餐费报销

午餐金额改了，助手能算对总额吗？打开 ChatGPT、Gemini 等聊天 App，用免费版粘贴这段，约 5 分钟。不必上传收据或连接银行账户。

```text
这是我出差一天的餐费。
早餐 80 元
午餐 120 元
晚餐 150 元

请列成表格，算出总额。
```

80 + 120 + 150 = **350 元**。再把这段粘贴到同一个对话里。

```text
午餐我记错了，是 130 元。
早餐和午餐可以报销。
晚餐是私人聚餐，不能报销。

请保留三笔明细，
标出哪些可以报销。
我总共花了多少钱？
其中多少可以报销？
```

### 怎么知道它算对了？

| 核对项目 | 你可以自己算一次 |
| :--- | :--- |
| 实际花费 | 80 + 130 + 150 = **360 元** |
| 可以报销 | 80 + 130 = **210 元** |

**算出 210 元就对了吗？** 再看明细，晚餐 150 元不能报销，仍然要算进实际花费。

要是没说晚餐能不能报销，它应该先问，或标成“待确认”。

<a id="-完成检查"></a>

## <img class="course-symbol" src="../resources/ui/course/check.webp" width="28" height="28" align="absmiddle" alt=""> 完成检查

- [ ] 我能说出个人助手查到闭馆后，下一步可以怎么做。
- [ ] 我知道查开馆时间能用什么工具，执行架构（Harness）会检查什么。
- [ ] 我能说明为什么有查票价的权限，买票还得先问我。
- [ ] 我能说明为什么花了 360 元，却只能报 210 元。

<a id="下一步"></a>

## <img class="course-symbol" src="../resources/ui/course/launch.webp" width="28" height="28" align="absmiddle" alt=""> 下一步

- **想先拿来用**　到<a href="../tracks/personal/A1-read-messages.zh-Hans.md">路线 A</a>，用手机整理下周的消息，约 30 分钟。
- **想先弄懂它**　你说“午餐记错了”，它怎么知道改哪一笔？到 <a href="01-llm-basics.zh-Hans.md" target="_self">Stage 1</a> 看看。路线 B、C 也往这里走。

<a id="find-a-project"></a>
<a id="-怎么找现成的开源工具"></a>
<a id="developer-tools"></a>
<a id="开发工具与协作名词"></a>
<a id="first-local-exercise"></a>
<a id="-动手练习做一个-github-数据小工具"></a>
<a id="first-commit-author"></a>
<a id="program-check"></a>
<a id="share-changes"></a>
<a id="learning-resources"></a>
<a id="-精选学习资源"></a>

<a id="需要时再看"></a>

## <img class="course-symbol" src="../resources/ui/course/reading.webp" width="28" height="28" align="absmiddle" alt=""> 选读：GitHub 与 Python 入门

只用 App 可以跳过。

- <a href="../resources/github-guide.zh-Hans.md" target="_self">开源项目入门</a>　查找使用说明或一起改文档。
- <a href="../resources/first-python.zh-Hans.md" target="_self">第一次运行 Python 示例</a>　练习查数据、保存版本。

<a href="01-llm-basics.zh-Hans.md" target="_self">下一章　认识语言模型 →</a>
