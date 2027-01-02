(() => {
  const form = document.querySelector('#sheet-example form');
  if (!form) return;
  const mode = form.dataset.mode;
  function compute(a,b) {
    if ([a,b].some(x => !Number.isFinite(x) || x < 0)) return 'Check both values';
    if (mode !== 'sum' && (!Number.isInteger(b) || (mode !== 'thousand' && !Number.isInteger(a)))) return 'Check counts';
    if (mode === 'sum') return (a+b).toFixed(2);
    if (mode === 'change' && !a || mode !== 'change' && !b) return 'No baseline';
    if (mode === 'percent' && a>b) return 'Check totals';
    const value = mode === 'change' ? (b-a)*100/a : a/b*(mode === 'thousand' ? 1000 : mode === 'percent' ? 100 : 1);
    return value.toFixed(2) + (['percent','change'].includes(mode) ? '%' : '');
  }
  function refresh() {
    for (const row of form.querySelectorAll('fieldset')) {
      const inputs = Array.from(row.querySelectorAll('input'));
      row.querySelector('output').textContent = inputs.every(i => i.validity.valid) ?
        compute(...inputs.map(i => i.valueAsNumber)) : 'Check both values';
    }
  }
  form.addEventListener('input',refresh);
  form.addEventListener('reset',()=>setTimeout(refresh,0));
  form.addEventListener('submit',e=>e.preventDefault());
  refresh();
})();
