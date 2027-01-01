"""mkdocs build hooks for the awesome-agentic-ai-zh docs site.

Strips the hand-written GitHub-style language switcher from the
README pages when rendered by mkdocs.

Why: README.md / README.en.md / README.zh-Hans.md open with a
``<div align="right"> 繁體中文 | 简体中文 | English </div>`` block
whose links point at the *raw* sibling files (`./README.zh-Hans.md`
…). That is correct for GitHub file browsing, but on the rendered
mkdocs site those `.md` paths 404 (mkdocs builds them into
pages/dirs, and the block is raw HTML so mkdocs does not rewrite the
links). The site already has the proper in-site language selector
in the Material header (populated by mkdocs-static-i18n's
`extra.alternate`), so the inline block is both redundant and
broken there.

This hook removes ONLY the first ``<div align="right">…</div>``
block, and ONLY on the three README pages — so the GitHub-rendered
README is completely untouched (hooks run at mkdocs build time
only), and no tri-locale content edit is needed.
"""
from __future__ import annotations

import html as html_lib
import posixpath
import re
import unicodedata
from html.parser import HTMLParser
from urllib.parse import urlsplit

# The switcher is always the very first element of the README; the
# banner that follows is <div align="center"> (different), so a
# non-greedy first-match on align="right" is safe.
#
# Smoke test (local):
#   python scripts/build-docs-tree.py && python -m mkdocs build
#   grep -c 'align="right"' _build/site/index.html   # expect 0
# If the README switcher markup ever changes (e.g. gains a NESTED
# <div>, or becomes <p align="right">), this non-greedy pattern would
# stop at the inner </div> / not match — update it then. Failure mode
# is benign: the old (broken-on-site) switcher reappears, no build break.
_SWITCHER = re.compile(r'<div align="right">.*?</div>\s*', re.DOTALL)
# The root README is staged as `about.md` (see build-docs-tree.py), so the
# switcher-strip now targets the renamed page.
_LANGUAGE_SWITCHER_LINE = re.compile(
    r"(?m)^(?:>\s*)?(?:🌐\s*)?(?=[^\n]*\|)"
    r"(?=[^\n]*(?:繁體中文|繁中|Traditional Chinese|zh-TW))"
    r"(?=[^\n]*(?:简体中文|简中|Simplified Chinese|zh-Hans))"
    r"(?=[^\n]*(?:English|\bEN\b))(?=[^\n]*\.md(?:[)#\s|]|$))"
    r"[^\n]*\n?"
)

# Only the root README moves to about.md. A relative link can also point to
# a parent directory's README, so check the source depth before rewriting.
_README_LINK = re.compile(r'(\]\((?:\.\./)*)README((?:\.en|\.zh-Hans)?\.md)')
# "← Back to the main route" means the front page: the README on GitHub, the home page here.
_BACK_LINK = re.compile(r"(\[← [^\]]+\]\((?:\.\./)*)README((?:\.en|\.zh-Hans)?\.md\))")
_HTML_LINK = re.compile(
    r'(?P<prefix><a\b[^>]*?\bhref\s*=\s*)(?P<quote>["\'])'
    r'(?P<href>[^"\']+)(?P=quote)',
    re.IGNORECASE,
)
_UI_ASSET = re.compile(
    r'(?P<attr>\b(?:src|srcset)=")(?:\.\./)*'
    r'(?P<path>resources/ui/(?:brands|course)/[a-z-]+\.(?:svg|png|webp)|examples/dinner/screens/[\w.-]+\.png)(?=")'
)
_GITHUB_BLOB_ROOT = "https://github.com/WenyuChiou/awesome-agentic-ai-zh/blob/main/"
_THEME_SEARCH_SHARE = re.compile(
    r'(<a\b(?=[^>]*\bdata-md-component=["\']search-share["\'])'
    r'[^>]*?\bhref\s*=\s*)(["\'])javascript:void\(0\)\2',
    re.IGNORECASE,
)
_LANGUAGE_ALTERNATE_LINK = re.compile(
    r'\s*<link\b(?=[^>]*\brel=["\']alternate["\'])'
    r'(?=[^>]*\bhreflang=["\'][^"\']+["\'])[^>]*>\s*',
    re.IGNORECASE,
)
_PAGE_TITLE = re.compile(r"<h1\b[^>]*>")
# Same icon as the station has on the home page map.
_PAGE_TITLE_ICONS = {
    "resources/study-plan": "reading",
    "stages/00-foundations": "setup",
    "stages/01-llm-basics": "model",
    "stages/02-prompt-engineering": "prompt",
    "stages/tools-and-skills": "tools",
    "stages/03-tool-use-and-hello-agent": "tools",
    "stages/04-agent-frameworks": "branches",
    "stages/05-claude-code-ecosystem": "integrate",
    "stages/06-memory-rag": "memory",
    "stages/harness-and-loop": "key",
    "stages/review-and-trim": "check",
    "stages/07-multi-agent-production": "launch",
    "stages/07.5-advanced-agentic-concepts": "reading",
    "stages/08-agent-interfaces": "interface",
    "tracks/personal/A1-read-messages": "prompt",
    "tracks/personal/A2-check-calendar": "key",
    "tracks/personal/A3-save-the-method": "reading",
    "tracks/personal/A4-every-sunday": "workflow",
    "tracks/cli/A1-cli-intro": "knowledge-worker",
    "tracks/cli/code-and-test": "terminal",
    "tracks/cli/A2-cli-workflow": "reading",
    "tracks/cli/A3-cli-production": "check",
    "tracks/cli/github-lab": "branches",
    "resources/personal-assistant-reference": "reading",
    "resources/coding-agent-reference": "reading",
    "resources/agent-build-reference": "reading",
    "branches/for-researcher": "researcher",
    "branches/for-developer": "developer",
    "branches/for-student": "reading",
    "branches/for-teacher": "teacher",
    "branches/for-knowledge-worker": "knowledge-worker",
    "branches/for-everyday-users": "everyday-users",
}

# Markdown renders a standalone image as ``<p><img ...></p>``.  Diagram text is
# intentionally kept in the PNG so GitHub and the docs site show the same visual,
# but that also means a phone needs an obvious way to open the original pixels.
# Enhance only our teaching diagrams: badges, contributor images, sponsor buttons,
# and other external images must keep their existing links and loading behaviour.
_DIAGRAM_PARAGRAPH = re.compile(
    r'<p>\s*(?P<img><img\b[^>]*\bsrc=(?P<quote>["\'])'
    r'(?P<src>[^"\']*(?:resources/)?diagrams/[^"\']+)(?P=quote)[^>]*>)\s*</p>',
    re.IGNORECASE,
)
_DIAGRAM_IMAGE = re.compile(
    r'<img\b[^>]*\bsrc=(?P<quote>["\'])'
    r'(?P<src>[^"\']*(?:resources/)?diagrams/[^"\']+)(?P=quote)[^>]*>',
    re.IGNORECASE,
)
_ATTR = r'\s{0}\s*=\s*(["\'])(.*?)\1'
_ANIMATED_BANNERS = {"banner.svg", "banner.en.svg", "banner.zh-Hans.svg"}
_ANIMATED_ROLE_DIAGRAMS = {
    "branch-decision-tree.svg",
    "branch-decision-tree.en.svg",
    "branch-decision-tree.zh-Hans.svg",
}
_EAGER_DIAGRAMS = {
    "banner.png", "banner.en.png", "banner.zh-Hans.png", *_ANIMATED_BANNERS
}
_FULL_SIZE_LABELS = {
    "zh-TW": "開啟原圖（新分頁）",
    "en": "Open full-size image (new tab)",
    "zh-Hans": "打开原图（新标签页）",
}
# On a phone the words in a picture stay readable because it keeps its width and slides sideways.
_LEDGER_ZOOM_LABELS = {"zh-TW": "放大閱讀", "zh-Hans": "放大阅读", "en": "Zoom in"}
_LEDGER_DIAGRAM = re.compile(
    r"dinner-(?:roadmap|tools|flow|harness|loop)(?:\.en|\.zh-Hans)?\.png"
)
_SWIPE_LABELS = {
    "zh-TW": "左右滑動，看完整張圖",
    "en": "Swipe sideways to see it all",
    "zh-Hans": "左右滑动，看完整张图",
}
_BANNER_MOTION_LABELS = {
    "zh-TW": ("播放動畫", "停止動畫", "動畫已停用：系統偏好減少動態效果"),
    "en": ("Play animation", "Stop animation", "Animation disabled: reduced motion is on"),
    "zh-Hans": ("播放动画", "停止动画", "动画已停用：系统偏好减少动态效果"),
}
_BANNER_ROUTE_HINTS = {
    "zh-TW": "先學共用基礎，再選一條：A 用 Personal Agent，B 用 Coding Agent，C 自己做 Agent。",
    "en": "Start with the shared foundation. Then choose A: use a personal agent, "
    "B: use a coding agent, or C: build your own agent.",
    "zh-Hans": "先学共用基础，再选一条：A 用 Personal Agent，B 用 Coding Agent，C 自己做 Agent。",
}
_ROLE_ROUTE_HINTS = {
    "zh-TW": "依需求選一條延伸路線，不必全部走完。",
    "en": "Choose one extension for your needs; you do not need to follow every path.",
    "zh-Hans": "依需求选一条延伸路线，不必全部走完。",
}


def _attribute(tag: str, name: str) -> str | None:
    match = re.search(_ATTR.format(re.escape(name)), tag, re.IGNORECASE)
    return html_lib.unescape(match.group(2)) if match else None


def _add_attribute(tag: str, name: str, value: str) -> str:
    if _attribute(tag, name) is not None:
        return tag
    stripped = tag.rstrip()
    suffix = "/>" if stripped.endswith("/>") else ">"
    core = stripped[: -len(suffix)].rstrip()
    return f'{core} {name}="{html_lib.escape(value, quote=True)}"{suffix}'


