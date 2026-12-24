"""Search and switch languages in a browser with the scripts the site ships."""

from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import os
from pathlib import Path
from queue import Queue
import re
import shutil
import subprocess
from threading import Thread

import material
import pytest

ROOT = Path(__file__).resolve().parents[1]
WORKERS = "assets/javascripts/workers"

REPORT = """
const expect = (what, actual, right) => {
  if (actual !== right) throw new Error(what + ": " + actual + ", not " + right);
};
const report = (check) => check().then(() => "passed", (error) => error.message)
  .then((result) => fetch("result", { method: "POST", body: result }));
"""

# The search worker of the theme does the searching here, as it does on the site. If a new
# version of the theme answers in another shape, this page stops passing.
SEARCH = """<!doctype html><html><meta charset="utf-8"><script>""" + REPORT + """
const page = (location, title, text) => ({ location, title, text });
const docs = [
  page("en/one/", "Skill lesson", "A Skill is a card."), page("en/one/#part", "Skill part", "Skill"),
  page("en/two/", "Other", "One Skill here."),
  page("one/", "Skill 練習", "這是 Skill"), page("english/", "Skill 英文", "Skill"),
  page("only/", "紀錄", "Hermes"),
  page("zh-Hans/one/", "Skill 练习", "这是 Skill"), page("zh-Hans/two/", "提示词", "提示词"),
];
const config = {
  lang: ["en"], separator: "[\\\\s\\\\-]+", pipeline: PIPELINE,
  fields: { title: { boost: 1000 }, text: { boost: 1 }, tags: { boost: 1000000 } },
};
const start = (language, theme) => {
  const worker = new Worker(`search-one-language.js?language=${language}&theme=${theme}`);
  const ask = (message) => new Promise((done) => {
    worker.onmessage = ({ data }) => done(data);
    worker.onerror = (event) => { event.preventDefault(); done("refused"); };
    worker.postMessage(message);
  });
  return ask;
};
report(async () => {
  for (const [language, words] of Object.entries({
    "zh-TW": { Skill: "english/ one/", Hermes: "only/", "提示词": "zh-Hans/two/", nothing: "" },
    en: { Skill: "en/one/ en/two/", Hermes: "only/", "提示词": "zh-Hans/two/" },
    "zh-Hans": { Skill: "zh-Hans/one/", Hermes: "only/", "提示词": "zh-Hans/two/" },
  })) {
    const ask = start(language, "THEME");
    expect("the search is ready", (await ask({ type: 0, data: { config, docs, options: {} } })).type, 1);
    // The theme adds the star, so a word is found before it is finished.
    for (const [word, right] of Object.entries(words)) {
      const { data } = await ask({ type: 2, data: word + "*" });
      const found = data.items.map((places) => places[0].location.split("#")[0]).sort().join(" ");
      expect(language + " " + word, found, right);
    }
  }
  // The box completes a word only from a title the reader can see in the results.
  for (const [language, right] of [["en", "skill"], ["zh-TW", "skill"], ["zh-Hans", ""]]) {
    const ask = start(language, "THEME");
    const docs = [page("en/one/", "Skill card", "One"), page("zh-Hans/one/", "技能", "Skill")];
    if (language === "zh-TW") docs.pop();
    await ask({ type: 0, data: { config, docs, options: { suggest: true } } });
    expect(language + " completes", (await ask({ type: 2, data: "Skill*" })).data.suggest.join(" "), right);
  }
  expect("another file", await start("en", "other.js")({ type: 2, data: "" }), "refused");
});
</script></html>"""

