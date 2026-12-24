/* The share card is the home map made simpler. Each route ends in one card with
 * its name and how long it takes, so it still reads at the size of a phone post.
 * Usage: node scripts/build-social-card.cjs (writes resources/ui/social/*.png) */
const { readFileSync } = require("node:fs");
const { join } = require("node:path");
const { chromium } = require("playwright");

const NAVY = "#0b1138", GREY = "#4a5870", RING = "#626b79";
// Every total includes the shared stages, the same as the estimate in the README.
const cards = {
  "zh-TW": {
    file: "social-preview.png", font: "Noto Sans CJK TC",
    title: "AI Agent 學習路徑", subtitle: "三條路線，找到你的路",
    base: ["共用基礎", "Stage 0–3"],
    shared: ["B、C 共用", ["key", "設邊界"], ["developer", "調 Harness"], ["workflow", "跑 Loop"]],
    routes: [
      { name: "A", purpose: "直接用助手", weeks: "約 2 週", stops: [["prompt", "交代事情"], ["key", "連接權限"], ["reading", "做成 Skill"], ["workflow", "串成流程"]] },
      { name: "B", purpose: "開發寫程式", weeks: "8–10 週", stops: [["knowledge-worker", "改檔案"], ["terminal", "改程式"], ["reading", "存規則"], ["integrate", "接工具"], ["check", "跑流程"]] },
      { name: "C", purpose: "自己建流程", weeks: "16–22 週", stops: [["tools", "工具迴圈"], ["memory", "記憶與 RAG"], ["branches", "排流程"], ["launch", "上線"]] },
    ],
    note: "每週 5–8 小時，已含共用基礎",
  },
  en: {
    file: "social-preview.en.png", font: "Noto Sans CJK TC",
    title: "AI Agent Learning Path", subtitle: "Three tracks, find your path", subtitleWidth: 372, weekSize: 33,
    base: ["Start here", "Stages 0–3"],
    shared: ["B + C", ["key", "Boundaries"], ["developer", "Harness"], ["workflow", "Loop"]],
    routes: [
      { name: "A", purpose: "Use an agent", weeks: "2 weeks", stops: [["prompt", "Hand over"], ["key", "Connect"], ["reading", "Make a Skill"], ["workflow", "Workflow"]] },
      { name: "B", purpose: "Code with one", weeks: "8–10 wks", stops: [["knowledge-worker", "Files"], ["terminal", "Code"], ["reading", "Rules"], ["integrate", "Tools"], ["check", "Full flow"]] },
      { name: "C", purpose: "Build your own", weeks: "16–22 wks", stops: [["tools", "Tool loop"], ["memory", "Memory, RAG"], ["branches", "Plan flow"], ["launch", "Go live"]] },
    ],
    note: "5–8 hours a week, Stages 0–3 included",
  },
  "zh-Hans": {
    file: "social-preview.zh-Hans.png", font: "Noto Sans CJK SC",
    title: "AI Agent 学习路径", subtitle: "三条路线，找到你的路",
    base: ["共用基础", "Stage 0–3"],
    shared: ["B、C 共用", ["key", "设边界"], ["developer", "调 Harness"], ["workflow", "跑 Loop"]],
    routes: [
      { name: "A", purpose: "直接用助手", weeks: "约 2 周", stops: [["prompt", "交代事情"], ["key", "连接权限"], ["reading", "做成 Skill"], ["workflow", "串成流程"]] },
      { name: "B", purpose: "开发写程序", weeks: "8–10 周", stops: [["knowledge-worker", "改文件"], ["terminal", "改程序"], ["reading", "存规则"], ["integrate", "接工具"], ["check", "跑流程"]] },
      { name: "C", purpose: "自己建流程", weeks: "16–22 周", stops: [["tools", "工具循环"], ["memory", "记忆与 RAG"], ["branches", "排流程"], ["launch", "上线"]] },
    ],
    note: "每周 5–8 小时，已含共用基础",
  },
};
const styles = [
  { line: "#0668ff", ink: "#005cbf", paper: "#f4f9fe" },
  { line: "#00965a", ink: "#007a49", paper: "#f2fbf6" },
  { line: "#ff8500", ink: "#b84d00", paper: "#fefbf7" },
];
const MARK = "M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z";
const icon = name => "data:image/webp;base64," +
  readFileSync(join(__dirname, `../resources/ui/course/${name}.webp`)).toString("base64");

