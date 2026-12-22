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
    "zh-TW": dict(suffix="", title="AI Agent 學習路徑", desc="先讀共用基礎 Stage 0–3，再選一條路線。路線 A 用手機或網頁直接用助手，A1 到 A4 是交代事情、連接與權限、做成 Skill、串成流程。路線 B 用 Coding agent 開發，B1 到 B5 是改檔案、改程式、存規則、接工具、團隊協作。路線 C 自己建一套 Agentic Workflow，C1 到 C4 是用工具、排流程、找資料、做測試，C5 選修。三條路線都可以選修操作介面。也可直接選角色。"),
    "en": dict(suffix=".en", title="AI Agent Learning Paths", desc="Start with the shared Stages 0–2, then pick a track. Track A uses an agent on your phone or the web in four stops: hand off a task, set access, save a habit, schedule and stop. Track B edits files with a coding agent: B1, B2, Stage 5, B3. Track C builds your own agentic workflow: 3, 4, 6, 7, with 7.5 optional. Stage 8 is optional on every track. You can also start by role."),
    "zh-Hans": dict(suffix=".zh-Hans", title="AI Agent 学习路径", desc="先读共用基础 Stage 0–2，再选一条路线。路线 A 用手机或网页直接用助手，四站是交代事情、管好权限、记住习惯、定时与停止。路线 B 用 Coding agent 改文件，顺序是 B1、B2、Stage 5、B3。路线 C 自己建一套 Agentic Workflow，顺序是 3、4、6、7，7.5 选修。三条路线都可以选修 Stage 8。也可直接选角色。"),
}
COLORS = {"common": "#626b79", "a": "#0668ff", "b": "#00965a", "c": "#ff8500", "hub": "#5820bd"}
ROUTES = {
    "a": ["a1", "a2", "a3", "a4", "s8"],
    "b": ["b1", "b2", "b3", "b4", "b5", "s8"],
    "c": ["c1", "c2", "c3", "c4", "c5", "s8"],
}
# One dot walks A, then B, then C. 16-18 seconds belongs to the role cards.
ROUTE_TIMES = {"a": (2, 6.4), "b": (6.4, 10.8), "c": (10.8, 16)}
GLOW = .6


def timeline():
    edges = [("foundation", "common", 1.1, 2)]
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

# What stays in the original illustration, and where the route area may be redrawn.
# base/hub: x, y, width, height, corner radius. wrench: centre-aligned square crop.
PLACES = {
    "zh-TW": dict(paper="#fefefe", base=(39, 343, 159, 144, 15), arrow="M210 398H280", fork=(285, 398),
        hub=(1102, 362, 228, 253, 22), cards=(27, 281), wrench=(36, 631, 49),
        subtitle=dict(x=135.5, y=236, size=33, replace=1, clear=(133, 204, 36, 38)),
        shared=dict(x=1254, y=487, clear=(1186, 463, 134, 36), fill="#f9f8ff"),
        foundation=dict(x=118.5, y=431, size=23, text="Stage 0–3", clear=(50, 409, 136, 30))),
    "zh-Hans": dict(paper="#fefefe", base=(32, 353, 159, 153, 16), arrow="M208 412H285", fork=(289, 412),
        hub=(1165, 371, 192, 241, 22), cards=(27, 281), wrench=(38, 645, 49),
        subtitle=dict(x=131.5, y=242, size=33, replace=1, clear=(129, 210, 36, 38)),
        shared=dict(x=1293, y=494, clear=(1240, 470, 108, 34), fill="#fefefe")),
    "en": dict(paper="#fdfdfc", base=(25, 352, 171, 147, 15), arrow="M209 411H285", fork=(288, 411),
        hub=(1151, 361, 193, 252, 22), cards=(24, 284), wrench=(35, 641, 49),
        subtitle=dict(x=118, y=244, size=30, replace=0, clear=(116, 214, 392, 40)),
        shared=dict(x=1274, y=489, clear=(1212, 467, 124, 32), fill="#fefefe")),
}
LANES = {"a": 306, "b": 446, "c": 586}
BOX = 64


