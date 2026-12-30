# 小日子记账本 · 路线 B

> [繁體中文](./README.md) | **简体中文** | [English](./README.en.md)

**[下载离线练习包](ledger.zh-Hans.zip)** · [第一次使用编程助手](../../tracks/cli/A1-cli-intro.zh-Hans.md#ledger-b1)

三餐共花了 360 元，能报多少？从这个问题开始，让助手陪你把记账网页改成每个月都能用的小工具。

1. 解压缩，用浏览器打开 `work/index.html`。可以试着添加、编辑、删除一笔。
2. 用助手打开 `work`。跟着下表的章节试改，再用浏览器核对结果。
3. 想从中途开始？把上一站的 `index.html` 复制到空文件夹，改这份副本就好。每一版都能独立打开。

**只用模拟数据。** 网页能离线使用，刷新会重设明细。B5 可以另存备份。练习包免费，请助手改程序时按你的方案计费。

| 章节 | 完成版 | 可以核对什么 |
|:--|:--|:--|
| [B1](../../tracks/cli/A1-cli-intro.zh-Hans.md#ledger-b1) | `B1/index.html` | 勾选早餐与午餐。花了 360，可报 210。 |
| [B2](../../tracks/cli/A2-cli-workflow.zh-Hans.md#ledger-b2) | `B2/index.html` | 买书 300、退款 −100。净支出 560。 |
| [B3](../../stages/05-claude-code-ecosystem.zh-Hans.md#ledger-b3) | `B3/index.html` | 依序导入 A、B、A。二月仍是 180。 |
| [B4](../../tracks/cli/code-and-test.zh-Hans.md#ledger-b4) | `B4/index.html` | 一月报销明细合计 210。二月净支出 180，可报 0。 |
| [B5](../../tracks/cli/A3-cli-production.zh-Hans.md#ledger-b5) | `B5/index.html` | 再记一笔早餐，从备份还原后二月是 240。 |

## 练习数据怎么用？

- `bills/A.csv` 和 `B.csv` 列顺序不同。练习只支持这两种格式、整数金额、没有引号或逗号的项目名称。每笔交易的编号在练习包内唯一。
- `another.csv` 是另一笔早餐。`missing.csv` 故意少了日期。
- `check-ledger/SKILL.md` 给助手核对用。打开网页不会启动助手。
- B3 选做时，只让 `ledger-bills` 读取 `demo/inbox` 里的两份模拟账单。用 `demo/private.txt` 确认这条连接拒绝读取外面的测试文件。其他工具的权限要另外查。
- B4 的 `lab/index.html` 故意把一月的报销项目算进二月。可以复制一份练习修正，再跟 `B4/index.html` 对照。

## 想改进这份开源示例？

可以先改副本。想贡献到教材，再看[开源项目入门](../../resources/github-guide.zh-Hans.md)。源代码和练习包都使用项目的 [MIT 许可](https://github.com/WenyuChiou/awesome-agentic-ai-zh/blob/main/LICENSE)。分享程序时请附上 `LICENSE`，别附私人账单或备份。
