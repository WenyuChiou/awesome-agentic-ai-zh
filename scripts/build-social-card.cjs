/* The share card is the home map made simpler: the same routes and shared
 * circles, with a bottom row for how long each one takes. Roles stay on the map.
 * Usage: node scripts/build-social-card.cjs (writes resources/ui/social/*.png) */
const { readFileSync } = require("node:fs");
const { join } = require("node:path");
const { chromium } = require("playwright");

const NAVY = "#0b1138", GREY = "#4a5870", RING = "#626b79", PURPLE = "#4a1fa8";
// Every total includes the shared stages, the same as the estimate in the README.
const cards = {
  "zh-TW": {
    file: "social-preview.png", font: "Noto Sans CJK TC",
    title: "AI Agent 學習路徑", subtitle: "三條路線，找到你的路",
    base: ["共用基礎", "Stage 0–3"],
    shared: ["B、C 共用", ["key", "設邊界"], ["developer", "調 Harness"], ["workflow", "跑 Loop"]],
    hub: ["共用選修", ["interface", "操作網頁"], ["goal", "結業專題"]],
    routes: [
      { name: "路線 A", purpose: "直接用助手", time: ["路線 A 總時程", "約 2 週", "含基礎"], stops: [["prompt", "交代事情"], ["key", "連接權限"], ["reading", "做成 Skill"], ["workflow", "串成流程"]] },
      { name: "路線 B", purpose: "開發寫程式", time: ["路線 B 總時程", "8–10 週", "含基礎"], stops: [["knowledge-worker", "改檔案"], ["terminal", "改程式"], ["reading", "存規則"], ["integrate", "接工具"], ["check", "跑流程"]] },
      { name: "路線 C", purpose: "自己建流程", time: ["路線 C 總時程", "16–22 週", "含基礎"], stops: [["tools", "工具迴圈"], ["memory", "記憶與 RAG"], ["branches", "排流程"], ["launch", "上線"]] },
    ],
    pace: ["建議每週投入", "5–8 小時", ""],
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
  const text = (x, y, value, size, fill, weight = 700, anchor = "middle") => value &&
    out.push(`<text x="${x}" y="${y}" font-size="${size}" fill="${fill}" font-weight="${weight}" text-anchor="${anchor}">${value}</text>`);
  const picture = (name, x, y, size) =>
    out.push(`<image href="${icon(name)}" x="${x - size / 2}" y="${y - size / 2}" width="${size}" height="${size}"/>`);
  const lanes = [212, 322, 432], middle = lanes[1], half = 29;
  const base = { x: 114, y: middle, r: 80, line: RING }, hub = { x: 1162, y: middle, r: 84, line: PURPLE };
  const bc = { x: 838, y: (lanes[1] + lanes[2]) / 2, r: 88, line: RING };
  const chip = 234, first = 446, before = 698, last = 988;

  text(36, 88, card.title, 58, NAVY, 900, "start");
  out.push(`<path d="M38 130H78" stroke="${styles[0].line}" stroke-width="3.4"/><path d="M372 130H412" stroke="${styles[2].line}" stroke-width="3.4"/>`);
  text(225, 139, card.subtitle, 27, NAVY);
  text(960, 74, "awesome-agentic-ai-zh", 25, NAVY, 700, "start");
  out.push(`<path transform="translate(908 46) scale(2.4)" d="${MARK}" fill="${NAVY}"/>`);

  // Lanes A and C bend out of the first circle and into the last one.
  lanes.forEach((y, i) => {
    const down = Math.sign(y - middle), bend = 212;
    out.push(`<path d="M${base.x + base.r} ${middle}${down
      ? `Q${bend} ${middle} ${bend} ${middle + down * 18}V${y - down * 18}Q${bend} ${y} ${bend + 18} ${y}H${hub.x - 18}Q${hub.x} ${y} ${hub.x} ${y - down * 18}V${middle + down * hub.r}`
      : `H${hub.x - hub.r}`}" fill="none" stroke="${styles[i].line}" stroke-width="3.6"/>`);
  });
  card.routes.forEach(({ name, purpose, stops }, i) => {
    const y = lanes[i], { line, ink, paper } = styles[i], shared = i > 0;
    out.push(`<rect x="${chip}" y="${y - 35}" width="148" height="70" rx="14" fill="${paper}" stroke="${line}" stroke-width="2.4"/>`);
    text(chip + 74, y - 5, name, 24, ink);
    text(chip + 74, y + 22, purpose, 20, NAVY);
    stops.forEach(([image, label], index) => {
      const end = shared ? before : last, steps = stops.length - (shared ? 2 : 1);
      const x = index > steps ? last : first + (end - first) * index / steps;
      out.push(`<rect x="${x - half}" y="${y - half}" width="${2 * half}" height="${2 * half}" rx="14" fill="#fff" stroke="${line}" stroke-width="2.4"/>`);
      picture(image, x, y + 3, 40);
      // The number sits on the top edge, so the icon has the box to itself.
      out.push(`<rect x="${x - 20}" y="${y - half - 12}" width="40" height="23" rx="11.5" fill="${ink}"/>`);
      text(x, y - half + 5.5, `${"ABC"[i]}${index + 1}`, 16.5, "#fff");
      text(x, y + half + 24, label, 21, ink);
    });
  });
  for (const { x, y, r, line } of [base, bc, hub])
    out.push(`<circle cx="${x}" cy="${y}" r="${r}" fill="#f9f9fd" stroke="${line}" stroke-width="3.2"/>`);
  text(base.x, base.y - 2, card.base[0], 28, NAVY);
  text(base.x, base.y + 30, card.base[1], 22, GREY);
  text(bc.x, bc.y - 41, card.shared[0], 21, NAVY);
  card.shared.slice(1).forEach(([image, label], index) => {
    const y = bc.y - 17 + index * 30;
    picture(image, bc.x - 49, y, 27);
    text(bc.x - 32, y + 7, label, 18.5, NAVY, 700, "start");
  });
  text(hub.x, hub.y - 30, card.hub[0], 24, PURPLE);
  card.hub.slice(1).forEach(([image, label], index) => {
    const y = hub.y - 2 + index * 37;
    picture(image, hub.x - 48, y, 32);
    text(hub.x - 26, y + 7, label, 19.5, PURPLE, 700, "start");
  });

  const top = 514, height = 96, cell = 1208 / 4;
  out.push(`<rect x="36" y="${top}" width="1208" height="${height}" rx="18" fill="#fff" stroke="#d5dbe6" stroke-width="2"/>`);
  const purple = { line: PURPLE, ink: PURPLE };
  [...card.routes.map(({ time }, i) => [time, styles[i]]), [card.pace, purple]].forEach(([[label, value, extra], { line, ink }], i) => {
    const x = 36 + i * cell, y = top + height / 2;
    if (i) out.push(`<path d="M${x} ${top + 20}V${top + height - 20}" stroke="#d5dbe6" stroke-width="2"/>`);
    const drawing = i < 3
      ? `<circle r="26"/><path d="M0 -15V1L11 9"/>`
      : `<rect x="-25" y="-20" width="50" height="45" rx="7"/><path d="M-25 -6H25M-12 -28V-14M12 -28V-14M-12 6H-11M0 6H1M12 6H13M-12 16H-11M0 16H1"/>`;
    out.push(`<g transform="translate(${x + 52} ${y})" fill="none" stroke="${line}" stroke-width="4.4" stroke-linecap="round" stroke-linejoin="round">${drawing}</g>`);
    text(x + 94, y - 13, label, 20, ink, 700, "start");
    text(x + 94, y + 27, value, 35, ink, 900, "start");
    text(x + cell - 14, y - 13, extra, 17, GREY, 500, "end");
  });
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
        // Words and icons in a circle must stay inside it; the others must stay outside.
        for (const c of document.querySelectorAll("svg > circle")) {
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