def _set_attribute(tag: str, name: str, value: str) -> str:
    tag = re.sub(_ATTR.format(re.escape(name)), "", tag, flags=re.IGNORECASE)
    return _add_attribute(tag, name, value)


def _dark_roadmap_url(src: str) -> str:
    """Keep the same relative site prefix and locale as the cover artwork."""
    return re.sub(
        r"resources/diagrams/banner(\.en|\.zh-Hans)?\.(?:png|svg)$",
        r"resources/ui/roadmaps/roadmap-dark\1.png",
        src,
    )


def _theme_roadmap_link(content: str) -> str:
    def replace(match: re.Match[str]) -> str:
        href = match["href"]
        if _dark_roadmap_url(href) == href:
            return match[0]
        # Each rendered locale homepage has locally staged artwork with the
        # same basename. Link there instead of sending readers to GitHub.
        light = "resources/diagrams/banner.png"
        dark = _dark_roadmap_url(light)
        return f'href="{light}" data-aaz-light-href="{light}" data-aaz-dark-href="{dark}"'

    return re.sub(r'(?<=<a )href="(?P<href>[^"]+)"', replace, content)


def _banner_html(image: str, src: str, locale: str, *, role_diagram: bool = False) -> str:
    """Ship one static image; the site script progressively enables motion."""

    animated = html_lib.unescape(src)
    parsed = urlsplit(animated)
    static = parsed._replace(path=parsed.path.removesuffix(".svg") + ".png").geturl()
    image = _set_attribute(image, "src", static)
    image = _set_attribute(image, "loading", "lazy" if role_diagram else "eager")
    label = _FULL_SIZE_LABELS.get(locale, _FULL_SIZE_LABELS["zh-TW"])
    play, stop, reduced = _BANNER_MOTION_LABELS.get(locale, _BANNER_MOTION_LABELS["zh-TW"])
    attributes = " ".join(
        f'data-{name}="{html_lib.escape(value, quote=True)}"'
        for name, value in (
            ("static-src", static), ("animated-src", animated),
            ("play-label", play), ("stop-label", stop), ("reduced-label", reduced),
        )
    )
    if not role_diagram:
        dark = _dark_roadmap_url(animated)
        if dark != animated:
            attributes += f' data-dark-src="{html_lib.escape(dark, quote=True)}"'
    hints = _ROLE_ROUTE_HINTS if role_diagram else _BANNER_ROUTE_HINTS
    hint = (
        '<p class="aaz-banner__route-hint">'
        f'{html_lib.escape(hints.get(locale, hints["zh-TW"]))}</p>'
    )
    controls = (
        '<div class="aaz-banner__controls">'
        f'<button class="aaz-banner__toggle" type="button" hidden>{play}</button>'
        f'<a class="aaz-banner__original" href="{html_lib.escape(static, quote=True)}" '
        f'target="_blank" rel="noopener">{label}</a>'
        "</div>"
    )
    if role_diagram:
        alt = _attribute(image, "alt") or "diagram"
        aria_label = html_lib.escape(f"{label}: {alt}", quote=True)
        summary = {
            "zh-TW": "展開角色練習圖",
            "zh-Hans": "展开角色练习图",
            "en": "Open the diagram of role exercises",
        }.get(locale, "展開角色練習圖")
        return (
            f"<details><summary>{summary}</summary>\n"
            f'<figure class="aaz-diagram aaz-banner" {attributes}>\n'
            '<a class="aaz-diagram__image-link" '
            f'href="{html_lib.escape(static, quote=True)}" target="_blank" '
            f'rel="noopener" aria-label="{aria_label}">{image}</a>\n'
            f'<figcaption class="aaz-diagram__caption">{hint}{controls}</figcaption>\n'
            "</figure></details>"
        )
    return (
        f'<div class="aaz-banner" {attributes}>\n'
        f'{image}\n{hint}{controls}\n</div>'
    )


def _enhance_image(tag: str, src: str) -> str:
    tag = _add_attribute(tag, "decoding", "async")
    if urlsplit(src).path.rsplit("/", 1)[-1] not in _EAGER_DIAGRAMS:
        tag = _add_attribute(tag, "loading", "lazy")
    return tag


def _is_local_diagram(src: str) -> bool:
    """Return true only for a repository-local teaching diagram URL."""

    parsed = urlsplit(html_lib.unescape(src))
    if parsed.scheme or parsed.netloc:
        return False
    path = parsed.path.replace("\\", "/").lstrip("./")
    return path.startswith(("diagrams/", "resources/diagrams/")) or any(
        marker in f"/{path}" for marker in ("/diagrams/", "/resources/diagrams/")
    )


def _locale_for(src_path: str) -> str:
    if src_path.endswith(".zh-Hans.md"):
        return "zh-Hans"
    if src_path.endswith(".en.md"):
        return "en"
    return "zh-TW"


def _locale_for_page(src_path: str, page_url: str) -> str:
    normalized = page_url.replace("\\", "/").lstrip("./")
    if normalized.startswith("zh-Hans/"):
        return "zh-Hans"
    if normalized.startswith("en/"):
        return "en"
    return _locale_for(src_path)


def _strip_locale_suffix(path: str) -> tuple[str, str]:
    for suffix, locale in (
        (".zh-Hans.md", "zh-Hans"),
        (".en.md", "en"),
        (".md", "zh-TW"),
    ):
        if path.endswith(suffix):
            return path[: -len(suffix)], locale
    raise ValueError(f"not a Markdown page: {path}")


def _site_path_for_source(src_path: str, *, locale: str | None = None) -> str:
    """Map a staged source filename to its locale-aware clean site path."""

    stem, source_locale = _strip_locale_suffix(src_path.replace("\\", "/"))
    chosen_locale = locale or source_locale
    if stem == "README":
        stem = "about"
    elif stem.endswith("/README"):
        stem = stem[: -len("/README")]
    elif stem == "index":
        stem = ""
    prefix = "" if chosen_locale == "zh-TW" else f"{chosen_locale}/"
    return f"{prefix}{stem.strip('/')}/" if stem else prefix


def strip_github_language_switcher(markdown: str) -> str:
    """Remove the source-browser locale row from the rendered-site copy."""

    head, tail = markdown[:1200], markdown[1200:]
    head = _SWITCHER.sub("", head, count=1)
    head = _LANGUAGE_SWITCHER_LINE.sub("", head, count=1)
    return head + tail


# The README greets GitHub visitors with a line that sends learners to this site.
_DOCS_SITE_POINTER = re.compile(
    r"^> [^\n]*\(https://wenyuchiou\.github\.io/awesome-agentic-ai-zh/(?:en/|zh-Hans/)?\)[^\n]*<br>\n",
    re.MULTILINE,
)


def drop_docs_site_pointer(markdown: str) -> str:
    """Readers of the site copy are already here. Keep the line that leads to the examples."""

    return _DOCS_SITE_POINTER.sub("", markdown, count=1)


def _repo_source_path(src_path: str) -> str:
    normalized = src_path.replace("\\", "/")
    return "README.md" if normalized == "about.md" else normalized


def _resolve_source_target(src_path: str, href_path: str) -> str:
    source = _repo_source_path(src_path)
    target = posixpath.normpath(posixpath.join(posixpath.dirname(source), href_path))
    if src_path.startswith("about") and posixpath.basename(target).startswith("about"):
        target = posixpath.join(
            posixpath.dirname(target),
            posixpath.basename(target).replace("about", "README", 1),
        )
    return target


_HOW_TO_USE = re.compile(r"docs/HOW_TO_USE(?:\.en|\.zh-Hans)?\.md")
_LOCALIZED_KIT_DIRS = ("examples/shopping-list/", "examples/ledger/", "examples/dinner/")


def _is_public_markdown(path: str) -> bool:
    normalized = path.replace("\\", "/")
    if _HOW_TO_USE.fullmatch(normalized):
        return True
    if normalized.startswith("docs/"):
        return False
    if normalized.startswith("examples/"):
        return posixpath.basename(normalized).startswith("README")
    return normalized.startswith(
        ("stages/", "tracks/", "branches/", "resources/", "walkthroughs/")
    ) or "/" not in normalized


