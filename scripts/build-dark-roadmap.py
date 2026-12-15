#!/usr/bin/env python3
"""Generate the three dark-theme roadmap PNGs with Playwright and Chrome."""
import json
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "resources" / "ui" / "roadmaps"
LABELS = json.loads(Path(__file__).with_name("roadmap-labels.json").read_text(encoding="utf-8"))
COPY = {
    "zh-TW": (
        "AI Agent 學習路徑", "共用基礎", "五個角色任選，不必先上完課程。",
        ("研究人員", "開發者", "教師", "知識工作者", "日常使用者"),
    ),
    "zh-Hans": (
        "AI Agent 学习路径", "共用基础", "五个角色任选，不必先上完课程。",
        ("研究人员", "开发者", "教师", "知识工作者", "日常用户"),
    ),
    "en": (
        "AI Agent Learning Paths", "Foundations", "Pick any role, even before you finish the course.",
        ("Researchers", "Developers", "Teachers", "Knowledge workers", "Everyday users"),
    ),
}
SUFFIX = {"zh-TW": "", "zh-Hans": ".zh-Hans", "en": ".en"}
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


def arrow(path: str, color: str, kind: str) -> str:
    return (
        f'<path d="{path}" fill="none" stroke="{color}" stroke-width="4" '
        f'stroke-linecap="round" marker-end="url(#{kind})"/>'
    )


def stage(x: int, y: int, width: int, number: str, accent: str, label="") -> str:
    center = x + width // 2
    return "".join((
        rect(x, y, width, 76, "#1a2228", accent, 13),
        text(center, y + (34 if label else 49), number, size=30, weight=800, center=True),
        text(center, y + 59, label, size=16, fill=MUTED, center=True) if label else "",
    ))


def render(locale: str) -> str:
    title, foundations, roles_note, roles = COPY[locale]
    labels = LABELS[locale]
    subtitle = " · ".join(labels["steps"])
    stops = labels["stops"]
    shared = labels["shared"]
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 870" width="1600" height="870" xml:lang="{locale}" aria-labelledby="title desc" role="img">',
        f'<title id="title">{escape(title)}</title>',
        f'<desc id="desc">{escape(subtitle)}. Stage 0–2. Track A: A1 → A2 → Stage 5 → A3 → Stage 8. Track B: 3 → 4 → Stage 5 → 6 → 7 → 7.5 → Stage 8. {escape(roles_note)}: {escape(", ".join(roles))}.</desc>',
        '<defs>',
    ]
    for kind, color in (("a", MINT), ("b", AMBER), ("shared", VIOLET)):
        out.append(
            f'<marker id="{kind}" viewBox="0 0 10 12" refX="9" refY="6" '
            f'markerWidth="10" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto">'
            f'<path d="M0 0L10 6L0 12z" fill="{color}"/></marker>'
        )
    out.extend((
        '</defs>',
        '<g font-family="Segoe UI, Noto Sans CJK TC, Microsoft JhengHei, Microsoft YaHei, Arial, sans-serif">',
        rect(1, 1, 1598, 868, "#111419", "#333c46", 24),
        text(66, 63, "awesome-agentic-ai-zh", size=24, fill=MUTED, weight=650),
        text(65, 136, title, size=59, weight=800),
        text(67, 184, subtitle, size=27, fill=MUTED),
        '<path d="M64 218H1536M64 631H1536" stroke="#303942" stroke-width="2"/>',
        rect(68, 342, 211, 144, "#1a212b", LINE),
        text(173, 398, "Stage 0–2", size=33, weight=800, center=True),
        text(173, 445, foundations, fill=MUTED, size=25, center=True),
        text(326, 281, " · ".join(labels["terminal"]), size=26, fill=MINT, weight=750),
        text(326, 490, labels["build"][0], size=23, fill=AMBER, weight=750),
        arrow("M279 394H292Q308 394 308 375V364Q308 350 326 350", MINT, "a"),
        arrow("M279 437H293Q308 437 308 459V531Q308 543 326 543", AMBER, "b"),
        arrow("M422 350H463", MINT, "a"),
        arrow("M559 350H614", MINT, "a"),
        arrow("M422 543H463", AMBER, "b"),
        arrow("M559 543H614", AMBER, "b"),
        stage(326, 312, 96, "A1", MINT, stops["a1"]),
        stage(463, 312, 96, "A2", MINT, stops["a2"]),
        stage(326, 505, 96, "3", AMBER, stops["s3"]),
        stage(463, 505, 96, "4", AMBER, stops["s4"]),
        rect(614, 308, 202, 275, "#242037", VIOLET, 19),
        text(715, 392, "Stage 5", size=40, weight=800, center=True),
        text(715, 436, labels["s5"][0], size=25, center=True),
        text(715, 481, shared, size=23, fill=VIOLET, center=True),
        text(715, 536, labels["s5"][1], size=18, fill=MUTED, center=True),
        arrow("M816 350H858", MINT, "a"),
        arrow("M1024 350H1310", MINT, "a"),
        stage(858, 312, 166, "A3", MINT, stops["a3"]),
        arrow("M816 543H858", AMBER, "b"),
        arrow("M984 543H1009", AMBER, "b"),
        arrow("M1135 543H1160", AMBER, "b"),
        arrow("M1286 543H1310", AMBER, "b"),
        stage(858, 505, 126, "6", AMBER, stops["s6"]),
        stage(1009, 505, 126, "7", AMBER, stops["s7"]),
        stage(1160, 505, 126, "7.5", AMBER, stops["s75"]),
        rect(1310, 308, 222, 275, "#242037", VIOLET, 19),
        text(1421, 392, "Stage 8", size=40, weight=800, center=True),
        text(1421, 436, labels["s8"][0], size=25, center=True),
        text(1421, 481, shared, size=23, fill=VIOLET, center=True),
        text(1421, 536, labels["s8"][1], size=18, fill=MUTED, center=True),
        text(66, 689, labels["roles"], size=33, weight=800),
        text(66, 728, roles_note, size=24, fill=MUTED),
    ))
    for index, (label, icon) in enumerate(zip(roles, ICONS, strict=True)):
        x = 66 + index * 297
        out.extend((
            rect(x, 760, 279, 68, "#1a2228", LINE, 13),
            f'<path d="{icon}" transform="translate({x + 18} 777) scale(1.45)" fill="none" '
            f'stroke="{MINT if index % 2 == 0 else VIOLET}" stroke-width="1.65" '
            'stroke-linejoin="round" stroke-linecap="round"/>',
            text(x + 63, 803, label, size=21, weight=660),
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
