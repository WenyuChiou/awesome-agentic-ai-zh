> [繁體中文](./style-guide.md) | **简体中文** | [English](./style-guide.en.md)

# `awesome-agentic-ai-zh` 写作规范

这份指南是这份 catalog 的**单一真实来源**——术语、entry 结构、license 标注、写作风格、禁用词，全部以这份文件为准。

PR 之前请先读完本文。项目维护者也会用这份指南做 review。

---

## 📋 目录

- [1. 项目 entry schema](#1-项目-entry-schema)
- [2. 推荐星等定义](#2-推荐星等定义)
- [3. 禁用词与替代](#3-禁用词与替代)
- [4. 可保留的英文名词](#4-可保留的英文名词)
- [5. License 标注惯例](#5-license-标注惯例)
- [6. Stage 页面模板](#6-stage-页面模板)
- [7. Branch 页面模板](#7-branch-页面模板)
- [8. 写作风格规范](#8-写作风格规范)
- [9. 链接与引用](#9-链接与引用)

---

## 1. 项目 entry schema

章节页和角色页的资源写成表格的一行，规则见第 6 节的“分组资源表”。[MCP／Skills 目录](mcp-skills-catalog.zh-Hans.md)里的每个 project entry 用下面的格式：

```markdown
### [Repo Name](https://github.com/owner/repo) ⭐⭐⭐⭐

| 字段 | 内容 |
|---|---|
| 语言 | Python |
| License | MIT |
| 推荐度 | ⭐⭐⭐⭐ |

**教什么**：1-2 句话，这个 project 在这个 stage 教什么具体的东西。

**适合谁**：1 句话，谁应该读这个、为什么。

**备注**：1-3 句个人评价。哪里好、哪里弱、哪里可以跳。（可省略）

**怎么跑**：
\`\`\`bash
# 最小安装指令、第一次跑该执行什么
\`\`\`
```

### 必填字段（GitHub repo entry）
对“真实 GitHub repo”的 entry：

- `License`（SPDX ID 或标注例外，见 5）
- `推荐度`（⭐ × N，见 2）
- `教什么`、`适合谁`

### 必填字段（非 repo entry：article / course / video / protocol / documentation）
某些 entry 不是 GitHub repo 而是文章、视频、官方文档、catalog hub。对此类：

- `推荐度`（必填）
- `教什么`、`适合谁`（必填）
- `形式`（必填，标明是 `文章` / `视频` / `课程` / `精选列表` / `规格文件` 等）

范例：`Anthropic — Building Effective Agents` 博客文章用 `形式 = 文章` + 推荐度，不需要 repo 的 License 字段。

### 全站资源选择规则

推荐度是每个 entry 必填的编辑判断。

- 用现行官方文档、规范和 model card 核查事实。
- 新收录的第三方 GitHub repo 在核查时至少要有 **1,000 stars**，再用知名或广泛使用、可动手做的 repo，给读者一条动手路径。供应商官方文档、标准规范、model card 和不可替代的 canonical source 不是第三方 repo，不适用这个门槛。
- 1,000 stars 只是收录门槛，不是质量分数；它不能替代维护、License、安全、相关性与教学价值检查。页面仍不保存会变化的 stars 数字。
- 每个 project 都要说明它教什么、适合谁，以及当前状态或限制。

### 选填字段
- `语言` — 主要编程语言（Python / TypeScript / 中文 等）
- `最后更新` / `状态` — 已停滞或维护放缓时加注
- `备注`、`怎么跑`

### 标题格式
- 用 `### [Repo](url)`；已有上层 H3 分类时，用 `#### [Repo](url)`
- 标题后可接星等：`### [Repo](url) ⭐⭐⭐⭐⭐` 或副标题：`### [Repo](url) ⭐ 官方`

---

## 2. 推荐星等定义

<div align="center" markdown="1">

| 星等 | 含义 | 何时用 |
|:---|:---|:---|
| ⭐⭐⭐⭐⭐ | 必读 / 必做 | 该 stage 不读这个会卡住 |
| ⭐⭐⭐⭐ | 强烈建议 | 深入学该主题的好材料 |
| ⭐⭐⭐ | 扎实范例 | 值得跑一遍、互相对照 |
| ⭐⭐ | 有用参考 | 有兴趣再看 |
| ⭐ | 利基 / 进阶 / 为了完整性 | 多数读者可跳 |

</div>

这些是编辑评分，不是 GitHub stars。只有资源用途、质量或维护状态的查证结果改变时，才能连同理由调整评分。

**准则**：

- 同一个 repo 出现在不同 stage / branch 时，**星等应一致**，链接到里面的某个文件夹也一样（除非有明确 audience-specific 理由，且注明在备注）
- 不要因为“想要看起来推荐”就给高星等。诚实 > 客气
- 商业产品（Grok Build、LangSmith 等）也照同一套标准

---

## 3. 禁用词与替代

这份文件以**简体中文（zh-Hans，中国大陆惯例）** 为准。下表列出常见的 zh-TW 用词与替代。

> 📌 **语言代码惯例（BCP 47 / W3C i18n）**：repo 用 `.zh-Hans.md`（不是 `.zh-CN.md`）标记简体中文档。`Hans` / `Hant` 是 [BCP 47 script subtag](https://www.w3.org/International/articles/language-tags/)，跟地区解耦——简体中文不只用在中国大陆（也用在新加坡、马来西亚），用 `Hans` 比 `CN` 更准确。canonical README 的内容是 **zh-Hant-TW**（繁体中文，台湾惯例），但文件名保持无 suffix 的 `README.md` 作为 GitHub 默认首页。未来若要分地区可再扩成 `zh-Hans-CN` / `zh-Hant-HK` 等。感谢 [@xfq](https://github.com/xfq)（W3C i18n lead）在 [#9](https://github.com/WenyuChiou/awesome-agentic-ai-zh/issues/9) 指出这个问题。

### 繁简用词替换

<div align="center" markdown="1">

| 禁用（zh-TW） | 改用（zh-Hans） |
|:---|:---|
| 使用者 | 用户 |
| 軟體 | 软件 |
| 資料 | 数据 |
| 專案 | 项目 |
| 腳本 | 脚本 |
| 預設 | 默认 |
| 設定 | 设置 |
| 連結 | 链接 |
| 練習 | 练习 |
| 動手 | 动手 |
| 飛書 | 飞书 |
| 個 | 个 |
| 兩 | 两 |
| 「」 | “” |
| 整合 | 集成 |
| 系統 | 系统 |
| 點 | 点 |
| 為 | 为 |
| 過 | 过 |
| 還 | 还 |

</div>

### Overclaim（夸大）用语禁用

<div align="center" markdown="1">

| 禁用 | 改用 |
|:---|:---|
| 全世界最好的 / 业界最强 | 完整的 / 知名的 / 广泛使用的 |
| production-grade（描述教材时） | 教学导向 / 用来学 production pattern 的教材 |
| 首选 / 唯一选择 | 不错的选项 / 入门选择之一 |
| 最紧迫 / 最重要 | （直接不要修饰） |
| 权威参考（除非真的是官方 spec） | 重要参考实现 / 官方示例 |
| 没问题（法律或 license 判断时） | 使用前先读条款 / 条款还是要自己看过 |

</div>

### 中夹英（English-in-Chinese）禁用句型

<div align="center" markdown="1">

| 禁用 | 改用 |
|:---|:---|
| follow 条款 | 遵守条款 |
| ready-made 教材 | 现成可改的教材 |
| Gemini Notebook-like 工具 | 类 Gemini Notebook 的工具 / 类似 Gemini Notebook 的工具 |
| 视觉化 node-based | 视觉化节点式 |
| Anthropic host 的 server | Anthropic 维护的 server |
| coding 流程 | 开发流程 / 程序开发流程 |

</div>

---

## 4. 可保留的英文名词

技术写作中**保留英文**比硬翻译读起来更自然的词：

- `LLM`、`API`、`SDK`、`MCP`
- `agent`、`tool use`、`function calling`、`prompt`、`prompt caching`
- `framework`、`library`、`repo`、`commit`、`PR`、`branch`
- `RAG`、`embedding`、`vector DB`、`retrieval`、`chunk`、`token`
- `streaming`、`async`、`batch`、`webhook`
- `marketplace`、`plugin`、`skill`、`hook`
- `project`、`repo` （可保留也可改用“项目”）
- `production`（指“正式环境”时）— 但本 catalog 多数场合刻意避免（见 3）
- `动手练习`、`hello-world` — 保留

**判准**：技术文件圈读者习惯的英文术语就保留，避免“太政治正确的中文化”。

---

## 5. License 标注惯例

### 常见 license 直写
- `MIT`
- `Apache-2.0`
- `BSD-3-Clause`
- `GPL-3.0`
- `LGPL-3.0`

### 需要加注的特殊情况

<div align="center" markdown="1">

| 情况 | 写法 |
|:---|:---|
| 上游无 SPDX | `NOASSERTION（上游未提供 SPDX；使用前请读 LICENSE）` |
| AGPL（传染性） | `AGPL-3.0` + 备注：`AGPL-3.0 license（传染性开源）— 修改后散布的衍生产品需遵守条款。` |
| 自定义非商用 | `NOASSERTION（自定义非商用）` + 备注：`License 是自定义非商用条款，使用前请先读原始条款。` |
| 多元 license（每个 plugin 自己有） | `NOASSERTION（每个 plugin 独立 license，请看各自目录）` |
| Creative Commons | 直写 `CC-BY-4.0`、`CC-BY-NC-SA-4.0` 等 |

</div>

**规则**：**永远不要**把 license 解读成法律建议。“研究 / 个人使用没问题”这种句子禁用。改成“使用前先读原始条款”。

---

## 6. Stage 页面模板

**读者可能还不知道该问什么（Unknown Unknowns）**

每章找一个容易误解的地方，接着例子问一句，让读者当场就能确认。比如“删了对话，助手就忘了吗？”可以到记忆设置看看。那条记录还在的话，可以在那里删除。三种语言都放在相关步骤旁，让读者直接看到。提供选择时可以用“建议”或“试试看”。费用、权限和安全限制要说清楚。

> 同一个模板适用于两个位置：
>
> - `stages/` — 共用基础（`00`–`02`、`tools-and-skills`）、B3（`05`）、路线 C（`03`、`04`、`06`、`07`）、B、C 共用（`harness-and-loop`、`review-and-trim`）和选修（`07.5`、`08`）
> - `tracks/cli/` — 路线 B 的 B1、B2、B4、B5 也用同一模板。B4 的文件名是 `code-and-test.md`，其余沿用旧的 `A1`–`A3`，站名以页面标题为准

每个 stage（Stage 0 除外）都应该有：

```markdown
# Stage N — 主题

> [English](./0N-slug.en.md) | **简体中文**

[1-2 句话描述这个 stage 的核心问题]

## 📌 学习目标
- bullet 1
- bullet 2
...

## 🧩 先认识核心词

### **正确术语（需要时附中文）**
用一句白话定义。再给一个不会扭曲概念的生活比喻，并说明后面的哪个练习会用到它。

## 🚪 进入条件（Stage 1+ 才需要）
<details markdown="1">
<summary>⏱ 开始前先看：时间、先备工具与预算</summary>

**时间估算**：N-M 周（约 X-Y 小时）

你应该已经：
- ...

</details>

## 📚 必修阅读
先列出 1–3 个完成眼前练习真的会用到的来源。这些链接保持可见，不能只藏在折叠区。

1. [必要链接](url) — 会在哪一步用到
2. ...

<details markdown="1">
<summary>展开：完整阅读顺序与延伸来源</summary>

1. [延伸链接](url) — 描述
2. ...

</details>

## 🛠 动手练习（不是看过就好）

### 练习 N：标题
一句话描述完成后会看到什么。标题留在 details 外，让深链接可见。

<details markdown="1">
<summary>展开详细步骤</summary>

时间、费用、代码、预期输出与疑难排解。

</details>

可运行文件夹必须先提供可直接复制的 PowerShell 指令，再用默认折叠的 `<details>` 提供 macOS/Linux 替代指令；同时提供本地版和云端版脚本，以及不调用 API 的 offline mock tests。SDK 依赖要限制 major version，cloud model 要使用钉住的 model ID；执行前必须验证不受信任的工具名称和参数。Cloud 成本写成 token 公式并标注核对日期，不要假设一个固定金额。不同 framework 的示例各自创建 Python 3.11 `.venv`，不要合并 requirements。测试必须走过核心行为；只验证 import 成功不算通过。

[3-5 个动手练习 items]

## 🎯 精选 Projects

[资源表，规则见第 6 节的“分组资源表”]

## ✅ 进 Stage N+1 前的自我检查
你能不能：

- [ ] ...
- [ ] ...

如果可以 → 进 Stage N+1。
如果不行 → ...

## 💡 接下来（选填，多在最后一个 stage 用）
```

保留标题、成果和第一步可见。次要 `<details>` 默认不加 `open`。每题仍以 Ollama 本地版为主要做法，但不要看到本地版就一律展开：只有它是读者眼前唯一要做的事，而且内容很短时才可加 `open`。长代码和排错默认折叠；Anthropic 云端版也默认折叠。不要把可被链接的 heading 放进 `<details>`，也不要叠超过三层，文档站自动收起的段落和练习各算一层。折叠区块里要分段，就用粗体字当小标题。原来就有的标题改成粗体时，前面留下 `<a id="旧标题的链接名称"></a>`，旧链接才不会断。上百个项目的大型目录不受这条限制。

两种跑法一律叫“本地版”和“云端版”，不要叫 A 和 B，免得读者跟路线 A、路线 B 搞混。C2 第 2、3 题的另一种做法也在本地运行，叫“选用版”。路线 A 用现成的 App，不用准备这些版本。

如果一个进阶主题已有自己的必读、核心术语、练习与精选资源表，应使用可独立阅读的三语页面。概览必须提供可见入口；独立页的页首与页尾都要链接回同语系的 Stage。重要术语、必读与带评分的资源保持可见；只有设置、成本、替代方案与排错折叠。旧 anchor 要落在语意相符的可见 gateway。

### 先看标题，需要再点开

一次看到一大页，读者会觉得很难。所以先给标题，觉得需要的人再点开。

- **README**：标题和一句话留在外面，表格和清单放进 `<details class="readme-fold" markdown="1">`。标题不要放进 `<summary>`，GitHub 的目录和链接才找得到。AI Agent 的说明、三选一、时间安排和共用基础的章节表不折叠，因为三条路线都会用到。
- **教材页**：Markdown 照平常写，不用自己加折叠。文档站建站时会打开开场和第一个 `##`，其他段落只留标题。`🛡`、`⚠`、`🛑` 开头的段落一直打开，整段只有一两句话的也打开。Stage 0–3 是共用基础，核心词和动手练习也直接打开。不到三个 `##`，或一两分钟就看完的页面不折叠。
- **标题要自己说得清楚**：还没点开，就知道这段讲什么、自己需不需要。标题里有术语，后面接一句白话。
- **练习取一个看得懂的名字**：还没点开时，文档站会把这一段的 `###` 列在标题下面（超过四个就列前三个，再写还有几个），并拿掉“练习 1：”。写“换成英文问，词元数会一样吗？”，不要只写“Tokens”。不是练习的说明放到别段，不然会混进这些名字里。
- **一段里有好几个 `###`**：每一个都有好几段内容时，文档站只打开第一个，其他只留标题。像术语表那样，一个只有一两行，就全部列出来。
- **排错、费用和安全提醒放在用得到的地方**：会卡在哪一步，说明就放在那一步旁边。内容比较多，就给它自己的标题。不要接在自我检查后面，那里会跟着自我检查一起折叠。
- **练习一开头先说在哪里做**：“进入条件”会折叠，读者可能没点开。所以在第一题前面写清楚用哪个文件夹，缺文件去哪里拿。
- **上下两段的标题用不同图标**：标题折叠后会一行接一行，图标一样就看不出是两段。文档站会把 `📌`、`🚪` 这些记号换成插图。
- **英文标题只大写第一个单词和专有名词**：写 “Three tools, pick the right one”，不写 “Three Tools, Pick the Right One”。页面最上面的大标题和站名是名称，可以保留原来的大写。
- 点链接、搜索结果或目录，文档站会自己打开那一段。打印时全部展开。

这份规范说的“保持可见”，是指 Markdown 里不放进默认关闭的 `<details>`。文档站的读者点一下标题就看得到。

### 全站白话规则（ELI5）

这条规则适用于整个学习地图。目标是让五岁孩子也能明白“现在要做什么”，但不能牺牲技术准确性，也不要使用幼稚的语气。

- 技术词第一次出现在可见教学文字时，要用**粗体**标出；H1 章名可以直接使用，但正文第一次使用仍要遵守这条规则。接着先说明它的白话用途，再保留正确术语。例如：“让程序获取数据的入口（**API**）”。
- 一句话只讲一个想法。一个步骤只要求一个主要动作。遇到长句、缩写或 jargon，先拆开，或补一句定义。
- 指令、文件名、错误码、模型名称、价格、数字和安全提醒必须保持精确。
- 即使不展开任何 `<details>`，读者也应该知道下一步要做什么，以及成功时会看到什么。
- Review 时抽查可见主线。如果第一次来的读者无法用自己的话说出下一步，就先改写。需要多段的原理移入默认折叠的内容。

### 核心词写法

- 每个完成回溯的 Stage／Track，都要在第一个练习前放一个可见核心词区。核心词名称与最短解释不能放进 `<details>`。
- 每个核心词独立回答四件事：**它是什么**、**它像什么**、**这章用它做什么**、**正确术语是什么**。需要更深原理时，再把补充放进默认折叠区。
- 新建页面或轮到该章进行阅读体验重整时，若核心词有四个以上，或能分成两组以上，不要堆成长串小标题。改用一张保持展开的 HTML 表格，各列固定回答“先处理什么／核心词／白话说法／这一页怎么用”。同一组用独立 `<tbody>` 和真正的 `<th scope="rowgroup" rowspan="N">` 合并；详细限制可在表格后补充，但不可再复制一份同内容的速记清单。尚未轮到重整的既有页面依 stacked PR 顺序迁移，不因新增本规则而一次改写全站。路线 A 的 A1–A4 每站刚好四个词，读者多半用手机看，用三栏、不分组。学生页也一样用三栏，因为四栏在手机上一行只剩两三个字。
- 只收后文、练习或 self-check 真的会用到的关键概念。不要把每个普通名词拉出来凑数，也不能用“太细”当理由删掉 Zero-Shot、Token、MCP 等必要术语。
- 三语的概念、顺序、用途与限制一致；英文名、缩写、指令与规格名称保持精确。
- `scripts/reader-ux-pages.yml` 的 `core_terms` 会记录核心区、第一个练习、三语 term／label、顺序与最低解释长度。加入后只能维持或加强，不能静默移除。

### 概念图写法

- 先在正文用白话定义核心词，再用图整理它们的关系；不要让图片成为读者第一次遇到术语的地方。
- 和主页 README 的主图用同一套设计：白底、粗体深蓝标题、彩色路线接实心箭头、白色圆角站点、上缘深色编号、彩色卡通图标、充足留白，只有一个主要阅读方向。每张图只回答一个核心问题；信息太多时拆成两张，不缩小文字硬塞。
- 教材图用 `node scripts/build-lesson-diagrams.cjs 图名` 生成。文字放在 `scripts/lesson-diagrams.json`，三种语言共用一个版面。图标用 `resources/ui/course/` 那一套，小机器人代表助手，人物代表读者，只放说明内容需要的。中文和英文分行写，或中间空一格。文字重叠、超出框、太小或剩孤字，脚本会报错。
- **顶部 Banner** 沿用原图的插图和三条路线。A 用 Personal Agent，B 用 Coding Agent，C 自己做 Agent。18 秒循环先走共用基础，再依次走 A、B、C，结尾时五个角色一起微微亮起。文字和连线不移动。SVG 自包含，保留静态 PNG、停止／播放和减少动态支持，不提高图片容量上限。CLI 和 MCP 的定义放在 B1 和术语表。附时间的分享图另外画，用 `scripts/build-social-card.cjs`。
- 三语图保持相同画布比例、构图、共同网格、顺序、数字和限制，并分别提供正确语言的图片与 alt text。卡片位置、外边距、内边距和同层高度应一致。
- 图里的精确数字也要有官方依据。没有固定规则时，写“多个”“依模型而异”等诚实文字，不要为了好看造出范围。
- 箭头只走留白通道，不穿过文字、icon 或其他卡片；arrowhead、icon、标签和框线不得互相重叠。同层卡片使用共同网格、等高和一致内边距。
- 逐张以原始尺寸检查安全边距、文字、简繁字形、箭头、共同网格和对比；任何文字、icon、箭头或边框重叠都视为失败。最后运行 image-locale gate 和三语 MkDocs build。
- **角色图** `branch-decision-tree` 共用六张卡片的构图。每张卡片写一件能尝试的事，链接指向同一语言的第一个练习。一次只动一个图标，最后两秒静止。保留延迟加载和静态 PNG。只有这张图和顶部 Banner 使用动画 SVG。
- 文档站会自动为非首屏教学图加入 lazy loading、async decoding 和可用键盘操作的“打开原图”入口；README 顶端 banner 保持 eager，不要在各章重复手写这些 HTML。新增或替换图片必须通过 `scripts/check-image-delivery.py` 的单图、单页、总量和构建后 HTML ratchet，并以 320／375／768／1440 px 人工确认 caption、表格、触控目标和图中文字确实能读。

### Eval 教学写法

- 第一次解释 Eval 时，先说清楚 **Outcome（要得到的结果）**，再依次介绍 **Eval Case、Eval Suite、Reviewed Eval Set**。读者看懂这三层后，再补充 Golden Set／Reference Set 等外部常见叫法。
- 一个 **Eval Case** 不只是输入。完整案例至少要写明输入、初始状态、成功条件、禁止行为、可选参考答案、grader 与 case metadata；没有参考答案时，也要靠明确条件判断结果。
- **Reviewed Eval Set** 是本项目的主要教学名称，指一组由人检查、可重复使用的完整案例。**Golden Set／Reference Set** 的实际含义因团队而异；第一次出现时说明当前来源中的含义，不能直接当成跨供应商标准。
- Golden／Reference Set 用来检查系统，不只是 input，也不等于训练数据或 Few-shot 示例。图中要把 input 画成完整案例的一部分。
- 视需要再补充 **Trial、Grader、Baseline、Regression、Development Set、Holdout Set**。每个词先用白话说明用途，再保留正式术语；重要定义、图、完成条件和学习资源保持可见。
- Development／reference cases 用来反复改进；frozen holdout 只在 release candidate 或最后验证时使用。报告至少记录 dataset version、split、case ID、trial 次数、grader、Outcome／Trajectory 和 baseline。
- 能精确判断就先用 deterministic grader；模型或人工 grader 必须附 rubric 和版本。Regression 要依据多次 trials、预先定义的阈值和失败案例判断，不能把一次随机波动写成必然退步。

### Reader UX ratchet

- 只有在一个章节完成三语迁移和人工复查后，才把它加入 `scripts/reader-ux-pages.yml`。这是逐章收紧规则；尚未整理的页面不必一次通过全部检查。
- `scripts/check-reader-ux.py` 使用保守的 source-level proxy，计算第一次打开页面时可见 Markdown 的非空白字符。默认展开内容与可见 fenced code 会计入；HTML comment 与折叠内容不计入。这是可重复的 ratchet，不是浏览器 DOM 字数。
- 配置会保存各语言的字数上限、允许默认展开的区块数量、必须保持可见的精确 heading／anchor、核心词契约，以及资源表的分组行数。没有重新审查，不得提高上限或删除保护项。
- 自动 gate 只能防止已知的结构倒退。人工 review 仍须确认：不展开任何 `<details>` 时，读者知道要做什么，也知道成功时会看到什么。

### 分组资源表

- 同一分类连续出现两行以上时，改用 HTML `<table>`，并通过 `<th scope="rowgroup" rowspan="N">` 合并分类栏。
- 每个 `<thead>` 列标题 `<th>` 都要加 `scope="col"`。
- 每个分类使用一个独立的 `<tbody>`；分类第一行保留 `<th scope="rowgroup" rowspan="N">`。
- 只合并真正共用的分类。不同分类不能因为状态、Context 或其他文字相同就跨组合并。
- 转换后保留原有资源数量、顺序、链接和三语对应，并用 MkDocs 检查实际渲染。
- 没有重复分类的短表格继续使用 Markdown，避免增加不必要的维护成本。
- 两列资源表使用 `reader-resource-catalog` 容器。文档站在 600 px 以下把分类放成横向标题，资源说明占满宽度；桌面保留合并分类。手机不能靠删列、折叠重要信息、截断或缩字变短。实测资源列至少占表格宽度 90%；GitHub 原生预览不加载本站 CSS，须分开验证。

含模型、价格、context、授权或生命周期状态的页面，把可见核查日期用小字放在受影响的表格或段落附近。只有该内容本身是补充资料时，日期才跟着收起；页首只保留不显示的机器 marker：

```markdown
<small>资料核查：YYYY-MM-DD UTC</small>

<!-- freshness: canonical=stages/0N-slug.md; verified_on=YYYY-MM-DD; scope=models,pricing,availability,deprecations; max_age_days=90 -->
```

日期只写核查范围与日期，不重复加入“资料不会永久正确”等通用提醒。三语 marker 必须完全一致；`canonical` 一律指向繁中主页。官方没有公布的字段写“官方未公布”，不要从第三方榜单反推；第三方 benchmark 只能教读者怎样自行评测。

**Stage 0 例外**。用东京雨天改行程的例子介绍个人助手。查到闭馆就换一家，从查票价到买票要分清工具能力、权限和本人同意。保留四种用途、五个核心词、Harness、四个目标和四项检查。餐费练习可以直接进入，保留三笔明细，更正午餐后分别核对花费和报销金额。读者可直接前往 Stage 1。GitHub 协作图解与 Python 练习各有补充教材，共保留 18 条带评分的资源。可省略“精选 Projects”和“进入条件”。

---

## 7. Branch 页面模板

```markdown
# 给 [audience] — 专业分支

> [English](./for-X.en.md) | **简体中文**

> [← 回到主路线](../README.zh-Hans.md) · 三条路线都可以从这里开始

## 使用情境
- bullet 1
- bullet 2

## 精选 Projects

[资源表，规则见第 6 节的“分组资源表”]

## 必修阅读
1. ...

## 必练流程
- bullet 1
- bullet 2
```

角色页的资源也写成表格的一行，每行至少要有链接、星等和 1–2 句说明。

---

## 8. 写作风格规范

### 写给谁看
- 想象读者是没学过编程的大人。一段只讲一件事，只对一种读者说话
- 句子大多 15–40 字，用“因为、所以、但”把前后接起来。整段都是短句，读起来会很碎
- 请读者做事时，顺便说为什么。例子用生活里会遇到的事，语气用“建议先…”“可以…”

### GitHub 首页和文档站首页，读者不一样

`README*` 是 GitHub 首页，`index*` 是文档站首页。

| | GitHub 首页 | 文档站首页 |
|:---|:---|:---|
| **谁会来** | 多半看得懂代码，想知道这个项目有什么、能不能直接用 | 来学的人，很多用手机，不一定写代码 |
| **一打开先看到** | 徽章、“读教材”和“看代码”两个入口，然后是三选一 | 一句话说明和三个按钮，点下去就是第一个练习 |
| **只放在这里** | 投稿方式、引用格式、许可证、赞助、Star 历史 | 可以点的路线地图、角色卡片和各章卡片 |

- 两边的路线、站名、时间安排、第一个练习和 AI Agent 的说明要一样。其他句子照读者改写。
- 只有文档站看得懂的语法放 `index*`，教材页不要用。教材页在 GitHub 上也有人读。
- 改完版面，在 GitHub 和文档站各看一次。

### 在 GitHub 上会出错的写法

下面四种写法在文档站正常，在 GitHub 上会出错。测试会指出是哪一页：

| 不要这样写 | GitHub 上会看到 | 改成 |
|:---|:---|:---|
| `**切分（Chunking）**是` | `**` 露出来 | `**切分**（Chunking）是` |
| `</details>` 的下一行就是 `## 标题` | `##` 露出来 | 中间空一行 |
| 链接到开头有图标图片或 ⚠️ 这类符号的标题 | 点了不会跳过去 | 在标题上方加一行 `<a id="名称"></a>`，上下各空一行 |
| 图标用 `align="middle"` | 图标比旁边的字低一点 | `align="absmiddle"` |

### 句长
- **单句不超过 60 字**（中文标点计入）
- 太长就断成两句
- 英文 rhythm 强迫塞进中文 = 翻译腔，要避免

### 标点
- **中文用全角**：，。：；“”（）
- **句中夹英文**时，英文前后可以留空格也可以不留，但全文要一致
- **避免 ASCII 逗号 `,`** 在中文句中（会中夹英）

### 主动 vs 被动
- 偏主动句：“Claude 调用工具” ✓
- 避免被动句：“工具被 Claude 调用” ✗

### “你” vs “我们”
- **“你”优先**——这是给读者的学习材料
- “我”用于作者发表意见时：“我建议...”
- 避免“我们”（除了合著者实际存在的场合）

### 连接词
- 偏好简单：“但、所以、因为、不过”
- 避免：“然而、因此、由于、之所以”

---

## 9. 链接与引用

### 角色路线页

完成回溯并加入 `scripts/reader-ux-pages.yml` 的角色页，在每个语系都保留可见主线 `📌 → 🎯 → 🧩 → 🛠 → 📚 → ✅`：先说明这条路线解决什么，再列学习目标、用粗体定义核心词、给出可复制的小任务、提供入口，最后做完成检查。先用白话定义核心词，再保留准确的英文术语；不能因为简化而删除后文会用到的技术词。

第一个任务必须小、可测试、可回滚。若任务会修改文件，要写清 read-only plan、人工批准、diff、test、rollback，以及 agent 不得自行 push／merge／deploy。必修阅读、精选项目、完整五星学习资源和安全警告保持可见；替代方案、费用、进阶流程和排错才放进默认关闭的 `<details markdown="1">`。专门的大型 catalog 可以让每个分类入口与安全边界可见，再让读者按分类展开其中上百项内容。把已有深链接的空 anchor 放到语意对应的新 heading 或 summary 旁，并保留可见的回到主路线链接。

工具的核心身份和 surface 分开写。IDE、CLI、desktop、cloud、CI、SDK 可以同时出现，不能当成互斥分类。OpenRouter 是 Provider／Router，Ollama 是 Model／Runtime，coding agent／harness 是另一条身份轴。

角色页的分组资源表遵守上面的 `rowspan` 规则。三种语系保留相同 URL 顺序、状态、授权、限制和稳定编辑评分（⭐⭐⭐–⭐⭐⭐⭐⭐）；不写易变的 GitHub stars。ELI5 白话仍须保留等价语意、技术名称和安全边界。

### Cookbook

Cookbook 的用途、选择表、核心词、六份 recipe 标题、成果、第一个可复制动作、必读、精选资源和完成检查应保持可见；九个完整步骤／替代路径／排错区块默认折叠，使用闭合的 `<details markdown="1">`，且不得添加 `open`。每个核心词第一次出现时都要用粗体和通俗语言定义；不得把可执行命令或产品名称翻译成另一种东西。

完整资源表固定使用六个独立 `<tbody>`，分类单元格使用 `scope="rowgroup"` 和 `rowspan`。三种语言的 URL、命令、日期、许可证、安全边界和编辑评分必须一致。社区集成必须标明非官方、可能失效，并提供官方 fallback。易变事实附上核查日期，但不得承诺“永远最新”。

### Resources 工具柜入口

`resources/README*` 从读者想做的事开始。先让读者用现成助手试改一行，再提供 AI 陪练、选课和 Python 等入口。GitHub 入门放在表格后，方便第一次接触开源项目的人查阅。用粗体和白话解释 Reference、Guide、Cookbook、Catalog 和 Glossary。教材名称、用途、限制和返回路线保持展开。只折叠延伸阅读和维护规则。标题不写固定总数，正文不列 GitHub stars 或行数。产品更名后，清楚标明旧称。

教材表分成五个 `<tbody>`，依次为 `4／4／3／4／1` 行。用 `scope="rowgroup"` 和 `rowspan` 合并分类。三种语言的链接各自指向对应语言，顺序和意思保持一致。

### Glossary 查词入口

Glossary 的快速地图、工具身份表、每个词的 heading 和一句白话定义保持可见；不能把最短答案藏进 `<details>`。只有 maintainer 完整分类表、来源与核查说明默认折叠。核心词第一次出现在可见文字时继续用**粗体**标出，并保留准确的技术名称。

工具身份表必须分清 Provider API、Router、Model Runtime、Coding Agent／Agent Harness 与 Agent Framework。不要把容易变化的型号、价格、context 或固定 token 换算复制进 Glossary；改为链接有 freshness gate 的章节或官方文档。

### 内部链接
- 章节之间：相对路径 `[C3](04-agent-frameworks.md)`
- Branch ↔ README：`[← 回到主路线](../README.zh-Hans.md)`
- 跨 stage 引用同一 repo：用全名 + 链接，不要只写“之前提过”

### 外部链接
- GitHub repo：`https://github.com/owner/repo` ✓ 不加 trailing slash
- 文章 / 博客：完整 URL，标题用粗体
- 商业产品（Grok Build、Make.com 等）：用官方网址，不是 affiliate
- 正文第一次提到 repo、规范或官方工具时，就加上超链接；不要让初学者看到裸露的 `owner/repo` 后还要自己搜索。完整资源表再补状态、授权、限制与评分。

### 链接文字惯例
- Repo entry 标题：`[owner/repo](url)` 或 `[Project Name](url)`
- 句中引用：`[Repo Name](url)` 或 ``owner/repo``（短引用用 inline code）
- 站内指南：链接文字用那一页标题的名字，例如“术语表”“CLI 助手指南”。读者点进去，才知道没走错
- 链接文字**避免**“点这里”、“按这个”

---

## 相关内部设计文件

这份 style-guide 讲“entry 怎么写”。为什么分这 6 个 branch、为什么是 8 个 stage 这类**设计理由**，见：

- [`branches/DESIGN.md`](../branches/DESIGN.md)—branch 设计笔记（为什么这样切、entry 该放哪）
- [`stages/DESIGN.md`](../stages/DESIGN.md)—stage 设计笔记（为什么这结构、动手练习 怎么挑）
- [`cli-agents-guide.zh-Hans.md`](cli-agents-guide.zh-Hans.md)—cross-cutting CLI agent 比较指南

## 修改本指南

这份指南本身也欢迎 PR。修改前请先开 Issue 讨论——术语决策会影响三语中的许多 entry。

当前 maintainer：[@WenyuChiou](https://github.com/WenyuChiou)。


## 表格：GitHub 与文档站分开验收

- 表格整体居中；合并分类垂直与水平居中，简短评分可居中，长说明左对齐。保留同类分类、完整 URL、限制与星级编辑评分。
- 原生 Markdown 表格可用 `<div align="center" markdown="1">` 包住，表格前后保留空行。没有特别指定对齐的说明列使用 `:---`；只有评分、分类或真正数值列才保留居中／右对齐。不要改到 fenced code 的表格范例。
- 资源目录的列内说明使用 `<div data-field="...">`，不以多个段落的默认间距把每笔资料撑高；字段标签、顺序与内容保留。分类列采用最小实用宽度，不缩小文字或拆成单个字母。
- 文档站 CSS 不会应用到 GitHub。桌面与手机要分别查看 GitHub Markdown 和文档站；横向滚动、列宽、留白、换行、原始信息与重要内容可见性都要检查。没有整页 overflow 不等于已经易读。

桌面资源比较优先采用“分类／项目或文档／推荐度／用途／限制”五栏；同类型用真正的 rowspan 合并。没有推荐评分或限制资料时不编造字段，导航与名词表保留合适的栏数。说明文字靠左，分类与星等可居中。GitHub 保留可横向比较的 Markdown；文档站可在手机和平板改成满宽纵向排列，但仍使用同一份数据。

路线与入口表不要把完整名称挤成孤字换行。按 GitHub 实测设置名称列宽，其他字段仍按内容安排；不能把所有表格硬套同一个数值。长名称、文件名与旧名提示保留可见，文档站手机采用满宽纵向排列。
