# 貢獻指南

> **繁體中文** | [简体中文](./CONTRIBUTING.zh-Hans.md) | [English](./CONTRIBUTING.en.md)

謝謝你考慮貢獻。**這是一份精選的學習路線圖，不是百科目錄。品質 > 數量。**

這個 repo **本來就是設計給社群一起改良的**。一個人整理，永遠跟不上 AI Agent 生態的變化。維護者一季檢查一次不夠，需要更多人一起看。

這份教材分**三條路線**：**路線 A** 用 Personal Agent（`branches/for-everyday-users.md`）、**路線 B** 用 Coding Agent（`tracks/cli/` 和 `stages/05`）、**路線 C** 自己做 Agent（`stages/03`、`04`、`06`、`07`）。貢獻時請註明你動的是哪條路線，三條的讀者不一樣。

## 🚪 第一次貢獻：好上手的 5 個切入點

不確定從哪開始？挑一個你 30 分鐘內能做完的：

1. **🐛 回報過時 entry**：跑 `python scripts/check-repository-freshness.py full`，把封存、停用、搬家或 License 不一致的證據放進 issue
2. **🔗 修一個失效連結**：你讀某一章時連結 404 了，直接 PR 改
3. **✍️ 補一句安裝提醒**：資源表裡的 project 你跑過，就把會卡住的地方寫進「限制」那一欄
4. **🌏 修正三語鏡像**：比對繁中、簡中與英文，把意思不同、連結不同或翻譯不順的地方改好
5. **💬 對某個 entry 加個人筆記**：你跑過 `練習 3` 卡某個地方，補一句「注意：xxx」

這 5 種都不用先讀完整份 style guide，範圍小、容易檢查，適合第一次貢獻。

> 🧪 **想跑 walkthrough / build script / CI workflow 第一次？** 看 [`.github/TESTING-STATUS.md`](.github/TESTING-STATUS.md)。這份**老實寫出**哪些程式維護者真的跑過、哪些只檢查過語法、哪些完全沒測。第一個踩到坑的人開 issue 或 PR，就是最有價值的貢獻。

## 我們接受什麼

### 高價值 PR
- **新增 project** 到某一章，並說明它為什麼適合那一章
- **補齊或修正三語內容**；繁中先定稿，再讓英文與簡中表達同一件事
- **標記停滯 / 失維護的 project**（請先開 issue）
- **改善現有 project 的策展備註**（讓「教什麼」說明更清楚）
- **重新整理** 某一章的內部順序，如果現在的順序不符合學習進程

### 較低優先（仍然歡迎）
- 錯字修正
- 連結修正（請先用 `curl -I` 驗證）
- 章節介紹文字優化

### 不接受
- 沒有策展理由的批量加 repo
- 沒有教學價值的自我推銷
- 沒文件的 project
- 沒明確 license 的 project

## 怎麼新增一個 project

章節頁的資源放在表格裡。在那張表補一列，欄位照現有的表頭填：分類、專案／文件、評分、用途、限制。

收進 [MCP／Skills 目錄](resources/mcp-skills-catalog.md)的工具，照這個格式：

```markdown
### [Project Name](url)

| 欄位 | 內容 |
|---|---|
| 語言 | Python / TS / etc. |
| License | MIT / Apache 2 / ... |
| 推薦度 | ⭐⭐⭐⭐ |

**教什麼**：核心學習一句話總結。

**適合誰**：誰應該讀這個、為什麼。

**備註**：1-3 句的個人評價。哪裡好、哪裡弱、哪裡可以跳。

**怎麼跑**：
\`\`\`bash
# 最小安裝 / 第一次跑的指令
\`\`\`
```

## 策展標準

值得列入的 project 必須：

1. **有維護**：最近 6 個月內有 commit，或明確標示「stable, no longer maintained」
2. **有 hello-world 文件**：讀者應該能在 30 分鐘內把東西跑起來
3. **明確 license**：MIT、Apache 2、BSD 或類似。避免沒 license 的 repo。
4. **可信賴的維護者**：知名組織、公司，或有口碑的個人
5. **夠多人在用**：第三方 GitHub repo 在審查當下至少要有 1,000 stars。官方文件、標準規格、model card 和無可替代的原始來源除外。過了門檻也不保證收錄，還要看它教什麼。

**大廠官方 AI 工具例外**：已知大型供應商的官方工具與文件，不受上述 30 分鐘入門門檻限制。
例如 OpenAI、Anthropic、Google、Meta 與 xAI 的官方來源。這不適用於第三方包裝或社群 repo。

仍須確認教學用途、現行官方來源、狀態與存取限制。未實測時要明寫「官方動態／未實測參考」，不得標成已驗證實作推薦。
其他策展、授權、安全、三語及測試要求照常。

自動檢查會合併同一個 repo 的重複連結，查它是否搬家、封存、停用，以及 GitHub 顯示的 SPDX license。半年沒更新只是一個請你再看一眼的提醒：穩定而且仍有教學價值的專案可以保留，但要把狀態寫清楚。若 GitHub API 暫時失敗，結果會標成「無法確認」，不會假裝一切正常。

## 三語風格

- **繁中（Traditional Chinese, zh-TW）為正本**；英文（`*.en.md`）與簡中（`*.zh-Hans.md`）是正式鏡像。
- 修改已有三語版本的公開教材時，PR 必須一起更新三語。若只會一種語言，請在 issue 提供證據與建議文字，讓維護者安排完整同步。
- 三語的概念、URL、數字、推薦度、安全限制與完成條件必須一致。
- **自然翻譯**，不要逐字對譯。技術詞如果直接用英文比較自然，就保留英文（「使用 LangGraph 建 multi-agent 系統」）。
- **完整風格規範請看 [`resources/style-guide.md`](resources/style-guide.md)**——禁用詞、entry schema、license 標註慣例、寫作風格、推薦星等定義都在裡面。PR 之前請先讀。

## 流程

1. 新 project 或大幅重組請先開 issue
2. 一次一章，PR 範圍要聚焦
3. 等審查（通常 7 天）
4. 審查的人可能會問你：「這個 project 為什麼適合這一章？」

## 要避免的反模式

- ❌ 「leverage」、「delve」、「comprehensive」、「robust」（LLM tell）
- ❌ 過度行銷（「revolutionary」、「game-changing」）
- ❌ 只因為熱門就列上來
- ❌ 大段引用 project 自己的行銷文案

## 擔任 Stage / Branch 維護者

除了交一次性 PR，也歡迎擔任**某一章或某個角色頁的長期維護者**：定期檢查內容、處理那一頁的 issue、把關 PR。

自薦流程：

1. 開一個 issue，標題寫章節代號，例如 `[maintainer] C4 — your-handle`。角色頁寫 `[maintainer] for-X branch — your-handle`
2. 講清楚你願意維護多久（建議至少一季 = 3 個月）
3. 簡述你在這個領域的背景

章節代號和目前的維護者都在 [`CONTRIBUTORS.md`](CONTRIBUTORS.md)。

## License

貢獻即代表你同意你的內容以 MIT 授權。
