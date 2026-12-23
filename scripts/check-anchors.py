#!/usr/bin/env python3
"""
Internal anchor validator.

掃所有 .md 內的 cross-file + same-file anchor link，驗 anchor 真實存在於
target file 的 H1-H6 或明示 `<a id>`／`<a name>`。Markdown heading 使用
GitHub slug 規則；HTML ID 保持瀏覽器實際使用的精確值。
沒有 anchor 的相對連結和圖片，則驗目標檔案真的存在。

Usage:
    python scripts/check-anchors.py [--strict]

Exit codes:
    0 — 全部 anchor 都 valid
    1 — 有 broken anchor（strict mode）/ 一律 0（non-strict）

排除：.ai/, book/, node_modules/, .git/, archives/ 目錄。

mirror 檔（*.en.md / *.zh-Hans.md）**現在也驗**——歷史上曾排除（理由是
「漸進翻譯、anchor 可能晚於 zh-TW 同步」），但該豁免讓 97 個壞掉的對外
anchor 在 39 個 mirror 檔裡無聲累積（2026-05 P3e 清查）。全部修好後改為
強制驗，mirror outbound anchor 從此跟 canonical 同標準、回歸即時擋下。
"""

from __future__ import annotations

import argparse
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote

# --- Config ---
# '.claude' holds git worktrees (.claude/worktrees/<name>/), each a full second copy
# of the tree. This walker uses Path.rglob, which — unlike glob.glob — descends into
# dot-directories, so a stray worktree doubles the work and can fail the build on a
# stale copy nobody is editing. Found 2026-08-02 alongside the same bug in
# zh-hans-localize.py and check-2026-freshness.py.
EXCLUDE_DIRS = {'.ai', 'book', 'node_modules', '.git', '.claude', 'archives', '.coord', '_build', '_site'}
EXCLUDE_PATTERNS: list[str] = []  # mirror files now validated (see module docstring)

# Markdown link with anchor: [text](path.md#anchor) or [text](#anchor)
# Anchor part: starts with # then any non-) char
ANCHOR_LINK_RE = re.compile(r'\[([^\]]+)\]\(([^)]*?)#([^)]+)\)')
# The same link written as HTML, as on a button or a card of the course map.
HTML_ANCHOR_LINK_RE = re.compile(r'<a\b[^>]*?\shref\s*=\s*["\']([^"\'#]*)#([^"\']+)["\']', re.IGNORECASE)

# Relative link or image without an anchor, in Markdown or HTML. GitHub answers 404
# when the file is missing; the site quietly falls back to the canonical page, so a
# link to a translation that was never written looks fine there.
FILE_LINK_RE = re.compile(
    r'\]\(\s*<?([^()\s<>#]+)>?(?:\s+"[^"]*")?\s*\)'
    r'|\b(?:href|src)\s*=\s*["\']([^"\'#]+)["\']',
    re.IGNORECASE,
)
INLINE_CODE_RE = re.compile(r'`[^`\n]*`')
# URL schemes, protocol-relative and site-root paths, and ${...} placeholders.
NOT_A_REPO_PATH_RE = re.compile(r'[a-z][a-z0-9+.-]*:|/|\$\{', re.IGNORECASE)

# Markdown header: ## or ### etc., capture H2-H6
# Decorative course icons have empty alt text and add no words to the heading.
HEADER_RE = re.compile(
    r'^(#{1,6})[ \t]+(?:<img class="course-symbol" [^>\n]* alt="">[ \t]+)?(.+?)[ \t]*$',
    re.MULTILINE,
)

# NOTE: a `CODE_FENCE_RE = re.compile(r'^```')` used to live here. It was never
# referenced — strip_code_blocks did its own `line.startswith` — and it encodes
# the fence rule that issue #95 proved wrong (any ``` opens or closes). Removed
# rather than left as a trap. The fence parser now lives in md_fences.py,
# shared by every gate (issue #97).


