"""The cover links straight to the localized lessons and first role exercises."""

import re
from pathlib import Path
from xml.etree import ElementTree

import markdown
import pytest
from mkdocs.config import load_config

from mkdocs_hooks import rewrite_local_html_links

ROOT = Path(__file__).resolve().parents[1]
ROLES = ("researcher", "developer", "teacher", "knowledge-worker", "everyday-users")


@pytest.mark.parametrize(
    "suffix, personal, exercise",
    [
        ("", "個人 Agent", "第一個練習"),
        (".zh-Hans", "个人 Agent", "第一个练习"),
        (".en", "Personal Agents", "First exercise"),
    ],
)
def test_landing_entry_destinations(tmp_path, suffix, personal, exercise):
    config = load_config(str(ROOT / "mkdocs.yml"), docs_dir=str(tmp_path))

    def render(stem):
        return markdown.markdown(
            (ROOT / f"{stem}{suffix}.md").read_text(encoding="utf-8"),
            extensions=config["markdown_extensions"],
            extension_configs=config["mdx_configs"],
        )

    def destination(role, heading):
        branch = f"branches/for-{role}"
        targets = re.findall(rf'<h2 id="([^"]+)">(?:<img class="course-symbol" [^>]+>)?[^<]*{heading}', render(branch))
        assert len(targets) == 1, (branch, heading)
        if heading == personal:
            # The permission link is shared with GitHub, independent of image slug differences.
            assert re.search(
                rf'<a id="agent-permissions"></a>(?:</?p>|\s|<a id="-[^"]+"></a>)*<h2 id="{targets[0]}">',
                render(branch),
            )
            return f"{branch}/#agent-permissions"
        return f"{branch}/#{targets[0]}"

    html = rewrite_local_html_links(
        render("index"),
        src_path=f"index{suffix}.md",
        page_url=f"{suffix[1:]}/" if suffix else "",
    )
    assert re.findall(r'<a href="([^"]+)" class="aaz-map-track">', html) == [
        "branches/for-everyday-users/#reminder-practice",
        "stages/03-tool-use-and-hello-agent/",
    ]
    assert html.count('id="course-map"') == 1
    # Material may replace a localized heading fragment with the previous
    # section while scrolling. Keep a stable target just before the exercises.
    route, _ = html.split('<div class="aaz-role-links">', 1)
    assert route.count('href="#role-exercises"') == 1
    assert html.count('id="role-exercises"') == 1
    assert route.split('id="role-exercises"', 1)[1].count("<h2 ") == 1
    intro = html.split('class="aaz-map-foundation"', 1)[0]
    primary = re.findall(r'<a class="aaz-primary" href="([^"]+)">', intro)
    assert primary == [destination("everyday-users", exercise)]
    assert 'class="aaz-build" href="stages/03-tool-use-and-hello-agent/"' in intro
    # The route choice leads. Its explanation and Stage 0 link follow the map.
    explanation = route.split('class="aaz-map-tracks"', 1)[1]
    assert '<a href="https://muse.ai/">Meta Muse</a>' in explanation
    assert 'href="stages/00-foundations/"' in explanation
    # Instant navigation can change a Stage 0 hash without scrolling to it
    # after entry from the homepage. Load the lesson in the same tab natively.
    lesson_links = re.findall(r'<a [^>]*href="stages/00-foundations/[^"]*"[^>]*>', html)
    assert len(lesson_links) >= 3
    assert all('target="_self"' in link for link in lesson_links)
    assert "Python" not in intro
    assert 'href="resources/first-python/#first-local-exercise"' in html
    assert f'href="{destination("everyday-users", personal)}"' in html.split('class="aaz-role-links"', 1)[0]
    choices = html.split('<div class="aaz-role-links">', 1)[1].split("</div>", 1)[0]
    links = ElementTree.fromstring(choices.strip()).findall("li/a")
    # The researcher's opening is itself a worked example. Keep the old
    # single-paper exercise address available to existing readers, too.
    previous = {
        "": "-第一個練習核對一篇-paper-的三個答案",
        ".zh-Hans": "-第一个练习核对一篇-paper-的三个答案",
        ".en": "-first-exercise-verify-three-answers-about-one-paper",
    }
    assert destination("researcher", exercise) == f"branches/for-researcher/#{previous[suffix]}"
    assert [link.get("href") for link in links] == [
        destination(role, "📌" if role == "researcher" else exercise) for role in ROLES
    ]
    for link in links:
        assert link.findtext(".//strong")
        assert link.findtext('.//span[@class="aaz-role-task"]')
