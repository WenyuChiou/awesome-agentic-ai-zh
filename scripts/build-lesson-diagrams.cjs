/* Draws the lesson pictures in the style of the learning map on the home page: white ground, coloured
 * lines, rounded stations, cartoon icons. One layout per picture, the same in all three languages.
 * The words live in lesson-diagrams.json and the icons in lesson-art.cjs and resources/ui/course.
 * It stops when text leaves its box, overlaps, gets too small, or leaves a character alone on a line.
 * Needs Playwright, Noto Sans CJK and Pillow (which reduces each picture to 256 colours).
 * Usage: node build-lesson-diagrams.cjs [name ...]   (writes resources/diagrams/NAME[.en|.zh-Hans].png) */
const { execFileSync } = require("node:child_process");
const { readFileSync } = require("node:fs");
const { join } = require("node:path");
const { chromium } = require("playwright");
const { art, filter } = require("./lesson-art.cjs");

const ROOT = join(__dirname, "..");
const pictures = JSON.parse(readFileSync(join(__dirname, "lesson-diagrams.json"), "utf8"));
const OUT = process.env.OUT || join(ROOT, "resources/diagrams");
const SUFFIX = { "zh-TW": "", en: ".en", "zh-Hans": ".zh-Hans" };
const FONT = { "zh-TW": "Noto Sans CJK TC", en: "Noto Sans CJK TC", "zh-Hans": "Noto Sans CJK SC" };
// 1045 x 588 CSS pixels at 1.6 gives the 1672 x 941 size every lesson picture uses.
const W = 1045, H = 588, SCALE = 1.6;
// Same colours as the learning map on the home page.
const T = {
  indigo: { line: "#6286a5", ink: "#315774", paper: "#eef4f8" },
  sage: { line: "#5c907f", ink: "#2a6255", paper: "#eaf3ea" },
  honey: { line: "#c58e50", ink: "#8b5524", paper: "#fff2dd" },
  plum: { line: "#8e82ad", ink: "#564978", paper: "#f3eff9" },
  rose: { line: "#c77d70", ink: "#963f36", paper: "#fbede7" },
  blue: { line: "#0668ff", ink: "#07559e", paper: "#f3f8ff" }, green: { line: "#00965a", ink: "#00693f", paper: "#f0faf5" },
  orange: { line: "#ff8500", ink: "#984605", paper: "#fff8ef" }, purple: { line: "#5820bd", ink: "#4216a8", paper: "#f8f6ff" },
  red: { line: "#e5264b", ink: "#a8132f", paper: "#fff5f6" }, grey: { line: "#626b79", ink: "#33435c", paper: "#f7f9fc" },
};
const NAVY = "#0b1138", TEXT = "#33435c";
const course = {};
const picture = name => (course[name] ||= `data:image/webp;base64,${readFileSync(join(ROOT, `resources/ui/course/${name}.webp`)).toString("base64")}`);
const icon = (name, x, y, size) => art[name]
  ? `<svg data-icon="${name}" x="${x - size / 2}" y="${y - size / 2}" width="${size}" height="${size}" viewBox="-4 -4 200 200" overflow="visible"><g filter="url(#grain)">${art[name]}</g></svg>`
  : `<image data-icon="${name}" href="${picture(name)}" x="${x - size / 2}" y="${y - size / 2}" width="${size}" height="${size}"/>`;

class Board {
  constructor(t) {
    this.back = []; this.lines = []; this.front = []; this.words = [];
    this.text(40, 14, W - 80, t.title, { size: t.titleSize || 42, weight: 700, color: NAVY, align: "left", cls: "title" });
    this.words.push(`<div class="sub"><i></i><span>${t.sub}</span><i></i></div>`);
  }
  text(x, y, w, body, { size = 21, weight = 400, color = TEXT, align = "center", lh = 1.34, cls = "" } = {}) {
    const left = align === "center" ? x - w / 2 : align === "right" ? x - w : x;
    this.words.push(`<div class="${cls}" style="left:${left}px;top:${y}px;width:${w}px;text-align:${align};font-size:${size}px;line-height:${lh};font-weight:${weight};color:${color}">${body}</div>`);
  }
  lane(x, y, w, h, tone, r = 20) { this.back.push(`<rect data-box x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${T[tone].paper}" stroke="${T[tone].line}" stroke-opacity=".28" stroke-width="1.6"/>`); }
  line(d, tone, { dash = false, head = true, width = 3.6 } = {}) { this.lines.push(`<path data-line d="${d}" fill="none" stroke="${T[tone].line}" stroke-width="${width}" stroke-linejoin="round" ${dash ? 'stroke-dasharray="2 9" stroke-linecap="round"' : ""} ${head ? `marker-end="url(#tip-${tone})"` : ""}/>`); }
  station(x, y, name, tone, { n = "", size = 96, art: scale = .8, dash = false } = {}) {
    const s = size / 2;
    this.front.push(`<rect data-box x="${x - s}" y="${y - s}" width="${size}" height="${size}" rx="${size * .23}" fill="#fff" stroke="${T[tone].line}" stroke-width="3" ${dash ? 'stroke-dasharray="8 7"' : ""}/>${icon(name, x, y + (n ? 4 : 0), size * scale)}`);
    if (n) this.pill(x, y - s, n, tone);
  }
  pill(x, y, label, tone, { w = 46, h = 27, size = 19 } = {}) {
    this.front.push(`<rect x="${x - w / 2}" y="${y - h / 2}" width="${w}" height="${h}" rx="${h / 2}" fill="${T[tone].ink}"/>`);
    this.words.push(`<div class="pill" style="left:${x - w / 2}px;top:${y - h / 2}px;width:${w}px;text-align:center;font-size:${size}px;line-height:${h - 1}px;font-weight:700;color:#fff">${label}</div>`);
  }
  label(x, y, w, name, note, tone, { size = 25, small = 20.5, en = "" } = {}) {
    this.words.push(`<div style="left:${x - w / 2}px;top:${y}px;width:${w}px;text-align:center"><b style="display:block;font-size:${size}px;line-height:1.32;color:${T[tone].ink}">${name}</b>${en ? `<span style="display:block;font-size:18px;line-height:1.3;color:${T.grey.line}">${en}</span>` : ""}${note ? `<span style="display:block;margin-top:3px;font-size:${small}px;line-height:1.36">${note}</span>` : ""}</div>`);
  }
  // Icon on the left, words on the right, all inside one outlined card.
  card(x, y, w, h, name, tone, head, note, { art: size = 64, big = 24, small = 20, en = "", fill = true, gap = 0, r = 18 } = {}) {
    if (fill !== null) this.back.push(`<rect data-box x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${fill ? "#fff" : T[tone].paper}" stroke="${T[tone].line}" stroke-width="2.6"/>`);
    const left = size + 26 + gap;
    this.front.push(icon(name, x + 13 + size / 2 + gap / 2, y + h / 2, size));
    this.words.push(`<div style="left:${x + left}px;top:${y + 4}px;width:${w - left - 7}px;height:${h - 8}px;display:flex;flex-direction:column;justify-content:center"><b style="font-size:${big}px;line-height:1.3;color:${T[tone].ink}">${head}</b>${en ? `<span style="font-size:18px;line-height:1.3;color:${T.grey.line}">${en}</span>` : ""}${note ? `<span style="font-size:${small}px;line-height:1.32;margin-top:2px">${note}</span>` : ""}</div>`);
  }
  icon(name, x, y, size) { this.front.push(icon(name, x, y, size)); }
  // Heading and note, centred on the height of the thing beside them.
  beside(x, y, w, head, note, tone, { size = 25, small = 20.5, en = "", h = 100 } = {}) {
    this.words.push(`<div style="left:${x}px;top:${y - h / 2}px;width:${w}px;height:${h}px;display:flex;flex-direction:column;justify-content:center"><b style="font-size:${size}px;line-height:1.3;color:${tone === "navy" ? NAVY : T[tone].ink}">${head}</b>${en ? `<span style="font-size:18px;line-height:1.3;color:${T.grey.line}">${en}</span>` : ""}${note ? `<span style="font-size:${small}px;line-height:1.34;margin-top:2px">${note}</span>` : ""}</div>`);
  }
  plain(x, y, w, h, tone, { r = 18, dash = false, fill = "#fff", width = 2.6 } = {}) { this.back.push(`<rect data-box x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${fill}" stroke="${T[tone].line}" stroke-width="${width}" ${dash ? 'stroke-dasharray="10 7"' : ""}/>`); }
  svg() {
    const tips = Object.entries(T).map(([id, { line }]) => `<marker id="tip-${id}" viewBox="0 0 12 12" refX="3" refY="6" markerWidth="16" markerHeight="16" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L12 6L0 12z" fill="${line}"/></marker>`).join("");
    return `<svg width="${W}" height="${H}" viewBox="0 0 ${W} ${H}" style="position:absolute;left:0;top:0"><defs>${tips}${filter}</defs>${this.back.join("")}${this.lines.join("")}${this.front.join("")}</svg>${this.words.join("")}`;
  }
}

