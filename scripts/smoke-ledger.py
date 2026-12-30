"""Exercise the shipped Track B ZIPs in Chromium. Python Playwright is only needed here."""
import argparse
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from playwright.sync_api import sync_playwright

KIT = Path(__file__).resolve().parents[1] / "examples/ledger"


def exercise(page, folder, step, width, capture, suffix):
    page.set_viewport_size({"width": width, "height": 850})
    get = page.locator
    name = f"B{step}" if step else "work"
    page.goto((folder / name / "index.html").as_uri())
    page.set_default_timeout(3200)
    assert get("#total").inner_text() == ("360" if step < 2 else "560" if step < 4 else "740")
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), (step, width)
    if step:
        assert get("#claims").inner_text() == "210"
    if step == 3:
        def upload(file):
            get("#csv").set_input_files(folder / "bills" / file)
            get("#preview:not(:empty)").wait_for()
        upload("A.csv")
        assert get("#total").inner_text() == "560"
        get("#import").click()
        upload("B.csv")
        assert get("#total").inner_text() == "620"
    if step >= 4:
        assert get("#monthlyClaim").inner_text() == "0"
        assert get("#claimLines li").count() == 0 and get("#saveClaim").is_disabled()
        get("#months").select_option("2026-01")
        assert get("#monthlyClaim").inner_text() == "210"
        assert get("#claimLines li").count() == 2
        assert get("#claims").inner_text() == "210"
    if step and capture and width == 850:
        # Each figure shows the part of the working page relevant to this chapter.
        feature = [None, "#claims", "#entry", "#csv", "#chart", "#download"][step]
        panel = get(f"section:has({feature})")
        assert panel.count() == 1
        panel.screenshot(path=capture / f"B{step}{suffix}.png")

    if step == 3:
        get("#import").click()
        assert get("#pending").inner_text() == "1"
        upload("A.csv")
        assert get("#import").is_hidden() and get("#total").inner_text() == "740"
        upload("missing.csv")
        assert get("#import").is_hidden() and "(2)" in get("#preview").inner_text()
        upload("another.csv")
        get("#import").click()
        assert get("#total").inner_text() == "800"
    if step >= 4:
        get("#months").select_option("2026-02")
        assert all(n in get("#comparison").inner_text() for n in ("180", "380"))
        assert "120" in get("#review").inner_text()
        get("#months").select_option("2026-01")
        assert "560" in get("#comparison").inner_text()
        with page.expect_download() as txt:
            get("#saveClaim").click()
        assert txt.value.suggested_filename == "claims-2026-01.txt"
        output = txt.value.path().read_text(encoding="utf-8")
        assert all(x in output for x in ("2026-01-08", "80", "130", "210"))
        assert all(x not in output for x in ("2026-02", "150", "300", "120"))
        # Editing a January line keeps January in view.
        def toggle(index):
            get(".row").nth(index).get_by_role("button").first.click()
            get("#claim").click()
            get("#save").click()

        toggle(1)
        assert get("#monthlyClaim").inner_text() == "80"
        assert get("#months").input_value() == "2026-01"
        toggle(1)
        get("#months").select_option("2026-02")
        toggle(5)
        assert get("#monthlyClaim").inner_text() == "60"
        assert get("#claimLines li").count() == 1
        assert get("#claims").inner_text() == "270" and "180" in get("#comparison").inner_text()
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        toggle(5)
        assert get("#monthlyClaim").inner_text() == "0" and get("#saveClaim").is_disabled()
    if step == 5:
        get("#csv").set_input_files(folder / "bills/another.csv")
        get("#import").click()
        assert "240" in get("#comparison").inner_text()
        with page.expect_download() as download:
            get("#download").click()
        dest = folder / "ledger.json"
        download.value.save_as(dest)
        page.reload()
        assert get("#total").inner_text() == "740"
        dialogs = []
        def decline(dialog):
            dialogs.append(dialog.type)
            dialog.dismiss()

        page.on("dialog", decline)
        with page.expect_event("dialog"):
            get("#json").set_input_files(folder / "bills/A.csv")
        with page.expect_event("dialog"):
            get("#json").set_input_files(dest)
        assert dialogs == ["alert", "confirm"]
        assert get("#total").inner_text() == "740"
        page.remove_listener("dialog", decline)
        page.once("dialog", lambda dialog: dialog.accept())
        get("#json").set_input_files(dest)
        page.wait_for_function("document.querySelector('#total').textContent === '800'")
        assert "240" in get("#comparison").inner_text()
        # The review Skill may start on a restored page where F03 is already present.
        for bill in ("A.csv", "B.csv", "A.csv", "another.csv", "missing.csv"):
            get("#csv").set_input_files(folder / "bills" / bill)
            get("#preview:not(:empty)").wait_for()
            assert get("#import").is_hidden()
            assert get("#total").inner_text() == "800"
            assert "240" in get("#comparison").inner_text()

    total = int(get("#total").inner_text())
    get("#name").fill("Tea")
    get("#amount").fill("35")
    get("#save").click()
    assert get("#total").inner_text() == str(total + 35)
    row = get(".row").last
    row.get_by_role("button").first.click()
    get("#amount").fill("20")
    get("#save").click()
    assert get("#total").inner_text() == str(total + 20)
    page.once("dialog", lambda dialog: dialog.accept())
    row.get_by_role("button").last.click()
    assert get("#total").inner_text() == str(total)


def main(capture):
    errors = []
    with sync_playwright() as pw, pw.chromium.launch() as browser, TemporaryDirectory() as tmp:
        for suffix in ("", ".zh-Hans", ".en"):
            root = Path(tmp) / ("bundle" + suffix)
            with ZipFile(KIT / f"ledger{suffix}.zip") as z:
                z.extractall(root)
            page = browser.new_page(device_scale_factor=1.5, offline=True,
                                    locale={"": "zh-TW", ".en": "en-US", ".zh-Hans": "zh-CN"}[suffix])
            page.on("pageerror", lambda error: errors.append(str(error)))
            # The optional lab has a deliberately wrong filter and no working export.
            page.goto((root / "ledger/lab/index.html").as_uri())
            assert page.locator("#months").input_value() == "2026-02"
            assert page.locator("#monthlyClaim").inner_text() == "210"
            assert page.locator("#saveClaim").is_hidden()
            for width in (320, 375, 768, 850, 1440):
                for step in range(6):
                    exercise(page, root / "ledger", step, width, capture, suffix)
                print(suffix or ".zh-TW", width, "work + B1-B5 passed", flush=True)
            page.close()
    assert not errors, errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--capture", type=Path, help="Existing directory for chapter screenshots")
    main(parser.parse_args().capture)