def rewrite_local_html_links(
    content: str,
    *,
    src_path: str,
    page_url: str,
    repo_root=None,
) -> str:
    """Turn raw-HTML source links into working site or GitHub links.

    Markdown processors rewrite normal Markdown links, but links inside HTML
    resource tables are left untouched.  Their file-style paths therefore land
    one directory too deep on the clean-URL site.  Resolve those links using the
    source file's directory, then emit a clean locale URL.  Repository files that
    are intentionally not published as lessons point to GitHub instead.
    """

    from pathlib import Path
    # Keep image-only hook tests stdlib-only; MkDocs is guaranteed when this
    # site-link rewrite actually runs during a documentation build.
    from mkdocs.utils import get_relative_url

    root = Path(repo_root) if repo_root is not None else Path(__file__).resolve().parent.parent
    source_locale = _locale_for_page(src_path, page_url)

    def replace(match: re.Match[str]) -> str:
        href = html_lib.unescape(match.group("href"))
        parsed = urlsplit(href)
        if (
            parsed.scheme
            or parsed.netloc
            or href.startswith(("#", "/", "mailto:", "tel:", "javascript:"))
            or not parsed.path
        ):
            return match.group(0)

        target = _resolve_source_target(src_path, parsed.path)
        repo_target = root / target
        target_source: str | None = None
        target_locale = source_locale

        if parsed.path.endswith(".md"):
            candidate = target
            if candidate == "README.md":
                candidate = "about.md"
            staged_candidate = root / candidate
            if staged_candidate.is_file() and _is_public_markdown(candidate):
                target_source = candidate
                target_locale = _locale_for(candidate)
            else:
                # Some canonical pages intentionally have no translated source.
                # MkDocs still publishes the canonical page below every locale,
                # so a localized source link must fall back to that clean route.
                try:
                    canonical_stem, _ = _strip_locale_suffix(candidate)
                except ValueError:
                    canonical_candidate = ""
                else:
                    canonical_candidate = f"{canonical_stem}.md"
                if canonical_candidate:
                    canonical_file = root / canonical_candidate
                    if canonical_file.is_file() and _is_public_markdown(canonical_candidate):
                        target_source = canonical_candidate
                        target_locale = source_locale
        elif repo_target == root:
            # MkDocs already points “← Back to the main route” on the Examples page
            # at the home page. Reading ../ as the repository root would lead to About.
            return match.group(0)
        elif repo_target.is_dir():
            locale_suffix = {"zh-TW": "", "en": ".en", "zh-Hans": ".zh-Hans"}[source_locale]
            localized_readme = repo_target / f"README{locale_suffix}.md"
            canonical_readme = repo_target / "README.md"
            chosen = localized_readme if localized_readme.is_file() else canonical_readme
            if chosen.is_file():
                target_source = chosen.relative_to(root).as_posix()

        if target_source is not None:
            clean_target = _site_path_for_source(target_source, locale=target_locale)
            rewritten = get_relative_url(clean_target, page_url)
            if parsed.query:
                rewritten += f"?{parsed.query}"
            if parsed.fragment:
                rewritten += f"#{parsed.fragment}"
        elif (
            source_locale != "zh-TW"
            and repo_target.is_file()
            and target.startswith(_LOCALIZED_KIT_DIRS)
            and repo_target.suffix == ".zip"
        ):
            # Each language has its own kit, and MkDocs already points this link at it.
            # Resolving it again from the source folder would find the zh-TW kit.
            return match.group(0)
        elif (
            repo_target.is_file()
            and target.startswith(("examples/capstone/quotation-review/", *_LOCALIZED_KIT_DIRS))
            and repo_target.suffix in {".zip", ".txt"}
        ):
            # These lesson downloads ship once at the root of the multilingual
            # site. A link beside a README can still point to an existing source
            # file after MkDocs rewrites it. Keep it on this build, not main.
            rewritten = parsed._replace(path=get_relative_url(target, page_url)).geturl()
        elif repo_target.is_file():
            rewritten = _GITHUB_BLOB_ROOT + repo_target.relative_to(root).as_posix()
            if parsed.fragment:
                rewritten += f"#{parsed.fragment}"
        else:
            return match.group(0)

        quote = match.group("quote")
        escaped = html_lib.escape(rewritten, quote=True)
        return f'{match.group("prefix")}{quote}{escaped}{quote}'

    return _HTML_LINK.sub(replace, content)


def add_locale_metadata(
    output: str, *, src_path: str, site_url: str, page_url: str = ""
) -> str:
    """Set exact BCP-47 language metadata and head alternates."""

    locale = _locale_for_page(src_path, page_url)
    output = re.sub(
        r'<html\s+lang="[^"]+"',
        f'<html lang="{locale}"',
        output,
        count=1,
    )
    base = site_url.rstrip("/") + "/"
    neutral_stem, _ = _strip_locale_suffix(src_path.replace("\\", "/"))
    canonical_source = f"{neutral_stem}.md"
    links = []
    for lang in ("zh-TW", "zh-Hans", "en"):
        url = base + _site_path_for_source(canonical_source, locale=lang)
        links.append(f'<link rel="alternate" hreflang="{lang}" href="{url}">')
    links.append(
        f'<link rel="alternate" hreflang="x-default" '
        f'href="{base + _site_path_for_source(canonical_source, locale="zh-TW")}">'
    )
    head, separator, tail = output.partition("</head>")
    if not separator:
        return output
    # mkdocs-static-i18n may run before or after this hook depending on the
    # installed plugin version. Normalize its relative three-link set instead
    # of returning early, so build order cannot change the public metadata.
    head = _LANGUAGE_ALTERNATE_LINK.sub("\n", head)
    return head + "\n    " + "\n    ".join(links) + "\n  </head>" + tail


def sanitize_theme_placeholders(output: str) -> str:
    """Replace Material's one known active-scheme placeholder with a fragment.

    The rendered-site audit rejects every ``javascript:`` URL.  Material emits
    one for its search-share control, so normalize only that component; an
    author-supplied active URL remains visible to the audit and fails the gate.
    """

    return _THEME_SEARCH_SHARE.sub(r"\1\2#\2", output)


# Pixel bounds of the existing localized artwork (x, y, width, height).
# Only the lesson opts in. The optional training guide uses the same PNG.
_MODEL_STEPS = {
    "zh-TW": ("看整張圖", "1–3　學會接話", "4–5　照要求回答", "6　產生回答", "左下　Agent 系統"),
    "zh-Hans": ("看全图", "1–3　学会接话", "4–5　按要求回答", "6　生成回答", "左下　Agent 系统"),
    "en": ("Full diagram", "1–3 · Predict", "4–5 · Instructions",
           "6 · Answer", "Agent system"),
}
_MODEL_DESCRIPTIONS = {
    "zh-TW": (
        "預訓練讓模型從大量資料中學習預測下一個詞元，得到基礎模型。",
        "後訓練可用示範、偏好比較或回饋，讓指令模型更能照要求回答。",
        "推論時，模型讀取這次的輸入，產生回答。",
        "Agent 系統可搭配提示詞、檢索增強生成、記憶、工具與執行架構，通常不改變模型權重。",
    ),
    "zh-Hans": (
        "预训练让模型从大量数据中学习预测下一个词元，得到基础模型。",
        "后训练可用示范、偏好比较或反馈，让指令模型更能按要求回答。",
        "推理时，模型读取这次的输入，生成回答。",
        "Agent 系统可搭配提示词、检索增强生成、记忆、工具与执行架构，通常不改变模型权重。",
    ),
    "en": (
        "Pre-training on large amounts of data teaches the base model to predict the next token.",
        "Examples, preference comparisons or feedback during post-training help the model follow instructions.",
        "During inference, the model reads the current input and generates a response.",
        "An AI Agent can use prompts, retrieval-augmented generation, memory, tools and a harness. "
        "These usually leave the model weights unchanged.",
    ),
}
# The four coloured areas of the picture, the same in every language.
_MODEL_CARDS = ((40, 193, 918, 423), (974, 193, 659, 423), (1135, 655, 497, 264), (40, 655, 1026, 264))


def _model_views(content: str, src: str, locale: str) -> str:
    """Offer native, keyboard-friendly close-ups without duplicating the PNG."""
    labels = _MODEL_STEPS[locale]
    choices = []
    for index, label in enumerate(labels):
        checked = " checked" if index == 0 else ""
        choices.append(
            f'<label><input type="radio" name="model-view" value="{index}"{checked}>{label}</label>'
        )
        if not index:
            continue
        x, y, w, h = _MODEL_CARDS[index - 1]
        style = (
            f"max-width:{w}px;aspect-ratio:{w}/{h};background-image:url('{src}');"
            f"background-size:{100 * 1672 / w:.4f}% auto;"
            f"background-position:{100 * x / (1672 - w):.4f}% {100 * y / (941 - h):.4f}%"
        )
        description = html_lib.escape(_MODEL_DESCRIPTIONS[locale][index - 1], quote=True)
        view = f'<span class="model-card" role="img" aria-label="{description}" style="{style}"></span>'
        choices.append(view)
        if index <= 3:
            key = ("1-3", "4-5", "6")[index - 1]
            content = content.replace(
                f"<!-- model-view:{key} -->",
                f'<details class="model-step"><summary>{label}</summary>{view}</details>',
            )
    title = {"zh-TW": "放大看原圖", "zh-Hans": "放大看原图", "en": "Zoom in on the diagram"}[locale]
    # The full image is hidden visually while a close-up is selected.
    original = next((m[0] for m in _DIAGRAM_IMAGE.finditer(content) if m["src"] == src), "")
    overview = html_lib.escape(_attribute(original, "alt") or labels[0])
    controls = (
        f'<fieldset class="model-views" aria-describedby="model-overview"><legend>{title}</legend>'
        f'<span id="model-overview" hidden>{overview}</span>{"".join(choices)}</fieldset>'
    )
    link = f'<a class="aaz-diagram__image-link" href="{src}"'
    return content.replace(link, controls + link, 1)