// Two lanes, one for each side of the work. Stations keep the same height in every such picture.
const LANE = { top: 124, low: 358, h: 222 }, UP = 193, LOW = 427, BOXED = 90;
const lanes = (b, [who, art, tone], [who2, art2, tone2]) => {
  b.lane(26, LANE.top, 993, LANE.h, tone); b.lane(26, LANE.low, 993, LANE.h, tone2);
  b.icon(art, 88, UP + 2, 96); b.label(88, UP + 56, 122, who, "", tone, { size: /^[\w ]{8,}$/.test(who) ? 23 : 25 });
  b.icon(art2, 88, LOW + 2, 96); b.label(88, LOW + 56, 122, who2, "", tone2, { size: /^[\w ]{8,}$/.test(who2) ? 23 : 25 });
};

// A warm background and muted accents for the four pictures in the expense tool workshop.
const paper = b => b.back.push('<rect width="100%" height="100%" fill="#fffcf5"/>');

const layouts = {
  "dinner-roadmap": (b, t) => {
    // One dinner planner all the way. Each stop hands the assistant a little more; the check under it grows too.
    paper(b);
    const icons = ["edit", "rules", "integrate", "branches", "workflow", "package"];
    const tones = ["indigo", "sage", "honey", "plum", "rose", "indigo"];
    t.steps.forEach(([n, label, note], i) => {
      const x = 96 + 170.6 * i, tone = tones[i];
      if (i) b.line(`M${x - 113} 232h44`, tone, { width: 3 });
      b.station(x, 232, icons[i], tone, { size: 104 });
      b.pill(x, 180, n, tone, { w: /B/.test(n) ? 46 : 60 });
      b.label(x, 298, 166, label, note, tone, { size: 23.5, small: 19.5 });
    });
    b.lane(34, 428, 977, 128, "sage");
    b.icon("check", 92, 492, 70);
    b.text(142, 446, 800, t.checkTitle, { align: "left", size: 25, weight: 700, color: T.sage.ink });
    b.text(142, 488, 850, t.checks, { align: "left", size: 21.5 });
  },

  "dinner-tools": (b, t) => {
    // Two kinds of tools on top, four ways to connect them below, easiest first.
    paper(b);
    t.kinds.forEach(([name, what, examples], i) => {
      const x = 36 + 495 * i, tone = ["indigo", "rose"][i];
      b.lane(x, 134, 478, 176, tone, 24);
      b.icon(["sheet", "tools"][i], x + 74, 222, 104);
      b.text(x + 146, 156, 320, name, { size: 29, align: "left", weight: 700, color: T[tone].ink });
      b.text(x + 146, 204, 320, what, { size: 22.5, align: "left", weight: 700 });
      b.text(x + 146, 242, 322, examples, { size: 20.5, align: "left" });
    });
    b.text(40, 330, 960, t.waysTitle, { size: 25, align: "left", weight: 700, color: T.sage.ink });
    t.ways.forEach(([name, note], i) => {
      const x = 36 + 249 * i, tone = ["sage", "sage", "honey", "plum"][i];
      if (i) b.line(`M${x - 23} 474h9`, "sage", { width: 3 });
      b.plain(x, 378, 226, 186, tone);
      b.icon(["package", "integrate", "bolt", "gear"][i], x + 113, 424, 66);
      b.label(x + 113, 462, 210, name, note, tone, { size: 24, small: 20 });
    });
  },

  // The assistant's three steps on top, your two decisions below.
  "dinner-flow": (b, t) => {
    const x = [250, 480, 730], s = BOXED / 2;
    lanes(b, [t.helper, "robot", "blue"], [t.you, "you", "orange"]);
    [0, 1].forEach(i => b.line(`M${x[i] + s} ${UP}H${x[i + 1] - s - 11}`, "blue"));
    ["sheet", "calendar", "envelope"].forEach((a, i) => { b.station(x[i], UP, a, "blue", { n: i + 1 }); b.label(x[i], UP + 53, 210, ...t.steps[i], "blue"); });
    b.line(`M${x[1] + s + 47} ${UP + 3}V${LOW - s - 14}`, "orange", { dash: true });
    b.station(x[1] + s + 47, LOW, "scales", "orange", { dash: true }); b.label(x[1] + s + 47, LOW + 53, 220, ...t.stops, "orange");
    b.icon("stop", x[0] + 45, LOW, 82); b.label(x[0] + 45, LOW + 53, 240, ...t.none, "orange");
    b.line(`M${x[1] + s + 22} ${UP + 3}V352H${x[0] + 45}V${LOW - 53}`, "orange", { dash: true });
    b.line(`M${x[2] + s} ${UP}H${898 - 18}Q898 ${UP} 898 ${UP + 18}V${LOW - s - 24}`, "orange");
    b.station(898, LOW, "check", "orange", { n: 4 }); b.label(898, LOW + 53, 200, ...t.steps[3], "orange");
  },

  "dinner-harness": (b, t) => {
    paper(b);
    b.lane(36, 134, 973, 358, "sage", 28);
    b.station(176, 270, "robot", "indigo", { size: 150, art: .84 });
    b.label(176, 356, 236, t.model, t.modelNote, "indigo", { size: 28, small: 21 });
    t.parts.forEach(([name, from, note], i) => {
      const x = 330 + (i % 2) * 336, y = 158 + Math.floor(i / 2) * 160, tone = ["sage", "honey", "plum", "rose"][i];
      b.plain(x, y, 320, 146, tone);
      b.icon(["rules", "integrate", "branches", "key"][i], x + 52, y + 73, 74);
      b.text(x + 100, y + 20, 212, name, { size: 24.5, align: "left", weight: 700, color: T[tone].ink });
      b.text(x + 100, y + 56, 212, from, { size: 19, align: "left", weight: 700 });
      b.text(x + 100, y + 84, 214, note, { size: 20.5, align: "left" });
    });
    b.text(W / 2, 516, 980, t.next, { size: 23.5, weight: 700, color: T.rose.ink });
  },

  "dinner-loop": (b, t) => layouts["guarded-loop"](b, t),

  "dinner-cases": (b, t) => {
    paper(b);
    t.cases.forEach(([name, note], i) => {
      const x = 36 + (i % 3) * 331, y = 138 + Math.floor(i / 3) * 186, tone = ["indigo", "sage", "honey", "plum", "rose", "indigo"][i];
      b.plain(x, y, 311, 168, tone);
      b.pill(x + 30, y, i + 1, tone, { w: 34 });
      b.icon(["calendar", "scales", "forbidden", "envelope", "compare", "ask"][i], x + 58, y + 86, 82);
      b.beside(x + 110, y + 86, 196, name, note, tone, { size: 24, small: 20, h: 130 });
    });
    b.text(W / 2, 528, 980, t.result, { size: 24, weight: 700, color: T.sage.ink });
  },

  "ledger-roadmap": (b, t) => {
    // The same example grows from a single control to a tool a colleague can use.
    paper(b);
    const icons = ["edit", "rules", "cloud-down", "sheet", "package"];
    const tones = ["indigo", "sage", "honey", "plum", "rose"];
    t.steps.forEach(([label, note], i) => {
      const x = 122 + 200 * i, tone = tones[i];
      if (i) b.line(`M${x-132} 245h54`, tone, { width: 3 });
      b.station(x, 245, icons[i], tone, { size: 118, n: "B" + (i + 1) });
      b.label(x, 324, 180, label, note, tone, { size: 26, small: 21 });
    });
    b.lane(45, 456, 955, 98, "sage");
    b.icon("monitor", 109, 505, 72);
    b.text(167, 484, 800, t.result, { align: "left", size: 27, weight: 700, color: T.sage.ink });
  },

  "ledger-tools": (b, t) => {
    paper(b);
    const tones = ["indigo", "sage", "honey"];
    t.tools.forEach(([name, question, example], i) => {
      const x = 191 + 331 * i, tone = tones[i];
      b.lane(x - 149, 147, 298, 330, tone, 24);
      b.icon(["rules", "check", "integrate"][i], x, 226, 114);
      b.text(x, 294, 270, name, { size: 29, weight: 700, color: T[tone].ink });
      b.text(x, 352, 270, question, { size: 22, weight: 700 });
      b.text(x, 399, 270, example, { size: 21 });
    });
    b.text(W / 2, 509, 965, t.result, { size: 25, color: T.sage.ink, weight: 700 });
  },

  "ledger-team": (b, t) => {
    paper(b);
    // Two independent sources of evidence, joined only at the human comparison.
    const top = 160, dy = 198;
    [0, 1].forEach(i => {
      const y = top + i * dy, tone = i ? "sage" : "indigo";
      b.card(36, y, 334, 148, i ? "magnifier" : "developer", tone, ...t.jobs[i],
        { art: 87, big: 24, small: 20, fill: false });
      b.line(`M380 ${y+74}h42`, tone);
      b.lane(446, y, 227, 148, tone);
      b.label(560, y + 34, 205, ...t.results[i], tone, { size: 25, small: 22 });
      b.line(`M684 ${y+74}H724V${i?368:298}H770`, tone);
    });
    b.plain(793, 208, 215, 250, "honey", { fill: T.honey.paper });
    b.icon("you", 901, 273, 95);
    b.label(901, 327, 193, ...t.you, "honey", { size: 25, small: 21 });
    b.text(W / 2, 531, 995, t.result, { size: 23, weight: 700, color: T.rose.ink });
  },

  "ledger-checks": (b, t) => {
    paper(b);
    t.checks.forEach(([name, question, example], i) => {
      const x = 40 + (i % 2) * 495, y = 142 + Math.floor(i / 2) * 213;
      const tone = ["indigo", "sage", "honey", "plum"][i];
      b.lane(x, y, 470, 188, tone);
      b.icon(["magnifier", "scales", "you", "compare"][i], x + 70, y + 94, 101);
      b.text(x + 141, y + 23, 311, name, { size: 25, align: "left", weight: 700, color: T[tone].ink });
      b.text(x + 141, y + 72, 311, question, { size: 22, align: "left", weight: 700 });
      b.text(x + 141, y + 115, 311, example, { size: 20, align: "left" });
    });
  },

  // What the assistant does on top, what you decide below.
  "dinner-workflow": (b, t) => {
    const x = [230, 410, 612, 762, 936], s = BOXED / 2, stop = 511;
    lanes(b, [t.helper, "robot", "blue"], [t.you, "you", "orange"]);
    b.line(`M${x[0] + s} ${UP}H${x[1] - s - 11}`, "blue"); b.line(`M${x[1] + s} ${UP}H${x[2] - s - 11}`, "blue");
    b.line(`M${stop} ${UP + 3}V${LOW - 58}`, "orange", { dash: true });
    b.line(`M${x[2] + s} ${UP}H${x[3] - 18}Q${x[3]} ${UP} ${x[3]} ${UP + 18}V${LOW - s - 24}`, "orange");
    const mid = (x[3] + x[4]) / 2;
    b.line(`M${x[3] + s} ${LOW}H${x[4] - 52}`, "orange", { dash: true });
    b.line(`M${x[3] + s} ${LOW - 22}H${mid - 16}Q${mid} ${LOW - 22} ${mid} ${LOW - 38}V${UP + 18}Q${mid} ${UP} ${mid + 18} ${UP}H${x[4] - s - 11}`, "blue");
    ["ask", "calendar", "envelope"].forEach((a, i) => { b.station(x[i], UP, a, "blue", { n: i + 1 }); b.label(x[i], UP + 53, 186, t.steps[i][0], t.steps[i][1], "blue"); });
    b.station(x[3], LOW, "check", "orange", { n: 4 }); b.label(x[3], LOW + 53, 190, t.steps[3][0], t.steps[3][1], "orange");
    b.station(x[4], UP, "bell", "blue", { n: 5 }); b.label(x[4], UP + 53, 166, t.steps[4][0], t.steps[4][1], "blue");
    b.icon("stop", stop, LOW, 78); b.text(stop, LOW + 52, 240, t.stops[2], { size: 22, weight: 700, color: T.orange.ink });
    b.icon("stop", x[4], LOW, 78); b.text(x[4], LOW + 52, 156, t.stops[4], { size: 22, weight: 700, color: T.orange.ink });
  },
  // The model asks on top; your program works below.
  "tool-use-loop": (b, t) => {
    const x = [232, 446, 596, 766, 936], s = BOXED / 2, stop = 386;
    lanes(b, [t.model, "robot", "blue"], [t.code, "terminal", "green"]);
    b.line(`M${x[0] + s} ${UP}H${x[1] - s - 11}`, "blue");
    b.line(`M${x[1] + s} ${UP}H${x[2] - 18}Q${x[2]} ${UP} ${x[2]} ${UP + 18}V${LOW - s - 24}`, "blue");
    b.line(`M${x[2] - s} ${LOW}H${stop + 54}`, "orange", { dash: true });
    b.line(`M${x[2] + s} ${LOW}H${x[3] - s - 11}`, "green"); b.line(`M${x[3] + s} ${LOW}H${x[4] - s - 11}`, "green");
    b.line(`M${x[4]} ${LOW - s - 17}V${UP + 135}`, "green");
    b.station(x[0], UP, "ask", "blue", { n: 1 }); b.label(x[0], UP + 53, 200, t.steps[0][0], t.steps[0][1], "blue");
    b.station(x[1], UP, "prompt", "blue", { n: 2 }); b.label(x[1], UP + 53, 200, t.steps[1][0], t.steps[1][1], "blue");
    ["shield", "weather", "launch"].forEach((a, i) => { b.station(x[i + 2], LOW, a, "green", { n: i + 3 }); b.label(x[i + 2], LOW + 53, 168, t.steps[i + 2][0], t.steps[i + 2][1], "green"); });
    b.station(x[4], UP, "answer", "blue", { n: 6 }); b.label(x[4], UP + 53, 166, t.steps[5][0], t.steps[5][1], "blue");
    b.icon("stop", stop, LOW, 78); b.text(stop, LOW + 52, 190, t.stop, { size: 22, weight: 700, color: T.orange.ink });
  },
  // One assistant, four moments, two parts for each moment.
  "coding-agent-parts": (b, t) => {
    const cx = 118, cy = 354, r = 94, y = [178, 295, 412, 529], tones = ["blue", "green", "orange", "purple"];
    const arts = [["rules", "reading"], ["integrate", "bell"], ["robot-orange", "knowledge-worker"], ["package", "developer"]];
    const start = cx + r, turn = start + 22, pill = turn + 18, left = pill + t.labelWidth + 36, card = (W - 26 - left - 14) / 2;
    t.rows.forEach(([when, ...parts], i) => {
      const tone = tones[i], up = y[i] < cy ? -1 : 1;
      b.line(`M${start} ${cy}H${turn - 14}Q${turn} ${cy} ${turn} ${cy + 14 * up}V${y[i] - 14 * up}Q${turn} ${y[i]} ${turn + 14} ${y[i]}H${pill - 1}`, tone, { head: false });
      b.line(`M${pill + t.labelWidth} ${y[i]}H${left - 11}`, tone);
      b.pill(pill + t.labelWidth / 2, y[i], when, tone, { w: t.labelWidth, h: 40, size: 23 });
      parts.forEach(([name, note], j) => {
        const x = left + j * (card + 14);
        b.back.push(`<rect data-box x="${x}" y="${y[i] - 48}" width="${card}" height="96" rx="18" fill="${T[tone].paper}" stroke="${T[tone].line}" stroke-width="2.6"/>`);
        b.icon(arts[i][j], x + 49, y[i], 74);
        b.words.push(`<div style="left:${x + 95}px;top:${y[i] - 44}px;width:${card - 99}px;height:88px;display:flex;flex-direction:column;justify-content:center"><b style="font-size:25px;line-height:1.3;color:${T[tone].ink}">${name}</b><span style="font-size:20.5px;line-height:1.3;margin-top:3px">${note}</span></div>`);
      });
    });
    b.front.unshift(`<circle cx="${cx}" cy="${cy}" r="${r}" fill="${T.grey.paper}" stroke="${T.grey.line}" stroke-width="3.2"/>`);
    b.icon("robot", cx, cy - 22, 104); b.text(cx, cy + 34, 150, t.hub, { size: 23.5, weight: 700, color: NAVY });
  },
  // The dashed frame is the boundary; you stand outside it.
  "guarded-loop": (b, t) => {
    const y = 322, s = 52, low = 512;
    b.back.push(`<rect x="26" y="138" width="664" height="434" rx="24" fill="${T.grey.paper}" stroke="${T.grey.line}" stroke-width="3" stroke-dasharray="11 8"/>`);
    b.pill(74, 138, 1, "grey"); b.icon("key", 76, 186, 54);
    b.text(116, 168, 540, `<b style="color:${NAVY};font-size:26px;margin-right:14px">${t.boundary}</b>${t.boundaryNote}`, { size: 22, align: "left" });
    b.line(`M${540} ${y - s - 17}V${244}Q540 226 522 226H188Q170 226 170 244V${y - s - 11}`, "orange");
    b.text(355, 236, 300, t.fail, { size: 22, weight: 700, color: T.orange.ink });
    b.line(`M${170 + s} ${y}H${540 - s - 11}`, "blue"); b.line(`M${540 + s} ${y}H${786 - 57}`, "green");
    b.station(170, y, "robot", "blue", { size: 104, art: .84 }); b.label(170, y + 60, 250, t.edit, t.editNote, "blue");
    b.station(540, y, "check", "green", { n: 2, size: 104 }); b.label(540, y + 60, 250, t.check, t.checkNote, "green");
    b.back.push(`<rect data-box x="196" y="${low - 40}" width="320" height="80" rx="18" fill="#fff" stroke="${T.orange.line}" stroke-width="2.6"/>`);
    b.pill(356, low - 40, 3, "orange"); b.icon("timer", 244, low + 2, 62);
    b.words.push(`<div style="left:292px;top:${low - 28}px;width:216px"><b style="display:block;font-size:24px;line-height:1.3;color:${T.orange.ink}">${t.limit}</b><span style="font-size:20.5px;line-height:1.3">${t.limitNote}</span></div>`);
    b.line(`M516 ${low}H729`, "orange");
    b.pill(880, 232, t.turn, "orange", { w: t.turnWidth, h: 40, size: 23 });
    b.station(786, y, "you", "green", { size: 92, art: .84 }); b.station(786, low, "stop", "orange", { size: 92 });
    for (const [at, head, note, tone] of [[y, t.pass, t.passNote, "green"], [low, t.full, t.fullNote, "orange"]])
      b.words.push(`<div style="left:844px;top:${at - 44}px;width:178px;height:88px;display:flex;flex-direction:column;justify-content:center"><b style="font-size:25px;line-height:1.3;color:${T[tone].ink}">${head}</b><span style="font-size:20.5px;line-height:1.32;margin-top:2px">${note}</span></div>`);
  },
  // Two questions, four boxes. Start in the top left corner.
  "agent-framework-choice-map": (b, t) => {
    const w = 424, h = 172, x = [122, 595], y = [174, 388], tones = ["green", "blue", "orange", "purple"];
    ["terminal", "robot"].forEach((art, i) => { b.icon(art, x[i] + t.headAt[i], 137, 40); b.text(x[i] + t.headAt[i] + 31, 121, 330, t.cols[i], { size: 24, weight: 700, color: NAVY, align: "left" }); });
    t.rows.forEach((row, i) => b.words.push(`<div style="left:18px;top:${y[i]}px;width:96px;height:${h}px;display:flex;align-items:center;justify-content:center;text-align:center;font-size:24px;line-height:1.3;font-weight:700;color:${NAVY}">${row}</div>`));
    t.cells.forEach(([name, note], i) => {
      const cx = x[i % 2], cy = y[i >> 1], mid = cy + h / 2;
      b.back.push(`<rect data-box x="${cx}" y="${cy}" width="${w}" height="${h}" rx="22" fill="${T[tones[i]].paper}" stroke="${T[tones[i]].line}" stroke-width="${i ? 2.6 : 4}"/>`);
      b.words.push(`<div style="left:${cx + 194}px;top:${cy + 8}px;width:${w - 200}px;height:${h - 16}px;display:flex;flex-direction:column;justify-content:center"><b style="font-size:${t.nameSize}px;line-height:1.3;color:${T[tones[i]].ink}">${name}</b><span style="font-size:20.5px;line-height:1.36;margin-top:4px">${note}</span></div>`);
      const small = (from, to) => b.line(`M${from} ${mid}H${to}`, tones[i], { width: 3 });
      if (i === 0) { b.icon("magnifier", cx + 48, mid, 64); small(cx + 86, cx + 104); b.icon("edit", cx + 144, mid, 64); }
      if (i === 1) b.icon("robot", cx + 94, mid, 118);
      if (i === 2) ["student", "teacher-person", "you"].forEach((art, k) => { b.icon(art, cx + 36 + k * 64, mid, 46); if (k) small(cx + k * 64 - 4, cx + k * 64); });
      if (i === 3) b.icon("team", cx + 94, mid, 136);
    });
    b.pill(x[0] + 30 + t.startWidth / 2, y[0], t.start, "green", { w: t.startWidth, h: 34, size: 21 });
    for (const row of y) b.line(`M${x[0] + w + 2} ${row + h / 2}H${x[1] - 11}`, "grey");
    for (const col of x) b.line(`M${col + w / 2} ${y[0] + h + 2}V${y[1] - 11}`, "grey");
  },
  // Three rows of cards, then how one case grows into a checked set.
  "eval-case-anatomy": (b, t) => {
    const art = [["prompt", "setup"], ["goal", "forbidden", "reading"], ["scales", "tag"]], tones = ["blue", "green", "orange"];
    t.groups.forEach(([name, items], g) => {
      const y = 122 + g * 119, w = (1009 - 158 - (items.length - 1) * 10) / items.length;
      b.lane(26, y, 993, 111, tones[g], 20);
      b.words.push(`<div style="left:34px;top:${y}px;width:118px;height:111px;display:flex;align-items:center;justify-content:center;text-align:center;font-size:24px;line-height:1.3;font-weight:700;color:${T[tones[g]].ink}">${name}</div>`);
      items.forEach(([head, en, note], k) => b.card(158 + k * (w + 10), y + 9, w, 93, art[g][k], tones[g], head, note, { art: items.length > 2 ? 56 : 62, big: en ? 23 : 21.5, small: 19.5, en }));
    });
    b.back.push(`<rect x="26" y="486" width="993" height="88" rx="18" fill="#fff" stroke="#cdd3dd" stroke-width="1.8"/>`);
    [["rules", t.case], ["knowledge-worker", t.suite], ["check", t.set]].forEach(([a, [head, en]], i) => {
      const x = 60 + i * 332; b.icon(a, x + 30, 530, 58);
      b.words.push(`<div style="left:${x + 70}px;top:490px;width:196px;height:80px;display:flex;flex-direction:column;justify-content:center"><b style="font-size:23px;line-height:1.3;color:${NAVY}">${head}</b>${en ? `<span style="font-size:18.5px;line-height:1.3">${en}</span>` : ""}</div>`);
      if (i) b.line(`M${x - 58} 530H${x - 18}`, "grey");
    });
  },
  // The line keeps coming back to the teacher.
  "teacher-ai-review-loop": (b, t) => {
    const x = [246, 396, 572, 724, 900], s = BOXED / 2, art = ["goal", "edit", "check", "reading", "workflow"], tones = ["blue", "purple", "blue", "green", "blue"];
    b.lane(26, LANE.top, 993, LANE.h, "blue"); b.lane(26, LANE.low, 484, LANE.h, "purple"); b.lane(524, LANE.low, 495, LANE.h, "green");
    b.icon("teacher-person", 88, UP + 2, 96); b.label(88, UP + 56, 118, t.who[0], "", "blue");
    b.icon("robot-purple", 88, LOW + 2, 96); b.label(88, LOW + 56, 118, t.who[1], "", "purple");
    b.icon("student", 950, LOW + 2, 96); b.label(950, LOW + 56, 130, t.who[2], "", "green");
    for (const i of [0, 2]) b.line(`M${x[i] + s} ${UP}H${x[i + 1] - 18}Q${x[i + 1]} ${UP} ${x[i + 1]} ${UP + 18}V${LOW - s - 24}`, tones[i + 1]);
    for (const i of [1, 3]) { const m = x[i] + s + 30; b.line(`M${x[i] + s} ${LOW}H${m - 16}Q${m} ${LOW} ${m} ${LOW - 16}V${UP + 18}Q${m} ${UP} ${m + 18} ${UP}H${x[i + 1] - s - 11}`, "blue"); }
    x.forEach((at, i) => { const y = i % 2 ? LOW : UP; b.station(at, y, art[i], tones[i], { n: i + 1 }); b.label(at, y + 53, [190, 186, 176, 190, 190][i], t.steps[i][0], t.steps[i][1], tones[i]); });
  },
  // Try the top box first. Only then pick one of the three below.
  "interface-choice-map": (b, t) => {
    const w = 321, tones = ["blue", "orange", "purple"], art = ["magnifier", "interface", "monitor"], x = [26, 362, 698];
    b.lane(26, 122, 993, 104, "green"); b.station(88, 174, "integrate", "green", { size: 82 });
    b.words.push(`<div style="left:150px;top:126px;width:850px;height:96px;display:flex;flex-direction:column;justify-content:center"><b style="font-size:27px;line-height:1.3;color:${T.green.ink}">${t.first}</b><span style="font-size:22px;line-height:1.35;margin-top:2px">${t.firstNote}</span></div>`);
    b.line("M522 226V240", "grey", { head: false });
    b.line("M522 278V294H204Q186 294 186 312V320", "blue"); b.line("M522 278V320", "orange"); b.line("M522 278V294H840Q858 294 858 312V320", "purple");
    b.pill(522, 259, t.else, "grey", { w: t.elseWidth, h: 38, size: 22 });
    t.cards.forEach(([need, tool, en], i) => {
      b.back.push(`<rect data-box x="${x[i]}" y="331" width="${w}" height="126" rx="20" fill="${T[tones[i]].paper}" stroke="${T[tones[i]].line}" stroke-width="2.6"/>`);
      b.icon(art[i], x[i] + 60, 394, 82);
      b.words.push(`<div style="left:${x[i] + 114}px;top:335px;width:${w - 120}px;height:118px;display:flex;flex-direction:column;justify-content:center"><span style="font-size:21px;line-height:1.3">${need}</span><b style="font-size:25px;line-height:1.36;color:${T[tones[i]].ink}">${tool}</b><span style="font-size:18.5px;line-height:1.3;color:${T.grey.line}">${en}</span></div>`);
    });
    b.back.push(`<rect x="26" y="470" width="993" height="104" rx="20" fill="${T.grey.paper}" stroke="${T.grey.line}" stroke-width="2.6" stroke-dasharray="10 7"/>`);
    b.icon("sandbox", 90, 522, 88);
    b.words.push(`<div style="left:150px;top:474px;width:850px;height:96px;display:flex;flex-direction:column;justify-content:center"><span style="font-size:22px;line-height:1.3">${t.whereQ}<b style="font-size:26px;color:${NAVY};margin-left:10px">${t.where}</b>${t.whereEn ? `<span style="font-size:19px;margin-left:12px;color:${T.grey.line}">${t.whereEn}</span>` : ""}</span><span style="font-size:22px;line-height:1.35;margin-top:3px">${t.whereNote}</span></div>`);
  },
  // Four gates on one line. Below each gate: what it keeps out.
  "agent-guardrail-patterns": (b, t) => {
    const x = [252, 458, 664, 866], art = ["sandbox", "rules", "you", "compare"], out = ["shield", "forbidden", "stop", "edit"], tones = ["blue", "blue", "orange", "green"], y = 192, s = 45;
    b.lane(26, 122, 993, 252, "blue"); b.lane(26, 386, 993, 188, "orange");
    b.icon("robot", 88, 194, 96); b.label(88, 248, 112, t.helper, "", "blue", { size: /^[\w ]{8,}$/.test(t.helper) ? 23 : 25 });
    b.icon("everyday-users", 88, 446, 86); b.label(88, 496, 122, t.stops, "", "orange", { size: 22 });
    b.line(`M142 ${y}H${x[0] - s - 11}`, "blue");
    x.forEach((at, i) => {
      if (i) b.line(`M${x[i - 1] + s} ${y}H${at - s - 11}`, "blue");
      b.station(at, y, art[i], tones[i], { n: i + 1 });
      b.label(at, y + 52, 198, t.steps[i][0], t.steps[i][2], tones[i], { en: t.steps[i][1], small: 20 });
      b.icon(out[i], at, 438, 66); b.text(at, 480, 196, t.steps[i][3], { size: 21.5, weight: 700, color: T.orange.ink });
      b.line(`M${at} 368V390`, "orange");
    });
    b.line(`M${x[3] + s} ${y}H${946}`, "green"); b.icon("interface", 986, y, 54);
  },
  // Same helpers, three ways to line them up.
  "subagent-composition-patterns": (b, t) => {
    const w = 321, x = [26, 362, 698], tones = ["blue", "green", "purple"];
    t.cols.forEach(([when, name, tag], i) => {
      b.lane(x[i], 122, w, 452, tones[i], 22); b.pill(x[i] + 18 + t.pills[i] / 2, 158, when, tones[i], { w: t.pills[i], h: 38, size: 22 });
      b.text(x[i] + w - 18, 145, 120, tag, { size: 18.5, align: "right", color: T.grey.line });
      b.text(x[i] + 20, 186, w - 30, name, { size: 27, weight: 700, color: T[tones[i]].ink, align: "left" });
      b.words.push(`<div style="left:${x[i] + 16}px;top:496px;width:${w - 32}px;height:70px;display:flex;align-items:center;justify-content:center;text-align:center;font-size:21px;line-height:1.36">${[t.aNote, t.bNote, t.cNote][i]}</div>`);
    });
    const c = x[0] + w / 2, spots = [c - 102, c, c + 102];
    b.icon("robot", c - 44, 282, 88); b.text(c + 6, 266, 140, t.main, { size: 23, weight: 700, color: T.blue.ink, align: "left" });
    b.line(`M${c} 334V350`, "blue", { head: false });
    spots.forEach((at, i) => { b.line(i === 1 ? `M${at} 350V368` : `M${c} 350H${at + (i ? -14 : 14)}Q${at} 350 ${at} 362V368`, "blue"); b.icon(["robot-orange", "robot-green", "robot-purple"][i], at, 414, 66); b.text(at, 452, 104, t.a[i], { size: 21.5, weight: 700, color: T.blue.ink }); });
    const relay = [0, 1, 2].map(i => x[1] + 56 + i * 105);
    relay.forEach((p, i) => {
      b.icon(["robot", "robot-orange", "robot-green"][i], p, 332, 76); b.text(p, 384, 106, t.b[i], { size: 21.5, weight: 700, color: T.green.ink });
      if (i) b.line(`M${relay[i - 1] + 39} 332H${p - 49}`, "green");
    });
    // Three layers: the main chat, the helper it sends out, and the two that helper sends out.
    const d = x[2] + w / 2;
    [["robot", 250, t.main, 50], ["robot-orange", 331, t.c[0], 58]].forEach(([a, y, name, size]) => { b.icon(a, d, y, size); b.text(d + 38, y - 14, 118, name, { size: 21.5, weight: 700, color: T.purple.ink, align: "left" }); });
    b.line(`M${d} 278V287`, "purple");
    [d - 76, d + 76].forEach((at, i) => { b.line(`M${d} 363V371H${at + (i ? -12 : 12)}Q${at} 371 ${at} 381V383`, "purple"); b.icon(["robot-green", "robot-purple"][i], at, 425, 56); b.text(at, 456, 140, t.c[i + 1], { size: 21.5, weight: 700, color: T.purple.ink }); });
  },
  // One agent makes the change, a second one only looks for mistakes, and you settle it.
  "agent-review-loop": (b, t) => {
    const x = [246, 602, 794, 794, 512], y = [UP, UP, UP, LOW, LOW], art = ["terminal", "compare", "ask", "check", "rules"], tones = ["blue", "purple", "purple", "orange", "orange"], s = BOXED / 2, stop = 950;
    b.lane(26, LANE.top, 306, LANE.h, "blue"); b.lane(344, LANE.top, 675, LANE.h, "purple"); b.lane(26, LANE.low, 993, LANE.h, "orange");
    [["robot", 88, UP, "blue"], ["robot-purple", 414, UP, "purple"], ["you", 88, LOW, "orange"]].forEach(([a, at, top, tone], i) => { b.icon(a, at, top + 2, 96); b.label(at, top + 56, 124, t.who[i][0], t.who[i][1], tone, { size: t.who[i][0].length > 4 && /[^\w ]/.test(t.who[i][0]) ? 22.5 : 25 }); });
    b.line(`M${x[0] + s} ${UP}H${x[1] - s - 11}`, "purple", { head: false }); b.line(`M${x[1] - s - 60} ${UP}H${x[1] - s - 11}`, "purple");
    b.line(`M${x[1] + s} ${UP}H${x[2] - s - 11}`, "purple"); b.line(`M${x[2]} ${UP + 134}V${LOW - s - 24}`, "orange");
    b.line(`M${x[3] - s} ${LOW}H${x[4] + s + 11}`, "orange"); b.text((x[3] + x[4]) / 2, LOW - 36, 150, t.yes, { size: 21, weight: 700, color: T.orange.ink });
    b.line(`M${x[4] - s} ${LOW}H${x[0] + 18}Q${x[0]} ${LOW} ${x[0]} ${LOW - 18}V${UP + 138}`, "blue"); b.pill(352, LOW, t.fix, "blue", { w: 112, h: 34, size: 21 });
    b.line(`M${x[3] + s} ${LOW}H${stop - 50}`, "orange", { dash: true });
    b.icon("stop", stop, LOW, 72); b.text(stop, LOW + 52, 136, t.no, { size: 21.5, weight: 700, color: T.orange.ink });
    x.forEach((at, i) => { b.station(at, y[i], art[i], tones[i], { n: i + 1 }); b.label(at, y[i] + 53, 188, t.steps[i][0], t.steps[i][1], tones[i]); });
  },
  // A mistake you can repeat comes first. Each column starts from what you see.
  "advanced-agentic-decision-map": (b, t) => {
    const w = 239, x = [0, 1, 2, 3].map(i => 26 + i * 251.3), tones = ["blue", "orange", "green", "purple"], art = ["compare", "bolt", "shield", "gear"], y = 254;
    const left = 522 - t.startWidth / 2; b.plain(left, 120, t.startWidth, 62, "red", { fill: T.red.paper }); b.icon("fail", left + 42, 151, 50); b.beside(left + 78, 151, t.startWidth - 84, t.start, "", "red", { size: 25, h: 56 });
    b.line("M522 183V198", "grey", { head: false });
    x.forEach((at, i) => {
      const c = at + w / 2, side = c < 522 ? 14 : -14;
      b.line(`M522 198H${c + side}Q${c} 198 ${c} 210V${y - 30}`, tones[i]);
      b.lane(at, y, w, 244, tones[i], 20); b.pill(c, y, t.cards[i][0], tones[i], { w: 212, h: 38, size: t.pillSize });
      b.icon(art[i], c, y + 82, 100); b.label(c, y + 140, w - 8, t.cards[i][1], "", tones[i], { size: 26 });
      b.text(c, y + 180, w - 10, t.cards[i][2], { size: 18.5, color: T.grey.line, lh: 1.3 });
    });
    b.plain(26, 512, 993, 62, "grey", { fill: T.grey.paper, dash: true, width: 2.2 }); b.icon("reading", 74, 543, 48); b.beside(112, 543, 880, t.more, "", "grey", { size: 22, h: 54 });
  },
  // Change one thing, take the same test again, then choose one of three.
  "model-harness-fit": (b, t) => {
    const x = [190, 522, 854], art = ["gear", "tools", "check"], y = 188, s = 45, w = 321, cx = [26, 362, 698], tones = ["green", "orange", "purple"], pic = ["shield", "edit", "trash"];
    b.lane(26, 122, 993, 188, "blue");
    x.forEach((at, i) => { if (i) b.line(`M${x[i - 1] + s} ${y}H${at - s - 11}`, "blue"); b.station(at, y, art[i], "blue", { n: i + 1 }); b.label(at, y + 51, 320, t.steps[i][0], t.steps[i][1], "blue"); });
    b.line("M522 310V318", "grey", { head: false });
    b.line("M522 352V362H200Q186 362 186 374", "green"); b.line("M522 352V374", "orange"); b.line("M522 352V362H844Q858 362 858 374", "purple");
    b.pill(522, 334, t.look, "grey", { w: t.lookWidth, h: 36, size: 22 });
    t.cards.forEach(([head, en, note], i) => { b.plain(cx[i], 386, w, 104, tones[i], { fill: T[tones[i]].paper }); b.icon(pic[i], cx[i] + 56, 438, 74); b.beside(cx[i] + 104, 438, w - 110, `${head}${en ? `<span style="font-size:18.5px;font-weight:400;color:${T.grey.line};margin-left:9px">${en}</span>` : ""}`, note, tones[i]); });
    b.plain(26, 502, 993, 72, "grey", { fill: T.grey.paper, dash: true }); b.icon("key", 78, 538, 54); b.beside(120, 538, 890, `${t.keep}<span style="font-weight:400;font-size:21.5px;color:${TEXT};margin-left:14px">${t.keepNote}</span>`, "", "grey", { size: 23, h: 60 });
  },
  // Harness is the frame, Loop the way back, Graph the fork, Eval the lane below.
  "agent-production-relationship": (b, t) => {
    const y = 286, s = 46, x = [122, 346, 570], up = 238, low = 346, end = 824, fork = 634;
    b.back.push(`<rect x="26" y="138" width="993" height="282" rx="24" fill="${T.blue.paper}" stroke="${T.blue.line}" stroke-width="3" stroke-dasharray="11 8"/>`);
    b.icon("key", 70, 172, 42); b.text(98, 154, 560, `<b style="color:${T.blue.ink};font-size:24px;margin-right:12px">${t.harness}</b>${t.harnessNote}`, { size: 20.5, align: "left" });
    b.line(`M${x[1]} ${y - s - 1}V222Q${x[1]} 208 ${x[1] - 14} 208H${x[0] + 14}Q${x[0]} 208 ${x[0]} 222V${y - s - 11}`, "orange");
    b.pill((x[0] + x[1]) / 2, 208, t.loop, "orange", { w: 132, h: 32, size: 20 }); b.text((x[0] + x[1]) / 2, 230, 130, t.loopNote, { size: 20, color: T.orange.ink, weight: 700, lh: 1.26 });
    b.line(`M${x[0] + s} ${y + 14}H${x[1] - s - 11}`, "blue"); b.line(`M${x[1] + s} ${y}H${x[2] - s - 11}`, "blue");
    ["magnifier", "robot", "you"].forEach((a, i) => { b.station(x[i], y, a, i === 2 ? "orange" : "blue", { size: 92, art: i ? .84 : .8 }); b.label(x[i], y + 52, 212, t.steps[i][0], t.steps[i][1], i === 2 ? "orange" : "blue", { size: 24, small: 20 }); });
    for (const [to, turn, tone] of [[up, -14, "green"], [low, 14, "red"]]) b.line(`M${x[2] + s} ${y}H${fork - 8}Q${fork} ${y} ${fork} ${y + turn}V${to - turn}Q${fork} ${to} ${fork + 14} ${to}H${end - 49}`, tone);
    b.pill(716, 176, t.graph, "green", { w: 188, h: 32, size: 20 });
    b.text(712, up - 34, 110, t.yes, { size: 20.5, weight: 700, color: T.green.ink }); b.text(713, low - 34, 134, t.no, { size: 20.5, weight: 700, color: T.red.ink });
    b.station(end, up, "launch", "green", { size: 76 }); b.beside(end + 48, up, 142, t.send[0], t.send[1], "green", { size: 24, small: 20 });
    b.station(end, low, "stop", "red", { size: 76 }); b.beside(end + 48, low, 142, t.halt[0], t.halt[1], "red", { size: 24, small: 20 });
    b.lane(26, 434, 993, 140, "green"); b.icon("scales", 97, 478, 70); b.label(97, 511, 136, t.grader[0], "", "green", { size: 23 }); b.text(97, 543, 138, t.grader[1], { size: 18, lh: 1.2 });
    t.checks.forEach(([head, en, note], i) => b.card(172 + i * 421, 450, 409, 108, ["package", "compare"][i], "green", head, note, { art: 70, big: 24, small: 21, en }));
  },
  // Three questions first, three familiar names after.
  "agent-tool-axes": (b, t) => {
    const w = 321, x = [26, 362, 698], tones = ["blue", "green", "orange"], art = ["idcard", "interface", "cloud"], small = ["edit", "integrate", "model"];
    t.axes.forEach(([ask, name, en, list], i) => {
      const c = x[i] + w / 2; b.lane(x[i], 134, w, 268, tones[i], 22); b.pill(c, 134, i + 1, tones[i]);
      b.icon(art[i], c, 204, 96); b.label(c, 254, w - 14, ask, "", tones[i], { size: 27 }); b.text(c, 292, w - 14, `${name}${en ? `<span style="font-size:18.5px;color:${T.grey.line};margin-left:9px">${en}</span>` : ""}`, { size: 20.5 });
      b.text(c, 330, w - 14, list, { size: 21, weight: 700, lh: 1.42 });
    });
    b.text(40, 416, 900, t.examples, { size: 23, weight: 700, color: NAVY, align: "left" });
    t.cards.forEach(([head, note], i) => b.card(x[i], 458, w, 112, small[i], "grey", head, note, { art: 72, big: 24, small: 20.5 }));
  },
  // Your computer on top, the website below. Push carries the work across.
  "github-change-flow": (b, t) => {
    const x = [262, 520, 664, 898], s = BOXED / 2;
    lanes(b, [t.you, "terminal", "blue"], [t.site, "cloud", "green"]);
    b.line(`M${x[0] + s} ${UP}H${x[1] - s - 11}`, "blue"); b.line(`M${x[1] + s} ${UP}H${x[2] - 18}Q${x[2]} ${UP} ${x[2]} ${UP + 18}V${LOW - s - 24}`, "green");
    b.line(`M${x[2] + s} ${LOW}H${x[3] - s - 11}`, "green"); b.line(`M${x[3]} ${LOW - s - 17}V${UP + 163}`, "blue");
    const at = [[x[0], UP, "branches"], [x[1], UP, "edit"], [x[2], LOW, "answer"], [x[3], LOW, "merge"], [x[3], UP, "cloud-down"]];
    at.forEach(([px, py, a], i) => { const tone = py === UP ? "blue" : "green"; b.station(px, py, a, tone, { n: i + 1 }); b.label(px, py + 51, i < 2 ? 236 : 238, t.steps[i][0], t.steps[i][2], tone, { en: t.steps[i][1], small: 20 }); });
    b.beside(x[2] + 12, 272, 130, t.push[0], "", "green", { size: 23, en: t.push[1], h: 60 });
  },
  // Four panels; the lesson page also shows each one alone, so nothing crosses a border except arrows.
  "model-lifecycle-to-agent": (b, t) => {
    const y = 214, s = 42, a = [127, 317, 506], c = [712, 914];
    b.lane(26, 122, 572, 262, "blue"); b.lane(610, 122, 409, 262, "orange"); b.lane(26, 410, 640, 164, "purple"); b.lane(710, 410, 309, 164, "green");
    b.text(44, 128, 540, t.heads[0], { size: 22.5, weight: 700, color: T.blue.ink, align: "left" }); b.text(628, 128, 380, t.heads[1], { size: 22.5, weight: 700, color: T.orange.ink, align: "left" });
    ["knowledge-worker", "reading", "model"].forEach((n, i) => { if (i) b.line(`M${a[i - 1] + s} ${y}H${a[i] - s - 11}`, "blue"); b.station(a[i], y, n, "blue", { n: i + 1, size: 84 }); b.label(a[i], y + 47, 190, t.a[i][0], t.a[i][2], "blue", { size: 24, small: 20, en: t.a[i][1] }); });
    b.line(`M${a[2] + s} ${y}H${c[0] - s - 11}`, "orange");
    ["teacher", "robot-orange"].forEach((n, i) => { if (i) b.line(`M${c[0] + s} ${y}H${c[1] - s - 11}`, "orange"); b.station(c[i], y, n, "orange", { n: i + 4, size: 84 }); b.label(c[i], y + 47, 198, t.b[i][0], t.b[i][2], "orange", { size: 24, small: 20, en: t.b[i][1] }); });
    // The small 4 says which step these three belong to.
    b.pill(643, y + 149, 4, "orange", { w: 32, h: 25, size: 18 }); b.words.push(`<div style="left:668px;top:${y + 137}px;width:336px;display:flex;justify-content:space-between;font-size:18.5px;line-height:1.3">${t.ways.map(way => `<span>${way}</span>`).join("")}</div>`);
    b.line(`M${c[1]} 385V397`, "green");
    b.station(766, 492, "answer", "green", { n: 6, size: 84 }); b.beside(818, 492, 194, t.c[0], t.c[2], "green", { size: 24, small: 20, en: t.c[1], h: 140 });
    b.text(44, 416, 610, `<b style="color:${T.purple.ink};font-size:22.5px;margin-right:12px">${t.heads[2]}</b>${t.note}`, { size: 19.5, align: "left" });
    ["prompt", "magnifier", "memory", "tools", "key"].forEach((n, i) => { const px = 90 + i * 128; b.icon(n, px, 484, 62); b.text(px, 516, 126, t.d[i][0], { size: 21, weight: 700, color: T.purple.ink, lh: 1.25 }); if (t.d[i][1]) b.text(px, 543, 126, t.d[i][1], { size: 18, color: T.grey.line, lh: 1.25 }); });
    b.line("M667 492H697", "purple");
  },
  // Four things to say on top; try, compare and change one thing below.
  "prompt-engineering-map": (b, t) => {
    const x = [262, 480, 698, 906], y = 186, w = 258, cx = [172, 460, 748], cy = 448;
    b.lane(26, 122, 993, 198, "blue"); b.lane(26, 332, 993, 242, "green");
    b.icon("prompt", 90, 190, 92); b.label(90, 240, 122, t.who[0], "", "blue", { size: 24 }); b.icon("workflow", 90, 424, 92); b.label(90, 474, 122, t.who[1], "", "green", { size: 24 });
    ["goal", "reading", "rules", "sheet"].forEach((a, i) => { b.station(x[i], y, a, "blue", { n: i + 1, size: 90 }); b.label(x[i], y + 50, 214, t.four[i][0], t.four[i][1], "blue"); });
    t.loop.forEach(([head, note], i) => { b.card(cx[i], cy - 48, w, 96, ["answer", "check", "edit"][i], "green", head, note, { art: 64, big: 24, small: 20 }); if (i) b.line(`M${cx[i - 1] + w} ${cy}H${cx[i] - 11}`, "green"); });
    b.line(`M${cx[2] + w / 2} ${cy - 49}V374Q${cx[2] + w / 2} 360 ${cx[2] + w / 2 - 14} 360H${cx[1] + w / 2 + 14}Q${cx[1] + w / 2} 360 ${cx[1] + w / 2} 374V${cy - 60}`, "orange");
    b.pill(cx[1] + w + 15, 360, t.again, "orange", { w: t.againWidth, h: 34, size: 21 });
    b.text(172, 520, 840, t.shots, { size: 20.5, align: "left" });
  },
  // The helper reads and compares. The numbers wait for you before the sheet changes.
  "quote-to-report": (b, t) => {
    const x = [212, 356, 500, 640, 780, 926], s = BOXED / 2, art = ["envelope", "tag", "scales", "check", "sheet", "edit"], stop = 806;
    lanes(b, [t.helper, "robot", "blue"], [t.you, "you", "orange"]);
    for (const i of [1, 2]) b.line(`M${x[i - 1] + s} ${UP}H${x[i] - s - 11}`, "blue");
    b.line(`M${x[2] + s} ${UP}H${x[3] - 18}Q${x[3]} ${UP} ${x[3]} ${UP + 18}V${LOW - s - 24}`, "orange");
    b.line(`M${x[3] + s} ${LOW - 22}H694Q710 ${LOW - 22} 710 ${LOW - 38}V${UP + 16}Q710 ${UP} 724 ${UP}`, "blue"); b.line(`M${x[4] + s} ${UP}H${x[5] - s - 11}`, "blue");
    b.line(`M${x[3] + s} ${LOW + 4}H${stop - 52}`, "orange", { dash: true });
    x.forEach((at, i) => { const tone = i === 3 ? "orange" : "blue", py = i === 3 ? LOW : UP; b.station(at, py, art[i], tone, { n: i + 1 }); b.label(at, py + 53, i === 3 ? 200 : 146, t.steps[i][0], t.steps[i][1], tone, { size: 24, small: 20 }); });
    b.icon("stop", stop, LOW + 4, 78); b.text(stop + 120, LOW - 28, 180, t.stop, { size: 22, weight: 700, color: T.orange.ink });
  },
  // Looked up each time on top, kept for next time below.
  "rag-memory-map": (b, t) => {
    const y = 212, s = 38, spots = k => [0, 1, 2, 3].map(i => 26 + k * 503 + 62 + i * 122), art = [["reading", "chunks", "vector", "database"], ["ask", "magnifier", "podium", "cite"]], tones = ["blue", "green"];
    t.top.forEach(([head, steps], k) => {
      b.lane(26 + k * 503, 122, 490, 212, tones[k]); b.text(26 + k * 503 + 18, 128, 462, head, { size: 23, weight: 700, color: T[tones[k]].ink, align: "left" });
      spots(k).forEach((at, i, all) => { if (i) b.line(`M${all[i - 1] + s} ${y}H${at - s - 11}`, tones[k], { width: 3.2 }); b.station(at, y, art[k][i], tones[k], { size: 76 }); b.label(at, y + 43, 121, steps[i][0], "", tones[k], { size: 21.5 }); b.text(at, y + 73, 121, steps[i][1], { size: 18, color: T.grey.line, lh: 1.25 }); });
    });
    b.lane(26, 348, 993, 226, "orange"); b.text(44, 355, 940, t.head, { size: 23, weight: 700, color: T.orange.ink, align: "left" });
    const x = [152, 400, 648, 896];
    ["answer", "you", "memory", "robot"].forEach((a, i) => { if (i) b.line(`M${x[i - 1] + 42} 442H${x[i] - 53}`, "orange"); b.station(x[i], 442, a, "orange", { size: 84, art: i % 2 ? .86 : .8 }); b.label(x[i], 489, 244, t.steps[i][0], t.steps[i][1], "orange", { size: 24, small: 20.5 }); });
  },
  // Store once, look up every time. Dashed steps can wait.
  "rag-pipeline-overview": (b, t) => {
    const x = [234, 407, 580, 753, 922], s = 41, top = 184, low = 428, tones = ["blue", "green"];
    b.lane(26, 122, 993, 206, "blue"); b.lane(26, 366, 993, 208, "green");
    b.icon("knowledge-worker", 90, 190, 84); b.label(90, 236, 122, t.who[0], "", "blue", { size: 23 }); b.icon("ask", 90, 434, 84); b.label(90, 480, 122, t.who[1], "", "green", { size: 23 });
    const art = [["reading", "chunks", "tag", "vector", "database"], ["prompt", "magnifier", "podium", "answer", "cite"]], dashed = [[2], [0, 2]];
    [top, low].forEach((y, k) => x.forEach((at, i) => {
      b.line(i ? `M${x[i - 1] + s} ${y}H${at - s - 11}` : `M140 ${y}H${at - s - 11}`, tones[k]);
      b.station(at, y, art[k][i], tones[k], { size: 82, dash: dashed[k].includes(i) });
      b.label(at, y + 46, 172, t.rows[k][i][0], t.rows[k][i][2], tones[k], { size: 23, small: 19.5, en: t.rows[k][i][1] });
    }));
    b.line(`M${x[4] + s} ${top}H995Q1009 ${top} 1009 ${top + 14}V333Q1009 347 995 347H${x[1] + 14}Q${x[1]} 347 ${x[1]} 361V${low - s - 11}`, "orange");
    b.pill(706, 347, t.from, "orange", { w: t.fromWidth, h: 32, size: 20.5 });
  },
  // Five roles leave one start point, each with a first exercise. They have no order.
  "branch-decision-tree": (b, t) => {
    const w = 188, top = 266, h = 306, x = [0, 1, 2, 3, 4].map(i => 26 + w / 2 + i * 201.25), tones = ["blue", "green", "red", "purple", "orange"];
    b.station(522, 168, "you", "grey", { size: 92, art: .86 });
    x.forEach((at, i) => {
      const from = 522 + (i - 2) * 15, y = i % 4 ? 242 : 230, turn = i < 2 ? 14 : -14;
      b.line(i === 2 ? `M${at} 215V${top - 12}` : `M${from} 215V${y - 10}Q${from} ${y} ${from - Math.sign(turn) * 10} ${y}H${at + turn}Q${at} ${y} ${at} ${y + 10}V${top - 12}`, tones[i]);
      b.plain(at - w / 2, top, w, h, tones[i], { r: 22 }); b.icon(["researcher", "developer", "teacher", "knowledge-worker", "everyday-users"][i], at, top + 76, 116);
      b.words.push(`<div style="left:${at - w / 2 + 6}px;top:${top + 140}px;width:${w - 12}px;height:62px;display:flex;align-items:center;justify-content:center;text-align:center;font-size:${t.nameSize}px;line-height:1.2;font-weight:700;color:${T[tones[i]].ink}"><span>${t.roles[i][0]}</span></div>`);
      b.text(at, top + 212, w - 14, t.roles[i][1], { size: t.taskSize });
    });
  },
  // Five steps on one line. Papers can go missing in the first, claims can fail in the fourth.
  "research-citation": (b, t) => {
    const x = [128, 325, 522, 719, 916], y = 218, s = 61, tones = ["blue", "blue", "blue", "orange", "green"], art = ["magnifier", "idcard", "edit", "compare", "cite"];
    b.lane(26, 134, 993, 248, "blue");
    x.forEach((at, i) => { if (i) b.line(`M${x[i - 1] + s} ${y}H${at - s - 11}`, tones[i]); b.station(at, y, art[i], tones[i], { n: i + 1, size: 122 }); b.label(at, y + 68, 192, t.steps[i][0], t.steps[i][1], tones[i], { size: 27, small: 20.5 }); });
    for (const from of [x[0], x[3]]) b.line(`M${from} 384V442`, "orange");
    t.outs.forEach(([head, note], i) => b.card([26, 528][i], 454, 491, 118, ["tag", "edit"][i], "orange", head, note, { art: 78, big: 25, small: 21.5, gap: 6 }));
  },
};

