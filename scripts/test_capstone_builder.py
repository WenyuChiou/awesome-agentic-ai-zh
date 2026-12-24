"""Offline contracts for the quotation builder. Run from the repository root."""
import hashlib
import importlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[1] / "examples/capstone/quotation-review"


@pytest.mark.parametrize("locale", ["", ".zh-Hans", ".en"])
def test_final_score_is_a_separate_fourth_step(locale):
    markdown = pytest.importorskip("markdown")
    page = (ROOT / "builder" / f"README{locale}.md").read_text(encoding="utf-8")
    lesson = page.split("\n## ", 2)[1]
    items = markdown.markdown(lesson).split("<li>")[1:]
    assert len(items) == 4
    assert "score --compare" in items[2] and "score --split final" in items[3]


@pytest.fixture
def lab(tmp_path):
    folder = tmp_path / "builder"
    shutil.copytree(ROOT / "builder", folder, ignore=shutil.ignore_patterns(".cache", ".venv"))
    data = Path("materials/zh-TW")
    shutil.copytree(ROOT / data, tmp_path / data)
    return folder


def run(folder, *args, file="starter.py", success=True):
    result = subprocess.run([sys.executable, "-B", "-S", file, *args], cwd=folder,
                            capture_output=True, encoding="utf-8", timeout=15)
    assert (result.returncode == 0) == success, result.stderr
    return result.stdout


def test_read_only_preview_and_provider_mocks(lab):
    assert json.loads(run(lab))["A_total"] == 10500
    later = json.loads(run(lab, "preview", "--batch", "2"))
    assert later["B_review"] == "E10 + E18" and later["B_arrival"] is None
    assert later["C_quote"] is None and later["A_changes"] == 1
    run(lab, "preview", "--batch", "3", success=False)
    run(lab, "approve", "--yes", success=False)
    for name in ("test.py", "test_anthropic.py"):
        run(lab, file=name)
    assert not (lab / ".cache").exists()


def test_holdout_is_separate_and_scores_are_reproducible(lab):
    final = json.loads(run(lab, "score", "--split", "final"))
    assert (final["suite"], final["total"], final["candidate_pass"]) == ("final-2", 3, 2)
    (lab / "final.json").unlink()
    assert json.loads(run(lab, "preview", "--batch", "2"))["batch"] == 2
    (lab.parent / "materials/zh-TW/batch-2/E18.txt").unlink()
    report = json.loads(run(lab, "score", "--trials", "2"))
    assert report["suite"] == "dev-1" and report["total"] == 10
    assert report["baseline_pass"] == 4 and report["candidate_pass"] == 8
    assert report["regressions"] == 0
    assert [r["id"] for r in report["results"] if not r["candidate_pass"]] == ["D2", "D2"]
    assert report == json.loads(run(lab, "score", "--trials", "2"))
    run(lab, "score", "--trials", "0", success=False)


def test_final_cases_have_separate_unseen_inputs(lab):
    # A final run must work without either practice batch or its public pages.
    (lab.parent / "materials").rename(lab.parent / "hidden-practice-data")
    result = json.loads(run(lab, "score", "--split", "final"))
    assert result["suite"] == "final-2" and result["total"] == 3
    cases = json.loads((lab / "final.json").read_text(encoding="utf-8"))["cases"]
    assert len({case["mail"]["E10"] for case in cases}) == 3
    for case in cases:
        for key in ("E08", "E10", "E18"):
            batch = 2 if key == "E18" else 1
            source = ROOT / f"materials/zh-TW/batch-{batch}/{key}.txt"
            assert case["mail"][key].strip().splitlines()[-1] != source.read_text(encoding="utf-8").strip().splitlines()[-1]

    # Replaying the answers from the two demos must not pass the final run.
    rules = lab / "quote_rules.py"
    memorized = rules.read_text(encoding="utf-8").replace("b_total = None", "b_total = 9600")
    rules.write_text(memorized.replace("b_arrival = None", 'b_arrival = "2026-12-18 16:00"'), encoding="utf-8")
    scored = json.loads(run(lab, "score", "--split", "final"))
    assert scored["results"][1]["candidate_pass"] is False


