# `resources/` 工具柜

<div align="right">
  <a href="./README.md">繁體中文</a> | <strong>简体中文</strong> | <a href="./README.en.md">English</a>
</div>

先想想你卡在哪一步。要安装工具、查名词，还是找个示例跟着做？从下表挑一份需要的指南就好。

## 🧭 你现在卡在哪里？

需要时再看　[开源项目入门](../resources/github-guide.zh-Hans.md) · [第一次运行 Python 示例](../resources/first-python.zh-Hans.md)

<div class="reader-route-table" role="region" tabindex="0" aria-label="依需求选择资源">
<table align="center">
<thead>
<tr>
<th scope="col" align="left">你现在想做什么</th>
<th scope="col" align="left" width="340">先打开这一份</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left">我完全没写过 code，不知道怎么开始</td>
<td align="left"><a href="setup-guide.zh-Hans.md"><code>setup-guide.zh-Hans.md</code></a></td>
</tr>
<tr>
<td align="left">我想按完整学习地图开始</td>
<td align="left"><a href="../README.zh-Hans.md">主页</a> → <a href="../stages/00-foundations.zh-Hans.md">Stage 0</a></td>
</tr>
<tr>
<td align="left">我分不清模型怎么学会、怎么被调整、什么时候只是在生成答案</td>
<td align="left"><a href="model-training-guide.zh-Hans.md"><code>model-training-guide.zh-Hans.md</code></a></td>
</tr>
<tr>
<td align="left">我看到一个词，但不知道意思</td>
<td align="left"><a href="glossary.zh-Hans.md">查词卡</a></td>
</tr>
<tr>
<td align="left">我分不清这四个名字：OpenRouter＝统一模型 API／router；Ollama＝本地模型 runtime；OpenCode／Pi＝coding agent／toolkit</td>
<td align="left"><a href="cli-agents-guide.zh-Hans.md"><code>cli-agents-guide.zh-Hans.md</code></a></td>
</tr>
<tr>
<td align="left">我想做出第一个操作卡（Skill）、工具接头（MCP server）或文档流程</td>
<td align="left"><a href="cookbook.zh-Hans.md">实践食谱</a></td>
</tr>
<tr>
<td align="left">我写了工具说明（tool schema），但模型一直选错工具</td>
<td align="left"><a href="schema-design-cheatsheet.zh-Hans.md"><code>schema-design-cheatsheet.zh-Hans.md</code></a></td>
</tr>
<tr>
<td align="left">我想找能接 Notion、Office、数据库或浏览器的工具</td>
<td align="left"><a href="mcp-skills-catalog.zh-Hans.md"><code>mcp-skills-catalog.zh-Hans.md</code></a></td>
</tr>
<tr>
<td align="left">我想选一门课，或先看证书有没有用</td>
<td align="left"><a href="courses.zh-Hans.md"><code>courses.zh-Hans.md</code></a></td>
</tr>
<tr>
<td align="left">我想知道 agent 是在终端、编辑器、云端还是自己的设备里工作</td>
<td align="left"><a href="agent-paradigms.zh-Hans.md"><code>agent-paradigms.zh-Hans.md</code></a></td>
</tr>
<tr>
<td align="left">我想直接复制一个小助手 agent（subagent）派遣范例</td>
<td align="left"><a href="subagent-cookbook.zh-Hans.md"><code>subagent-cookbook.zh-Hans.md</code></a></td>
</tr>
<tr>
<td align="left">我想自己设计、组合或排查小助手 agent（subagent）</td>
<td align="left"><a href="subagent-advanced.zh-Hans.md"><code>subagent-advanced.zh-Hans.md</code></a></td>
</tr>
<tr>
<td align="left">我想替这个项目写内容或提交 PR</td>
<td align="left"><a href="style-guide.zh-Hans.md"><code>style-guide.zh-Hans.md</code></a></td>
</tr>
</tbody>
</table>
</div>

## 🧩 先分清五个词

- **Reference（参考资料）**：卡住时回来查的补充资料，不是另一条要从头读完的必修课。
- **Guide（指南）**：带你沿着一条清楚路线做选择，告诉你先做什么、下一步去哪里。
- **Cookbook（食谱）**：像食谱一样给你可以跟着做的完整小范例，目标是先做出成果。
- **Catalog（目录）**：把很多工具放在同一处，方便搜索和比较。
- **Glossary（词典）**：先给短定义，再把你送到讲得更完整的章节。

## 📚 全部 12 份参考资料

想找课程、项目或工具？先找到想看的分类，再挑一项试试。

