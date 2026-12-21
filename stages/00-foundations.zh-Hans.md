# Stage 0 — 认识 AI 智能体

> [繁體中文](./00-foundations.md) | [English](./00-foundations.en.md) | **简体中文**

<a id="stage-0--基础准备foundations"></a>

<div class="aaz-stage-start" markdown="1">

你和朋友要去东京玩五天四夜。假设第三天会下雨，原本安排好的公园行程怎么办？

**AI 智能体（AI Agent）** 是能照着你的目标，一步步帮你做事的 AI 系统。每做完一步，它会看结果，再决定要继续、换个做法，还是停下来问你。

<div class="aaz-start-actions">
<a class="aaz-primary" href="#expense-practice" target="_self">试着报销餐费</a>
</div>
</div>

<a id="何时可以跳过这个阶段"></a>

## 我该从哪里开始？

新手请往下读。也可以先[试着整理提醒](../branches/for-everyday-users.zh-Hans.md#reminder-practice)，或[**认识语言模型**](01-llm-basics.zh-Hans.md)。

<a id="-学习目标"></a>

## <img class="course-symbol" src="../resources/ui/course/goal.webp" width="28" height="28" alt=""> 学习目标

- 举例说明个人 AI 智能体怎么根据结果改变做法。
- 说出助手用什么 **工具** 查开馆时间，谁来检查 **权限**。
- 说明为什么查完票价，买票前还得先问你。
- 用三笔餐费，核对实际花费和能报销的金额。

<a id="agent-types"></a>

## 个人 AI 智能体也是 AI Agent 吗？

是。帮你处理日常事务的 AI 智能体，常叫作 **个人 AI 智能体（Personal Agent）**。你请它帮忙找个雨天也能去的地方。如果它能查到开馆时间，接下来可能会这样做。

1. 查了附近的美术馆，发现那天闭馆。
2. 再查另一家博物馆。当天开放，但要买票。
3. 列出票价，问你愿不愿意花这笔钱。

**查票价和买票是两件事。** 你只请它找景点。即使它有买票的工具和权限，也要先问你同不同意买这张票。

下面四种名称说的是用途。同一个智能体可以做不止一种工作。

| 常见用途 | 你可以怎么请它帮忙？ |
| :--- | :--- |
| **个人 AI 智能体（Personal Agent）** | 找个雨天能去的室内景点。 |
| **编程智能体（Coding Agent）** | 修好这个错误，再跑一次测试。 |
| **研究智能体（Research Agent）** | 找出支持这个说法的研究，附上原文链接。 |
| **企业流程智能体（Business Workflow Agent）** | 把客户的问题分给负责的团队。不确定时先问同事。 |

<a id="-核心名词"></a>

## <img class="course-symbol" src="../resources/ui/course/key.webp" width="28" height="28" alt=""> 核心名词

从你开口请它帮忙，到它查完票价，会用到这五个词。

<div class="reader-core-terms" role="region" tabindex="0" aria-label="安排行程的五个名词">
<table align="center">
  <thead><tr><th scope="col">先处理什么</th><th scope="col">正式核心词</th><th scope="col">通俗解释</th><th scope="col">本章用途与技术界限</th></tr></thead>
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

## <img class="course-symbol" src="../resources/ui/course/workflow.webp" width="28" height="28" alt=""> 模型和工具怎么分工？

模型建议查开馆时间。系统先检查权限，用浏览器查公告，再把结果交回模型。看到“闭馆”，模型就能提议再查别家。

安排这些步骤的程序和规则，合起来叫 **智能体执行架构（Agent Harness）**。

**AI Agent ≈ 模型 + Harness**

<div class="agent-parts" role="region" tabindex="0" aria-label="安排行程时，模型和执行架构怎么分工？">
<table align="center">
<thead><tr><th scope="col">谁负责？</th><th scope="col">这一步做什么？</th></tr></thead>
<tbody>
<tr><td><img class="course-symbol" src="../resources/ui/course/model.webp" width="32" height="32" alt=""> <strong>模型</strong></td><td>提议查开馆时间 <a href="01-llm-basics.zh-Hans.md" target="_self">Stage 1</a></td></tr>
<tr><td><img class="course-symbol" src="../resources/ui/course/tools.webp" width="32" height="32" alt=""> <strong>Harness · 工具</strong></td><td>用浏览器查公告 <a href="03-tool-use-and-hello-agent.zh-Hans.md" target="_self">Stage 3</a></td></tr>
<tr><td><img class="course-symbol" src="../resources/ui/course/check.webp" width="32" height="32" alt=""> <strong>Harness · 确认</strong></td><td>买票前等你同意 <a href="07-multi-agent-production.zh-Hans.md#agent-harness" target="_self">Stage 7</a></td></tr>
</tbody>
</table>
</div>

想让它记住偏好？看 <a href="06-memory-rag.zh-Hans.md" target="_self">Stage 6 的记忆</a>。

### 要让助手读取我的文件吗？

查开馆时间只需要日期和场馆名称。若要分享行程，先确认助手能读取哪些文件。

<a id="expense-practice"></a>
<a id="动手练习试着报销餐费"></a>
<a id="-动手练习试着报销餐费"></a>
<a id="-动手练习做一个记账本"></a>

## <img class="course-symbol" src="../resources/ui/course/tools.webp" width="28" height="28" alt=""> 动手练习：餐费报销

假设你出差回来，要分清楚花了多少、能报销多少。打开平常用的 AI 助手，把下面这段粘贴到新对话里。不必上传收据或连接银行账户。

```text
这是我出差一天的餐费。
早餐 80 元
午餐 120 元
晚餐 150 元

请列成表格，算出总额。
```

80 + 120 + 150 = **350 元**。留一份原始明细，再把下面这段粘贴到同一个对话里。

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

晚餐是私人聚餐。这 150 元要算进实际花费，明细里也要留着。

如果没说晚餐能不能报销，助手应该先问你，或标成“待确认”。

<a id="-完成检查"></a>

## <img class="course-symbol" src="../resources/ui/course/check.webp" width="28" height="28" alt=""> 完成检查

- [ ] 我能说出个人 AI 智能体查到闭馆后，下一步可以怎么做。
- [ ] 我知道查开馆时间能用什么工具，执行架构（Harness）会检查什么。
- [ ] 我能说明为什么有查票价的权限，买票还得先问我。
- [ ] 我能说明为什么花了 360 元，却只能报 210 元。

## 下一步

计算器能算出总额。可是你说“午餐我记错了”，助手怎么知道该改哪一笔？到 <a href="01-llm-basics.zh-Hans.md" target="_self">Stage 1</a>，看看语言模型怎么回答。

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

## 需要时再看

只用 App 可以跳过。

- <a href="../resources/github-guide.zh-Hans.md" target="_self">开源项目入门</a>　查找使用说明或一起改文档。
- <a href="../resources/first-python.zh-Hans.md" target="_self">第一次运行 Python 示例</a>　练习查数据、保存版本。

<a href="01-llm-basics.zh-Hans.md" target="_self">下一章　认识语言模型 →</a>