def enhance_diagram_html(content: str, *, locale: str) -> str:
    """Add lightweight delivery and a keyboard-accessible original-image link."""

    label = _FULL_SIZE_LABELS.get(locale, _FULL_SIZE_LABELS["zh-TW"])

    def replace_paragraph(match: re.Match[str]) -> str:
        src = match.group("src")
        if not _is_local_diagram(src):
            return match.group(0)
        image = _enhance_image(match.group("img"), src)
        basename = urlsplit(src).path.rsplit("/", 1)[-1]
        if basename in _ANIMATED_BANNERS:
            return _banner_html(image, src, locale)
        if basename in _ANIMATED_ROLE_DIAGRAMS:
            return _banner_html(image, src, locale, role_diagram=True)
        if basename in _EAGER_DIAGRAMS:
            return f"<p>{image}</p>"

        alt = _attribute(image, "alt") or "diagram"
        aria_label = html_lib.escape(f"{label}: {alt}", quote=True)
        swipe = _SWIPE_LABELS.get(locale, _SWIPE_LABELS["zh-TW"])
        zoom = ""
        if _LEDGER_DIAGRAM.fullmatch(basename):
            zoom_label = _LEDGER_ZOOM_LABELS.get(locale, _LEDGER_ZOOM_LABELS["zh-TW"])
            zoom = f'<label class="aaz-diagram__zoom"><input type="checkbox"> {zoom_label}</label>\n'
        return (
            '<figure class="aaz-diagram">\n'
            f'{zoom}'
            f'<a class="aaz-diagram__image-link" href="{src}" target="_blank" '
            f'rel="noopener" aria-label="{aria_label}">{image}</a>\n'
            f'<figcaption class="aaz-diagram__caption"><span class="aaz-diagram__swipe">{swipe}</span>'
            f'<a href="{src}" target="_blank" rel="noopener">{label}</a>'
            "</figcaption>\n"
            "</figure>"
        )

    content = _DIAGRAM_PARAGRAPH.sub(replace_paragraph, content)

    # A diagram nested inside a list or custom HTML block cannot safely receive
    # a figure wrapper. It still gets delivery attributes, but the rendered-site
    # gate rejects this source shape so authors move it to a standalone paragraph
    # and every teaching diagram keeps the same full-size-link experience.
    def enhance_remaining(match: re.Match[str]) -> str:
        src = match.group("src")
        if not _is_local_diagram(src):
            return match.group(0)
        return _enhance_image(match.group(0), src)

    content = _DIAGRAM_IMAGE.sub(enhance_remaining, content)
    if "<!-- model-view:1-3 -->" in content and locale in _MODEL_STEPS:
        # Only use a local, fixed asset path in the CSS url().
        source = re.search(
            r'class="aaz-diagram__image-link" href="((?:\./|\.\./)*(?:resources/)?diagrams/'
            r'model-lifecycle-to-agent(?:\.en|\.zh-Hans)?\.png)"', content
        )
        if source:
            content = _model_views(content, source[1], locale)
    return content


# The pages Tracks B and C both read, in lesson order.
_SHARED_BC_TITLES = {
    "harness-and-loop": {
        "zh-TW": "B、C 共用 — 邊界、Harness 與 Loop",
        "zh-Hans": "B、C 共用 — 边界、Harness 与 Loop",
        "en": "Shared by B and C — Boundaries, harness, and loop",
    },
    "review-and-trim": {
        "zh-TW": "B、C 共用 — 挑錯與精簡規則",
        "zh-Hans": "B、C 共用 — 挑错与精简规则",
        "en": "Shared by B and C — Reviews and shorter rules",
    },
}


# A link keeps the title it is given, so use the localized name from mkdocs.yml.
_CAPSTONE_TITLES = {"zh-TW": "結業專題", "zh-Hans": "结业专题", "en": "Capstone"}


def on_nav(nav, *, config, files):
    """Make the footers and the sidebar follow the lesson order of each track."""
    from mkdocs.structure.nav import Link

    pages = {page.url.rstrip("/").split("/")[-1]: page for page in nav.pages}
    # The sidebar also lists electives and role guides. Keep the core reading
    # order in the footer without moving those pages or creating duplicates.
    for source, target in (
        ("01-llm-basics", "02-prompt-engineering"),
        ("06-memory-rag", "04-agent-frameworks"),
        ("07-multi-agent-production", "08-agent-interfaces"),
    ):
        if source in pages and target in pages:
            pages[source].next_page = pages[target]
            pages[target].previous_page = pages[source]

    # Track A starts after Stage 0, tracks B and C after Stage 3. The capstone serves
    # them all. So only change one direction.
    if "tools-and-skills" in pages:
        # Let readers choose A, B or C in the lesson instead of sending everyone to A.
        pages["tools-and-skills"].next_page = None
    for first, before in (
        ("A1-read-messages", "00-foundations"),
        ("A1-cli-intro", "tools-and-skills"),
        ("03-tool-use-and-hello-agent", "tools-and-skills"),
    ):
        if first in pages and before in pages:
            pages[first].previous_page = pages[before]
    if "08-agent-interfaces" in pages and "CAPSTONE" in pages:
        pages["08-agent-interfaces"].next_page = pages["CAPSTONE"]
    for last, section in (
        ("A4-every-sunday", "track-a-project"),
        ("A3-cli-production", "track-a-project"),
        ("07-multi-agent-production", "track-b-project"),
    ):
        if last in pages and "CAPSTONE" in pages:
            project = pages["CAPSTONE"]
            title = _CAPSTONE_TITLES[_locale_for_page(project.file.src_uri, project.url)]
            pages[last].next_page = Link(title, f"{project.url}#{section}")

    # Stage 0 opens the course, and advanced design is optional. The pages next to them
    # in the menu (the roadmap and a role guide) are not a step before or after.
    if "00-foundations" in pages:
        start = pages["00-foundations"]
        start.previous_page = None
        # Translated indexes may not be marked as the MkDocs homepage.
        home_url = start.url.partition("stages/")[0]
        for page in nav.pages:
            if page.url == home_url:
                page.next_page = start
                break
    if "07.5-advanced-agentic-concepts" in pages:
        pages["07.5-advanced-agentic-concepts"].next_page = None
    # Track A's look-up page sits after A4 in the menu. It is not a step of the track.
    if "personal-assistant-reference" in pages:
        lookup = pages["personal-assistant-reference"]
        lookup.previous_page = lookup.next_page = None

    # Tracks B and C both pass through the shared pages: B4 to B5, and C3 to C4.
    shared = [pages[name] for name in _SHARED_BC_TITLES if name in pages]
    if len(shared) != len(_SHARED_BC_TITLES):
        return nav
    links = [
        Link(titles[_locale_for_page(page.file.src_uri, page.url)], page.url)
        for page, titles in zip(shared, _SHARED_BC_TITLES.values(), strict=True)
    ]
    for before, after in (
        ("code-and-test", "A3-cli-production"),
        ("04-agent-frameworks", "07-multi-agent-production"),
    ):
        if before not in pages or after not in pages:
            continue
        pages[before].next_page, pages[after].previous_page = shared[0], shared[-1]
        siblings = pages[after].parent.children
        for link in links:
            if not any(item.is_link and item.url == link.url for item in siblings):
                siblings.insert(siblings.index(pages[after]), link)
    # The way in and the way out depend on the track, so the page text gives both links.
    shared[0].previous_page = shared[-1].next_page = None
    for page, following in zip(shared, shared[1:]):
        page.next_page, following.previous_page = following, page
    return nav


def on_page_markdown(markdown: str, *, page, config, files) -> str:
    src = (getattr(page.file, "src_path", "") or "").replace("\\", "/")
    basename = src.rsplit("/", 1)[-1]
    root_link = "](" + "../" * src.count("/")

    def root_readme(match: re.Match[str], stem: str) -> str:
        prefix, suffix = match.groups()
        if not prefix.endswith(root_link):
            return match.group(0)
        return f"{prefix}{stem}{suffix}"

    markdown = _BACK_LINK.sub(lambda match: root_readme(match, "index"), markdown)
    markdown = _README_LINK.sub(lambda match: root_readme(match, "about"), markdown)
    if src in {"about.md", "about.en.md", "about.zh-Hans.md"}:
        markdown = drop_docs_site_pointer(markdown)
    if basename == "CHANGELOG.md":
        # It names every tool, so without this a search lists it before the lessons.
        page.meta["search"] = {"boost": 0.01}
    del config, files
    return strip_github_language_switcher(markdown)


_GUIDE_LINKS = {
    "zh-TW": ("快速導覽", "選起點", "試試晚餐的例子", "路線 C 選讀", "學習進度表"),
    "zh-Hans": ("快速导航", "选起点", "试试晚餐的例子", "路线 C 选读", "学习进度表"),
    "en": ("Quick guide", "Choose a track", "Try the dinner example", "Optional code", "Progress checklist"),
}
_GUIDE_FRAGMENTS = {
    "zh-TW": ("從哪裡開始", "今晚吃什麼", "路線-c-選讀"),
    "zh-Hans": ("从哪里开始", "今晚吃什么", "路线-c-选读"),
    "en": ("where-should-i-start", "whats-for-dinner", "optional-practice-for-track-c"),
}


def _quick_guide(content: str, *, locale: str, page_url: str) -> str:
    """Place jump links after the introduction without changing heading IDs."""
    from mkdocs.utils import get_relative_url

    # A previous page title may still have an explicit bookmark above the H1.
    opening = re.match(
        rf"\s*(?:<p>{_ANCHOR}</p>\s*)?<h1\b[^>]*>.*?</h1>\s*<p>.*?</p>", content, re.DOTALL
    )
    fragments = _GUIDE_FRAGMENTS[locale]
    if not opening or not all(f'id="{key}"' in content for key in fragments):
        return content
    title, *labels, checklist = _GUIDE_LINKS[locale]
    jump_links = zip((f"#{key}" for key in fragments), labels, strict=True)
    progress = get_relative_url(_site_path_for_source("PROGRESS.md", locale=locale), page_url)
    links = [*jump_links, (progress, checklist)]
    items = "".join(f'<li><a href="{href}">{label}</a></li>' for href, label in links)
    panel = f'<nav class="aaz-quick-guide" aria-label="{title}"><strong>{title}</strong><ul>{items}</ul></nav>'
    intro = opening[0]
    return f"{intro}\n{panel}\n{content[opening.end():]}"


def _chapter_title(match: re.Match) -> str:
    """Separate the chapter number and subtitle without changing the heading anchor."""
    opening, number, title = match.groups()
    parts = re.split(r"(：|: )", title, maxsplit=1)
    heading = (
        f'{opening}<span class="aaz-chapter-number">{number}</span>'
        f'<span class="aaz-title-separator"> — </span>{parts[0]}'
    )
    if len(parts) == 3:
        heading += (
            f'<span class="aaz-title-separator">{parts[1]}</span>'
            f'<span class="aaz-chapter-subtitle">{parts[2]}</span>'
        )
    return heading


def _role_title(match: re.Match) -> str:
    """Put the English name of a role on its own line, instead of breaking inside its brackets."""
    return (
        f'{match[1]}<span class="aaz-title-separator">（</span>'
        f'<span class="aaz-chapter-subtitle">{match[2]}</span><span class="aaz-title-separator">）</span>'
    )


