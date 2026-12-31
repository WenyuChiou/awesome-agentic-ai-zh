#!/usr/bin/env python3
"""Build and verify one trilingual release from two small YAML manifests."""

from __future__ import annotations

import argparse
import html
import json
import math
import posixpath
import re
import shutil
import subprocess
import sys
import unicodedata
import xml.etree.ElementTree as ET
from datetime import UTC, date, datetime
from pathlib import Path, PurePosixPath
from html.parser import HTMLParser
from typing import Any

import yaml

from md_fences import strip_code_blocks
from own_language_pages import without_own_language


ROOT = Path(__file__).resolve().parent.parent
PAGES_MANIFEST = ROOT / "release" / "pages.yml"
NOTES_MANIFEST = ROOT / "release" / "notes.yml"
LOCALES = ("zh-TW", "zh-Hans", "en")
LOCALE_SUFFIX = {"zh-TW": "", "zh-Hans": ".zh-Hans", "en": ".en"}
REQUIRED_PAGE_IDS = {
    "readme",
    *(f"stage-{number:02d}" for number in range(9)),
    "stage-07-5",
    "stage-tools-and-skills",
    "harness-and-loop",
    "review-and-trim",
    "cli-a1",
    "cli-code-and-test",
    "cli-a2",
    "cli-a3",
    "role-everyday-user",
    "role-developer",
    "role-researcher",
    "role-knowledge-worker",
    "role-teacher",
    "role-student",
    "walkthrough-paper-bot",
    "capstone",
    "setup",
    "glossary",
    "resources-index",
    "advanced-rag",
    "agent-memory",
    "cli-agents-guide",
    "model-training-guide",
}
VERSION_RE = re.compile(r"^v(?P<year>\d{4})\.(?P<month>\d{2})\.(?P<day>\d{2})(?:-(?P<sequence>[2-9]\d*))?$")
URL_RE = re.compile(r"https?://[^\s<>\]\[\)\(\"'`，。；：！？、）]+")
H1_RE = re.compile(r"^#\s+(.+?)\s*$", re.MULTILINE)
SUMMARY_RE = re.compile(r"<summary\b[^>]*>(.*?)</summary>", re.IGNORECASE | re.DOTALL)
DETAILS_TAG_RE = re.compile(r"</?details\b[^>]*>", re.IGNORECASE)
FRONT_MATTER_RE = re.compile(r"\A---\s*\n.*?\n---\s*\n", re.DOTALL)
CJK_RE = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]")
REMOTE_MARKDOWN_IMAGE_RE = re.compile(
    r"!\[[^\]]*\]\(https?://[^\s)]+(?:\([^\s)]*\)[^\s)]*)?\)", re.IGNORECASE
)
REMOTE_HTML_IMAGE_RE = re.compile(
    r"<img\b[^>]*\bsrc\s*=\s*([\"'])https?://.*?\1[^>]*>",
    re.IGNORECASE | re.DOTALL,
)
# The badge that opens the site carries translated words in its address. Only these three count
# as one. Every other badge, such as the license, must be the same in each language.
SITE_BADGE_RE = re.compile(
    r"(?<=^https://img\.shields\.io/badge/)(?:線上閱讀-立即開始|在线阅读-立即开始|docs-start_reading)-"
    r"(?=2ea44f\?style=flat$)"
)
LOCAL_BANNER_IMAGE_RE = re.compile(
    r'(?P<embed>!\[[^\]\n]*\]\()'
    r'(resources/diagrams/(?:banner|branch-decision-tree)(?:\.en|\.zh-Hans)?)\.svg(?=\))'
)
# A code block or an image, which stay as they are, or one link to another file of this repository.
LOCAL_LINK_RE = re.compile(
    r"(?P<keep>^[ \t]*(?P<fence>`{3,}|~{3,}).*?^[ \t]*(?P=fence)[`~]*[ \t]*$|!\[[^\]]*\]\([^)]*\))"
    r"|(?P<open>\]\(|\bhref=\")(?![a-z][a-z0-9+.-]*:|[#/])(?P<path>[^)\s\"#]+)(?:#(?P<fragment>[^)\s\"]*))?(?=[)\"])",
    re.MULTILINE | re.DOTALL | re.IGNORECASE,
)
HTML_ID_RE = re.compile(r"\bid=\"([^\"]+)\"")
SOURCE_ROOT = "https://github.com/WenyuChiou/awesome-agentic-ai-zh/blob/main/"


