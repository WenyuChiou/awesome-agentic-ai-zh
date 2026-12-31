#!/usr/bin/env python3
"""Audit the built MkDocs site instead of assuming source links rendered well."""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, field
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlsplit

DEFAULT_BASE_PATH = "/awesome-agentic-ai-zh/"
DEFAULT_SITE_URL = "https://wenyuchiou.github.io/awesome-agentic-ai-zh/"
# The build moves each translated picture into the folder of its language and gives all three this name.
SHARE_PICTURE = "resources/ui/social/social-preview.png"
# Finished tools and a practice shop that lessons open. They are offline files, not course pages, so they
# have no theme, language list or share picture. Their language and every link are still checked.
LESSON_TOOL_RE = re.compile(r"(?:en/|zh-Hans/)?examples/(?:dinner/B\d|practice-shop)/index\.html")
EXPECTED_ALTERNATES = {"zh-TW", "zh-Hans", "en", "x-default"}
FORBIDDEN_SCHEMES = {"javascript", "vbscript"}
IGNORED_TEXT_TAGS = {"code", "pre", "script", "style"}
LITERAL_EMPHASIS_RE = re.compile(r"\*\*[^*\n]+\*\*")
# GitHub starts a list right under a paragraph; the site needs a blank line first.
RUN_TOGETHER_RE = re.compile(r"\n[ \t]*(?:[-+*]|\d{1,2}[.)]|#{1,6}|\|)[ \t]+")
RAW_DETAILS_MARKDOWN_RE = re.compile(
    r"(?:^|\n)\s*(?:[-+*]\s+\S|\d+[.)]\s+\S|#{1,6}\s+\S|>\s+\S)"
    r"|\[[^\]\n]+\]\([^)\n]+\)"
    r"|(?<!`)`[^`\n]+`(?!`)"
)


@dataclass
class PageData:
    lang: str | None = None
    refs: list[str] = field(default_factory=list)
    alternates: dict[str, str] = field(default_factory=dict)
    duplicate_alternates: set[str] = field(default_factory=set)
    duplicate_url_attributes: list[str] = field(default_factory=list)
    literal_emphasis: list[str] = field(default_factory=list)
    unparsed_details_markdown: list[str] = field(default_factory=list)
    run_together: list[str] = field(default_factory=list)
    share_picture: str = ""


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.data = PageData()
        self._ignored_depth = 0
        # One entry for each open <details>: did the author write it in Markdown?
        self._details: list[bool] = []
        self._paragraph_depth = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag in IGNORED_TEXT_TAGS:
            self._ignored_depth += 1
        if tag == "p":
            self._paragraph_depth += 1
        values: dict[str, list[str]] = {}
        for name, value in attrs:
            if value is not None:
                values.setdefault(name, []).append(value)
        if tag == "details":
            # The build folds sections that are already HTML, so a title like "3. Compare" is fine there.
            self._details.append("aaz-fold" not in " ".join(values.get("class", [])).split())
        if tag == "html":
            self.data.lang = next(iter(values.get("lang", [])), None)
        for key in ("href", "src"):
            url_values = values.get(key, [])
            self.data.refs.extend(url_values)
            if len(url_values) > 1:
                self.data.duplicate_url_attributes.append(f"<{tag}> {key}")
        if tag == "meta" and values.get("property") == ["og:image"]:
            self.data.share_picture = next(iter(values.get("content", [])), "")
        rel = next(iter(values.get("rel", [])), None)
        if tag == "link" and rel == "alternate":
            hreflang = next(iter(values.get("hreflang", [])), None)
            href = next(iter(values.get("href", [])), None)
            if hreflang and href:
                if hreflang in self.data.alternates:
                    self.data.duplicate_alternates.add(hreflang)
                self.data.alternates[hreflang] = href

    def handle_endtag(self, tag: str) -> None:
        if tag in IGNORED_TEXT_TAGS and self._ignored_depth:
            self._ignored_depth -= 1
        if tag == "details" and self._details:
            self._details.pop()
        if tag == "p" and self._paragraph_depth:
            self._paragraph_depth -= 1

    def handle_data(self, data: str) -> None:
        if self._ignored_depth:
            return
        snippet = " ".join(data.split())[:180]
        if any(self._details) and RAW_DETAILS_MARKDOWN_RE.search(data):
            self.data.unparsed_details_markdown.append(snippet)
            return
        if LITERAL_EMPHASIS_RE.search(data):
            self.data.literal_emphasis.append(snippet)
        if self._paragraph_depth and RUN_TOGETHER_RE.search(data):
            self.data.run_together.append(snippet)


