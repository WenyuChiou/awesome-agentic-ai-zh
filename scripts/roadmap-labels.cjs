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
// Route badges are line icons on a 24px grid. Route C reuses the original wrench.
const cardSymbols = { a: "M8 3h8v18H8zM11 18h2", b: "M5 7l4 4-4 4M12 16h7" };
const circleColors = {
  base: { line: "#626b79", paper: "#f7f9fc", title: "#0b1138", ink: "#0b1f44" },
  bc: { line: "#626b79", paper: "#f7f9fc", title: "#0b1138", ink: "#0b1f44" },
  hub: { line: "#5820bd", paper: "#f9f8ff", title: "#4216a8", ink: "#33137f" },
};

const roles = {
  "zh-TW": [
    "角色選讀", "你想先試哪件事？", "挑一個練習就好，不用等到最後一章。",
    "AI 做完後，記得自己檢查一次。",
    ["研究人員", "讀一篇論文，<br>核對 AI 的回答"],
    ["開發者", "改一句專案說明，<br>比對前後差異"],
    ["教師", "設計 15 分鐘的<br>影子實驗"],
    ["知識工作者", "把會議紀錄<br>整理成待辦清單"],
    ["日常使用者", "把一則訊息<br>寫成提醒草稿"],
  ],
  "zh-Hans": [
    "角色选读", "你想先试哪件事？", "挑一个练习就好，不用等到最后一章。",
    "AI 做完后，记得自己检查一次。",
    ["研究人员", "读一篇论文，<br>核对 AI 的回答"],
    ["开发者", "改一句项目说明，<br>对比修改前后"],
    ["教师", "设计 15 分钟的<br>影子实验"],
    ["知识工作者", "把会议记录<br>整理成待办清单"],
    ["日常用户", "把一条消息<br>写成提醒草稿"],
  ],
  en: [
    "Choose a role", "What would you like to try first?", "Pick one exercise. No need to wait for the last chapter.",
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
  return id[0];
}

function bannerText(lang, { art, size: [width, height], nodes, paths, cards, clear, subtitle, circles, stations }) {
  const b = banner[lang];
  const en = lang === "en";
  const out = [];
  const esc = value => value.replace(/&/g, "&amp;");
  const text = (x, y, value, size, fill, weight = 700, anchor = "middle", own = "") => out.push(
    `<text data-own="${own}" x="${x}" y="${y}" font-size="${size}" fill="${fill}" font-weight="${weight}" text-anchor="${anchor}">${esc(value)}</text>`);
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
    out.push(`<image href="${stations[id]}" x="${cx - 22}" y="${y + h / 2 - 17}" width="44" height="44"/>`);
    // The number sits on the top edge, so the icon has the box to itself.
    out.push(`<rect x="${cx - 21}" y="${y - 12}" width="42" height="24" rx="12" fill="${ink}"/>`);
    text(cx, y + 6, id.toUpperCase(), 17, "#fff", 700, "middle", id);
    text(cx, y + h + 28, label, en ? 20 : 23, ink, 700);
  }

  for (const [id, { icons, left, top, step, size }] of Object.entries(circles)) {
    const spec = circles[id];
    const [x, y, , , r] = nodes[id === "hub" ? "s8" : id];
    const cx = x + r, cy = y + r;
    const { line, paper, title, ink } = circleColors[id];
    const words = b[id];
    out.push(`<circle data-box="${id}" cx="${cx}" cy="${cy}" r="${r}" fill="${paper}" stroke="${line}" stroke-width="3.2"/>`);
    text(cx, cy + top - (words.note ? 50 : size / 2 + 16), words.title, en ? spec.title - 4 : spec.title, title);
    if (words.note) text(cx, cy + top - 27, words.note, 17, title, 500);
    words.rows.forEach((row, i) => {
      const middle = cy + top + i * step;
      out.push(`<image href="${icons[i]}" x="${cx + left}" y="${middle - size / 2}" width="${size}" height="${size}"/>`);
      text(cx + left + size + 10, middle + 7, row, en ? spec.text - 2 : spec.text, ink, 700, "start");
    });
  }

  Object.entries(cards.boxes).forEach(([id, [x, y, w, h]], i) => {
    const { line, title } = colors[id];
    const cx = x + 74, cy = y + h / 2, left = cx + cards.badge + 22;
    if (i) out.push(`<path d="M${x} ${y + 20}V${y + h - 22}" stroke="#d6dce1" stroke-width="1.6"/>`);
    if (id === "c") {
      const [sx, sy, side] = cards.wrench;
      out.push(`<clipPath id="badge"><circle cx="${cx}" cy="${cy}" r="${cards.badge + 1}"/></clipPath>` +
        `<g clip-path="url(#badge)"><image href="${art}" width="${width}" height="${height}" transform="translate(${cx - sx - side / 2} ${cy - sy - side / 2})"/></g>`);
    } else {
      out.push(`<circle cx="${cx}" cy="${cy}" r="${cards.badge}" fill="${line}"/>`);
      symbol(cardSymbols[id], cx, cy, 2.05, "#fff", 2);
    }
    const [route, purpose] = b.cards[id][0].split(" — ");
    text(left, cy - 23, route, en ? 20 : 21, title, 700, "start");
    text(left, cy + 9, purpose, en ? 23 : 26, NAVY, 700, "start");
    text(left, cy + 37, b.cards[id][1], en ? 16.5 : 18, "#33435c", 500, "start");
  });

  const tips = Object.entries(colors).map(([id, { line }]) =>
    `<marker id="tip-${id}" viewBox="0 0 12 12" refX="3" refY="6" markerWidth="17" markerHeight="17" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L12 6L0 12z" fill="${line}"/></marker>`);
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${width}" height="${height}" style="position:absolute;left:0;top:0"><defs>${tips.join("")}</defs>${out.join("")}</svg>`;
}

