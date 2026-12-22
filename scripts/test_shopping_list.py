"""The B1 and B2 practice project must break, and be fixable, exactly as the lessons say."""
from pathlib import Path
import re
import subprocess
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
FOLDER = ROOT / "examples/shopping-list"
B1 = (ROOT / "tracks/cli/A1-cli-intro.md").read_text(encoding="utf-8")
B2 = (ROOT / "tracks/cli/code-and-test.md").read_text(encoding="utf-8")
BUG = '            have = fridge[food]["count"]\n'
FIX = '            if fridge[food]["expires"] >= today:\n                have = fridge[food]["count"]\n'


def unpack(tmp_path):
    with zipfile.ZipFile(FOLDER / "shopping-list.zip") as kit:
        kit.extractall(tmp_path)
    return tmp_path / "shopping-list"


def run(folder, *args):
    result = subprocess.run([sys.executable, "-B", *args], cwd=folder, capture_output=True, text=True, encoding="utf-8")
    return result.returncode, result.stdout + result.stderr


def test_download_matches_the_folder_in_the_repository(tmp_path):
    folder = unpack(tmp_path)
    names = sorted(path.name for path in folder.iterdir())
    assert names == sorted(path.name for path in (FOLDER / "zh-TW").iterdir() if path.name != "__pycache__")
    for name in names:
        assert (folder / name).read_bytes() == (FOLDER / "zh-TW" / name).read_bytes()


def test_b1_points_at_the_only_wrong_line(tmp_path):
    folder = unpack(tmp_path)
    lines = (folder / "README.txt").read_text(encoding="utf-8").splitlines()
    wrong = [number for number, line in enumerate(lines, 1)
             for name in re.findall(r"\w+\.py", line) if not (folder / name).is_file()]
    assert wrong == [4] and "**第 4 行**" in B1
    assert lines[3] == "python shoping.py" and "`python shopping.py`" in B1
    assert "](../../examples/shopping-list/shopping-list.zip)" in B1


def test_b2_starts_red_and_turns_green_after_the_described_fix(tmp_path):
    folder = unpack(tmp_path)
    assert run(folder, "shopping.py") == (0, "都夠了，不用買\n")
    code, output = run(folder, "-m", "unittest")
    assert code == 1
    shown = B2.split("畫面很長，先找這幾行。", 1)[1].split("```text\n", 1)[1].split("\n```", 1)[0]
    for line in shown.splitlines():
        assert line in output, line

    program = folder / "shopping.py"
    source = program.read_text(encoding="utf-8")
    assert source.count(BUG) == 1
    program.write_text(source.replace(BUG, FIX), encoding="utf-8")
    code, output = run(folder, "-m", "unittest")
    assert code == 0 and output.rstrip().endswith("OK")
    assert run(folder, "shopping.py")[1] == "要買：蛋 3 顆\n"

    program.write_text(program.read_text(encoding="utf-8").replace("2026-10-12", "2026-10-01"), encoding="utf-8")
    answer = B2.split("把番茄的到期日改成 `2026-10-01`", 1)[1].split("```text\n", 1)[1].split("```", 1)[0]
    assert run(folder, "shopping.py")[1] == answer
