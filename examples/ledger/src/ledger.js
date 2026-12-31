const byId = id => document.getElementById(id);
const money = n => n.toLocaleString('en-US');
const sum = rows => rows.reduce((n, row) => n + row.amount, 0);
const categories = Object.keys(words.categories);
let rows = $meals;
let editing = null;

function part(parent, tag, text) {
  const node = document.createElement(tag);
  node.textContent = text;
  parent.append(node);
  return node;
}

function reset() {
  editing = null;
  byId('entry').reset();
  byId('save').textContent = words.add;
  byId('cancel').hidden = true;
}

function edit(row) {
  editing = row.id;
  for (const key of ['name', 'date', 'amount', 'category']) {
    if (byId(key)) byId(key).value = row[key];
  }
  if (byId('claim')) byId('claim').checked = row.claim;
  byId('save').textContent = words.save;
  byId('cancel').hidden = false;
  byId('name').focus();
}

function valid(row) {
  return row && typeof row.id === 'string' && /^[a-zA-Z0-9_-]{1,64}$/.test(row.id)
    && typeof row.name === 'string' && row.name.trim() && row.name.length <= 60
    && typeof row.date === 'string' && /^\d{4}-\d\d-\d\d$/.test(row.date)
    && Number.isFinite(Date.parse(row.date)) && new Date(row.date).toISOString().startsWith(row.date)
    && Number.isInteger(row.amount) && Math.abs(row.amount) <= 9999999 && row.amount !== 0
    && typeof row.claim === 'boolean' && categories.includes(row.category);
}

function render() {
  byId('total').textContent = money(sum(rows));
  const list = byId('entries');
  list.replaceChildren();
  if (!rows.length) part(list, 'p', words.empty);
  for (const row of rows) {
    const line = part(list, 'div', '');
    line.className = 'row';
    part(line, 'time', row.date);
    const labels = [row.name];
    if (byId('category')) labels.push(words.categories[row.category]);
    if (row.claim) labels.push(words.eligible);
    part(line, 'span', labels.join(' · '));
    part(line, 'b', money(row.amount));
    part(line, 'button', words.edit).onclick = () => edit(row);
    part(line, 'button', words.remove).onclick = () => {
      if (!confirm(words.remove + ' ' + row.name + '?')) return;
      rows = rows.filter(item => item.id !== row.id);
      if (row.id === editing) reset();
      render();
    };
  }
// B1
  byId('claims').textContent = money(sum(rows.filter(r => r.claim)));
// /B1
// B2
  byId('pending').textContent = rows.filter(r => r.category === 'other').length;
// /B2
// B3
  clearPreview();
// /B3
// B4
  refreshMonths();
// /B4
}

// B2
for (const key of categories) part(byId('category'), 'option', words.categories[key]).value = key;
// /B2
byId('cancel').onclick = reset;
byId('entry').onsubmit = event => {
  event.preventDefault();
  const item = {
    id: editing ?? crypto.randomUUID(),
    name: byId('name').value.trim(), date: byId('date').value,
    amount: Number(byId('amount').value),
    category: byId('category')?.value ?? 'meal', claim: byId('claim')?.checked ?? false
  };
  if (!valid(item)) return alert(words.invalid);
  if (editing) rows = rows.map(r => r.id === editing ? item : r);
  else rows.push(item);
  reset();
  render();
};
$extra
render();
