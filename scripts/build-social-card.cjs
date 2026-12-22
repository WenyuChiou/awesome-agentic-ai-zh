/* The share card is the home map made simpler: the same three routes and
 * shared circles, with how long each one takes. Roles and links stay on the map.
 * Usage: node scripts/build-social-card.cjs (writes resources/ui/social/*.png) */
const { readFileSync } = require("node:fs");
const { join } = require("node:path");
const { chromium } = require("playwright");

const NAVY = "#0b1138", GREY = "#4a5870", RING = "#626b79";
// Weeks assume 5-8 hours a week, the same as the estimate in the README.
const cards = {
  "zh-TW": {
    file: "social-preview.png", font: "Noto Sans CJK TC",
    title: "AI Agent 學習路徑", subtitle: "三條路線，找到你的路",
    base: ["共用基礎", "約 1 週"],
    shared: ["B、C 共用", ["key", "設邊界"], ["developer", "調 Harness"], ["workflow", "跑 Loop"]],
    routes: [
      { name: "路線 A", purpose: "直接用助手", weeks: "約 1 週", stops: [["prompt", "交代事情"], ["key", "連接權限"], ["reading", "做成 Skill"], ["workflow", "串成流程"]] },
      { name: "路線 B", purpose: "開發寫程式", weeks: "約 8–10 週", stops: [["knowledge-worker", "改檔案"], ["terminal", "改程式"], ["reading", "存規則"], ["integrate", "接工具"], ["check", "跑流程"]] },
      { name: "路線 C", purpose: "自己建流程", weeks: "約 16–22 週", stops: [["tools", "工具迴圈"], ["memory", "記憶與 RAG"], ["branches", "排流程"], ["launch", "上線"]] },
    ],
    note: "以每週 5–8 小時估算",
  },
};
const styles = [
  { line: "#0668ff", ink: "#005cbf", paper: "#f4f9fe" },
  { line: "#00965a", ink: "#007a49", paper: "#f2fbf6" },
  { line: "#ff8500", ink: "#b84d00", paper: "#fefbf7" },
];
const icon = name => "data:image/webp;base64," +
  readFileSync(join(__dirname, `../resources/ui/course/${name}.webp`)).toString("base64");

function draw(card) {
  const out = [];
  const text = (x, y, value, size, fill, weight = 700, anchor = "middle") =>
    out.push(`<text x="${x}" y="${y}" font-size="${size}" fill="${fill}" font-weight="${weight}" text-anchor="${anchor}">${value}</text>`);
  const lanes = [246, 382, 518], base = { x: 128, y: 382, r: 90 };
  const bc = { x: 742, y: 450, r: 98 }, first = 302, before = 588, last = 902, half = 32, panel = 990;

  text(38, 92, card.title, 62, NAVY, 900, "start");
  text(41, 142, card.subtitle, 28, GREY, 500, "start");
  lanes.forEach((y, i) => {
    const bend = 250, down = Math.sign(y - base.y);
    out.push(`<path d="M${base.x + base.r} ${base.y}${down ? `H${bend - 18}Q${bend} ${base.y} ${bend} ${base.y + down * 18}V${y - down * 18}Q${bend} ${y} ${bend + 18} ${y}` : ""}H${panel}" fill="none" stroke="${styles[i].line}" stroke-width="4"/>`);
  });
  card.routes.forEach(({ name, purpose, weeks, stops }, i) => {
    const y = lanes[i], { line, ink, paper } = styles[i], shared = i > 0;
    stops.forEach(([image, label], index) => {
      const end = shared ? before : last, steps = stops.length - (shared ? 2 : 1);
      const x = index > steps ? last : first + (end - first) * index / steps;
      out.push(`<rect x="${x - half}" y="${y - half}" width="${2 * half}" height="${2 * half}" rx="16" fill="#fff" stroke="${line}" stroke-width="2.6"/>`);
      out.push(`<image href="${icon(image)}" x="${x - 24}" y="${y - 24}" width="48" height="48"/>`);
      text(x, y + half + 26, label, 22, ink);
    });
    out.push(`<rect x="${panel}" y="${y - 52}" width="252" height="104" rx="18" fill="${paper}" stroke="${line}" stroke-width="2.6"/>`);
    text(panel + 126, y - 11, `${name}　${purpose}`, 23, NAVY);
    text(panel + 126, y + 32, weeks, 35, ink, 900);
  });
  for (const { x, y, r } of [base, bc])
    out.push(`<circle cx="${x}" cy="${y}" r="${r}" fill="#f7f9fc" stroke="${RING}" stroke-width="3.4"/>`);
  text(base.x, base.y - 4, card.base[0], 30, NAVY);
  text(base.x, base.y + 34, card.base[1], 27, GREY);
  const [title, ...rows] = card.shared;
  text(bc.x, bc.y - 48, title, 23, NAVY);
  rows.forEach(([image, label], index) => {
    const y = bc.y - 18 + index * 35;
    out.push(`<image href="${icon(image)}" x="${bc.x - 70}" y="${y - 16}" width="32" height="32"/>`);
    text(bc.x - 30, y + 7, label, 20, NAVY, 700, "start");
  });
  text(1242, 618, card.note, 20, GREY, 500, "end");
  text(38, 618, "github.com/WenyuChiou/awesome-agentic-ai-zh", 20, GREY, 500, "start");
  return `<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="640"><rect width="1280" height="640" fill="#fff"/>${out.join("")}</svg>`;
}

(async () => {
  const browser = await chromium.launch();
  try {
    for (const [lang, card] of Object.entries(cards)) {
      const page = await browser.newPage({ viewport: { width: 1280, height: 640 } });
      await page.setContent(`<html lang="${lang}"><style>body{margin:0;font-family:"${card.font}"}svg{display:block}</style>${draw(card)}</html>`);
      await page.evaluate(() => Promise.all([document.fonts.ready, ...[...document.images].map(e => e.decode())]));
      const clash = await page.evaluate(() => {
        const box = (e, trim) => { const b = e.getBBox(); return { x: b.x, y: b.y + b.height * trim, r: b.x + b.width, b: b.y + b.height * (1 - trim) }; };
        const hit = (p, q) => p.x < q.r && q.x < p.r && p.y < q.b && q.y < p.b;
        const words = [...document.querySelectorAll("text")].map(e => [e.textContent, box(e, .16)]);
        const pictures = [...document.querySelectorAll("image")].map(e => ["icon", box(e, 0)]);
        const found = words.flatMap(([a, p], i) => [...words.slice(i + 1), ...pictures].filter(([, q]) => hit(p, q)).map(([b]) => `${a} / ${b}`));
        // Words and icons in a circle must stay inside it; the others must stay outside.
        for (const c of document.querySelectorAll("circle")) {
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
