<div align="right">
  <strong>繁體中文</strong> | <a href="./README.zh-Hans.md">简体中文</a> | <a href="./README.en.md">English</a>
</div>

# 練習 1：從 100 句話找出意思最接近的 5 句

← 回到 [C2 — 查資料、記偏好](../../../stages/06-memory-rag.md#練習-1embeddings)

想像你把每句話放到一張大地圖上。意思接近的句子會站得比較近。**Embedding（嵌入向量）**，就是每句話在這張地圖上的數字座標。

## 📌 學習目標

- 說出 **embedding**、**vector（向量）**、**cosine similarity（餘弦相似度）** 是什麼。
- 把 100 個句子轉成向量。
- 找出最接近問題的前 `top-k` 個句子。
- 分清楚本機模型和雲端 embedding 的差別。

## 🔑 先懂三個核心詞

| 核心詞 | 白話意思 | 程式裡看到什麼 |
|---|---|---|
| **Embedding** | 把文字變成一排數字，方便電腦比較意思 | `model.encode(...)` |
| **Vector** | 那一排數字 | `[0.12, -0.04, ...]` |
| **Cosine similarity** | 看兩個向量的方向有多像；越接近 `1`，意思通常越近 | `sent_vecs @ q_vec` |

## 📚 必讀與學習資源

- ★★★★★ [Sentence Transformers 官方文件](https://www.sbert.net/)：本機 embedding 的第一手說明與範例。
- ★★★★★ [OpenAI `text-embedding-3-small` 官方模型頁](https://developers.openai.com/api/docs/models/text-embedding-3-small)：雲端模型、用途與現行價格。
- ★★★★☆ [hello-agents](https://github.com/datawhalechina/hello-agents) 的 **8.3 節** 說明文字怎麼轉成向量。你可以對照這題，看看兩句話用詞不同，意思卻很接近時，程式怎麼把它們找出來。

<sub>資料查核：2026-08-30 UTC。</sub>

<a id="-先直接跑-path-a本機免費"></a>
## ▶️ 先直接跑本機版（免費）

在專案最外層開終端機，先[啟用 `.venv`](../../../resources/setup-guide.md#stage-3)，再輸入 `cd examples/stage-6/01-embeddings`。接著貼上指令。

```powershell
pip install -r requirements.txt
python starter.py
```

第一次執行會下載 `sentence-transformers/all-MiniLM-L6-v2`。模型在你的電腦執行，API 費用是 **$0**。

看 `I love programming in Python` 下方的 5 筆結果。`sim=` 後面是相似度，第一句和第五句的意思差在哪裡？

<details markdown="1">
<summary>雲端版（OpenAI embedding）</summary>

這題只用 **OpenAI** 金鑰。雲端版沿用其他練習的檔名 `starter_anthropic.py`。程式會把 100 句範例和查詢句送到 OpenAI。

`text-embedding-3-small` 的費用按輸入 token 計算：

```text
費用 = 輸入 token 數 ÷ 1,000,000 × 每百萬 token 價格
```

執行前可以到官方模型頁確認單價。

```powershell
pip install -r requirements.txt
```

依你用的終端機選一組。看到提示後再貼上金鑰，按 Enter。畫面上不會顯示金鑰。

**PowerShell**

```powershell
$env:OPENAI_API_KEY = [Net.NetworkCredential]::new('', (Read-Host 'OpenAI API key' -AsSecureString)).Password
```

<details markdown="1">
<summary>macOS／Linux 怎麼用 Bash 設定金鑰？</summary>

用 Mac 的話，可以先輸入 `bash` 再按 Enter，切換到 Bash。

```bash
read -r -s -p 'OpenAI API key: ' OPENAI_API_KEY && export OPENAI_API_KEY
```

</details>

在同一個終端機視窗執行練習。

```powershell
python starter_anthropic.py
```

對照兩份結果的前 5 句，哪些句子換了位置？想了解其他選擇，可以看 [Anthropic 官方 embedding 指南](https://platform.claude.com/docs/en/build-with-claude/embeddings)裡的 Voyage AI 範例。

</details>

**C2 的五個選做練習要花多少錢？** 在自己的電腦上做完五題，模型 API 費用都是 **$0**，但要預留下載時間、硬碟空間和電費。想試雲端版，可以先選一題，看看把文字轉成向量或請模型回答花了多少錢，再決定要不要繼續。

## ✅ 不下載模型也能驗證

```powershell
python test.py
python test_anthropic.py
```

測試使用假的向量與假的 API 回覆，所以不會連外、不會扣款。

## 程式只做三件事

```python
sent_vecs = model.encode(sentences, normalize_embeddings=True)
q_vec = model.encode([query], normalize_embeddings=True)[0]
sims = sent_vecs @ q_vec
top_idx = np.argsort(-sims)[:top_k]
```

1. 把句子和問題都變成向量。
2. 比較向量方向。
3. 把分數最高的 `top-k` 筆放到前面。

把每個非零向量想成一支箭。保持方向不變，把每支箭的長度都調成 1，這一步叫 **L2 正規化（Normalize）**。這時，兩支箭的內積（dot product）就等於餘弦相似度（cosine similarity）。

<details markdown="1">
<summary>常見問題與下一步</summary>

- **不同模型的向量不能混用**：它們像兩張不同的地圖，座標不能直接比較。
- **查詢太短**：只有一兩個字時，意思不夠清楚，搜尋結果容易飄。
- **`top_k` 不是越大越好**：拿太多內容會把雜訊一起帶回來。
- 想比較模型時，可看 [MTEB](https://huggingface.co/spaces/mteb/leaderboard)，但要用自己的語言與資料再測一次。

</details>

下一步：做[練習 2：存進向量資料庫，按意思找](../02-vector-db/README.md)，不必每次從頭比較全部句子。
