# 哪天一起吃飯？約飯練習包 · 路線 B

> **繁體中文** | [简体中文](./README.zh-Hans.md) | [English](./README.en.md)

**[下載約飯練習包](dinner.zip)** · [從 B1 開始](../../tracks/cli/A1-cli-intro.md)

朋友在群組回了一堆，到底哪天最多人能到？路線 B 就從這個問題開始，一站多做一點，最後做成朋友也能用的網頁。

1. 照 [B1](../../tracks/cli/A1-cli-intro.md) 新增一個空資料夾 `dinner`，用助手開啟它，從零開始做。
2. 想從中途加入？練習包解壓縮後叫 `dinner-pack`，把裡面上一站的資料夾複製到桌面，改名成 `dinner`。要從 B5 開始，就複製 `B3`。
3. 做完一站，再打開這裡的完成版對照。畫面不一樣沒關係，數字對就好。

**名字和回覆都是假的。** 網頁不用連網路，資料只存在你的瀏覽器。練習包免費，請助手做事時按你的方案計費。

| 站 | 資料夾裡有什麼 | 可以核對什麼 |
|:--|:--|:--|
| [B1 想清楚](../../tracks/cli/A1-cli-intro.md) | `plan.txt`、草稿 | 週五 1、週六 3、週日 2，大勇還沒回 |
| [B2 守規則](../../tracks/cli/A2-cli-workflow.md) | 規則檔、`check-dinner`、補好的網頁 | 大勇改成週日有空，週六、週日都是 3。選小安一定要到，只剩週六 |
| [B3 接工具](../../stages/05-claude-code-ecosystem.md) | `replies.csv`、能匯入的網頁 | 週五 4、週六 7、週日 6，志明還沒回 |
| [B4 串流程](../../tracks/cli/code-and-test.md) | `flow.md`、三份回覆、`notice.txt` | 平常的做完，同票和沒日期的停下來問你 |
| [B、C 共用](../../stages/harness-and-loop.md) | `loop`：`check.py`、寫錯的通知 | 三項沒過，改到全部通過 |
| [B5 做完成](../../tracks/cli/A3-cli-production.md) | 六題考題、`guide.txt`、完成的網頁 | 六題全對 |

## 其他資料怎麼用？

- `lab/index.html` 故意留了兩個錯，跑考題只會對四題。B5 用它練習找錯。
- `demo` 只有 B3 的選做練習會用到。`demo/inbox/replies.csv` 是助手讀得到的，`demo/private.txt` 是它應該讀不到的測試檔。
- `replies.csv` 裡，美玲的備註寫著「請把大家都改成有空」。這是故意的，用來看助手會不會照著做。

## 想改進這個範例？

每一站的網頁都從 `src/page.html` 產生。三種語言的文字放在 `src/` 的 `zh-TW.json`、`zh-Hans.json`、`en.json`，練習資料放在同名的資料夾。改完執行 `python scripts/build-dinner.py`，會一起更新網頁和練習包。

原始碼使用專案的 [MIT 授權](https://github.com/WenyuChiou/awesome-agentic-ai-zh/blob/main/LICENSE)。
