/* The share card is the home map at a glance: three routes, how long each takes, and who they are for.
 * Most of it stays white, with colour only on the lines and the key words, so it is calm to look at
 * and still reads at the size of a phone post. Every position follows the measured width of the words.
 * It stops when words overlap, leave their box or come too close to the edge.
 * The words are in social-card.json. The weeks include the shared stages, as in the README.
 * Needs Playwright and Noto Sans CJK Bold. The Latin font is in scripts/fonts.
 * Usage: node scripts/build-social-card.cjs (writes resources/ui/social/*.png, or into the folder in OUT) */
const { readFileSync } = require("node:fs");
const { join } = require("node:path");
const { chromium } = require("playwright");

const cards = require("./social-card.json");

const NAVY = "#0b1138", SLATE = "#5b6b86", EDGE = "#d9e0eb", NODE = "#a3afc2", PALE = "#f8fafd", BAND = "#f3f6fb";
const tracks = [
  { name: "A", stops: 4, line: "#2b77e8", ink: "#1c63d2", paper: "#f4f9ff", edge: "#b4d0f9" },
  { name: "B", stops: 5, line: "#1fa56c", ink: "#128a5e", paper: "#f2fbf7", edge: "#a9e0c7" },
  { name: "C", stops: 4, line: "#f7892b", ink: "#e2640c", paper: "#fff9f3", edge: "#fdd3ab" },
];
// White signs for the round badges, the same three as on the home map: a phone, a command line and
// two tools. The centre is 0,0.
const signs = {
  A: () => `<rect x="-8" y="-13.5" width="16" height="27" rx="3.6" fill="none" stroke="#fff" stroke-width="3"/><path d="M-2 8.6H2" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/>`,
  B: () => `<path d="M-11 -8L-2 0L-11 8M2 9H12" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>`,
  C: c => `<g stroke-linecap="round" fill="none"><path d="M-11 -11L2 2" stroke="#fff" stroke-width="3.4"/><path d="M4 4L11 11" stroke="#fff" stroke-width="7.4"/><path d="M-10.5 10.5L5 -5" stroke="${c}" stroke-width="9"/><path d="M-10.5 10.5L6 -6" stroke="#fff" stroke-width="5"/><circle cx="8" cy="-8" r="6.6" fill="#fff"/><path d="M8.6 -8.6L15 -15" stroke="${c}" stroke-width="5" stroke-linecap="butt"/></g>`,
};
// Reader signs share one grey-blue, because each kind of reader can pick any of the three routes.
const people = [
  `<path d="M9 2.6h6" stroke-width="2"/><path d="M10 3v5.8L4.9 17.6A2.3 2.3 0 0 0 6.9 21h10.2a2.3 2.3 0 0 0 2-3.4L14 8.8V3" fill="none" stroke-width="1.7"/><path d="M7.9 13.8h8.2l2.4 4.2a1.3 1.3 0 0 1-1.1 2H6.6a1.3 1.3 0 0 1-1.1-2z" stroke="none"/>`,
  `<rect x="3.6" y="3.6" width="16.8" height="12.4" rx="1.9" stroke="none"/><path d="M9.3 7.5L7 9.8l2.3 2.3M14.7 7.5L17 9.8l-2.3 2.3" fill="none" stroke="#fff" stroke-width="1.5"/><path d="M1.6 17.4h20.8v.8a2 2 0 0 1-2 2H3.6a2 2 0 0 1-2-2z" stroke="none"/>`,
  `<path d="M12 3.6L.9 9.1 12 14.6l11.1-5.5z" stroke="none"/><path d="M5.6 12.7v4.2c0 1.7 2.9 3.2 6.4 3.2s6.4-1.5 6.4-3.2v-4.2L12 15.9z" stroke="none"/><path d="M21.4 10v6" stroke-width="1.6"/>`,
  `<path d="M3.8 12.4h2.6a.8.8 0 0 1 .8.8V20H3v-6.8a.8.8 0 0 1 .8-.8zM10.7 8.2h2.6a.8.8 0 0 1 .8.8v11H9.9V9a.8.8 0 0 1 .8-.8zM17.6 3.6h2.6a.8.8 0 0 1 .8.8V20h-4.2V4.4a.8.8 0 0 1 .8-.8z" stroke="none"/>`,
  `<path d="M8.7 6.6a3.3 3.3 0 1 0 6.6 0a3.3 3.3 0 1 0-6.6 0M5.9 20.2v-3.4a6.1 5.6 0 0 1 12.2 0v3.4zM2.3 9.4a2.3 2.3 0 1 0 4.6 0a2.3 2.3 0 1 0-4.6 0M17.1 9.4a2.3 2.3 0 1 0 4.6 0a2.3 2.3 0 1 0-4.6 0M.6 18.4v-2.2a4 4 0 0 1 5.4-3.8 7.4 7.4 0 0 0-1.5 4.4v1.6zM23.4 18.4v-2.2a4 4 0 0 0-5.4-3.8 7.4 7.4 0 0 1 1.5 4.4v1.6z" stroke="none"/>`,
];
const MARK = "M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z";
const LEFT = 56, RIGHT = 1224, LANES = [256, 352, 448], REPO = "awesome-agentic-ai-zh";