def name_kit_downloads(html: str, *, locale: str) -> str:
    """Save a translated practice kit under the name its lesson tells readers to keep.

    MkDocs serves translated ZIPs under a locale prefix and drops the locale
    from the file name. A kit linked from its own README has no directory prefix.
    """
    if locale == "zh-TW":
        return html
    return re.sub(
        r'(<a href="(?:[^":]*/)?(shopping-list|ledger)\.zip")',
        rf'\1 download="\2.{locale}.zip"',
        html,
    )


_LIVE_DEMO = re.compile(
    r'<a class="aaz-live-demo" href="https://wenyuchiou\.github\.io/awesome-agentic-ai-zh/([^"]+)">'
    r'\s*<img\b[^>]*?alt="([^"]*)"[^>]*>\s*</a>'
)


def embed_live_demos(html: str, *, url: str) -> str:
    """Let readers use the finished tool inside the lesson.

    GitHub drops frames, so the Markdown keeps a picture that links to the published
    page. The site already serves that page, so it can show the real thing instead.
    """
    from mkdocs.utils import get_relative_url

    return _LIVE_DEMO.sub(
        lambda match: (
            f'<iframe class="aaz-live-demo" src="{get_relative_url(match[1], url)}" '
            f'title="{match[2]}" loading="lazy"></iframe>'
        ),
        html,
    )


_INLINE_CODE = re.compile(r"(<pre\b.*?</pre>)|<code>([^<]+)</code>", re.S)
# One flag, file name or short path, or a short word on its own, which a narrow column would cut into doc-x.
# Longer ones, and words with Chinese in them, may still wrap on a phone.
_CODE_WORD = re.compile(r"(?<!\S)(?=\S*[^\w\s])[^\s\u2e80-\uffef]{2,20}(?!\S)|\A[A-Za-z0-9_]{2,16}\Z")


def keep_code_words_whole(html: str) -> str:
    """Let `git restore --staged` wrap at its spaces, never inside `--staged`."""

    def replace(match: re.Match[str]) -> str:
        if match[1]:
            return match[1]
        words = _CODE_WORD.sub(r'<span class="aaz-code-word">\g<0></span>', match[2])
        return f"<code>{words}</code>"

    return _INLINE_CODE.sub(replace, html)


# Tags, code, scripts and the chapter number match first and pass through, so only running text changes.
_TEXT_RUN = re.compile(
    r"(<!--.*?-->|<(pre|code|script|style|svg|textarea)\b.*?</\2>"
    r"""|<span class="aaz-chapter-number">[^<]*</span>"""
    r"""|<(?:"[^"]*"|'[^']*'|[^>"'])*>)|([^<]+)""",
    re.S,
)
_DATE = re.compile(r"(?<![\w-])20\d{2}-\d{2}(?:-\d{2}(?: UTC)?)?(?![\w-])")
# Stage 0–3, B1–B5, 5.1–5.8 and 19:00–20:00 read as one word. So does Stage 3.
_RANGE = re.compile(
    r"(?<![\w.:–])(?:(?:Stages? )?[A-C]?\d+(?:[.:]\d+)?–[A-C]?\d+(?:[.:]\d+)?|Stage \d(?:\.\d)?)(?![\w–]|[.:]\d)"
)
_TRACK = re.compile(r"(?:\bTracks?|路[線线]) [ABC](?![\w–])")
_EXERCISE = re.compile(r"(?:\b[Ee]xercise|[練练][習习]) \d{1,2}(?![\w–]|\.\d)")
# 第 4 行, 第 ③ 步, and in English 4 GB, 2 hours, 8–10 weeks.
_NUMBER_AND_UNIT = re.compile(
    r"(?:(第) )?(?<![A-Za-z0-9_.])(\d[\d,.–-]*|[①-⑳]) (?=[\u4e00-\u9fff]|(?:[KMG]B|(?:minute|hour|day|week)s?)\b)"
)
_STARS = re.compile("⭐{2,}")


def keep_numbers_with_units(html: str) -> str:
    """Never end a line between the "4" and the "行" of 第 4 行, inside a date or a star rating."""

    def replace(match: re.Match[str]) -> str:
        if match[1]:
            return match[1]
        text = _NUMBER_AND_UNIT.sub(
            lambda unit: ("第\u00a0" if unit[1] else "") + unit[2] + "\u00a0", match[3]
        )
        text = _DATE.sub(r'<span class="aaz-date">\g<0></span>', text)
        text = _RANGE.sub(r'<span class="aaz-name">\g<0></span>', text)
        text = _TRACK.sub(r'<span class="aaz-name">\g<0></span>', text)
        text = _EXERCISE.sub(r'<span class="aaz-name">\g<0></span>', text)
        # A row of prices continues after a slash, not inside $0.50. No line starts with a dot.
        text = re.sub(r"(?<=\d)/(?=(?:US)?\$)", "/<wbr>", text).replace(" · ", "\u00a0· ")
        # Long words joined by a slash may continue on the next line. CI/CD stays whole.
        text = re.sub(r"(?<=[A-Za-z]{5})/(?=[A-Za-z]{5})", "/<wbr>", text)
        return _STARS.sub(r'<span class="aaz-whole">\g<0></span>', text)

    return _TEXT_RUN.sub(replace, html)


_TABLE_LABEL = re.compile(r"(<th\b[^>]*>|<tr>\s*<td\b[^>]*>)([^<\n]+)(?=</t[hd]>)")
# A later cell with only a few words, or one short link.
_SHORT_CELL = re.compile(r"(</t[hd]>\s*<td\b[^>]*>(?:<a\b[^>]*>)?)([^<\n]{2,20})(?=(?:</a>)?</td>)")
# Browsers may break Chinese after any character. These words from our longer labels stay whole.
_LABEL_WORD = re.compile(
    "文獻庫|文献库|供應商|供应商|提示詞|提示词|第一個|第一个|真正的|自己的"
    "|知識|知识|工作|空間|空间|官方|模型|生態|生态|介面|界面|文件|文档|執行|执行|运行|工具|框架"
    "|研究|回應|响应|專案|项目|規則|规则|索引|練習|练习|整理|安全|連接|连接|中文|路線|路线"
    "|產生|产生|答案|顯示|显示|下載|下载|大小|決定|决定|示範|示范|幾次|几次|找出|問題|问题"
    "|更小|更省|少量|參數|参数|定時|定时|任務|任务|自動|自动|進階|进阶|完整|評測|评测|環境|环境"
    "|系列|權重|权重|如何|動手|动手|數據|数据|生成|易读|[\u4e00-\u9fff]{2}／"
)


def keep_short_labels_whole(html: str) -> str:
    """Keep a short table label such as 推薦度 on one line instead of 推薦 / 度.

    Six Chinese characters for a column heading, five for a row label (Prompt 範本
    also fits), seven for the cells after it. Longer ones still wrap, so a narrow
    column never pushes the table past the page, but a label breaks between words:
    官方模型 / 生態, not 官方模 / 型生態.
    """

    def measure(text: str) -> int:
        return sum(2 if ord(char) > 0x2E7F else 1 for char in text)

    def replace(match: re.Match[str]) -> str:
        label = html_lib.unescape(match[2]).strip()
        width = measure(label)
        row_label = 'scope="row' in match[1] or "<td" in match[1]
        one_word = row_label and re.fullmatch(r"[A-Za-z-]{2,14}", label)
        if not label or (width > (11 if row_label else 12) and not one_word):
            words = _LABEL_WORD.sub(r'<span class="aaz-whole">\g<0></span>', match[2])
            # "Framework/Workflow" may continue on the next line after its slash.
            return match[1] + re.sub(r"(?<=[A-Za-z])/(?=[A-Za-z])", "/<wbr>", words)
        return f'{match[1]}<span class="aaz-whole">{match[2]}</span>'

    def keep(match: re.Match[str]) -> str:
        if measure(html_lib.unescape(match[2]).strip()) > 14:
            return match[0]
        return f'{match[1]}<span class="aaz-whole">{match[2]}</span>'

    return _SHORT_CELL.sub(keep, _TABLE_LABEL.sub(replace, html))


# 用 goes with the name after it: 路線 A：用 Personal Agent never leaves 用 at the end of a line.
_USE = r"(?:(?<=[\s：>])用 )"
_HEADING_NAME = re.compile(_USE + r"?(Claude|AI|Personal|Coding|Agentic|Prompt) (Code|Agent|Workflow|Engineering)", re.I)


def keep_heading_marks_on_their_line(html: str) -> str:
    """Never start a heading line with the dash or slash before it, or split a name such as Claude Code."""

    def tidy(match: re.Match[str]) -> str:
        # A chapter title hides its separator, " — ", and puts the subtitle on the next line.
        if match[1] or match[3] == " — ":
            return match[0]
        text = match[3].replace(" — ", "\u00a0— ").replace(" / ", "\u00a0/ ")
        text = _HEADING_NAME.sub(r'<span class="aaz-name">\g<0></span>', text)
        return re.sub(r"[A-Za-z]+／", r'<span class="aaz-whole">\g<0></span>', text)

    return re.sub(
        r"(<h[1-4]\b[^>]*>)(.*?)(?=</h[1-4]>)",
        lambda heading: heading[1] + _TEXT_RUN.sub(tidy, heading[2]),
        html,
        flags=re.S,
    )


# After 的 (but not 目的) and 交給, and before the words listed here, with three characters or more on each side.
# 一個 starts a new part in 解釋 / 一個新名詞, but not in 第一個 or 另一個.
_TITLE_PHRASE = re.compile(
    "(?<=[\u4e00-\u9fff]{3})(?:(?<=[^目]的)|(?<=交[給给])"
    "|(?=[與与讓让]|怎[麼么]|哪些|是否|照[規规]|真[實实]|意思最|(?<![溫温總总緩缓飽饱柔調调暖])和[^諧谐平尚]"
    "|(?:整理|誤認|误认|(?<![改重轉转演])[寫写變变])成"
    "|(?<![第每同下上另哪任這这那某唯])一[個个]))(?=[\u4e00-\u9fff]{3})"
)


