# 知识工作者延伸路线（For Knowledge Workers）

> [繁體中文](./for-knowledge-worker.md) | **简体中文** | [English](./for-knowledge-worker.en.md)

<!-- freshness: canonical=branches/for-knowledge-worker.md; verified_on=2026-12-22; scope=apps,connectors,mcp,workflow-automation,permissions,project-status; max_age_days=90 -->

> [← 回到主路线](../README.zh-Hans.md) · 第一次用助手，也可以直接试下面的会议记录练习。先试做一次，经常要做的事再考虑接工具。

<a id="使用场景办公场景--ai-怎么帮"></a>
## 📌 这条路帮你做什么
会议上说，星期五要发布说明页。那小林整理的常见问题，也要在星期五前交吗？请助手列出待办事项，再回头看看原话。换成真正的会议记录前，先确认你有权把内容交给这个工具。

你也可以用同样的方法整理电子邮件、周报、产品需求、研究摘要和**知识库**。

<a id="choose-your-route"></a>
### 接下来走哪一条？

先做这一页的第一个练习。想再往下学，照你要做的事挑一条。

<div class="reader-table-picker" align="center" markdown="1">

| 你想做的事 | 走哪一条 | 从这里开始 |
|:---|:---|:---|
| 整理会议记录、邮件和周报 | **路线 A** | [A1 交代事情](../tracks/personal/A1-read-messages.zh-Hans.md) |
| 连上日历或网盘 | **路线 A** | [A2 连接与权限](../tracks/personal/A2-check-calendar.zh-Hans.md) |
| 每周都做的事，串成一套流程 | **路线 A** | [A3 做成 Skill](../tracks/personal/A3-save-the-method.zh-Hans.md)，再到 [A4 串成流程](../tracks/personal/A4-every-sunday.zh-Hans.md) |
| 一次改很多份文件，或改小工具 | **路线 B** | [B1 想清楚](../tracks/cli/A1-cli-intro.zh-Hans.md) |
| 做一个同事也能用的工具 | **路线 C** | [C1 工具与循环](../stages/03-tool-use-and-hello-agent.zh-Hans.md) |

</div>

