"""Run the search worker the site ships and look at the pages it keeps."""

from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import os
from pathlib import Path
from queue import Queue
import shutil
import subprocess
from threading import Thread

import pytest

WORKER = (
    Path(__file__).resolve().parents[1]
    / "docs/overrides/assets/javascripts/workers/search-one-language.js"
)

# Stands in for the search worker of the theme: it reports the pages it was given.
THEME = """addEventListener("message", ({ data }) => {
  postMessage(data.type === 0 ? data.data.docs.map(page => page.location).join() : "asked " + data.data);
});"""

PAGE = """<!doctype html><html><meta charset="utf-8"><script>
const pages = ["", "stages/one/", "stages/one/#part", "english/", "en/", "en/stages/one/#part",
  "zh-Hans/", "zh-Hans/stages/one/"];
const wanted = {
  "zh-TW": ",stages/one/,stages/one/#part,english/",
  en: "en/,en/stages/one/#part",
  "zh-Hans": "zh-Hans/,zh-Hans/stages/one/",
};
const ask = (language, theme, message) => new Promise((done) => {
  const worker = new Worker(`search-one-language.js?language=${language}&theme=${theme}`);
  worker.onmessage = ({ data }) => done(data);
  worker.onerror = (event) => { event.preventDefault(); done("refused"); };
  worker.postMessage(message);
});
const expect = (what, actual, right) => {
  if (actual !== right) throw new Error(what + ": " + actual + ", not " + right);
};
(async () => {
  const theme = "search.0a1b2c3d.min.js";
  for (const [language, right] of Object.entries(wanted)) {
    const docs = pages.map((location) => ({ location }));
    expect(language, await ask(language, theme, { type: 0, data: { docs } }), right);
    expect("a question goes through", await ask(language, theme, { type: 2, data: "Skill" }), "asked Skill");
  }
  expect("another file", await ask("en", "other.js", { type: 2, data: "" }), "refused");
  return "passed";
})().catch((error) => error.message).then((result) => fetch("result", { method: "POST", body: result }));
</script></html>"""


class _Site(SimpleHTTPRequestHandler):
    def log_message(self, *_):
        pass

    def do_POST(self):
        self.server.answers.put(self.rfile.read(int(self.headers["Content-Length"])).decode("utf8"))
        self.send_response(204)
        self.end_headers()


def test_each_language_searches_only_its_own_pages(tmp_path):
    chrome = (shutil.which("google-chrome") or shutil.which("chromium")
              or shutil.which("chrome") or shutil.which("chromium-browser"))
    if not chrome and os.name == "nt":
        installed = Path(os.environ["ProgramFiles"]) / "Google/Chrome/Application/chrome.exe"
        if installed.is_file():
            chrome = str(installed)
    if not chrome:
        if os.environ.get("GITHUB_ACTIONS") == "true":
            pytest.fail("The docs gate needs Chrome or Chromium to check the search")
        pytest.skip("Install Chrome or Chromium to run the search test")

    site = tmp_path / "site"
    site.mkdir()
    shutil.copyfile(WORKER, site / WORKER.name)
    (site / "search.0a1b2c3d.min.js").write_text(THEME, encoding="utf8")
    (site / "other.js").write_text(THEME, encoding="utf8")
    (site / "index.html").write_text(PAGE, encoding="utf8")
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
        assert server.answers.get(timeout=40) == "passed"
    finally:
        browser.terminate()
        browser.wait(timeout=20)
        server.shutdown()
        server.server_close()
