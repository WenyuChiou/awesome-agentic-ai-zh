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
    "suffix, exercise, reminder, permissions",
    [
        ("", "第一個練習", "朋友沒說幾點", "行事曆"),
        (".zh-Hans", "第一个练习", "朋友没说几点", "日历"),
        (".en", "First exercise", "didn’t say what time", "calendar"),
    ],
)
def test_landing_entry_destinations(tmp_path, suffix, exercise, reminder, permissions):
    config = load_config(str(ROOT / "mkdocs.yml"), docs_dir=str(tmp_path))

    def render(stem):
        return markdown.markdown(
            (ROOT / f"{stem}{suffix}.md").read_text(encoding="utf-8"),
            extensions=config["markdown_extensions"],
            extension_configs=config["mdx_configs"],
        )

    def destination(role, heading, anchor=None):
        branch = f"branches/for-{role}"
        targets = re.findall(
            rf'<h[23] id="([^"]+)">(?:<img class="course-symbol" [^>]+>)?[^<]*{heading}', render(branch)
        )
        assert len(targets) == 1, (branch, heading)
        if anchor:
            # Short links are shared with GitHub, independent of image slug differences.
            assert re.search(
                rf'<a id="{anchor}"></a>(?:</?p>|\s|<a id="[^"]+"></a>)*<h[23] id="{targets[0]}">',
                render(branch),
            ), (branch, anchor)
        return f"{branch}/#{anchor or targets[0]}"

    html = rewrite_local_html_links(
        render("index"),
        src_path=f"index{suffix}.md",
        page_url=f"{suffix[1:]}/" if suffix else "",
    )
    assert re.findall(r'<a href="([^"]+)" class="aaz-map-track">', html) == [
        "branches/for-everyday-users/#reminder-practice",
        "tracks/cli/A1-cli-intro/",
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
    first_reminder = destination("everyday-users", reminder, "reminder-practice")
    assert primary == [first_reminder]
    assert 'class="aaz-coding" href="tracks/cli/A1-cli-intro/"' in intro
    assert 'class="aaz-build" href="stages/03-tool-use-and-hello-agent/"' in intro
    # The route choice leads. Its explanation and Stage 0 link follow the map.
    explanation = route.split('class="aaz-map-tracks"', 1)[1]
    assert re.search(
        r'<a href="https://muse\.ai/"><img\b[^>]*src="resources/ui/brands/muse\.webp"[^>]*> Meta Muse</a>',
        explanation,
    )
    assert 'href="stages/00-foundations/"' in explanation
    # Instant navigation can change a Stage 0 hash without scrolling to it
    # after entry from the homepage. Load the lesson in the same tab natively.
    lesson_links = re.findall(r'<a [^>]*href="stages/00-foundations/[^"]*"[^>]*>', html)
    assert len(lesson_links) >= 3
    assert all('target="_self"' in link for link in lesson_links)
    assert "Python" not in intro
    assert 'href="resources/first-python/#first-local-exercise"' in html
    calendar = destination("everyday-users", permissions, "agent-permissions")
    assert f'href="{calendar}"' in html.split('class="aaz-role-links"', 1)[0]
    choices = html.split('<div class="aaz-role-links">', 1)[1].split("</div>", 1)[0]
    links = ElementTree.fromstring(choices.strip()).findall("li/a")
    # The researcher's first exercise is the number check in the opening
    # example. Keep the old single-paper and reminder addresses available to
    # existing readers, too.
    paper, message = {
        "": ("-第一個練習核對一篇-paper-的三個答案", "-第一個練習把虛構訊息變成可核對的提醒"),
        ".zh-Hans": ("-第一个练习核对一篇-paper-的三个答案", "-第一个练习把虚构消息变成可核对的提醒"),
        ".en": (
            "-first-exercise-verify-three-answers-about-one-paper",
            "-first-exercise-turn-a-fictional-message-into-a-checkable-reminder",
        ),
    }[suffix]
    researcher = render("branches/for-researcher")
    assert re.search(rf'<a id="{paper}"></a></p>\s*<h2 id="[^"]+">🛠 ', researcher)
    opening, number_check = researcher.split('<a id="first-exercise"></a>')
    assert 'href="#first-exercise"' in opening
    assert re.match(r'\s*<a id="research-check"></a></p>\s*<h3 id="[^"]+">4\. ', number_check)
    assert "51.5%" in number_check.split("<h3 ", 2)[1]
    assert f'<a id="{message}"></a>' in render("branches/for-everyday-users")
    assert [link.get("href") for link in links] == [
        destination("researcher", "📌"),
        *(destination(role, exercise, "first-exercise") for role in ROLES[1:-1]),
        first_reminder,
    ]
    for link in links:
        assert link.findtext(".//strong")
        assert link.findtext('.//span[@class="aaz-role-task"]')
