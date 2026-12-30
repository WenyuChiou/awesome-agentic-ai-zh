#!/usr/bin/env python3
"""Animate the existing artwork, with updated entry labels in the original layout.

SVGs reuse the original illustration, including clipped copies of its icons for
small, meaningful movements. Text and layout stay fixed. No external assets,
fonts, or JavaScript are loaded. --png decodes the unchanged art for printing.
"""
from __future__ import annotations

import argparse
import base64
import hashlib
from html import escape
import io
import json
from pathlib import Path
from statistics import median
import subprocess
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
# The last two-route artwork. Everything outside the route area is kept from it.
SOURCE_COMMIT = "46f80af72075f8eb9d2344879385a0792fe63800"
SVG_NS = "{http://www.w3.org/2000/svg}"
LOCALES = {
    "zh-TW": dict(suffix="", title="AI Agent 學習路徑", desc="先讀共用基礎 Stage 0–3：認識 Agent、語言模型、提示詞、工具與技能。再選一條路線。路線 A 用 Personal Agent，在手機或網頁就能做，A1 到 A4 是交代事情、連接與權限、做成 Skill、串成流程。路線 B 用 Coding Agent，B1 到 B4 是想清楚、守規則、接工具、串流程。路線 C 自己做 Agent，C1 到 C3 是工具與迴圈、記憶與 RAG、排流程。B 和 C 接著走同一段路：設邊界、調 Harness、跑 Loop。之後 B5 做完成，C4 上線。三條路線最後匯集到共用選修：操作網頁、結業專題。也可直接選角色。"),
    "en": dict(suffix=".en", title="AI Agent Learning Paths", desc="Start with the shared Stages 0–3: agents, language models, prompts, tools and skills. Then pick a track. Track A uses a personal agent on your phone or the web, from A1 to A4: hand over a task, connections and permissions, make a Skill, build a workflow. Track B uses a coding agent, from B1 to B4: plan it, keep the rules, connect tools, build a workflow. Track C builds your own agent, from C1 to C3: tools and the loop, memory and RAG, arrange the workflow. B and C then share one stretch: set boundaries, tune the harness, run the loop. After that, B5 finishes the tool and C4 goes live. All three tracks end at the shared optional stops: operate web pages and the capstone. You can also start by role."),
    "zh-Hans": dict(suffix=".zh-Hans", title="AI Agent 学习路径", desc="先读共用基础 Stage 0–3：认识 Agent、语言模型、提示词、工具与技能。再选一条路线。路线 A 用 Personal Agent，在手机或网页就能做，A1 到 A4 是交代事情、连接与权限、做成 Skill、串成流程。路线 B 用 Coding Agent，B1 到 B4 是想清楚、守规则、接工具、串流程。路线 C 自己做 Agent，C1 到 C3 是工具与循环、记忆与 RAG、排流程。B 和 C 接着走同一段路：设边界、调 Harness、跑 Loop。之后 B5 做完成，C4 上线。三条路线最后汇集到共用选修：操作网页、结业专题。也可直接选角色。"),
}
COLORS = {"common": "#626b79", "a": "#0668ff", "b": "#00965a", "c": "#ff8500", "hub": "#5820bd"}
# B and C walk the same stretch in the middle: limits, the harness and the loop.
ROUTES = {
    "a": ["a1", "a2", "a3", "a4", "s8"],
    "b": ["b1", "b2", "b3", "b4", "bc", "b5", "s8"],
    "c": ["c1", "c2", "c3", "bc", "c4", "s8"],
}
# One dot walks A, then B, then C. 16-18 seconds belongs to the role cards.
ROUTE_TIMES = {"a": (2, 6.4), "b": (6.4, 10.8), "c": (10.8, 16)}
GLOW = .6


def timeline():
    edges = []
    windows = {"base": [(0, 2)]}
    for route, stops in ROUTES.items():
        start, end = ROUTE_TIMES[route]
        step = (end - start - GLOW) / (len(stops) - 1 + .68)
        for index, stop in enumerate(stops):
            leave = round(start + index * step, 2)
            arrive = round(leave + step * .68, 2)
            name = f"{route}-entry" if index == 0 else f"{stops[index-1]}-{stop}"
            edges.append((name, route, leave, arrive))
            windows.setdefault(stop, []).append((arrive, round(arrive + GLOW, 2)))
    return edges, windows


