/* Cartoon icons drawn to sit next to resources/ui/course/*.webp: dark outline, warm flat
 * colours, one darker side, light paper grain. Every icon fills a 192 x 192 square. */
const INK = "#0a2a30";
const C = {
  cream: ["#f8e8c8", "#e6cb9d", "#fff6e2"], blue: ["#5b8fd0", "#33609c", "#8fb9e8"], green: ["#74a878", "#3d6f49", "#9cc69c"],
  teal: ["#58a08f", "#2c6460", "#86c2b0"], gold: ["#f5b942", "#c98a22", "#ffd982"], orange: ["#f78f45", "#c0531d", "#ffb87e"],
  red: ["#d95746", "#a5382b", "#ec8b7b"], grey: ["#c2b8b2", "#8b827f", "#e2dad4"], purple: ["#8573c4", "#544494", "#b0a2e0"],
  skin: ["#f4c79b", "#d99e6d", "#ffdcb8"], brown: ["#a4683a", "#6f4122", "#c78c5a"], sand: ["#f2d08c", "#d3a551", "#ffe6b2"],
  white: ["#f7f2e8", "#d9d0bf", "#ffffff"],
};
const o = (d, fill, w = 8) => `<path d="${d}" fill="${fill}" stroke="${INK}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"/>`;
const f = (d, fill, more = "") => `<path d="${d}" fill="${fill}" ${more}/>`;
const l = (d, stroke = INK, w = 8) => `<path d="${d}" fill="none" stroke="${stroke}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"/>`;
const box = (x, y, w, h, r) => `M${x + r} ${y}h${w - 2 * r}q${r} 0 ${r} ${r}v${h - 2 * r}q0 ${r} ${-r} ${r}h${2 * r - w}q${-r} 0 ${-r} ${-r}v${2 * r - h}q0 ${-r} ${r} ${-r}z`;
const oval = (x, y, a, b = a) => `M${x - a} ${y}a${a} ${b} 0 1 0 ${2 * a} 0a${a} ${b} 0 1 0 ${-2 * a} 0z`;
const turn = (deg, body, x = 96, y = 96) => `<g transform="rotate(${deg} ${x} ${y})">${body}</g>`;
const put = (x, y, scale, body) => `<g transform="translate(${x} ${y}) scale(${scale})">${body}</g>`;

const robot = (tone = "blue") => {
  const [a, dark, light] = C[tone], [w, shade, hi] = C.white;
  return l("M96 40V20", INK, 9) + o(oval(96, 17, 10), C.gold[0], 7)
    + o(box(10, 72, 30, 50, 12), a) + o(box(152, 72, 30, 50, 12), a)
    + o("M58 146h76q22 4 24 38H34q2-34 24-38z", a) + f("M118 151h15q17 5 20 29h-31q6-14-4-29z", dark, 'opacity=".55"')
    + o(oval(96, 169, 9), C.cream[0], 6)
    + o(box(26, 38, 140, 112, 42), w) + f("M32 112q8 32 42 33h44q34-1 42-33q-12 18-40 18H72q-28 0-40-18z", shade)
    + f("M52 51q-15 7-17 24q12-17 32-20z", hi)
    + o(box(43, 62, 106, 58, 27), "#17404b", 7) + f("M56 70q-8 6-8 18q10-14 30-17z", "#3b7180", 'opacity=".8"')
    + f(oval(74, 89, 9, 12), "#8df0f5") + f(oval(118, 89, 9, 12), "#8df0f5") + l("M86 105q10 8 20 0", "#8df0f5", 5)
    + f(oval(28, 97, 4, 9), light) + f(oval(170, 97, 4, 9), dark);
};
const person = ({ shirt = "orange", hair = "#4a3226", cap = "", glasses = false, long = false } = {}) => {
  const [a, dark] = C[shirt], [skin, shade] = C.skin;
  return (long ? o("M40 84q0-62 56-62t56 62q2 34 10 52q-20 14-34 6H64q-14 8-34-6q10-18 10-52z", hair) : "")
    + o("M20 184q2-46 48-52h56q46 6 48 52z", a) + f("M130 137q32 8 37 43h-30q4-24-7-43z", dark, 'opacity=".55"')
    + o("M78 118h36v20q-18 16-36 0z", skin, 7) + f("M82 126q14 10 28 0v-6H82z", shade)
    + o("M50 78q0-46 46-46t46 46q0 46-46 50q-46-4-46-50z", skin) + f("M128 62q8 30-12 52q24-8 22-40z", shade, 'opacity=".55"')
    + o(long ? "M46 80q-4-54 50-54t50 54q-22-4-36-24q-22 22-64 24z" : "M46 74q-4-54 52-52q50 2 48 54q-10-4-16-20q-34 6-54-6q-10 18-30 24z", hair)
    + f(oval(78, 88, 5, 7), INK) + f(oval(114, 88, 5, 7), INK) + l("M84 106q12 9 24 0", INK, 5)
    + (glasses ? l("M62 88a16 15 0 1 0 32 0a16 15 0 1 0 -32 0M98 88a16 15 0 1 0 32 0a16 15 0 1 0 -32 0M94 86h4", INK, 5) : "")
    + (cap ? o("M96 6l74 28l-74 28L22 34z", C[cap][0]) + l("M158 40v34", INK, 6) + o(oval(158, 78, 7), C.gold[0], 5) : "");
};
const page = (x = 40, y = 14, w = 112, h = 164) => o(`M${x} ${y}h${w - 34}l34 34v${h - 34}h${-w}z`, C.cream[0]) + f(`M${x + 5} ${y + h - 14}h${w - 10}v9h${10 - w}z`, C.cream[1])
  + o(`M${x + w - 34} ${y}v34h34z`, C.cream[1], 7);
