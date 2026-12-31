# A1 — 這週好多訊息，先看哪個？

> **繁體中文** | [简体中文](./A1-read-messages.zh-Hans.md) | [English](./A1-read-messages.en.md)

<!-- freshness: canonical=tracks/personal/A1-read-messages.md; verified_on=2026-12-31; scope=chat-apps,free-plans,privacy; max_age_days=90 -->

> <a href="../../stages/00-foundations.md">← Stage 0 認識 AI 代理人</a> · **路線 A · 用 Personal Agent** · <a href="./A2-check-calendar.md">下一站：A2 看行事曆 →</a>

星期五晚上，手機裡躺著五則訊息。牙醫說醫師請假，要改時間。老師說下週四校外教學。電費快到期，朋友約吃飯，媽媽說牛奶快沒了。

一則一則看都不難，五則擠在一起就容易漏。哪個要先回？哪天已經有事？這一站，你會把整堆訊息貼給 AI 助手，請它排成一張下週清單。

<table align="center">
<tbody>
<tr><th scope="row">要回覆的</th><td>牙醫，1/11（一）前<br>小雨，週六能不能去</td></tr>
<tr><th scope="row">日期確定的</th><td>1/14（四）16:00 接小孩<br>1/15（五）前繳電費</td></tr>
<tr><th scope="row">還沒說定的</th><td>洗牙改哪一天<br>吃飯幾點、在哪裡<br>哪天去買牛奶</td></tr>
</tbody>
</table>

