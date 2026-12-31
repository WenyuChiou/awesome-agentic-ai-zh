function refreshMonths() {
  const picker = byId('months');
  const selected = picker.value;
  const months = Array.from(new Set(rows.map(row => row.date.slice(0, 7)))).sort().reverse();
  picker.replaceChildren();
  for (const month of months) part(picker, 'option', month);
  if (months.includes(selected)) picker.value = selected;
  report();
}

function report() {
  const month = byId('months').value;
  const chart = byId('chart');
  chart.replaceChildren();
  byId('comparison').textContent = '';
  byId('review').textContent = '';
  const lines = byId('claimLines');
  const save = byId('saveClaim');
  lines.replaceChildren();
  byId('monthlyClaim').textContent = '0';
  save.disabled = true;
  save.onclick = null;
  if (!month) return;
  const previous = new Date(month + '-01');
  previous.setUTCMonth(previous.getUTCMonth() - 1);
  const inMonth = key => rows.filter(row => row.date.startsWith(key));
  const now = inMonth(month);
  const claims = now.filter(r => r.claim);
  const total = money(sum(claims));
  byId('monthlyClaim').textContent = total;
  const items = claims.map(r => [r.date, r.name.replace(/[\r\n\t]+/g, ' '), money(r.amount)].join(' · '));
  for (const item of items) part(lines, 'li', item);
  save.disabled = items.length === 0;
  save.onclick = () => {
    const text = [month + ' · TWD', ...items, words.monthly + ' · ' + total].join('\n');
    downloadFile('claims-' + month + '.txt', text, 'text/plain;charset=utf-8');
  };
  const before = inMonth(previous.toISOString().slice(0, 7));
  const change = sum(now) - sum(before);
  const delta = change === 0 ? words.same : (change > 0 ? words.more : words.less) + money(Math.abs(change));
  byId('comparison').textContent = words.net + ' ' + money(sum(now)) + ' · ' + (before.length ? delta : words.noPrior);
  const amounts = categories.map(c => sum(now.filter(r => r.category === c)));
  const peak = Math.max(1, ...amounts.map(Math.abs));
  categories.forEach((key, i) => {
    if (!amounts[i]) return;
    const bar = part(chart, 'div', words.categories[key] + '  ' + money(amounts[i]));
    bar.style.setProperty('--length', Math.abs(amounts[i]) / peak * 100 + '%');
  });
  const review = now.filter(row => row.category === 'other');
  byId('review').textContent = review.length
    ? words.pending + ' · ' + review.map(r => r.name + ' ' + money(r.amount)).join(', ')
    : words.ready;
}
byId('months').onchange = report;

function downloadFile(name, data, type) {
  const file = new Blob([data], {type});
  const link = document.createElement('a');
  link.download = name;
  link.href = URL.createObjectURL(file);
  link.click();
  setTimeout(() => URL.revokeObjectURL(link.href), 30000);
}
