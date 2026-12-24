/* The share card is the home map at a glance: three routes, how long each takes, and who they are for.
 * Each route has its own colour, and purple marks what the routes share. The routes meet and lead to
 * five kinds of readers. The page stays white, so the colours carry the picture.
 * Every position follows the measured width of the words.
 * It stops when words overlap, leave their box or come too close to an icon or the edge.
 * The words are in social-card.json. The weeks include the shared stages, as in the README.
 * Needs Playwright and Noto Sans CJK Bold. The Latin font is in scripts/fonts.
 * Usage: node scripts/build-social-card.cjs (writes resources/ui/social/*.png, or into the folder in OUT) */
const { readFileSync } = require("node:fs");
const { join } = require("node:path");
const { chromium } = require("playwright");

const cards = require("./social-card.json");

const NAVY = "#0b1138", SLATE = "#5b6b86", EDGE = "#d5dcea";
const BLUE = { line: "#1a6df5", ink: "#1259d3", paper: "#f1f7ff", edge: "#a9c9fb" };
const GREEN = { line: "#0f9f64", ink: "#0a7d4e", paper: "#effaf5", edge: "#9fdcbf" };
const ORANGE = { line: "#fb8a17", ink: "#d95d04", paper: "#fff7ee", edge: "#fccb96" };
const PURPLE = { line: "#6733d6", ink: "#5521bd", paper: "#f7f3ff", edge: "#cbb8f5" };
const PINK = { line: "#ee2f63", ink: "#d01a4d", paper: "#fff2f6", edge: "#f9b3c7" };
const tracks = [{ name: "A", stops: 4, ...BLUE }, { name: "B", stops: 5, ...GREEN }, { name: "C", stops: 4, ...ORANGE }];
const crowd = [BLUE, GREEN, PINK, PURPLE, ORANGE];
// White signs for the round badges, the same three as on the home map: a phone, a command line and
// two tools. The centre is 0,0.
const signs = {
  A: () => `<rect x="-8" y="-13.5" width="16" height="27" rx="3.6" fill="none" stroke="#fff" stroke-width="3"/><path d="M-2 8.6H2" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/>`,
  B: () => `<path d="M-11 -8L-2 0L-11 8M2 9H12" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>`,
  C: c => `<g stroke-linecap="round" fill="none"><path d="M-11 -11L2 2" stroke="#fff" stroke-width="3.4"/><path d="M4 4L11 11" stroke="#fff" stroke-width="7.4"/><path d="M-10.5 10.5L5 -5" stroke="${c}" stroke-width="9"/><path d="M-10.5 10.5L6 -6" stroke="#fff" stroke-width="5"/><circle cx="8" cy="-8" r="6.6" fill="#fff"/><path d="M8.6 -8.6L15 -15" stroke="${c}" stroke-width="5" stroke-linecap="butt"/></g>`,
};
// What B and C share: where to stop the agent, the set-up around it and the loop it runs in.
const parts = [
  [ORANGE, '<g transform="rotate(-45)"><circle cx="-6" r="5.2"/><path d="M-.8 0H12V5M7 0V4"/></g>'],
  [GREEN, '<rect x="-7.5" y="-7.5" width="15" height="15" rx="3"/><path d="M-3.5 -12V-8M3.5 -12V-8M-3.5 8V12M3.5 8V12M-12 -3.5H-8M-12 3.5H-8M8 -3.5H12M8 3.5H12" stroke-width="2.4"/><path d="M-1 0H1" stroke-width="5"/>'],
  [BLUE, '<path d="M-9.8 -1.5A9.8 9.8 0 0 1 7.8 -5.9M8.5 -11.2V-5.4H2.7M9.8 1.5A9.8 9.8 0 0 1 -7.8 5.9M-8.5 11.2V5.4H-2.7"/>'],
];
// The two shared electives: working in a web page and the final project.
const electives = [
  [BLUE, '<rect x="-11" y="-9.5" width="22" height="19" rx="3.4"/><path d="M-11 -3.6H11"/><path d="M-1 1L6 3.6L2.8 4.8L1.6 8z" fill="#1a6df5" stroke-width="1.6"/>'],
  [PINK, '<circle r="10.6"/><circle r="4.2" fill="#ee2f63" stroke="none"/>'],
];
// One sign for each kind of reader, 24 wide and high.
const people = [
  `<path d="M9 2.6h6" stroke-width="2"/><path d="M10 3v5.8L4.9 17.6A2.3 2.3 0 0 0 6.9 21h10.2a2.3 2.3 0 0 0 2-3.4L14 8.8V3" fill="none" stroke-width="1.7"/><path d="M7.9 13.8h8.2l2.4 4.2a1.3 1.3 0 0 1-1.1 2H6.6a1.3 1.3 0 0 1-1.1-2z" stroke="none"/>`,
  `<rect x="3.6" y="3.6" width="16.8" height="12.4" rx="1.9" stroke="none"/><path d="M9.3 7.5L7 9.8l2.3 2.3M14.7 7.5L17 9.8l-2.3 2.3" fill="none" stroke="#fff" stroke-width="1.5"/><path d="M1.6 17.4h20.8v.8a2 2 0 0 1-2 2H3.6a2 2 0 0 1-2-2z" stroke="none"/>`,
  `<path d="M12 3.6L.9 9.1 12 14.6l11.1-5.5z" stroke="none"/><path d="M5.6 12.7v4.2c0 1.7 2.9 3.2 6.4 3.2s6.4-1.5 6.4-3.2v-4.2L12 15.9z" stroke="none"/><path d="M21.4 10v6" stroke-width="1.6"/>`,
  `<path d="M3.8 12.4h2.6a.8.8 0 0 1 .8.8V20H3v-6.8a.8.8 0 0 1 .8-.8zM10.7 8.2h2.6a.8.8 0 0 1 .8.8v11H9.9V9a.8.8 0 0 1 .8-.8zM17.6 3.6h2.6a.8.8 0 0 1 .8.8V20h-4.2V4.4a.8.8 0 0 1 .8-.8z" stroke="none"/>`,
  `<path d="M8.7 6.6a3.3 3.3 0 1 0 6.6 0a3.3 3.3 0 1 0-6.6 0M5.9 20.2v-3.4a6.1 5.6 0 0 1 12.2 0v3.4zM2.3 9.4a2.3 2.3 0 1 0 4.6 0a2.3 2.3 0 1 0-4.6 0M17.1 9.4a2.3 2.3 0 1 0 4.6 0a2.3 2.3 0 1 0-4.6 0M.6 18.4v-2.2a4 4 0 0 1 5.4-3.8 7.4 7.4 0 0 0-1.5 4.4v1.6zM23.4 18.4v-2.2a4 4 0 0 0-5.4-3.8 7.4 7.4 0 0 1 1.5 4.4v1.6z" stroke="none"/>`,
];
const MARK = "M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z";
const LEFT = 52, RIGHT = 1228, LANES = [246, 336, 426], REPO = "awesome-agentic-ai-zh";

