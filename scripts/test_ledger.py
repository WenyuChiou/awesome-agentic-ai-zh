"""Exercise the exact offline files linked from every edition of Track B."""
import csv
import importlib.util
from io import BytesIO, StringIO
from pathlib import Path
import re
from zipfile import ZipFile

import pytest

ROOT = Path(__file__).resolve().parents[1]
KIT = ROOT / "examples/ledger"
SPEC = importlib.util.spec_from_file_location("build_ledger", Path(__file__).with_name("build-ledger.py"))
build = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(build)
CHAPTERS = (
    "tracks/cli/A1-cli-intro", "tracks/cli/A2-cli-workflow",
    "stages/05-claude-code-ecosystem", "tracks/cli/code-and-test", "tracks/cli/A3-cli-production",
)


@pytest.mark.parametrize("locale,suffix", build.LOCALES.items())
def test_shipped_kit_matches_sources_and_the_five_chapters(locale, suffix):
    path = KIT / f"ledger{suffix}.zip"
    guide = (KIT / f"README{suffix}.md").read_text(encoding="utf-8")
    assert f"]({path.name})" in guide
    with ZipFile(path) as kit, ZipFile(BytesIO(build.bundle(locale))) as expected:
        assert len(kit.namelist()) == len(set(kit.namelist())) == 13
        assert set(kit.namelist()) == set(expected.namelist())
        for name in expected.namelist():
            assert name.startswith("ledger/") and ".." not in Path(name).parts
            assert kit.read(name) == expected.read(name), name
        assert kit.read("ledger/check-ledger/SKILL.md").startswith(b"---\nname: check-ledger\n")
        for i, chapter in enumerate((None,) + CHAPTERS):
            folder = f"B{i}" if i else "work"
            page = kit.read(f"ledger/{folder}/index.html").decode()
            assert f'<html lang="{locale}">' in page
            assert "default-src 'none'" in page
            assert not re.search(r'<(?:script|img|link)\b[^>]*(?:src|href)=', page)
            for step, control in enumerate(("claims", "category", "csv", "chart", "download"), 1):
                assert (f'id="{control}"' in page) == (step <= i)
            if not chapter:
                continue
            lesson = (ROOT / f"{chapter}{suffix}.md").read_text(encoding="utf-8")
            assert f'id="ledger-b{i}"' in lesson
            assert f"{chapter}{suffix}.md#ledger-b{i}" in guide
            assert f"examples/ledger/{path.name}" in lesson
            screen = KIT / "screens" / f"B{i}{suffix}.png"
            assert screen.read_bytes().startswith(b"\x89PNG") and f"screens/{screen.name}" in lesson


@pytest.mark.parametrize("locale", build.LOCALES)
def test_statement_identity_and_totals_survive_the_month_boundary(locale):
    _, entries = build.data(locale, 4)
    january = [r for r in entries if r["date"].startswith("2026-01")]
    assert [r["amount"] for r in january] == [80, 130, 150, 300, -100]
    assert sum(r["amount"] for r in january if r["claim"]) == 210
    assert sum(r["amount"] for r in january) == 560
    with ZipFile(BytesIO(build.bundle(locale))) as kit:
        def bill(name):
            content = kit.read(f"ledger/bills/{name}.csv").decode()
            row, = csv.DictReader(StringIO(content))
            return row

        first, second, another, missing = map(bill, ("A", "B", "another", "missing"))
        assert list(first) != list(second)
        assert first == dict(another, id=first["id"]) and first["id"] != another["id"]
        assert missing["date"] == ""
        expected = {r["id"]: (r["date"], r["name"], r["amount"]) for r in entries if r not in january}
        assert expected == {r["id"]: (r["date"], r["name"], int(r["amount"])) for r in (first, second)}
        assert sum(x[2] for x in expected.values()) == 180
        assert 180 + int(another["amount"]) == 240
