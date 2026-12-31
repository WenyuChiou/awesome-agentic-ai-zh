# 模型訓練與調整選修指南

> **繁體中文** | [简体中文](./model-training-guide.zh-Hans.md) | [English](./model-training-guide.en.md)

> [← 回到 Stage 1](../stages/01-llm-basics.md)

公司改了請假規定，想讓助手答對，得重新訓練模型嗎？通常不用。先看模型怎麼學，再看它回答時能查什麼。

<!-- freshness: canonical=resources/model-training-guide.md; verified_on=2026-12-16; scope=model-training,post-training,adaptation,compression,inference; max_age_days=90 -->

## 🧭 先看整條路

1. **Pre-training（預訓練）**。模型從大量資料學習語言規律。學到的內容會影響模型裡的數值，這些數值叫做**權重**。這時的模型叫做 **Base Model（基礎模型）**。
2. **Post-training（後訓練）**。再用示範或回饋調整權重，讓模型更會照指示做事。這樣訓練出的模型常叫做 **Instruct Model（指令模型）**。
3. **Inference（推論）**。你問「請假要提早幾天申請？」模型根據收到的資料產生回答。這一步通常不改權重。

圖中第 4 格下方列了三種教法。

- **SFT**（Supervised Fine-Tuning）：用好範例答案教模型模仿。
- **DPO**（Direct Preference Optimization）：從較好、較差的答案配對學偏好。
- **RLHF**（Reinforcement Learning from Human Feedback）：從人的評價學習，讓模型更常給出符合要求的回答。

**RL**（Reinforcement Learning）：依獎勵學習；獎勵也可以來自規則。

**RAG**（Retrieval-Augmented Generation）：先找相關資料，再依資料回答。

回到請假的問題。讓助手先查最新規章，再引用條文回答，就能用到新資料。模型加上圖左下角的 **Agent 系統**，可以想成 **Model + Harness**。模型判斷下一步，**Harness（執行架構）** 提供工具、檢查權限並決定何時停下。提示詞、查到的文件和記憶都能幫助模型回答，通常不會改變權重。

![上排第 1 到 3 格是資料、預訓練和基礎模型。第 4 格是後訓練，用 SFT、DPO、RLHF 三種方法教。第 5 格是指令模型。右下第 6 格是推論，讀這次的問題，寫出回答。左下是 Agent 系統，有提示詞、先查再答（RAG）、記憶、工具和執行架構，箭頭指向推論。](./diagrams/model-lifecycle-to-agent.png)

## 🧩 先認識方法，不必先實作

<table align="center">
<thead><tr><th scope="col">目的</th><th scope="col">方法</th><th scope="col">白話意思</th><th scope="col">會改權重嗎？</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">教模型怎麼做</th><td><strong>SFT（Supervised Fine-Tuning）</strong></td><td>把好問題和好答案給模型看，讓它模仿。</td><td>會</td></tr>
<tr><td><strong>DPO（Direct Preference Optimization）</strong></td><td>給模型看兩個答案，告訴它哪一個比較符合偏好。</td><td>會</td></tr>
<tr><td><strong>RLHF（Reinforcement Learning from Human Feedback）／RL（Reinforcement Learning）</strong></td><td>用人類或規則的回饋，讓模型學著拿到更好的結果。</td><td>會</td></tr>
<tr><td><strong>GRPO（Group Relative Policy Optimization）</strong></td><td>讓同一題的多個答案互相比較，再用相對表現學習。</td><td>會</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">只訓練少量參數</th><td><strong>PEFT（Parameter-Efficient Fine-Tuning）</strong></td><td>只訓練一小部分參數，減少需要更新的內容。</td><td>會改少量新增或選定參數</td></tr>
<tr><td><strong>LoRA（Low-Rank Adaptation，低秩調適）</strong></td><td>保留原本的權重，用兩個較小的矩陣學習所選層需要的調整。</td><td>只訓練新增的參數</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">讓模型更小或更省</th><td><strong>Distillation（蒸餾）</strong></td><td>讓較小的 Student Model 學習較大的 Teacher Model。</td><td>會訓練 Student Model</td></tr>
<tr><td><strong>Quantization（量化）</strong></td><td>用較少位元保存或運算權重，通常能少用記憶體。</td><td>通常不重新訓練原模型；部分方法會再調整</td></tr>
</tbody>
</table>

<a id="不要把外部系統誤認成訓練"></a>
## 🔌 不要把外部系統誤認成訓練

<div align="center" markdown="1">

