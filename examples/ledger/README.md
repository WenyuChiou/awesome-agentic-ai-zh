# 小日子記帳本 · 路線 B

> **繁體中文** | [简体中文](./README.zh-Hans.md) | [English](./README.en.md)

**[下載離線練習包](ledger.zip)** · [第一次使用程式開發助手](../../tracks/cli/A1-cli-intro.md#ledger-b1)

三餐共花了 360 元，能報多少？從這個問題開始，讓助手陪你把記帳網頁改成每個月都能用的小工具。

1. 解壓縮，用瀏覽器開啟 `work/index.html`。可以試著新增、編輯、刪除一筆。
2. 用助手開啟 `work`。跟著下表的章節試改，再用瀏覽器核對結果。
3. 想從中途開始？把上一站的 `index.html` 複製到空資料夾，改這份副本就好。每一版都能獨立打開。

**只用模擬資料。** 網頁能離線使用，重新整理會重設明細。B5 可以另存備份。練習包免費，請助手改程式時按你的方案計費。

| 章節 | 完成版 | 可以核對什麼 |
|:--|:--|:--|
| [B1](../../tracks/cli/A1-cli-intro.md#ledger-b1) | `B1/index.html` | 勾早餐與午餐。花了 360，可報 210。 |
| [B2](../../tracks/cli/A2-cli-workflow.md#ledger-b2) | `B2/index.html` | 買書 300、退款 −100。淨支出 560。 |
| [B3](../../stages/05-claude-code-ecosystem.md#ledger-b3) | `B3/index.html` | 依序匯入 A、B、A。二月仍是 180。 |
| [B4](../../tracks/cli/code-and-test.md#ledger-b4) | `B4/index.html` | 一月報帳明細合計 210。二月淨支出 180，可報 0。 |
| [B5](../../tracks/cli/A3-cli-production.md#ledger-b5) | `B5/index.html` | 再記一筆早餐，從備份還原後二月是 240。 |

## 練習資料怎麼用？

- `bills/A.csv` 和 `B.csv` 欄位順序不同。練習只支援這兩種格式、整數金額、沒有引號或逗號的項目名稱。每筆交易的編號在練習包內唯一。
- `another.csv` 是另一筆早餐。`missing.csv` 故意少了日期。
- `check-ledger/SKILL.md` 給助手核對用。開啟網頁不會啟動助手。
- B3 選做時，只讓 `ledger-bills` 讀取 `demo/inbox` 裡的兩份模擬帳單。用 `demo/private.txt` 確認這條連線拒絕讀取外面的測試檔。其他工具的權限要另外查。
- B4 的 `lab/index.html` 故意把一月的報帳項目算進二月。可以複製一份練習修正，再跟 `B4/index.html` 對照。

## 想改進這份開源範例？

可以先改副本。想貢獻到教材，再看[開源專案入門](../../resources/github-guide.md)。原始碼和練習包都使用專案的 [MIT 授權](https://github.com/WenyuChiou/awesome-agentic-ai-zh/blob/main/LICENSE)。分享程式時請附上 `LICENSE`，別附私人帳單或備份。