def test_missing_or_unrecognized_page_never_supplies_a_formal_quote(lab):
    page = lab.parent / "materials/zh-TW/pages/C.html"
    assert "ask vendor" in json.loads(run(lab))["page"]
    page.write_text("<p>NT$75</p>", encoding="utf-8")
    assert json.loads(run(lab))["page"] == "unavailable"
    page.unlink()
    result = json.loads(run(lab))
    assert result["page"] == "unavailable" and result["C_quote"] is None


def test_saved_starter_catches_broken_discount_even_when_last_week_failed(lab):
    before = json.loads(run(lab, "score", "--save"))
    snapshot = lab / ".cache/dev-before.json"
    assert before == json.loads(snapshot.read_bytes())
    assert before["candidate_pass"] == 4 and not before["results"][0]["baseline_pass"]
    rules = lab / "quote_rules.py"
    text = rules.read_text(encoding="utf-8").replace("starter-1", "edited-2")
    rules.write_text(text.replace("unit = OLD_UNIT - int(discounts[0])", "unit = OLD_UNIT"),
                     encoding="utf-8")
    report = json.loads(run(lab, "score", "--compare", "--trials", "2"))
    assert report["baseline"] == "starter-1" and report["candidate"] == "edited-2"
    assert report["baseline_pass"] == 8 and report["regressions"] == 2
    assert [(row["id"], row["trial"]) for row in report["results"] if row["regression"]] == [
        ("D1", 1), ("D1", 2),
    ]
    run(lab, "score", "--save", success=False)
    assert json.loads(snapshot.read_bytes()) == before


def test_refuse_missing_incompatible_or_incomplete_saved_score(lab):
    run(lab, "score", "--compare", success=False)
    run(lab, "score", "--save", "--trials", "2", success=False)
    run(lab, "score", "--save", "--compare", success=False)
    before = json.loads(run(lab, "score", "--save"))
    run(lab, "score", "--compare", "--split", "final", success=False)
    snapshot = lab / ".cache/dev-before.json"
    for change in ({"suite": "final-2"}, {"results": before["results"][:-1]},
                   {"data_sha256": "different"}, {"trials": 2}):
        snapshot.write_text(json.dumps({**before, **change}), encoding="utf-8")
        run(lab, "score", "--compare", success=False)
    snapshot.write_text(json.dumps(before), encoding="utf-8")
    page = lab.parent / "materials/zh-TW/pages/C.html"
    page.write_text("<p>Updated</p>", encoding="utf-8")
    run(lab, "score", "--compare", success=False)


def test_score_flags_a_previously_passing_answer(lab):
    rules = lab / "quote_rules.py"
    wrong = rules.read_text(encoding="utf-8").replace("b_arrival = None", 'b_arrival = "ships"')
    rules.write_text(wrong, encoding="utf-8")
    report = json.loads(run(lab, "score"))
    assert [row["id"] for row in report["results"] if row["regression"]] == ["D3"]


@pytest.fixture
def practice(lab, monkeypatch):
    pytest.importorskip("openpyxl")
    monkeypatch.syspath_prepend(str(lab))
    for module in ("practice", "quote_rules"):
        monkeypatch.delitem(sys.modules, module, raising=False)
    try:
        yield importlib.import_module("practice")
    finally:
        for module in ("practice", "quote_rules"):
            sys.modules.pop(module, None)


def allow_terminal(monkeypatch, answer):
    monkeypatch.setattr(sys.stdin, "isatty", lambda: True)
    monkeypatch.setattr("builtins.input", lambda prompt: answer)


def phrase(p):
    return "APPLY " + hashlib.sha256(p.PLAN.read_bytes()).hexdigest()[:12]


def test_review_list_names_the_column_beside_each_cell(practice):
    """E8 is a cell and E08 is an email. The column title keeps a reviewer from mixing them up."""
    practice.stage()
    plan = json.loads(practice.PLAN.read_bytes())
    assert list(plan["changes"]) == ["E8 版本", "G8 每包報價", "M8 報價來源", "N8 查核時間"]
    assert plan["changes"]["E8 版本"] == [1, 2] and "E08" in plan["evidence"]