function draw(card) {
  const out = [];
  const text = (x, y, value, size, fill, weight = 700, anchor = "middle") =>
    out.push(`<text x="${x}" y="${y}" font-size="${size}" fill="${fill}" font-weight="${weight}" text-anchor="${anchor}">${value}</text>`);
  const picture = (name, x, y, size) =>
    out.push(`<image href="${icon(name)}" x="${x - size / 2}" y="${y - size / 2}" width="${size}" height="${size}"/>`);
  const lanes = [236, 380, 524], middle = lanes[1], half = 31;
  const base = { x: 126, y: middle, r: 82 }, bc = { x: 748, y: (lanes[1] + lanes[2]) / 2, r: 92 };
  const first = 304, before = 600, last = 892, panel = 986, wide = 254, tall = 108;

  text(42, 96, card.title, 64, NAVY, 900, "start");
  const words = card.subtitleWidth ?? 270, right = 99 + words + 13;
  out.push(`<path data-rule="1" d="M46 142H86" stroke="${styles[0].line}" stroke-width="3.6"/><path data-rule="1" d="M${right} 142H${right + 40}" stroke="${styles[2].line}" stroke-width="3.6"/>`);
  text(99 + words / 2, 151, card.subtitle, 27, NAVY);
  text(954, 82, "awesome-agentic-ai-zh", 25, NAVY, 700, "start");
  out.push(`<path transform="translate(902 54) scale(2.4)" d="${MARK}" fill="${NAVY}"/>`);

  lanes.forEach((y, i) => {
    const down = Math.sign(y - middle), bend = 240;
    out.push(`<path d="M${base.x + base.r} ${middle}${down
      ? `H${bend - 20}Q${bend} ${middle} ${bend} ${middle + down * 20}V${y - down * 20}Q${bend} ${y} ${bend + 20} ${y}`
      : ""}H${panel - 14}" fill="none" stroke="${styles[i].line}" stroke-width="4"/>`);
    out.push(`<path d="M${panel - 16} ${y - 9}L${panel - 2} ${y}L${panel - 16} ${y + 9}z" fill="${styles[i].line}"/>`);
  });
  card.routes.forEach(({ name, purpose, weeks, stops }, i) => {
    const y = lanes[i], { line, ink, paper } = styles[i], shared = i > 0;
    stops.forEach(([image, label], index) => {
      const end = shared ? before : last, steps = stops.length - (shared ? 2 : 1);
      const x = index > steps ? last : first + (end - first) * index / steps;
      out.push(`<rect x="${x - half}" y="${y - half}" width="${2 * half}" height="${2 * half}" rx="15" fill="#fff" stroke="${line}" stroke-width="2.6"/>`);
      picture(image, x, y + 3, 44);
      // The number sits on the top edge, so the icon has the box to itself.
      out.push(`<rect x="${x - 21}" y="${y - half - 12}" width="42" height="24" rx="12" fill="${ink}"/>`);
      text(x, y - half + 6, `${name}${index + 1}`, 17, "#fff");
      text(x, y + half + 27, label, 22, ink);
    });
    out.push(`<rect data-card="1" x="${panel}" y="${y - tall / 2}" width="${wide}" height="${tall}" rx="18" fill="${paper}" stroke="${line}" stroke-width="2.8"/>`);
    out.push(`<circle data-badge="1" cx="${panel + 33}" cy="${y - 23}" r="17" fill="${line}"/>`);
    text(panel + 33, y - 15.5, name, 22, "#fff", 900);
    text(panel + 60, y - 14, purpose, 25, NAVY, 700, "start");
    out.push(`<g transform="translate(${panel + 33} ${y + 24})" fill="none" stroke="${line}" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"><circle r="15"/><path d="M0 -8.5V1L6.5 5.5"/></g>`);
    text(panel + 60, y + 38, weeks, card.weekSize ?? 39, ink, 900, "start");
  });
  for (const { x, y, r } of [base, bc])
    out.push(`<circle data-node="1" cx="${x}" cy="${y}" r="${r}" fill="#f9f9fd" stroke="${RING}" stroke-width="3.4"/>`);
  text(base.x, base.y - 2, card.base[0], 29, NAVY);
  text(base.x, base.y + 31, card.base[1], 22, GREY);
  text(bc.x, bc.y - 43, card.shared[0], 22, NAVY);
  card.shared.slice(1).forEach(([image, label], index) => {
    const y = bc.y - 16 + index * 32;
    picture(image, bc.x - 51, y, 28);
    text(bc.x - 31, y + 7, label, 19.5, NAVY, 700, "start");
  });
  text(panel + wide, 616, card.note, 20, GREY, 500, "end");
  return `<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="640"><rect width="1280" height="640" fill="#fff"/>${out.join("")}</svg>`;
}