EDGES, WINDOWS = timeline()

# The original illustration is 941 high. Its role cards and bottom strip move
# down on a taller canvas, so the three lanes and their labels can breathe.
WIDTH, HEIGHT = 1672, 1012
ROLE_DROP, STRIP_DROP = 43, 70


# Both big nodes are circles (x, y, width, height, radius). The shared stages are
# the start of every route, and the hub meets the original role lines on its right.
# strip: the part that is redrawn. wrench: centre-aligned square crop.
# roles: the line above the role cards, only where it needs redrawing.
def place(*, paper, right, wrench, subtitle, strip, top=738, roles=None):
    x, y, size = wrench
    return dict(paper=paper, base=(22, 368, 264, 264, 132), hub=(right - 216, 392, 216, 216, 108),
        wrench=(x, y + STRIP_DROP, size), subtitle=subtitle, roles=roles, strip=(36, top + STRIP_DROP, strip - 38, 896 - top))


PLACES = {
    "zh-TW": place(paper="#fefefe", right=1334, wrench=(454, 766, 98), strip=1155,
        # The original had a Simplified Chinese comma and a thinner line above the cards,
        # so the whole subtitle (replace=0) and that line are redrawn.
        subtitle=dict(x=139, y=237.5, size=34.7, replace=0, clear=(133, 204, 360, 42)),
        roles=dict(x=1524.5, y=193.5, size=28.6, clear=(1418, 164, 214, 38))),
    "zh-Hans": place(paper="#fefefe", right=1361, wrench=(475, 773, 92), strip=1155, top=746,
        subtitle=dict(x=131.5, y=242, size=33, replace=1, clear=(129, 210, 36, 38))),
    "en": place(paper="#fdfdfc", right=1348, wrench=(488, 761, 101), strip=1155,
        subtitle=dict(x=118, y=243, size=28, replace=0, clear=(116, 214, 392, 40))),
}


def spread(original, locale):
    """Move the original title, role cards and strip apart on the taller canvas."""
    from PIL import Image, ImageDraw

    place = PLACES[locale]
    hub = place["hub"][0] + place["hub"][2]
    with Image.open(io.BytesIO(original)) as image:
        source = image.convert("RGB")
    if source.size != (WIDTH, 941):
        raise ValueError("Original canvas changed")
    canvas = Image.new("RGB", (WIDTH, HEIGHT), place["paper"])
    for box, drop in (((2, 2, hub, 262), 0), ((hub, 100, WIDTH - 2, 716), ROLE_DROP), ((20, 720, WIDTH - 20, 916), STRIP_DROP)):
        canvas.paste(source.crop(box), (box[0], box[1] + drop))
    # Remove the soft edge of the old hub, but keep the line that leaves it.
    draw, middle = ImageDraw.Draw(canvas), place["hub"][1] + place["hub"][3] // 2
    for top, bottom in ((250, middle - 7), (middle + 7, 716 + ROLE_DROP)):
        draw.rectangle((hub, top, hub + 9, bottom), fill=place["paper"])
    draw.rectangle((0, 0, WIDTH - 1, HEIGHT - 1), outline="#bdc0c4")
    buffer = io.BytesIO()
    canvas.save(buffer, format="PNG")
    return buffer.getvalue()


LANES = {"a": 330, "b": 500, "c": 670}
BOX = 62