async function draw(card, width) {
  const out = [], add = value => out.push(value), widest = async (values, ...style) => Math.max(...await Promise.all(values.map(v => width(v, ...style))));
  const text = (x, y, value, size, fill = NAVY, anchor = "start", weight = 700) =>
    add(`<text x="${x}" y="${y}" font-size="${size}" fill="${fill}" font-weight="${weight}" text-anchor="${anchor}">${value}</text>`);
  const line = (d, stroke, size = 3) => add(`<path d="${d}" fill="none" stroke="${stroke}" stroke-width="${size}" stroke-linecap="round" stroke-linejoin="round"/>`);
  const box = (x, y, w, h, fill, stroke, size = 2, round = 16) => add(`<rect data-box="1" x="${x}" y="${y}" width="${w}" height="${h}" rx="${round}" fill="${fill}" stroke="${stroke}" stroke-width="${size}"/>`);
  const ring = (x, y, r, fill, stroke, size = 3) => add(`<circle data-node="1" cx="${x}" cy="${y}" r="${r}" fill="${fill}" stroke="${stroke}" stroke-width="${size}"/>`);
  // A line that runs level, turns once towards another lane and runs level again.
  const bend = (x1, y1, turn, y2, x2, r = 16) => {
    const down = Math.sign(y2 - y1), c = Math.min(r, Math.abs(y2 - y1) / 2);
    return down ? `M${x1} ${y1}H${turn - c}Q${turn} ${y1} ${turn} ${y1 + down * c}V${y2 - down * c}Q${turn} ${y2} ${turn + c} ${y2}H${x2}` : `M${x1} ${y1}H${x2}`;
  };
  const middle = LANES[1];

  let x = LEFT - 3;
  for (const [value, size] of card.title) {
    text(x, 113, value, size, NAVY, "start", 800);
    x += await width(value, size, 800) + 20;
  }
  const subtitle = await width(card.subtitle, 27);
  line(`M${LEFT + 2} 154H${LEFT + 42}`, BLUE.line);
  text(LEFT + 58, 164, card.subtitle, 27);
  line(`M${LEFT + 74 + subtitle} 154H${LEFT + 114 + subtitle}`, ORANGE.line);
  text(RIGHT, 80, REPO, 21, NAVY, "end");
  add(`<path transform="translate(${RIGHT - 36 - await width(REPO, 21)} 60) scale(1.625)" d="${MARK}" fill="${NAVY}"/>`);

  // Columns, from both sides inwards: the shared stages and the route cards on the left, the readers
  // on the right, the stops between.
  const base = LEFT + 62, start = LEFT + 163, seats = 57 + await widest(card.readers.flatMap(name => name.split(" ")), card.roleSize) + 15, desk = RIGHT - seats;
  const wide = 67 + await widest(card.routes.map(([name]) => name), card.nameSize) + 15;
  // The shared parts are purple boxes across the routes. Around them and the stops, the gaps are equal.
  const { stop, room } = card, narrow = 40, share = 22 + Math.max(await width(card.shared, card.partSize + 3, 800), 34 + await widest(card.parts, card.partSize));
  const meet = desk - 50, last = meet - narrow - room - stop, first = start + wide + room + stop;
  const hub = last - stop - room - share, before = hub - room - stop;
  tracks.forEach(({ name, stops, line: colour, ink, paper, edge }, i) => {
    const y = LANES[i];
    line(bend(base + 62, middle, base + 82, y, start), colour);
    line(`M${start + wide} ${y}H${meet - narrow}`, colour);
    box(start, y - 34, wide, 68, paper, edge);
    add(`<circle cx="${start + 35}" cy="${y}" r="22" fill="${colour}"/><g transform="translate(${start + 35} ${y})">${signs[name](colour)}</g>`);
    text(start + 67, y - 6, `${card.track} ${name}`, 19, ink, "start", 800);
    text(start + 67, y + 21, card.routes[i][0], card.nameSize);
    // B and C share one part before their last stop, so their other stops end earlier.
    const spread = (count, to) => Array.from({ length: count }, (_, n) => first + (to - first) * n / (count - 1));
    (i ? [...spread(stops - 1, before), last] : spread(stops, last)).forEach((at, n) => {
      ring(at, y, stop, "#fff", colour);
      text(at, y + stop * .325, `${name}${n + 1}`, stop * .9, NAVY, "middle");
    });
  });
  // The first bit of line belongs to all three routes, so it has the colour of what they share.
  line(`M${base + 62} ${middle}H${base + 68}`, PURPLE.line);
  ring(base, middle, 62, PURPLE.paper, PURPLE.line);
  add(`<g transform="translate(${base} ${middle - 31})" stroke-width="3.4" stroke-linejoin="round" stroke-linecap="round" fill="none"><path d="M-19 9.5L0 19L19 9.5" stroke="${ORANGE.line}"/><path d="M-19 1.8L0 11.3L19 1.8" stroke="${GREEN.line}"/><path d="M0 -15.4L19 -6L0 3.4L-19 -6z" fill="${BLUE.line}" stroke="${BLUE.line}"/></g>`);
  text(base, middle + 16, card.base, card.baseSize, PURPLE.ink, "middle", 800);
  text(base, middle + 37, card.stages, 16, SLATE, "middle");
  box(hub, middle - 34, share, LANES[2] - middle + 68, PURPLE.paper, PURPLE.line, 3);
  text(hub + share / 2, middle - 6, card.shared, card.partSize + 3, PURPLE.ink, "middle", 800);
  line(`M${hub + 14} ${middle + 7}H${hub + share - 14}`, PURPLE.edge, 1.6);
  const rows = hub + (share - 34 - await widest(card.parts, card.partSize)) / 2;
  card.parts.forEach((value, n) => {
    const y = middle + 30 + n * 34, [{ line: colour }, sign] = parts[n];
    add(`<g data-icon="1" transform="translate(${rows + 12} ${y})" fill="none" stroke="${colour}" stroke-width="2.9" stroke-linecap="round" stroke-linejoin="round">${sign}</g>`);
    text(rows + 34, y + card.partSize * .36, value, card.partSize);
  });
  box(meet - narrow, LANES[0] - 34, narrow, LANES[2] - LANES[0] + 68, PURPLE.paper, PURPLE.line, 3);
  electives.forEach(([{ line: colour }, sign], n) =>
    add(`<g data-icon="1" transform="translate(${meet - narrow / 2} ${n ? LANES[2] + 9 : LANES[0] - 9})" fill="none" stroke="${colour}" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round">${sign}</g>`));
  // Chinese runs down the narrow box. English is turned on its side.
  if (/^\w/.test(card.extra)) add(`<text data-turned="1" transform="translate(${meet - narrow / 2 + 7} ${middle}) rotate(-90)" font-size="19" font-weight="800" fill="${PURPLE.ink}" text-anchor="middle">${card.extra}</text>`);
  else [...card.extra].forEach((sign, n) => text(meet - narrow / 2, middle + 8 + (n - (card.extra.length - 1) / 2) * 29, sign, 22, PURPLE.ink, "middle", 800));

  // From there, lines lead to every kind of reader: each of them can pick any route, or start here.
  // The lines leave the box one below another, and the outer ones turn first, so none covers another.
  text(desk + 1, 164, card.roles, 17, SLATE);
  crowd.forEach(({ line: colour, ink, paper, edge }, n) => {
    const y = middle + (n - 2) * 65;
    line(bend(meet + 3, middle + (n - 2) * 8, meet + (n % 4 ? 26 : 14), y, desk - 12, 10), colour);
    add(`<path d="M${desk - 14} ${y - 7.5}L${desk - 2} ${y}L${desk - 14} ${y + 7.5}z" fill="${colour}"/>`);
    box(desk, y - 26, seats, 52, paper, edge, 2, 13);
    add(`<g data-icon="1" transform="translate(${desk + 13} ${y - 16.5}) scale(1.375)" fill="${colour}" stroke="${colour}" stroke-linecap="round" stroke-linejoin="round">${people[n]}</g>`);
    card.readers[n].split(" ").forEach((value, k, all) =>
      text(desk + 57, y + card.roleSize * .362 + (k - (all.length - 1) / 2) * (card.roleSize + 2), value, card.roleSize, ink));
  });

  // How long it takes. The numbers are what people compare, so the words around them are smaller.
  const small = value => value.replace(/[^\d\s~–]+/g, '<tspan font-size="25">$&</tspan>');
  box(LEFT, 516, RIGHT - LEFT, 86, "#fff", EDGE);
  const cells = [...tracks.map(({ name, ...colours }, i) => ({ ...colours, label: `${card.track} ${name}`, note: card.included, value: card.routes[i][1] })), { ...PURPLE, label: card.pace, value: card.hours }];
  const sizes = await Promise.all(cells.map(async cell => 66 + Math.max(await width(small(cell.value), 38, 800), await width(cell.label, 18, 800) + (cell.note ? 10 + await width(cell.note, 16) : 0))));
  const gap = (RIGHT - LEFT - sizes.reduce((a, b) => a + b, 0)) / cells.length;
  x = LEFT + gap / 2;
  for (const [n, { line: colour, ink, label, note, value }] of cells.entries()) {
    const sign = note ? '<circle r="23"/><path d="M0 -13V1.5L9.5 7.5"/>' : '<rect x="-22" y="-18" width="44" height="40" rx="7"/><path d="M-22 -6H22M-10 -24V-14M10 -24V-14"/><path d="M-10.5 3.5H-10M-.2 3.5H.2M10 3.5H10.5M-10.5 13H-10M-.2 13H.2" stroke-width="5"/>';
    add(`<g transform="translate(${x + 25} 559)" fill="none" stroke="${colour}" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round">${sign}</g>`);
    text(x + 66, 546, label, 18, ink, "start", 800);
    if (note) text(x + 76 + await width(label, 18, 800), 546, note, 16, SLATE);
    text(x + 66, 583, small(value), 38, ink, "start", 800);
    x += sizes[n] + gap;
    if (n < 3) line(`M${x - gap / 2} 534V584`, EDGE, 2);
  }
  return `<rect width="1280" height="640" fill="#fff"/>${out.join("")}`;
}

