function refreshMonths() {
  const picker = byId('months');
  const months = Array.from(new Set(rows.map(row => row.date.slice(0, 7)))).sort().reverse();
  picker.replaceChildren();
  for (const month of months) part(picker, 'option', month);
  report();
}

function report() {
  const month = byId('months').value;
  const chart = byId('chart');
  chart.replaceChildren();
  byId('comparison').textContent = '';
  byId('review').textContent = '';
  if (!month) return;
  const previous = new Date(month + '-01');
  previous.setUTCMonth(previous.getUTCMonth() - 1);
  const inMonth = key => rows.filter(row => row.date.startsWith(key));
  const now = inMonth(month);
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
