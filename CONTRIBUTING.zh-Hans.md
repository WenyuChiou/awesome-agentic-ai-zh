# 贡献指南

> [繁體中文](./CONTRIBUTING.md) | **简体中文** | [English](./CONTRIBUTING.en.md)

谢谢你考虑贡献。**这是一份精选的学习路线图，不是百科目录。质量 > 数量。**

这个 repo **本来就是设计给社区一起改进的**。一个人整理，永远跟不上 AI Agent 生态的变化。维护者一季度检查一次不够，需要更多人一起看。

这份教材分**三条路线**：**路线 A** 用 Personal Agent（`branches/for-everyday-users.md`）、**路线 B** 用 Coding Agent（`tracks/cli/` 和 `stages/05`）、**路线 C** 自己做 Agent（`stages/03`、`04`、`06`、`07`）。贡献时请注明你动的是哪条路线，三条的读者不一样。

## 🚪 第一次贡献：好上手的 5 个切入点

不确定从哪开始？挑一个你 30 分钟内能做完的：

1. **🐛 回报过时 entry**：跑 `python scripts/check-repository-freshness.py full`，把归档、停用、搬家或 License 不一致的证据放进 issue
2. **🔗 修一个失效链接**：你读某一章时链接 404 了，直接 PR 改
3. **✍️ 补一句安装提醒**：资源表里的 project 你跑过，就把会卡住的地方写进“限制”那一栏
4. **🌏 修正三语镜像**：对照繁中、简中和英文，把意思不同、链接不同或翻译不顺的地方改好
5. **💬 对某个 entry 加个人笔记**：你跑过 `练习 3` 卡某个地方，补一句“注意：xxx”

这 5 种都不用先读完整份 style guide，范围小、容易检查，适合第一次贡献。

> 🧪 **想跑 walkthrough / build script / CI workflow 第一次？** 看 [`.github/TESTING-STATUS.md`](.github/TESTING-STATUS.md)。这份**如实写出**哪些程序维护者真的跑过、哪些只检查过语法、哪些完全没测。第一个踩到坑的人开 issue 或 PR，就是最有价值的贡献。

## 我们接受什么

### 高价值 PR
- **新增 project** 到某一章，并说明它为什么适合那一章
- **补齐或修正三语内容**；繁中先定稿，再让英文和简中表达同一件事
- **标记停滞 / 失维护的 project**（请先开 issue）
- **改善现有 project 的策展备注**（让“教什么”说明更清楚）
- **重新整理** 某一章的内部顺序，如果现在的顺序不符合学习进程

### 较低优先（仍然欢迎）
- 错字修正
- 链接修正（请先用 `curl -I` 验证）
- 章节介绍文字优化

### 不接受
- 没有策展理由的批量加 repo
- 没有教学价值的自我推销
- 没有文档的 project
- 没明确 license 的 project

## 怎么新增一个 project

章节页的资源放在表格里。在那张表补一行，各栏照现有的表头填：分类、项目／文档、评分、用途、限制。

收进 [MCP／Skills 目录](resources/mcp-skills-catalog.zh-Hans.md)的工具，照这个格式：

```markdown
### [Project Name](url)

| 字段 | 内容 |
|---|---|
| 语言 | Python / TS / etc. |
| License | MIT / Apache 2 / ... |
| 推荐度 | ⭐⭐⭐⭐ |

**教什么**：核心学习一句话总结。

**适合谁**：谁应该读这个、为什么。

**备注**：1-3 句的个人评价。哪里好、哪里弱、哪里可以跳。

**怎么跑**：
\`\`\`bash
# 最小安装 / 第一次跑的指令
\`\`\`
```

## 策展标准

值得列入的 project 必须：

1. **有维护**：最近 6 个月内有 commit，或明确标示“stable, no longer maintained”
2. **有 hello-world 文件**：读者应该能在 30 分钟内把东西跑起来
3. **明确 license**：MIT、Apache 2、BSD 或类似。避免没 license 的 repo。
4. **可信赖的维护者**：知名组织、公司，或有口碑的个人
5. **够多人在用**：第三方 GitHub repo 在审查时至少要有 1,000 stars。官方文档、标准规范、model card 和不可替代的原始来源除外。过了门槛也不保证收录，还要看它教什么。

**大厂官方 AI 工具例外**：已知大型供应商的官方工具与文档，不受上述 30 分钟入门门槛限制。
例如 OpenAI、Anthropic、Google、Meta 与 xAI 的官方来源。这不适用于第三方包装或社区 repo。

仍须确认教学用途、现行官方来源、状态与访问限制。未实测时要明写“官方动态／未实测参考”，不得标成已验证实践推荐。
其他策展、授权、安全、三语及测试要求照常。

自动检查会合并同一个 repo 的重复链接，查看它是否搬家、归档、停用，以及 GitHub 显示的 SPDX license。半年没有 push 只是在提醒你再看一眼：稳定而且仍有教学价值的项目可以保留，但要把状态写清楚。如果 GitHub API 暂时无法回答，结果会标成“无法确认”，不会假装一切正常。

## 三语风格

- **繁中（Traditional Chinese, zh-TW）为正本**；英文（`*.en.md`）和简中（`*.zh-Hans.md`）是正式镜像。
- 修改已有三语版本的公开教材时，PR 必须同时更新三语。如果你只会一种语言，请在 issue 提供证据和建议文字，让维护者安排完整同步。
- 三语的概念、URL、数字、推荐度、安全限制和完成条件必须一致。
- **自然翻译**，不要逐字对译。技术词如果直接用英文比较自然，就保留英文（“使用 LangGraph 建 multi-agent 系统”）。
- **完整风格规范请看 [`resources/style-guide.zh-Hans.md`](resources/style-guide.zh-Hans.md)**——禁用词、entry schema、license 标注惯例、写作风格、推荐星等定义都在里面。PR 之前请先读。

## 流程

1. 新 project 或大幅重组请先开 issue
2. 一次一章，PR 范围要聚焦
3. 等审查（通常 7 天）
4. 审查的人可能会问你：“这个 project 为什么适合这一章？”

## 要避免的反模式

- ❌ “leverage”、“delve”、“comprehensive”、“robust”（LLM tell）
- ❌ 过度营销（“revolutionary”、“game-changing”）
- ❌ 只因为热门就列上来
- ❌ 大段引用 project 自己的营销文案

## 担任 Stage / Branch 维护者

除了交一次性 PR，也欢迎担任**某一章或某个角色页的长期维护者**：定期检查内容、处理那一页的 issue、把关 PR。

自荐流程：

1. 开一个 issue，标题写章节代号，例如 `[maintainer] C4 — your-handle`。角色页写 `[maintainer] for-X branch — your-handle`
2. 讲清楚你愿意维护多久（建议至少一季度 = 3 个月）
3. 简述你在这个领域的背景

章节代号和目前的维护者都在 [`CONTRIBUTORS.md`](CONTRIBUTORS.md)。

## License

贡献即代表你同意你的内容以 MIT 授权。