const css = `*{box-sizing:border-box;margin:0;padding:0}body{width:${W}px;height:${H}px;background:#fefefe;color:${TEXT};position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}
body>div{position:absolute}.title{letter-spacing:.4px;-webkit-text-stroke:.7px ${NAVY}}.sub{left:41px;top:76px;display:flex;align-items:center;gap:14px;white-space:nowrap;font-size:25px;line-height:34px;font-weight:700;color:${NAVY}}.sub i{width:34px;height:3.6px;background:${T.blue.line}}.sub i:last-child{background:${T.orange.line}}q{quotes:none}q.l{margin-left:-.42em}q.r{margin-right:-.42em}
.edge{inset:0;border:1px solid #bdc0c4}code{font:600 .92em "JetBrains Mono",monospace;letter-spacing:-.4px}`;

// Nothing may leave its box, sit on another label or a line, or fall outside the picture.
const problems = () => {
  const found = [], words = [], hit = (a, b, gap = 0) => a.x < b.r + gap && b.x < a.r + gap && a.y < b.b && b.y < a.b;
  const walk = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  while (walk.nextNode()) {
    const node = walk.currentNode, text = node.textContent.trim(); if (!text || node.parentElement.closest("style")) continue;
    const range = document.createRange(); range.selectNodeContents(node);
    const size = parseFloat(getComputedStyle(node.parentElement).fontSize), rows = [...range.getClientRects()];
    if (rows.length > 1 && rows.at(-1).width < size * 2.2 && /[\u4e00-\u9fff]/.test(text)) found.push(`${text}: a character is left alone on the last line`);
    for (const r of rows) words.push({ text, node, x: r.left, r: r.right, y: r.top + r.height * .16, b: r.bottom - r.height * .16 });
    if (size < 18) found.push(`${text}: ${size}px is too small`);
  }
  for (const w of words) if (w.x < 14 || w.y < 8 || w.r > innerWidth - 14 || w.b > innerHeight - 10) found.push(`${w.text}: outside the picture`);
  for (const [i, p] of words.entries()) for (const q of words.slice(i + 1)) if (p.node.parentElement.closest("div") !== q.node.parentElement.closest("div") && hit(p, q, 16)) found.push(`${p.text} / ${q.text}: too close`);
  for (const e of document.querySelectorAll("rect[data-box]")) { const c = e.getBoundingClientRect(); for (const w of words) if (!w.node.parentElement.closest(".pill") && hit({ x: c.left, r: c.right, y: c.top, b: c.bottom }, w) && (w.x < c.left + 5 || w.r > c.right - 5 || w.y < c.top + 2 || w.b > c.bottom - 2)) found.push(`${w.text}: leaves its box`); }
  for (const e of document.querySelectorAll(".pill")) { const c = e.getBoundingClientRect(), range = document.createRange(); range.selectNodeContents(e); if (range.getBoundingClientRect().width > c.width - 14) found.push(`${e.textContent}: pill too narrow`); }
  for (const path of document.querySelectorAll("[data-line]")) { const n = path.getTotalLength(); for (let d = 0; d <= n; d += 5) { const { x, y } = path.getPointAtLength(d); for (const w of words) if (!w.node.parentElement.closest(".pill") && x > w.x - 5 && x < w.r + 5 && y > w.y - 3 && y < w.b + 3) found.push(`${w.text}: a line runs through it`); } }
  for (const e of document.querySelectorAll("[data-icon]")) { const c = e.getBoundingClientRect(), box = { x: c.left + 4, r: c.right - 4, y: c.top + 4, b: c.bottom - 4 }; for (const w of words) if (!w.node.parentElement.closest(".pill") && hit(box, w)) found.push(`${w.text}: touches the ${e.dataset.icon} icon`); }
  return [...new Set(found)];
};

