#!/usr/bin/env python3
"""Animate the role picture: one icon moves at a time, everything else stays still.

``node scripts/build-lesson-diagrams.cjs branch-decision-tree`` draws the three PNG files.
This script wraps each one in an SVG and adds the motion.
"""
from __future__ import annotations

import argparse
import base64
from html import escape
import io
from pathlib import Path
from statistics import median
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
NS = "{http://www.w3.org/2000/svg}"
SIZE = (1672, 941)
# The same six cards and icon positions are used for all translations.
LOCALES = {
    "zh-TW": ("", "你想先試哪件事？", "依需求選讀。核對文獻回顧裡的數字、改一句專案說明、準備一題小考、設計影子實驗、整理會議待辦或把訊息排成下週清單。"),
    "en": (".en", "What would you like to try first?", "Check a number in a literature review, edit one line, practice for a quiz, plan a shadow experiment, list meeting tasks or sort messages into a list for next week."),
    "zh-Hans": (".zh-Hans", "你想先试哪件事？", "按需选读。核对文献回顾里的数字、改一句项目说明、准备一道小测题、设计影子实验、整理会议待办或把消息排成下周清单。"),
}
ROLES = ("research", "developer", "student", "teacher", "knowledge", "everyday")
# Crops include a small white margin, but never the name below or the card border.
ICONS = [(x, y, 172, 172) for y in (276, 685) for x in (226, 703, 1180)]
# One meaningful gesture per role, one role at a time. The last two seconds are still.
POSES = (
    ((0, "rotate(0deg)"), (.35, "rotate(-5deg)"), (.7, "rotate(4deg)"), (1, "rotate(0deg)")),
    ((0, "scale(1)"), (.4, "scale(1.035)"), (1, "scale(1)")),
    ((0, "translateY(0px)"), (.4, "translateY(-3px)"), (1, "translateY(0px)")),
    ((0, "rotate(0deg)"), (.35, "rotate(-5deg)"), (.7, "rotate(4deg)"), (1, "rotate(0deg)")),
    ((0, "scaleY(1)"), (.3, "scaleY(.91)"), (.7, "scaleY(1.02)"), (1, "scaleY(1)")),
    ((0, "translateY(0px)"), (.4, "translateY(-3px)"), (1, "translateY(0px)")),
)


def percent(seconds):
    return f"{seconds / 18 * 100:.4f}%"


def animation_css():
    parts = [".role-layer{opacity:0;pointer-events:none}.role-motion{transform-origin:0 0}"]
    for index, (role, poses) in enumerate(zip(ROLES, POSES, strict=True)):
        start, end = 1 + index * 2.5, 3 + index * 2.5
        parts += [
            f".role-{role}{{animation:show-{role} 18s linear infinite}}",
            f".move-{role}{{animation:move-{role} 18s cubic-bezier(.25,1,.5,1) infinite}}",
            f"@keyframes show-{role}{{0%,{percent(start-.002)}{{opacity:0}}{percent(start)},"
            f"{percent(end)}{{opacity:1}}{percent(end+.002)},100%{{opacity:0}}}}",
            f"@keyframes move-{role}{{0%,100%{{transform:none}}" + "".join(
                f"{percent(start + (end-start)*p)}{{transform:{pose}}}" for p, pose in poses
            ) + "}",
        ]
    parts.append("@media(prefers-reduced-motion:reduce){.role-layer,.role-motion{animation:none!important}.role-layer{opacity:0!important}}")
    return "\n".join(parts)


def asset_path(locale, extension):
    return ROOT / f"resources/diagrams/branch-decision-tree{LOCALES[locale][0]}.{extension}"


def encode(locale):
    """The PNG as lossless WebP, so the moving picture and the still one are the same."""
    from PIL import Image

    with Image.open(asset_path(locale, "png")) as source:
        if source.size != SIZE:
            raise ValueError(f"Unexpected picture size: {locale}")
        output = io.BytesIO()
        source.convert("RGB").save(output, format="WEBP", lossless=True, quality=100, method=6)
    return output.getvalue()


def read_art(locale):
    root = ET.fromstring(asset_path(locale, "svg").read_text(encoding="utf-8"))
    art = root.find(NS + "image")
    if art is None:
        raise ValueError("Missing picture")
    prefix, payload = art.attrib["href"].split(",", 1)
    if prefix != "data:image/webp;base64":
        raise ValueError("Expected embedded WebP")
    return base64.b64decode(payload, validate=True)


def build_svg(locale, art):
    from PIL import Image

    _, title, description = LOCALES[locale]
    width, height = SIZE
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" lang="{locale}" role="img" aria-labelledby="title desc">',
             f'<title id="title">{escape(title)}</title><desc id="desc">{escape(description)}</desc>',
             f'<style>{animation_css()}</style>',
             f'<image id="picture" width="{width}" height="{height}" href="data:image/webp;base64,{base64.b64encode(art).decode("ascii")}"/>']
    with Image.open(io.BytesIO(art)) as source:
        source = source.convert("RGB")
        for role, (x, y, w, h) in zip(ROLES, ICONS, strict=True):
            corners = [source.getpixel(p) for p in ((x,y), (x+w-1,y), (x,y+h-1), (x+w-1,y+h-1))]
            paper = "#" + "".join(f"{int(median(c)):02x}" for c in zip(*corners))
            cx, cy = x+w/2, y+h if role == "knowledge" else y+h/2
            parts.append(f'<g id="role-{role}" class="role-layer role-{role}" aria-hidden="true">'
                f'<defs><clipPath id="clip-{role}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs>'
                f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{paper}"/>'
                f'<g transform="translate({cx} {cy})"><g class="role-motion move-{role}">'
                f'<g transform="translate({-cx} {-cy})" clip-path="url(#clip-{role})"><use href="#picture"/></g>'
                '</g></g></g>')
    return "\n".join(parts + ["</svg>"]) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--locale", choices=LOCALES)
    parser.add_argument("--check", action="store_true", help="change nothing; fail when an SVG is out of date")
    args = parser.parse_args()
    for locale in [args.locale] if args.locale else LOCALES:
        path = asset_path(locale, "svg")
        svg = build_svg(locale, read_art(locale) if args.check else encode(locale))
        if not args.check:
            path.write_text(svg, encoding="utf-8", newline="\n")
        elif path.read_text(encoding="utf-8") != svg:
            raise SystemExit(f"Regenerate {path.name}")
        print(locale, "checked" if args.check else "generated")


if __name__ == "__main__":
    main()