def geometry(locale):
    """Return every node and path once, for both the printed art and the motion."""
    place = PLACES[locale]
    fx, fy = place["fork"]
    hx, hy, hw, hh, _ = place["hub"]
    half, first, last = BOX // 2, 414, hx - 84
    nodes = {"base": place["base"]}

    def station(name, x, lane):
        nodes[name] = (x - half, LANES[lane] - half, BOX, BOX, 15)

    for lane, stops in ROUTES.items():
        for index, name in enumerate(stops[:-1]):
            station(name, round(first + (last - first) * index / (len(stops) - 2)), lane)
    nodes["s8"] = place["hub"]

    enter = first - half - 9  # Leave room for the arrowhead.
    paths = {
        "foundation": place["arrow"],
        "a-entry": f"M{fx} {fy}H{fx+12}Q{fx+30} {fy} {fx+30} {fy-18}V{LANES['a']+20}Q{fx+30} {LANES['a']} {fx+50} {LANES['a']}H{enter}",
        "b-entry": f"M{fx} {fy}H{fx+38}Q{fx+56} {fy} {fx+56} {fy+18}V{LANES['b']-18}Q{fx+56} {LANES['b']} {fx+72} {LANES['b']}H{enter}",
        "c-entry": f"M{fx} {fy}H{fx+16}Q{fx+34} {fy} {fx+34} {fy+18}V{LANES['c']-20}Q{fx+34} {LANES['c']} {fx+54} {LANES['c']}H{enter}",
    }
    for route, stops in ROUTES.items():
        y = LANES[route]
        for before, after in zip(stops, stops[1:]):
            x = nodes[before][0] + nodes[before][2]
            if (before, after) == ("a4", "s8"):  # Route A enters the shared stop from above.
                paths["a4-s8"] = f"M{x} {y}H{hx-4}Q{hx+22} {y} {hx+26} {hy-10}"
            else:
                paths[f"{before}-{after}"] = f"M{x} {y}H{nodes[after][0]-9-(after == 's8')}"
    return nodes, {name: paths[name] for name, *_ in EDGES}


def card_boxes(locale):
    x, width = PLACES[locale]["cards"]
    return {route: (x, 500 + index * 75, width, 66) for index, route in enumerate(ROUTES)}


# Pin the compressed artwork payloads independently of overlay generation.
ART_QUALITY = 92
ART_HASHES = {
    "zh-TW": "7c039fe07f8de5560e9e85991642c37dc7f2baa473a5ee1240f09cfd7d87b40c",
    "en": "",
    "zh-Hans": "",
}


def during(name, *, before=.05, length=.9):
    """Play an icon as the dot reaches its stop."""
    return [(round(start - before, 2), round(start - before + length, 2)) for start, _ in WINDOWS[name]]


# Animate the printed pixels, not replacement emoji or a different icon set.
# Windows are shared across languages; 16–18 seconds stays completely still.
ICON_MOTION = {
    "foundation": ("lift", [(0.15, 1.1)]),
    "card-a": ("lift", [(2.1, 3), (4.2, 5.1)]),
    "card-b": ("type", [(6.5, 7.4), (8.6, 9.5)]),
    "card-c": ("turn", [(10.9, 11.8), (13.2, 14.1)]),
    "stop-a1": ("check", during("a1")),
    "stop-a2": ("check", during("a2")),
    "stop-a3": ("check", during("a3")),
    "stop-a4": ("check", during("a4")),
    "tip-goal": ("type", [(2.1, 3), (6.5, 7.4), (10.9, 11.8)]),
    "tip-step": ("turn", [(3.6, 4.5), (8.1, 9), (12.6, 13.5)]),
    "tip-check": ("check", [(5.75, 6.4), (10.15, 10.8), (15.3, 15.95)]),
    "hub8": ("cycle", [(start, round(start + .6, 2)) for start, _ in WINDOWS["s8"]]),
    "research": ("experiment", [(15.25, 15.95)]),
    "developer": ("check", [(15.25, 15.95)]),
    "teacher": ("turn", [(15.25, 15.95)]),
    "knowledge": ("grow", [(15.25, 15.95)]),
    "everyday": ("lift", [(15.25, 15.95)]),
}
# x, y, width, height, with a small paper margin. Typing crops contain only
# the terminal cursor or the three dots inside the chat bubble.
FIXED_ICONS = {
    "zh-TW": {"foundation": (93,361,44,41), "tip-goal": (89,805,36,14), "tip-step": (454,766,98,96),
        "tip-check": (851,766,79,99), "hub8": (1146,462,37,35), "research": (1435,217,46,54),
        "developer": (1432,320,51,51), "teacher": (1432,424,53,45), "knowledge": (1432,524,46,45),
        "everyday": (1432,623,52,44)},
    "en": {"foundation": (89,369,42,44), "tip-goal": (91,805,36,14), "tip-step": (488,761,101,107),
        "tip-check": (854,762,99,107), "hub8": (1171,465,35,34), "research": (1443,207,38,48),
        "developer": (1440,304,44,47), "teacher": (1440,400,45,42), "knowledge": (1441,501,42,50),
        "everyday": (1438,607,49,51)},
    "zh-Hans": {"foundation": (87,371,49,43), "tip-goal": (94,811,36,14), "tip-step": (475,773,91,94),
        "tip-check": (869,773,76,95), "hub8": (1201,470,34,32), "research": (1457,214,41,49),
        "developer": (1457,317,44,45), "teacher": (1456,421,46,43), "knowledge": (1456,523,44,45),
        "everyday": (1455,623,48,44)},
}