(async () => {
  const browser = await chromium.launch();
  try {
    for (const [lang, card] of Object.entries(cards)) {
      const page = await browser.newPage({ viewport: { width: 1280, height: 640 }, deviceScaleFactor: 2 });
      await page.setContent(`<html lang="${lang}"><style>body{margin:0;font-family:"${card.font}"}svg{display:block}</style>${draw(card)}</html>`);
      await page.evaluate(() => document.fonts.ready);
      const clash = await page.evaluate(() => {
        const box = (e, trim) => { const b = e.getBBox(); return { x: b.x, y: b.y + b.height * trim, r: b.x + b.width, b: b.y + b.height * (1 - trim) }; };
        const hit = (p, q) => p.x < q.r && q.x < p.r && p.y < q.b && q.y < p.b;
        const words = [...document.querySelectorAll("text")].map(e => [e.textContent, box(e, .16)]);
        const pictures = [...document.querySelectorAll("image")].map(e => ["icon", box(e, 0)]);
        const found = words.flatMap(([a, p], i) => [...words.slice(i + 1), ...pictures].filter(([, q]) => hit(p, q)).map(([b]) => `${a} / ${b}`));
        // Neighbouring words need a gap, and nothing may touch the rules or leave a card.
        for (const [i, [a, p]] of words.entries()) for (const [b, q] of words.slice(i + 1))
          if (p.y < q.b && q.y < p.b && Math.max(p.x - q.r, q.x - p.r) < 8) found.push(`${a} / ${b} too close`);
        for (const e of document.querySelectorAll("[data-rule]")) for (const [a, p] of words) if (hit(p, box(e, 0))) found.push(`${a} / rule`);
        for (const e of document.querySelectorAll("[data-card]")) {
          const c = box(e, 0);
          for (const [a, p] of words) if (hit(p, c) && (p.x < c.x + 8 || p.r > c.r - 8)) found.push(`${a} / card edge`);
        }
        // Words and icons in a circle must stay inside it; the others must stay outside.
        for (const c of document.querySelectorAll("circle[data-node]")) {
          const [cx, cy, r] = ["cx", "cy", "r"].map(k => +c.getAttribute(k));
          for (const [name, p] of [...words, ...pictures]) {
            const inside = [[p.x, p.y], [p.r, p.y], [p.x, p.b], [p.r, p.b]].filter(([x, y]) => Math.hypot(x - cx, y - cy) < r).length;
            if (inside && inside < 4) found.push(`${name} / circle edge`);
          }
        }
        return found;
      });
      if (clash.length) throw new Error("Overlapping labels: " + clash.join(", "));
      await page.screenshot({ path: join(__dirname, "../resources/ui/social", card.file) });
      console.log(lang, card.file);
    }
  } finally {
    await browser.close();
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
