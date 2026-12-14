/* Only --import-original uses Chromium. The released SVG includes the typeset
 * artwork, so viewers and ordinary rebuilds need no fonts or browser runtime. */
const { readFileSync } = require("node:fs");
const { chromium } = require("playwright");

const banner = {
  "zh-TW": {
    title: "路線 A — Agent 使用者", action: "用現成的 Agent 做事",
    legend: "使用現成的 Agent", roles: "依需求選讀",
    tagBox: [87, 526, 214, 63, "#f4f9fe"], keyBox: [173, 819, 229, 37, "#fefefe"],
    center: 1524, size: 19,
  },
  "zh-Hans": {
    title: "路线 A — Agent 用户", action: "用现成的 Agent 做事",
    legend: "使用现成的 Agent", roles: "按需选读",
    tagBox: [91, 541, 211, 66, "#f5fafd"], keyBox: [180, 822, 234, 40, "#fefefe"],
    center: 1540, size: 19,
  },
  en: {
    title: "Track A — Agent User", action: "Use an existing agent",
    legend: "Use an Existing<br>Agent", roles: "Optional paths",
    tagBox: [87, 541, 203, 58, "#fdfdfc"], keyBox: [179, 808, 248, 68, "#fdfcfb"],
    center: 1537, size: 18,
  },
};

const roles = {
  "zh-TW": [
    "角色選讀", "你想先試哪件事？", "挑一個練習就好，不用等到 Stage 8。",
    "AI 做完後，記得自己檢查一次。",
    ["研究人員", "讀一篇論文，<br>核對 AI 的回答"],
    ["開發者", "改一句專案說明，<br>比對前後差異"],
    ["教師", "設計 15 分鐘的<br>影子實驗"],
    ["知識工作者", "把會議紀錄<br>整理成待辦清單"],
    ["日常使用者", "把一則訊息<br>寫成提醒草稿"],
  ],
  "zh-Hans": [
    "角色选读", "你想先试哪件事？", "挑一个练习就好，不用等到 Stage 8。",
    "AI 做完后，记得自己检查一次。",
    ["研究人员", "读一篇论文，<br>核对 AI 的回答"],
    ["开发者", "改一句项目说明，<br>对比修改前后"],
    ["教师", "设计 15 分钟的<br>影子实验"],
    ["知识工作者", "把会议记录<br>整理成待办清单"],
    ["日常用户", "把一条消息<br>写成提醒草稿"],
  ],
  en: [
    "Choose a role", "What would you like to try first?", "Pick one exercise. You can start before Stage 8.",
    "Check the AI’s work before you use it.",
    ["Researchers", "Check AI answers against a paper."],
    ["Developers", "Edit a line in the README and check what changed."],
    ["Teachers", "Plan a 15-minute shadow experiment."],
    ["Knowledge Workers", "Turn meeting notes into a to-do list."],
    ["Everyday Users", "Turn a message into a draft reminder."],
  ],
};

function box([x, y, w, h, fill], style, content) {
  return '<div style="left:'+x+'px;top:'+y+'px;width:'+w+'px;height:'+h+'px;background:'+fill+';'+style+'">'+content+'</div>';
}

function bannerText(lang) {
  const b = banner[lang];
  const left = "align-items:start;padding-left:6px;text-align:left;white-space:nowrap;";
  return box(b.tagBox, left+'font-size:'+b.size+'px;line-height:1.55',
    '<span style="color:#005cbf">'+b.title+'</span><span>'+b.action+'</span>') +
    box(b.keyBox, left+'font-size:'+(lang === 'en' ? 25 : 22)+'px', b.legend) +
    box([b.center-116,118,232,43,"transparent"], "font-size:"+(lang === 'en' ? 24 : 29)+"px", b.roles);
}

function roleText(lang) {
  const [subtitle, question, hint, footer, ...tasks] = roles[lang];
  const en = lang === 'en';
  // Fit the original five columns below the icons on the shared 1600 × 900 canvas.
  const boxes = [
    [51,271,"#064397","#f0f5ff"], [364,271,"#006338","#effbf2"],
    [677,244,"#a30649","#fdf3f9"], [965,271,"#5f1c8d","#f9f2fe"],
    [1279,261,"#804500","#fffbe8"],
  ];
  return box([496,11,608,63,"white"], "font-size:28px", "awesome-agentic-ai-zh — "+subtitle) +
    box([366,111,869,134,"white"], 'gap:11px;font-size:'+(en ? 46 : 56)+'px',
      question+'<span style="font-weight:500;color:#344a67;line-height:1.5;font-size:26px">'+hint+'</span>') +
    box([76,837,816,51,"white"], "align-items:start;padding-left:10px;font-size:23px;font-weight:500", footer) +
    boxes.map(([x,w,color,paper],i) => {
      const [role,task] = tasks[i];
      return box([x,548,w,236,paper], "border-radius:0 0 17px 17px",
        '<span style="height:91px;color:'+color+';font-size:'+(en ? 29 : 33)+'px">'+role+'</span>'+
        '<span style="width:92%;height:142px;border-top:1px solid #9caaba;font-weight:500;line-height:1.38;font-size:'+
        (en ? 23 : 26)+'px">'+task+'</span>');
    }).join("");
}

async function render(kind, lang) {
  const browser = await chromium.launch();
  try {
    const hero = kind === "banner";
    const page = await browser.newPage({viewport: hero ? {width:1672,height:941} : {width:1600,height:900}});
    const art = readFileSync(0).toString("base64");
    await page.setContent('<html lang="'+lang+'"><style>body{margin:0;font:700 22px/1.2 "Segoe UI","Microsoft JhengHei",sans-serif;color:#081c3a}'+
      ':lang(zh-Hans){font-family:"Microsoft YaHei",sans-serif}div,span{display:flex;align-items:center;justify-content:center;text-align:center;box-sizing:border-box}'+
      'div{position:absolute;flex-direction:column}span{flex-shrink:0;text-wrap:balance}</style>'+
      '<img src="data:image/png;base64,'+art+'">'+(hero ? bannerText(lang) : roleText(lang))+'</html>');
    await page.evaluate(async () => {
      await document.images[0].decode();
      await document.fonts.ready;
      if (document.images[0].naturalWidth !== innerWidth || document.images[0].naturalHeight !== innerHeight)
        throw new Error("Unexpected illustration size");
      for (const el of document.querySelectorAll("div,span")) {
        if (el.scrollWidth > el.clientWidth+1 || el.scrollHeight > el.clientHeight+1)
          throw new Error("Label overflow: "+el.textContent+" "+[el.scrollWidth,el.clientWidth,el.scrollHeight,el.clientHeight]);
      }
    });
    process.stdout.write(await page.screenshot());
  } finally {
    await browser.close();
  }
}

render(...process.argv.slice(2)).catch(error => { console.error(error); process.exitCode = 1; });