def slugify(text: str) -> str:
    """
    GitHub-style anchor slug (matches github-slugger npm package).

    Critical: GitHub does NOT collapse consecutive whitespace — each space
    becomes its own hyphen. So "Foo — Bar" (space em-dash space, em-dash
    removed) → "foo  bar" (2 spaces) → "foo--bar" (2 hyphens).

    Steps:
    1. Strip leading/trailing whitespace
    2. Lowercase ASCII (preserve Chinese characters)
    3. Remove emoji and other symbols (broad Unicode ranges including ⭐ U+2B50)
    4. Remove CJK punctuation: · ／ 「 」 、 （ ） 【 】 《 》 〈 〉 〔 〕
    5. Remove ASCII punctuation: . , : ; ! ? " ' / \\ ` ( ) — – etc.
       Keep: word chars, whitespace, hyphen, Chinese chars
    6. Replace EACH space with hyphen (one-to-one, no collapse)

    Does NOT strip leading/trailing hyphens (matches GitHub behaviour —
    a leading hyphen from a removed emoji at heading start IS preserved).
    """
    s = text.strip()
    # Lowercase ASCII (Chinese unaffected)
    s = s.lower()
    # Remove emoji & misc symbols
    # Ranges:
    #   U+1F000-U+1FFFF — emoji / pictographs
    #   U+2600-U+27BF   — misc symbols + dingbats (☀-➿)
    #   U+2300-U+23FF   — misc technical (⌀-⏿)
    #   U+2B00-U+2BFF   — misc symbols and arrows (⬀-⯿, includes ⭐)
    #   U+2900-U+297F   — supplemental arrows-B (⤀-⥿)
    s = re.sub(
        r'[\U0001F000-\U0001FFFF☀-➿⌀-⏿⬀-⯿⤀-⥿]',
        '',
        s,
    )
    # Remove CJK punctuation
    s = re.sub(r'[·／「」、（）【】《》〈〉〔〕]', '', s)
    # Remove ASCII punctuation (keep word chars, whitespace, hyphen, Chinese)
    s = re.sub(r"[^\w\s\-一-鿿]", '', s)
    # Each space → hyphen (NO collapse; matches github-slugger)
    s = s.replace(' ', '-')
    return s


# The fence parser lives in md_fences.py so every gate shares ONE implementation.
# Six scripts used to carry their own copy; each was wrong in at least one way and
# one of them shipped #95 (four headings rendering as code on the published site
# while every gate read green). sys.path insert so this resolves whether the script
# is run directly (scripts/ is already on the path) or exec'd via importlib by a test.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from md_fences import strip_code_blocks  # noqa: E402  — re-exported for callers