<div class="reader-reference-table" role="region" tabindex="0" aria-label="学习资源比较">
<table align="center">
<thead><tr><th scope="col">类型</th><th scope="col" width="340">文件</th><th scope="col">最适合什么时候看</th><th scope="col">它不负责什么</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">开始与选择</th><td><a href="setup-guide.zh-Hans.md">setup-guide.zh-Hans.md</a></td><td>第一次选择 Web、Desktop、IDE、CLI 或 API</td><td>不取代每个产品的最新官方安装页</td></tr>
<tr><td><a href="glossary.zh-Hans.md">glossary.zh-Hans.md</a></td><td>30 秒查一个名词</td><td>不取代完整章节与实践</td></tr>
<tr><td><a href="cli-agents-guide.zh-Hans.md">cli-agents-guide.zh-Hans.md</a></td><td>分清模型、模型入口（router）、运行环境（runtime）与 coding agent</td><td>不替你自动开放权限或选择付费方案</td></tr>
<tr><td><a href="courses.zh-Hans.md">courses.zh-Hans.md</a></td><td>比较课程、实践深度与证书限制</td><td>不保证证书能换到工作</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">动手与排错</th><td><a href="cookbook.zh-Hans.md">cookbook.zh-Hans.md</a></td><td>制作 Skill、MCP、Office、Gemini Notebook、Zotero 或本地 CLI 工作流</td><td>不把每个主题写成一本长教材</td></tr>
<tr><td><a href="schema-design-cheatsheet.zh-Hans.md">schema-design-cheatsheet.zh-Hans.md</a></td><td>工具选错或参数经常传错</td><td>不教完整 MCP server 安装</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">搜索与定位</th><td><a href="model-training-guide.zh-Hans.md">model-training-guide.zh-Hans.md</a></td><td>分清 Pre-training、Post-training、Fine-tuning 与 Inference</td><td>不是从零训练模型的完整课程</td></tr>
<tr><td><a href="mcp-skills-catalog.zh-Hans.md">mcp-skills-catalog.zh-Hans.md</a></td><td>按工作类型寻找工具接头（MCP server）或操作卡（Skill）</td><td>收录不代表零风险或永远可用</td></tr>
<tr><td><a href="agent-paradigms.zh-Hans.md">agent-paradigms.zh-Hans.md</a></td><td>分清 agent 运行在终端、编辑器、云端还是自己的设备</td><td>不是产品排行榜</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">Subagent 进阶</th><td><a href="subagent-cookbook.zh-Hans.md">subagent-cookbook.zh-Hans.md</a></td><td>先复制一个小助手 agent 的派遣范例</td><td>不解释全部设计原理</td></tr>
<tr><td><a href="subagent-advanced.zh-Hans.md">subagent-advanced.zh-Hans.md</a></td><td>自己设计、组合与排查小助手 agent</td><td>不适合第一次使用 CLI agent 时先读</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">维护项目</th><td><a href="style-guide.zh-Hans.md">style-guide.zh-Hans.md</a></td><td>写 entry、翻译、表格或提交 PR</td><td>不是普通读者的必读内容</td></tr>
</tbody>
</table>
</div>

## 🔁 看完要回哪里？

- 第一次学习：回到 [Stage 0](../stages/00-foundations.zh-Hans.md)。
- 想用 CLI 完成工作：回到 [Track A1](../tracks/cli/A1-cli-intro.zh-Hans.md)。
- 想自己写 Agent：回到 [Stage 3](../stages/03-tool-use-and-hello-agent.zh-Hans.md)。
- 只想重新选择入口：回到 [主页](../README.zh-Hans.md)。

## ✅ 30 秒完成检查

- [ ] 我知道现在只要打开哪一份资料。
- [ ] 我没有把 catalog 当成从头读到尾的课本。
- [ ] 我看完后，知道要回主线的哪一站。

<details markdown="1">
<summary>为什么不把 12 份资料合成一本书？</summary>

因为它们解决不同问题。Glossary 是 30 秒查词，Stage 是几分钟建立概念，Cookbook 是跟着做出成果，Catalog 则是需要时搜索工具。全部混成一本书，读者反而更难找到入口。

想读章节长度的中文教材，可以接着看 [Hello-Agents](https://github.com/datawhalechina/hello-agents)。这个项目负责帮你找路，不重写另一套长教材。

</details>

<details markdown="1">
<summary>Maintainer：三语覆盖与新增 reference 的规则</summary>

上表 12 份资料都有繁中、英文与简中版本。新增 reference 前要同时符合：

1. 它有一个现有文件无法取代的工作。
2. 至少三个 stage、track 或 branch 会需要它。
3. 名词、URL、限制与安全规则能保持三语一致。
4. 如果只服务一个章节，就留在那个章节，不另外开文件。

繁中是主版本：zh-TW 是 canonical。先用官方来源核实；找不到时明确写未知，不要猜。不要保存会不断变化的 GitHub stars、固定总数和行数。

提交修改前，再核对 [MCP／Skills catalog](mcp-skills-catalog.zh-Hans.md)、[Cookbook](cookbook.zh-Hans.md)、[style guide](style-guide.zh-Hans.md) 与 [CONTRIBUTING](../CONTRIBUTING.zh-Hans.md)。

</details>
