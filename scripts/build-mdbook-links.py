"""Stage only selected chapters and repair their links after mdBook renders them."""

from __future__ import annotations

import argparse
import html
from pathlib import Path
import posixpath
import re
import shutil
from urllib.parse import quote, unquote, urlsplit

from mkdocs_hooks import _GITHUB_BLOB_ROOT, _is_public_markdown, _site_path_for_source

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://wenyuchiou.github.io/awesome-agentic-ai-zh/"
BOOK = ROOT / "book"
CHAPTER_LINK = re.compile(r"\]\(([^)]+\.md)\)")
HTML_TAG = re.compile(r"<(?:a|img|source)\b[^>]*>", re.IGNORECASE)
URL_ATTR = re.compile(r"""(?P<name>\s(?:href|src|srcset)=)(?P<quote>["'])(?P<url>.*?)(?P=quote)""")
ARROW = re.compile(
    r"""<a rel="(?P<rel>prev|next)[^"]*" href="(?P<url>[^"]*)".*?</a>""", re.DOTALL
)
# mdBook lists each chapter once, so its arrows run straight from one track into the
# next. These follow the lesson order of each track instead, as mkdocs_hooks.on_nav does.
ARROWS = {
    ("tracks/personal/A1-read-messages.html", "prev"): "stages/tools-and-skills.html",
    ("tracks/personal/A4-every-sunday.html", "next"): "CAPSTONE.html#track-a-project",
    # The settings page sits after A4 in the menu. It is not a step of the track.
    ("resources/personal-assistant-reference.html", "prev"): None,
    ("resources/personal-assistant-reference.html", "next"): None,
    ("tracks/cli/A1-cli-intro.html", "prev"): "stages/tools-and-skills.html",
    ("tracks/cli/A3-cli-production.html", "next"): "CAPSTONE.html#track-a-project",
    ("stages/03-tool-use-and-hello-agent.html", "prev"): "stages/tools-and-skills.html",
    ("stages/04-agent-frameworks.html", "next"): "stages/harness-and-loop.html",
    ("stages/07-multi-agent-production.html", "prev"): "stages/review-and-trim.html",
    ("stages/07-multi-agent-production.html", "next"): "CAPSTONE.html#track-b-project",
    # Tracks B and C both pass through these two pages. Their text links to both tracks.
    ("stages/harness-and-loop.html", "prev"): None,
    ("stages/review-and-trim.html", "next"): None,
}
HTML_ID = re.compile(r"""\sid=["']([^"']+)["']""")


def stage_chapters(source: Path, repo: Path) -> None:
    for relative in CHAPTER_LINK.findall((source / "SUMMARY.md").read_text(encoding="utf-8")):
        chapter = source / relative
        chapter.parent.mkdir(parents=True, exist_ok=True)
        original = repo / ("book/intro.md" if relative == "README.md" else relative)
        shutil.copyfile(original, chapter)


def site_page(source: str, fragment: str = "", query: str = "") -> str:
    route = SITE + _site_path_for_source(source)
    if query:
        route += f"?{query}"
    return route + (f"#{fragment}" if fragment else "")


def resolve_url(
    url: str, *, page: str, output: Path, repo: Path, ids: dict[str, set[str]]
) -> str:
    parts = urlsplit(url)
    if parts.scheme or parts.netloc or url.startswith("/") or not parts.path:
        return url
    relative = posixpath.normpath(posixpath.join(posixpath.dirname(page), unquote(parts.path)))
    if relative == ".." or relative.startswith("../"):
        return url
    fragment = unquote(parts.fragment)
    suffix = Path(relative).suffix
    if suffix in {".md", ".html"}:
        rendered = relative.removesuffix(suffix) + ".html"
        if rendered in ids and (not fragment or fragment in ids[rendered]):
            return parts._replace(path=parts.path.removesuffix(suffix) + ".html").geturl()
        source = relative.removesuffix(suffix) + ".md"
        if (repo / source).is_file():
            if _is_public_markdown(source):
                return site_page(source, parts.fragment, parts.query)
            url = _GITHUB_BLOB_ROOT + quote(source, safe="/")
            return urlsplit(url)._replace(query=parts.query, fragment=parts.fragment).geturl()

    asset = repo / relative
    destination = output / relative
    image = relative.startswith((
        "resources/", "stages/", "branches/", "walkthroughs/", "examples/ledger/screens/",
        "examples/dinner/screens/",
    )) and suffix in {
        ".png", ".svg", ".webp", ".jpg", ".jpeg", ".gif",
    }
    # The local exercise links straight to the ZIP. Never send <img> to a GitHub HTML viewer.
    kit = re.fullmatch(r"examples/(ledger|dinner)/\1(?:\.en|\.zh-Hans)?\.zip", relative)
    if (image or kit) and asset.is_file():
        destination.parent.mkdir(parents=True, exist_ok=True)
        if not destination.is_file():
            shutil.copyfile(asset, destination)
        return url
    if destination.is_file():
        return url

    if asset.is_file():
        target = _GITHUB_BLOB_ROOT + quote(relative, safe="/")
    elif asset.is_dir():
        readme = relative.rstrip("/") + "/README.md"
        if (repo / readme).is_file() and _is_public_markdown(readme):
            return site_page(readme, parts.fragment, parts.query)
        target = _GITHUB_BLOB_ROOT.replace("/blob/", "/tree/") + quote(relative, safe="/")
    else:
        return url

    return urlsplit(target)._replace(query=parts.query, fragment=parts.fragment).geturl()


def point_arrows(content: str, *, page: str) -> str:
    def replace(match: re.Match[str]) -> str:
        if (page, match["rel"]) not in ARROWS:
            return match[0]
        target = ARROWS[page, match["rel"]]
        if target is None:
            return ""
        url = posixpath.relpath(target, posixpath.dirname(page) or ".")
        return match[0].replace(f'href="{match["url"]}"', f'href="{url}"', 1)

    return ARROW.sub(replace, content)


def finish_book(output: Path, repo: Path) -> None:
    pages = {path.relative_to(output).as_posix(): path for path in output.rglob("*.html")}
    documents = {name: path.read_text(encoding="utf-8") for name, path in pages.items()}
    ids = {name: set(HTML_ID.findall(content)) for name, content in documents.items()}
    for name, path in pages.items():
        def replace(match: re.Match[str]) -> str:
            original = html.unescape(match["url"])
            target = resolve_url(original, page=name, output=output, repo=repo, ids=ids)
            return match[0] if target == original else (
                f'{match["name"]}{match["quote"]}{html.escape(target, quote=True)}{match["quote"]}'
            )

        content = HTML_TAG.sub(lambda tag: URL_ATTR.sub(replace, tag[0]), documents[name])
        content = point_arrows(content, page=name)
        path.write_text(content, encoding="utf-8")
    print(f"Finished asset and link resolution for {len(pages)} book pages.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("step", choices=("stage", "finish"))
    if parser.parse_args().step == "stage":
        stage_chapters(BOOK / "src", ROOT)
    else:
        finish_book(BOOK / "dist", ROOT)