def icon_boxes(locale):
    boxes = dict(FIXED_ICONS[locale])
    for route, (x, y, _, h) in card_boxes(locale).items():
        cx, cy = x + 36, y + h // 2
        boxes[f"card-{route}"] = {"a": (cx-8, cy-13, 16, 26), "b": (cx-2, cy+1, 12, 8), "c": (cx-24, cy-24, 48, 48)}[route]
    nodes, _ = geometry(locale)
    for name in ROUTES["a"][:-1]:
        x, y, w, h, _ = nodes[name]
        boxes[f"stop-{name}"] = (x + w//2 - 22, y + h//2 - 22, 44, 44)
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
        yield (f'<rect class="role-tint" opacity="0" x="{x}" y="{y}" width="{width}" '
               f'height="{height}" rx="14" fill="{colour}"/>')
    yield (f'<rect class="role-line" x="{centre-34}" y="171" width="68" height="4" rx="2" '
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


def import_original(locale):
    from PIL import Image

    relative = f'resources/diagrams/banner{LOCALES[locale]["suffix"]}.png'
    original = subprocess.check_output(["git", "show", f"{SOURCE_COMMIT}:{relative}"], cwd=ROOT)
    place = PLACES[locale]
    nodes, paths = geometry(locale)
    fx, hx = place["fork"][0] + 1, place["hub"][0] - 2
    cx, cw = place["cards"]
    drawing = {
        "nodes": nodes,
        "paths": [(name, route, paths[name]) for name, route, *_ in EDGES if route != "common"],
        "cards": {"boxes": card_boxes(locale), "wrench": place["wrench"]},
        # The two-route lines, stations, captions and cards that are being replaced.
        "clear": [(*box, place["paper"]) for box in (
            (fx, 270, hx - fx, 148), (fx + 25, 410, hx - fx - 25, 316),
            (cx - 5, 496, cw + 8, 228), place["subtitle"]["clear"])]
            + [(*place["shared"]["clear"], place["shared"]["fill"]), (1160, 384, 112, 36, "#f9f8ff")]
            # The other languages keep their old label until their own redraw.
            + ([(*place["foundation"]["clear"], place["paper"])] if "foundation" in place else []),
        "foundation": place.get("foundation"),
        "subtitle": place["subtitle"],
        "hubLabel": place["shared"],
    }
    labelled = subprocess.check_output(
        ["node", ROOT / "scripts/roadmap-labels.cjs", "banner", locale, json.dumps(drawing)],
        input=original,
    )
    with Image.open(io.BytesIO(labelled)) as image:
        if image.size != (1672, 941):
            raise ValueError("Original canvas changed")
        buffer = io.BytesIO()
        # High-quality compression preserves the artwork, not pixel identity.
        image.save(buffer, format="WEBP", quality=ART_QUALITY, method=6)
    return buffer.getvalue()


def build_svg(locale, art=None):
    art = read_art(locale) if art is None else art
    t = LOCALES[locale]
    encoded = base64.b64encode(art).decode("ascii")
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="1672" height="941" viewBox="0 0 1672 941" lang="{locale}" role="img" aria-labelledby="title desc">',
        f'<title id="title">{escape(t["title"])}</title><desc id="desc">{escape(t["desc"])}</desc>',
        f'<metadata>Original artwork: {SOURCE_COMMIT}; WebP quality {ART_QUALITY}; labels from roadmap-labels.cjs.</metadata>',
        f'<style>{animation_css(locale)}</style>',
        f'<image id="original-art" width="1672" height="941" href="data:image/webp;base64,{encoded}"/>',
        icon_layers(locale, art)]
    nodes, paths = geometry(locale)
    for name in WINDOWS:
        x, y, w, h, radius = nodes[name]
        route = "common" if name=="base" else "hub" if name=="s8" else next(key for key, stops in ROUTES.items() if name in stops)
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
