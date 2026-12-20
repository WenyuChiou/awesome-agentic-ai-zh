// Maintainers only. Run with Node and @oai/artifact-tool to refresh the Excel
// examples, then run generate.py. An optional first argument sets the output root.
import assert from "node:assert/strict";
import fs from "node:fs/promises";
import path from "node:path";
import os from "node:os";
import { fileURLToPath } from "node:url";
import { Workbook, SpreadsheetFile, FileBlob } from "@oai/artifact-tool";

const root = process.argv[2] || path.dirname(fileURLToPath(import.meta.url));
const locales = ["zh-TW", "zh-Hans", "en"];
const font = "Helvetica Neue";
const column = i => String.fromCharCode(66 + i);
const timeFormat = "yyyy-mm-dd hh:mm";
const stamp = (day, hour) => Date.UTC(2026, 11, day, hour) / 86400000 + 25569;
const text = (sheet, cell, value) => { sheet.getRange(cell).values = [[value]]; };

function layout(sheet, heading, widths, rows) {
  const last = column(widths.length - 1);
  sheet.showGridLines = false;
  const body = sheet.getRange("A1:" + last + rows);
  body.format.font = { name: font, size: 10, color: "#14344B" };
  body.format.verticalAlignment = "center";
  body.format.rowHeight = 22;
  sheet.getRange("A1").format.columnWidth = 2;
  widths.forEach((width, i) => { sheet.getRange(column(i) + 1).format.columnWidth = width; });
  sheet.getRange("B2:" + last + 2).format.borders = { bottom: { style: "thin", color: "#91B6BF" } };
  text(sheet, "B2", heading);
  sheet.getRange("B2").format.font = { name: font, size: 14, bold: true, color: "#0D4555" };
  text(sheet, "B3", sheet.name);
  sheet.getRange("B3").format.font.color = "#286871";
  sheet.getRange("A4").format.rowHeight = 8;
}

function table(sheet, name, labels, records) {
  const end = column(labels.length - 1);
  const address = "B7:" + end + (7 + records.length);
  const region = sheet.getRange(address);
  region.values = [labels, ...records];
  const native = sheet.tables.add(address, true, name);
  native.style = "TableStyleLight1";
  native.showFilterButton = true;
  region.format.wrapText = true;
  region.format.rowHeight = 42;
  region.format.borders = { insideVertical: { style: "thin", color: "#EEF3F5" } };
  const header = sheet.getRange("B7:" + end + 7);
  header.format.fill = "#D7ECEB";
  header.format.horizontalAlignment = "center";
  header.format.font = { name: font, size: 10, bold: true, color: "#0D4555" };
}