MENU = """<!doctype html><html lang="zh-TW"><head><meta charset="utf-8">
<link rel="alternate" hreflang="zh-TW" href="https://example.org/docs/">
<link rel="alternate" hreflang="en" href="https://example.org/docs/en/">
</head><body>
<input id="__drawer" type="checkbox"><input id="__search" type="checkbox">
<header data-md-component="header">
<label class="md-header__button" for="__drawer"></label><label class="md-header__button" for="__search"></label>
<div class="md-select"><button></button><div class="md-select__inner">
<a hreflang="zh-TW" href="/docs/">繁體中文</a><a hreflang="en" href="/docs/en/">English</a>
</div></div>
<div data-md-component="search"><input data-md-component="search-query"></div>
</header><div class="md-sidebar--primary"></div>
<a class="lesson" href="/docs/stages/one/">一</a><a class="lesson" href="/docs/en/stages/one/"><b>One</b></a>
<a class="lesson" href="/docs/zh-Hans/stages/one/">一</a><a class="lesson" href="#part">段</a>
<a class="lesson" href="https://example.org/docs/en/">Example</a>
<script>""" + REPORT + """
const document$ = { subscribe(fn) { this.mount = fn; fn(); } };
</script><script src="header-controls.js"></script><script>
const choices = () => [...document.querySelectorAll(".md-select a")].map((link) => link.pathname).join(" ");
report(async () => {
  expect("the first page", choices(), "/docs/ /docs/en/");
  // The theme moves to another page: it changes the head and the page, and keeps the header.
  document.head.querySelectorAll("link").forEach((link) => { link.href += "stages/one/"; });
  document$.mount();
  expect("the next page", choices(), "/docs/stages/one/ /docs/en/stages/one/");
  document.head.querySelectorAll("link").forEach((link) => link.remove());
  document$.mount();
  expect("a page without translations", choices(), "/docs/stages/one/ /docs/en/stages/one/");
  // The theme leaves a link with a target to the browser, which loads the whole page.
  const loaded = [];
  document.addEventListener("click", (event) => {
    event.preventDefault();
    loaded.push(event.target.closest("a").target || "theme");
  });
  document.querySelectorAll(".lesson").forEach((link) => (link.firstElementChild || link).click());
  expect("links to another language", loaded.join(" "), "theme _self _self theme theme");
});
</script></body></html>"""


class _Site(SimpleHTTPRequestHandler):
    def log_message(self, *_):
        pass

    def do_POST(self):
        self.server.answers.put(self.rfile.read(int(self.headers["Content-Length"])).decode("utf8"))
        self.send_response(204)
        self.end_headers()


def _open(page: str, scripts: list[Path], tmp_path: Path) -> str:
    """Open a page next to the scripts it needs and return what it reports."""
    chrome = (shutil.which("google-chrome") or shutil.which("chromium")
              or shutil.which("chrome") or shutil.which("chromium-browser"))
    if not chrome and os.name == "nt":
        installed = Path(os.environ["ProgramFiles"]) / "Google/Chrome/Application/chrome.exe"
        if installed.is_file():
            chrome = str(installed)
    if not chrome:
        if os.environ.get("GITHUB_ACTIONS") == "true":
            pytest.fail("The docs gate needs Chrome or Chromium to check the languages")
        pytest.skip("Install Chrome or Chromium to run the language tests")

    site = tmp_path / "site"
    site.mkdir()
    for script in scripts:
        shutil.copyfile(script, site / script.name)
    (site / "index.html").write_text(page, encoding="utf8")
    # A browser does not start a worker from a file, so serve the folder for a moment.
    server = ThreadingHTTPServer(("127.0.0.1", 0), partial(_Site, directory=str(site)))
    server.answers = Queue()
    Thread(target=server.serve_forever, daemon=True).start()
    browser = subprocess.Popen(
        [chrome, "--headless", "--disable-background-networking", "--no-first-run",
         "--no-proxy-server", f"--user-data-dir={tmp_path / 'profile'}",
         f"http://127.0.0.1:{server.server_port}/index.html"],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    # Workers run on their own clock, so the page says when it is done.
    try:
        return server.answers.get(timeout=40)
    finally:
        browser.terminate()
        browser.wait(timeout=20)
        server.shutdown()
        server.server_close()


def test_a_search_lists_the_language_of_the_reader_first(tmp_path):
    [theme] = (Path(material.__file__).parent / "templates" / WORKERS).glob("search.*.min.js")
    ours = ROOT / "docs/overrides" / WORKERS / "search-one-language.js"
    # Words stay whole, so a name such as Hermes is found the way a reader types it.
    [pipeline] = re.findall(r"^      pipeline: (.+)$", (ROOT / "mkdocs.yml").read_text(encoding="utf8"), re.M)
    page = SEARCH.replace("THEME", theme.name).replace("PIPELINE", pipeline)
    assert _open(page, [theme, ours], tmp_path) == "passed"


def test_the_page_and_its_language_stay_together(tmp_path):
    assert _open(MENU, [ROOT / "docs/javascripts/header-controls.js"], tmp_path) == "passed"
