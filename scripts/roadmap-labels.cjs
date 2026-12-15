/* Only --import-original uses Chromium. The released SVG includes the typeset
 * artwork, so viewers and ordinary rebuilds need no fonts or browser runtime. */
const { readFileSync } = require("node:fs");
const { chromium } = require("playwright");

// Keep exercises and product names in the linked chapters. The map answers
// where to start and what each station teaches, even if an example changes.
const banner = require("./roadmap-labels.json");

// Locations in each source illustration. Station labels follow the animation
// bounds from build-banner.py so they stay centered as the artwork varies.
const layout = {
  "zh-TW": {
    terminal: [87, 526, 214, 63, "#f4f9fe"], build: [87, 627, 214, 63, "#fefbf7"],
    footer: [[172, 236], [568, 229], [951, 194]], roles: 1524, chat: [107, 814],
  },
  "zh-Hans": {
    terminal: [91, 541, 211, 66, "#f5fafd"], build: [90, 638, 213, 66, "#fefbf7"],
    footer: [[177, 246], [585, 226], [971, 172]], roles: 1540, chat: [112, 820],
  },
  en: {
    terminal: [87, 541, 203, 58, "#fdfdfc"], build: [86, 632, 202, 70, "#fdfdfc"],
    footer: [[173, 255], [598, 204], [961, 204]], roles: 1537, chat: [109, 814],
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

function chatIcon([x, y]) {
  // Animate just the three dots, keeping the speech bubble fixed.
  return box([x-54, y-54, 108, 108, "#fefefe"], "",
    '<svg viewBox="0 0 100 100" width="100" height="100">' +
    '<circle cx="50" cy="50" r="45.5" fill="#0069e0"/>' +
    '<path d="M33 28H67Q78 28 78 39V56Q78 67 67 67H47L33 78V67Q22 67 22 56V39Q22 28 33 28" fill="white"/>' +
    [38, 50, 62].map(cx => '<circle cx="'+cx+'" cy="48" r="3.7" fill="#0069e0"/>').join("") + '</svg>');
}

function bannerText(lang, {nodes, icons}) {
  const b = banner[lang];
  const l = layout[lang];
  const en = lang === "en";
  const left = "align-items:start;padding-left:6px;text-align:left;white-space:nowrap;";
  const lane = (key, color) => box(l[key], left+"font-size:"+(en ? 18 : 19)+"px;line-height:1.5",
    '<span style="color:'+color+'">'+b[key][0]+'</span><span>'+b[key][1]+'</span>');

  const stops = Object.entries(b.stops).map(([id, label]) => {
    const [x,y,w,h] = nodes[id];
    const width = id === "a3" ? 166 : en ? 100 : 80;
    const color = id.startsWith("a") ? "#07559e" : "#984605";
    return box([x+(w-width)/2, y+h+6, width, 32, "transparent"],
      "white-space:nowrap;font-size:"+(en ? 19 : 22)+"px;color:"+color, label);
  }).join("");

  const hubs = ["s5","s8"].map(id => {
    const [x,y,w,h] = nodes[id];
    const [ix,iy,iw,ih] = icons["hub"+id.slice(1)];
    const paper = lang === "zh-TW" ? "#faf9ff" : "#fefefe";
    const purple = "color:#4216a8;white-space:nowrap;font-size:";
    const right = ix+iw+1;
    return box([x+6, y+18, w-12, iy-y-22, paper], purple+"26px;line-height:1.36;gap:2px",
      "Stage "+id.slice(1)+"<span>"+b[id][0]+"</span>") +
      box([right, iy-1, x+w-right-6, ih+2, paper], purple+(en ? 19 : 22)+"px", b.shared) +
      box([x+6, y+h-92, w-12, 76, paper], "font-size:"+(en ? 18 : 21)+"px", b[id][1]);
  }).join("");

  // The original raster repeats the route names here. Cover all three captions
  // without touching the animated icons or the vertical rules between them.
  const colors = ["#005cbf", "#ac4900", "#006e51"];
  const footer = l.footer.map(([x, width], i) =>
    box([x, l.chat[1]-61, width, 122, en ? "#fdfcfb" : "#fefefe"],
      left+"font-size:"+(en ? 23 : 27)+"px;color:"+colors[i], b.steps[i])
  ).join("");

  return lane("terminal", "#005cbf") + lane("build", "#c55300") + stops + hubs +
    chatIcon(l.chat) + footer +
    box([l.roles-116,118,232,43,"transparent"], "font-size:"+(en ? 24 : 29)+"px", b.roles);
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

async function render(kind, lang, geometry) {
  const browser = await chromium.launch();
  try {
    const hero = kind === "banner";
    const page = await browser.newPage({viewport: hero ? {width:1672,height:941} : {width:1600,height:900}});
    const art = readFileSync(0).toString("base64");
    await page.setContent('<html lang="'+lang+'"><style>body{margin:0;font:700 22px/1.2 "Segoe UI","Microsoft JhengHei",sans-serif;color:#081c3a}'+
      ':lang(zh-Hans){font-family:"Microsoft YaHei",sans-serif}div,span{display:flex;align-items:center;justify-content:center;text-align:center;box-sizing:border-box}'+
      'div{position:absolute;flex-direction:column}span{flex-shrink:0;text-wrap:balance}</style>'+
      '<img src="data:image/png;base64,'+art+'">'+(hero ? bannerText(lang, JSON.parse(geometry)) : roleText(lang))+'</html>');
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
