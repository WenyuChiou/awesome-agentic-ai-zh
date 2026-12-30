byId('download').onclick = () => downloadFile('ledger.json', JSON.stringify(rows, null, 2), 'application/json');
byId('json').onchange = async event => {
  const file = event.target.files[0];
  event.target.value = '';
  if (!file) return;
  let restored;
  try {
    if (file.size > 2000000) throw new Error();
    restored = JSON.parse(await file.text());
    if (!Array.isArray(restored) || !restored.every(row => valid(row) && Object.keys(row).length === 6)
      || new Set(restored.map(row => row.id)).size !== restored.length) throw new Error();
  } catch {
    return alert(words.badBackup);
  }
  if (!confirm(words.replace + ' (' + restored.length + ')')) return;
  rows = restored;
  reset();
  render();
};