class ReleaseManifestError(ValueError):
    """A release input violates the public release contract."""


def load_yaml(path: Path) -> dict[str, Any]:
    try:
        payload = yaml.safe_load(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, yaml.YAMLError) as exc:
        raise ReleaseManifestError(f"cannot read {path.relative_to(ROOT)}: {exc}") from exc
    if not isinstance(payload, dict):
        raise ReleaseManifestError(f"{path.relative_to(ROOT)} must contain a mapping")
    return payload


def validate_version(version: str, *, today: date | None = None) -> date:
    match = VERSION_RE.fullmatch(version)
    if not match:
        raise ReleaseManifestError(
            "version must look like vYYYY.MM.DD; use -2 or higher for another release that day"
        )
    try:
        release_date = date(
            int(match.group("year")), int(match.group("month")), int(match.group("day"))
        )
    except ValueError as exc:
        raise ReleaseManifestError(f"version contains an invalid calendar date: {version}") from exc
    if release_date > (today or datetime.now(UTC).date()):
        raise ReleaseManifestError(f"release date cannot be in the future: {version}")
    return release_date


def _safe_canonical_path(raw: object) -> PurePosixPath:
    if not isinstance(raw, str) or not raw:
        raise ReleaseManifestError("every page needs a non-empty path")
    if "\\" in raw:
        raise ReleaseManifestError(f"page path must use forward slashes: {raw}")
    path = PurePosixPath(raw)
    if path.is_absolute() or ".." in path.parts:  # abs-parts-ok: manifest path is repo-relative by contract
        raise ReleaseManifestError(f"page path must stay inside the repository: {raw}")
    if path.suffix != ".md" or path.name.endswith((".en.md", ".zh-Hans.md")):
        raise ReleaseManifestError(f"page path must be the canonical zh-TW .md file: {raw}")
    return path


def localized_path(canonical: PurePosixPath, locale: str) -> PurePosixPath:
    if locale not in LOCALE_SUFFIX:
        raise ReleaseManifestError(f"unsupported locale: {locale}")
    suffix = LOCALE_SUFFIX[locale]
    return canonical.with_name(f"{canonical.stem}{suffix}.md")


def _external_urls(text: str, source: str) -> set[str]:
    visible = strip_code_blocks(text, source=source)
    urls = {match.group(0).rstrip(".,;:!?") for match in URL_RE.finditer(visible)}
    # Each README opens the site and its about page in its own language, and the badge
    # that leads there is translated. Treat only those exact addresses as equivalent.
    site = "https://wenyuchiou.github.io/awesome-agentic-ai-zh/"
    same = {f"{site}{locale}/{page}": site + page for locale in ("en", "zh-Hans") for page in ("", "about/")}
    return {same.get(url, SITE_BADGE_RE.sub("", url)) for url in urls}


def _heading(text: str, source: str) -> str:
    match = H1_RE.search(text)
    if not match:
        raise ReleaseManifestError(f"release page has no H1 heading: {source}")
    return match.group(1).strip()


def _body_key_and_candidates(text: str, source: str) -> tuple[str, list[str]]:
    """Return normalized body prose and candidate snippets for PDF verification."""
    heading = H1_RE.search(text)
    if not heading:
        raise ReleaseManifestError(f"release page has no H1 heading: {source}")
    visible = strip_code_blocks(text[heading.end() :], source=source)
    body_key = _heading_key(visible)
    candidates: list[str] = []
    for raw_line in visible.splitlines():
        line = raw_line.strip()
        if not line or line.startswith(("#", "<", "![", "[", "---", "|")):
            continue
        marker = _heading_key(line)[:40]
        if len(marker) >= 16 and marker not in candidates:
            candidates.append(marker)
    if not candidates:
        raise ReleaseManifestError(f"release page has no extractable body marker: {source}")
    return body_key, candidates


