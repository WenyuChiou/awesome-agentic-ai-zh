// These teaching files use two simple, unquoted CSV formats. Match by ID, not by amount.
function parseBill(text) {
  const lines = text.trim().split(/\r?\n/);
  const header = lines.shift();
  const columns = header.split(',');
  if (!['id,date,name,amount', 'date,name,amount,id'].includes(header) || !lines.length) {
    throw new Error(words.format);
  }
  const seen = new Map(rows.map(row => [row.id, row]));
  const fresh = [];
  let skipped = 0;
  for (const [index, line] of lines.entries()) {
    const cells = line.split(',').map(c => c.trim());
    const row = Object.fromEntries(columns.map((key, i) => [key, cells[i]]));
    const invalid = new Error(words.invalid + ' (' + (index + 2) + ')');
    if (cells.length !== 4 || line.includes('"') || !/^-?\d+$/.test(row.amount)) throw invalid;
    row.amount = Number(row.amount);
    row.claim = false;
    row.category = words.classify[row.name] ?? 'other';
    if (!valid(row)) throw invalid;
    const previous = seen.get(row.id);
    if (previous) {
      if (['date','name','amount'].some(k => previous[k] !== row[k])) throw invalid;
      skipped++;
    } else {
      seen.set(row.id, row);
      fresh.push(row);
    }
  }
  return {fresh, skipped};
}

let pending = [];
let revision = 0;
function clearPreview() {
  revision++;
  pending = [];
  byId('csv').value = '';
  byId('preview').replaceChildren();
  byId('import').hidden = true;
}
byId('csv').onchange = async event => {
  const file = event.target.files[0];
  clearPreview();
  const current = revision;
  if (!file) return;
  const preview = byId('preview');
  try {
    if (file.size > 100000) throw new Error(words.invalid);
    const text = await file.text();
    if (current !== revision) return;
    const {fresh, skipped} = parseBill(text);
    pending = fresh;
    part(preview, 'b', words.newRows + fresh.length + ' · ' + words.skipped + skipped);
    for (const r of fresh) {
      part(preview, 'p', [r.id, r.date, r.name, words.categories[r.category], money(r.amount)].join(' · '));
    }
    byId('import').hidden = fresh.length === 0;
  } catch (err) {
    preview.textContent = err.message;
  }
};
byId('import').onclick = () => {
  rows.push(...pending);
  render();
};
