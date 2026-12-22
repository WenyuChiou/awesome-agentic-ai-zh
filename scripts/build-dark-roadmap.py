#!/usr/bin/env python3
"""Generate the three dark-theme roadmap PNGs with Playwright and Chrome."""
import base64
import json
import math
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "resources" / "ui" / "roadmaps"
COURSE = ROOT / "resources" / "ui" / "course"
LABELS = json.loads(Path(__file__).with_name("roadmap-labels.json").read_text(encoding="utf-8"))
COPY = {
    "zh-TW": (
        "AI Agent 學習路徑", "五個角色任選，不必先上完課程。",
        ("研究人員", "開發者", "教師", "知識工作者", "日常使用者"),
    ),
    "zh-Hans": (
        "AI Agent 学习路径", "五个角色任选，不必先上完课程。",
        ("研究人员", "开发者", "教师", "知识工作者", "日常用户"),
    ),
    "en": (
        "AI Agent Learning Paths", "Pick any role, even before you finish the course.",
        ("Researchers", "Developers", "Teachers", "Knowledge workers", "Everyday users"),
    ),
}
SUFFIX = {"zh-TW": "", "zh-Hans": ".zh-Hans", "en": ".en"}
BLUE = "#8cc8ff"
MINT = "#8be8c5"
AMBER = "#ffd295"
VIOLET = "#c6b7ff"
TEXT = "#f5f7fa"
MUTED = "#bec9d3"
LINE = "#46515d"
ICONS = (
    "M9 4h6m-5 0v7L5 19a1 1 0 0 0 1 2h12a1 1 0 0 0 1-2l-5-8V4M8 15h8",
    "M3 5h18v14H3zM8 9l-3 3 3 3m8-6 3 3-3 3m-3-7-2 8",
    "m2 10 10-5 10 5-10 5zM6 13v4l6 3 6-3v-4m4-3v6",
    "M5 4h14v16H5zM8 9h8m-8 4h8m-8 4h5",
    "M8 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8Zm9-1a3 3 0 1 0 0-6m-14 15v-2a5 5 0 0 1 5-4h1a5 5 0 0 1 5 4v2m3-6a4 4 0 0 1 4 4v2",
)


def text(x: int, y: int, value: str, *, size=26, fill=TEXT, weight=550, center=False) -> str:
    anchor = ' text-anchor="middle"' if center else ""
    return (
        f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" '
        f'font-weight="{weight}"{anchor}>{escape(value)}</text>'
    )


def rect(x: int, y: int, width: int, height: int, fill: str, stroke: str, radius=16) -> str:
    return (
        f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="{radius}" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="2"/>'
    )


def picture(name: str, x: float, y: float, size: int) -> str:
    data = base64.b64encode((COURSE / f"{name}.webp").read_bytes()).decode("ascii")
    return f'<image href="data:image/webp;base64,{data}" x="{x - size / 2}" y="{y - size / 2}" width="{size}" height="{size}"/>'


# Each track is a colour, a height and its stops. B and C share the circle in the middle.
FIRST, FOURTH, LAST = 384, 756, 1138
LANES = {"a": (BLUE, 286), "b": (MINT, 416), "c": (AMBER, 546)}
STOPS = {
    "a": ("prompt", "key", "reading", "workflow"),
    "b": ("knowledge-worker", "terminal", "reading", "integrate", "check"),
    "c": ("tools", "memory", "branches", "launch"),
}
BASE, SHARED, HUB = (176, 416, 124), (956, 481, 102), (1410, 416, 122)


def stop_x(track: str, index: int) -> float:
    if track == "a":
        return FIRST + (LAST - FIRST) * index / 3
    before = len(STOPS[track]) - 1
    return LAST if index == before else FIRST + (FOURTH - FIRST) * index / (before - 1)


def stop(track: str, index: int, label: str) -> str:
    color, y = LANES[track]
    x = stop_x(track, index)
    return "".join((
        rect(x - 31, y - 31, 62, 62, "#1a2228", color, 14),
        picture(STOPS[track][index], x, y + 3, 42),
        rect(x - 20, y - 43, 40, 23, color, color, 11),
        text(x, y - 26, f"{track.upper()}{index + 1}", size=16, fill="#111419", weight=800, center=True),
        text(x, y + 57, label, size=20, fill=color, weight=650, center=True),
    ))


def circle(place: tuple, color: str, title: str, rows: list, icons: tuple, note="", size=20) -> str:
    x, y, radius = place
    gap = 32 if note else 36
    top = y - gap * (len(rows) - 1) / 2 + 20
    head = top - (56 if note else 44)
    return "".join((
        f'<circle cx="{x}" cy="{y}" r="{radius}" fill="#1d2029" stroke="{color}" stroke-width="3"/>',
        text(x, head, title, size=size + 3, weight=800, center=True),
        text(x, head + 24, note, size=17, fill=MUTED, center=True) if note else "",
        *(picture(icon, x - radius + 50, top + index * gap, 28) + text(x - radius + 71, top + index * gap + 7, row, size=size - 1)
          for index, (row, icon) in enumerate(zip(rows, icons, strict=True))),
    ))


