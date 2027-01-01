// Reuse the translated headings. Keep the original cells, links and reading order.
(() => {
  function labelRows(table) {
    if (!table.tHead || table.tHead.rows.length !== 1 || table.tFoot ||
        table.querySelector("table, [colspan]")) return;
    const headings = [...table.tHead.rows[0].cells];
    const labels = headings.map(cell => cell.textContent.trim());
    // A comparison can leave the top-left corner blank above its row names.
    if (labels.length < 2 || labels.slice(1).some(label => !label)) return;

    // The teaching tables may share a category down the first column.
    // Leave other span layouts scrollable rather than guessing a label.
    const fields = [];
    for (const body of table.tBodies) {
      let remaining = 0;
      for (const row of body.rows) {
        const offset = remaining > 0 ? 1 : 0;
        if (row.cells.length + offset !== labels.length) return;
        if (remaining) remaining--;
        for (const cell of row.cells) {
          const column = cell.cellIndex + offset;
          if (cell.rowSpan !== 1) {
            if (column || !cell.rowSpan || cell.scope !== "rowgroup") return;
            remaining = cell.rowSpan - 1;
          }
          fields.push([cell, column]);
        }
      }
      if (remaining) return;
    }

    table.dataset.readingTable = String(labels.length);
    const model = labels.length === 2 && table.hasAttribute("data-model-family");
    if (labels.length === 2 && !model) return;
    // In a rated catalog the linked name already introduces the entry.
    if (labels.length === 5 && fields.some(([cell, col]) =>
        col === 2 && /^⭐+$/u.test(cell.textContent.trim()))) {
      table.dataset.readingCatalog = "";
    }
    // Explicit roles preserve the table relationships when CSS stacks the rows.
    table.setAttribute("role", "table");
    for (const group of [table.tHead, ...table.tBodies]) {
      group.setAttribute("role", "rowgroup");
      for (const row of group.rows) row.setAttribute("role", "row");
    }
    for (const th of headings) th.setAttribute("role", "columnheader");
    for (const [cell, column] of fields) {
      cell.setAttribute("role", cell.tagName === "TH" ? "rowheader" : "cell");
      if (column === 0 || model) continue;
      const label = document.createElement("span");
      label.setAttribute("aria-hidden", "true");
      label.dataset.readingLabel = "";
      label.textContent = labels[column];
      cell.prepend(label);
    }
  }

  function prepare() {
    // Instant navigation can land on a heading before mobile tables reflow.
    const target = document.querySelector("article.md-typeset :target");
    const top = target?.getBoundingClientRect().top;
    for (const table of document.querySelectorAll("article.md-typeset table:not([class]):not([data-reading-table])")) {
      // Other reader tables carry their own labels. Picker tables only have headings.
      const reader = table.closest('[class^="reader-"], [class*=" reader-"]');
      if (table.hasAttribute("data-model-family") || !reader || reader.matches(".reader-table-picker")) {
        labelRows(table);
      }
    }
    if (target && top >= 0 && top < window.innerHeight && window.scrollY > 0) {
      const shift = target.getBoundingClientRect().top - top;
      if (Math.abs(shift) > 1) window.scrollBy({ top: shift, behavior: "instant" });
    }
  }
  if (typeof document$ !== "undefined") document$.subscribe(prepare);
  else if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", prepare, { once: true });
  else prepare();
})();
