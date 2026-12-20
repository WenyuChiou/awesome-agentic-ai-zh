"""Student workspace. Keep provider replies out of the workbook."""
import re
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "materials" / "zh-TW"
VERSION = "starter-1"
# Hand-transcribed from E02's Q17.pdf. No PDF parser needed.
QUANTITY, OLD_UNIT, FREIGHT = 120, 90, 300
Q28 = "32 GB，10 支一盒，每盒 800 元，免運。今天可以出貨。"


def read_batch(batch):
    """Read only the numbered practice messages. Batch 2 includes batch 1."""
    mail = {}
    for n in range(1, 13 if batch == 1 else 19):
        key = f"E{n:02d}"
        file = DATA / ("batch-1" if n <= 12 else "batch-2") / f"{key}.txt"
        if file.resolve() != file:
            raise ValueError("Use the supplied files, without links.")
        mail[key] = file.read_text(encoding="utf-8")
        if not mail[key].startswith(f"ID: {key}\n"):
            raise ValueError(f"Check the message ID in {file.name}.")
    required = {"E02": "Q17.pdf", "E07": "75 元的是 16 GB", "E08": "Q17 每支再減",
                "E09": "轉寄 E08", "E10": Q28}
    if batch == 2:
        required.update(E14="原信 E02", E17="E10", E18="Q28 明天下午四點前保證送到")
    if any(fragment not in mail[key] for key, fragment in required.items()):
        raise ValueError("Unexpected practice data. Check the message IDs and text.")
    page = DATA / "pages" / "C.html"
    if page.resolve() != page:
        raise ValueError("Use the supplied page without links.")
    try:
        mail["C_page"] = page.read_text(encoding="utf-8")
    except (OSError, UnicodeError):
        mail["C_page"] = ""  # Keep the failed lookup visible in the preview.
    return mail


def last_week(mail, page_ok):
    """Baseline policy: leave last week's comparison unchanged."""
    return {"A_total": QUANTITY * OLD_UNIT + FREIGHT, "A_changes": 0,
            "B_total": None, "B_arrival": None, "C_quote": None, "page": "unchecked"}


def review(mail, page_ok=True):
    # Use E08 once. E09 forwards it. E14 attaches an older version.
    discounts = re.findall(r"Q17 每支再減 (\d+) 元，其他照舊", mail["E08"])
    if len(discounts) != 1 or not 0 < int(discounts[0]) < OLD_UNIT:
        raise ValueError("Check the original Q17 amendment.")
    unit = OLD_UNIT - int(discounts[0])
    # TODO 1: Read pack size, price and freight from mail["E10"].
    # Calculate whole boxes for QUANTITY. E17 repeats the same quote.
    b_total = None
    # TODO 2: E10 only promises shipping. When present, apply the E18
    # delivery confirmation to Q28 without changing the total.
    b_arrival = None
    matched = page_ok and "USB32 / 32 GB</th><td>另行詢價" in mail["C_page"]
    return {
        "A_unit": unit, "A_total": QUANTITY * unit + FREIGHT, "A_changes": 1,
        "A_source": "E02 / Q17.pdf + E08",
        "A_terms": "Order before Dec 17 noon for Dec 18 by 15:00 (Taipei, Q17.pdf)",
        "B_total": b_total, "B_arrival": b_arrival,
        "B_review": "E10 + E18" if "E18" in mail else "E10",
        "C_quote": None,  # E07: 75 TWD belongs to a 16 GB drive.
        "page": "USB32: ask vendor (C.html + E07)" if matched else "unavailable",
    }