def validate_pages_manifest(*, strict_urls: bool = False) -> dict[str, Any]:
    manifest = load_yaml(PAGES_MANIFEST)
    if manifest.get("schema_version") != 1:
        raise ReleaseManifestError("release/pages.yml schema_version must be 1")

    locales = manifest.get("locales")
    if not isinstance(locales, dict) or tuple(locales) != LOCALES:
        raise ReleaseManifestError(f"release locales must appear once in this order: {LOCALES}")
    for locale in LOCALES:
        config = locales[locale]
        if not isinstance(config, dict):
            raise ReleaseManifestError(f"locale {locale} must be a mapping")
        for field in ("html_lang", "title", "subtitle"):
            if not isinstance(config.get(field), str) or not config[field].strip():
                raise ReleaseManifestError(f"locale {locale} needs {field}")

    pages = manifest.get("pages")
    if not isinstance(pages, list) or not pages:
        raise ReleaseManifestError("release/pages.yml needs an ordered pages list")
    ids: list[str] = []
    paths: list[str] = []
    normalized_pages: list[dict[str, Any]] = []
    body_keys: dict[tuple[str, str], str] = {}
    body_candidates: dict[tuple[str, str], list[str]] = {}
    for row in pages:
        if not isinstance(row, dict):
            raise ReleaseManifestError("every page entry must be a mapping")
        page_id = row.get("id")
        if not isinstance(page_id, str) or not re.fullmatch(r"[a-z0-9][a-z0-9-]*", page_id):
            raise ReleaseManifestError(f"invalid page id: {page_id!r}")
        canonical = _safe_canonical_path(row.get("path"))
        ids.append(page_id)
        paths.append(canonical.as_posix())
        localized: dict[str, str] = {}
        url_sets: dict[str, set[str]] = {}
        headings: dict[str, str] = {}
        for locale in LOCALES:
            relative = localized_path(canonical, locale)
            absolute = ROOT / relative
            if not absolute.is_file():
                raise ReleaseManifestError(f"missing {locale} release page: {relative}")
            text = absolute.read_text(encoding="utf-8")
            localized[locale] = relative.as_posix()
            headings[locale] = _heading(text, relative.as_posix())
            body_key, candidates = _body_key_and_candidates(text, relative.as_posix())
            body_keys[(page_id, locale)] = body_key
            body_candidates[(page_id, locale)] = candidates
            url_sets[locale] = _external_urls(without_own_language(text, locale), relative.as_posix())
        if strict_urls:
            canonical_urls = url_sets["zh-TW"]
            for locale in LOCALES[1:]:
                if url_sets[locale] != canonical_urls:
                    missing = sorted(canonical_urls - url_sets[locale])
                    extra = sorted(url_sets[locale] - canonical_urls)
                    raise ReleaseManifestError(
                        f"external URL drift in {page_id} ({locale}); missing={missing}, extra={extra}"
                    )
        normalized_pages.append(
            {
                "id": page_id,
                "path": canonical.as_posix(),
                "localized": localized,
                "headings": headings,
            }
        )

    if len(ids) != len(set(ids)):
        raise ReleaseManifestError("release page ids must be unique")
    if len(paths) != len(set(paths)):
        raise ReleaseManifestError("release page paths must be unique")
    missing_ids = sorted(REQUIRED_PAGE_IDS - set(ids))
    if missing_ids:
        raise ReleaseManifestError(f"release page manifest is missing required ids: {missing_ids}")

    for page in normalized_pages:
        page_id = page["id"]
        page["body_markers"] = {}
        for locale in LOCALES:
            marker = next(
                (
                    candidate
                    for candidate in body_candidates[(page_id, locale)]
                    if all(
                        candidate not in body_keys[(other_id, locale)]
                        for other_id in ids
                        if other_id != page_id
                    )
                ),
                None,
            )
            if marker is None:
                raise ReleaseManifestError(
                    f"release page has no body marker unique to its page: {page_id} ({locale})"
                )
            page["body_markers"][locale] = marker

    manifest["pages"] = normalized_pages
    return manifest