def lane(track: str) -> str:
    """One line from the shared stages to the optional stops, under the boxes."""
    color, y = LANES[track]
    turn = "" if y == BASE[1] else f"H312V{y}"
    end = f"H{HUB[0] - HUB[2] - 4}" if y == BASE[1] else f"H{HUB[0] - 78}V{HUB[1] + (98 if y > HUB[1] else -98)}"
    arrows = [stop_x(track, index) - 33 for index in range(len(STOPS[track]))]
    if track != "a":
        arrows.append(SHARED[0] - math.sqrt(SHARED[2] ** 2 - (y - SHARED[1]) ** 2) - 2)
    return (
        f'<path d="M{BASE[0]} {BASE[1]}{turn}{end}" fill="none" stroke="{color}" stroke-width="4" '
        f'stroke-linejoin="round" marker-end="url(#{track})"/>'
        + "".join(f'<path d="M{x - 12} {y - 7}L{x} {y}L{x - 12} {y + 7}z" fill="{color}"/>' for x in arrows)
    )


def render(locale: str) -> str:
    title, roles_note, roles = COPY[locale]
    labels = LABELS[locale]
    names = {track: labels["cards"][track][0] for track in LANES}
    steps = {track: [labels["stops"][f"{track}{index + 1}"] for index in range(len(STOPS[track]))] for track in LANES}
    route = ". ".join(f"{names[track]}: {', '.join(steps[track])}" for track in LANES)
    shared = ", ".join(labels["bc"]["rows"])
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 870" width="1600" height="870" xml:lang="{locale}" aria-labelledby="title desc" role="img">',
        f'<title id="title">{escape(title)}</title>',
        f'<desc id="desc">{escape(labels["subtitle"])}. {escape(labels["base"]["note"])}. {escape(route)}. '
        f'{escape(labels["bc"]["title"])}: {escape(shared)}. {escape(roles_note)}: {escape(", ".join(roles))}.</desc>',
        '<defs>',
    ]
    for track, (color, _) in LANES.items():
        out.append(
            f'<marker id="{track}" viewBox="0 0 10 12" refX="9" refY="6" '
            f'markerWidth="12" markerHeight="14" markerUnits="userSpaceOnUse" orient="auto">'
            f'<path d="M0 0L10 6L0 12z" fill="{color}"/></marker>'
        )
    out.extend((
        '</defs>',
        '<g font-family="Segoe UI, Noto Sans CJK TC, Microsoft JhengHei, Microsoft YaHei, Arial, sans-serif">',
        rect(1, 1, 1598, 868, "#111419", "#333c46", 24),
        text(66, 63, "awesome-agentic-ai-zh", size=24, fill=MUTED, weight=650),
        text(65, 136, title, size=59, weight=800),
        text(67, 184, labels["subtitle"], size=27, fill=MUTED),
        '<path d="M64 218H1536M64 645H1536" stroke="#303942" stroke-width="2"/>',
    ))
    for index, (track, (color, _)) in enumerate(LANES.items()):
        y = 82 + index * 48
        out.append(f'<circle cx="1100" cy="{y}" r="9" fill="{color}"/>')
        out.append(text(1124, y + 9, names[track], size=26, fill=color, weight=700))
    out.extend(lane(track) for track in LANES)
    out.append(circle(BASE, "#8a96a3", labels["base"]["title"], labels["base"]["rows"], ("setup", "model", "prompt", "tools"), labels["base"]["note"], 19))
    out.append(circle(SHARED, "#8a96a3", labels["bc"]["title"], labels["bc"]["rows"], ("key", "developer", "workflow"), size=20))
    out.append(circle(HUB, VIOLET, labels["hub"]["title"], labels["hub"]["rows"], ("interface", "goal"), size=22))
    out.extend(stop(track, index, label) for track in LANES for index, label in enumerate(steps[track]))
    out.extend((
        text(66, 697, labels["roles"], size=33, weight=800),
        text(66, 734, roles_note, size=24, fill=MUTED),
    ))
    for index, (label, icon) in enumerate(zip(roles, ICONS, strict=True)):
        x = 66 + index * 297
        out.extend((
            rect(x, 762, 279, 68, "#1a2228", LINE, 13),
            f'<path d="{icon}" transform="translate({x + 18} 779) scale(1.45)" fill="none" '
            f'stroke="{MINT if index % 2 == 0 else VIOLET}" stroke-width="1.65" '
            'stroke-linejoin="round" stroke-linecap="round"/>',
            text(x + 63, 805, label, size=21, weight=660),
        ))
    out.append("</g></svg>")
    return "\n".join(out) + "\n"


def main():
    from playwright.sync_api import sync_playwright

    DEST.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(channel="chrome")
        page = browser.new_page(viewport={"width": 1600, "height": 870})
        for language, suffix in SUFFIX.items():
            page.set_content(render(language))
            page.add_style_tag(content="body { margin: 0; }")
            page.locator("svg").screenshot(path=DEST / f"roadmap-dark{suffix}.png", omit_background=True)
        browser.close()


if __name__ == "__main__":
    main()