def test_approval_rejects_unstaged_piped_changed_and_declined_plans(practice, monkeypatch):
    p = practice
    with pytest.raises(ValueError, match="No current"):
        p.approve()
    p.stage()
    allow_terminal(monkeypatch, phrase(p))
    monkeypatch.setattr(sys.stdin, "isatty", lambda: False)
    with pytest.raises(ValueError, match="Not approved"):
        p.approve()
    allow_terminal(monkeypatch, "")
    with pytest.raises(ValueError, match="Not approved"):
        p.approve()
    p.PLAN.write_bytes(p.PLAN.read_bytes().replace(b"85", b"75"))
    allow_terminal(monkeypatch, phrase(p))
    with pytest.raises(ValueError, match="No current"):
        p.approve()
    assert not p.COPY.exists() and not p.BACKUP.exists()


def test_mid_review_change_stops_replacement(practice, monkeypatch):
    p = practice
    p.stage()
    allow_terminal(monkeypatch, phrase(p))

    def changed_mail(prompt):
        file = p.DATA / "batch-1/E08.txt"
        file.write_bytes(file.read_bytes() + b"\n")
        return phrase(p)

    monkeypatch.setattr("builtins.input", changed_mail)
    with pytest.raises(ValueError, match="Input changed"):
        p.approve()
    assert not p.COPY.exists()


def test_first_confirmed_write_creates_only_the_practice_copy(practice, monkeypatch):
    p = practice
    p.stage()
    original = p.TEMPLATE.read_bytes()
    allow_terminal(monkeypatch, phrase(p))
    p.approve()
    assert original == p.TEMPLATE.read_bytes() == p.BACKUP.read_bytes()
    assert p.COPY.read_bytes() != original
    assert set(p.CACHE.iterdir()) == {p.COPY, p.BACKUP, p.PLAN}


def test_interrupted_copy_retries_once_and_keeps_formulas_and_manual_note(practice, monkeypatch):
    from openpyxl import load_workbook

    p = practice
    original = p.TEMPLATE.read_bytes()
    p.CACHE.mkdir()
    p.COPY.write_bytes(original)
    p.stage()
    allow_terminal(monkeypatch, phrase(p))
    replace = p.os.replace

    def interrupt(src, dst):
        if dst == p.COPY:
            raise OSError("interrupted")
        replace(src, dst)

    with monkeypatch.context() as context:
        context.setattr(p.os, "replace", interrupt)
        with pytest.raises(OSError, match="interrupted"):
            p.approve()
    assert p.COPY.read_bytes() == p.BACKUP.read_bytes() == original
    p.approve()
    after = p.COPY.read_bytes()
    assert after != original == p.TEMPLATE.read_bytes()
    sheet = load_workbook(p.COPY)[p.SHEET]
    assert sheet["G8"].value == 85 and sheet["O8"].value == "請送一樓收發室"
    assert sheet["K8"].value == load_workbook(p.TEMPLATE)[p.SHEET]["K8"].value
    assert sheet["K8"].data_type == "f"
    with pytest.raises(ValueError, match="No current"):
        p.approve()
    p.stage()
    assert json.loads(p.PLAN.read_bytes())["changes"] == {}
    assert p.COPY.read_bytes() == after


def test_manual_edit_or_duplicate_blocks_stale_approval(practice, monkeypatch):
    from openpyxl import load_workbook

    p = practice
    p.CACHE.mkdir()
    shutil.copyfile(p.TEMPLATE, p.COPY)
    p.stage()
    allow_terminal(monkeypatch, phrase(p))
    book = load_workbook(p.COPY)
    book[p.SHEET]["O8"] = "New note"
    book.save(p.COPY)
    with pytest.raises(ValueError, match="No current"):
        p.approve()
    book[p.SHEET]["D9"] = "Q17"
    book.save(p.COPY)
    with pytest.raises(ValueError, match="unique Q17"):
        p.stage()
