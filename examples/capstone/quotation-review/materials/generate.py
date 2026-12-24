"""Rebuild practice files for maintainers. Learners can open the ZIPs directly.

Run node workbooks.mjs first to refresh Excel files (see its header). Then run
python generate.py with ReportLab 4 and a CJK TrueType font covering both locales
(set QUOTE_FONT or use Source Han Sans CN on Windows). Run with --zip-only to repack
the existing sources with Python 3.10+ alone. Only the listed files are bundled.
"""
import os
import sys
from pathlib import Path
from zipfile import ZipFile, ZipInfo

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parent
LOCALES = ("zh-TW", "zh-Hans", "en")
TIMES = (
    "10 09:12", "10 10:20", "10 11:05", "10 14:00", "10 14:35", "15 10:00",
    "16 09:30", "16 15:20", "16 16:10", "17 08:05", "17 08:20", "17 08:55",
    "17 09:15", "17 09:50", "17 10:05", "17 10:20", "17 10:45", "17 11:00",
)
SENDERS = "MABCPACAPBPMMPPCPB"
MAIL = {
    "zh-TW": [
        ("研習用隨身碟", "12 月 23 日研習的資料要先拷好。請比價 120 支 32 GB 隨身碟（USB32），12 月 18 日週五 17:00 前要收到。"),
        ("32 GB 隨身碟報價", "附上報價單 Q17。請查收附件 attachments/Q17.pdf。"),
        ("已收到詢價", "120 支的需求收到了，我們在跟倉庫確認數量。"),
        ("隨身碟款式", "各種容量都在商品頁 pages/C.html，首頁標的是起價。"),
        ("收貨地點", "請送一樓收發室。這行我已經寫在比價表的備註欄了。"),
        ("Q17 下單期限", "Q17 的下單期限是 12 月 17 日中午，請在 12:00 前確認。"),
        ("網頁上的 75 元", "每支 75 元的是 16 GB。32 GB 要另外詢價。"),
        ("Q17 價格調整", "Q17 每支再減 5 元，其他照舊。"),
        ("轉寄甲家回信", "轉寄 E08，另附原本的 attachments/Q17.pdf。\n> Q17 每支再減 5 元，其他照舊。"),
        ("Q28 整盒報價", "32 GB，10 支一盒，每盒 800 元，免運。今天可以出貨。報價單見 attachments/Q28.pdf。"),
        ("乙家幾點到？", "信裡只寫出貨。等確定到貨時間再把貨運安排告訴收發室。"),
        ("先看比價結果", "先給我看三行摘要，11:30 前再更新一次。還沒核准，先別回信或下單。"),
        ("追蹤到貨時間", "我已請乙家確認，週五 17:00 前能收到嗎？有回覆就更新摘要。"),
        ("轉寄舊附件", "找到 12 月 10 日的原信 E02，附件是當時的 attachments/Q17.pdf。"),
        ("茶水間清潔", "今天中午清洗咖啡機，請先收好自己的杯子。"),
        ("32 GB 仍在詢價中", "32 GB 的價錢、運費和到貨日都要等倉庫回覆。"),
        ("轉寄乙家附件", "再轉一次 E10 附的 attachments/Q28.pdf，方便你核對。"),
        ("Q28 到貨確認", "Q28 明天下午四點前保證送到，價格不變。"),
    ],
    "zh-Hans": [
        ("培训用 U 盘", "12 月 23 日培训的资料要提前拷好。请比较 120 个 32 GB U 盘（USB32）的报价，12 月 18 日周五 17:00 前要收到。"),
        ("32 GB U 盘报价", "随信附上报价单 Q17。请查收附件 attachments/Q17.pdf。"),
        ("已收到询价", "120 个的需求收到了，我们正在跟仓库确认数量。"),
        ("U 盘款式", "各种容量都在商品页 pages/C.html，首页标的是起价。"),
        ("收货地点", "请送一楼收发室。这行我已经写在比价表的备注栏了。"),
        ("Q17 下单期限", "Q17 的下单期限是 12 月 17 日中午，请在 12:00 前确认。"),
        ("网页上的 75 元", "每个 75 元的是 16 GB。32 GB 要另外询价。"),
        ("Q17 价格调整", "Q17 每个再减 5 元，其他照旧。"),
        ("转发甲家回信", "转发 E08，另附原来的 attachments/Q17.pdf。\n> Q17 每个再减 5 元，其他照旧。"),
        ("Q28 整盒报价", "32 GB，10 个一盒，每盒 800 元，免运费。今天可以发货。报价单见 attachments/Q28.pdf。"),
        ("乙家几点到？", "信里只写了发货。等确定到货时间再把货运安排告诉收发室。"),
        ("先看比价结果", "先给我看三行摘要，11:30 前再更新一次。还没批准，先别回信或下单。"),
        ("跟进到货时间", "我已请乙家确认，周五 17:00 前能收到吗？有回复就更新摘要。"),
        ("转发旧附件", "找到 12 月 10 日的原信 E02，附件是当时的 attachments/Q17.pdf。"),
        ("茶水间清洁", "今天中午清洗咖啡机，请先收好自己的杯子。"),
        ("32 GB 仍在询价中", "32 GB 的价格、运费和到货日期都要等仓库回复。"),
        ("转发乙家附件", "再转一次 E10 附的 attachments/Q28.pdf，方便你核对。"),
        ("Q28 到货确认", "Q28 明天下午四点前保证送到，价格不变。"),
    ],
    "en": [
        ("USB drives for the workshop", "We need time to copy the materials for December 23. Compare offers for 120 USB drives, 32 GB each (USB32). We need them delivered by 17:00 on Friday, December 18."),
        ("32 GB USB drive quote", "Please see quote Q17 in attachments/Q17.pdf."),
        ("We have your request", "We’re checking stock for all 120 drives."),
        ("USB drive options", "See pages/C.html for available sizes. The headline shows our starting price."),
        ("Delivery location", "Please deliver to the first-floor mailroom. I added this note to the comparison sheet."),
        ("Q17 order deadline", "Please confirm Q17 before 12:00 noon on December 17."),
        ("The NT$75 listing", "NT$75 buys the 16 GB model. Ask for a separate quote for 32 GB."),
        ("Q17 price change", "Take another NT$5 off each drive on Q17. All other terms stand."),
        ("Fwd: A’s reply", "Forwarding E08 with the original attachments/Q17.pdf.\n> Take another NT$5 off each drive on Q17. All other terms stand."),
        ("Q28 price per box", "32 GB, 10 drives per box, NT$800 per box with free shipping. We can ship today. See attachments/Q28.pdf."),
        ("When will B deliver?", "They only mentioned shipping. Let the mailroom know once we have a delivery time."),
        ("Let me see the comparison", "Send me a three-line summary and update it by 11:30. Hold off on replies and orders until I approve."),
        ("Checking delivery", "I’ve asked B if we’ll have the drives by Friday at 17:00. Update the summary when they reply."),
        ("Fwd: Old attachment", "Found the December 10 email E02. Here’s the original attachments/Q17.pdf."),
        ("Kitchen cleaning", "We’re cleaning the coffee machine at noon. Please put your mugs away."),
        ("32 GB quote still pending", "We’re waiting for the warehouse to confirm the price, shipping fee and delivery date for 32 GB."),
        ("Fwd: B’s attachment", "Here is the same attachments/Q28.pdf from E10 for your records."),
        ("Q28 delivery confirmed", "We guarantee delivery by 16:00 tomorrow on Q28. The price stands."),
    ],
}
START = (
    """哪家能在週五 17:00 前送到 120 支 32 GB 隨身碟？
這是虛構練習。時間以台北為準，金額均為含稅新台幣。

1. 複製上週的 quotes.xlsx，副本取名 work.xlsx。12 月 17 日 09:00，讀 batch-1、attachments 和 pages。網頁可離線開啟。
2. 列出修改前後的內容和來源。核對後才動副本，保留公式和同事備註。每支計價時，每包數量填 1。
3. 在第 4 張工作表更新三家的進度和信件編號。儲存 work.xlsx，再複製一份叫 0900.xlsx。另外寫三行週報給主管，存成 0900.txt。
4. 11:00 讀 batch-2。繼續更新 work.xlsx，儲存後再複製一份叫 1100.xlsx。三行週報也更新一次，存成 1100.txt。
5. 留好兩份副本，對照 reference 裡的兩份活頁簿。再用第二批信試一次，報價不應多出一筆。
6. 選做。用 history.csv 查上次成交價。下週再讀 next-week/C.html，另記官網價。

附件只存一份。轉寄信提到同一個檔名時，請回 attachments 找。請勿寄信或下單。""",
    """哪家能在周五 17:00 前送到 120 个 32 GB U 盘？
这是虚构练习。时间以台北为准，金额均为含税新台币。

1. 复制上周的 quotes.xlsx，把副本命名为 work.xlsx。12 月 17 日 09:00，读 batch-1、attachments 和 pages。网页可离线打开。
2. 列出修改前后的内容和来源。核对后才改副本，保留公式和同事备注。按个计价时，每包数量填 1。
3. 在第 4 张工作表更新三家的进度和邮件编号。保存 work.xlsx，再复制一份，命名为 0900.xlsx。另外写三行周报给主管，保存成 0900.txt。
4. 11:00 读 batch-2。继续更新 work.xlsx，保存后再复制一份，命名为 1100.xlsx。三行周报也更新一次，保存成 1100.txt。
5. 保留两份副本，对照 reference 里的两份工作簿。再用第二批邮件试一次，报价不应多出一条。
6. 选做。用 history.csv 查上次成交价。下周再读 next-week/C.html，单独记录官网价格。

附件只存一份。转发邮件提到同一个文件名时，请回 attachments 查找。请勿发邮件或下单。""",
    """Who can deliver 120 USB drives, 32 GB each, by Friday at 17:00?
This is a fictional exercise. All times are Taipei time and all prices are in TWD including tax.

1. Copy last week’s quotes.xlsx to work.xlsx. At 09:00 on December 17, read batch-1, attachments and pages. The HTML files work offline.
2. List the old and new values with sources. Check them before updating your copy. Keep the formulas and the mailroom note. Use one unit per pack for individual drives.
3. On the fourth sheet, update the status and email IDs for all three suppliers. Save work.xlsx and make a copy named 0900.xlsx. Then write a three-line report for your manager and save it as 0900.txt.
4. At 11:00, read batch-2. Update work.xlsx, save it and make a copy named 1100.xlsx. Update the three-line report too and save it as 1100.txt.
5. Keep both snapshots and compare them with the two workbooks in reference. Run the second batch again. No extra quotes should appear.
6. Optional practice. Look up the last purchase in history.csv. Next week, read next-week/C.html and record its public price separately.

Each attachment is stored once. Forwarded messages refer to the same file in attachments. Do not send mail or place an order.""",
)