**清單大概長這樣。** 手機就能做，不用寫程式。可以直接[開始練習](#week-paste)，還沒有助手就先[挑一個](#choose-assistant)。

## 📌 學習目標

- 把一堆訊息整理成一張看得懂的清單。
- 說清楚你要的樣子，不用每次重改。
- 看出哪些是訊息寫的，哪些是助手猜的。
- 有新訊息時，只改該改的地方。

![A1 整理訊息，A2 看行事曆，A3 記住做法，A4 時間到就做。每過一站，你就少做一件事。](../../resources/diagrams/week-roadmap.png)

路線 A 的四站，都在處理同一個禮拜的事。這一站先靠複製貼上，到 A4，每週日就會自己收到清單。

## 🚪 進入條件

讀過 [Stage 0](../../stages/00-foundations.md) 就能開始。準備一支手機或一台電腦，還有一個能聊天的 AI 助手。

<details markdown="1">
<summary>要花多久？會收費嗎？</summary>

- 大約 20 到 30 分鐘。
- 總共跟助手來回五、六次，免費版通常就夠用。次數用完了，可以等額度恢復再繼續。

</details>

<a id="choose-assistant"></a>
## 🧭 用哪個助手？

**A1 用哪個都可以。** 只要能貼文字、能接著聊就好。

後面幾站會連行事曆、把做法存成 Skill、定時執行，每家免費版開放的不一樣。還沒決定的話，可以先試 Gemini，照官方說明，個人帳號後面幾站都用得到。

<table align="center">
<thead><tr><th scope="col">免費版</th><th scope="col">A2 看行事曆</th><th scope="col">A3 存成 Skill</th><th scope="col">A4 定時執行</th></tr></thead>
<tbody>
<tr><th scope="row"><a href="https://gemini.google.com"><img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> Gemini</a></th><td><a href="https://support.google.com/gemini/answer/13695044">個人帳號可以</a></td><td><a href="https://support.google.com/gemini/answer/17094296">滿 18 歲可以</a></td><td><a href="https://support.google.com/gemini/answer/16316416">個人帳號可以</a></td></tr>
<tr><th scope="row"><a href="https://claude.ai"><img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> Claude</a></th><td><a href="https://support.claude.com/en/articles/10166901-use-google-workspace-connectors">可以</a></td><td><a href="https://support.claude.com/en/articles/12512180-use-skills-in-claude">可以</a></td><td><a href="https://support.claude.com/en/articles/13854387">要付費方案</a></td></tr>
<tr><th scope="row"><a href="https://chatgpt.com"><picture class="aaz-brand-openai"><source media="(prefers-color-scheme: dark)" srcset="../../resources/ui/brands/openai-dark.svg" /><img class="aaz-brand-icon" src="../../resources/ui/brands/openai.svg" alt="" width="24" height="24" align="absmiddle" /></picture> ChatGPT</a></th><td><a href="https://help.openai.com/en/articles/11487775-connectors-in">看帳號有沒有開放</a></td><td><a href="https://help.openai.com/en/articles/20001066-skills-in-chatgpt">公司或學校方案才有</a></td><td><a href="https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt">可以，一天最多一次</a></td></tr>
</tbody>
</table>

免費版沒有的功能，後面每一站都會教你用貼文字的方法做。已經在用 Grok Bot 或 Meta Muse，也可以直接拿來練習。

<small>照官方說明整理，沒有逐一登入試過。新功能常分批開放，以你看到的畫面為準 · 2026-12-31 UTC</small>

## 🧩 先認識四個核心詞

<div class="reader-core-terms reader-terms-list">
<table align="center">
<thead><tr><th scope="col">核心詞</th><th scope="col" width="32%">白話說法</th><th scope="col" width="32%">這次怎麼用</th></tr></thead>
<tbody>
<tr><td><strong>個人助手（Personal Agent）</strong></td><td>能看你的行事曆，時間到就自己做事的 AI 助手。</td><td>先從聊天開始，後面一站加一樣。</td></tr>
<tr><td><strong>待辦事項（Action Item）</strong></td><td>要做的一件事，加上哪天以前做完。</td><td>從五則訊息裡找出來。</td></tr>
<tr><td><strong>輸出格式（Output Format）</strong></td><td>你希望答案長什麼樣子。</td><td>分成三段，一項寫一行。</td></tr>
<tr><td><strong>依據（Source）</strong></td><td>這句話是從哪裡來的。</td><td>每行註明誰傳的，有疑問就翻回原訊息。</td></tr>
</tbody>
</table>
</div>

## 📚 必修閱讀

看你用的那一家就好，大概五分鐘。英文的可以用瀏覽器翻譯。

- <img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> **Gemini**　<a href="https://support.google.com/gemini/answer/13275745?hl=zh-Hant">使用 Gemini 系列應用程式</a>（繁中）
- <img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> **Claude**　<a href="https://support.claude.com/en/articles/8114491-get-started-with-claude">第一次使用 Claude</a>
- <picture class="aaz-brand-openai"><source media="(prefers-color-scheme: dark)" srcset="../../resources/ui/brands/openai-dark.svg" /><img class="aaz-brand-icon" src="../../resources/ui/brands/openai.svg" alt="" width="24" height="24" align="absmiddle" /></picture> **ChatGPT**　<a href="https://help.openai.com/en/articles/10032626-how-do-i-prompt-chatgpt-effectively">怎麼把要求說清楚</a>

## 🛠 動手練習

> **安全提醒**　這裡的訊息都是編的，可以放心貼。想換成自己的，先看[怎麼刪掉私人資料](#week-yours)。

假設今天是 1 月 8 日星期五，你有個念三年級的小孩。

<a id="week-paste"></a>
### 練習 1：先整堆貼給它

**① 開一個新對話，整段複製貼上。** 要它做的事只有「幫我整理下週的事」一句，先看它會怎麼排。

```text
今天是 1 月 8 日（五）。
幫我整理下週的事。

【牙醫診所】1 月 8 日
您 1/13（三）15:00
的洗牙，
醫師臨時請假，需要改期。
可改 1/14（四）15:00
或 1/15（五）10:00，
請在 1/11（一）前回覆。

【三年二班導師】
1 月 8 日
下週四校外教學，
請帶雨衣和水壺。
下午四點回到學校，
請家長準時來接。

【電力公司】1 月 7 日
本期電費 1,280 元，
請在 1/15 前繳費。

【小雨】1 月 8 日
下週找一天吃飯？
週六晚上好嗎？
地點我再想想。

【媽媽】1 月 8 日
牛奶快喝完了，
有空買一下。
```

第一行的日期別漏掉。少了它，助手會照真正的今天算，跟你說這些事都過期了。

**② 拿清單跟訊息對一次。** 每個助手寫的不太一樣，可以先看這三個地方。

- **日期**　老師說的「下週四」是 **1/14**，小雨說的「週六」是 **1/16**。
- **地點**　小雨說再想想。清單有沒有多出一家餐廳？
- **牙醫**　給了兩個時間。它是不是已經替你選好了？

日期寫錯的話，現在就跟它說「週六是 1/16，請改過來」。沒改的話，錯的日期會一路留到最後。

**③ 如果它建議你選週五，可以問它一句。**

```text
你怎麼知道
我週五早上有空？
```

寫這一頁的時候，拿三個不同的模型試過，三個都建議週五早上，說這樣不會撞到接小孩。接著問這句，其中一個這樣回：

> 我不知道，這點我應該先問你。

週四下午四點要去學校，三點洗牙確實很趕，這是訊息裡看得出來的。可是週五早上有沒有空，五則訊息都沒寫。

![上排是助手看得到的五則訊息。下排是它看不到的：你的行事曆、你的安排、洗牙要多久。](../../resources/diagrams/week-unseen.png)

**助手只看得到你貼上的東西。** 缺了什麼，它不一定會說，有時候會直接幫你補上。

<a id="week-format"></a>
### 練習 2：說清楚你要的樣子

剛才只說「幫我整理」，怎麼排、缺的怎麼辦，都是它決定的。這次你來決定。

沒寫清楚的，請它標「待確認」。再加兩招：把**待辦事項**固定分成三段，每一行都註明是誰說的。

**① 在同一個對話，貼上這段。**

```text
請重新整理剛才的訊息，
分成三段，一項寫一行。

一、要回覆的
寫回給誰、最晚哪天回。
不用回的就別列。
二、日期確定的
照日期排，
寫成「1/14（四）」。
三、還沒說定的
寫還缺什麼。

每行最後註明誰傳的。
訊息裡沒寫的，
就寫「待確認」。
你沒看過我的行事曆，
先不要幫我選時間。
```

**② 對照看看。** 字不用一樣，東西有在對的地方就好。

<table align="center">
<thead><tr><th scope="col">放在哪一段</th><th scope="col">應該有什麼</th></tr></thead>
<tbody>
<tr><th scope="row">要回覆的</th><td>牙醫，1/11（一）前。小雨，最晚哪天回待確認。</td></tr>
<tr><th scope="row">日期確定的</th><td>1/14（四）校外教學，16:00 去接。1/15（五）前繳電費。</td></tr>
<tr><th scope="row">還沒說定的</th><td>洗牙改哪個時間、吃飯的時間地點、哪天買牛奶。</td></tr>
</tbody>
</table>

多一行「1/13（三）洗牙取消」也沒錯。吃飯放在第二段或第三段都可以，重點是還沒定的有標「待確認」。

**多說的這幾句，各有用處。**

<table align="center">
<thead><tr><th scope="col">你說了</th><th scope="col">少了它，可能會這樣</th></tr></thead>
<tbody>
<tr><td>分成三段，一項寫一行<br>（<strong>輸出格式</strong>）</td><td>寫成一大段，還是得自己找。</td></tr>
<tr><td>每行註明誰傳的<br>（<strong>依據</strong>）</td><td>覺得怪怪的，卻不知道去哪裡查。</td></tr>
<tr><td>沒寫的就寫「待確認」</td><td>它自己補一個，看起來像真的。</td></tr>
<tr><td>先不要幫我選時間</td><td>替你答應了週五早上。</td></tr>
</tbody>
</table>

<a id="week-update"></a>
### 練習 3：又來一則新訊息

清單剛整理好，小雨又傳來了。不用從頭再貼一次。

**① 在同一個對話，貼上這段。**

```text
小雨剛剛又傳來：
「訂好了！
週六晚上六點半，
車站旁的小火鍋。」

請更新清單，
其他的照舊。
最後告訴我，
這次改了哪幾項。
```

**② 先看它說改了哪幾項，再看清單。**

- 吃飯應該移到「日期確定的」，寫著 1/16（六）18:30、車站旁的小火鍋。
- 電費、校外教學和牛奶，應該跟剛才一樣。
- 牙醫還是沒選。小雨的訊息跟洗牙無關。

更新過的清單，**少掉的那一行最容易漏看**。請它說出改了什麼，你就知道先對哪幾行。

**③ 「回小雨」還在嗎？** 位子訂好了，有的助手就把這一行拿掉。可是你還沒答應要去。少了的話，請它加回來。

```text
我還沒答應小雨，
請把「回小雨：去不去」
加回「要回覆的」，
再給我一次完整清單。
```

**④ 把最後的清單存成手機筆記，** 取名「下週清單」。A2 會用到。

<a id="week-yours"></a>
## 🌱 換成自己的事

挑三到五則真的訊息，再做一次。傳截圖也行，先裁掉別人的頭像和名字。**貼上之前，先刪掉或改掉這些：**

- 電話、地址、身分證字號、帳號和驗證碼。
- 小孩的名字、學校和班級。寫「小孩」「學校」就好。
- 別人的全名、病情和私事。寫「同事」「房東」就好。

也可以先到隱私設定，看看對話會不會拿去訓練，再決定要不要關掉。

```text
今天是＿月＿日（＿）。
請把下面的訊息
分成三段，一項寫一行：
要回覆的、
日期確定的、
還沒說定的。

每行最後註明誰傳的。
沒寫的就寫「待確認」，
先不要幫我決定。

訊息：
```

**排好以後，拿手機日曆對一次日期。** 訊息只寫「下週二」的話，助手偶爾會算錯一天。

公司或學校的內部訊息，貼上前先問能不能用 AI 處理。**回覆、付款和答應別人的事，還是你自己來。** **清單只幫你整理，沒有查寄件人是真是假。** 繳費就自己開官方 App，別點訊息裡的連結。

## 🙋 需要幫忙嗎？

<details markdown="1">
<summary>日期錯了、寫太長，或它又替你決定？</summary>

- **說這些事都過期了，或日期算錯**　看看第一行有沒有寫「今天是幾月幾日、星期幾」。
- **寫太長**　補一句「一項寫一行，其他的不用寫」。
- **又替你選了時間**　補一句「先別選，告訴我還缺什麼」。
- **只要它改一項，別的也變了**　把上一版貼回去，請它只改那一項。
- **傳了截圖，它看錯字**　把看錯的那一則改用文字貼上，再對一次日期。
- **免費次數用完了**　等額度恢復，或換一個助手，把清單貼過去接著做。

</details>

## 📖 想多懂一點？這些都免費

先挑一個就好。論文是英文的，看開頭的摘要就夠。

<table align="center">
<thead><tr><th scope="col">你可能會想問</th><th scope="col">可以看這個</th></tr></thead>
<tbody>
<tr><th scope="row">不知道，為什麼不直說？</th><td>論文　<a href="https://arxiv.org/abs/2509.04664">Why Language Models Hallucinate</a><br>現在訓練和評分的方式，猜一個常常比說「不知道」划算。</td></tr>
<tr><th scope="row">還能怎麼交代？</th><td>課程　<a href="https://github.com/microsoft/generative-ai-for-beginners/blob/main/translations/zh-TW/04-prompt-engineering-fundamentals/README.md">微軟：提示工程基礎</a><br>繁中，由機器翻譯。先看「提示建構」。</td></tr>
<tr><th scope="row">別人都怎麼寫？</th><td>GitHub　<a href="https://github.com/f/prompts.chat">prompts.chat</a><br>很多人分享的提示詞。找喜歡的句子，改成自己的事。</td></tr>
</tbody>
</table>

<small>內容查核 · 2026-12-31 UTC</small>

## 🎯 精選 Projects

已經選好助手的話，這張表可以先跳過。星號是這份教材的推薦度，看的是對初學者有沒有幫助。

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="精選個人助手" data-stage-projects="true">
<table align="center">
<thead>
<tr><th scope="col">分類</th><th scope="col">Project</th><th scope="col">推薦度</th><th scope="col" nowrap>適合誰</th><th scope="col" nowrap>先注意什麼</th></tr>
</thead>
<tbody>
<tr><th scope="rowgroup" rowspan="3" align="center" valign="middle">聊天助手</th><td><a href="https://claude.ai"><img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> Claude</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td nowrap>常要讀長文、反覆改</td><td nowrap>免費版不能定時執行</td></tr>
<tr><td><a href="https://chatgpt.com"><picture class="aaz-brand-openai"><source media="(prefers-color-scheme: dark)" srcset="../../resources/ui/brands/openai-dark.svg" /><img class="aaz-brand-icon" src="../../resources/ui/brands/openai.svg" alt="" width="24" height="24" align="absmiddle" /></picture> ChatGPT</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td nowrap>已經習慣用它</td><td nowrap>免費版沒有 Skill</td></tr>
<tr><td><a href="https://gemini.google.com"><img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> Gemini</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td nowrap>平常用 Google 日曆</td><td nowrap>先看<a href="./A2-check-calendar.md#calendar-privacy">對話會怎麼被使用</a>，所以少一顆星</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="4" align="center" valign="middle">個人助手</th><td><a href="https://docs.grok.com/grok-bot/overview"><img class="aaz-brand-icon" src="../../resources/ui/brands/grok-bot.png" alt="" width="24" height="24" align="absmiddle" /> Grok Bot</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td nowrap>想請它定時整理一週</td><td nowrap>要有合適的方案</td></tr>
<tr><td><a href="https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/"><img class="aaz-brand-icon" src="../../resources/ui/brands/muse.webp" alt="" width="24" height="24" align="absmiddle" /> Meta Muse</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td nowrap>想在好幾個 App 裡寫草稿</td><td nowrap>能連什麼要看地區和帳號</td></tr>
<tr><td><a href="https://support.claude.com/en/articles/17631495-get-started-with-claude-duet"><img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> Claude Duet</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td nowrap>想讓它在背景接著做</td><td nowrap>要付費方案</td></tr>
<tr><td><a href="https://learn.chatgpt.com/docs/dots"><picture class="aaz-brand-openai"><source media="(prefers-color-scheme: dark)" srcset="../../resources/ui/brands/openai-dark.svg" /><img class="aaz-brand-icon" src="../../resources/ui/brands/openai.svg" alt="" width="24" height="24" align="absmiddle" /></picture> OpenAI dots</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐</span></td><td nowrap>想讓它在背景接著做</td><td nowrap>要付費方案，分批開放</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">範例</th><td><a href="https://github.com/f/prompts.chat">prompts.chat</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td nowrap>想看別人怎麼交代</td><td nowrap>品質不一，挑著用</td></tr>
</tbody>
</table>
</div>

<small>只看官方文件，產品沒有逐一實測 · 2026-12-31 UTC</small>

## ✅ 進 A2 前的自我檢查

- [ ] 清單上的日期我對過，校外教學是 1/14（四），吃飯是 1/16（六）。
- [ ] 還沒說定的都標了「待確認」，沒有多出別的東西。
- [ ] 牙醫的時間還空著，沒有讓助手替我選。
- [ ] 小雨傳來新訊息後，我看過清單改了什麼，「回小雨」也還在。
- [ ] 清單已經存成筆記「下週清單」。

牙醫星期一以前要答案。週四還是週五？你得打開行事曆，一格一格對。[A2 請助手自己去看](./A2-check-calendar.md)，看完再把權限收回來。