class _ExplicitAnchorParser(HTMLParser):
    """Collect exact ``id``/``name`` values from real ``<a>`` attributes."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.anchors: set[str] = set()

    def handle_starttag(
        self, tag: str, attrs: list[tuple[str, str | None]]
    ) -> None:
        if tag.lower() != "a":
            return
        for attr_name, value in attrs:
            if attr_name.lower() in {"id", "name"} and value:
                self.anchors.add(value)


def collect_heading_anchors(content: str) -> set[str]:
    """Generated GitHub-style slugs for visible Markdown H1-H6 headings."""
    visible = strip_code_blocks(content)
    return {slugify(m.group(2)) for m in HEADER_RE.finditer(visible)}


def collect_explicit_anchors(content: str) -> set[str]:
    """Exact visible ``<a id>`` and ``<a name>`` values; never slugified.

    An explicit HTML fragment is a literal browser target. For example,
    ``<a id="Foo.Bar">`` is reached by ``#Foo.Bar``—not by ``#foobar``.
    Parsing attributes also prevents ``data-id`` and ``data-name`` from being
    mistaken for real targets.
    """
    parser = _ExplicitAnchorParser()
    parser.feed(strip_code_blocks(content))
    parser.close()
    return parser.anchors


def collect_anchors(content: str) -> set[str]:
    """All visible targets: generated heading slugs plus exact HTML anchors.

    Code blocks are stripped first. Without that, a `## Heading` shown INSIDE a
    fenced example counts as a real anchor target, so a link pointing at a
    heading that only exists in a code sample validates green while the browser
    finds nothing to jump to. That was 642 phantom targets across this repo
    (issue #97); no live link depended on one, which is why it stayed invisible.

    The LINK side has been stripped since #95 — this is the TARGET side, and it
    was the half nobody had connected.
    """
    return collect_heading_anchors(content) | collect_explicit_anchors(content)


def anchor_exists(content: str, fragment: str) -> bool:
    """Match explicit fragments exactly, or headings by generated slug rules."""
    return (
        fragment in collect_explicit_anchors(content)
        or slugify(fragment) in collect_heading_anchors(content)
    )


def named_differently_on_github(content: str, fragment: str) -> bool:
    """True when only the site has this anchor, so the link does nothing on GitHub.

    GitHub keeps the space after a course icon and the invisible U+FE0F inside
    some emoji: ``## <img ...> License`` is ``#-license`` there, not ``#license``.
    An explicit ``<a id>`` above the heading works in both places.
    """
    if fragment in collect_explicit_anchors(content):
        return False
    visible = strip_code_blocks(content)
    same_in_both = {
        slugify(m.group(2)) for m in HEADER_RE.finditer(visible)
        if '<img' not in m.group(0) and '\ufe0f' not in m.group(0)
    }
    return slugify(fragment) not in same_in_both


def parse_anchor_links(content: str, file_path: Path) -> list[tuple[int, str, str]]:
    """
    Extract (line_no, target_file, anchor) tuples from anchor-style links.
    Skips matches inside code blocks.
    """
    clean = strip_code_blocks(content, source=str(file_path))
    results = []
    for lineno, line in enumerate(clean.split('\n'), 1):
        links = [m.group(2, 3) for m in ANCHOR_LINK_RE.finditer(line)]
        links += HTML_ANCHOR_LINK_RE.findall(INLINE_CODE_RE.sub('', line))
        for target_raw, anchor in links:
            target_raw, anchor = target_raw.strip(), anchor.strip()
            # Skip external URLs (http://..., https://...)
            if target_raw.startswith(('http://', 'https://')):
                continue
            results.append((lineno, target_raw, anchor))
    return results


def missing_link_targets(content: str, path: Path) -> list[tuple[int, str]]:
    """Return (line_no, target) for anchor-free relative links to a missing file."""
    clean = strip_code_blocks(content, source=str(path))
    missing = []
    for lineno, line in enumerate(clean.split('\n'), 1):
        for m in FILE_LINK_RE.finditer(INLINE_CODE_RE.sub('', line)):
            target = (m.group(1) or m.group(2)).strip()
            if NOT_A_REPO_PATH_RE.match(target):
                continue
            if not (path.parent / unquote(target.split('?')[0])).exists():
                missing.append((lineno, target))
    return missing


def should_skip(path: Path, repo_root: Path) -> bool:
    """Skip excluded dirs. Mirror files are validated (EXCLUDE_PATTERNS
    is empty by default; kept as a hook if a pattern ever needs re-adding)."""
    # Match on the path RELATIVE to the repo root. Testing path.parts instead
    # matches directory names anywhere in the ABSOLUTE path, so a checkout under
    # e.g. `.claude/worktrees/<name>/` skips every file and the gate reports a
    # silent all-clear. See the 2026-08-02 CHANGELOG entry — the same bug shipped
    # in check-locale-links.py and was live in check-catalog-counts.py.
    if any(part in EXCLUDE_DIRS for part in path.relative_to(repo_root).parts):
        return True
    for pat in EXCLUDE_PATTERNS:
        if path.name.endswith(pat):
            return True
    return False


def validate_file(path: Path, repo_root: Path) -> list[tuple[Path, int, str]]:
    """Validate anchors in one file. Returns list of (file, lineno, message)."""
    broken = []
    content = path.read_text(encoding='utf-8')
    own_content: str | None = None  # lazy; keeps exact HTML IDs separate from slugs

    # Repo-relative, matching every other diagnostic this script prints.
    try:
        rel_for_msgs = path.relative_to(repo_root)
    except ValueError:
        rel_for_msgs = path

    for lineno, target_raw, anchor in parse_anchor_links(content, rel_for_msgs):
        if target_raw == '':
            # Same-file anchor [text](#section)
            if own_content is None:
                own_content = content
            if not anchor_exists(own_content, anchor):
                broken.append((path, lineno, f'same-file anchor not found: #{anchor}'))
            elif named_differently_on_github(own_content, anchor):
                broken.append((path, lineno, f'needs <a id="{anchor}"></a> to work on GitHub'))
        else:
            # Cross-file: resolve target path relative to current file
            tgt_path = (path.parent / target_raw).resolve()
            try:
                tgt_path.relative_to(repo_root)
            except ValueError:
                # Target outside repo (shouldn't happen for relative .md links)
                continue
            if not tgt_path.exists():
                broken.append((path, lineno, f'target file not found: {target_raw}'))
                continue
            target_content = tgt_path.read_text(encoding='utf-8')
            if not anchor_exists(target_content, anchor):
                broken.append(
                    (path, lineno, f'anchor not found in {target_raw}: #{anchor}')
                )
            elif named_differently_on_github(target_content, anchor):
                broken.append(
                    (path, lineno, f'{target_raw} needs <a id="{anchor}"></a> to work on GitHub')
                )
    for lineno, target in missing_link_targets(content, path):
        broken.append((path, lineno, f'target file not found: {target}'))
    return broken


def main() -> int:
    # Force UTF-8 stdout so Chinese chars print correctly on Windows / older CI
    if hasattr(sys.stdout, 'reconfigure'):
        try:
            sys.stdout.reconfigure(encoding='utf-8', errors='replace')
        except Exception:
            pass

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--strict', action='store_true', help='Exit 1 on broken anchors')
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parent.parent
    all_broken: list[tuple[Path, int, str]] = []

    for md in sorted(repo_root.rglob('*.md')):
        if should_skip(md, repo_root):
            continue
        try:
            all_broken.extend(validate_file(md, repo_root))
        except Exception as e:
            print(f'⚠ {md.relative_to(repo_root)}: scan error: {e}', file=sys.stderr)

    if not all_broken:
        print('✓ All internal links and anchors valid.')
        return 0

    for path, lineno, msg in all_broken:
        rel = path.relative_to(repo_root)
        prefix = '❌ ' if args.strict else '::warning::'
        print(f'{prefix}{rel}:{lineno}: {msg}')
    print(f'\nFound {len(all_broken)} broken internal link(s).')
    return 1 if args.strict else 0


if __name__ == '__main__':
    sys.exit(main())
