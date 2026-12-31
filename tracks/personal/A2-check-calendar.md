# A2 — 那天有空嗎？

> **繁體中文** | [简体中文](./A2-check-calendar.zh-Hans.md) | [English](./A2-check-calendar.en.md)

<!-- freshness: canonical=tracks/personal/A2-check-calendar.md; verified_on=2026-12-31; scope=calendar-connectors,permissions,free-plans; max_age_days=90 -->

> <a href="./A1-read-messages.md">← A1 這週好多訊息</a> · **路線 A · 用 Personal Agent** · <a href="./A3-save-the-method.md">下一站：A3 存成 Skill →</a>

牙醫星期一以前要答案。週四下午三點，還是週五早上十點？

A1 的助手建議週五早上，可是它沒看過你的行事曆。這一站先把行程貼給它看，再讓它自己去看，最後把權限收回來。

<table align="center">
<tbody>
<tr><th scope="row">週五 10:00</th><td>撞到客戶簡報</td></tr>
<tr><th scope="row">週四 15:00</th><td>四點要接小孩<br>不知道洗牙要多久</td></tr>
<tr><th scope="row">可以改問</th><td>週五下午兩點以後</td></tr>
</tbody>
</table>

**對完行事曆，會知道這三件事。** 可以直接[開始練習](#calendar-paste)。還不想連帳號，做完練習 1 就能往 A3 走。

## 📌 學習目標

- 拿訊息跟行事曆對一次，找出撞到的時間。
- 連帳號前，先看清楚它能看什麼、改什麼。
- 確認助手真的看過行事曆，不是用猜的。
- 用完把權限收回來，再檢查一次。

![上排是週四：三點洗牙，四點接小孩，不知道來不來得及。下排是週五：十點的洗牙撞到客戶簡報，下午是空的。](../../resources/diagrams/week-calendar.png)

## 🚪 進入條件

做過 [A1](./A1-read-messages.md)，手邊有那份「下週清單」。

練習 2、3 需要 Google 日曆，還有能連日曆的助手。哪一家可以，看 [A1 的表](./A1-read-messages.md#choose-assistant)。

<details markdown="1">
<summary>要花多久？會收費嗎？</summary>

- 三個練習大約 30 分鐘。只做練習 1，10 分鐘就夠。
- 免費版就能試。總共傳四、五次訊息。

</details>

## 🧩 先認識四個核心詞

<div class="reader-core-terms reader-terms-list">
<table align="center">
<thead><tr><th scope="col">核心詞</th><th scope="col" width="32%">白話說法</th><th scope="col" width="32%">這次怎麼用</th></tr></thead>
<tbody>
<tr><td><strong>連接器（Connector）</strong></td><td>讓助手看到你其他 App 裡的資料。</td><td>連上 Google 日曆，不用自己貼。ChatGPT 叫它 App 或 Plugin。</td></tr>
<tr><td><strong>權限（Permission）</strong></td><td>你准它看什麼、改什麼。</td><td>這次只要看，不用改。</td></tr>
<tr><td><strong>人工核准關卡（Approval Gate）</strong></td><td>動手之前，先停下來問你。</td><td>要新增行程，得等你按同意。</td></tr>
<tr><td><strong>撤銷（Revoke）</strong></td><td>把給過的權限收回來。</td><td>練習完取消連結，再問一次看看。</td></tr>
</tbody>
</table>
</div>

## 📚 必修閱讀

看你用的那一家就好，大概五分鐘。英文的可以用瀏覽器翻譯。

- <img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> **Gemini**　<a href="https://support.google.com/gemini/answer/13695044?hl=zh-Hant">連結和使用應用程式</a>（繁中）
- <img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> **Claude**　<a href="https://support.claude.com/en/articles/10166901-use-google-workspace-connectors">連接 Google 的服務</a>
- <picture class="aaz-brand-openai"><source media="(prefers-color-scheme: dark)" srcset="../../resources/ui/brands/openai-dark.svg" /><img class="aaz-brand-icon" src="../../resources/ui/brands/openai.svg" alt="" width="24" height="24" align="absmiddle" /></picture> **ChatGPT**　<a href="https://help.openai.com/en/articles/20001495-managing-app-permissions-in-chatgpt">管理 App 的權限</a>

## 🛠 動手練習

> **安全提醒**　練習 1 不用連帳號，行程都是編的。練習 2 會連到你自己的日曆，連之前先看[四件事](#calendar-connect)。

一樣假設今天是 1 月 8 日星期五。

<a id="calendar-paste"></a>
### 練習 1：把行程貼給它看

**① 開一個新對話，整段複製貼上。**

```text
今天是 1 月 8 日（五）。
這是我下週的行事曆：

1/11（一）09:30–10:30
週會

1/14（四）16:00–17:00
接小孩

1/15（五）10:00–11:30
客戶簡報

牙醫說洗牙可以改成：
1/14（四）15:00
或 1/15（五）10:00

哪個時間撞到了？
另一個來得及嗎？
看不出來的，
告訴我還缺什麼。
```

**② 看看它怎麼說。**

- **週五 10:00**　撞到客戶簡報。A1 建議的時間，其實不行。
- **週四 15:00**　沒有重疊，可是四點要到學校。它應該告訴你，還缺「洗牙要多久」和「診所到學校多遠」。

如果它直接說「週四來得及」，可以問它「你怎麼知道一小時內洗得完？」

**③ 兩個都不好選，再問一個時間。** 簡報 11:30 結束，吃完午飯，兩點以後比較剛好。

```text
1/15（五）下午
兩點以後呢？
```

它會說行事曆上沒有行程。**沒寫不代表真的有空，** 想想看有沒有忘記放進去的事。

沒有的話，在「下週清單」的牙醫那行補一句「問 1/15（五）下午兩點以後」。A3 就拿這句去回牙醫。

<a id="calendar-connect"></a>
### 練習 2：讓它自己去看

偶爾對一次，貼上就好。每週都要對的話，可以讓助手自己看。

日曆裡有不想讓它看的事，就停在練習 1。想試的話，也可以換一個沒在用的 Google 帳號，假行程也加在那裡。

**① 先在 Google 日曆新增三筆假行程。** 年份選 **2027**。名稱前面加「練習」，之後比較好刪。

<table align="center">
<thead><tr><th scope="col">行程名稱</th><th scope="col">日期和時間</th></tr></thead>
<tbody>
<tr><th scope="row">練習 週會</th><td>1/11　09:30–10:30</td></tr>
<tr><th scope="row">練習 接小孩</th><td>1/14　16:00–17:00</td></tr>
<tr><th scope="row">練習 客戶簡報 B 會議室</th><td>1/15　10:00–11:30</td></tr>
</tbody>
</table>

<!-- connector-safety:start -->
**② 按下連接之前，先看四件事：**

1. **看什麼？** 它看得到的可能是整份日曆，不只這三筆。
2. **送去哪？** 內容會交給你選的那家助手處理。
3. **能改什麼？** 有些能新增或刪除行程。有「每次都問」就選這個，留一道**人工核准關卡**。
4. **怎麼收回？** 先找到「取消連結」在哪裡，再按連接。
<!-- connector-safety:end -->

**③ 找到連接的地方。**

- <img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> **Gemini**　選單 → 自訂 → 連接器 → 新增
- <img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> **Claude**　聊天框的「＋」→ Connectors → Manage connectors
- <picture class="aaz-brand-openai"><source media="(prefers-color-scheme: dark)" srcset="../../resources/ui/brands/openai-dark.svg" /><img class="aaz-brand-icon" src="../../resources/ui/brands/openai.svg" alt="" width="24" height="24" align="absmiddle" /></picture> **ChatGPT**　Settings → Plugins，看有沒有 Google Calendar

用別的助手，或找不到按鈕，可以看[各家的設定位置](../../resources/personal-assistant-reference.md#product-settings)。

**④ 開一個新對話，這次不貼行程。** 舊對話裡已經有答案，看不出它有沒有真的去看。

```text
請看我的行事曆，
2027 年 1 月 14 日
和 1 月 15 日。

牙醫可以改成
1/14（四）15:00
或 1/15（五）10:00。

哪個時間撞到了？
寫出那一筆的名稱，
還有開始和結束時間。
只看，不要新增或修改。
```

**⑤ 它說得出「B 會議室」嗎？** 這四個字只寫在日曆裡，你從來沒跟它說過。說得出來，才是真的看過。

<a id="calendar-revoke"></a>
### 練習 3：把權限收回來

**① 取消連結。** 回到剛才連接的地方。這個動作就叫**撤銷**。

- <img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> **Gemini**　連接器 → 更多選項 → 取消連結
- <img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> **Claude**　Connectors 裡選 Google Calendar → Disconnect
- <picture class="aaz-brand-openai"><source media="(prefers-color-scheme: dark)" srcset="../../resources/ui/brands/openai-dark.svg" /><img class="aaz-brand-icon" src="../../resources/ui/brands/openai.svg" alt="" width="24" height="24" align="absmiddle" /></picture> **ChatGPT**　Settings → Plugins → 選那個 App → 中斷連接

**② 再開一個新對話，貼上練習 2 的同一段。** 這次它應該說看不到你的行事曆。

**③ 它還是答得出「B 會議室」？** 可能是從舊對話或記憶裡找到的。把練習 2 那次對話刪掉，再開新對話試一次。還是記得，就到設定裡看它的記憶存了什麼。

**收回權限，只管以後看不看得到。** 它已經讀過的內容，可能還留在對話裡。Claude 的說明就寫，要刪掉那次對話，讀過的資料才會一起刪。

三筆假行程先留著，A4 還會用一次。

<a id="calendar-yours"></a>
## 🌱 換成自己的事

先從「只看」開始，例如找一段空檔。這次它看的是你真的行程，先想想那四件事，再照練習 2 連一次。

```text
請看我這週的行事曆，
找出哪幾天下午
有連續兩小時的空檔。
只告訴我時間，
不要新增或修改。
```

拿手機日曆對一次。只是試試的話，看完記得取消連結。

連續幾週都沒看錯，再考慮讓它幫你新增行程，**每次都先問你**。

公司或學校的日曆，常常有同事和客戶的名字。先問管理的人，能不能連到外面的 AI。

## 🙋 需要幫忙嗎？

<details markdown="1">
<summary>找不到按鈕、看不到行程，或時間差很多？</summary>

- **找不到連接器**　先更新 App，或用電腦的瀏覽器登入。還是沒有，可能是帳號還沒開放，繼續用練習 1 的方法就好。
- **說看不到行程**　看看假行程的年份是不是 2027，也看看是不是放在同一個 Google 帳號。
- **時間差了好幾個小時**　跟它說「請用台北時間」，再看日曆設定的時區。
- **它想新增或刪除行程**　先按不同意，再說一次「只看，不要改」。
- **用 iPhone 的行事曆**　行程如果沒有同步到 Google 日曆，助手就看不到。貼上文字最快。

</details>

## 📖 想多懂一點？這些都免費

先挑一個就好。

<table align="center">
<thead><tr><th scope="col">你可能會想問</th><th scope="col">可以看這個</th></tr></thead>
<tbody>
<tr><th scope="row">連了帳號，會有什麼風險？</th><td>課程　<a href="https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/zh-TW/06-building-trustworthy-agents/README.md">微軟：建立值得信賴的 AI 代理</a><br>繁中，由機器翻譯。先看講威脅的那一段，程式碼可以跳過。</td></tr>
<tr><th scope="row">可以只讓人看我忙不忙嗎？</th><td>官方說明　<a href="https://support.google.com/calendar/answer/37082?hl=zh-Hant">Google 日曆的分享設定</a><br>跟人分享時，可以只顯示有沒有空，不顯示在忙什麼。</td></tr>
</tbody>
</table>

<small>內容查核 · 2026-12-31 UTC</small>

<a id="calendar-privacy"></a>

## 🎯 精選 Projects

要連自己的帳號時，再回來看。星號是這份教材的推薦度，看的是對初學者有沒有幫助。

<div class="reader-resource-catalog" role="region" tabindex="0" aria-label="精選連接器和權限說明" data-stage-projects="true">
<table align="center">
<thead>
<tr><th scope="col">分類</th><th scope="col">Project</th><th scope="col">推薦度</th><th scope="col" nowrap>適合誰</th><th scope="col" nowrap>先注意什麼</th></tr>
</thead>
<tbody>
<tr><th scope="rowgroup" rowspan="2" align="center" valign="middle">連接器</th><td><a href="https://help.openai.com/en/articles/11487775-connectors-in"><picture class="aaz-brand-openai"><source media="(prefers-color-scheme: dark)" srcset="../../resources/ui/brands/openai-dark.svg" /><img class="aaz-brand-icon" src="../../resources/ui/brands/openai.svg" alt="" width="24" height="24" align="absmiddle" /></picture> ChatGPT 的 App</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td nowrap>想知道它能查什麼、改什麼</td><td nowrap>能不能用要看方案和地區</td></tr>
<tr><td><a href="https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities"><img class="aaz-brand-icon" src="../../resources/ui/brands/claude.svg" alt="" width="24" height="24" align="absmiddle" /> Claude 的連接器</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐</span></td><td nowrap>想找到怎麼連、怎麼解除</td><td nowrap>英文說明，只講 Claude</td></tr>
</tbody>
<tbody>
<tr><th scope="rowgroup" rowspan="1" align="center" valign="middle">隱私</th><td><a href="https://support.google.com/gemini/answer/13594961?hl=en"><img class="aaz-brand-icon" src="../../resources/ui/brands/gemini.svg" alt="" width="24" height="24" align="absmiddle" /> Gemini 隱私中心</a></td><td align="center" valign="middle"><span data-field="rating">⭐⭐⭐⭐⭐</span></td><td nowrap>想知道對話留多久、誰看得到</td><td nowrap>不想被別人看到的事，先別連</td></tr>
</tbody>
</table>
</div>

<small>只看官方文件，沒有用真的帳號逐一試過 · 2026-12-31 UTC</small>

## ✅ 進 A3 前的自我檢查

- [ ] 我知道週五 10:00 撞到什麼，也說得出週四 15:00 還缺哪些資訊。
- [ ] 「下週清單」的牙醫那行，已經改成問週五下午兩點以後。
- [ ] 有連日曆的話，它說得出簡報在「B 會議室」。
- [ ] 有連日曆的話，我取消了連結，也開新對話確認它看不到了。

牙醫還在等你回。交給助手寫，它會不會把「我要接小孩、有客戶簡報」全寫進去？[A3 用你的語氣回，再把做法存起來](./A3-save-the-method.md)。