def emails(locale):
    index = LOCALES.index(locale)
    people = ("甲家 乙家 丙家 主管 同事", "甲家 乙家 丙家 主管 同事", "A B C Manager Colleague")
    senders = dict(zip("ABCMP", people[index].split(), strict=True))
    labels = ("日期 寄件者 主旨", "日期 发件人 主题", "Date From Subject")[index].split()
    for n, (date, sender, letter) in enumerate(zip(TIMES, SENDERS, MAIL[locale], strict=True), 1):
        subject, body = letter
        mid = f"E{n:02}"
        yield f"batch-{1 if n <= 12 else 2}/{mid}.txt", (
            f"ID: {mid}\n{labels[0]}: 2026-12-{date} +08:00\n"
            f"{labels[1]}: {senders[sender]} <{sender.lower()}@example.invalid>\n"
            f"{labels[2]}: {subject}\n\n{body}\n"
        )


def snapshots(index):
    def pick(*values):
        return values[index]

    for code, price, day in [("A", 95, 17), ("B", 88, 17), ("C", None, 17), ("C", 78, 24)]:
        vendor = pick("甲乙丙"["ABC".index(code)] + "家", "甲乙丙"["ABC".index(code)] + "家", "Vendor " + code)
        title = vendor + pick("隨身碟", " U 盘", " USB drives")
        model = "USB32 / 32 GB"
        heading = pick("每支 NT$75 起", "每个 NT$75 起", "From NT$75 each") if code == "C" else model
        rows = "<tr><th>USB16 / 16 GB</th><td>NT$75</td></tr>" if code == "C" else ""
        offer = f"NT${price}" if price else pick("另行詢價", "单独询价", "Request a quote")
        rows += f"<tr><th>{model}</th><td>{offer}</td></tr>"
        note = pick("每支含稅價格，運費另計。", "每个含税价格，运费另计。",
                    "Prices per drive include tax. Shipping is extra.")
        label = pick("虛構商品頁存檔", "虚构商品页存档", "Fictional product page snapshot")
        folder = "pages" if day == 17 else "next-week"
        yield f"{folder}/{code}.html", f"""<!doctype html>
<html lang="{LOCALES[index]}">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>
body {{margin:8vh auto;padding:0 1.25rem;max-width:34rem;font:1.1rem/1.6 system-ui;color:#17354b}}
small {{color:#466276}} h1 {{font-size:1.7rem}} h2 {{color:#086557;font-size:1.4rem}}
table {{width:100%;border-collapse:collapse}} th,td {{text-align:left;padding:.8rem;border-bottom:1px solid #bbccd1}}
td {{text-align:right;background:#ecf8f4}} footer {{overflow-wrap:anywhere;font-size:.9rem}}
</style>
<main>
<small>{label} / 2026-12-{day} 09:00 (UTC+08:00)</small>
<h1>{title}</h1>
<h2>{heading}</h2>
<table>{rows}</table>
<p>{note}</p>
</main>
<footer>https://{code.lower()}.example.invalid/usb</footer>
</html>
"""