# After ， or ： and before （. An apostrophe, as in don’t, is not a place to break.
_BETWEEN_PARTS = re.compile(
    "(?<=[，。、；：？！…」』）》／])(?=[^\\s，。、；：？！…」』”’）》／)\\]},.;:!?])|(?<=[”’])(?=[\u4e00-\u9fff])"
    "|(?<=[^\\s（「『《“‘])(?=[（「『《])|(?<=[\u4e00-\u9fff])(?=[“‘])"
)


# Four words or so joined by hyphens. GPT-5.6 and Few-Shot are short enough to stay whole.
_LONG_NAME = re.compile(r"(?<![\w-])\w[\w.]*(?:-[\w.]+)+(?![\w-])")


def break_between_parts(text: str) -> str:
    """Mark where a title may end a line: after ，, before （, and after a hyphen in Office-PowerPoint-MCP-Server."""
    text = _LONG_NAME.sub(
        lambda name: name[0] if len(name[0]) < 16 else re.sub(r"-(?=[A-Za-z]{2})", "-<wbr>", name[0]), text
    )
    return _BETWEEN_PARTS.sub("<wbr>", text)


def break_between_phrases(text: str) -> str:
    """Mark every place where a long Chinese title may end a line."""
    return break_between_parts(_TITLE_PHRASE.sub("<wbr>", text))


# What a card on the home page says under its title. On a tablet a card is as narrow as on a phone.
_CARD_TASK = re.compile(r'(<span class="aaz-(?:choice|role)-task">)([^<]+)')


def break_after_a_comma(html: str) -> str:
    """Let Safari end a line after ， and ： where the stylesheet keeps Chinese words whole.

    Chrome and Firefox already do. With `word-break: keep-all`, Safari breaks only
    at a space or a <wbr>, so 接上家人的食譜，只能讀 would be cut in the middle of a word.
    """
    return _TEXT_RUN.sub(lambda run: run[1] or break_between_parts(run[3]), html)


def break_titles_between_phrases(html: str) -> str:
    """Give a long Chinese title a place to break: 深讀時才需要的 / 證據與失敗案例.

    The stylesheet keeps Chinese titles whole between punctuation marks. One that
    is a little too long for a phone would otherwise drop its last character.
    """

    def mark(match: re.Match[str]) -> str:
        return match[1] or break_between_phrases(match[3])

    # The name in a table of core words stays whole too: Workflow（工作流程）／ / Workflow Graph（工作流程圖）.
    html = re.sub(
        r"(<td\b[^>]*>\s*<(?:strong|b)>)([^<]+)",
        lambda cell: cell[1] + break_between_parts(cell[2]),
        html,
    )
    return re.sub(
        r"(<(h[1-4]|summary)\b[^>]*>)(.*?)(?=</\2>)",
        lambda title: title[1] + _TEXT_RUN.sub(mark, title[3]),
        html,
        flags=re.S,
    )


_STOPS = "，。、；：？！」』”’）》…"
_AT_THE_END = (
    rf"(?=(?:</(?:strong|em|a|b|i|small|span)>|[{_STOPS}])*\s*"
    r"(?:</(?:p|li|t[dh]|d[dt]|figcaption)>|<(?:ul|ol|br|pre|div|details|table)\b))"
)
# Two Chinese characters at the end of a paragraph, an item or a cell, closing inline tags included.
# A short link on its own, such as 開啟原圖, is a button: a flex box would push the two characters apart.
# In a table cell it is plain text.
_LAST_WORD = re.compile(
    r'(<span class="aaz-(?:whole|name|date)">[^<]*</span>|(?<=>)(?<!<br />)(?<!<td>)(?<!;">)\s*<a\b[^>]*>[^<]{1,12}</a>)'
    rf"|([\u4e00-\u9fff][」』”’）》]?[\u4e00-\u9fff][{_STOPS}]*)"
    + _AT_THE_END
)
# The one character after a command or an English word: `shopping-list` 裡。
_LAST_CHARACTER = re.compile(rf"(?<=[A-Za-z0-9>]) ([\u4e00-\u9fff][{_STOPS}]*){_AT_THE_END}")


def keep_last_two_characters_together(html: str) -> str:
    """Never leave one Chinese character alone on the last line: 怎麼 / 停止。, not 怎麼停 / 止。"""
    html = _LAST_CHARACTER.sub("\u00a0\\1", html)
    return _LAST_WORD.sub(
        lambda match: match[1] or f'<span class="aaz-whole">{match[2]}</span>', html
    )


# An entry in a menu, the title of the open phone menu, or the title of the next page at the foot of this one.
_MENU_LABEL = re.compile(
    r'(<(span|div) class="md-ellipsis">|<(label) class="md-nav__title"[^>]*>\s*<span class="md-nav__icon md-icon"></span>)'
    r"(?P<name>[^<]+)(?=</(?:\2|\3)>)"
)
# The last four characters of a long Chinese name. 是否 and 一個 are not cut in half to get there.
_MENU_END = re.compile(
    "(?<=[\u4e00-\u9fff]{4})(?:是(?=否)|一(?=[個个]))?[\u4e00-\u9fff]{3}[\u4e00-\u9fff？！）]\\s*\\Z"
)
_SHORT_HYPHEN = re.compile(r"(?<![\w-])[A-Za-z]{2,7}-[A-Za-z]{2,7}(?![\w-])")
_MENU_TRACK_NAME = re.compile(_USE + r"(?:Personal|Coding) Agent")


def break_menu_labels_between_phrases(output: str) -> str:
    """A long menu entry reads 要讓助手讀取我的 / 檔案嗎？, and never leaves the ？ on a line of its own."""

    def replace(match: re.Match[str]) -> str:
        # "1." and 100 句 stay together, and no line starts with a dash or a slash.
        label = match["name"].replace(" — ", "\u00a0— ").replace(" / ", "\u00a0/ ")
        label = re.sub(r"(?<=\d\.) ", "\u00a0", label)
        label = _NUMBER_AND_UNIT.sub(lambda unit: unit[0].replace(" ", "\u00a0"), label)
        label = break_between_phrases(label).replace("／", "\u2060／")
        # TauricResearch/TradingAgents continues after its slash. 5.1–5.8 is one word, as in the text.
        label = re.sub(r"(?<=[\w.-]{5})/(?=[\w.-]{5})", "/<wbr>", label)
        for word in (_DATE, _RANGE, _SHORT_HYPHEN, _TRACK, _EXERCISE, _MENU_END, _MENU_TRACK_NAME):
            label = word.sub(r'<span class="aaz-menu-word">\g<0></span>', label)
        # The title of the phone menu is a flex box, where every loose piece would get a line of its own.
        return match[1] + (f"<span>{label}</span>" if match[3] else label)

    return _MENU_LABEL.sub(replace, output)


_SHORT_TERMS = re.compile(
    r'<div class="reader-core-terms reader-terms-list">\s*<table\b.*?</table>\s*</div>', re.S
)


def list_short_terms(html: str, *, locale: str) -> str:
    """Show a table of a few core terms as a list: **Workspace** what it is. How this page uses it.

    The Markdown keeps the table, which reads best on GitHub. On the site four to six short
    terms fit one phone screen as a list. The column names and the groups stay on GitHub.
    """
    english = locale == "en"

    def replace(match: re.Match[str]) -> str:
        items = []
        rows = re.findall(r"<tr>(.*?)</tr>", match[0], re.S)
        # A row this step cannot read would vanish from the site without a word.
        if len(rows) < 2 or len(rows) != match[0].count("<tr") or "<td" in rows[0]:
            raise ValueError("reader-terms-list needs a header row, then plain <tr> rows")
        for row in rows[1:]:
            term, meaning, use = re.findall(r"<td[^>]*>(.*?)</td>", row, re.S)
            items.append(f"<li>{term}{' — ' if english else ' '}{meaning}{' ' if english else ''}{use}</li>")
        return "<ul>\n" + "\n".join(items) + "\n</ul>"

    return _SHORT_TERMS.sub(replace, html)


def _served_path(path: str) -> str:
    """`screens/B2.en.png` is published as `en/…/screens/B2.png`; other files keep their path."""
    localized = re.fullmatch(r"(.+)\.(en|zh-Hans)(\.png)", path)
    return f"{localized[2]}/{localized[1]}{localized[3]}" if localized else path


