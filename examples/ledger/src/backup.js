byId('download').onclick = () => {
  const file = new Blob([JSON.stringify(rows, null, 2)], {type: 'application/json'});
  const link = document.createElement('a');
  link.download = 'ledger.json';
  link.href = URL.createObjectURL(file);
  link.click();
  setTimeout(() => URL.revokeObjectURL(link.href), 30000);
};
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
