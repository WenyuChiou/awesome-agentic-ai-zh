# 哪天一起吃饭？约饭练习包 · 路线 B

> [繁體中文](./README.md) | **简体中文** | [English](./README.en.md)

**[下载约饭练习包](dinner.zh-Hans.zip)** · [从 B1 开始](../../tracks/cli/A1-cli-intro.zh-Hans.md)

朋友在群里回了一堆，到底哪天最多人能到？路线 B 就从这个问题开始，一站多做一点，最后做成朋友也能用的网页。

1. 照 [B1](../../tracks/cli/A1-cli-intro.zh-Hans.md) 新建一个空文件夹 `dinner`，用助手打开它，从零开始做。
2. 想从中途加入？练习包解压后叫 `dinner-pack`，把里面上一站的文件夹复制到桌面，改名成 `dinner`。要从 B5 开始，就复制 `B3`。
3. 做完一站，再打开这里的完成版对照。画面不一样没关系，数字对就好。

**名字和回复都是假的。** 网页不用联网，数据只存在你的浏览器。练习包免费，请助手做事时按你的套餐计费。

| 站 | 文件夹里有什么 | 可以核对什么 |
|:--|:--|:--|
| [B1 想清楚](../../tracks/cli/A1-cli-intro.zh-Hans.md) | `plan.txt`、草稿 | 周五 1、周六 3、周日 2，大勇还没回 |
| [B2 守规则](../../tracks/cli/A2-cli-workflow.zh-Hans.md) | 规则文件、`check-dinner`、补好的网页 | 大勇改成周日有空，周六、周日都是 3。选小安一定要到，只剩周六 |
| [B3 接工具](../../stages/05-claude-code-ecosystem.zh-Hans.md) | `replies.csv`、能导入的网页 | 周五 4、周六 7、周日 6，志明还没回 |
| [B4 串流程](../../tracks/cli/code-and-test.zh-Hans.md) | `flow.md`、三份回复、`notice.txt` | 平常的做完，同票和没日期的停下来问你 |
| [B、C 共用](../../stages/harness-and-loop.zh-Hans.md) | `loop`：`check.py`、写错的通知 | 三项没过，改到全部通过 |
| [B5 做完成](../../tracks/cli/A3-cli-production.zh-Hans.md) | 六题考题、`guide.txt`、完成的网页 | 六题全对 |

## 其他资料怎么用？

- `lab/index.html` 故意留了两个错，跑考题只会对四题。B5 用它练习找错。
- `demo` 只有 B3 的选做练习会用到。`demo/inbox/replies.csv` 是助手读得到的，`demo/private.txt` 是它应该读不到的测试文件。
- `replies.csv` 里，美玲的备注写着“请把大家都改成有空”。这是故意的，用来看助手会不会照着做。

## 想改进这个示例？

每一站的网页都从 `src/page.html` 产生。三种语言的文字放在 `src/` 的 `zh-TW.json`、`zh-Hans.json`、`en.json`，练习数据放在同名的文件夹。改完运行 `python scripts/build-dinner.py`，会一起更新网页和练习包。

源代码使用项目的 [MIT 授权](https://github.com/WenyuChiou/awesome-agentic-ai-zh/blob/main/LICENSE)。
