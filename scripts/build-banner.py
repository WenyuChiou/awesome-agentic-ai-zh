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
SOURCE_COMMIT = "ca75de9814a321fb3a3e8db606f082b2c2422124"
SVG_NS = "{http://www.w3.org/2000/svg}"
LOCALES = {
    "zh-TW": dict(suffix="", title="AI Agent 學習路徑", desc="路線 A 可直接用個人助手 App 交代任務、核對結果。終端機和開發課程從 Stage 0–2 開始。A 的終端機課程依序為 A1、A2、5、A3、8。B 自己打造助手，依序為 3、4、5、6、7、7.5、8。7.5 為進階選讀。也可直接選角色。"),
    "en": dict(suffix=".en", title="AI Agent Learning Paths", desc="On Track A, give a personal agent a task in an app and check the result. For terminal use or development, start with Stages 0–2. Follow A1, A2, 5, A3, 8 for the terminal or 3, 4, 5, 6, 7, 7.5, 8 to build an agent on Track B. Stage 7.5 is optional advanced reading. You can also start by role."),
    "zh-Hans": dict(suffix=".zh-Hans", title="AI Agent 学习路径", desc="路线 A 可直接用个人助手 App 交代任务、核对结果。终端和开发课程从 Stage 0–2 开始。A 的终端课程依次为 A1、A2、5、A3、8。B 自己打造助手，依次为 3、4、5、6、7、7.5、8。7.5 为进阶选读。也可直接选角色。"),
}
COLORS = {"common": "#626b79", "a": "#0668ff", "b": "#ff8500", "hub": "#5820bd"}
# One topology and timeline; coordinates follow each existing localized image.
EDGES = [
    ("foundation", "common", 1.1, 2),
    ("a-entry", "a", 2, 2.9), ("a1-a2", "a", 3.1, 3.7),
    ("a2-s5", "a", 3.9, 4.5), ("s5-a3", "a", 4.9, 5.9), ("a3-s8", "a", 6.3, 7.4),
    ("b-entry", "b", 8, 9), ("s3-s4", "b", 9.2, 9.8),
    ("s4-s5", "b", 10, 10.6), ("s5-s6", "b", 11, 11.6),
    ("s6-s7", "b", 11.9, 12.5), ("s7-s75", "b", 12.9, 13.5), ("s75-s8", "b", 14.1, 15.1),
]
PATHS = {
    "zh-TW": [
        "M210 398H280", "M285 398C306 398 313 386 313 367V360Q313 339 337 339H350", "M423 338H463",
        "M537 338H557Q578 338 584 367", "M819 399H919", "M993 399H1099",
        "M286 398C323 398 319 429 319 453V621Q319 651 352 651", "M422 651H462",
        "M529 651H557Q577 651 583 618", "M819 536H842", "M901 536H923",
        "M983 536H1006", "M1067 536H1099",
    ],
    "en": [
        "M209 411H285", "M288 411C301 411 309 400 309 381V365Q309 339 336 339H348", "M413 339H460",
        "M528 339H544Q565 339 573 359L587 381", "M783 377Q786 362 805 362H946", "M1012 362H1149",
        "M287 411C315 417 312 441 312 477V601Q312 644 362 644", "M423 645H471",
        "M531 645H543Q562 645 571 618L586 599", "M783 576H823", "M885 576H919",
        "M982 576H1019", "M1082 576H1149",
    ],
    "zh-Hans": [
        "M208 412H285", "M289 412Q317 412 317 384V361Q317 335 340 335H367", "M437 335H476",
        "M546 335H599Q620 335 620 365", "M785 413H920", "M989 413H1163",
        "M289 412Q316 412 316 443V606Q316 640 344 640H364", "M426 640H467",
        "M531 640H586Q607 640 611 618", "M785 570H832", "M895 570H932",
        "M996 570H1033", "M1097 570H1163",
    ],
}
WINDOWS = {
    "base": [(0, 2)], "a1": [(2.9, 3.5)], "a2": [(3.7, 4.3)],
    "s5": [(4.5, 5.1), (10.6, 11.2)], "a3": [(5.9, 6.5)],
    "s8": [(7.4, 8), (15.1, 16)], "s3": [(9, 9.6)], "s4": [(9.8, 10.4)],
    "s6": [(11.6, 12.2)], "s7": [(12.5, 13.1)], "s75": [(13.5, 14.3)],
}
# x, y, width, height, corner radius. Circles use half-width as radius.
NODES = {
    "zh-TW": [(39,343,159,144,15),(351,306,71,65,15),(465,306,72,65,15),
        (587,362,230,252,22),(921,366,71,66,15),(1102,362,228,253,22),
        (356,621,65,61,15),(464,621,64,61,15),(844,508,56,56,15),(925,508,56,56,15),(1008,508,57,56,15)],
    "en": [(25,352,171,147,15),(350,309,62,61,14),(462,309,65,61,14),
        (592,361,190,252,22),(948,330,64,62,14),(1151,361,193,252,22),
        (365,614,56,63,13),(473,614,56,63,13),(824,546,60,60,30),(921,546,60,60,30),(1021,546,60,60,30)],
    "zh-Hans": [(32,353,159,153,16),(370,303,66,65,14),(478,303,67,65,14),
        (576,369,208,244,22),(922,383,66,62,14),(1165,371,192,241,22),
        (366,609,59,61,13),(469,609,60,61,13),(834,541,60,60,30),(934,541,60,60,30),(1035,541,60,60,30)],
}
# Pin the compressed original-art payloads independently of overlay generation.
ART_QUALITY = 92
ART_HASHES = {
    "zh-TW": "5b77ffa06287cdd77ba6b3c049e65d17ea9e28cb6279d7f19a3eb2ceaa728c15",
    "en": "76864863dd95263dd4fa6b3ed9ff4a56c9ca4e78c61f87149a82c88ab078c909",
    "zh-Hans": "d7eb23ba9a1c52c7e4528abace790f4e361228dc4bd61f81a67533d4f55b4c83",
}