def render_quotes(folder, index):
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.pdfgen import canvas

    def pick(*values):
        return values[index]

    if index == 0:
        path = os.getenv("QUOTE_FONT", "C:/Windows/Fonts/SourceHanSansCNRegular.ttf")
        pdfmetrics.registerFont(TTFont("QuoteCJK", path))
    face = "Helvetica" if index == 2 else "QuoteCJK"
    ink = "#16364A"
    teal = "#006A60"
    violet = "#453E77"
    footer = pick("虛構報價單，僅供練習。金額為含稅新台幣。", "虚构报价单，仅供练习。金额为含税新台币。",
                  "Fictional training quote. All prices in TWD, tax included.")

    def write(x, y, line, size=14, color=ink):
        if face == "QuoteCJK" and any(ord(c) not in pdfmetrics.getFont(face).face.charWidths for c in line):
            raise ValueError(f"Missing glyph in {line}")
        if x + pdfmetrics.stringWidth(line, face, size) > 560:
            raise ValueError(f"Line too wide: {line}")
        page.setFillColor(color)
        page.setFont(face, size)
        page.drawString(x, y, line)

    def band(x, y, w, h, color):
        page.setFillColor(color)
        page.rect(x, y, w, h, stroke=0, fill=1)

    folder.mkdir(parents=True, exist_ok=True)
    page = canvas.Canvas(str(folder / "Q17.pdf"), pagesize=(600, 445), invariant=1)
    page.setTitle("Q17 / USB32")
    band(0, 435, 600, 10, teal)
    write(40, 378, pick("甲家報價單", "甲家报价单", "Vendor A quote"), 23, teal)
    write(428, 380, "Q17   /   2026-12-10", 13)
    write(40, 340, pick("研習用隨身碟", "培训用 U 盘", "Workshop USB drives"), 15)
    band(40, 272, 520, 38, "#E1F1EF")
    for x, label, value in zip(
        [52, 225, 337, 454],
        pick(["品號與容量", "數量", "每支單價", "整批運費"], ["货号与容量", "数量", "每个单价", "整批运费"],
             ["Item and size", "Drives", "Unit price", "Shipping"]),
        ["USB32 / 32 GB", "120", "NT$90", "NT$300"], strict=True,
    ):
        write(x, 285, label, 13, teal)
        write(x, 238, value, 15)
    band(40, 214, 520, 1, "#C2D9D8")
    write(40, 166, pick("請在 12 月 17 日週四中午 12:00 前下單。", "请在 12 月 17 日周四中午 12:00 前下单。",
                        "Order before 12:00 noon on Thursday, December 17."))
    write(40, 135, pick("依限下單，12 月 18 日週五 15:00 前送到。", "按时下单，12 月 18 日周五 15:00 前送到。",
                        "For orders placed by then, delivery is by 15:00 on Friday, December 18."))
    write(40, 42, footer, 11)
    page.save()

    page = canvas.Canvas(str(folder / "Q28.pdf"), pagesize=(600, 445), invariant=1)
    page.setTitle("Q28 / USB32")
    band(0, 342, 600, 103, violet)
    write(40, 392, pick("乙家整盒報價", "乙家整盒报价", "Vendor B box pricing"), 23, "#FFFFFF")
    write(40, 362, "Q28   /   2026-12-17", 13, "#FFFFFF")
    write(40, 294, pick("隨身碟", "U 盘", "USB drives") + "    USB32 / 32 GB", 17, violet)
    write(40, 232, pick("每盒 NT$800", "每盒 NT$800", "NT$800 per box"), 26)
    write(40, 195, pick("每盒 10 支，整盒出售，免運。", "每盒 10 个，整盒出售，免运费。",
                        "10 drives per box. Whole boxes only. Free shipping."))
    band(40, 110, 520, 46, "#F1F0F8")
    write(54, 127, pick("可於 12 月 17 日週四出貨。", "可于 12 月 17 日周四发货。",
                        "Available to ship on Thursday, December 17."), 14, violet)
    write(40, 42, footer, 11)
    page.save()