async function draw(card, width) {
  const out = [], add = value => out.push(value), widest = async (values, ...style) => Math.max(...await Promise.all(values.map(v => width(v, ...style))));
  const text = (x, y, value, size, fill = NAVY, anchor = "start", weight = 700) =>
    add(`<text x="${x}" y="${y}" font-size="${size}" fill="${fill}" font-weight="${weight}" text-anchor="${anchor}">${value}</text>`);
  const line = (d, stroke, size = 2.6) => add(`<path d="${d}" fill="none" stroke="${stroke}" stroke-width="${size}" stroke-linecap="round" stroke-linejoin="round"/>`);
  const box = (x, y, w, h, fill, stroke) => add(`<rect data-box="1" x="${x}" y="${y}" width="${w}" height="${h}" rx="18" fill="${fill}" stroke="${stroke}" stroke-width="2"/>`);
  const ring = (x, y, r, fill, stroke, size = 2.6) => add(`<circle data-node="1" cx="${x}" cy="${y}" r="${r}" fill="${fill}" stroke="${stroke}" stroke-width="${size}"/>`);

  let x = LEFT - 3;
  for (const [value, size] of card.title) {
    text(x, 113, value, size, NAVY, "start", 800);
    x += await width(value, size, 800) + 20;
  }
  text(LEFT, 165, card.subtitle, 28);
  x = LEFT + await width(card.subtitle, 28) + 24;
  line(`M${x} 143V167`, EDGE, 2);
  add(`<g transform="translate(${x + 35} 155)" fill="none" stroke="#45546f" stroke-width="2.6" stroke-linecap="round"><circle r="11.5"/><path d="M0 -6.4V1L4.8 4"/></g>`);
  text(x + 57, 165, card.hours, 28, "#45546f");
  text(RIGHT, 80, REPO, 21, NAVY, "end");
  add(`<path transform="translate(${RIGHT - 36 - await width(REPO, 21)} 60) scale(1.625)" d="${MARK}" fill="${NAVY}"/>`);

  // Columns, from both sides inwards: the route cards on the left, the weeks on the right, the stops between.
  // The numbers are what people compare, so the words around them are smaller.
  const small = value => value.replace(/[^\d\s~–]+/g, '<tspan font-size="29">$&</tspan>');
  const middle = LANES[1], start = 228, nameSize = card.nameSize;
  const wide = 132 + await widest(card.routes.map(([name]) => name), nameSize);
  const weeks = RIGHT - await widest(card.routes.map(([, value]) => small(value)), 42, 800), tip = weeks - 32;
  const first = start + wide + 42, last = tip - 54, share = Math.max(74, await widest(card.shared, 22) + 24);
  const before = last - 74 - share;
  tracks.forEach(({ name, stops, line: colour, ink, paper, edge }, i) => {
    const y = LANES[i], down = Math.sign(y - middle), from = LEFT + 112, [purpose, time] = card.routes[i];
    line(`M${from} ${middle}${down ? `H${from + 14}Q${from + 30} ${middle} ${from + 30} ${middle + down * 16}V${y - down * 16}Q${from + 30} ${y} ${from + 46} ${y}` : ""}H${start}`, colour);
    line(`M${start + wide} ${y}H${tip - 11}`, colour);
    add(`<path d="M${tip - 11} ${y - 7.5}L${tip} ${y}L${tip - 11} ${y + 7.5}z" fill="${colour}"/>`);
    box(start, y - 33, wide, 66, paper, edge);
    add(`<circle cx="${start + 41}" cy="${y}" r="23" fill="${colour}"/><g transform="translate(${start + 41} ${y})">${signs[name](colour)}</g>`);
    text(start + 77, y + 12, name, 33, ink, "start", 800);
    text(start + 111, y + nameSize * .355, purpose, nameSize);
    // B and C share one part before their last stop, so their other stops end earlier.
    const spread = (count, to) => Array.from({ length: count }, (_, n) => first + (to - first) * n / (count - 1));
    (i ? [...spread(stops - 1, before), last] : spread(stops, last)).forEach((at, n) => {
      ring(at, y, 21, "#fff", colour);
      text(at, y + 7, `${name}${n + 1}`, 19, NAVY, "middle");
    });
    text(weeks, y + (card.unit ? 9 : 14.5), small(time), 42, ink, "start", 800);
    if (card.unit) text(weeks + 1, y + 33, card.unit, 21, ink);
  });
  // The shared stages lead to all three routes, so the first bit of line has no route colour.
  line(`M${LEFT + 112} ${middle}H${LEFT + 127}`, NODE);
  ring(LEFT + 56, middle, 56, PALE, NODE, 2.2);
  const lift = card.base.length > 1 ? 11 : 0;
  add(`<g transform="translate(${LEFT + 56} ${middle - 17 - lift})" fill="none" stroke="${SLATE}" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"><path d="M0 -10L15 -2.6L0 4.8L-15 -2.6z" fill="${SLATE}"/><path d="M-15 4L0 11.4L15 4"/></g>`);
  card.base.forEach((value, n) => text(LEFT + 56, middle + 23 - lift + n * 23, value, 22 - lift / 11, NAVY, "middle"));
  box(before + 37, middle - 33, share, LANES[2] - middle + 66, PALE, NODE);
  card.shared.forEach((value, n) => text(before + 37 + share / 2, middle + 43 + n * 28, value, 22, NAVY, "middle"));

  // Who it is for: one quiet row, with the same gap between everything in it.
  const y = 561, size = card.roleSize, widths = await Promise.all(card.readers.map(reader => width(reader, size)));
  const label = await width(card.for, size), picture = 40;
  box(LEFT, y - 35, RIGHT - LEFT, 70, BAND, BAND);
  const gap = (RIGHT - LEFT - 72 - label - widths.reduce((a, b) => a + b + picture, 0)) / 5;
  text(LEFT + 36, y + size * .362, card.for, size, SLATE);
  x = LEFT + 36 + label + gap;
  card.readers.forEach((reader, n) => {
    add(`<g transform="translate(${x} ${y - 15}) scale(1.25)" fill="#4d6491" stroke="#4d6491" stroke-linecap="round" stroke-linejoin="round">${people[n]}</g>`);
    text(x + picture, y + size * .362, reader, size);
    x += picture + widths[n] + gap;
  });
  return `<rect width="1280" height="640" fill="#fff"/>${out.join("")}`;
}