// Labels must stay clear of each other, of every line, and inside their box.
function overlaps() {
  const svg = document.querySelector("svg");
  const hit = (a, b, gap = 0) => a[0] < b[2] + gap && b[0] < a[2] + gap && a[1] < b[3] + gap && b[1] < a[3] + gap;
  // Trim the font's empty ascent and descent.
  const edges = (e, trim = 0) => { const r = e.getBBox(); return [r.x, r.y + r.height * trim, r.x + r.width, r.y + r.height * (1 - trim)]; };
  const texts = [...svg.querySelectorAll(":scope > text")].map(e => [e.textContent, edges(e, .16), e.dataset.own]);
  const rounds = [...svg.querySelectorAll("circle[data-box]")].map(e => [e.dataset.box, e.cx.baseVal.value, e.cy.baseVal.value, e.r.baseVal.value]);
  const boxes = [...svg.querySelectorAll("rect[data-box]")].map(e => [e.dataset.box, edges(e)]);
  const pictures = [...svg.querySelectorAll(":scope > image")].map(e => edges(e));
  const lines = [...svg.querySelectorAll("[data-edge]")].map(e => {
    const points = [], length = e.getTotalLength();
    for (let d = 0; d <= length; d += 2) { const p = e.getPointAtLength(d); points.push([p.x, p.y]); }
    return [e.dataset.edge, points];
  });
  const found = [];
  texts.forEach(([name, a, own], i) => {
    for (const [other, b] of texts.slice(i + 1)) if (hit(a, b)) found.push(`${name} / ${other}`);
    for (const [id, b] of boxes) if (id !== own && hit(a, b) && !(a[0] >= b[0] + 5 && a[2] <= b[2] - 5 && a[1] >= b[1] + 3 && a[3] <= b[3] - 3)) found.push(`${name} crosses ${id}`);
    for (const picture of pictures) if (hit(a, picture)) found.push(`${name} covers an icon`);
    for (const [id, cx, cy, r] of rounds) {
      const far = Math.max(...[a[0], a[2]].flatMap(x => [a[1], a[3]].map(y => Math.hypot(x - cx, y - cy))));
      const near = Math.hypot(Math.max(a[0] - cx, 0, cx - a[2]), Math.max(a[1] - cy, 0, cy - a[3]));
      if (near < r && far > r - 6) found.push(`${name} crosses ${id}`);
    }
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

async function render(kind, lang) {
  const browser = await chromium.launch();
  try {
    const hero = kind === "banner";
    const input = readFileSync(0);
    // The banner also receives the drawing plan. The role map receives only its picture.
    const { art, geometry } = hero ? JSON.parse(input) : { art: input.toString("base64") };
    const [width, height] = hero ? geometry.size : [1600, 900];
    const page = await browser.newPage({viewport: {width, height}});
    const family = lang === "zh-Hans" ? "Noto Sans CJK SC" : "Noto Sans CJK TC";
    const font = hero ? '"'+family+'"' : '"Segoe UI","Microsoft JhengHei",sans-serif';
    await page.setContent('<html lang="'+lang+'"><style>body{margin:0;font:700 22px/1.2 '+font+';color:#081c3a}'+
      (hero ? '' : ':lang(zh-Hans){font-family:"Microsoft YaHei",sans-serif}')+'div,span{display:flex;align-items:center;justify-content:center;text-align:center;box-sizing:border-box}'+
      'div{position:absolute;flex-direction:column}span{flex-shrink:0;text-wrap:balance}</style>'+
      '<img src="data:image/png;base64,'+art+'">'+(hero ? bannerText(lang, {...geometry, art: "data:image/png;base64,"+art}) : roleText(lang))+'</html>');
    await page.evaluate(async () => {
      await document.images[0].decode();
      await document.fonts.ready;
      await Promise.all([...document.querySelectorAll("svg image")].map(e => e.decode ? e.decode() : null));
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
