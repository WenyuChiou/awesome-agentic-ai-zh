"""Exercise the shipped table script in a browser, including instant navigation."""

import os
from pathlib import Path
import shutil
import subprocess

import pytest


def test_reading_table_dom(tmp_path):
    chrome = (shutil.which("google-chrome") or shutil.which("chromium")
              or shutil.which("chrome") or shutil.which("chromium-browser"))
    if not chrome and os.name == "nt":
        installed = Path(os.environ["ProgramFiles"]) / "Google/Chrome/Application/chrome.exe"
        if installed.is_file():
            chrome = str(installed)
    if not chrome:
        if os.environ.get("GITHUB_ACTIONS") == "true":
            pytest.fail("The docs gate needs Chrome or Chromium to check reading tables")
        pytest.skip("Install Chrome or Chromium to run the table DOM test")

    script = Path(__file__).resolve().parents[1] / "docs/javascripts/reading-tables.js"
    shutil.copyfile(script, tmp_path / script.name)
    shutil.copyfile(script.parents[1] / "stylesheets/extra.css", tmp_path / "extra.css")
    page = tmp_path / "tables.html"
    page.write_text("""<!doctype html><meta charset="utf-8">
<link rel="stylesheet" href="extra.css">
<style>
html { overflow-anchor: none; }
#later:not([data-reading-table]) { height: 480px; }
</style>
<article class="md-typeset">
<table id="plain"><thead><tr><th></th><th>用途</th><th>限制</th></tr></thead>
<tbody><tr><td>A</td><td><a href="#example">Read</a></td><td>Ask</td></tr></tbody></table>
<table id="group"><thead><tr><th>Group</th><th>Tool</th><th>Use</th></tr></thead>
<tbody><tr><th rowspan="2" scope="rowgroup">CLI</th><td>A</td><td>X</td></tr>
<tr><td>B</td><td>Y</td></tr></tbody></table>
<table id="pair"><thead><tr><th>A</th><th>B</th></tr></thead>
<tbody><tr><td>1</td><td>2</td></tr></tbody></table>
<details class="model-family" open><summary>Models</summary>
<table id="models" data-model-family="Example"><thead><tr><th>Field</th><th>Value</th></tr></thead>
<tbody><tr><th scope="rowgroup" rowspan="2">Models</th><td>First</td></tr><tr><td>Second</td></tr></tbody>
</table></details>
<table id="rated"><thead><tr><th>Group</th><th>Project</th><th>Fit</th><th>Use</th><th>Limit</th></tr></thead>
<tbody><tr><th scope="rowgroup">Tools</th><td><a href="#example">Tool</a></td><td>⭐⭐⭐⭐</td>
<td>Compare</td><td>Check cost</td></tr></tbody></table>
<table id="complex"><thead><tr><th>A</th><th>B</th><th>C</th></tr></thead>
<tbody><tr><td colspan="2">AB</td><td>C</td></tr></tbody></table>
<h2 id="track-b-project">Build your own</h2>
<div style="height: 200vh"></div>
</article>
<script>const document$ = {subscribe(fn) { this.onPage = fn; }};</script>
<script src="reading-tables.js"></script>
<script>
const get = id => document.getElementById(id);
const labels = node => Array.from(node.querySelectorAll('[data-reading-label]'), e => e.textContent).join(',');
const complex = get('complex').outerHTML;
const next = get('group').cloneNode(true);
document$.onPage();
const first = get('plain').outerHTML;
next.id = 'later';
get('pair').after(next);
// Instant navigation scrolls to the fragment before narrow tables change height.
const destination = get('track-b-project');
location.hash = destination.id;
destination.scrollIntoView();
window.scrollBy(0, -64);
const before = destination.getBoundingClientRect().top;
document$.onPage();
const after = destination.getBoundingClientRect().top;
if (Math.abs(before - 64) > 1 || Math.abs(after - before) > 1) {
    throw new Error("Fragment moved from " + before + " to " + after);
}
if (get('plain').outerHTML === first && labels(get('plain')) === '用途,限制' &&
    get('plain').querySelector('a').textContent === 'Read' &&
    labels(get('group')) === 'Tool,Use,Tool,Use' &&
    labels(get('later').tBodies[0].rows[1]) === 'Tool,Use' &&
    get('pair').dataset.readingTable === '2' && labels(get('pair')) === '' &&
    get('models').getAttribute('role') === 'table' && labels(get('models')) === '' &&
    get('models').querySelector('tbody th').getAttribute('role') === 'rowheader' &&
    get('models').querySelector('td').getBoundingClientRect().top >=
        get('models').querySelector('tbody th').getBoundingClientRect().bottom &&
    get('rated').querySelector('td a').textContent === 'Tool' &&
    getComputedStyle(get('rated').querySelector('td [data-reading-label]')).display === 'none' &&
    getComputedStyle(get('rated').querySelector('td:last-child [data-reading-label]')).display !== 'none' &&
    get('complex').outerHTML === complex) document.title = 'passed';
</script>""", encoding="utf8")
    result = subprocess.run(
        [chrome, "--headless", "--window-size=375,812", "--disable-background-networking", "--no-first-run",
         f"--user-data-dir={tmp_path / 'profile'}", "--dump-dom", page.as_uri()],
        capture_output=True, text=True, encoding="utf8", errors="replace", timeout=40,
    )
    assert result.returncode == 0, result.stderr
    assert "<title>passed</title>" in result.stdout, result.stdout + result.stderr