// Chinese corner quotes carry half a blank; pull it in so words sit close to them.
const tight = v => typeof v === "string" ? v.replace(/「/g, '<q class="l">「</q>').replace(/」/g, '<q class="r">」</q>')
  : Array.isArray(v) ? v.map(tight)
  : v && typeof v === "object" ? Object.fromEntries(Object.entries(v).map(([k, x]) => [k, tight(x)])) : v;

const shrink = `import sys
from PIL import Image
for path in sys.argv[1:]:
    Image.open(path).convert("RGB").quantize(256, method=Image.Quantize.MEDIANCUT, kmeans=2, dither=Image.Dither.NONE).save(path, optimize=True)`;

(async () => {
  const wanted = process.argv.slice(2), browser = await chromium.launch(), written = [];
  let bad = 0;
  for (const [name, languages] of Object.entries(pictures)) {
    if (wanted.length && !wanted.includes(name)) continue;
    for (const [lang, raw] of Object.entries(languages)) {
      const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: SCALE });
      const t = tight(raw), board = new Board(t), path = join(OUT, `${name}${SUFFIX[lang]}.png`);
      layouts[name](board, t);
      await page.setContent(`<!doctype html><html lang="${lang}"><meta charset="utf-8"><style>${css}body{font-family:"${FONT[lang]}","${lang === "zh-Hans" ? "Microsoft YaHei" : "Noto Sans TC"}",sans-serif}</style><body>${board.svg()}<div class="edge"></div></body></html>`);
      await page.evaluate(() => document.fonts.ready);
      const found = await page.evaluate(problems);
      if (found.length) { bad += found.length; console.error(`${name} ${lang}\n  ${found.join("\n  ")}`); }
      await page.screenshot({ path });
      await page.close();
      written.push(path);
    }
    console.log(name);
  }
  await browser.close();
  if (written.length) execFileSync(process.env.PYTHON || "python3", ["-c", shrink, ...written], { stdio: "inherit" });
  if (bad) { console.error(`${bad} layout problems`); process.exitCode = 1; }
})();
