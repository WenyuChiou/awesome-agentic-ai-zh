/* Only --import-original uses Chromium. The released SVG includes the typeset
 * artwork, so viewers and ordinary rebuilds need no fonts or browser runtime. */
const { readFileSync } = require("node:fs");
const { chromium } = require("playwright");

// Keep exercises and product names in the linked chapters. The map answers
// where to start and what each station teaches, even if an example changes.
const banner = require("./roadmap-labels.json");

// Every position comes from build-banner.py, so the printed lines are exactly
// the lines the animated dots follow.
const colors = {
  a: { line: "#0668ff", label: "#07559e", title: "#005cbf", paper: "#f4f9fe" },
  b: { line: "#00965a", label: "#00693f", title: "#007a49", paper: "#f2fbf6" },
  c: { line: "#ff8500", label: "#984605", title: "#c55300", paper: "#fefbf7" },
};
const NAVY = "#0b1f44";
// Route A has no chapter numbers, so its stops use line icons on a 24px grid.
const symbols = {
  a1: "M4 5h16v11H10l-4 4v-4H4z",
  a2: "M6 11h12v9H6zM8.5 11V8a3.5 3.5 0 0 1 7 0v3M12 14.5v2.5",
  a3: "M7 4h10v16l-5-4-5 4z",
  a4: "M12 4a8 8 0 1 0 0 16 8 8 0 0 0 0-16M12 8v4.5l3 2",
};
const cardSymbols = { a: "M8 3h8v18H8zM11 18h2", b: "M5 7l4 4-4 4M12 16h7" };
const numbers = { b1: "B1", b2: "B2", b3: "B3", s3: "3", s4: "4", s6: "6", s7: "7", s75: "7.5" };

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

function routeOf(id) {
  return id[0] === "s" ? (id === "s5" ? "b" : "c") : id[0];
}

function bannerText(lang, { art, nodes, paths, cards, clear, subtitle, hubLabel }) {
  const b = banner[lang];
  const en = lang === "en";
  const out = [];
  const esc = value => value.replace(/&/g, "&amp;");
  const text = (x, y, value, size, fill, weight = 700, anchor = "middle") => out.push(
    `<text x="${x}" y="${y}" font-size="${size}" fill="${fill}" font-weight="${weight}" text-anchor="${anchor}">${esc(value)}</text>`);
  const symbol = (d, cx, cy, scale, color, width) => out.push(
    `<g transform="translate(${cx - 12 * scale} ${cy - 12 * scale}) scale(${scale})"><path d="${d}" fill="none" stroke="${color}" stroke-width="${width}" stroke-linejoin="round" stroke-linecap="round"/></g>`);

  for (const [x, y, w, h, fill] of clear) out.push(`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${fill}"/>`);
  text(subtitle.x, subtitle.y, b.subtitle.slice(0, subtitle.replace || undefined), subtitle.size, "#0b1138", 700, "start");

  for (const [id, route, d] of paths)
    out.push(`<path data-edge="${id}" d="${d}" fill="none" stroke="${colors[route].line}" stroke-width="3.6" marker-end="url(#tip-${route})"/>`);

  for (const [id, label] of Object.entries(b.stops)) {
    const [x, y, w, h, r] = nodes[id];
    const { line, label: ink } = colors[routeOf(id)];
    const cx = x + w / 2;
    out.push(`<rect data-box="${id}" x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="#fff" stroke="${line}" stroke-width="2.6"/>`);
    if (symbols[id]) symbol(symbols[id], cx, y + h / 2, 1.5, NAVY, 1.9);
    else text(cx, y + h / 2 + 10, numbers[id], numbers[id].length > 2 ? 21 : 28, NAVY);
    text(cx, y + h + 27, label, en ? 18 : 21, ink, 700);
  }

  const [x, y, w, h, r] = nodes.s5;
  const mid = x + w / 2;
  out.push(`<rect data-box="s5" x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${colors.b.paper}" stroke="${colors.b.line}" stroke-width="3"/>`);
  text(mid, y + 42, `Stage 5${en ? " · " : "　"}${b.s5[0]}`, en ? 23 : 25, colors.b.label);
  out.push(`<path d="M${x + 24} ${y + 62}H${x + w - 24}" stroke="${colors.b.line}" stroke-opacity=".5" stroke-width="1.6"/>`);
  text(mid, y + 101, b.s5[1], en ? 19 : 21, "#081c3a");

  for (const [id, [cx0, cy0, cw, ch]] of Object.entries(cards.boxes)) {
    const { line, title, paper } = colors[id];
    const cx = cx0 + 36, cy = cy0 + ch / 2;
    out.push(`<rect data-box="card-${id}" x="${cx0}" y="${cy0}" width="${cw}" height="${ch}" rx="13" fill="${paper}" stroke="${line}" stroke-opacity=".42" stroke-width="1.6"/>`);
    if (id === "c") {
      // Reuse the wrench badge from the original artwork.
      const [sx, sy, side] = cards.wrench;
      out.push(`<clipPath id="badge"><circle cx="${cx}" cy="${cy}" r="23"/></clipPath>` +
        `<g clip-path="url(#badge)"><image href="${art}" width="1672" height="941" transform="translate(${cx - sx - side / 2} ${cy - sy - side / 2})"/></g>`);
    } else {
      out.push(`<circle cx="${cx}" cy="${cy}" r="23" fill="${line}"/>`);
      symbol(cardSymbols[id], cx, cy, 1.12, "#fff", 2.1);
    }
    text(cx0 + 68, cy0 + 27, b.cards[id][0], en ? 17.5 : 18.5, title, 700, "start");
    text(cx0 + 68, cy0 + 50, b.cards[id][1], en ? 16 : 17, "#081c3a", 700, "start");
  }

  text(hubLabel.x, hubLabel.y, b.shared, en ? 19 : 21, "#4216a8");
  const tips = Object.entries(colors).map(([id, { line }]) =>
    `<marker id="tip-${id}" viewBox="0 0 12 12" refX="3" refY="6" markerWidth="17" markerHeight="17" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L12 6L0 12z" fill="${line}"/></marker>`);
  return `<svg xmlns="http://www.w3.org/2000/svg" width="1672" height="941" style="position:absolute;left:0;top:0"><defs>${tips.join("")}</defs>${out.join("")}</svg>`;
}