def on_page_content(html: str, *, page, config, files) -> str:
    from mkdocs.utils import get_relative_url

    src = (getattr(page.file, "src_path", "") or "").replace("\\", "/")
    del config, files
    html = rewrite_local_html_links(html, src_path=src, page_url=page.url)
    html = re.sub(r"<p>\s*</p>\s*(?=<h[1-6]\b)", "", _ANCHOR_OF_THE_TITLE.sub("", html))
    html = _UI_ASSET.sub(
        lambda match: match["attr"] + get_relative_url(_served_path(match["path"]), page.url), html
    )
    locale = _locale_for_page(src, page.url)
    html = name_kit_downloads(html, locale=locale)
    html = list_short_terms(embed_live_demos(html, url=page.url), locale=locale)
    if _HOW_TO_USE.fullmatch(src):
        html = _quick_guide(html, locale=locale, page_url=page.url)
    if src.endswith(".md"):
        stem, _ = _strip_locale_suffix(src)
        if stem == "index":
            html = _theme_roadmap_link(html)
            html = _CARD_TASK.sub(lambda task: task[1] + _TITLE_PHRASE.sub("<wbr>", task[2]), html)
            html = break_after_a_comma(html)
        else:
            # The line of links under a title.
            html = re.sub(
                r"(</h1>.*?<blockquote>)(.*?)(?=</blockquote>)",
                lambda line: line[1] + break_after_a_comma(line[2]),
                html,
                count=1,
                flags=re.S,
            )
        if stem in {
            "tracks/personal/A1-read-messages",
            "tracks/personal/A2-check-calendar",
            "tracks/personal/A3-save-the-method",
            "tracks/personal/A4-every-sunday",
            "tracks/cli/A1-cli-intro",
            "tracks/cli/A2-cli-workflow",
            "stages/05-claude-code-ecosystem",
            "tracks/cli/code-and-test",
            "stages/harness-and-loop",
            "stages/review-and-trim",
            "tracks/cli/A3-cli-production",
        }:
            # Instant navigation can restore the old scroll position on the second jump.
            # Keep heading permalinks, explicit targets and cross-page links intact.
            html = re.sub(r'<a href="(#[^"]+)">(?!¶</a>)', r'<a href="\1" target="_self">', html)
        if stem == "stages/01-llm-basics":
            # These links name an <a name>, and instant navigation looks for an id. Let the
            # browser follow them; sections.js opens the closed details around the target.
            html = re.sub(r'<a href="(#user-content-[^"]+)">', r'<a href="\1" target="_self">', html)
        if stem.startswith(("stages/", "tracks/")):
            # The station comes first: "Stage 2", "B4", "Shared by B and C", "Optional".
            # Leave headings with inline markup alone. Material owns their permalink.
            html = re.sub(
                r'(<h1\b[^>]*>)([^<—]{1,40}) — ([^<]+)(?=<a class="headerlink"|</h1>)',
                _chapter_title,
                html,
                count=1,
            )
        if stem.startswith("branches/"):
            html = re.sub(r"(<h1\b[^>]*>[^<（]+)（(For [^<）]+)）", _role_title, html, count=1)
        icon = _PAGE_TITLE_ICONS.get(stem)
        if icon:
            badge = f'<span class="aaz-glyph aaz-title-glyph aaz-glyph--{icon}" aria-hidden="true"></span>'
            html = _PAGE_TITLE.sub(lambda match: match[0] + badge, html, count=1)
    html = keep_heading_marks_on_their_line(html)
    html = keep_numbers_with_units(keep_short_labels_whole(keep_code_words_whole(html)))
    html = enhance_diagram_html(break_titles_between_phrases(html), locale=locale)
    return keep_last_two_characters_together(html)


_ILLUSTRATIONS = {
    "goal": "📌🎯📍⭐",
    "reading": "📚📖📜🙏",
    "tools": "🛠🔧🧰⚙🧯🩺🏗🚧🐛",
    "check": "✅📋📏⚖",
    "branches": "🗺🧭🔀🪜🌳🤔",
    "key": "🚪🔑💡🔐🛡",
    "researcher": "🧪🔬🔎🔭",
    "workflow": "🔄🔁⏱⏳",
    "terminal": "💻",
    "model": "🧩🧱🦙🤖",
    "everyday-users": "🧑☕",
    "setup": "🎒📦🌱",
    "launch": "🚀▶➡⚡",
    "interface": "🖱🌐📊🪞🌏",
    "memory": "🧠",
    "integrate": "🤝🔌🔗",
    "prompt": "💬✍🙋",
    "teacher": "🎓",
}
_MARK_TO_GLYPH = {mark: glyph for glyph, marks in _ILLUSTRATIONS.items() for mark in marks}
# Match a single decorative prefix only. Keep warnings, status, ratings and code intact.
_SECTION_MARK = re.compile(
    r'(?P<tag><(?:h[1-6]|summary)\b[^>]*>|<span class="md-ellipsis">|<nav class="md-nav" aria-label=")'
    r'(?P<space>\s*)(?P<mark>[' + re.escape("".join(_MARK_TO_GLYPH)) + r'])\ufe0f?[ \t]+'
)


# Only lesson callouts use this smaller set. Never translate inline status marks.
_NOTE_MARK = re.compile(
    r'(?P<tag><p>|<li><strong>)(?P<space>\s*)'
    r'(?P<mark>[🎓📍📚📌💡📊📋🐛🔗✍🌏💬🧪])\ufe0f?[ \t]+'
)

# ---- Sections that open on demand -------------------------------------------------
# A lesson used to show 10 to 30 phone screens at once. The site now shows the opening,
# the first section, and one line for each later title. Readers open what they need.
# The chapters that all tracks share also show their core terms and exercises. In C1–C4 only the extra
# exercises are closed, and the second and third main exercise show their titles.
# This runs after the search plugin has read the page, so results still name a section.
_FOLD_LABELS = {
    "zh-TW": ("展開全部段落", "收合全部段落"),
    "zh-Hans": ("展开全部段落", "收起全部段落"),
    "en": ("Open every section", "Close every section"),
}
_MORE_STEPS = {"zh-TW": "還有 {} 個", "zh-Hans": "还有 {} 个", "en": "{} more"}
_VOID_TAGS = frozenset("area base br col embed hr img input link meta source track wbr".split())
_LANDING = '<div class="aaz-landing">'
# An old anchor sits on the line above its heading. It has to open that heading's section.
_ANCHOR = r'<a (?:id|name)="[^"]*"[^>]*></a>'
_ANCHORS_ABOVE = re.compile(rf"(?:\s*(?:<p>(?:\s*{_ANCHOR})+\s*</p>|{_ANCHOR}))+\s*\Z")
# GitHub needs <a id="license"></a> above a title with a course icon. Here the title itself has that id.
_ANCHOR_OF_THE_TITLE = re.compile(
    rf'<a id="([^"]+)"></a>(?=(?:\s|</?p>|{_ANCHOR})*<h[1-6]\b[^>]*\bid="\1")'
)
_EXIT_HEADING = re.compile(r"往下走之前的自我[檢检]查|Self-check before (?:you move on|your next stop)", re.I)
_SAFETY_HEADING = re.compile(r"<h2\b[^>]*>\s*[🛡⚠🛑]")
_TERMS_HEADING = re.compile(r"<h2\b[^>]*>\s*🧩")
# All three tracks start with these four chapters, so everyone needs their terms and exercises.
_FOUNDATION_PAGE = re.compile(r"stages/(?:00-foundations|01-llm-basics|02-prompt-engineering|tools-and-skills)\.")
_FOUNDATION_HEADING = re.compile(
    r"接下[來来]走哪一[條条]|Which track is next|核心名?[詞词]|[動动]手[練练][習习]|\bcore terms\b|\bhands-on exercises\b|^practice:", re.I
)
# C1–C4 build one assistant. Only their extra exercises are optional, so only those stay closed.
_TRIP_PAGE = re.compile(r"stages/(?:03-tool-use-and-hello-agent|04-agent-frameworks|06-memory-rag|07-multi-agent-production)\.")
_EXTRA_EXERCISES = "🔎"
# Policies and other one-minute pages stay whole.
_FOLD_MIN_BLOCKS = 32
# An old anchor on its own line makes a paragraph that shows nothing, so it does not count.
_BLOCK = re.compile(rf"<(?:p(?!>(?:\s*{_ANCHOR})+\s*</p>)|li|tr|pre)\b")
# One box and nothing else, apart from the anchors above it.
_SOLE_BOX = re.compile(rf"\s*(?:<p>)?(?:\s*{_ANCHOR})*\s*(?:</p>)?\s*<details\b.*</details>\s*", re.S)
# About two lines on a laptop. A Chinese character counts as two letters.
_SHORT_TEXT = 200
# "---" keeps two sections apart on GitHub. On the site each section has a line or a box of its own.
_LINE_AT_THE_END = re.compile(r"(?:\s*<hr\b[^>]*>)+\s*\Z")


class _TopHeadings(HTMLParser):
    """Find where each heading of one level starts, outside every other element."""

    def __init__(self, fragment: str, tag: str) -> None:
        super().__init__(convert_charrefs=False)
        self._tag, self._open = tag, []
        self._line_starts = [0]
        for line in fragment.split("\n"):
            self._line_starts.append(self._line_starts[-1] + len(line) + 1)
        self.starts: list[int] = []
        self.feed(fragment)
        self.close()
        if self._open:
            raise ValueError(f"unclosed <{self._open[-1]}>")

    def handle_starttag(self, tag: str, attrs) -> None:
        if tag in _VOID_TAGS:
            return
        if tag == self._tag and not self._open:
            line, column = self.getpos()
            self.starts.append(self._line_starts[line - 1] + column)
        self._open.append(tag)

    def handle_startendtag(self, tag: str, attrs) -> None:
        pass

    def handle_endtag(self, tag: str) -> None:
        if tag in _VOID_TAGS:
            return
        if not self._open or self._open.pop() != tag:
            raise ValueError(f"unexpected </{tag}> at line {self.getpos()[0]}")


def _sections(fragment: str, tag: str) -> tuple[str, list[tuple[str, str]]]:
    """Split a fragment into its opening and ``(title, body)`` pairs."""
    starts = _TopHeadings(fragment, tag).starts
    if not starts:
        return fragment, []
    anchors, cuts = [], []
    for before, start in zip([0, *starts], starts):
        above = _ANCHORS_ABOVE.search(fragment, before, start)
        anchors.append("".join(re.findall(_ANCHOR, above[0])) if above else "")
        cuts.append(above.start() if above else start)
    closing = f"</{tag}>"
    sections = []
    for anchor, start, end in zip(anchors, starts, [*cuts[1:], len(fragment)]):
        title_end = fragment.index(closing, start) + len(closing)
        body = _LINE_AT_THE_END.sub("\n", fragment[title_end:end])
        sections.append((anchor + fragment[start:title_end], body))
    return _LINE_AT_THE_END.sub("\n", fragment[:cuts[0]]), sections


