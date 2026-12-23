"""Open and close lesson sections in a browser with the script the site ships."""

import os
from pathlib import Path
import shutil
import subprocess

import pytest

PAGE = """<!doctype html><html><meta charset="utf-8">
<style>
summary { display: block; }
.tall { height: 1500px; }
</style>
<nav class="md-nav--secondary"><a href="#three">Three</a><a href="#step">Step</a><a href="#note">Note</a></nav>
<main class="md-content">
<a id="jump" href="#deep">Go to the step</a>
<a id="jump-name" href="#by-name">Go to the named place</a>
<p class="aaz-fold-tools"><button type="button" data-show="Show all" data-hide="Hide all" hidden>Show all</button></p>
<div id="folds">
<details class="aaz-fold" open><summary><h2 id="one">One</h2></summary><div class="tall"></div></details>
<details class="aaz-fold"><summary><h2 id="two">Two</h2></summary><div class="tall"></div></details>
<details class="aaz-fold"><summary><h2 id="three">Three</h2></summary><div class="aaz-fold__body">
<details class="aaz-fold"><summary><h3 id="step">Step</h3></summary><p id="deep">Here <a name="by-name"></a></p></details>
<div class="tall"></div></div></details>
</div>
<p>Not about the box. <a id="inline"></a></p>
<details id="box"><summary>More</summary><h4 id="note">Note</h4></details>
<p><a id="older"></a> <a id="old"></a></p>
<details id="named"><summary>Named by the line above</summary><p>Text</p></details>
</main>
<script>
const closed = document.getElementById("folds").innerHTML;
const document$ = { subscribe(fn) { this.mount = fn; fn(); } };
</script>
<script src="sections.js"></script>
<script>
(async () => {
  const folds = document.getElementById("folds");
  const button = document.querySelector("button");
  const later = () => new Promise(done => setTimeout(done, 100));
  const open = () => [...document.querySelectorAll("#folds details")].map(box => Number(box.open)).join("");
  // Titles in the contents list that sit inside a closed section or box.
  const hidden = () => [...document.querySelectorAll("nav a[data-closed]")].map(link => link.textContent).join();
  const seen = id => {
    const top = document.getElementById(id).getBoundingClientRect().top;
    return top > -1 && top < innerHeight;
  };
  const expect = (what, actual, wanted) => {
    if (actual !== wanted) throw new Error(what + ": " + actual + ", not " + wanted);
  };
  await later();
  const before = sessionStorage.getItem("before");
  if (before === "a new visit") {
    expect("a new visit starts with one open section", open(), "1000");
    document.title = "passed";
    return;
  }
  if (before) {
    expect("a reload keeps the open sections", open(), before);
    expect("and the same line", Math.round(scrollY), 700);
    sessionStorage.setItem("before", "a new visit");
    location.assign(location.pathname + "?again");
    return;
  }
  expect("a page starts with one open section", open(), "1000");
  expect("the button is ready", [button.hidden, button.textContent].join(), "false,Show all");
  expect("the contents list knows which titles are out of sight", hidden(), "Step,Note");
  const box = document.getElementById("box");
  box.open = true;
  await later();
  expect("a title comes back when its box opens", hidden(), "Step");

  // The theme changes the address and puts in a new page. The browser opens nothing for it.
  history.pushState(null, "", "#deep");
  folds.innerHTML = closed;
  document$.mount();
  await later();
  expect("a link from another page opens the section and the step", open(), "1011");
  expect("the linked line is on screen", seen("deep"), true);
  expect("and the contents list can point at the step again", hidden(), "");

  button.click();
  await later();
  expect("one click opens every section", open() + button.textContent, "1111Hide all");
  button.click();
  await later();
  expect("another click closes them", open() + button.textContent, "0000Show all");

  // Not every browser opens a closed section for a link, so do not let this one help.
  const jump = document.getElementById("jump");
  jump.addEventListener("click", event => event.preventDefault());
  jump.click();
  await later();
  expect("the same link works again", open(), "0011");
  expect("the line is on screen again", seen("deep"), true);
  location.hash = "by-name";
  const named = document.getElementById("jump-name");
  named.addEventListener("click", event => event.preventDefault());
  await later();
  document.querySelectorAll("#folds details").forEach(box => { box.open = false; });
  named.click();
  await later();
  expect("a target with only a name works too", open(), "0011");
  location.hash = "two";
  await later();
  expect("the link on a title opens its section", open(), "0111");
  box.open = false;
  location.hash = "inline";
  await later();
  expect("a link inside a sentence leaves the next box alone", box.open, false);
  location.hash = "older";
  await later();
  expect("a link target on its own line opens the box below it", document.getElementById("named").open, true);
  expect("and its line is on screen", seen("older"), true);

  // Going back: a new copy of the page, and the theme hands over the old position.
  history.replaceState({ x: 0, y: 700 }, "");
  folds.innerHTML = closed;
  document$.mount();
  await later();
  expect("a page looks the way its reader left it", open(), "0111");
  expect("and stays at the same line", Math.round(scrollY), 700);
  sessionStorage.setItem("before", open());
  location.reload();
})().catch(error => { document.title = "failed"; document.body.append(error.message); });
</script></html>"""


def test_links_buttons_and_the_way_back_open_the_right_sections(tmp_path):
    chrome = (shutil.which("google-chrome") or shutil.which("chromium")
              or shutil.which("chrome") or shutil.which("chromium-browser"))
    if not chrome and os.name == "nt":
        installed = Path(os.environ["ProgramFiles"]) / "Google/Chrome/Application/chrome.exe"
        if installed.is_file():
            chrome = str(installed)
    if not chrome:
        if os.environ.get("GITHUB_ACTIONS") == "true":
            pytest.fail("The docs gate needs Chrome or Chromium to check the sections")
        pytest.skip("Install Chrome or Chromium to run the section test")

    script = Path(__file__).resolve().parents[1] / "docs/javascripts/sections.js"
    shutil.copyfile(script, tmp_path / script.name)
    page = tmp_path / "sections.html"
    page.write_text(PAGE, encoding="utf8")
    result = subprocess.run(
        [chrome, "--headless", "--disable-background-networking", "--no-first-run",
         "--virtual-time-budget=5000", f"--user-data-dir={tmp_path / 'profile'}",
         "--dump-dom", page.as_uri()],
        capture_output=True, text=True, encoding="utf8", errors="replace", timeout=40,
    )
    assert result.returncode == 0, result.stderr
    assert "<title>passed</title>" in result.stdout, result.stdout[-600:] + result.stderr