def geometry(locale):
    """Return every node and path once, for both the printed art and the motion."""
    place = PLACES[locale]
    bx, by, bw, bh, _ = place["base"]
    fx, fy = bx + bw, by + bh // 2
    hx, hy, hw, hh, hr = place["hub"]
    half, first, last = BOX // 2, 392, hx - 86
    nodes = {"base": place["base"]}

    def station(name, x, lane):
        nodes[name] = (round(x) - half, LANES[lane] - half, BOX, BOX, 15)

    # The shared stretch sits between lanes B and C, before each route's last stop.
    middle, radius = last - 164, 106
    nodes["bc"] = (middle - radius, (LANES["b"] + LANES["c"]) // 2 - radius, 2 * radius, 2 * radius, radius)
    for lane, stops in ROUTES.items():
        own = stops[:-1]
        before = own[:own.index("bc")] if "bc" in own else own
        end = last if before == own else middle - 174
        for index, name in enumerate(before):
            station(name, first + (end - first) * index / (len(before) - 1), lane)
        if before != own:
            station(own[-1], last, lane)
    nodes["s8"] = place["hub"]

    enter = first - half - 9  # Leave room for the arrowhead.
    turn = fx + 30
    paths = {
        "a-entry": f"M{fx} {fy}H{turn-18}Q{turn} {fy} {turn} {fy-18}V{LANES['a']+20}Q{turn} {LANES['a']} {turn+20} {LANES['a']}H{enter}",
        "b-entry": f"M{fx} {fy}H{enter}",
        "c-entry": f"M{fx} {fy}H{turn-18}Q{turn} {fy} {turn} {fy+18}V{LANES['c']-20}Q{turn} {LANES['c']} {turn+20} {LANES['c']}H{enter}",
    }
    # All three routes meet at the hub: A from above, B straight, C from below.
    cx, cy = hx + hr, hy + hr
    bend = hx + 32
    rim = round((hr ** 2 - (cx - bend) ** 2) ** .5)
    for route, stops in ROUTES.items():
        y = LANES[route]
        for before, after in zip(stops, stops[1:]):
            x = nodes[before][0] + nodes[before][2]
            # Lanes B and C cross the shared circle above and below its centre.
            chord = round((radius ** 2 - (y - nodes["bc"][1] - radius) ** 2) ** .5) if "bc" in (before, after) else 0
            if before == "bc":
                x = middle + chord
            if after == "bc":
                paths[f"{before}-bc"] = f"M{x} {y}H{middle-chord-14}"
                continue
            if after == "s8" and route != "b":
                down = 1 if route == "a" else -1
                paths[f"{before}-s8"] = f"M{x} {y}H{bend-26}Q{bend} {y} {bend} {y+26*down}V{cy-down*(rim+9)}"
            elif after == "s8":
                edge = cx - round((hr ** 2 - (cy - y) ** 2) ** .5)
                paths[f"{before}-s8"] = f"M{x} {y}H{edge-9}"
            else:
                paths[f"{before}-{after}"] = f"M{x} {y}H{nodes[after][0]-9}"
    return nodes, {name: paths[name] for name, *_ in EDGES}


# Course icons beside each line inside the two big circles: size, first row and step.
CIRCLES = {
    "base": dict(icons=["setup", "model", "prompt", "tools"], left=-82, top=-28, step=37, size=33, text=20.5, title=26),
    "bc": dict(icons=["key", "developer", "workflow"], left=-72, top=-18, step=38, size=32, text=19.5, title=23),
    "hub": dict(icons=["interface", "goal"], left=-74, top=-8, step=50, size=40, text=21, title=27),
}
STATIONS = {
    "a1": "prompt", "a2": "key", "a3": "reading", "a4": "workflow",
    "b1": "knowledge-worker", "b2": "reading", "b3": "integrate", "b4": "terminal", "b5": "check",
    "c1": "tools", "c2": "memory", "c3": "branches", "c4": "launch",
}


def circle_icons(locale):
    """Return each icon with its centre, for the art and for its small movement."""
    found = {}
    for node, spec in CIRCLES.items():
        x, y, _, _, r = geometry(locale)[0]["s8" if node == "hub" else node]
        for index, icon in enumerate(spec["icons"]):
            found[f"{node}-{icon}"] = (x + r + spec["left"] + spec["size"] // 2, y + r + spec["top"] + index * spec["step"])
    return found


def card_boxes(locale):
    """Three equal sections in the bottom strip, one for each route."""
    x, y, width, height = PLACES[locale]["strip"]
    return {route: (round(x + width * index / 3), y, round(width / 3), height) for index, route in enumerate(ROUTES)}


BADGE, BADGE_X = 45, 65  # Round route icons in the strip: radius, and centre from the left of the section.


# Pin the compressed artwork payloads independently of overlay generation.
ART_QUALITY = 92
ART_HASHES = {
    "zh-TW": "9591ced9a2e970db9da88820099a6948175eb98a35d7768c2dbeda771e5e41c4",
    "en": "89dfea0783838574129211eca3be96ff4fca34ce94e96fcdaf10d52a3bc8dc12",
    "zh-Hans": "8992e8cc0bfe921c8c056cb7a860261d3645b42ac691998638dc40dc0723daeb",
}


def during(name, *, before=.05, length=.9):
    """Play an icon as the dot reaches its stop."""
    return [(round(start - before, 2), round(start - before + length, 2)) for start, _ in WINDOWS[name]]


# Animate the printed pixels, not replacement emoji or a different icon set.
# Windows are shared across languages; 16–18 seconds stays completely still.
ICON_MOTION = {
    "base-setup": ("lift", [(0.1, .7)]),
    "base-model": ("turn", [(0.5, 1.1)]),
    "base-prompt": ("check", [(0.9, 1.5)]),
    "base-tools": ("turn", [(1.3, 1.9)]),
    "card-a": ("lift", [(2.1, 3), (4.2, 5.1)]),
    "card-b": ("type", [(6.5, 7.4), (8.6, 9.5)]),
    "card-c": ("turn", [(10.9, 11.8), (13.2, 14.1)]),
    **{f"stop-{name}": ("check", during(name)) for name in STATIONS},
    "bc-key": ("turn", during("bc")),
    "bc-developer": ("check", during("bc")),
    "bc-workflow": ("cycle", during("bc")),
    "hub-interface": ("check", [(start, round(start + .6, 2)) for start, _ in WINDOWS["s8"]]),
    "hub-goal": ("check", [(start, round(start + .6, 2)) for start, _ in WINDOWS["s8"]]),
    "research": ("experiment", [(15.25, 15.95)]),
    "developer": ("check", [(15.25, 15.95)]),
    "teacher": ("turn", [(15.25, 15.95)]),
    "knowledge": ("grow", [(15.25, 15.95)]),
    "everyday": ("lift", [(15.25, 15.95)]),
}
# x, y, width, height, with a small paper margin. Typing crops contain only
# the terminal cursor or the three dots inside the chat bubble.
FIXED_ICONS = {
    "zh-TW": {"research": (1435,217,46,54),
        "developer": (1432,320,51,51), "teacher": (1432,424,53,45), "knowledge": (1432,524,46,45),
        "everyday": (1432,623,52,44)},
    "en": {"research": (1443,207,38,48),
        "developer": (1440,304,44,47), "teacher": (1440,400,45,42), "knowledge": (1441,501,42,50),
        "everyday": (1438,607,49,51)},
    "zh-Hans": {"research": (1457,214,41,49),
        "developer": (1457,317,44,45), "teacher": (1456,421,46,43), "knowledge": (1456,523,44,45),
        "everyday": (1455,623,48,44)},
}


def icon_boxes(locale):
    boxes = {name: (x, y + ROLE_DROP, w, h) for name, (x, y, w, h) in FIXED_ICONS[locale].items()}
    for route, (x, y, _, h) in card_boxes(locale).items():
        cx, cy = x + BADGE_X, y + h // 2
        boxes[f"card-{route}"] = {"a": (cx-17, cy-25, 34, 50), "b": (cx-3, cy+4, 26, 14), "c": (cx-47, cy-47, 94, 94)}[route]
    for name, (cx, cy) in circle_icons(locale).items():
        # Crop only the icon, so its movement never cuts the circle outline.
        half = CIRCLES[name.partition("-")[0]]["size"] // 2 + 1
        boxes[name] = (cx-half, cy-half, 2*half, 2*half)
    nodes, _ = geometry(locale)
    for name in STATIONS:
        x, y, w, h, _ = nodes[name]
        boxes[f"stop-{name}"] = (x + w//2 - 23, y + h//2 - 18, 46, 46)
    return [boxes[name] for name in ICON_MOTION]


POSES = {
    "lift": [(0, "translateY(0px)"), (.4, "translateY(-4px)"), (1, "translateY(0px)")],
    "type": [(0, "translateX(0px)"), (.3, "translateX(4px)"), (.7, "translateX(4px)"), (1, "translateX(0px)")],
    "turn": [(0, "rotate(0deg)"), (.3, "rotate(-10deg)"), (.7, "rotate(8deg)"), (1, "rotate(0deg)")],
    "cycle": [(0, "rotate(0deg)"), (1, "rotate(360deg)")],
    "check": [(0, "scale(1)"), (.4, "scale(1.055)"), (1, "scale(1)")],
    "experiment": [(0, "rotate(0deg)"), (.3, "rotate(-7deg)"), (.7, "rotate(7deg)"), (1, "rotate(0deg)")],
    "grow": [(0, "scaleY(1)"), (.25, "scaleY(.75)"), (.75, "scaleY(1.04)"), (1, "scaleY(1)")],
}


def icon_css():
    css = [".icon-layer{opacity:0;pointer-events:none}.icon-motion{transform-origin:0 0}"]
    for name, (motion, windows) in ICON_MOTION.items():
        css.append(f'.icon-layer-{name}{{animation:show-icon-{name} 18s linear infinite}}')
        easing = "linear" if motion == "cycle" else "cubic-bezier(.25,1,.5,1)"
        css.append(f'.icon-motion-{name}{{animation:move-icon-{name} 18s {easing} infinite}}')
        visibility = ['0%,100%{opacity:0}']
        movement = ['0%,100%{transform:none;opacity:1}']
        for start, end in windows:
            visibility.extend([f'{percent(start-.002)}{{opacity:0}}', f'{percent(start)}{{opacity:1}}',
                               f'{percent(end)}{{opacity:1}}', f'{percent(end+.002)}{{opacity:0}}'])
            for progress, transform in POSES[motion]:
                opacity = ".3" if motion == "type" and progress == .3 else "1"
                movement.append(f'{percent(start+(end-start)*progress)}{{transform:{transform};opacity:{opacity}}}')
        css.append(f'@keyframes show-icon-{name}{{{"".join(visibility)}}}')
        css.append(f'@keyframes move-icon-{name}{{{"".join(movement)}}}')
    return "\n".join(css)


def icon_layers(locale, art):
    """Cover only an active icon, then move a clipped reuse of its exact pixels.

    At rest the entire layer disappears: the original image is untouched. A
    corner-sampled backing prevents a second, stationary icon showing beneath
    the moving copy. No new image payload, symbol library, or text is added.
    """
    from PIL import Image

    with Image.open(io.BytesIO(art)) as source:
        source = source.convert("RGB")
        parts = []
        for (name, (motion, _)), (x, y, w, h) in zip(ICON_MOTION.items(), icon_boxes(locale), strict=True):
            corners = [source.getpixel(point) for point in [(x,y),(x+w-1,y),(x,y+h-1),(x+w-1,y+h-1)]]
            backing = '#'+''.join(f'{int(median(channel)):02x}' for channel in zip(*corners))
            cx, cy = x+w/2, y+h if motion == "grow" else y+h/2
            parts.append(f'<g id="icon-{name}" class="icon-layer icon-layer-{name}" aria-hidden="true" data-motion="{motion}">'
                f'<defs><clipPath id="clip-icon-{name}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs>'
                f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{backing}"/>'
                f'<g transform="translate({cx} {cy})"><g class="icon-motion icon-motion-{name}">'
                f'<g transform="translate({-cx} {-cy})" clip-path="url(#clip-icon-{name})"><use href="#original-art"/></g>'
                '</g></g></g>')
    return "\n".join(parts)


def percent(seconds):
    return f"{seconds / 18 * 100:.4f}%"


# Label centre and card bounds in each of the original banner layouts.
ROLE_CARDS = {
    "zh-TW": (1524, 1419, 211, [(205, 78), (307, 78), (409, 77), (509, 77), (607, 77)]),
    "zh-Hans": (1540, 1444, 193, [(196, 78), (299, 78), (404, 76), (508, 76), (609, 76)]),
    "en": (1537, 1431, 212, [(194, 74), (292, 71), (387, 72), (483, 86), (593, 82)]),
}


def role_highlights(locale):
    centre, x, width, boxes = ROLE_CARDS[locale]
    colours = ("#0462f1", "#00a965", "#ef3662", "#782ccc", "#f98a17")
    for (y, height), colour in zip(boxes, colours, strict=True):
        yield (f'<rect class="role-tint" opacity="0" x="{x}" y="{y + ROLE_DROP}" width="{width}" '
               f'height="{height}" rx="14" fill="{colour}"/>')
    yield (f'<rect class="role-line" x="{centre-34}" y="{171 + ROLE_DROP}" width="68" height="4" rx="2" '
           'fill="#0f66b3" opacity=".46"/>')


def animation_css(locale):
    css = [".dot,.halo{opacity:0}.dot{offset-rotate:0deg}"]
    _, paths = geometry(locale)
    for name, route, start, end in EDGES:
        path = paths[name]
        css.append(f'.dot-{name}{{offset-path:path("{path}");animation:travel-{name} 18s linear infinite}}')
        css.append(f'@keyframes travel-{name}{{0%,{percent(start-.001)}{{opacity:0;offset-distance:0%}}'
                   f'{percent(start)}{{opacity:1;offset-distance:0%}}'
                   f'{percent(end)}{{opacity:1;offset-distance:100%}}'
                   f'{percent(end+.001)},100%{{opacity:0;offset-distance:100%}}}}')
    for name, windows in WINDOWS.items():
        css.append(f'.halo-{name}{{animation:light-{name} 18s linear infinite}}')
        frames = ['0%,100%{opacity:0}']
        # Trace the existing border as the route dot arrives. Reset only
        # while invisible, including the second visit to a shared station.
        for start, end in windows:
            frames.extend([f'{percent(start)}{{opacity:0;stroke-dashoffset:1}}',
                           f'{percent(start+.12)}{{opacity:.8}}',
                           f'{percent(end-.12)}{{opacity:.8;stroke-dashoffset:0}}',
                           f'{percent(end)}{{opacity:0;stroke-dashoffset:0}}'])
        css.append(f'@keyframes light-{name}{{{"".join(frames)}}}')
    css.append(icon_css())
    # All five are alternatives. Only the end of the tour accents them together.
    css.extend([
        '.role-tint{animation:roles 18s ease-in-out infinite}',
        '@keyframes roles{0%,85%,97%,100%{opacity:0}89%,93%{opacity:.095}}',
        '.role-line{transform-box:fill-box;transform-origin:center;animation:underline 18s ease-in-out infinite}',
        '@keyframes underline{0%,85%,97%,100%{transform:scaleX(1);opacity:.46}89%,93%{transform:scaleX(2.2);opacity:1}}',
        '@media(prefers-reduced-motion:reduce){.role-tint,.role-line{animation:none!important}}',
    ])
    css.append('@media(prefers-reduced-motion:reduce){.dot,.halo,.icon-layer,.icon-motion{animation:none!important}.dot,.halo,.icon-layer{opacity:0!important}}')
    return "\n".join(css)


def read_art(locale):
    path = ROOT / f'resources/diagrams/banner{LOCALES[locale]["suffix"]}.svg'
    tree = ET.fromstring(path.read_text(encoding="utf-8"))
    image = tree.find(SVG_NS + "image")
    if image is None:
        raise ValueError("Missing original artwork; use --import-original once")
    header, payload = image.attrib["href"].split(",", 1)
    if header != "data:image/webp;base64":
        raise ValueError("Only the pinned embedded original WebP artwork is supported")
    data = base64.b64decode(payload, validate=True)
    if hashlib.sha256(data).hexdigest() != ART_HASHES[locale]:
        raise ValueError(f"Original artwork changed unexpectedly: {locale}")
    return data


def course_icon(name):
    data = (ROOT / f"resources/ui/course/{name}.webp").read_bytes()
    return "data:image/webp;base64," + base64.b64encode(data).decode("ascii")


def import_original(locale):
    from PIL import Image

    relative = f'resources/diagrams/banner{LOCALES[locale]["suffix"]}.png'
    original = subprocess.check_output(["git", "show", f"{SOURCE_COMMIT}:{relative}"], cwd=ROOT)
    place = PLACES[locale]
    nodes, paths = geometry(locale)
    drawing = {
        "nodes": nodes,
        "paths": [(name, route, paths[name]) for name, route, *_ in EDGES],
        "cards": {"boxes": card_boxes(locale), "wrench": place["wrench"], "badge": BADGE, "center": BADGE_X},
        # The three general tips and part of the subtitle are being replaced.
        "clear": [(*box, place["paper"]) for box in
                  (place["strip"], *(place[name]["clear"] for name in ("subtitle", "roles") if place[name]))],
        "size": (WIDTH, HEIGHT),
        "subtitle": place["subtitle"],
        "roles": place["roles"],
        "circles": {name: {**spec, "icons": [course_icon(icon) for icon in spec["icons"]]} for name, spec in CIRCLES.items()},
        "stations": {name: course_icon(icon) for name, icon in STATIONS.items()},
    }
    labelled = subprocess.check_output(
        ["node", ROOT / "scripts/roadmap-labels.cjs", locale],
        input=json.dumps({"art": base64.b64encode(spread(original, locale)).decode("ascii"), "geometry": drawing}).encode(),
    )
    with Image.open(io.BytesIO(labelled)) as image:
        if image.size != (WIDTH, HEIGHT):
            raise ValueError("Unexpected canvas")
        buffer = io.BytesIO()
        # High-quality compression preserves the artwork, not pixel identity.
        image.save(buffer, format="WEBP", quality=ART_QUALITY, method=6)
    return buffer.getvalue()


def build_svg(locale, art=None):
    art = read_art(locale) if art is None else art
    t = LOCALES[locale]
    encoded = base64.b64encode(art).decode("ascii")
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}" lang="{locale}" role="img" aria-labelledby="title desc">',
        f'<title id="title">{escape(t["title"])}</title><desc id="desc">{escape(t["desc"])}</desc>',
        f'<metadata>Original artwork: {SOURCE_COMMIT}; WebP quality {ART_QUALITY}; labels from roadmap-labels.cjs.</metadata>',
        f'<style>{animation_css(locale)}</style>',
        f'<image id="original-art" width="{WIDTH}" height="{HEIGHT}" href="data:image/webp;base64,{encoded}"/>',
        icon_layers(locale, art)]
    nodes, paths = geometry(locale)
    for name in WINDOWS:
        x, y, w, h, radius = nodes[name]
        route = "common" if name in ("base", "bc") else "hub" if name=="s8" else next(key for key, stops in ROUTES.items() if name in stops)
        parts.append(f'<rect id="node-{name}" pathLength="1" stroke-dasharray="1" class="halo halo-{name}" x="{x-3}" y="{y-3}" width="{w+6}" height="{h+6}" rx="{radius+3}" fill="none" stroke="{COLORS[route]}" stroke-width="3"/>')
    for name, route, *_ in EDGES:
        path = paths[name]
        parts.append(f'<path id="edge-{name}" d="{path}" fill="none" stroke="none"/>')
        parts.append(f'<circle class="dot dot-{name}" r="6" fill="{COLORS[route]}" stroke="#ffffff" stroke-width="2"/>')
    parts.extend(role_highlights(locale))
    parts.append('</svg>')
    return "\n".join(parts)+"\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--locale", choices=LOCALES)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--png", action="store_true", help="Export static PNG from the same embedded artwork (Pillow)")
    parser.add_argument("--import-original", action="store_true", help="Import artwork from the pinned pre-experiment commit")
    args = parser.parse_args()
    if args.check and (args.png or args.import_original):
        parser.error("--check is read-only")
    for locale in [args.locale] if args.locale else LOCALES:
        target=ROOT/f'resources/diagrams/banner{LOCALES[locale]["suffix"]}.svg'
        art=import_original(locale) if args.import_original else read_art(locale)
        expected=build_svg(locale,art)
        if args.check:
            if target.read_text(encoding="utf-8") != expected:
                raise SystemExit(f"Regenerate {target.name}")
        else:
            target.write_text(expected,encoding="utf-8",newline="\n")
        if args.png:
            from PIL import Image

            with Image.open(io.BytesIO(art)) as image:
                image.save(target.with_suffix(".png"),format="PNG",optimize=True)
        print(locale,hashlib.sha256(art).hexdigest(),"checked" if args.check else "generated")


if __name__=="__main__":
    main()