// Runs in the page. Returns every place where words are too close to something.
const problems = () => {
  const area = (e, trim = 0) => { const b = e.getBBox(); return { x: b.x, y: b.y + b.height * trim, r: b.x + b.width, b: b.y + b.height * (1 - trim) }; };
  const hit = (p, q, room = 0, above = 0) => p.x < q.r + room && q.x < p.r + room && p.y < q.b + above && q.y < p.b + above;
  // Turned words and moved icons are measured where they end up on the page.
  const placed = (e, trim = 0) => { const b = e.getBoundingClientRect(); return { x: b.x + b.width * trim, y: b.y, r: b.right - b.width * trim, b: b.bottom }; };
  const words = [...document.querySelectorAll("#card text")].map(e => [e.textContent, e.dataset.turned ? placed(e, .16) : area(e, .16)]), found = [];
  for (const [i, [a, p]] of words.entries()) {
    for (const [b, q] of words.slice(i + 1)) if (hit(p, q, 8)) found.push(`${a} / ${b}`);
    if (p.x < 48 || p.r > 1232 || p.y < 40 || p.b > 600) found.push(`${a} / edge of the picture`);
    for (const e of document.querySelectorAll("[data-box]")) {
      const c = area(e);
      if (hit(p, c) && (p.x < c.x + 8 || p.r > c.r - 8 || p.y < c.y + 4 || p.b > c.b - 4)) found.push(`${a} / box`);
    }
    for (const e of document.querySelectorAll("[data-icon]")) if (hit(p, placed(e), 4, 4)) found.push(`${a} / icon`);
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