// Labels must stay clear of each other, of every line, and inside their box.
function overlaps() {
  const svg = document.querySelector("svg");
  const hit = (a, b, gap = 0) => a[0] < b[2] + gap && b[0] < a[2] + gap && a[1] < b[3] + gap && b[1] < a[3] + gap;
  // Trim the font's empty ascent and descent.
  const edges = (e, trim = 0) => { const r = e.getBBox(); return [r.x, r.y + r.height * trim, r.x + r.width, r.y + r.height * (1 - trim)]; };
  const texts = [...svg.querySelectorAll(":scope > text")].map(e => [e.textContent, edges(e, .16)]);
  const boxes = [...svg.querySelectorAll("[data-box]")].map(e => [e.dataset.box, edges(e)]);
  const lines = [...svg.querySelectorAll("[data-edge]")].map(e => {
    const points = [], length = e.getTotalLength();
    for (let d = 0; d <= length; d += 2) { const p = e.getPointAtLength(d); points.push([p.x, p.y]); }
    return [e.dataset.edge, points];
  });
  const found = [];
  texts.forEach(([name, a], i) => {
    for (const [other, b] of texts.slice(i + 1)) if (hit(a, b)) found.push(`${name} / ${other}`);
    for (const [id, b] of boxes) if (hit(a, b) && !(a[0] >= b[0] + 5 && a[2] <= b[2] - 5 && a[1] >= b[1] + 3 && a[3] <= b[3] - 3)) found.push(`${name} crosses ${id}`);
    for (const [id, points] of lines) if (points.some(([x, y]) => hit(a, [x, y, x, y], 5))) found.push(`${name} / line ${id}`);
  });
  lines.forEach(([id, a], i) => lines.slice(i + 1).forEach(([other, b]) => {
    // Routes share one start point, then must never touch again.
    const start = a[0][0] === b[0][0] && a[0][1] === b[0][1] ? 45 : 0;
    if (a.some(([x, y]) => x > a[0][0] + start && b.some(([u, v]) => Math.hypot(x - u, y - v) < 5))) found.push(`${id} meets ${other}`);
  }));
  return found;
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
    const family = lang === "zh-Hans" ? "Noto Sans CJK SC" : "Noto Sans CJK TC";
    const font = hero ? '"'+family+'"' : '"Segoe UI","Microsoft JhengHei",sans-serif';
    await page.setContent('<html lang="'+lang+'"><style>body{margin:0;font:700 22px/1.2 '+font+';color:#081c3a}'+
      (hero ? '' : ':lang(zh-Hans){font-family:"Microsoft YaHei",sans-serif}')+'div,span{display:flex;align-items:center;justify-content:center;text-align:center;box-sizing:border-box}'+
      'div{position:absolute;flex-direction:column}span{flex-shrink:0;text-wrap:balance}</style>'+
      '<img src="data:image/png;base64,'+art+'">'+(hero ? bannerText(lang, {...JSON.parse(geometry), art: "data:image/png;base64,"+art}) : roleText(lang))+'</html>');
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
    if (hero) {
      const problems = await page.evaluate(overlaps);
      if (problems.length) throw new Error("Overlapping artwork:\n" + problems.join("\n"));
    }
    process.stdout.write(await page.screenshot());
  } finally {
    await browser.close();
  }
}

render(...process.argv.slice(2)).catch(error => { console.error(error); process.exitCode = 1; });
