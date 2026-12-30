# 选做｜小日子记账本

> [繁體中文](./README.md) | **简体中文** | [English](./README.en.md)

> [← 回到 B4](../../tracks/cli/code-and-test.zh-Hans.md#ledger-options)　·　**路线 B 的第二个作品**

<a id="小日子记账本--路线-b"></a>
<!-- freshness: canonical=examples/ledger/README.md; verified_on=2026-12-30; scope=actual-budget-license,firefly-iii-license; max_age_days=90 -->

做完约饭网页，想用同一套方法再做一个吗？这次从一个小问题开始：三餐共花了 360 元，能报多少？

网页分五步慢慢长大。每一步都有一段可以贴给助手的话，还有几个数字让你自己核对。

## 开始前

1. **[下载离线练习包](ledger.zh-Hans.zip)**，解压后用浏览器打开 `work/index.html`。可以试着添加、编辑、删除一笔。
2. 用助手打开 `work` 文件夹。还没用过助手的话，先看 [B1 怎么开始](../../tracks/cli/A1-cli-intro.zh-Hans.md)。
3. 想从中途开始？练习包的 `B1` 到 `B5` 是每一步的完成版。把上一步的 `index.html` 复制到空文件夹，改这份副本就好。

**建议只用模拟数据。** 网页能离线使用，刷新会回到示例。练习包免费，请助手改程序时照你的套餐计费。

| 做到哪 | 多了什么 | 用到哪一章学的 |
|:--|:--|:--|
| [第 1 步](#step-1) | 勾选能报销的费用 | [B1 先讲清楚要什么](../../tracks/cli/A1-cli-intro.zh-Hans.md#ledger-b1) |
| [第 2 步](#step-2) | 分类和退款 | [B2 把规则存下来](../../tracks/cli/A2-cli-workflow.zh-Hans.md#ledger-b2) |
| [第 3 步](#step-3) | 导入账单 | [B3 读取外面的数据](../../stages/05-claude-code-ecosystem.zh-Hans.md#ledger-b3) |
| [第 4 步](#step-4) | 每个月的报销明细 | [B4 照步骤走完](../../tracks/cli/code-and-test.zh-Hans.md#ledger-b4) |
| [第 5 步](#step-5) | 备份和还原 | [B5 用考题检查](../../tracks/cli/A3-cli-production.zh-Hans.md#ledger-b5) |

<a id="step-1"></a>
## 第 1 步：午餐可以报销，晚餐呢？

```text
请先说说你打算怎么改。
只改 index.html。
我想勾选能报销的费用，
请分开列出花费总额
和能报销的金额。
请保留原来的功能。
```

确认做法后再让它改。重新打开网页，勾早餐 80 和午餐 130，晚餐 150 不勾。总额是 **360 元**，可以报 **210 元**。取消午餐，可报金额会降到 **80 元**，总额不变。

![勾选早餐和午餐后，总支出 360 元，其中 210 元可以报销](screens/B1.zh-Hans.png)

<a id="step-2"></a>
## 第 2 步：买了书又退款，怎么记？

```text
只改 index.html。
我想把消费分成餐饮、
书籍、交通和待分类。
请让我能输入退款。
一月买书花了 300，
后来退了 100，
两笔都不用报销。
打开就能看到这五笔，
默认只勾早餐和午餐。
```

书只花了 200 元，加上餐费，**净支出是 560 元，可以报 210 元**。看到 760 元的话，可能是退款少了负号。

“退款记成负数”这种每次都要遵守的事，可以写进[规则文件](../../tracks/cli/A2-cli-workflow.zh-Hans.md)。练习包也附了一份核对步骤 `check-ledger`，可以照 B2 的方法做成 Skill。

![三餐加上买书和退款，明细中的 −100 元抵掉部分书款](screens/B2.zh-Hans.png)

<a id="step-3"></a>
## 第 3 步：账单一份一份来，会不会重复算？

用文本编辑器打开 `bills` 里的 `A.csv` 和 `B.csv`。交易编号 `id` 在第一份的开头，在第二份却是最后一列。把两份内容贴给助手，再说你要什么。

```text
只改 index.html。
先预览，确认后再导入。
请按列名读两种 CSV。
编号相同才算重复。
少了日期请提醒我，
先不要导入。
早餐归餐饮，陌生的店
列待分类，也算进总额。
```

先导入 A，再预览 B。按确认前，总额是 **620 元**。确认后再导入一次 A，还是 **740 元**，因为重复的那笔没有再算。其中二月花了 **180 元**。

![第二张账单先显示 120 元的待分类交易，确认后才入账](screens/B3.zh-Hans.png)

<a id="step-4"></a>
## 第 4 步：每个月要交的明细，能不能一次做好？

```text
请只改 index.html。
我想按月看分类图表，
比较这个月和上个月
的净支出。没上月数据
就提醒我。陌生的店
先列待分类，照算金额。

另外列出当月勾选的
日期、项目和金额，
算出合计，
让我下载成文本文件。
没勾选时显示 0，
停用下载按钮。
```

改好后重新打开网页，先导入 `A.csv` 和 `B.csv`，再核对两个月：

- **一月**：净支出 **560 元**。下载的明细只有早餐 80 和午餐 130，合计 **210 元**。
- **二月**：净支出 **180 元**，可以报 **0 元**，不能下载。只看到 60 元的话，看看待分类的 120 元有没有漏算。

![一月净支出 560 元，只有早餐 80 元和午餐 130 元打勾，可下载的报销明细合计 210 元。](screens/B4.zh-Hans.png)

<a id="step-5"></a>
## 第 5 步：关掉网页，数据还在吗？

```text
只改 index.html。
我想下载一份完整备份，
在另一个窗口加载。
取代明细前请先问我。
读不到时保留原数据。
请不要上传任何文件。
```

改好后重新打开网页，先导入 `A.csv` 和 `B.csv`，再试这四件事：

1. 再导入一次 `A.csv`，二月还是 **180 元**。
2. 导入 `another.csv`。这是同一天的另一份早餐，二月变成 **240 元**。
3. 选缺日期的 `missing.csv`，应该会提醒你，金额不变。
4. 下载备份，在另一个窗口加载。先取消一次，确认数据没被覆盖。再加载并确认，二月回到 **240 元**。

![下载完整备份，在新窗口加载，确认后才取代明细](screens/B5.zh-Hans.png)

最后请朋友用一次。关掉助手，对方能自己导入账单、下载一月明细吗？

## 想看别人怎么做？

这两个都是免费的开源项目，已经有很多人在用。先看它们怎么设计，不用安装。

| 项目 | 可以看什么 |
|:--|:--|
| [Actual Budget](https://github.com/actualbudget/actual) ⭐⭐⭐⭐ | [导入账单时怎么对字段](https://actualbudget.org/docs/transactions/importing/)。MIT 许可 |
| [Firefly III](https://github.com/firefly-iii/firefly-iii) ⭐⭐⭐⭐ | 怎么分账户、出报表。AGPL-3.0，改过再公开提供时也要附上源代码 |

<small>许可核查 · 2026-12-30 UTC</small>

<a id="练习数据怎么用"></a>
## 练习包里还有什么？

- `bills/A.csv` 和 `B.csv` 字段顺序不同。练习只支持这两种格式、整数金额、没有引号或逗号的项目名称。每笔交易的编号在练习包内不会重复，真的账单不一定有。
- `check-ledger/SKILL.md` 给助手核对用。打开网页不会启动助手。
- `demo/inbox` 有两份模拟账单，`demo/private.txt` 是测试用的假文件。想练只读连接，照 [B3 的步骤](../../stages/05-claude-code-ecosystem.zh-Hans.md#connect-recipes)做，把 `demo` 换成这一份，改问“有哪几份账单？”，再确认助手读不到外面那份。
- `lab/index.html` 故意把一月的报销项目算进二月。可以复制一份练习修正，再跟 `B4/index.html` 对照。

## 想改进这份开源示例？

可以先改副本。想贡献到教材，再看[开源项目入门](../../resources/github-guide.zh-Hans.md)。源代码和练习包都使用项目的 [MIT 许可](https://github.com/WenyuChiou/awesome-agentic-ai-zh/blob/main/LICENSE)。分享程序时请附上 `LICENSE`，别附私人账单或备份。
