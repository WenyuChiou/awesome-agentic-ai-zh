# Stage 0 — 认识 AI 智能体

> [繁體中文](./00-foundations.md) | [English](./00-foundations.en.md) | **简体中文**

<a id="stage-0--基础准备foundations"></a>

<div class="aaz-stage-start" markdown="1">

你请 AI 帮忙约开会时间，三个人里只有两个人回复。接下来，它该直接排时间，还是先问问第三个人？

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

- 用自己的话说明什么是 AI 智能体，举一个生活中的例子。
- 说明助手怎么用计算器把餐费加起来。
- 说明为什么助手能读取收据，却不一定能替你提交报销申请。
- 用三笔餐费，核对实际花费和能报销的金额。

<a id="agent-types"></a>

## 个人 AI 智能体也是 AI Agent 吗？

是。**个人 AI 智能体（Personal Agent）** 是帮你处理日常事务的 AI 智能体。比如刚才约开会，它可以整理回复，帮你写一句话问第三个人。

下面这些名称说的是用途。同一个智能体可以做不止一种工作。

| 常见用途 | 你可以怎么请它帮忙？ |
| :--- | :--- |
| **个人 AI 智能体（Personal Agent）** | 把出差餐费列成表格，算出总额。 |
| **编程智能体（Coding Agent）** | 修好这个错误，再跑一次测试。 |
| **研究智能体（Research Agent）** | 找出支持这个说法的研究，附上原文链接。 |
| **企业流程智能体（Business Workflow Agent）** | 把客户的问题分给负责的团队。不确定时先问同事。 |

<a id="-核心名词"></a>

## <img class="course-symbol" src="../resources/ui/course/key.webp" width="28" height="28" alt=""> 核心名词

假设你刚出差回来，想请智能体帮忙整理报销单。它怎么知道哪些钱可以报？又能帮你做到哪一步？

<div class="reader-core-terms" role="region" tabindex="0" aria-label="餐费报销的五个名词">
<table align="center">
  <thead><tr><th scope="col">先处理什么</th><th scope="col">正式核心词</th><th scope="col">通俗解释</th><th scope="col">本章用途与技术界限</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">你想做什么？</th><td><strong>提示词（Prompt）</strong></td><td>你交代助手的话。</td><td>“帮我算算这趟出差花了多少餐费。”</td></tr>
    <tr><td><strong>语言模型（Language Model）</strong></td><td>像智能体的大脑，读懂你的话，想出下一步。</td><td>它看得出你想算餐费总额，光看金额却不知道哪顿饭是私人聚餐。</td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">助手能做什么？</th><td><strong>工具（Tool）</strong></td><td>帮智能体做一件事的程序。</td><td>计算器可以算出餐费总额，不能替公司决定哪些钱能报销。</td></tr>
    <tr><td><strong>记忆（Memory）</strong></td><td>像一本下次还能翻的笔记。</td><td>如果你同意保存报表格式，下次就能沿用。</td></tr>
    <tr><td><strong>权限（Permission）</strong></td><td>规定助手可以读什么、做什么。</td><td>能读取收据，不代表能提交申请。</td></tr>
  </tbody>
</table>
</div>

<a id="agent-harness"></a>

## <img class="course-symbol" src="../resources/ui/course/workflow.webp" width="28" height="28" alt=""> 模型和工具怎么分工？

模型找出要相加的餐费。系统检查权限，用计算器算出总额，再把结果交回模型。如果公司规定报销要本人确认，系统就会等你同意才提交申请。

负责运行这些步骤的程序和规则，合起来叫 **Agent Harness（智能体执行架构）**。

**AI Agent ≈ 模型 + Harness**

<div class="agent-parts" role="region" tabindex="0" aria-label="报销时，模型和执行架构怎么分工？">
<table align="center">
<thead><tr><th scope="col">谁负责？</th><th scope="col">这一步做什么？</th></tr></thead>
<tbody>
<tr><td><img class="course-symbol" src="../resources/ui/course/model.webp" width="32" height="32" alt=""> <strong>模型</strong></td><td>判断哪些餐费要加总 <a href="01-llm-basics.zh-Hans.md" target="_self">Stage 1</a></td></tr>
<tr><td><img class="course-symbol" src="../resources/ui/course/tools.webp" width="32" height="32" alt=""> <strong>Harness · 工具</strong></td><td>用计算器算出总额 <a href="03-tool-use-and-hello-agent.zh-Hans.md" target="_self">Stage 3</a></td></tr>
<tr><td><img class="course-symbol" src="../resources/ui/course/check.webp" width="32" height="32" alt=""> <strong>Harness · 确认</strong></td><td>提交前停下来等你确认 <a href="07-multi-agent-production.zh-Hans.md#agent-harness" target="_self">Stage 7</a></td></tr>
</tbody>
</table>
</div>

想让它记住报表格式？以后再看 <a href="06-memory-rag.zh-Hans.md" target="_self">Stage 6 的记忆</a>。

### 要让助手读取我的文件吗？

粘贴示例数据就够了，不必上传收据或连接银行账户。真的要报销，先到设置里看助手能读取什么、能不能提交申请。

<a id="expense-practice"></a>
<a id="动手练习试着报销餐费"></a>
<a id="-动手练习试着报销餐费"></a>
<a id="-动手练习做一个记账本"></a>

## <img class="course-symbol" src="../resources/ui/course/tools.webp" width="28" height="28" alt=""> 动手练习：餐费报销

打开平常用的 AI 助手，把这段话贴进新对话。这次只练习整理和核对，用能聊天的助手就能做。

```text
出差三餐的花费
早餐 80 元
午餐 120 元
晚餐 150 元

请列成表格，算出总额。
```

三餐合计应该是 **350 元**。先留一份原始明细，再把这段话贴到同一个对话。

```text
午餐我记错了，是 130 元。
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

晚餐的 150 元确实花了，所以要留在明细里。这次是自己付，不向公司报销。

如果你说“晚餐能不能报，我还不知道”呢？看看助手会不会先问你，或把这笔标成“待确认”。

<a id="-完成检查"></a>

## <img class="course-symbol" src="../resources/ui/course/check.webp" width="28" height="28" alt=""> 完成检查

- [ ] 我能举一个个人 AI 智能体帮忙做事的例子。
- [ ] 我能说出模型选了哪些金额，执行架构（Harness）又怎么把它们交给计算器。
- [ ] 我知道怎么确认智能体有没有提交申请的权限。
- [ ] 我能说明为什么花了 360 元，却只能报 210 元。

## 下一步

光看金额，看不出晚餐能不能报销。约开会也一样，只有两个人回复，怎么知道第三个人有没有空？到 <a href="01-llm-basics.zh-Hans.md" target="_self">Stage 1</a>，看看语言模型怎么回答。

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
