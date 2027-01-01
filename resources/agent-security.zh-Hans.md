# Agent 安全入门：重要动作先问人

> [繁體中文](./agent-security.md) | **简体中文** | [English](./agent-security.en.md)

假设 AI 帮你找三份资料、写一份摘要。它可以读资料和写草稿。要把摘要发出去，先让你看过并同意。

## 📌 学习目标

- 看出哪些事可以让 AI 自己做，哪些事要先问人。
- 连接新工具前，查清楚它能接触什么，以及数据会去哪里。
- **路线 C**：看测试记录，确认拒绝时没有发布，重跑时没有多发布一次。

## 🧩 先认识三个核心词

- **最小权限（Least Privilege）**：只给用得上的钥匙。写摘要只要能读资料，不必给它删文件的权限。
- **人工批准（Human Approval）**：动手前让人确认。系统先停下来，让你看清楚要发什么、发到哪里。得到同意后才发布。
- **执行记录（Execution Log）** 可以用来核对程序允许了哪些操作、拦下了哪些请求，以及工具有没有实际运行。记录里不该有密码或密钥。

## 🧭 跟着同一个例子走

走路线 B？读第 3 步就好，再回到原本那一页。第 1、2、4 步是路线 C 的程序练习。

1. [C2：查资料、记偏好](../stages/06-memory-rag.zh-Hans.md)。资料里可能夹一句很像你偏好的话。存进长期记忆前，先看是谁说的。选做的[长期记忆练习](../examples/stage-6/05-long-term-memory/README.zh-Hans.md#memory-source)用离线测试示范怎么拦，也列出拦不住的情况。
2. [C3：设计工具权限](../stages/04-agent-frameworks.zh-Hans.md)。让 AI 读指定资料，发布前由程序停下来等你。
3. [B3：连接工具前先检查](../stages/05-claude-code-ecosystem.zh-Hans.md)。程序可以通过**模型上下文协议（Model Context Protocol，MCP）** 连接工具。别人分享的**技能（Skill）** 会告诉助手怎么做，也可能附带程序。可以先读说明和程序，看看需要哪些权限。只想整理摘要，为什么要读通讯录？想不出理由，就先别授权。
4. [C4：动手验证](../stages/07-multi-agent-production.zh-Hans.md)。再试选做的“先停下、存好，再安全地继续”，看到 `8/8 passed` 就表示离线测试通过。再照[手动步骤](../examples/stage-7/06-safe-execution/README.zh-Hans.md)批准一次、拒绝一次，看记录里各多了几条。都不用密钥。

**关键习惯**：网页、文件和工具传回的内容都当成资料。要执行什么，仍由程序依权限和批准结果决定。参考[选修章：提示注入](../stages/08-agent-interfaces.zh-Hans.md)。

## 📚 建议阅读

- [OWASP Agent 应用风险指南](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)：先看工具权限、第三方组件和人工批准的风险。
- [MCP 官方安全指南](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)：接外部工具时，用它查权限、凭证和本地执行的注意事项。

## ✅ 完成检查

- [ ] 我能指出谁会在发布前停下流程。
- [ ] 我能说出工具可以读、改与发出的数据，以及怎么停用它。
- [ ] **路线 C**：我照手动步骤核对过记录，拒绝没有多出一条，批准后重跑仍然只有 1 条。
