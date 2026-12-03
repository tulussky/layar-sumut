const region = document.querySelector('#region');
region.addEventListener('change', () => {
  let count = 0;
  for (const row of document.querySelectorAll('#branches tr')) {
    row.hidden = Boolean(region.value && row.dataset.region !== region.value);
    if (!row.hidden) count++;
  }
  document.querySelector('#count').textContent = count + ' cabang';
});
const input = document.querySelector('#points');
const result = document.querySelector('#result');
function calculate() {
  const pairs = input.value.trim().split(/\n/).map(line => line.trim().split(/\s+/));
  if (!input.value.trim() || pairs.some(pair => pair.length !== 2 || pair.some(s => !Number.isFinite(Number(s))))) {
    result.textContent = 'Isi dua angka per baris, misalnya 0.5 -0.2.';
    return;
  }
  const n = pairs.length;
  const rms = axis => pairs.reduce((v, point) => Math.hypot(v, Number(point[axis]) / Math.sqrt(n)), 0);
  const x = rms(0), y = rms(1), radial = Math.hypot(x, y);
  const format = value => value.toLocaleString('id-ID', {minimumFractionDigits:3, maximumFractionDigits:3});
  result.textContent = n + ' titik latihan · RMSE x ' + format(x) + ' m · RMSE y ' + format(y) + ' m · RMSE 2D ' + format(radial) + ' m · Estimasi CE90 ' + format(1.5175 * radial) + ' m';
}
input.addEventListener('input', () => { result.textContent = 'Tekan Hitung ulang untuk memperbarui hasil.'; });
document.querySelector('#calc').addEventListener('click', calculate);
calculate();
