# A2 — 那天有空吗？

> [繁體中文](./A2-check-calendar.md) | **简体中文** | [English](./A2-check-calendar.en.md)

<!-- freshness: canonical=tracks/personal/A2-check-calendar.md; verified_on=2026-12-31; scope=calendar-connectors,permissions,free-plans; max_age_days=90 -->

> <a href="./A1-read-messages.zh-Hans.md">← A1 这周好多消息</a> · **路线 A · 用 Personal Agent** · <a href="./A3-save-the-method.zh-Hans.md">下一站：A3 存成 Skill →</a>

牙医星期一以前要答案。周四下午三点，还是周五早上十点？

A1 的助手建议周五早上，可是它没看过你的日历。这一站先把日程贴给它看，再让它自己去看，最后把权限收回来。

<table align="center">
<tbody>
<tr><th scope="row">周五 10:00</th><td>撞上客户汇报</td></tr>
<tr><th scope="row">周四 15:00</th><td>四点要接孩子<br>不知道洗牙要多久</td></tr>
<tr><th scope="row">可以改问</th><td>周五下午两点以后</td></tr>
</tbody>
</table>

**对完日历，会知道这三件事。** 可以直接[开始练习](#calendar-paste)。还不想连账号，做完练习 1 就能往 A3 走。

## 📌 学习目标

- 拿消息跟日历对一次，找出撞上的时间。
- 连账号前，先看清楚它能看什么、改什么。
- 确认助手真的看过日历，不是靠猜的。
- 用完把权限收回来，再检查一次。

![上排是周四：三点洗牙，四点接孩子，不知道来不来得及。下排是周五：十点的洗牙撞上客户汇报，下午是空的。](../../resources/diagrams/week-calendar.zh-Hans.png)

## 🚪 进入条件

做过 [A1](./A1-read-messages.zh-Hans.md)，手头有那份“下周清单”。

练习 2、3 需要 Google 日历，还有能连日历的助手。哪一家可以，看 [A1 的表](./A1-read-messages.zh-Hans.md#choose-assistant)。

<details markdown="1">
<summary>要花多久？会收费吗？</summary>

- 三个练习大约 30 分钟。只做练习 1，10 分钟就够。
- 免费版就能试。总共发四五次消息。

</details>

## 🧩 先认识四个核心词

<div class="reader-core-terms reader-terms-list">
<table align="center">
<thead><tr><th scope="col">核心词</th><th scope="col" width="32%">白话说法</th><th scope="col" width="32%">这次怎么用</th></tr></thead>
<tbody>
<tr><td><strong>连接器（Connector）</strong></td><td>让助手看到你其他 App 里的资料。</td><td>连上 Google 日历，不用自己贴。ChatGPT 叫它 App 或 Plugin。</td></tr>
<tr><td><strong>权限（Permission）</strong></td><td>你允许它看什么、改什么。</td><td>这次只要看，不用改。</td></tr>
<tr><td><strong>人工批准关卡（Approval Gate）</strong></td><td>动手之前，先停下来问你。</td><td>要新建日程，得等你按同意。</td></tr>
<tr><td><strong>撤销（Revoke）</strong></td><td>把给过的权限收回来。</td><td>练习完取消连接，再问一次看看。</td></tr>
</tbody>
</table>
</div>

## 📚 必读

看你用的那一家就好，大概五分钟。英文的可以用浏览器翻译。

- <img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> **Gemini**　<a href="https://support.google.com/gemini/answer/13695044?hl=zh-Hans">使用和管理关联的应用</a>（简中）
- <img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> **Claude**　<a href="https://support.claude.com/en/articles/10166901-use-google-workspace-connectors">连接 Google 的服务</a>
- <picture class="aaz-brand-openai"><source media="(prefers-color-scheme: dark)" srcset="../../resources/ui/brands/openai-dark.svg" /><img class="aaz-brand-icon" src="../../resources/ui/brands/openai.svg" alt="" width="24" height="24" align="absmiddle" /></picture> **ChatGPT**　<a href="https://help.openai.com/en/articles/20001495-managing-app-permissions-in-chatgpt">管理 App 的权限</a>

## 🛠 动手练习

> **安全提醒**　练习 1 不用连账号，日程都是编的。练习 2 会连到你自己的日历，连之前先看[四件事](#calendar-connect)。

同样假设今天是 1 月 8 日星期五。

<a id="calendar-paste"></a>
### 练习 1：把日程贴给它看

**① 开一个新对话，整段复制粘贴。**

```text
今天是 1 月 8 日（五）。
这是我下周的日历：

1/11（一）09:30–10:30
周会

1/14（四）16:00–17:00
接孩子

1/15（五）10:00–11:30
客户汇报

牙医说洗牙可以改成：
1/14（四）15:00
或 1/15（五）10:00

哪个时间撞上了？
另一个来得及吗？
看不出来的，
告诉我还缺什么。
```

**② 看看它怎么说。**

- **周五 10:00**　撞上客户汇报。A1 建议的时间，其实不行。
- **周四 15:00**　没有重叠，可是四点要到学校。它应该告诉你，还缺“洗牙要多久”和“诊所到学校多远”。

如果它直接说“周四来得及”，可以问它“你怎么知道一小时内洗得完？”

**③ 两个都不好选，再问一个时间。** 汇报 11:30 结束，吃完午饭，两点以后比较刚好。

```text
1/15（五）下午
两点以后呢？
```

它会说日历上没有日程。**没写不代表真的有空，** 想想看有没有忘记放进去的事。

没有的话，在“下周清单”的牙医那行补一句“问 1/15（五）下午两点以后”。A3 就拿这句去回牙医。

<a id="calendar-connect"></a>
### 练习 2：让它自己去看

偶尔对一次，自己粘贴就好。每周都要对的话，可以让助手自己看。

日历里有不想让它看的事，就停在练习 1。想试的话，也可以换一个没在用的 Google 账号，假日程也加在那里。

**① 先在 Google 日历新建三个假日程。** 年份选 **2027**。名称前面加“练习”，之后比较好删。

<table align="center">
<thead><tr><th scope="col">日程名称</th><th scope="col">日期和时间</th></tr></thead>
<tbody>
<tr><th scope="row">练习 周会</th><td>1/11　09:30–10:30</td></tr>
<tr><th scope="row">练习 接孩子</th><td>1/14　16:00–17:00</td></tr>
<tr><th scope="row">练习 客户汇报 B 会议室</th><td>1/15　10:00–11:30</td></tr>
</tbody>
</table>

<!-- connector-safety:start -->
**② 按下连接之前，先看四件事：**

1. **看什么？** 它看得到的可能是整份日历，不只这三个。
2. **发去哪？** 内容会交给你选的那家助手处理。
3. **能改什么？** 有些能新建或删除日程。有“每次都问”就选这个，留一道**人工批准关卡**。
4. **怎么收回？** 先找到“取消连接”在哪里，再按连接。
<!-- connector-safety:end -->

**③ 找到连接的地方。**

- <img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> **Gemini**　菜单 → 自定义 → 连接器 → 添加
- <img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> **Claude**　聊天框的“＋”→ Connectors → Manage connectors
- <picture class="aaz-brand-openai"><source media="(prefers-color-scheme: dark)" srcset="../../resources/ui/brands/openai-dark.svg" /><img class="aaz-brand-icon" src="../../resources/ui/brands/openai.svg" alt="" width="24" height="24" align="absmiddle" /></picture> **ChatGPT**　Settings → Plugins，看有没有 Google Calendar

用别的助手，或找不到按钮，可以看[各家的设置位置](../../resources/personal-assistant-reference.zh-Hans.md#product-settings)。

**④ 开一个新对话，这次不贴日程。** 旧对话里已经有答案，看不出它有没有真的去看。

```text
请看我的日历，
2027 年 1 月 14 日
和 1 月 15 日。

牙医可以改成
1/14（四）15:00
或 1/15（五）10:00。

哪个时间撞上了？
写出那个日程的名称，
还有开始和结束时间。
只看，不要新建或修改。
```

**⑤ 它说得出“B 会议室”吗？** 这四个字只写在日历里，你从来没跟它说过。说得出来，才是真的看过。

<a id="calendar-revoke"></a>
### 练习 3：把权限收回来

**① 取消连接。** 回到刚才连接的地方。这个动作就叫**撤销**。

- <img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> **Gemini**　连接器 → 更多选项 → 解除关联
- <img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> **Claude**　Connectors 里选 Google Calendar → Disconnect
- <picture class="aaz-brand-openai"><source media="(prefers-color-scheme: dark)" srcset="../../resources/ui/brands/openai-dark.svg" /><img class="aaz-brand-icon" src="../../resources/ui/brands/openai.svg" alt="" width="24" height="24" align="absmiddle" /></picture> **ChatGPT**　Settings → Plugins → 选那个 App → 中断连接

**② 再开一个新对话，粘贴练习 2 的同一段。** 这次它应该说看不到你的日历。

**③ 它还是答得出“B 会议室”？** 可能是从旧对话或记忆里找到的。把练习 2 那次对话删掉，再开新对话试一次。还是记得，就到设置里看它的记忆存了什么。

**收回权限，只管以后看不看得到。** 它已经读过的内容，可能还留在对话里。Claude 的说明就写，要删掉那次对话，读过的资料才会一起删。

三个假日程先留着，A4 还会用一次。

<a id="calendar-yours"></a>
## 🌱 换成自己的事

先从“只看”开始，例如找一段空档。这次它看的是你真实的日程，先想想那四件事，再照练习 2 连一次。

```text
请看我这周的日历，
找出哪几天下午
有连续两小时的空档。
只告诉我时间，
不要新建或修改。
```

拿手机日历对一次。只是试试的话，看完记得取消连接。

连续几周都没看错，再考虑让它帮你新建日程，**每次都先问你**。

公司或学校的日历，常常有同事和客户的名字。先问管理的人，能不能连到外面的 AI。

## 🙋 需要帮忙吗？

<details markdown="1">
<summary>找不到按钮、看不到日程，或时间差很多？</summary>

- **找不到连接器**　先更新 App，或用电脑的浏览器登录。还是没有，可能是账号还没开放，继续用练习 1 的方法就好。
- **说看不到日程**　看看假日程的年份是不是 2027，也看看是不是放在同一个 Google 账号。
- **时间差了好几个小时**　跟它说“请用北京时间”，再看日历设置的时区。
- **它想新建或删除日程**　先按不同意，再说一次“只看，不要改”。
- **用 iPhone 的日历**　日程如果没有同步到 Google 日历，助手就看不到。粘贴文字最快。

</details>

## 📖 想多懂一点？这些都免费

先挑一个就好。

<table align="center">
<thead><tr><th scope="col">你可能会想问</th><th scope="col">可以看这个</th></tr></thead>
<tbody>
<tr><th scope="row">连了账号，会有什么风险？</th><td>课程　<a href="https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/zh-CN/06-building-trustworthy-agents/README.md">微软：构建可信赖的 AI 智能体</a><br>简中，由机器翻译。先看讲威胁的那一段，代码可以跳过。</td></tr>
<tr><th scope="row">可以只让人看我忙不忙吗？</th><td>官方说明　<a href="https://support.google.com/calendar/answer/37082?hl=zh-Hans">Google 日历的分享设置</a><br>跟人分享时，可以只显示有没有空，不显示在忙什么。</td></tr>
</tbody>
</table>

<small>内容核查 · 2026-12-31 UTC</small>

<a id="calendar-privacy"></a>

## 🎯 精选 Projects

要连自己的账号时，再回来看。星号是这份教材的推荐度，看的是对初学者有没有帮助。

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="精选连接器和权限说明" data-stage-projects="true">
<table align="center">
<thead>
<tr><th scope="col">分类</th><th scope="col">Project</th><th scope="col">推荐度</th><th scope="col" nowrap>适合谁</th><th scope="col" nowrap>先注意什么</th></tr>
</thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">连接器</th><td><a href="https://help.openai.com/en/articles/11487775-connectors-in"><picture class="aaz-brand-openai"><source media="(prefers-color-scheme: dark)" srcset="../../resources/ui/brands/openai-dark.svg" /><img class="aaz-brand-icon" src="../../resources/ui/brands/openai.svg" alt="" width="24" height="24" align="absmiddle" /></picture> ChatGPT 的 App</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td nowrap>想知道它能查什么、改什么</td><td nowrap>能不能用要看方案和地区</td></tr>
<tr><td><a href="https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities"><img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> Claude 的连接器</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td nowrap>想找到怎么连、怎么解除</td><td nowrap>英文说明，只讲 Claude</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">隐私</th><td><a href="https://support.google.com/gemini/answer/13594961?hl=en"><img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> Gemini 隐私中心</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td nowrap>想知道对话留多久、谁看得到</td><td nowrap>不想被别人看到的事，先别连</td></tr>
</tbody>
</table>
</div>

<small>只看官方文档，没有用真实账号逐一试过 · 2026-12-31 UTC</small>

## ✅ 进 A3 前的自我检查

- [ ] 我知道周五 10:00 撞上什么，也说得出周四 15:00 还缺哪些信息。
- [ ] “下周清单”的牙医那行，已经改成问周五下午两点以后。
- [ ] 连了日历的话，它说得出汇报在“B 会议室”。
- [ ] 连了日历的话，我取消了连接，也开新对话确认它看不到了。

牙医还在等你回。交给助手写，它会不会把“我要接孩子、有客户汇报”全写进去？[A3 用你的语气回，再把做法存起来](./A3-save-the-method.zh-Hans.md)。