def expected_lang(parts: tuple[str, ...]) -> str:
    if parts and parts[0] == "en":
        return "en"
    if parts and parts[0] == "zh-Hans":
        return "zh-Hans"
    return "zh-TW"


# The build adds <wbr>, these spans and no-break spaces so that a line never ends inside a word.
# Left in, they cut "**Stage 3 的重點**" into pieces that none of the rules above can match.
HELPER_SPAN_RE = re.compile(r'<span class="aaz-(?:whole|name|date|code-word|menu-word)">([^<]*)</span>')


def without_line_break_helpers(html: str) -> str:
    html = html.replace("<wbr>", "").replace("\u2060", "").replace("\u00a0", " ")
    while True:
        html, found = HELPER_SPAN_RE.subn(r"\1", html)
        if not found:
            return html


def parse_page(path: Path) -> PageData:
    parser = PageParser()
    parser.feed(without_line_break_helpers(path.read_text(encoding="utf-8")))
    return parser.data


def expected_alternates(relative: Path, site_url: str) -> dict[str, str]:
    """Return the exact page-equivalent locale URLs for one rendered page."""

    parts = list(relative.parts)  # abs-parts-ok: caller passes page.relative_to(site)
    if parts and parts[0] in {"en", "zh-Hans"}:
        parts.pop(0)
    if parts and parts[-1] == "index.html":
        parts.pop()
    elif parts and parts[-1].endswith(".html"):
        parts[-1] = parts[-1][: -len(".html")]
    route = "/".join(parts)
    if route:
        route += "/"
    base = site_url.rstrip("/") + "/"
    traditional = base + route
    return {
        "zh-TW": traditional,
        "zh-Hans": base + "zh-Hans/" + route,
        "en": base + "en/" + route,
        "x-default": traditional,
    }


def local_target(site: Path, page: Path, raw: str, base_path: str) -> Path | None:
    parsed = urlsplit(raw)
    if parsed.scheme or parsed.netloc or raw.startswith(("#", "mailto:", "tel:", "data:")):
        return None
    path = unquote(parsed.path)
    if not path:
        return None
    if path.startswith(base_path):
        return (site / path[len(base_path) :]).resolve()
    if path.startswith("/"):
        return (site / "__invalid_root_absolute__" / path.lstrip("/")).resolve()
    return (page.parent / path).resolve()


THEME_SETTINGS_RE = re.compile(r'<script id="__config" type="application/json">(.*?)</script>', re.S)


def search_problem(page: Path, lang: str) -> str | None:
    """Every page starts a search that knows the language of the page."""
    settings = THEME_SETTINGS_RE.search(page.read_text(encoding="utf-8"))
    if not settings:
        return "the settings of the theme are missing, so its search cannot be checked"
    raw = json.loads(settings[1]).get("search", "")
    address = urlsplit(raw)
    asked = parse_qs(address.query)
    worker = page.parent / address.path
    if worker.name != "search-one-language.js" or asked.get("language") != [lang]:
        return f"search is not set to {lang}: {raw!r}"
    theme = asked.get("theme", [""])[0]
    if not worker.is_file() or not theme or not (worker.parent / theme).is_file():
        return f"search cannot start: {raw!r}"
    return None


def target_exists(target: Path) -> bool:
    return (target.exists() and target.is_file()) or (target / "index.html").is_file()