def validate_notes_manifest(*, expected_version: str | None = None) -> dict[str, Any]:
    manifest = load_yaml(NOTES_MANIFEST)
    if manifest.get("schema_version") != 1:
        raise ReleaseManifestError("release/notes.yml schema_version must be 1")
    release_version = manifest.get("release_version")
    if not isinstance(release_version, str):
        raise ReleaseManifestError("release/notes.yml needs release_version")
    validate_version(release_version)
    if expected_version is not None and release_version != expected_version:
        raise ReleaseManifestError(
            f"release notes target {release_version}, not requested version {expected_version}"
        )
    changes = manifest.get("changes")
    if not isinstance(changes, list) or not changes:
        raise ReleaseManifestError("release/notes.yml needs at least one change")
    ids: list[str] = []
    for row in changes:
        if not isinstance(row, dict):
            raise ReleaseManifestError("every release change must be a mapping")
        change_id = row.get("id")
        if not isinstance(change_id, str) or not re.fullmatch(r"[a-z0-9][a-z0-9-]*", change_id):
            raise ReleaseManifestError(f"invalid release change id: {change_id!r}")
        ids.append(change_id)
        for field in ("category", *LOCALES):
            if not isinstance(row.get(field), str) or not row[field].strip():
                raise ReleaseManifestError(f"release change {change_id} needs {field}")
        links = row.get("links")
        if not isinstance(links, list) or not links:
            raise ReleaseManifestError(f"release change {change_id} needs shared links")
        if any(not isinstance(link, str) or not link.startswith("https://") for link in links):
            raise ReleaseManifestError(f"release change {change_id} has an invalid shared link")
        if len(links) != len(set(links)):
            raise ReleaseManifestError(f"release change {change_id} repeats a shared link")
    if len(ids) != len(set(ids)):
        raise ReleaseManifestError("release change ids must be unique")
    return manifest


def asset_name(version: str, locale: str) -> str:
    validate_version(version)
    if locale not in LOCALES:
        raise ReleaseManifestError(f"unsupported locale: {locale}")
    return f"awesome-agentic-ai-zh-{version}-{locale}.pdf"


def _strip_front_matter(text: str) -> str:
    return FRONT_MATTER_RE.sub("", text, count=1)


def _expand_details(text: str) -> str:
    def summary(match: re.Match[str]) -> str:
        label = re.sub(r"\s+", " ", match.group(1)).strip()
        return f"\n### {label}\n"

    return DETAILS_TAG_RE.sub("", SUMMARY_RE.sub(summary, text))


def _strip_remote_images(text: str) -> str:
    """Keep release builds offline and omit badges or contributor mosaics."""
    return REMOTE_HTML_IMAGE_RE.sub("", REMOTE_MARKDOWN_IMAGE_RE.sub("", text))


def _link_inside_pdf(text: str, source: str, chapters: dict[str, str], owners: dict[str, list[str]]) -> str:
    """Send links to a chapter of this PDF, or to GitHub. Readers have no source files."""

    def replace(match: re.Match[str]) -> str:
        if match["keep"]:
            return match[0]
        target = posixpath.normpath(posixpath.join(posixpath.dirname(source), match["path"]))
        fragment = match["fragment"]
        if target not in chapters:
            return match["open"] + SOURCE_ROOT + target + (f"#{fragment}" if fragment else "")
        # Two chapters can use the same id, and an id that a heading gets later is not known here.
        # Then the start of the right chapter is safer.
        return f"{match['open']}#{fragment if owners.get(fragment) == [target] else chapters[target]}"

    return LOCAL_LINK_RE.sub(replace, text)


def assemble_markdown(locale: str, version: str) -> str:
    validate_version(version)
    manifest = validate_pages_manifest()
    config = manifest["locales"][locale]
    title = str(config["title"]).replace('"', '\\"')
    cover_title = html.escape(str(config["title"]))
    cover_subtitle = html.escape(str(config["subtitle"]))
    lines = [
        "---",
        f'pagetitle: "{title} — {version}"',
        f'lang: "{config["html_lang"]}"',
        "toc: true",
        "toc-depth: 2",
        "---",
        "",
        '<div class="release-cover">',
        f"<h1>{cover_title}</h1>",
        f"<p>{cover_subtitle}</p>",
        f"<p><strong>{html.escape(version)}</strong></p>",
        '<span class="release-meta">@WenyuChiou</span>',
        "</div>",
        "",
    ]
    chapters = {page["localized"][locale]: f"release-{page['id']}" for page in manifest["pages"]}
    sources = {path: (ROOT / path).read_text(encoding="utf-8") for path in chapters}
    owners: dict[str, list[str]] = {}
    for path, text in sources.items():
        for name in set(HTML_ID_RE.findall(text)):
            owners.setdefault(name, []).append(path)
    for page in manifest["pages"]:
        relative = page["localized"][locale]
        text = _link_inside_pdf(sources[relative], relative, chapters, owners)
        text = _strip_remote_images(_expand_details(_strip_front_matter(text))).strip()
        text = LOCAL_BANNER_IMAGE_RE.sub(r"\g<embed>\2.png", text)
        lines.extend(
            [
                f'<div class="release-page-break" id="{chapters[relative]}"></div>',
                "",
                f"<!-- release-page:{page['id']} source:{relative} -->",
                "",
                text,
                "",
            ]
        )
    return "\n".join(lines).rstrip() + "\n"


