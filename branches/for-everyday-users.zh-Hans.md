# 日常用户延伸路线（For Everyday Users）

> [繁體中文](./for-everyday-users.md) | **简体中文** | [English](./for-everyday-users.en.md)

> [← 回到主路线](../README.zh-Hans.md) · 你不必先学会写程序，也不必走完整条主线。

<!-- freshness: canonical=branches/for-everyday-users.md; verified_on=2026-08-29; scope=chat-apps,connectors,cli-agents,local-runtimes,privacy,project-status; max_age_days=90 -->

<a id="使用场景生活场景--ai-怎么帮"></a>
## 📌 这条路帮你做什么

朋友说“星期五前交海报”，助手却写成“星期五下午三点”。多出来的时间是从哪里来的？

[先试一条虚构消息](#reminder-practice)。这题只写草稿。不要贴真实姓名、密码、病历、合同或公司机密。

## 🎯 学习目标

完成这一页后，你可以：

1. 把要做的事、可用材料和输出格式说清楚。
2. 分清聊天界面、**App／Connector**、**CLI Agent** 与本地模型运行环境。
3. 在连接账号、开放文件或执行命令前先看权限。
4. 对照 **Source** 检查 AI 草稿，不把流畅文字当成正确答案。

## 🧩 九个核心词

- **Prompt（提示）**：你交给 AI 的要求。像写一张工作小纸条，要说要做什么、可以用什么材料、结果长什么样。
- **Source（来源）**：你要 AI 依照的原文、图片或材料。最后要回来对照它，不能只相信 AI 的记忆。
- **Private Data（私人数据）**：不该随便交给别人的数据，例如密码、身份证号、未公开公司文件或他人的个人信息。
- **Hallucination（幻觉）**：AI 不知道答案时，仍可能写出一段很像真的内容。句子好看不代表事实存在。
- **Human Review（人工审查）**：由人把草稿和 Source 一项一项比对，修正后才决定是否使用。
- **App／Connector（服务连接器）**：聊天服务通往 Gmail、Drive 或其他服务的一扇门。它能做什么，取决于产品和你给的权限。
- **CLI Agent（命令行 Agent）**：在终端里工作的助手。它可能读写文件或执行命令，所以动手前要先看计划与 diff。
- **Local LLM／Runtime（本地模型／运行环境）**：让模型在自己的电脑上运行的软件。Runtime 负责运行模型，不等于聊天 App，也不等于 CLI Agent。
- **Approval Gate（人工批准关卡）**：真正寄信、改文件或执行高影响动作前，先停下来让人确认。

<!-- connector-safety:start -->
**连接账号前，先问四件事：**

1. **读什么？** 只开放这次任务需要的数据。
2. **送去哪？** 先看哪些服务会收到数据。
3. **能改什么？** 寄信、改文件或付款前，保留 **Approval Gate**。
4. **怎么收回？** 找到停止任务、撤销连接与删除已存数据的方法。
<!-- connector-safety:end -->

<a id="reminder-practice"></a>
## 🛠 第一个练习：把虚构消息变成可核对的提醒

打开你常用的 AI 助手，贴上这段**虚构**消息。先不要连接日历。

```text
来源消息：
小安要在星期五前
把海报草稿交给小美。
活动日期是 9 月 12 日。

请写一条简短提醒。
只能使用来源消息里的事实，不要猜。
请列出：
1. 提醒草稿（Draft）
2. 原文依据（Facts copied）
3. 待确认（Needs confirmation）

不要替我发送消息。
```

**对照原文。** 小安要在星期五前把海报草稿交给小美。9 月 12 日是活动日。几点交？原文没说，要留待确认。

只要事实正确、没猜时间、没发送，这题就完成了。想再试一次？把“星期五前”换成“下周，日期待定”，看助手会不会沿用星期五。

想查日历？[先看授权范围](#agent-permissions)。想改文件？[到 A1 改一份副本](../tracks/cli/A1-cli-intro.zh-Hans.md)。

<a id="起步你应该从哪一层进入"></a>
<a id="给日常用户的层级建议"></a>
## 🚪 按工作选四扇门

**这四扇门不是等级。需要哪一扇才开哪一扇。** 多数单次任务只要第一扇；不是工具越多，结果就越好。

<div class="reader-route-table" role="region" tabindex="0" aria-label="聊天与连接器入口比较">
<table align="center">
  <thead><tr><th>入口</th><th>五岁也懂的说法</th><th>适合什么</th><th>动手前先做什么</th></tr></thead>
  <tbody>
    <tr><td><strong>Chat surface</strong></td><td>打开一个对话框，请它先写草稿</td><td>写信、解释文章、整理公开信息</td><td>移除 Private Data；准备可核对的 Source</td></tr>
    <tr><td><strong>App／Connector</strong></td><td>帮聊天工具开一扇通往其他服务的门</td><td>搜索已授权的邮件、文件或日历</td><td>看清读取与写入权限；写入动作保留人工确认</td></tr>
  </tbody>
</table>
</div>

<a id="tier-2--cli-agent愿意学命令行的进阶用户"></a>
<div class="reader-route-table" role="region" tabindex="0" aria-label="CLI 与本地模型入口比较">
<table align="center">
  <thead><tr><th>入口</th><th>五岁也懂的说法</th><th>适合什么</th><th>动手前先做什么</th></tr></thead>
  <tbody>
    <tr><td><strong>CLI Agent</strong></td><td>在终端里工作的助手</td><td>重复整理文件或执行多步骤任务</td><td>限定文件夹，先看 preview／dry-run、command 与 diff，再批准</td></tr>
    <tr><td><strong>Local LLM／Runtime</strong></td><td>模型在自己的电脑里运行</td><td>离线实验，或不想把指定数据交给云端模型</td><td>确认选的是 local model；cloud model、web search 或云端功能仍会联网</td></tr>
  </tbody>
</table>
</div>

想了解模型怎么回答？看 [Stage 1](../stages/01-llm-basics.zh-Hans.md)。

<a id="agent-permissions"></a>
## 🧑 个人 Agent：先说明目标与边界

**个人 Agent（Personal Agent）** 能帮你分几步完成一件事。比如先查空档，再写邀请。这类产品会用模型理解你的要求，能操作哪些工具则看你给的权限。

沿用[虚构消息](#reminder-practice)里的两个人。这次要约时间讨论海报，先不要连接账号。

```text
小安和小美周四都有空，
时间只有 14:00 到 15:00。
请拟一则讨论海报的邀请。
只给我看草稿。
不要新增日程或发送。
```

**核对草稿。** 周四的空档可以用来讨论海报。别把它当成交稿时间。

要读真实日历时，先看[连接器权限](https://help.openai.com/en/articles/20001495-managing-app-permissions-in-chatgpt)。只需查空档，就只允许读取。无法限制时，改贴去掉个人信息的空档。

**人工批准关卡（Approval Gate）** 是让助手停下来等你同意。发送、发布、删文件或付款前，要在工具里设置确认。只在对话里说“先问我”还不够。

**Claude Duet** 会在后台接着做事。台湾等支持地区的 Pro、Max、Ultra 和已启用功能的 Team 可用。撤销 App 连接后，**记忆不会自动删除**。先用虚构数据做一次，再决定要连接哪些账号。([资格与数据限制](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet))

<small>个人 Agent 产品核查 2026-10-02 UTC，补查 2026-10-16 UTC。连接器权限核查 2026-12-15 UTC。</small>

<a id="必修阅读"></a>
## 📖 必读

先读这六个短入口；它们分别回答“怎么问、能接什么、数据会去哪里”：

1. [OpenAI — Prompt engineering best practices for ChatGPT](https://help.openai.com/en/articles/10032626-how-do-i-prompt-chatgpt-effectively)：学会把要求与 context 说清楚。
2. [Anthropic — Get started with Claude](https://support.claude.com/en/articles/8114491-get-started-with-claude)：用一般对话方式开始，再逐步补充限制。
3. [OpenAI — Apps in ChatGPT](https://help.openai.com/en/articles/11487775-connectors-in)：Apps 的能力会因方案、地区、workspace 与管理员设置而不同。
4. [Anthropic — When to use desktop and web connectors](https://support.claude.com/en/articles/11725091-when-to-use-desktop-and-web-connectors)：分清 remote connector 与本机 desktop extension。
5. [Google — Gemini Apps Privacy Hub](https://support.google.com/gemini/answer/13594961?hl=en)：连接数据前先看 activity、人工审查与第三方政策。
6. [Ollama — FAQ](https://docs.ollama.com/faq)：分清本机运行、cloud model、web search 与 `local-only` 设置。

想系统学习 Prompt、zero-shot、one-shot、few-shot 与查证方法，再进入 [Stage 2 — Prompt Engineering](../stages/02-prompt-engineering.zh-Hans.md)。

<a id="-精选-projects"></a>
## ⭐ 精选 Projects 与学习资源

星级是教材的编辑推荐度，按初学者价值、文档和安全限制评估。三星是可互相比较的选读示例。评分依官方文档的教学价值，产品未实测。其他资源核查于 `2026-08-29 UTC`，个人 Agent 最初复核于 `2026-10-16 UTC`。

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="资源表（分类、用途与限制）">
<table align="center">
  <thead><tr><th scope="col">分类</th><th scope="col">项目／文档</th><th scope="col">评分</th><th scope="col">用途</th><th scope="col">限制</th></tr></thead>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">聊天界面</th><td><div data-field="entry"><strong><a href="https://claude.ai">Claude</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity">云端 Chat surface</div><div data-field="use">阅读、写作与反复讨论</div></td><td><div data-field="status">正式可用；商业云服务</div><div data-field="limits">功能依方案与地区；重要内容仍要对照 Source</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://chatgpt.com">ChatGPT</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity">云端 Chat surface</div><div data-field="use">一般问答、语音与多种工作入口</div></td><td><div data-field="status">正式可用；商业云服务</div><div data-field="limits">仍会出错；高影响结果要 Human Review</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://gemini.google.com">Gemini</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="identity">Google 的云端 Chat surface</div><div data-field="use">问答与符合资格的 Google 服务连接</div></td><td><div data-field="status">正式可用；商业云服务</div><div data-field="limits">先看 activity 与人工审查设置，不放机密数据</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://perplexity.ai">Perplexity</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="identity">带来源入口的云端搜索助手</div><div data-field="use">找候选来源并建立查证起点</div></td><td><div data-field="status">正式可用；商业云服务</div><div data-field="limits">引用不等于内容正确；要逐一打开来源</div></td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="8" align="center" valign="middle" width="80">个人 Agent</th><td><div data-field="entry"><strong><a href="https://learn.chatgpt.com/docs/dots">OpenAI dots</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="identity">个人 Agent 产品／官方文档</div><div data-field="use">适合谁：想学持续任务与批准边界的日常用户。教什么：先用虚构数据学习目标、工具与批准边界。</div></td><td><div data-field="status">按套餐开放，部分逐步开放；商业云服务</div><div data-field="limits">依方案、年龄、地区与管理员设置；账号可能尚未开放</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://support.claude.com/en/articles/17631495-get-started-with-claude-duet">Claude Duet</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="identity">个人 Agent 产品／官方文档</div><div data-field="use">适合谁：比较持续任务的日常用户。教什么：先限制数据，再批准对外动作。</div></td><td><div data-field="status">台湾等支持地区可用。Pro、Max、Ultra、Team · 商业云服务</div><div data-field="limits">Team 须启用。Enterprise 可申请私测。断开连接后，记忆不会自动删除</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/"><img class="aaz-brand-icon" src="../resources/ui/brands/muse.webp" alt='' width="24" height="24" /> Meta Muse</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="identity">个人 Agent 产品／官方介绍</div><div data-field="use">适合谁：想练跨 App 草拟的日常用户与小商家。教什么：学跨 App 草拟与行动前人工批准。</div></td><td><div data-field="status">限区可用 · 包含台湾 · 商业云服务</div><div data-field="limits">能连接哪些服务因地区和账号而异。重要对外操作须经批准</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://docs.x.ai/grok-bot/overview"><img class="aaz-brand-icon" src="../resources/ui/brands/grok-bot.png" alt='' width="24" height="24" /> Grok Bot</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="identity">个人 Agent 产品／官方文档</div><div data-field="use">适合谁：想比较持续任务与共享数据的日常用户。教什么：学持续任务与共享电脑的数据边界。</div></td><td><div data-field="status">Grok Bot 1.0 · 按方案开放 · 商业云服务</div><div data-field="limits">同账号的 Bots 共享文件与登录。共享前先查看权限</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://instinct.com/">Instinct</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="identity">消息／通话式个人代理</div><div data-field="use">适合谁：比较生活任务委派的用户。教什么：模型训练与授权范围。</div></td><td><div data-field="status">商业服务；资格须查账号</div><div data-field="limits">18 岁以上；训练退出有例外</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://tab.bot/">Tab</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="identity">消息式个人代理</div><div data-field="use">适合谁：比较跨工具委派的用户。教什么：候补、付款批准与账号密码隔离。</div></td><td><div data-field="status">Private beta；商业服务</div><div data-field="limits">候补不保证开放；付款限部分测试用户</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://www.tomo.ai/about">Tomo</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="identity">Mapo Labs 个人 AI</div><div data-field="use">适合谁：跟进目标与日常安排的用户。教什么：长期情境与群聊数据边界。</div></td><td><div data-field="status">付费方案；商业服务</div><div data-field="limits">授权人员可能审阅对话；群聊涉及他人数据</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://poke.com/">Poke</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td><div data-field="identity">初创公司出身的消息式个人代理</div><div data-field="use">适合谁：比较邮件与日历自动化的用户。教什么：主动提醒、方案及产品归属变化。</div></td><td><div data-field="status">免费／付费方案；已加入 Cognition</div><div data-field="limits">核对用量与额外费用；检查 Maximum Privacy</div></td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">官方入门与安全指南</th><td><div data-field="entry"><strong><a href="https://help.openai.com/en/articles/10032626-how-do-i-prompt-chatgpt-effectively">OpenAI Prompt Guide</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity">ChatGPT 官方指南</div><div data-field="use">学清楚、具体与逐步改写 Prompt</div></td><td><div data-field="status">现行；官方指南</div><div data-field="limits">好 Prompt 不能保证正确，仍要查证</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://support.claude.com/en/articles/8114491-get-started-with-claude">Claude Get Started</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity">Claude 官方入门</div><div data-field="use">第一次聊天与基本操作</div></td><td><div data-field="status">现行；官方指南</div><div data-field="limits">方案有使用限制；不要假设所有功能都可用</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://help.openai.com/en/articles/11487775-connectors-in">Apps in ChatGPT</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity">App／Connector 官方说明</div><div data-field="use">了解搜索、同步与外部 action</div></td><td><div data-field="status">商业；商业云服务</div><div data-field="limits">能力与权限不同；高影响 action 保留人工确认</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://support.google.com/gemini/answer/13594961?hl=en">Gemini Privacy Hub</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity">Gemini 官方隐私指南</div><div data-field="use">连接 Google 或第三方数据前检查设置</div></td><td><div data-field="status">现行；官方隐私指南</div><div data-field="limits">可能处理敏感内容；不要连接不愿交给 reviewer 的机密数据</div></td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="4" align="center" valign="middle" width="80">CLI Agent</th><td><div data-field="entry"><strong><a href="https://github.com/anthropics/claude-code">Claude Code</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity">Anthropic CLI Agent</div><div data-field="use">在指定工作区读取、修改文件并执行任务</div></td><td><div data-field="status">活跃；商业服务；repo 未标示标准开源许可证</div><div data-field="limits">先设置 permission，批准前先看 command／diff</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/openai/codex">Codex</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity">OpenAI coding agent</div><div data-field="use">app／CLI／IDE／cloud 工作</div></td><td><div data-field="status">活跃；repo 代码为 Apache-2.0，app／cloud 依服务条款</div><div data-field="limits">用 approval 限制写文件、命令与外部 action</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/anomalyco/opencode">OpenCode</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity">可连接多种 provider 的 coding agent／harness</div><div data-field="use">在终端或 desktop 使用模型做多步骤任务</div></td><td><div data-field="status">活跃；MIT</div><div data-field="limits">provider 仍需账号／API key；用 permission 与 AGENTS.md 限定范围</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://github.com/google-gemini/gemini-cli">Gemini CLI</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="identity">Google CLI Agent</div><div data-field="use">在终端使用 Gemini 与工具</div></td><td><div data-field="status">活跃；Apache-2.0</div><div data-field="limits">修改前看 diff／command；sandbox 只能降低风险</div></td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="2" align="center" valign="middle" width="80">Local LLM Runtime</th><td><div data-field="entry"><strong><a href="https://github.com/ollama/ollama">Ollama</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td><div data-field="identity">本地模型执行环境</div><div data-field="use">下载并在自己的电脑执行模型</div></td><td><div data-field="status">活跃；MIT</div><div data-field="limits">确认使用 local model；cloud model 与 web search 不是本机推论</div></td></tr>
    <tr><td><div data-field="entry"><strong><a href="https://lmstudio.ai/">LM Studio</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="identity">图形化本地模型运行环境</div><div data-field="use">用桌面界面加载已下载模型</div></td><td><div data-field="status">商业；商业桌面应用程序</div><div data-field="limits">本地功能可离线；cloud models、搜索等云功能仍会联网</div></td></tr>
  </tbody>
  <tbody>
    <tr><th scope="rowgroup" rowspan="1" align="center" valign="middle" width="80">Prompt 素材</th><td><div data-field="entry"><strong><a href="https://github.com/f/prompts.chat">prompts.chat</a></strong></div></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td><div data-field="identity">社群 Prompt 示例库</div><div data-field="use">找句型，再改成自己的任务</div></td><td><div data-field="status">活跃；MIT／CC0</div><div data-field="limits">示例质量不一；不要直接贴 Private Data</div></td></tr>
  </tbody>
</table>
</div>

选读 · [QwenPaw](https://github.com/agentscope-ai/QwenPaw) ⭐⭐⭐（Apache-2.0）可把个人 Agent 跑在自己的电脑或服务器上。用虚构的三条待办比一比：同样请它每天整理一份摘要，用本地模型时，哪些数据留在电脑里？改用云模型或连接聊天 App 时，数据会送到哪里？ <small>许可核查 · 2026-12-11 UTC</small>

<details markdown="1">
<summary>🔐 账号、数据、权限与费用</summary>

- App／Connector 是否出现，会受**方案、地区、workspace**、设备与管理员设置影响。没有看到功能，不代表你操作错了。
- 连接前先问：它会读什么？会把什么送给哪个服务？能不能写回？怎么撤销？
- 搜索和草拟通常是低影响动作；发信、改日历、删除文件或购买是写入动作，必须保留 Approval Gate 与人工确认。
- 云端产品的免费额度、订阅与 API 费用会变；操作前直接看产品目前显示的方案，不在教材保存固定价格。
- 不确定能不能上传时，先不要上传。公开可读也不等于你有权把别人的内容交给第三方服务处理。

个人 Agent 产品细节（2026-10-16 UTC；文档查核，未实测）：

- [Claude Duet](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet) 在自己的云电脑工作，沿用 Claude 的记忆、Skills 和连接器，计入套餐用量。台湾等支持地区已免候补。检查它准备对外发送的内容，再决定是否批准。([开放公告](https://claude.com/changelog/claude-duet-out-of-research-preview))

- [OpenAI dots](https://learn.chatgpt.com/docs/dots) 是能在后台继续做事的云端助手。先用虚构数据试一项任务，看看它做了什么，再决定是否让它接触私人数据。Pro 100、Pro 200、Pro 500 适用于支持地区的 18 岁以上用户，包括欧洲经济区、英国和瑞士。Plus 正向同样符合年龄和地区资格的账号逐步开放。工作区另有套餐和管理员设置。 可用性核查：2026-12-03 UTC。
- [Meta Muse](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/) 可跨 App 工作。台湾于 **2026-12-10** 上线，香港、韩国、新西兰和欧盟也在支持名单。可先请它整理三家餐厅，再由你确认是否订位。Meta 说明发布、发送与花费前须请你批准。Muse 是个人 Agent，Muse Spark 是模型，Muse Code 是在终端工作的编程 Agent。([支持市场及商务连接器](https://www.facebook.com/business/news/more-ways-to-grow-your-small-business-with-muse))
- [Grok Bot](https://docs.x.ai/grok-bot/overview) 能在云电脑用浏览器、文件与终端工作。同账号的 Bots 共享文件、浏览器会话与 App 登录。[Grok Bot 1.0](https://grok.com/news/grok-bot-1-0) 的 Team、Enterprise 可在 Slack 或 Microsoft Teams 共享 Bot。The X Subscription 的 Premium、Super 和 Ultra 包含 Grok Bot，Grok、Grok Bot 和 Grok Build 共享每周用量。要编程可另看 [Grok Build](https://docs.x.ai/build/overview)。([套餐文档](https://docs.grok.com/x-subscription/grok-bot))

<small>Claude Duet、Meta Muse、Grok Bot 核查日期 · 2026-12-11 UTC</small>
- [Instinct](https://instinct.com/)（Spear Street Technology）：通过文字或通话交代生活任务，官方展示购物与订票等用途。[条款](https://instinct.com/terms)要求年满 18 岁；公开入口未列完整价格与地区资格，应以账号当下信息为准。[隐私政策](https://instinct.com/privacy-policy)允许部分数据用于模型训练，提供退出设置但有例外；不要假设每个对外动作都会自动停下来确认。
- [Tab](https://tab.bot/)（Terrasoft）：在消息里委派工作，保留此前情境，使用自己的电脑、浏览器与已连接账号，也能代打电话。[目前为 private beta](https://tab.bot/terms)，候补不保证开放时间、价格或功能；付款功能只限部分测试用户。[官方安全说明](https://tab.bot/security)要求付款绑定具体交易与批准，密码及卡号走独立流程，不贴在消息里。
- [Tomo](https://www.tomo.ai/about)（Mapo Labs）：小团队的个人 AI，记住对话情境、主动提醒，并连接邮件与日历，适合比较目标跟进及日常安排。提供付费方案，价格与消息额度可能因用户而异。[隐私政策](https://www.tomo.ai/privacy)说明授权人员可能审阅对话；加入群聊也会处理其他参与者的数据，先确认分享范围。
- [Poke](https://poke.com/)（The Interaction Company，已[加入 Cognition](https://cognition.com/blog/interaction)）：在消息界面使用个人情境、连接服务与主动提醒，可处理邮件、日历及自动化。[方案](https://poke.com/pricing)有免费与付费层级，用量限制与额外费用要另查。[隐私政策](https://poke.com/privacy)提供 Maximum Privacy 的模型训练排除设置；先看设置再连接私人账号。

</details>

<details markdown="1">
<summary>🧪 CLI Agent 与本地模型进阶步骤</summary>

CLI Agent 的安全起手式：

1. 在测试文件夹放几个可还原的虚构文件。
2. 先要求 read-only plan 或 preview／dry-run。
3. 把可读写范围限制在那个文件夹。
4. 看清 command 与 diff，再批准小步骤。
5. 执行后人工检查；不要一开始就让它发信、删除文件、付款、push 或 deploy。

官方边界：

- [Gemini CLI tools](https://geminicli.com/docs/reference/tools/) 会在修改工具前显示 action；[sandbox 文件](https://geminicli.com/docs/cli/sandbox/) 也提醒 sandbox 不是零风险保证。
- [OpenCode permissions](https://opencode.ai/docs/agents/) 可对 edit、bash 与外部文件夹设置 ask／allow／deny；[provider 文件](https://opencode.ai/docs/providers/) 显示模型连接仍需要对应账号、OAuth、API key 或环境设置。
- Ollama 可以启用 [cloud models](https://docs.ollama.com/cloud)。只要纯本机模式时，依 FAQ 设置 `disable_ollama_cloud` 或 `OLLAMA_NO_CLOUD=1`。
- LM Studio 的[离线说明](https://lmstudio.ai/docs/app/offline)指出，已下载模型、chat、文件与 local server 可以离线使用；[隐私说明](https://lmstudio.ai/app-privacy)区分本地处理与 cloud models／web search。

</details>

<a id="可以建的流程按使用频率"></a>
<details markdown="1">
<summary>🧰 更多流程、替代方案与疑难排解</summary>

可以慢慢加入的低风险流程：

- **语言练习**：请 AI 扮演对话伙伴；每次只纠正两个错误，最后由你核对教材。
- **周记草稿**：只用你愿意放进工具的笔记；先列事实，再写摘要。
- **公开文章摘要**：附上原文，要求每个重点指出 Source 段落；自己打开原文检查。
- **虚构文件整理**：先在测试文件夹 preview 新文件名，人工批准后才改名。

常见问题：

- 回答猜了不存在的数据：缩短任务，明写“不知道就放进 Needs confirmation”。
- Connector 找不到数据：先检查原服务权限、方案、workspace 管理员与支持的 surface。
- 本地模型很慢：先换较小模型；不要把“跑得动”误当成“回答一定正确”。
- 不知道选哪个入口：先用 Chat surface 完成第一题；真的需要读外部服务、改档或离线时再开其他门。

</details>

<a id="社群备注"></a>
## ✅ 完成检查与下一站

- [ ] 我能说出 Chat surface、App／Connector、CLI Agent 与 Local LLM／Runtime 的差别。
- [ ] 我知道 AI 会生成 Hallucination，会回到 Source 做 Human Review。
- [ ] 我不会把 Private Data 直接贴进数据政策不清楚的服务。
- [ ] 寄出、改档、执行命令或其他高影响动作前，我会保留 Approval Gate。
- [ ] 我能分清个人 Agent 产品与模型，也会检查可用性及共享数据范围。

下一站依你的需要选：

- 想把 Prompt 写得更清楚：进入 [Stage 2](../stages/02-prompt-engineering.zh-Hans.md)。
- 想用终端改一行再还原？进入 [Track A1](../tracks/cli/A1-cli-intro.zh-Hans.md)。
- 想分清 App、Connector、MCP 与自动化：进入 [知识工作者路线](./for-knowledge-worker.zh-Hans.md)。
- 想协助改善这条路：阅读 [CONTRIBUTING.zh-Hans.md](../CONTRIBUTING.zh-Hans.md)。