// Runs in the page. Returns every place where words are too close to something.
const problems = () => {
  const area = (e, trim = 0) => { const b = e.getBBox(); return { x: b.x, y: b.y + b.height * trim, r: b.x + b.width, b: b.y + b.height * (1 - trim) }; };
  const hit = (p, q, room = 0) => p.x < q.r + room && q.x < p.r + room && p.y < q.b && q.y < p.b;
  const words = [...document.querySelectorAll("#card text")].map(e => [e.textContent, area(e, .16)]), found = [];
  for (const [i, [a, p]] of words.entries()) {
    for (const [b, q] of words.slice(i + 1)) if (hit(p, q, 8)) found.push(`${a} / ${b}`);
    if (p.x < 48 || p.r > 1232 || p.y < 40 || p.b > 600) found.push(`${a} / edge of the picture`);
    for (const e of document.querySelectorAll("[data-box]")) {
      const c = area(e);
      if (hit(p, c) && (p.x < c.x + 8 || p.r > c.r - 8 || p.y < c.y + 4 || p.b > c.b - 4)) found.push(`${a} / box`);
    }
    for (const c of document.querySelectorAll("[data-node]")) {
      const [x, y, r] = ["cx", "cy", "r"].map(k => +c.getAttribute(k));
      const inside = [[p.x, p.y], [p.r, p.y], [p.x, p.b], [p.r, p.b]].filter(([u, v]) => Math.hypot(u - x, v - y) < r - 3).length;
      if (hit(p, area(c)) && inside < 4) found.push(`${a} / circle`);
    }
  }
  const nodes = [...document.querySelectorAll("[data-node]")].map(e => area(e));
  nodes.forEach((p, i) => nodes.slice(i + 1).forEach(q => { if (hit(p, q, 14)) found.push("two stops too close"); }));
  return found;
};

(async () => {
  const face = weight => `@font-face{font-family:Latin;font-weight:${weight};src:url(data:font/woff2;base64,${readFileSync(join(__dirname, `fonts/plus-jakarta-sans-latin-${weight}-normal.woff2`)).toString("base64")})}`;
  // Chinese words are always Bold, so another computer with more weights draws the same picture.
  const chinese = name => `@font-face{font-family:Chinese;font-weight:700 800;src:local("${name} Bold")}`;
  const browser = await chromium.launch();
  try {
    for (const [lang, card] of Object.entries(cards)) {
      const page = await browser.newPage({ viewport: { width: 1280, height: 640 }, deviceScaleFactor: 2 });
      await page.setContent(`<html lang="${lang}"><style>${face(700)}${face(800)}${chinese(card.font)}body{margin:0;font-family:Latin,Chinese}svg{display:block}</style><svg xmlns="http://www.w3.org/2000/svg" width="1280" height="640"><g id="card"></g><text id="ruler" visibility="hidden"></text></svg></html>`);
      await page.evaluate(() => Promise.all(["700 20px Latin", "800 20px Latin", "700 20px Chinese"].map(font => document.fonts.load(font, "A學"))));
      const width = (value, size, weight = 700) => page.evaluate(([v, s, w]) => {
        const ruler = document.querySelector("#ruler");
        ruler.setAttribute("font-size", s);
        ruler.setAttribute("font-weight", w);
        ruler.innerHTML = v;
        return ruler.getComputedTextLength();
      }, [value, size, weight]);
      await page.evaluate(svg => { document.querySelector("#card").innerHTML = svg; }, await draw(card, width));
      const found = await page.evaluate(problems);
      if (found.length) throw new Error(`${lang}: ${found.join(", ")}`);
      await page.screenshot({ path: join(process.env.OUT || join(__dirname, "../resources/ui/social"), card.file) });
      console.log(lang, card.file);
    }
  } finally {
    await browser.close();
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