第一次用 AI 助手？读完 [Stage 0](../stages/00-foundations.zh-Hans.md)，就能先试路线 A。走路线 B、C，建议先读完[共用基础 Stage 0–3](../README.zh-Hans.md#共用基础stage-03)，约一周。

## 🎯 学习目标
1. 从原文找出决定、负责人、期限与证据，不让 AI 猜空白。
2. 分清一次性聊天、**App／Connector**、**MCP Server** 与 **Workflow Automation**。
3. 先检查数据与权限，再让工具读取或修改公司系统。
4. 让发邮件、改数据或建立任务的流程先停在人工批准关卡。

## 🧩 九个核心词
- **Source（来源）**：原始 Email、逐字稿、文档或表格里的一行，答案要能指回它。
- **Action Item（待办事项）**：有人要完成的一件事，写清做什么、谁负责、何时完成。
- **Knowledge Base（知识库）**：把可复用资料放在固定地方，让人和工具找得到。
- **Private Data（私人数据）**：公司、客户、员工或个人数据；没有政策和权限前不要交给新工具。
- **Human Review（人工审查）**：人对照 Source，检查内容、语气、收件人和缺漏，再决定能否使用。
- **App／Connector（服务内连接器）**：AI 服务连接 Gmail、Drive、Slack 等来源的桥。ChatGPT 已把 Connector 改称 App；其他服务仍可能使用 Connector。
- **MCP Server（MCP 服务器）**：照 MCP 这套共用规范做好的程序。支持 MCP 的助手接上它，就能拿数据或用工具。它不是 ChatGPT App，也不代表公司已批准。
- **Workflow Automation（工作流自动化）**：条件一出现，系统就自动做事。例如有人提交表单，系统就新增一条待办。“有人提交表单”是触发条件（trigger），“新增待办”是要做的事（action）。
- **Approval Gate（人工批准关卡）**：流程暂停，等人确认后才发邮件、发帖、改数据或删除内容。

**这三个名称不能互换。** App／Connector 是 AI 服务里的桥。MCP Server 是另外接上的一个程序。Workflow Automation 是条件一出现就自己跑的流程。同一个产品可能三种都有。

<a id="first-exercise"></a>
<a id="-第一个练习把会议记录变成可核对的行动表"></a>
## 🛠 第一个练习：把会议记录整理成待办清单
下面是**虚构**（fictional）的会议记录。直接复制到聊天工具就好，别贴私人数据（Private Data）。

```text
只根据下面的会议记录，
把决议和待办整理成表格。
每行都要附一小段原话。

请按顺序列出六列。
决议（Decision）
待办（Action Item）
负责人（Owner）
期限（Due date）
原话（Source sentence）
待确认
（Needs confirmation）

负责人可写姓名或职称。
负责人或期限没写，
只在缺的字段填“未知”，
并在 Needs confirmation
填“是”。
不要猜名字或日期。
不要发送、发到群里
或写回其他系统。

会议记录
团队决定周五发布说明页。
小林会整理常见问题。
客服主管要在 9 月 3 日前
确认回复模板。
要不要发邮件给所有客户，
会后再决定。
```

**你来核对（Human Review）。** 周五要发布的是说明页。小林的期限应该是“未知”。谁负责发布也没写，负责人填“未知”。9 月 3 日前要确认模板的是客服主管。发不发邮件还没决定。分享前，再查一次有没有敏感数据、收件人对不对。

<a id="second-exercise"></a>
## 🛠 第二个练习：看懂一张表
主管问：“这三个月，哪个月卖得最好？”表上只有订单和退货。先自己猜一个月份，再发给助手。数字是虚构的，不用连公司账号。

```text
主管问我：
“这三个月，
哪个月卖得最好？”

只看下面这张表回答。
1. 用三句话说重点。
2. 每一句附上
   用到的数字和算式。
3. 列出这张表
   看不出来的事。
不要猜原因。

月份｜订单｜退货
10 月｜200｜10
11 月｜300｜30
12 月｜160｜4
（12 月只算到 15 日）
```

**拿计算器核对一遍。**

<table align="center">
<thead><tr><th scope="col">月份</th><th scope="col">订单减退货</th><th scope="col">退货占订单</th><th scope="col">平均一天几单</th></tr></thead>
<tbody>
<tr><th scope="row">10 月</th><td>190</td><td>5%</td><td>200 ÷ 31，约 6.5</td></tr>
<tr><th scope="row">11 月</th><td>270</td><td>10%</td><td>300 ÷ 30，等于 10</td></tr>
<tr><th scope="row">12 月</th><td>156</td><td>2.5%</td><td>160 ÷ 15，约 10.7</td></tr>
</tbody>
</table>

**11 月订单最多，扣掉退货也是。12 月平均一天最多。** 两句都对，看你怎么算“卖得好”。12 月只过了半个月，之后订单和退货都还会变。回复时两个答案都写上，再问主管想看哪一种。

**再看它有没有老实说不知道。** 表上没有金额，也没写为什么退货。助手要是说“11 月有促销，所以卖得好”，那是它猜的，别放进报告。

**换成自己的表格前，先问公司能不能发给这个工具。** 可以的话，拿掉客户名字和电话，表头照原样粘贴。

<a id="层级建议"></a>
## 📚 先选一个入口
<div class="reader-route-table" role="region" tabindex="0" aria-label="知识工作者入口比较">
<table align="center">
<thead>
<tr>
<th scope="col" align="left">你的需求</th>
<th scope="col" align="left">先用什么</th>
<th scope="col" align="left">何时升级</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left">偶尔整理公开或已批准的文字</td>
<td align="left"><strong>一次性聊天</strong></td>
<td align="left">同一件事开始反复做时</td>
</tr>
<tr>
<td align="left">从公司 Gmail、Drive、Slack 或 Microsoft 365 找来源</td>
<td align="left">组织批准的 <strong>App／Connector</strong></td>
<td align="left">现成连接器做不到且管理员同意自定义连接时</td>
</tr>
<tr>
<td align="left">每次新 Email／表单都跑相同步骤</td>
<td align="left"><strong>Workflow Automation</strong></td>
<td align="left">测试数据跑通后加入人工批准关卡</td>
</tr>
</tbody>
</table>
</div>

不要因为看见 MCP 就先装 MCP。先问：“现有服务内的 App／Connector 能不能安全完成？”只有需要自定义工具，或要换助手也能用时，才走路线 B，在 [B3](../stages/05-claude-code-ecosystem.zh-Hans.md) 练习接 MCP。

<a id="阅读"></a>
## 📖 必读
1. [OpenAI — Connected apps in ChatGPT](https://help.openai.com/en/articles/11487775-connectors-in)：认识 App 能搜索、同步与执行哪些动作，以及方案、地区与管理员限制。
2. [Anthropic — Skills、Connectors 与 Plugins 目录](https://support.claude.com/en/articles/14328846-browse-skills-connectors-and-plugins-in-one-directory)：先分清三种东西，不把安装当成安全批准。
3. [Google — Gemini Connected Apps](https://support.google.com/gemini/answer/14959807?co=GENIE.Platform%3DDesktop)：确认管理员、账号与 Source 限制，并核对可能过时的回答。
4. [Microsoft — Understand Copilot connectors](https://support.microsoft.com/en-us/microsoft-365-copilot/understand-copilot-connectors)：确认 connector 只会看到用户原本有权限的内容。
5. [Model Context Protocol — Registry](https://modelcontextprotocol.io/registry/about)：官方的 MCP Server 目录，还在预览（Preview）。上架只核对名称和基本资料，不代表代码通过安全审查。
6. [Zapier — Classic Zaps quick start guide](https://help.zapier.com/hc/en-us/articles/22234847450893-Zap-workflows-quick-start-guide)：用 trigger、action、测试与发布理解自动化的基本形状。

<a id="精选-projects"></a>
## ⭐ 精选工具、项目与官方入口
星星是这份教材的推荐度，不是 GitHub 上的星数。云服务先问管理员；自托管工具仍要处理更新、备份、权限与数据流。

<small>资料核查：2026-12-22 UTC</small>

<a id="工作流工具"></a><strong>工作流工具：</strong>重复工作才需要，第一版停在草稿或人工批准关卡。<br>
<a id="知识工作者-skills"></a><strong>知识工作者 Skills：</strong>Skill 是可复用做法，不会自动取得公司系统权限。<br>
<a id="知识管理--个人-ai"></a><strong>知识管理／个人 AI：</strong>自托管不等于数据一定留在本机，还要看模型供应商和 connector 设置。<br>
<a id="对知识工作者有用的-mcp-server"></a><strong>MCP Server：</strong>使用前检查来源、代码、权限、凭证和 action。

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="资源表（分类、用途与限制）">
<table align="center"><thead><tr><th scope="col">分类</th><th scope="col">项目／文档</th><th scope="col">评分</th><th scope="col">用途</th><th scope="col">限制</th></tr></thead>
<tbody><tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">AI 工作空间与组织内 App</th><td><div data-field="entry"><strong><a href="https://help.openai.com/en/articles/11487775-connectors-in">ChatGPT Apps</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">搜索来源或执行允许的动作</div></td><td><div data-field="status">商业；商业云服务</div><div data-field="limits">方案、地区与管理员决定功能；外部动作保留人工确认</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://support.claude.com/en/articles/14328846-browse-skills-connectors-and-plugins-in-one-directory">Claude directory</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">寻找 Skills、Connectors 与 Plugins</div></td><td><div data-field="status">商业；商业云服务</div><div data-field="limits">三者用途不同；组织数据先由管理员批准</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://support.google.com/gemini/answer/14959807?co=GENIE.Platform%3DDesktop">Gemini Connected Apps</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">使用 Gmail、Drive、Calendar 等来源</div></td><td><div data-field="status">商业；商业云服务</div><div data-field="limits">取决于账号与管理员；回答要回到来源核对</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://support.microsoft.com/en-us/microsoft-365-copilot/understand-copilot-connectors">Microsoft 365 Copilot connectors</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">搜索 Microsoft 365 与批准的外部内容</div></td><td><div data-field="status">商业；商业云服务</div><div data-field="limits">只能看到原本有权限的内容；需要管理员设置</div></td></tr></tbody>
<tbody><tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">工作流自动化</th><td><div data-field="entry"><strong><a href="https://github.com/n8n-io/n8n">n8n</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">自托管或云端连接服务与 AI</div></td><td><div data-field="status">活跃；Sustainable Use License</div><div data-field="limits">不是 MIT；自架安全、更新、备份与凭证由你负责</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://academy.make.com/courses/FoundationC01?pc=workflow">Make</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">用可视化 scenario 连接云服务</div></td><td><div data-field="status">商业；商业云服务</div><div data-field="limits">用测试数据；监控运行量、重试与费用</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://learn.microsoft.com/en-us/training/powerplatform/power-automate">Power Automate</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">在 Microsoft 生态建立 trigger 与 action</div></td><td><div data-field="status">商业；商业云服务</div><div data-field="limits">方案、connector 与数据政策由管理员控制</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://help.zapier.com/hc/en-us/articles/22234847450893-Zap-workflows-quick-start-guide">Zapier</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">快速建立云端 App 间的重复流程</div></td><td><div data-field="status">商业；商业云服务</div><div data-field="limits">发布前逐步测试；写回 trigger 来源可能造成无限循环</div></td></tr></tbody>
<tbody><tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">可视化 AI builder</th><td><div data-field="entry"><strong><a href="https://github.com/langflow-ai/langflow">Langflow</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">把 AI、数据与工具流程画成节点</div></td><td><div data-field="status">活跃；MIT</div><div data-field="limits">示例能跑，不代表能正式上线；登录验证、密钥保管和监控都要补上</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://github.com/langgenius/dify">Dify</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">用界面建立 AI workflow、知识库与应用</div></td><td><div data-field="status">活跃；修改版 Apache-2.0</div><div data-field="limits">多租户与移除品牌有额外商用条件</div></td></tr></tbody>
<tbody><tr><th scope="rowgroup" rowspan="3" align="center" valign="middle" width="80">知识工作空间</th><td><div data-field="entry"><strong><a href="https://github.com/khoj-ai/khoj">Khoj</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">自托管个人知识助手与文档问答</div></td><td><div data-field="status">活跃；AGPL-3.0</div><div data-field="limits">确认 AGPL 与数据设置；自托管后仍要管理模型与备份</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://github.com/lobehub/lobehub">LobeHub</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">部署聊天、知识库与团队 AI workspace</div></td><td><div data-field="status">活跃；LobeHub Community License</div><div data-field="limits">开发和分发衍生作品前确认商业授权</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://github.com/Mintplex-Labs/anything-llm">AnythingLLM</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="use">自托管文档问答、workspace 与 agent</div></td><td><div data-field="status">活跃；MIT</div><div data-field="limits">数据是否外发取决于模型供应商、embedder 与 connector 设置</div></td></tr></tbody>
<tbody><tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">Skill 与协议入口</th><td><div data-field="entry"><strong><a href="https://github.com/obra/superpowers">superpowers</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">把头脑风暴、规划与检查做成可复用 Skill</div></td><td><div data-field="status">活跃；MIT</div><div data-field="limits">示例偏开发流程；它不是公司的人工批准关卡，使用前要改成你的规则</div></td></tr><tr><td><div data-field="entry"><strong><a href="https://modelcontextprotocol.io/registry/about">官方 MCP Registry</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="use">查公开 MCP Server 登记的名称、版本和来源</div></td><td><div data-field="status">Preview；官方目录</div><div data-field="limits">核对过名称不等于安全；它不是安全审查，也不是推荐</div></td></tr></tbody></table>
</div>

<a id="可以建的流程按使用频率"></a>
## 🧪 更多办公用法

**选读 · Gemini agent for business** 可从 Google Workspace 启动多步任务。例如，先把 Gmail 里的待办整理进 Sheets，再由你核对。2026-12-09 起分批扩大到全球，开放时间因账号和组织而异。可设置来处理重复任务的 **minis** 仍是预览（[Google Cloud 说明](https://cloud.google.com/blog/products/ai-machine-learning/whats-new-gemini-agent)）。

<small>可用性核查 · 2026-12-11 UTC</small>

<details markdown="1"><summary>进阶办公流程与产品经理用法</summary>

| 工作 | 安全的第一版 | 之后再自动化 |
|---|---|---|
| Email 分流 | 导出几封已去标识的测试信，只生成分类与回信草稿 | 管理员批准来源后才读收件箱；发出前保留人工批准关卡 |
| 会议 → 待办事项 | 用逐字稿整理成表格，每一行都附上原话 | 写进待办系统前，请主持人确认负责人和期限 |
| Weekly report | 人工提供已批准的指标，AI 只整理差异与待办 | 固定抓取数据后，仍保留来源链接与发送前审查 |
| 产品需求 | 把虚构的用户反馈分成问题、证据、假设与下一步 | 连接工单系统前，限制它能动的项目、字段和动作 |
| Knowledge Base | 先对少量文档提出分类草稿 | 批量改标签前先备份，并抽样核对错误分类 |
</details>

## 🙋 账号、费用与常见问题

<details markdown="1"><summary>🔐 账号、数据、权限与费用检查</summary>

- 询问组织是否批准工具、账号、地区和数据用途。
- 只开放工作所需的最小权限；读写分开批准。
- 密钥和密码放在工具保管密码的地方，不贴进对话、文件或截图。
- 用虚构或去标识数据测试；高风险的动作保留人工批准关卡。
- 查看方案、运行次数、模型与存储费用；设置预算提醒。
- 不再使用时停止 workflow、撤销连接，并删除不需要的测试数据。
</details>
<details markdown="1"><summary>🧯 替代方案与排错</summary>

- 找不到资料：先确认自己能否直接打开 Source，再查账号、日期范围、同步与管理员设置。
- 同一份会议记录整理两次，小林的“整理常见问题”出现了两次吗？先比对负责人和工作内容。有会议日期或唯一编号（ID），也一起比对。不确定就先请人确认。使用自动化流程时，再查“新增待办”这个操作（action）会不会又满足触发条件（trigger），让流程重复运行。
- AI 补猜 Owner／Due date：要求每行附 Source sentence，缺资料就填 Needs confirmation。
- 不确定要不要 MCP：先用服务内 App／Connector；只有现成桥接做不到时，再评估 MCP Server。
- 自托管太重：先用组织已批准的云服务；自托管不是隐私与安全的捷径。
</details>

## ✅ 完成检查与下一站
- [ ] 我能指出哪一句是决议，哪一件事还在等人确认。
- [ ] 我说得出“卖得最好”为什么有两个答案，也知道那张表看不出什么。
- [ ] 我能分清用聊天整理数据、连接工具和自动运行的差别。
- [ ] 我查过数据能不能用，也知道怎么让助手在改动数据前先等人批准。
- [ ] 我知道这次要用哪个工具，也知道哪些可以先不装。

**想用手机接着练吗？** 会议没提到期限，朋友约吃饭也常忘了说时间。你可以到 [A1](../tracks/personal/A1-read-messages.zh-Hans.md) 练习找出还要确认的事。想一次核对多封信，可以试试[用助手比价](../CAPSTONE.zh-Hans.md#track-a-project)。

**下一站，挑一个。**

- 每周会议都要整理一次：把步骤[做成 Skill](../tracks/personal/A3-save-the-method.zh-Hans.md)。
- 想让它每周自己开始：先做 A3，再看 [A4 串成流程](../tracks/personal/A4-every-sunday.zh-Hans.md)。发出前会先停下来问你。
- 想接公司的资料：先问[五个问题](../stages/05-claude-code-ecosystem.zh-Hans.md#before-you-connect)。要自己动手接，得先做完路线 B 的 B1–B2，再到 [B3](../stages/05-claude-code-ecosystem.zh-Hans.md) 练只读的连接。
- 想做成同事也能用的工具：走路线 C，从 [C1](../stages/03-tool-use-and-hello-agent.zh-Hans.md) 开始。