def render_notes(version: str, *, sha: str | None = None) -> str:
    validate_version(version)
    manifest = validate_notes_manifest(expected_version=version)
    labels = {
        "zh-TW": ("繁體中文", "來源"),
        "zh-Hans": ("简体中文", "来源"),
        "en": ("English", "source"),
    }
    lines = [f"# {version} — 三語正式版 / Trilingual release", ""]
    for locale in LOCALES:
        heading, source = labels[locale]
        lines.extend([f"## {heading}", ""])
        for change in manifest["changes"]:
            links = " · ".join(
                f"[{source} {index}]({url})"
                for index, url in enumerate(change["links"], start=1)
            )
            lines.append(
                f"- `{change['category']}` {change[locale]} {links}"
            )
        lines.append("")
    if sha:
        if not re.fullmatch(r"[0-9a-f]{40}", sha):
            raise ReleaseManifestError("release SHA must be a full lowercase 40-character commit")
        lines.extend(["---", "", f"Source commit: [`{sha}`](https://github.com/WenyuChiou/awesome-agentic-ai-zh/commit/{sha})", ""])
    return "\n".join(lines).rstrip() + "\n"


def _heading_key(value: str) -> str:
    # A PDF body can contain an unrelated `[` thousands of characters before a
    # later `](...)`. Never let Markdown cleanup swallow across line breaks.
    value = re.sub(r"!?\[([^\]\n]*)\]\([^\)\n]*\)", r"\1", value)
    value = re.sub(r"</?[A-Za-z][^>\n]*>", "", value)
    value = html.unescape(value)
    value = unicodedata.normalize("NFKC", value)
    return "".join(char.lower() for char in value if char.isalnum())


def prepare_pdf_html(source: str) -> str:
    """Reject unparsed emphasis and mark wide tables; preserve source content."""
    offsets = [0]
    for line in source.splitlines(keepends=True):
        offsets.append(offsets[-1] + len(line))
    replacements: list[tuple[int, int, str]] = []

    class Tables(HTMLParser):
        def __init__(self) -> None:
            super().__init__(convert_charrefs=False)
            self.tables: list[dict[str, Any]] = []
            self.ignored_depth = 0

        def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
            if tag in {"code", "pre", "script", "style"}:
                self.ignored_depth += 1
            if tag == "table":
                line, column = self.getpos()
                self.tables.append({"start": offsets[line - 1] + column,
                                    "tag": self.get_starttag_text(),
                                    "attrs": attrs,
                                    "columns": 0, "first_done": False, "in_row": False})
            elif self.tables:
                table = self.tables[-1]
                if tag == "tr" and not table["first_done"]:
                    table["in_row"] = True
                elif tag in ("th", "td") and table["in_row"]:
                    span = dict(attrs).get("colspan", "1")
                    try:
                        count = int(span or "1")
                    except ValueError as exc:
                        raise ReleaseManifestError("invalid PDF table colspan") from exc
                    if count < 1:
                        raise ReleaseManifestError("invalid PDF table colspan")
                    table["columns"] += count

        def handle_endtag(self, tag: str) -> None:
            if tag in {"code", "pre", "script", "style"} and self.ignored_depth:
                self.ignored_depth -= 1
            if not self.tables:
                return
            table = self.tables[-1]
            if tag == "tr" and table["in_row"]:
                table["in_row"] = False
                table["first_done"] = True
            elif tag == "table":
                table = self.tables.pop()
                if table["columns"] < 8:
                    return
                original = table["tag"]
                actual_classes = [value for key, value in table["attrs"] if key == "class"]
                if actual_classes:
                    if len(actual_classes) != 1:
                        raise ReleaseManifestError("duplicate PDF table class attribute")
                    # Tokenize whole attributes, consuming quoted values before
                    # moving on. A data-class name or class= inside a title must
                    # never be treated as the actual class attribute.
                    tokens = re.finditer(
                        r'''\s+([^\s=/>]+)(?:\s*=\s*("[^"]*"|'[^']*'|[^\s>]+))?''',
                        original,
                    )
                    parsed = next((item for item in tokens
                                   if item.group(1).casefold() == "class"), None)
                    if (parsed is None or not parsed.group(2)
                            or parsed.group(2)[0] not in "\"'"):
                        raise ReleaseManifestError("PDF table class must be quoted")
                    if "release-wide-table" in (actual_classes[0] or "").split():
                        return
                    end = parsed.end(2) - 1  # Preserve the original closing quote.
                    changed = original[:end] + " release-wide-table" + original[end:]
                else:
                    # Pandoc's generated table tags and the raw curriculum
                    # tables use either no class or a quoted class attribute.
                    changed = original[:-1] + ' class="release-wide-table">'
                replacements.append((table["start"], len(original), changed))

        def handle_data(self, data: str) -> None:
            if not self.ignored_depth and re.search(r"\*\*[^*\n]+\*\*", data):
                snippet = " ".join(data.split())[:100]
                raise ReleaseManifestError(f"unparsed Markdown emphasis in PDF HTML: {snippet}")

    parser = Tables()
    parser.feed(source)
    parser.close()
    if parser.tables:
        raise ReleaseManifestError("unclosed table in generated PDF HTML")
    for start, length, replacement in sorted(replacements, reverse=True):
        source = source[:start] + replacement + source[start + length:]
    return source