const pencil = (x, y, s = 1, deg = 0) => put(x, y, s, turn(deg, o("M-13 -52h26v78l-13 26l-13-26z", C.gold[0], 7) + f("M3 -48h7v73l-7 4z", C.gold[1]) + o("M-13 26h26l-13 26z", C.cream[0], 6)
  + f("M-5 42h10l-5 9z", INK) + o("M-13 -66q0-7 7-7h12q7 0 7 7v14h-26z", C.red[0], 7), 0, 0));
const octagon = "M62 12h68l48 48v68l-48 48H62l-48-48V60z";

const art = {
  "robot": robot("blue"), "robot-green": robot("teal"), "robot-orange": robot("orange"), "robot-purple": robot("purple"),
  "you": person(), "teacher-person": person({ shirt: "blue", hair: "#3b2a22", glasses: true, long: true }), "student": person({ shirt: "green", hair: "#6b4226", cap: "teal" }),
  "tooth": o("M96 46q-22-20-46-12q-30 10-26 50q3 26 13 44q5 46 21 46q14 0 18-36q4-20 20-20t20 20q4 36 18 36q16 0 21-46q10-18 13-44q4-40-26-50q-24-8-46 12z", C.white[0]) + f("M146 40q18 12 16 44q-3 26-13 44q-4 36-13 40q-2-30-6-52q22-34 16-76z", C.white[1]) + f("M52 48q-14 8-12 32q8-20 26-28q-6-6-14-4z", "#ffffff") + l("M80 56q16 12 32 0", C.white[1], 6),
  "pot": l("M66 44q-10-12 0-24M96 40q-10-12 0-24M126 44q-10-12 0-24", C.grey[0], 7) + o("M10 92h26v24H18q-8-2-8-24zM182 92h-26v24h18q8-2 8-24z", C.brown[0], 7) + o("M28 78h136v40q0 48-48 48H76q-48 0-48-48z", C.red[0]) + f("M140 84h18v34q0 38-34 43q18-24 16-77z", C.red[1], 'opacity=".7"')
    + o(oval(96, 78, 70, 17), C.orange[2], 7) + o(oval(72, 74, 13, 8), C.cream[0], 5) + o(oval(112, 79, 14, 8), C.green[2], 5) + o(oval(94, 68, 9, 5), C.red[2], 4) + f("M42 104q0 30 16 42q-6-22-4-40z", C.red[2]),
  "milk": o("M46 66l22-34h56l22 34v108q0 6-6 6H52q-6 0-6-6z", C.white[0]) + f("M118 70h22v104h-22z", C.white[1]) + o("M46 66h100v0l-22-34H68z", C.blue[0]) + o(box(62, 14, 68, 20, 6), C.blue[2], 7) + o("M46 96h100v46H46z", C.blue[0], 7) + f("M118 100h24v38h-24z", C.blue[1], 'opacity=".6"') + o("M82 106q10 14 10 20t-10 6t-10-6t10-20z", C.white[0], 5),
  "calendar": turn(-4, o(box(18, 30, 156, 146, 18), C.cream[0]) + f("M24 150h144v8q0 12-13 12H37q-13 0-13-12z", C.cream[1]) + o("M18 72V48q0-18 18-18h120q18 0 18 18v24z", C.red[0]) + f("M150 36h8q10 2 10 14v17h-18z", C.red[1])
    + l("M58 18v28M134 18v28", INK, 12) + l("M58 20v24M134 20v24", C.grey[2], 5)
    + [[44, 90], [84, 90], [124, 90], [44, 124], [84, 124]].map(([x, y]) => f(box(x, y, 24, 20, 5), "#cdb58d")).join("") + o(box(120, 118, 34, 32, 8), C.green[0], 6) + l("M128 134l7 7l12-14", "#fff", 6)),
  "envelope": turn(-5, o(box(12, 40, 168, 118, 14), C.cream[0]) + f("M18 140h156v2q0 10-12 10H30q-12 0-12-10z", C.cream[1]) + l("M18 150l58-52M174 150l-58-52", C.cream[1], 6) + o("M16 46l70 58q10 8 20 0l70-58q-5-6-12-6H28q-7 0-12 6z", C.cream[2], 7))
    + pencil(150, 122, .82, 32),
  "bell": l("M20 74q2-26 20-42M172 74q-2-26-20-42", C.orange[0], 9) + o(oval(96, 162, 18, 16), C.gold[1]) + o(oval(96, 24, 11), C.gold[0], 7)
    + o("M96 28q52 4 52 62q0 34 20 50q4 10-6 14H30q-10-4-6-14q20-16 20-50q0-58 52-62z", C.gold[0]) + f("M112 34q32 12 30 60q2 36 22 50q0 4-5 5h-37q8-60-10-115z", C.gold[1], 'opacity=".75"')
    + f("M74 46q-20 14-19 48q-1 10-5 20q10-2 12-20q0-30 12-48z", C.gold[2]) + l("M34 138h124", INK, 6),
  "stop": o(octagon, C.red[0]) + f("M130 17l43 43v66l-43 45q22-70 0-154z", C.red[1], 'opacity=".7"') + l("M65 24h62l40 40v60l-40 40H65l-40-40V64z", "#f3c0b4", 4)
    + o("M62 104V64q0-9 8-9t8 9V52q0-9 9-9t9 9v-4q0-9 9-9t9 9v10q0-9 8-9t8 9v58q0 38-32 38q-22 0-33-20L48 110q-4-9 4-12q6-2 10 6z", C.cream[0], 6) + l("M78 66v28M96 56v36M114 60v34", C.cream[1], 4),
  "shield": o("M96 10q36 22 74 24q4 100-74 148Q18 134 22 34q38-2 74-24z", C.teal[0]) + f("M96 16q34 20 69 23q2 92-69 137z", C.teal[1], 'opacity=".7"') + l("M58 94l28 28l50-56", INK, 24) + l("M58 94l28 28l50-56", C.cream[0], 13),
  "magnifier": o("M116 116l14-14l50 50q8 8 0 16l-2 2q-8 8-16 0z", C.orange[0]) + f("M134 128l40 40q8-4 5-12l-37-37z", C.orange[1]) + o(oval(78, 78, 64), C.grey[0]) + o(oval(78, 78, 46), "#a9d3ee", 7) + f("M46 76q2-28 30-32q8 0 12 3q-30 4-34 34q-8 4-8-5z", "#e6f5ff"),
  "package": o("M96 12l76 36v90l-76 42l-76-42V48z", C.brown[2]) + f("M96 86l71-34v83l-71 39z", C.brown[0]) + l("M20 48l76 38l76-38M96 86v92", INK, 7) + o("M58 30l76 37v28l-18 9V76L40 39z", C.gold[2], 6)
    + f("M34 120l28 15v14l-28-15z", C.cream[0]),
  "scales": l("M96 26v134", INK, 16) + l("M96 28v130", C.gold[0], 7) + o("M56 172q6-16 40-16t40 16z", C.gold[0]) + l("M28 50h136", INK, 17) + l("M29 50h134", C.gold[0], 8) + o(oval(96, 24, 12), C.gold[0], 7)
    + l("M34 54l-20 54M34 54l22 54M158 54l-22 54M158 54l20 54", INK, 5) + o("M6 108h58q-2 28-29 28T6 108z", C.teal[0], 7) + o("M128 108h58q-2 28-29 28t-29-28z", C.teal[0], 7) + f("M44 112h15q-3 18-18 20z", C.teal[1]) + f("M166 112h15q-3 18-18 20z", C.teal[1]),
  "tag": l("M52 52Q20 30 14 8", C.brown[0], 7) + turn(0, o("M34 40q0-8 8-8l58 2q6 0 10 4l66 66q8 8 0 16l-54 54q-8 8-16 0l-66-66q-4-4-4-10z", C.teal[0]) + f("M168 112l-53 54q-5 5-10 1l-10-10l63-62z", C.teal[1], 'opacity=".7"') + o(oval(62, 62, 12), C.cream[0], 7) + l("M92 102l30 30M108 88l28 28", C.cream[0], 8)),
  "forbidden": o(oval(96, 96, 84), C.red[0]) + f("M96 18a78 78 0 0 1 0 156q40-70 0-156z", C.red[1], 'opacity=".55"') + o(oval(96, 96, 54), C.cream[0], 7) + l("M58 58l76 76", INK, 34) + l("M56 56l80 80", C.red[0], 20) + l("M48 74q10-34 50-46", C.red[2], 6),
  "monitor": o("M76 136h40l6 34H70z", C.grey[0]) + o(box(48, 164, 96, 18, 8), C.grey[0]) + o(box(10, 16, 172, 124, 16), C.blue[1]) + o(box(24, 30, 144, 92, 8), "#a9d3ee", 7) + f("M30 36h70l-58 80H30z", "#d6ecfb", 'opacity=".8"')
    + o(box(42, 48, 54, 40, 5), C.cream[0], 6) + f(box(42, 48, 54, 12, 3), C.orange[0]) + o(box(84, 66, 66, 44, 5), C.white[0], 6) + f(box(87, 69, 60, 11, 2), C.green[0]) + l("M96 92h40M96 101h26", "#9aa6ae", 5),
  "sandbox": o("M14 98l82-34l82 34l-82 40z", C.sand[0]) + f("M34 98q30-22 62-24q34 4 60 24l-60 30z", C.sand[2], 'opacity=".7"') + o("M14 98l82 40v42L14 140z", C.brown[2]) + o("M178 98l-82 40v42l82-40z", C.brown[0])
    + turn(-8, o("M60 60h52l-7 46q-19 9-38 0z", C.red[0], 7) + f("M94 62h13l-6 41q-6 3-12 3z", C.red[1]) + o("M56 50h60v14H56z", C.red[2], 7) + l("M62 50q24-46 48 0", INK, 6), 86, 84)
    + turn(24, l("M138 34v54", INK, 14) + l("M138 36v50", C.gold[0], 6) + o("M124 82h28v14q-2 14-14 18q-12-4-14-18z", C.blue[0], 6) + o(box(124, 18, 28, 14, 6), C.gold[0], 6), 138, 74),
  "rules": page() + [66, 96, 126].map((y, i) => o(box(56, y - 8, 16, 16, 4), [C.blue, C.green, C.orange][i][0], 5) + l(`M84 ${y}h${i === 0 ? 44 : 52}`, "#7a8a8c", 7)).join("") + l("M62 40h36", INK, 8),
  "edit": page(26, 14, 112, 164) + l("M46 58h44M46 84h70M46 110h48", "#8b9a9b", 7) + pencil(134, 112, 1, 36),
  "ask": o("M96 20q78 2 78 62t-78 62q-12 0-24-3q-16 18-42 26q12-18 10-38Q18 110 18 82q0-60 78-62z", C.cream[0]) + f("M166 92q-6 42-70 46q-12 0-26-4q36 2 60-12t36-30z", C.cream[1]) + l("M76 66q2-18 21-18t21 17q0 12-12 18q-9 5-9 14", INK, 11) + f(oval(97, 116, 7), INK),
  "answer": o("M96 20q78 2 78 62t-78 62q-12 0-24-3q-16 18-42 26q12-18 10-38Q18 110 18 82q0-60 78-62z", "#b9daf2") + f("M166 92q-6 42-70 46q-12 0-26-4q36 2 60-12t36-30z", "#86b7dc") + l("M54 66h84M54 88h84M54 110h50", INK, 9),
  "weather": l("M70 8v16M22 30l11 11M118 30l-11 11M8 78h16", C.orange[0], 10) + o(oval(70, 78, 38), C.gold[0]) + f("M58 46q-26 8-26 34q6-18 30-24z", C.gold[2]) + o("M58 172q-32-2-32-32q2-28 34-28q12-34 48-34q40 2 44 40q32 0 32 28q-2 26-30 26z", C.cream[2]) + f("M34 150q6 16 26 17h94q22-2 25-20q-14 10-36 8H62q-18 2-28-5z", "#c3d4de"),
  "timer": o(box(84, 4, 24, 20, 6), C.grey[0]) + l("M150 40l14-14", INK, 16) + l("M150 40l13-13", C.grey[0], 7) + o(oval(96, 104, 78), C.orange[0]) + f("M96 32a72 72 0 0 1 0 144q44-60 0-144z", C.orange[1], 'opacity=".5"') + o(oval(96, 104, 56), C.cream[0], 7) + l("M80 84q16-14 28 0q6 14-12 20q20 4 14 20q-12 16-32 2", INK, 11),
  "fail": turn(5, o(box(28, 26, 136, 156, 18), C.red[0]) + f("M150 30q10 4 10 16v118q0 12-14 13h-14z", C.red[1], 'opacity=".55"') + o(box(44, 46, 104, 120, 8), C.cream[0], 7) + o("M66 34h12q2-20 18-20t18 20h12v20H66z", C.gold[0], 7) + l("M70 82l52 56M122 82l-52 56", INK, 25) + l("M70 82l52 56M122 82l-52 56", C.red[0], 13)),
  "sheet": o(box(14, 24, 164, 144, 14), C.white[0]) + o("M14 60V38q0-14 14-14h136q14 0 14 14v22z", C.green[0]) + f("M160 28q12 0 14 12v17h-22z", C.green[1]) + l("M18 96h156M18 130h156M64 62v104", "#b7ab94", 5) + f(box(26, 70, 28, 16, 3), "#d9cdb4") + f(box(26, 104, 28, 16, 3), "#d9cdb4") + f(box(26, 139, 28, 16, 3), "#d9cdb4")
    + o("M82 156v-32h20v32zM112 156v-52h20v52zM142 156V84h20v72z", C.orange[0], 6),
  "database": o("M26 44v106q0 28 70 28t70-28V44z", C.blue[0]) + f("M126 60h36v90q0 14-36 21z", C.blue[1], 'opacity=".6"') + l("M28 82q4 24 68 24t68-24M28 118q4 24 68 24t68-24", INK, 7) + o("M26 44q0-28 70-28t70 28t-70 28t-70-28z", C.blue[2]) + [66, 102, 138].map(y => f(oval(48, y + 22, 5), C.cream[0])).join(""),
  "chunks": [[14, 10, 78], [60, 72, 78], [106, 134, 52]].map(([y, , w], i) => turn([-3, 2, -2][i], o(box(26 + i * 10, y + 4, 130, 46, 8), [C.cream[0], C.cream[2], C.cream[0]][i], 7) + l(`M${44 + i * 10} ${y + 20}h${w}M${44 + i * 10} ${y + 35}h${w - 24}`, "#8b9a9b", 6), 96, y + 26)).join(""),
  "vector": o(box(12, 30, 168, 132, 20), "#24505c") + f("M18 142h156q0 14-14 14H32q-14 0-14-14z", "#17353f") + [[44, 66, C.gold[0]], [80, 98, C.orange[0]], [66, 128, C.gold[0]], [112, 62, C.teal[2]], [146, 84, C.teal[2]], [132, 124, C.blue[2]]].map(([x, y, c]) => o(oval(x, y, 11), c, 5)).join("") + l("M54 73l17 17M76 108l-6 9M122 67l14 11", "#cfe5e3", 4),
  "podium": o("M10 112h56v66H10z", C.grey[0]) + o("M126 128h56v50h-56z", C.orange[0]) + o("M66 74h60v104H66z", C.gold[0]) + f("M110 78h12v96h-12z", C.gold[1]) + l("M90 104l9-8v40", INK, 9) + l("M28 134q10-9 17 0q3 8-17 24h20", INK, 7) + l("M146 142h14l-8 9q12 1 8 12q-5 7-15 3", INK, 6)
    + o("M96 8l11 20l23 3l-17 16l4 22l-21-10l-21 10l4-22l-17-16l23-3z", C.gold[2], 7),
  "cite": page(26, 14, 118, 164) + l("M46 58h50M46 84h76M46 110h62", "#8b9a9b", 7) + o(box(86, 112, 92, 62, 14), C.blue[0]) + f("M160 116q13 2 14 12v30q-2 12-14 12z", C.blue[1], 'opacity=".6"') + l("M112 134q-8 4-8 12a7 7 0 1 0 1-3M142 134q-8 4-8 12a7 7 0 1 0 1-3", "#fff", 8),
  "compare": page(16, 14, 116, 160) + l("M36 56h46M36 80h72M36 104h72", "#8b9a9b", 7) + f("M33 73h64v14H33z", C.gold[0], 'opacity=".75"') + put(62, 62, .68, o("M116 116l14-14l50 50q8 8 0 16l-2 2q-8 8-16 0z", C.orange[0], 11) + o(oval(78, 78, 64), C.grey[0], 11) + o(oval(78, 78, 46), "#a9d3ee", 9) + f("M46 76q2-28 30-32q8 0 12 3q-30 4-34 34q-8 4-8-5z", "#e6f5ff")),
  "idcard": o(box(10, 34, 172, 124, 18), C.teal[0]) + f("M16 134h160v6q0 13-13 13H29q-13 0-13-13z", C.teal[1]) + o(box(28, 56, 56, 66, 8), C.cream[0], 7) + o(oval(56, 78, 12), C.skin[0], 5) + f("M36 118q2-20 20-21q18 1 20 21z", C.orange[0]) + l("M104 66h56M104 88h56M104 110h34", C.cream[0], 9),
  "cloud": o("M52 158q-38-2-38-38q2-34 40-34q12-48 60-46q46 4 50 48q30 4 30 36q-2 32-34 34z", C.blue[2]) + f("M20 134q8 20 32 21h108q26-2 30-26q-18 14-42 12H58q-24 2-38-7z", C.blue[0], 'opacity=".75"') + l("M96 144V92M76 110l20-20l20 20", INK, 20) + l("M96 143V93M76 111l20-20l20 20", C.cream[0], 10),
  "gear": o("M82 10h28l5 22l16 7l20-12l20 20l-12 20l7 16l22 5v28l-22 5l-7 16l12 20l-20 20l-20-12l-16 7l-5 22H82l-5-22l-16-7l-20 12l-20-20l12-20l-7-16l-22-5V88l22-5l7-16l-12-20l20-20l20 12l16-7z", C.grey[0], 8).replace('fill=', 'transform="translate(9.6 6) scale(.9)" fill=') + o(oval(96, 97, 30), C.cream[0], 7),
  "bolt": o("M112 8L40 106h42l-16 78l84-106h-46z", C.gold[0]),
  "cloud-down": o("M52 146q-38-2-38-38q2-34 40-34q12-48 60-46q46 4 50 48q30 4 30 36q-2 32-34 34z", C.blue[2]) + f("M20 122q8 20 32 21h108q26-2 30-26q-18 14-42 12H58q-24 2-38-7z", C.blue[0], 'opacity=".75"') + l("M96 92v78M74 150l22 22l22-22", INK, 21) + l("M96 93v76M75 150l21 21l21-21", C.gold[0], 11),
  "merge": o(box(14, 18, 164, 156, 20), "#24505c") + f("M20 152h152v4q0 13-13 13H33q-13 0-13-13z", "#17353f") + l("M46 60C94 60 84 96 118 96H140M46 132C94 132 84 96 118 96", C.cream[0], 11) + o(oval(46, 60, 14), C.blue[2], 6) + o(oval(46, 132, 14), C.orange[0], 6) + o("M128 72l30 24l-30 24z", C.gold[0], 6),
  "trash": o("M38 58h116l-10 112q-1 12-13 12H61q-12 0-13-12z", C.grey[0]) + f("M126 62h24l-10 106q-1 10-11 10h-12z", C.grey[1], 'opacity=".6"') + l("M74 82l5 76M96 82v76M118 82l-5 76", INK, 7) + o(box(26, 34, 140, 26, 10), C.red[0]) + o("M74 34q0-18 14-18h16q14 0 14 18z", C.red[2], 7),
};
const filter = `<filter id="grain" x="-6%" y="-6%" width="112%" height="112%"><feTurbulence type="fractalNoise" baseFrequency=".16 .22" numOctaves="3" seed="7" result="n"/><feColorMatrix in="n" values="0 0 0 0 .28  0 0 0 0 .18  0 0 0 0 .06  0 0 0 .62 -.27" result="d"/><feComposite in="d" in2="SourceAlpha" operator="in" result="g"/><feBlend in="SourceGraphic" in2="g" mode="multiply" result="m"/><feComposite in="m" in2="SourceAlpha" operator="in"/></filter>`;
module.exports = { art, filter };