# "Exercise 2:" and "3." only help next to the other steps, so a preview leaves them out.
_STEP_NUMBER = re.compile(
    r"(?:(?:核心|選做|选做)?(?:練習|练习|選修|选修|問題|问题)|(?:Core |Optional )?(?:[Ee]xercise|Elective|Option|Problem))"
    r"\s*[0-9A-Z]+(?:\s*[（(][^（()）]*[)）])?\s*[：:]\s*|[ABC]?\d+(?:\.\d+)?\s*[.·—]\s+"
)
_PICTOGRAPH = re.compile("[\U0001f300-\U0001faff\u2600-\u27bf\u2b50\ufe0f]")


def _preview(body: str, *, locale: str) -> str:
    """Name the first steps inside a section, so a reader can decide before opening it."""
    names = []
    for title, _ in _sections(body, "h3")[1]:
        text = html_lib.unescape(re.sub(r'<a class="headerlink".*?</a>|<[^>]+>', "", title))
        # A star starts a side note about the step.
        text = _PICTOGRAPH.sub("", text.split("⭐")[0])
        text, numbered = _STEP_NUMBER.subn("", " ".join(text.split()), count=1)
        # "Exercise 1: open a page" goes on in lower case. A command name keeps its own spelling.
        names.append(text[:1].upper() + text[1:] if numbered else text)
    if len(names) < 2:
        return ""
    if len(names) > 4:
        names[3:] = [_MORE_STEPS[locale].format(len(names) - 3)]
    # One box for each name, so a long one can use a second line on a phone. The names lost
    # the places to break with their tags.
    return "".join(f"<span>{break_between_phrases(html_lib.escape(name, quote=False))}</span>" for name in names)


def _holds_little(body: str) -> bool:
    """One sentence, or one more closed box, is not worth a tap of its own."""
    if body.count("<details") == 1 and _SOLE_BOX.fullmatch(body):
        return True
    if len(_BLOCK.findall(body)) > 1 or "<img" in body or "<details" in body:
        return False
    text = html_lib.unescape(re.sub(r"<[^>]+>", "", body))
    return sum(2 if unicodedata.east_asian_width(char) in "WF" else 1 for char in text) <= _SHORT_TEXT


def _folded(title: str, body: str, *, level: int, opened: bool, hinted: bool = False, steps: str = "") -> str:
    # The home page says what a section is for, so a visitor can decide before opening it.
    hint = re.match(r"\s*<p>((?:[^<]|</?span\b[^>]*>|<wbr>)+)</p>", body) if hinted else None
    if hint:
        title += f'<span class="aaz-fold__hint">{hint[1]}</span>'
        body = body[hint.end():]
    elif steps:
        title += f'<span class="aaz-fold__hint aaz-fold__hint--steps">{steps}</span>'
    state = " open" if opened else ""
    return (
        f'<details class="aaz-fold aaz-fold--{level}"{state}>\n<summary>{title}</summary>\n'
        f'<div class="aaz-fold__body">\n{body.strip()}\n</div>\n</details>\n'
    )


def _fold_steps(body: str) -> str:
    """Inside a long section, show the first exercise and the titles of the others."""
    if 'class="readme-fold"' in body:
        return body  # The project page brings its own rows, so GitHub readers have them too.
    opening, steps = _sections(body, "h3")
    sizes = [len(_BLOCK.findall(step)) for _, step in steps]
    if len(steps) < 2 or sum(sizes) < 4 * len(steps) or sum(sizes) < 12:
        return body
    return opening + "".join(
        _folded(title, step, level=3, opened=index == 0) for index, (title, step) in enumerate(steps)
    )


def _everyone_needs(title: str, *, foundation: bool) -> bool:
    """Match visible heading text even when a word break splits a phrase."""
    text = html_lib.unescape(re.sub(r'<a class="headerlink".*?</a>|<[^>]+>', "", title))
    text = _PICTOGRAPH.sub("", text).strip()
    return bool(_EXIT_HEADING.search(text) or (foundation and _FOUNDATION_HEADING.search(text)))


def fold_sections(
    content: str, *, locale: str, foundation: bool = False, continuous: bool = False, trip: bool = False
) -> str:
    """Keep a continuous lesson open while retaining navigation and author-supplied details."""
    head, landing, page = content.partition(_LANDING)
    if landing:
        page, tail = page.rsplit("</div>", 1)
        head, tail = head + landing, "</div>" + tail
    else:
        head, page, tail = "", content, ""
    opening, sections = _sections(page, "h2")
    if len(sections) < 3 or len(_BLOCK.findall(page)) < _FOLD_MIN_BLOCKS:
        return content
    show, hide = _FOLD_LABELS[locale]
    button = (
        f'<p class="aaz-fold-tools"><button type="button" data-show="{show}" data-hide="{hide}" hidden>'
        f"{show}</button></p>\n"
    )
    # In the learning guide, leave the no-code examples visible up to Track C.
    guide_intro = 'class="aaz-quick-guide"' in opening
    # The Track B lessons and the Loop page between them share a hands-on path. Keep every step
    # on that path accessible without opening nested boxes. The separate labs retain normal folding.
    ledger = bool(re.search(r'id="(?:ledger-b[1-5]|dinner-loop|dinner-review)"', page))
    on_path = ledger
    folds = []
    for index, (title, body) in enumerate(sections):
        if 'id="ledger-options"' in title:
            on_path = False
        readable = continuous or on_path or (
            ledger and any(marker in title for marker in ("🎯", "✅", "📚", "📖"))
        )
        if guide_intro and f'id="{_GUIDE_FRAGMENTS[locale][-1]}"' in title:
            guide_intro = False
        opened = (
            readable or guide_intro or index == 0 or bool(_SAFETY_HEADING.search(title)) or _holds_little(body)
            or _everyone_needs(title, foundation=foundation) or (trip and _EXTRA_EXERCISES not in title)
        )
        folds.append(_folded(
            title, body if readable else _fold_steps(body), level=2, opened=opened, hinted=bool(landing),
            # A list of core terms is not a list of exercises, and its title already says what it holds.
            steps="" if opened or landing or _TERMS_HEADING.search(title) else _preview(body, locale=locale),
        ))
    return head + opening + button + "".join(folds) + tail


def on_page_context(context, *, page, config, nav):
    del config, nav
    src = (getattr(page.file, "src_path", "") or "").replace("\\", "/")
    if src.endswith(".md"):
        try:
            page.content = fold_sections(
                page.content, locale=_locale_for_page(src, page.url), foundation=bool(_FOUNDATION_PAGE.match(src)),
                trip=bool(_TRIP_PAGE.match(src)),
                # Track A keeps one conversation going, so a folded exercise would hide the next message to send.
                continuous=src.startswith(("branches/for-everyday-users.", "tracks/personal/")),
            )
        except ValueError as error:
            # The line number counts lines of the built page, so name the source file.
            raise ValueError(
                f"{src}: {error}. Close every HTML tag in this page by hand (</li>, </td>, </tr>, </p>)."
            ) from error
    return context


# A warning, a stop sign and a status dot keep their own look and line up like the pictures.
_KEPT_MARK = re.compile(r"(<h[23]\b[^>]*>\s*)([⚠🛑🟢🔵]\ufe0f?)[ \t]+")

# One mark can lead two kinds of section. In a list of titles they would look like the
# same section twice, so the words after the mark choose another picture.
_OTHER_PICTURE = (
    ("goal", re.compile(r"(?:精選|精选|Curated|Featured|Selected)"), "knowledge-worker"),
    ("goal", re.compile(r"(?:這條路|这条路|What this path)"), "branches"),
    ("reading", re.compile(r"(?:先選一個入口|先选一个入口|Choose an entry point)"), "interface"),
)


def illustrate_sections(html: str) -> str:
    """Decorate headings after slug creation. Keep navigation labels text-only."""
    def replace(match: re.Match[str]) -> str:
        tag = match["tag"]
        if tag.startswith(("<span", "<nav")):
            return tag + match["space"]
        glyph = _MARK_TO_GLYPH[match["mark"]]
        for shared, words, other in _OTHER_PICTURE:
            if glyph == shared and words.match(match.string, match.end()):
                glyph = other
                break
        return f'{tag}<span class="aaz-glyph aaz-section-glyph aaz-glyph--{glyph}" aria-hidden="true"></span> '

    html = _KEPT_MARK.sub(r'\1<span class="aaz-section-mark">\2</span> ', html)
    return _NOTE_MARK.sub(replace, _SECTION_MARK.sub(replace, html))


# The tab row has to fit on a laptop, so it shows "Track B" and keeps the rest as a tooltip.
# The sidebar and the page itself still give the full name.
_TRACK_TAB = re.compile(
    r'(<a href="[^"]*" class="md-tabs__link")(>\s*)((?:路線|路线|Track) [ABC]) — ([^<]+?)(\s*</a>)'
)


def shorten_track_tabs(output: str) -> str:
    return _TRACK_TAB.sub(r'\1 title="\4"\2\3\5', output)


# The theme names its search worker in the settings it writes into every page.
_SEARCH_WORKER = re.compile(
    r'("search": "[^"]*assets/javascripts/workers/)(search\.[0-9a-f]+\.min\.js)(")'
)


def search_one_language(output: str, *, locale: str) -> str:
    """Let a search answer in the language of the page, not with every lesson three times."""
    return _SEARCH_WORKER.sub(
        rf"\1search-one-language.js?language={locale}&theme=\2\3", output, count=1
    )


def on_post_page(output: str, *, page, config) -> str:
    src = (getattr(page.file, "src_path", "") or "").replace("\\", "/")
    output = shorten_track_tabs(illustrate_sections(sanitize_theme_placeholders(output)))
    output = break_menu_labels_between_phrases(output)
    output = search_one_language(output, locale=_locale_for_page(src, page.url))
    return add_locale_metadata(
        output, src_path=src, site_url=config.site_url, page_url=page.url
    )