| 方法 | 它真正做的事 | 通常會改模型權重嗎？ |
|:---|:---|:---|
| **Prompt** | 告訴模型這一次要做什麼。 | 不會 |
| **RAG** | 先找外部資料，再把證據放進這次輸入。 | 不會 |
| **Memory** | 保存之後還要用的狀態，再於需要時讀回。 | 不會 |
| **Tools** | 讓程式在檢查後執行搜尋、計算或其他動作。 | 不會 |
| **Harness** | 管理工具、權限、狀態、記錄、重試與停止規則。 | 不會 |

</div>

「通常不會」很重要。有些產品會在背後另外啟動訓練工作；只看畫面名稱無法判斷。要確認時，查看官方文件是否寫到 training job、trainable parameters 或 model weights。

## 📚 必修閱讀與精選資源

先讀前兩筆就能分清主線。其餘在你真的要訓練或壓縮模型時再看。推薦度是編輯判斷，不是 GitHub stars。

<table align="center">
<thead><tr><th scope="col">分類</th><th scope="col">資源</th><th scope="col">推薦度</th><th scope="col">你會學到什麼</th></tr></thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">先分清主線</th><td><a href="https://openai.com/policies/how-chatgpt-and-our-foundation-models-are-developed/">OpenAI：模型如何開發</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>資料、訓練與模型之間的關係。</td></tr>
<tr><td><a href="https://developers.google.com/machine-learning/crash-course/llm/tuning">Google：怎麼調整語言模型</a></td><td align="center" valign="middle">⭐⭐⭐⭐⭐</td><td>Prompt Engineering、Fine-tuning 與 Distillation 的邊界。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">學 Post-training</th><td><a href="https://openai.com/index/introducing-gpt-oss/">OpenAI：gpt-oss</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>一個模型家族如何描述 Pre-training、SFT 與 RL。</td></tr>
<tr><td><a href="https://huggingface.co/docs/trl/quickstart">Hugging Face TRL</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>SFT、DPO、GRPO 等 Post-training 方法入口。</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">少改或壓縮</th><td><a href="https://huggingface.co/docs/peft/main/methods/overview">Hugging Face PEFT</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>只訓練較少參數的做法與限制。</td></tr>
<tr><td><a href="https://huggingface.co/docs/peft/main/conceptual_guides/lora">Hugging Face LoRA</a></td><td align="center" valign="middle">⭐⭐⭐⭐</td><td>凍結原權重，再訓練低秩矩陣。</td></tr>
<tr><td><a href="https://huggingface.co/docs/transformers/main_classes/quantization">Hugging Face Quantization</a></td><td align="center" valign="middle">⭐⭐⭐</td><td>用較低精度減少記憶體與運算需求。</td></tr>
</tbody>
</table>

## 🛠 一個不花 GPU 的判斷練習

**GPU**（Graphics Processing Unit）：能平行處理許多運算的處理器。

公司下週要改報帳規定。你會讓助手讀最新公告，還是重新訓練模型？

另外三種情況也可以先想一想。回信的語氣不像公司平常的寫法，該從哪裡改？電腦放不下模型怎麼辦？如果想讓模型學會固定格式，卻只能調整少量參數呢？

**可以先這樣試**

1. **規定常改**　先更新公告，讓助手回答前查到新版（**RAG**）。
2. **語氣不對**　先在提示詞（Prompt）裡放一封範例信，換幾封信評測（Eval）。如果仍不穩定，再考慮微調（**Fine-tuning**）。
3. **模型放不下**　可以選小一點的模型，或試試量化（**Quantization**）。
4. **只想調整少量參數**　可以先研究 **LoRA／PEFT**。

選好方法後，還要用自己的資料評測，看看手上的設備跑不跑得動、費用能不能接受。

<details markdown="1">
<summary>進階：真正動手前還要確認什麼？</summary>

- 你有沒有合法使用訓練資料，並移除不該出現的敏感資料？
- Base Model 的 license 是否允許你的用途與散布方式？
- 訓練集、驗證集與測試集是否分開？
- 你是否保留未調整模型作為 baseline？
- 訓練後是否重新跑安全、偏差、品質、成本與延遲 Eval？
- 你能不能停止失敗工作、保留 checkpoint，並回到上一個可用版本？

</details>

## ✅ 完成檢查

- [ ] 我能說出 Pre-training、Post-training 與 Inference 的順序。
- [ ] 我知道 Fine-tuning 會調整模型權重，RAG 通常不會。
- [ ] 我能用一句話分清 SFT、DPO、RLHF／RL 與 GRPO。
- [ ] 我知道 LoRA／PEFT、Distillation 與 Quantization 解決的問題不同。
- [ ] 我不會因為看到一個新名詞，就立刻開始昂貴的訓練工作。

> [← 回到 Stage 1](../stages/01-llm-basics.md)　讀完可以接 [Stage 2 · 提示詞](../stages/02-prompt-engineering.md)。

<small>模型訓練、調整與部署方法查核於 2026-12-16 UTC。</small>