def validate_pdf_geometry(xml: str, *, name: str) -> dict[str, int]:
    """Reject text outside physical pages, including landscape pages.

    This checks bounds, not typography, cell overlap, images, or semantic truth;
    representative visual inspection remains a separate release gate.
    """
    try:
        root = ET.fromstring(xml)
        pages = [item for item in root.iter() if item.tag.rsplit("}", 1)[-1] == "page"]
        if not pages:
            raise ValueError("no page geometry")
        words = 0
        for index, page in enumerate(pages, 1):
            width, height = (float(page.attrib[key]) for key in ("width", "height"))
            if not all(math.isfinite(value) and value > 0 for value in (width, height)):
                raise ValueError(f"invalid page dimensions on page {index}")
            for word in page.iter():
                if word.tag.rsplit("}", 1)[-1] != "word":
                    continue
                x0, y0, x1, y1 = (float(word.attrib[key])
                                  for key in ("xMin", "yMin", "xMax", "yMax"))
                if (not all(math.isfinite(value) for value in (x0, y0, x1, y1))
                        or x0 > x1 or y0 > y1):
                    raise ValueError(f"invalid word geometry on page {index}")
                # Half a PDF point allows extractor rounding, not cropped text.
                if x0 < -0.5 or y0 < -0.5 or x1 > width + 0.5 or y1 > height + 0.5:
                    raise ValueError(f"text outside page {index}: {word.text!r}")
                words += 1
        if not words:
            raise ValueError("no word geometry")
        return {"pages": len(pages), "words": words}
    except (ET.ParseError, KeyError, ValueError) as exc:
        raise ReleaseManifestError(f"{name} has invalid or clipped text geometry: {exc}") from exc