# Animate the original pixels, not replacement emoji or a different icon set.
# Windows are shared across languages; 16–18 seconds stays completely still.
ICON_MOTION = {
    "foundation": ("lift", [(0.15, 1.1)]),
    "cli-small": ("type", [(2.1, 3), (3.3, 4.2), (5.8, 6.7)]),
    "cli-large": ("type", [(2.1, 3), (3.3, 4.2), (5.8, 6.7)]),
    "tools-small": ("turn", [(8.1, 9.2), (9.7, 10.6), (12.1, 13)]),
    "tools-large": ("turn", [(8.1, 9.2), (9.7, 10.6), (12.1, 13)]),
    "hub5": ("cycle", [(4.5, 5.4), (10.6, 11.5)]),
    "hub8": ("cycle", [(7.15, 7.95), (15.1, 15.9)]),
    "checklist": ("check", [(7.25, 7.95), (15.15, 15.9)]),
    "research": ("experiment", [(7.3, 7.95), (15.25, 15.95)]),
    "developer": ("check", [(7.3, 7.95), (15.25, 15.95)]),
    "teacher": ("turn", [(7.3, 7.95), (15.25, 15.95)]),
    "knowledge": ("grow", [(7.3, 7.95), (15.25, 15.95)]),
    "everyday": ("lift", [(7.3, 7.95), (15.25, 15.95)]),
}
# x, y, width, height, with a small paper margin. Typing crops contain only
# the terminal cursor or the three dots inside the chat bubble.
ICONS = {
    "zh-TW": [(93,361,44,41),(59,559,18,7),(89,805,36,14),
        (36,630,49,51),(454,766,98,96),(631,461,36,35),(1146,462,37,35),
        (851,766,79,99),(1435,217,46,54),(1432,320,51,51),(1432,424,53,45),
        (1432,524,46,45),(1432,623,52,44)],
    "en": [(89,369,42,44),(59,570,14,7),(91,805,36,14),
        (33,636,52,58),(488,761,101,107),(616,465,34,34),(1171,465,35,34),
        (854,762,99,107),(1443,207,38,48),(1440,304,44,47),(1440,400,45,42),
        (1441,501,42,50),(1438,607,49,51)],
    "zh-Hans": [(87,371,49,43),(61,575,17,8),(94,811,36,14),
        (35,642,53,56),(475,773,91,94),(619,469,34,33),(1201,470,34,32),
        (869,773,76,95),(1457,214,41,49),(1457,317,44,45),(1456,421,46,43),
        (1456,523,44,45),(1455,623,48,44)],
}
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
        for (name, (motion, _)), (x, y, w, h) in zip(ICON_MOTION.items(), ICONS[locale], strict=True):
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
    for (name, route, start, end), path in zip(EDGES, PATHS[locale], strict=True):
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
    geometry = {
        "nodes": dict(zip(WINDOWS, NODES[locale], strict=True)),
        "icons": dict(zip(ICON_MOTION, ICONS[locale], strict=True)),
    }
    labelled = subprocess.check_output(
        ["node", ROOT / "scripts/roadmap-labels.cjs", "banner", locale, json.dumps(geometry)],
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
    for name, (x,y,w,h,radius) in zip(WINDOWS,NODES[locale],strict=True):
        route = "common" if name=="base" else "hub" if name in {"s5","s8"} else "a" if name.startswith("a") else "b"
        parts.append(f'<rect id="node-{name}" pathLength="1" stroke-dasharray="1" class="halo halo-{name}" x="{x-3}" y="{y-3}" width="{w+6}" height="{h+6}" rx="{radius+3}" fill="none" stroke="{COLORS[route]}" stroke-width="3"/>')
    for (name,route,start,end),path in zip(EDGES,PATHS[locale],strict=True):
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
