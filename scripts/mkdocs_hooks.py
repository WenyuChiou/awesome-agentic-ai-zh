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

# Rewrite in-content links to the root README (now `about.md`) -> about, so
# they resolve on the site. A leading `examples/` breaks the `(?:\.\./)*`
# prefix match, so examples/.../README.md links are left untouched.
_README_LINK = re.compile(r'(\]\((?:\.\./)*)README((?:\.en|\.zh-Hans)?\.md)')
_HTML_LINK = re.compile(
    r'(?P<prefix><a\b[^>]*?\bhref\s*=\s*)(?P<quote>["\'])'
    r'(?P<href>[^"\']+)(?P=quote)',
    re.IGNORECASE,
)
_UI_ASSET = re.compile(
    r'(?P<attr>\b(?:src|srcset)=")(?:\.\./)*'
    r'(?P<path>resources/ui/(?:brands|course)/[a-z-]+\.(?:svg|png|webp))(?=")'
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
    "tracks/cli/A1-cli-intro": "knowledge-worker",
    "tracks/cli/code-and-test": "terminal",
    "tracks/cli/A2-cli-workflow": "reading",
    "tracks/cli/A3-cli-production": "check",
    "branches/for-researcher": "researcher",
    "branches/for-developer": "developer",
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
    "zh-TW": "先學共用基礎，再選一條：A 直接用 AI Agent，B 用 Coding agent 開發，C 自己建一套 Agentic Workflow。",
    "en": "Start with the shared foundation. Then choose A: use an AI agent directly, "
    "B: develop with a coding agent, or C: build your own agentic workflow.",
    "zh-Hans": "先学共用基础，再选一条：A 直接用 AI Agent，B 用 Coding agent 开发，C 自己建一套 Agentic Workflow。",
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
            repo_target.is_file()
            and target.startswith(("examples/capstone/quotation-review/", "examples/shopping-list/"))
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
        return (
            '<figure class="aaz-diagram">\n'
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

    # Every track starts after Stage 3, and the capstone serves them all, so only
    # change one direction.
    for first in ("A1-cli-intro", "03-tool-use-and-hello-agent"):
        if first in pages and "tools-and-skills" in pages:
            pages[first].previous_page = pages["tools-and-skills"]
    if "08-agent-interfaces" in pages and "CAPSTONE" in pages:
        pages["08-agent-interfaces"].next_page = pages["CAPSTONE"]
    for last, section in (
        ("for-everyday-users", "track-a-project"),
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
        pages["00-foundations"].previous_page = None
    if "07.5-advanced-agentic-concepts" in pages:
        pages["07.5-advanced-agentic-concepts"].next_page = None

    # Tracks B and C both pass through the shared pages: B4 to B5, and C3 to C4.
    shared = [pages[name] for name in _SHARED_BC_TITLES if name in pages]
    if len(shared) != len(_SHARED_BC_TITLES):
        return nav
    links = [
        Link(titles[_locale_for_page(page.file.src_uri, page.url)], page.url)
        for page, titles in zip(shared, _SHARED_BC_TITLES.values(), strict=True)
    ]
    for before, after in (
        ("05-claude-code-ecosystem", "A3-cli-production"),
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
    markdown = _README_LINK.sub(r"\1about\2", markdown)
    del basename, config, files
    return strip_github_language_switcher(markdown)


_GUIDE_TITLES = {"zh-TW": "怎麼用這份教材", "zh-Hans": "怎么用这份教材", "en": "How to use this curriculum"}
_GUIDE_LINKS = {
    "zh-TW": ("快速掃讀", "先跑範例", "六步練習", "卡住時", "個人進度清單"),
    "zh-Hans": ("快速浏览", "先跑示例", "六步练习", "卡住时", "个人进度清单"),
    "en": ("Quick guide", "Run the starter", "Six steps", "Get unstuck", "Personal checklist"),
}
_GUIDE_FRAGMENTS = {
    "zh-TW": ("先認識-starterpy", "六步學習循環", "如果卡住"),
    "zh-Hans": ("先认识-starterpy", "六步学习循环", "如果卡住"),
    "en": ("meet-starterpy", "six-steps-to-learn", "if-you-get-stuck"),
}


def _quick_guide(content: str, *, locale: str, page_url: str) -> str:
    """Place jump links after the introduction without changing heading IDs."""
    from mkdocs.utils import get_relative_url

    opening = re.match(r"\s*<h1\b[^>]*>.*?</h1>\s*<p>.*?</p>", content, re.DOTALL)
    fragments = _GUIDE_FRAGMENTS[locale]
    if not opening or not all(f'id="{key}"' in content for key in fragments):
        return content
    title, *labels, checklist = _GUIDE_LINKS[locale]
    jump_links = zip((f"#{key}" for key in fragments), labels, strict=True)
    progress = get_relative_url(_site_path_for_source("PROGRESS.md", locale=locale), page_url)
    links = [*jump_links, (progress, checklist)]
    items = "".join(f'<li><a href="{href}">{label}</a></li>' for href, label in links)
    panel = f'<nav class="aaz-quick-guide" aria-label="{title}"><strong>{title}</strong><ul>{items}</ul></nav>'
    intro = re.sub(
        r"(<h1\b[^>]*>)[^<]+(?=<a\b|</h1>)",
        lambda match: match[1] + _GUIDE_TITLES[locale],
        opening[0],
        count=1,
    )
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


def name_kit_downloads(html: str, *, locale: str) -> str:
    """Save a translated practice kit under the name its lesson tells readers to keep.

    The multilingual build serves shopping-list.en.zip as en/…/shopping-list.zip.
    """
    if locale == "zh-TW":
        return html
    return re.sub(
        r'(<a href="[^"]*examples/shopping-list/shopping-list\.zip")',
        rf'\1 download="shopping-list.{locale}.zip"',
        html,
    )


_INLINE_CODE = re.compile(r"(<pre\b.*?</pre>)|<code>([^<]+)</code>", re.S)
# One flag, file name or short path. Longer ones may still wrap on a phone.
_CODE_WORD = re.compile(r"(?<!\S)(?=\S*[^\w\s])\S{2,20}(?!\S)")


def keep_code_words_whole(html: str) -> str:
    """Let `git restore --staged` wrap at its spaces, never inside `--staged`."""

    def replace(match: re.Match[str]) -> str:
        if match[1]:
            return match[1]
        words = _CODE_WORD.sub(r'<span class="aaz-code-word">\g<0></span>', match[2])
        return f"<code>{words}</code>"

    return _INLINE_CODE.sub(replace, html)


# Tags, code and scripts match first and pass through, so only running text changes.
_TEXT_RUN = re.compile(
    r"(<!--.*?-->|<(pre|code|script|style|svg|textarea)\b.*?</\2>"
    r"""|<(?:"[^"]*"|'[^']*'|[^>"'])*>)|([^<]+)""",
    re.S,
)
_DATE = re.compile(r"(?<![\w-])\d{4}-\d{2}-\d{2}(?: UTC)?(?![\w-])")
_NUMBER_AND_UNIT = re.compile(r"(?:(第) )?(?<![A-Za-z0-9_.])(\d[\d,.–-]*) (?=[\u4e00-\u9fff])")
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
        return _STARS.sub(r'<span class="aaz-whole">\g<0></span>', text)

    return _TEXT_RUN.sub(replace, html)


_TABLE_LABEL = re.compile(r"(<th\b[^>]*>|<tr>\s*<td\b[^>]*>)([^<\n]+)(?=</t[hd]>)")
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

    Six Chinese characters for a column heading, five for a row label. Longer
    ones still wrap, so a narrow column never pushes the table past the page,
    but between words: 官方模型 / 生態, not 官方模 / 型生態.
    """

    def replace(match: re.Match[str]) -> str:
        label = html_lib.unescape(match[2]).strip()
        width = sum(2 if ord(char) > 0x2E7F else 1 for char in label)
        row_label = 'scope="row' in match[1] or "<td" in match[1]
        if not label or width > (10 if row_label else 12):
            words = _LABEL_WORD.sub(r'<span class="aaz-whole">\g<0></span>', match[2])
            # "Framework/Workflow" may continue on the next line after its slash.
            return match[1] + re.sub(r"(?<=[A-Za-z])/(?=[A-Za-z])", "/<wbr>", words)
        return f'{match[1]}<span class="aaz-whole">{match[2]}</span>'

    return _TABLE_LABEL.sub(replace, html)


_HEADING_NAME = re.compile(r"(Claude|AI|Coding|Agentic|Prompt) (Code|Agent|Workflow|Engineering)", re.I)


def keep_heading_marks_on_their_line(html: str) -> str:
    """Never start a heading line with the dash or slash before it, or split a name such as Claude Code."""

    def tidy(match: re.Match[str]) -> str:
        # A chapter title hides its separator, " — ", and puts the subtitle on the next line.
        if match[1] or match[3] == " — ":
            return match[0]
        text = _HEADING_NAME.sub("\\1\u00a0\\2", match[3].replace(" — ", "\u00a0— "))
        return re.sub(r"[A-Za-z]+／", r'<span class="aaz-whole">\g<0></span>', text)

    return re.sub(
        r"(<h[1-4]\b[^>]*>)(.*?)(?=</h[1-4]>)",
        lambda heading: heading[1] + _TEXT_RUN.sub(tidy, heading[2]),
        html,
        flags=re.S,
    )


def on_page_content(html: str, *, page, config, files) -> str:
    from mkdocs.utils import get_relative_url

    src = (getattr(page.file, "src_path", "") or "").replace("\\", "/")
    del config, files
    html = rewrite_local_html_links(html, src_path=src, page_url=page.url)
    html = _UI_ASSET.sub(
        lambda match: match["attr"] + get_relative_url(match["path"], page.url), html
    )
    locale = _locale_for_page(src, page.url)
    html = name_kit_downloads(html, locale=locale)
    if _HOW_TO_USE.fullmatch(src):
        html = _quick_guide(html, locale=locale, page_url=page.url)
    if src.endswith(".md"):
        stem, _ = _strip_locale_suffix(src)
        if stem == "index":
            html = _theme_roadmap_link(html)
        if stem in {
            "tracks/cli/A1-cli-intro",
            "tracks/cli/code-and-test",
            "tracks/cli/A2-cli-workflow",
            "stages/05-claude-code-ecosystem",
            "stages/harness-and-loop",
            "stages/review-and-trim",
            "tracks/cli/A3-cli-production",
        }:
            # Instant navigation can restore the old scroll position on the second jump.
            # Keep heading permalinks, explicit targets and cross-page links intact.
            html = re.sub(r'<a href="(#[^"]+)">(?!¶</a>)', r'<a href="\1" target="_self">', html)
        if stem == "stages/01-llm-basics":
            # Let the browser reveal the nested details and scroll on repeat visits.
            # Material's instant navigation can restore the preceding heading instead.
            html = html.replace(
                '<a href="#user-content-model-reference">',
                '<a href="#user-content-model-reference" target="_self">',
            )
        if stem.startswith(("stages/", "tracks/cli/")):
            # The station comes first: "Stage 2", "B4", "Shared by B and C", "Optional".
            # Leave headings with inline markup alone. Material owns their permalink.
            html = re.sub(
                r'(<h1\b[^>]*>)([^<—]{1,40}) — ([^<]+)(?=<a class="headerlink"|</h1>)',
                _chapter_title,
                html,
                count=1,
            )
        icon = _PAGE_TITLE_ICONS.get(stem)
        if icon:
            badge = f'<span class="aaz-glyph aaz-title-glyph aaz-glyph--{icon}" aria-hidden="true"></span>'
            html = _PAGE_TITLE.sub(lambda match: match[0] + badge, html, count=1)
    html = keep_heading_marks_on_their_line(html)
    html = keep_numbers_with_units(keep_short_labels_whole(keep_code_words_whole(html)))
    return enhance_diagram_html(html, locale=locale)


_ILLUSTRATIONS = {
    "goal": "📌🎯📍⭐",
    "reading": "📚📖📜🙏",
    "tools": "🛠🔧🧰⚙🧯🩺🏗🚧🐛",
    "check": "✅📋📏⚖",
    "branches": "🗺🚪🧭🔀🪜🌳🤔",
    "key": "🔑💡🔐🛡",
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
    "prompt": "💬✍",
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

def illustrate_sections(html: str) -> str:
    """Decorate headings after slug creation. Keep navigation labels text-only."""
    def replace(match: re.Match[str]) -> str:
        tag = match["tag"]
        if tag.startswith(("<span", "<nav")):
            return tag + match["space"]
        glyph = _MARK_TO_GLYPH[match["mark"]]
        return f'{tag}<span class="aaz-glyph aaz-section-glyph aaz-glyph--{glyph}" aria-hidden="true"></span> '

    return _NOTE_MARK.sub(replace, _SECTION_MARK.sub(replace, html))


# The tab row has to fit on a laptop, so it shows "Track B" and keeps the rest as a tooltip.
# The sidebar and the page itself still give the full name.
_TRACK_TAB = re.compile(
    r'(<a href="[^"]*" class="md-tabs__link")(>\s*)((?:路線|路线|Track) [ABC]) — ([^<]+?)(\s*</a>)'
)


def shorten_track_tabs(output: str) -> str:
    return _TRACK_TAB.sub(r'\1 title="\4"\2\3\5', output)


def on_post_page(output: str, *, page, config) -> str:
    src = (getattr(page.file, "src_path", "") or "").replace("\\", "/")
    output = shorten_track_tabs(illustrate_sections(sanitize_theme_placeholders(output)))
    return add_locale_metadata(
        output, src_path=src, site_url=config.site_url, page_url=page.url
    )