async function build(locale, round) {
  const wording = (...options) => options[locales.indexOf(locale)];
  const labels = (...options) => wording(...options).split("|");
  const names = labels("本週比價|歷次報價|待確認|週報", "本周比价|历次报价|待确认|周报",
    "Comparison|Quote history|Open items|Weekly report");
  const wb = Workbook.create({ defaultFont: font });
  const [compare, history, open, report] = names.map(name => wb.worksheets.add(name));
  const [a, b, c] = labels("甲|乙|丙", "甲|乙|丙", "A|B|C");
  const now = [stamp(10, 15), stamp(17, 9), stamp(17, 11)][round];
  const initial = stamp(10, 15);
  const first = stamp(17, 9);
  const pending = wording("待確認", "待确认", "Pending");
  const date = ["2026-12-10 15:00", "2026-12-17 09:00", "2026-12-17 11:00"][round];
  const heading = wording("32 GB 隨身碟", "32 GB U 盘", "32 GB USB drives") + "   /   " + date +
    wording(" 台北時間", " 台北时间", " Taipei");
  const shippingA = wording("12/17 中午前下單，12/18 15:00 前到", "12/17 中午前下单，12/18 15:00 前到",
    "Order before noon Dec 17 for delivery by 15:00 Dec 18");
  const shippingB = [pending, wording("12/17 出貨，到貨待確認", "12/17 发货，到货待确认",
    "Ships Dec 17. Arrival unconfirmed"), wording("12/18 16:00 前保證送到", "12/18 16:00 前保证送到",
    "Guaranteed by 16:00 Dec 18")][round];
  const note = wording("請送一樓收發室", "请送一楼收发室", "Please deliver to the first-floor mailroom");
  const fields = labels(
    "廠商|品號|單號|版本|每包支數|每包報價|運費|每支單價|整包數|含運總額|到貨條件|報價來源|查核時間|同事備註|官網每支價|商品頁|查價時間",
    "厂商|货号|单号|版本|每包个数|每包报价|运费|每个单价|整包数|含运总额|到货条件|报价来源|核对时间|同事备注|官网单价|商品页|查价时间",
    "Vendor|Item|Quote|Version|Units per pack|Pack price|Shipping|Unit price|Whole packs|Total incl. shipping|Delivery terms|Quote source|Checked at|Team note|Web price per unit|Product page|Page checked");
  layout(compare, heading, [13, 13, 12, 12, 13, 13, 13, 13, 13, 15, 31, 24, 23, 27, 16, 22, 23], 12);
  text(compare, "B5", wording("需求支數", "需求个数", "Units needed"));
  text(compare, "C5", 120);
  text(compare, "E5", wording("12/18 17:00 前收到。新台幣含稅，單支報價的每包支數填 1。",
    "12/18 17:00 前收到。新台币含税，按个报价的每包个数填 1。",
    "Due Dec 18 by 17:00. TWD incl. tax. Enter 1 unit per pack for single drives."));
  const page = (vendor, price) => round ? [price, "pages/" + vendor + ".html", first] : [null, null, null];
  table(compare, "Quotes", fields, [
    [a, "USB32", "Q17", round ? 2 : 1, 1, round ? 85 : 90, 300, null, null, null, shippingA,
      round ? "E02 / Q17.pdf + E08" : "E02 / Q17.pdf", round ? first : initial, note, ...page("A", 95)],
    [b, "USB32", ...(round ? ["Q28", 1, 10, 800, 0] : Array(5).fill(null)), null, null, null, shippingB,
      ["E03", "E10 / Q28.pdf", "E10 / Q28.pdf + E18"][round], now, null, ...page("B", 88)],
    [c, "USB32", ...Array(8).fill(null), pending, round ? "E04 + E07" : "E04", round ? first : initial,
      null, ...page("C", null)],
  ]);
  const range = address => compare.getRange(address);
  for (let row = 8; row <= 10; row++) {
    const r = String(row);
    range("I" + r + ":K" + r).formulas = [[
      '=IF(AND(COUNT(F@:G@)=2,F@>0,G@>0),G@/F@,"")',
      '=IF(AND(COUNT($C$5,F@)=2,$C$5>0,F@>0),ROUNDUP($C$5/F@,0),"")',
      '=IF(AND(COUNT(H@:J@)=3,H@>=0),J@*G@+H@,"' + pending + '")',
    ].map(formula => formula.replaceAll("@", r))];
  }
  for (const address of ["C5", "F8:H10"]) range(address).format.fill = "#FFF1C9";
  for (const address of ["F8:K10", "P8:P10"]) {
    range(address).setNumberFormat("#,##0");
    range(address).format.horizontalAlignment = "right";
  }
  for (const address of ["N8:N10", "R8:R10"]) range(address).setNumberFormat(timeFormat);
  range("K8:K10").format.font.bold = true;
  range("K8:K10").format.fill = "#D9F1EC";
  text(compare, "B12", wording("官網參考價只供查核。", "官网参考价只供核对。",
    "Web prices are for reference only."));
  compare.freezePanes.freezeColumns(3);


  layout(history, heading, [14, 14, 12, 12, 14, 14, 14, 24, 23, 44], 10);
  text(history, "B5", wording("含稅新台幣。每列保留一版價格，轉寄不另計。", "含税新台币。每行保留一版价格，转发不另计。",
    "TWD incl. tax. One row per price revision. Forwards do not create a new price."));
  const events = [[a, "USB32", "Q17", 1, 1, 90, 300, "E02 / Q17.pdf", initial,
    wording("每支 90 元，整批運費 300 元。", "每个 90 元，整批运费 300 元。",
      "NT$90 each. NT$300 shipping per order.")]];
  if (round) events.push(
    [a, "USB32", "Q17", 2, 1, 85, 300, "E08 + Q17.pdf", first,
      wording("Q17 每支再減 5 元，其他照舊。", "Q17 每个再减 5 元，其他照旧。",
        "Take another NT$5 off each drive on Q17. All other terms stand.")],
    [b, "USB32", "Q28", 1, 10, 800, 0, "E10 / Q28.pdf", first,
      wording("32 GB，10 支一盒，每盒 800 元，免運。", "32 GB，10 个一盒，每盒 800 元，免运费。",
        "32 GB, 10 drives per box, NT$800 per box with free shipping.")]);
  table(history, "QuoteHistory", [...fields.slice(0, 7), ...fields.slice(11, 13),
    wording("報價依據", "报价依据", "Terms")], events);
  history.getRange("J8:J" + (7 + events.length)).setNumberFormat(timeFormat);

  layout(open, heading, [14, 18, 28, 64], 10);
  text(open, "B5", wording("追蹤到貨條件與缺少的資料。", "跟进到货条件与缺失的信息。",
    "Check delivery terms and missing details."));
  table(open, "FollowUp", [fields[0], wording("狀態", "状态", "Status"),
    wording("依據", "依据", "Source"), wording("下一步", "下一步", "Next step")], [
    [a, wording("留意期限", "留意期限", "Deadline"), round ? "E02 + E06 + E08" : "E02",
      wording("如選甲，12/17 中午前須經核准並下單。", "如选甲，12/17 中午前须经批准并下单。",
        "If choosing A, get approval and order before noon on Dec 17.")],
    [b, round === 2 ? wording("已確認", "已确认", "Confirmed") : pending,
      ["E03", "E10", "E10 + E18"][round],
      [wording("詢問價格、運費及到貨時間。", "询问价格、运费和到货时间。", "Ask for price, shipping and delivery."),
       wording("11:30 前確認週五 17:00 前能否收到。", "11:30 前确认周五 17:00 前能否收到。",
         "By 11:30, check if delivery by Friday at 17:00 is possible."),
       wording("已保證週五 16:00 前送到，交主管決定。", "已保证周五 16:00 前送到，交主管决定。",
         "Delivery guaranteed by 16:00 Friday. Wait for the manager’s decision.")][round]],
    [c, pending, ["E04", "E04 + E07", "E04 + E07 + E16"][round],
      wording("詢問 32 GB 報價、運費及到貨日。", "询问 32 GB 报价、运费和到货日期。",
        "Ask for a 32 GB quote, shipping charge and delivery date.")],
  ]);

  layout(report, heading, [14, 22, 80, 24], 11);
  text(report, "B5", wording("主管摘要草稿，送出前請核對到貨條件。", "主管摘要草稿，发送前请核对到货条件。",
    "Draft for the manager. Recheck delivery terms before sharing."));
  const lines = [
    [a, null, shippingA, round ? "E02 + E08" : "E02"],
    [b, null, [
      wording("等候報價和交期。", "等待报价和交货期。", "Awaiting price and delivery terms."),
      wording("只說今天出貨。11:30 前確認能否在週五 17:00 前收到。", "只说今天发货。11:30 前确认能否在周五 17:00 前收到。",
        "Ships today. I’ll check by 11:30 whether it can arrive by Friday at 17:00."),
      wording("已保證週五 16:00 前送到。建議選乙，請主管核准。", "已保证周五 16:00 前送到。建议选乙，请主管批准。",
        "Guaranteed by Friday at 16:00. I recommend B, subject to your approval."),
    ][round], ["E03", "E10", "E10 + E18"][round]],
    [c, null, round ? wording("75 元是 16 GB。32 GB 仍缺報價、運費及交期。", "75 元是 16 GB。32 GB 仍缺报价、运费和交货期。",
      "NT$75 is for 16 GB. Still waiting for 32 GB pricing, shipping and delivery.") : pending,
      ["E04", "E04 + E07", "E07 + E16"][round]],
  ];
  table(report, "WeeklyDraft", [fields[0], wording("含運總額（元）", "含运总额（元）", "Total incl. shipping (TWD)"),
    wording("本週進度", "本周进展", "Update"), fields[11]], lines);
  const source = "'" + names[0] + "'!$B$8:$K$10";
  const keys = "'" + names[0] + "'!$B$8:$B$10";
  report.getRange("C8:C10").formulas = [8, 9, 10].map(r => [
    '=IF(COUNTIF(' + keys + ',B' + r + ')=1,VLOOKUP(B' + r + ',' + source + ',10,FALSE),"' + pending + '")',
  ]);
  text(report, "B11", wording("甲減乙", "甲减乙", "A less B"));
  // Use vendor keys so sorting either table cannot swap or replace A and B.
  const amount = vendor => 'VLOOKUP("' + vendor + '",B8:C10,2,FALSE)';
  report.getRange("C11").formulas = [[
    '=IF(COUNT(' + amount(a) + ',' + amount(b) + ')=2,' + amount(a) + '-' + amount(b) + ',"")',
  ]];
  report.getRange("C8:C11").setNumberFormat("#,##0");
  report.getRange("C8:C11").format.horizontalAlignment = "right";
  report.getRange("B11:C11").format.font.bold = true;

  wb.recalculate();
  const file = path.join(root, locale, round ? "reference/round-" + round + ".xlsx" : "quotes.xlsx");
  await fs.mkdir(path.dirname(file), { recursive: true });
  // Exporters may save inspection logs beside the output. Keep them out of the kit.
  const temporary = await fs.mkdtemp(path.join(os.tmpdir(), "quote-"));
  const candidate = path.join(temporary, "example.xlsx");
  await (await SpreadsheetFile.exportXlsx(wb)).save(candidate);
  const saved = await SpreadsheetFile.importXlsx(await FileBlob.load(candidate));
  const totals = [round ? 10500 : 11100, round ? 9600 : pending, pending];
  const main = saved.worksheets.getItemAt(0);
  const summary = saved.worksheets.getItemAt(3);
  assert.deepEqual(main.getRange("K8:K10").values.flat(), totals);
  assert.deepEqual(summary.getRange("C8:C10").values.flat(), totals);
  if (round) assert.equal(summary.getRange("C11").values[0][0], 900);
  await fs.copyFile(candidate, file);
  await fs.unlink(candidate);
  await fs.rm(candidate + ".inspect.ndjson", { force: true });
  await fs.rmdir(temporary);
  console.log(locale, round, totals, "OK");
}

for (const locale of locales) {
  for (const round of [0, 1, 2]) await build(locale, round);
}