def validate_pdfs(version: str, dist: Path, *, pdftotext: str = "pdftotext") -> dict[str, Any]:
    manifest = validate_pages_manifest()
    binary = shutil.which(pdftotext)
    if not binary:
        raise ReleaseManifestError(f"cannot find PDF text extractor: {pdftotext}")
    result: dict[str, Any] = {"version": version, "assets": {}}
    for locale in LOCALES:
        name = asset_name(version, locale)
        path = dist / name
        if not path.is_file() or path.stat().st_size < 10_000:
            raise ReleaseManifestError(f"missing or implausibly small PDF: {path}")
        extracted = subprocess.run(
            [binary, "-layout", str(path), "-"],
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        ).stdout.decode("utf-8", errors="replace")
        extracted_key = _heading_key(extracted)
        missing: list[str] = []
        for page in manifest["pages"]:
            heading_marker = _heading_key(page["headings"][locale])[:24]
            body_marker = page["body_markers"][locale]
            if (
                len(heading_marker) < 4
                or heading_marker not in extracted_key
                or body_marker not in extracted_key
            ):
                missing.append(f"{page['id']}:{page['headings'][locale]}")
        if missing:
            raise ReleaseManifestError(f"{name} is missing page headings: {missing}")
        if locale == "en" and re.search(
            r"(?im)\b(?:Deskto[ \t]*\r?\n[ \t]*p|Recommen[ \t]*\r?\n[ \t]*dation)\b",
            extracted,
        ):
            raise ReleaseManifestError(
                f"{name} splits an English table label across lines"
            )
        cjk_count = len(CJK_RE.findall(extracted))
        if locale == "en" and cjk_count > max(200, len(extracted) // 100):
            raise ReleaseManifestError(
                f"{name} contains too much CJK text for the English edition: {cjk_count} characters"
            )
        geometry_xml = subprocess.run(
            [binary, "-bbox-layout", str(path), "-"], check=True,
            stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        ).stdout.decode("utf-8", errors="strict")
        geometry = validate_pdf_geometry(geometry_xml, name=name)
        result["assets"][locale] = {
            "name": name,
            "bytes": path.stat().st_size,
            "extracted_characters": len(extracted),
            "cjk_characters": cjk_count,
            "headings_verified": len(manifest["pages"]),
            "body_markers_verified": len(manifest["pages"]),
            "geometry_pages_verified": geometry["pages"],
            "geometry_words_verified": geometry["words"],
        }
    return result


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)

    validate = sub.add_parser("validate", help="validate both manifests and every locale path")
    validate.add_argument("--strict-urls", action="store_true")
    validate.add_argument("--version")

    version = sub.add_parser("validate-version", help="validate a calendar release tag")
    version.add_argument("--version", required=True)

    listing = sub.add_parser("list-pages", help="print ordered source paths for one locale")
    listing.add_argument("--locale", required=True, choices=LOCALES)

    asset = sub.add_parser("asset-name", help="print the contracted PDF filename")
    asset.add_argument("--version", required=True)
    asset.add_argument("--locale", required=True, choices=LOCALES)

    assemble = sub.add_parser("assemble", help="expand details and assemble one PDF source")
    assemble.add_argument("--version", required=True)
    assemble.add_argument("--locale", required=True, choices=LOCALES)
    assemble.add_argument("--output", required=True, type=Path)

    notes = sub.add_parser("render-notes", help="render all three release-note sections")
    notes.add_argument("--version", required=True)
    notes.add_argument("--sha")
    notes.add_argument("--output", required=True, type=Path)

    html = sub.add_parser("prepare-html", help="mark wide generated PDF tables for landscape pages")
    html.add_argument("--input", required=True, type=Path)
    html.add_argument("--output", required=True, type=Path)

    pdfs = sub.add_parser("validate-pdfs", help="verify all three named PDF assets")
    pdfs.add_argument("--version", required=True)
    pdfs.add_argument("--dist", default=ROOT / "dist", type=Path)
    pdfs.add_argument("--pdftotext", default="pdftotext")
    pdfs.add_argument("--json", type=Path)
    return parser


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    args = build_parser().parse_args(argv)
    try:
        if args.command == "validate":
            pages = validate_pages_manifest(strict_urls=args.strict_urls)
            notes = validate_notes_manifest(expected_version=args.version)
            print(
                f"Release manifests passed: {len(pages['pages'])} pages × 3 locales, "
                f"{len(notes['changes'])} trilingual changes."
            )
        elif args.command == "validate-version":
            validate_version(args.version)
            print(args.version)
        elif args.command == "list-pages":
            manifest = validate_pages_manifest()
            print("\n".join(page["localized"][args.locale] for page in manifest["pages"]))
        elif args.command == "asset-name":
            print(asset_name(args.version, args.locale))
        elif args.command == "assemble":
            _write(args.output, assemble_markdown(args.locale, args.version))
            print(args.output)
        elif args.command == "render-notes":
            _write(args.output, render_notes(args.version, sha=args.sha))
            print(args.output)
        elif args.command == "prepare-html":
            _write(args.output, prepare_pdf_html(args.input.read_text(encoding="utf-8")))
            print(args.output)
        elif args.command == "validate-pdfs":
            payload = validate_pdfs(args.version, args.dist, pdftotext=args.pdftotext)
            if args.json:
                _write(args.json, json.dumps(payload, ensure_ascii=False, indent=2) + "\n")
            print(json.dumps(payload, ensure_ascii=False))
        return 0
    except (ReleaseManifestError, OSError, subprocess.CalledProcessError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