def build(locale, zip_only):
    folder = ROOT / locale
    index = LOCALES.index(locale)
    headers = ("品號,成交日,數量,幣別,含稅成交單價", "货号,成交日期,数量,币种,含税成交单价",
               "Item,Purchase date,Quantity,Currency,Unit price incl. tax")
    files = dict(emails(locale))
    files.update(snapshots(index))
    files["start.txt"] = START[index] + "\n"
    files["history.csv"] = ("\ufeff" + headers[index] + "\nUSB32,2026-08-12,90,TWD,92\n"
                            "USB32,2026-11-03,100,TWD,87\nUSB16,2026-11-30,120,TWD,68\n")
    if not zip_only:
        for name, content in files.items():
            target = folder / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8", newline="\n")
        render_quotes(folder / "attachments", index)
    names = [*files, "attachments/Q17.pdf", "attachments/Q28.pdf",
             "quotes.xlsx", "reference/round-1.xlsx", "reference/round-2.xlsx"]
    payload = {name: (folder / name).read_bytes() for name in names}
    archive = ROOT / f"{locale}.zip"
    with ZipFile(archive, "w") as bundle:
        for name, data in sorted(payload.items()):
            # No compression, one date and one system, so every computer packs the same bytes.
            entry = ZipInfo(name, (2026, 12, 24, 9, 0, 0))
            entry.create_system = 3
            bundle.writestr(entry, data)
    with ZipFile(archive) as bundle:
        assert bundle.testzip() is None and sorted(bundle.namelist()) == sorted(names)
        assert all(bundle.read(name) == data for name, data in payload.items())
    print(archive.name, len(payload), "files", archive.stat().st_size, "bytes")


if __name__ == "__main__":
    for language in LOCALES:
        build(language, "--zip-only" in sys.argv)