def audit_site(
    site: Path,
    *,
    base_path: str = DEFAULT_BASE_PATH,
    site_url: str = DEFAULT_SITE_URL,
) -> list[str]:
    site = site.resolve()
    problems: list[str] = []
    if not site.is_dir():
        return [f"site directory does not exist: {site}"]

    html_pages = sorted(path for path in site.rglob("*.html") if path.name != "404.html")
    if not html_pages:
        problems.append("rendered site contains no HTML pages")
    for page in html_pages:
        relative = page.relative_to(site)
        data = parse_page(page)
        wanted_lang = expected_lang(page.relative_to(site).parts)
        if data.lang != wanted_lang:
            problems.append(f"{relative}: html lang={data.lang!r}, expected {wanted_lang!r}")
        course_page = not LESSON_TOOL_RE.fullmatch(relative.as_posix())
        if course_page and (search := search_problem(page, wanted_lang)):
            problems.append(f"{relative}: {search}")
        for snippet in data.unparsed_details_markdown:
            problems.append(
                f"{relative}: unparsed Markdown inside <details>: {snippet!r}"
            )
        for snippet in data.literal_emphasis:
            problems.append(
                f"{relative}: visible literal Markdown emphasis: {snippet!r}"
            )
        for snippet in data.run_together:
            problems.append(
                f"{relative}: a list, heading or table is stuck to the paragraph "
                f"above it; add a blank line in the source: {snippet!r}"
            )
        for duplicate in data.duplicate_url_attributes:
            problems.append(f"{relative}: duplicate URL attribute on {duplicate}")
        expected = expected_alternates(relative, site_url)
        missing_alternates = EXPECTED_ALTERNATES - data.alternates.keys()
        if course_page and missing_alternates:
            problems.append(
                f"{relative}: missing hreflang alternates {sorted(missing_alternates)}"
            )
        extra_alternates = data.alternates.keys() - EXPECTED_ALTERNATES
        if extra_alternates:
            problems.append(
                f"{relative}: unexpected hreflang alternates {sorted(extra_alternates)}"
            )
        if data.duplicate_alternates:
            problems.append(
                f"{relative}: duplicate hreflang alternates "
                f"{sorted(data.duplicate_alternates)}"
            )
        for language, wanted_href in expected.items():
            actual_href = data.alternates.get(language)
            if actual_href is not None and actual_href != wanted_href:
                problems.append(
                    f"{relative}: hreflang {language!r} points to {actual_href!r}, "
                    f"expected {wanted_href!r}"
                )
        picture = ("" if wanted_lang == "zh-TW" else wanted_lang + "/") + SHARE_PICTURE
        wanted_picture = site_url.rstrip("/") + "/" + picture
        if not course_page:
            pass
        elif data.share_picture != wanted_picture:
            problems.append(f"{relative}: share picture is {data.share_picture!r}, expected {wanted_picture!r}")
        elif not (site / picture).is_file():
            problems.append(f"{relative}: share picture is not in the site: {picture}")
        for raw in data.refs:
            scheme = urlsplit(raw).scheme.lower()
            if scheme in FORBIDDEN_SCHEMES:
                problems.append(
                    f"{relative}: forbidden active-content URL scheme in {raw!r}"
                )
                continue
            target = local_target(site, page, raw, base_path)
            if target is None:
                continue
            if not target.is_relative_to(site):
                problems.append(
                    f"{relative}: rendered target escapes site root {raw!r} -> {target}"
                )
                continue
            if target_exists(target):
                continue
            rendered_target = target.relative_to(site).as_posix()
            problems.append(f"{relative}: broken rendered target {raw!r} -> {rendered_target}")

    forbidden_pages = sorted(site.glob("**/docs/plans/**/*.html"))
    forbidden_pages += sorted(site.glob("**/docs/TESTING_PLAN/**/*.html"))
    for page in forbidden_pages:
        problems.append(f"maintainer-only page was published: {page.relative_to(site)}")

    search_indexes = sorted(site.glob("**/search/search_index.json"))
    if not search_indexes:
        problems.append("rendered site contains no search index")
    for index in search_indexes:
        try:
            payload = json.loads(index.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            problems.append(f"{index.relative_to(site)}: unreadable search index: {exc}")
            continue
        locations = [
            str(item.get("location", "")).replace("\\", "/")
            for item in payload.get("docs", [])
            if isinstance(item, dict)
        ]
        if any(
            location.startswith("docs/plans/")
            or location.startswith("docs/TESTING_PLAN")
            for location in locations
        ):
            problems.append(f"{index.relative_to(site)}: maintainer plans leaked into search")

    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--site", type=Path, default=Path("_build/site"))
    parser.add_argument("--base-path", default=DEFAULT_BASE_PATH)
    parser.add_argument("--site-url", default=DEFAULT_SITE_URL)
    args = parser.parse_args(argv)
    problems = audit_site(
        args.site,
        base_path=args.base_path,
        site_url=args.site_url,
    )
    if problems:
        print(f"rendered-site audit failed with {len(problems)} problem(s):", file=sys.stderr)
        for problem in problems[:100]:
            print(f"- {problem}", file=sys.stderr)
        if len(problems) > 100:
            print(f"- ... {len(problems) - 100} more", file=sys.stderr)
        return 1
    print("rendered-site audit passed: links, locales, metadata, and public search")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
