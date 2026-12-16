// servidor de prévias: mantém a página aberta; lê cmd/<n>.json {reload, shots:[i], ts:[t], w,h} e grava kf/
import { openPage } from './render_srv.mjs'; import fs from 'fs';
fs.mkdirSync('cmd', { recursive: true }); fs.mkdirSync('kf', { recursive: true });
console.log('abre'); const { browser, page } = await openPage('http://app.local/scene.html?w=405&h=720', 405, 720);
await page.waitForFunction('window.READY===true', null, { timeout: 900000 }); console.log('READY'); fs.writeFileSync('cmd/ready', '1');
let v = 1; page.on('crash', () => { console.log('CRASH'); process.exit(1); });
while (true) {
  const f = fs.readdirSync('cmd').filter(x => x.endsWith('.json')).sort()[0];
  if (!f) { await new Promise(r => setTimeout(r, 300)); continue; }
  const c = JSON.parse(fs.readFileSync('cmd/' + f)); fs.unlinkSync('cmd/' + f);
  try {
    if (c.eval) { const r = await page.evaluate(c.eval); fs.writeFileSync('cmd/eval.txt', JSON.stringify(r)); }
    if (c.reload) console.log('reload', await page.evaluate(v => window.reloadShots(v), ++v));
    const info = await page.evaluate(() => window.shotInfo());
    for (const i of c.shots || []) { const s = info[i]; for (const [j, fr] of (c.fr || [0.5]).entries()) { const t = i === 0 && fr === 0.5 ? 0.001 : s.t0 + (s.t1 - s.t0) * fr;
      const d = await page.evaluate(t => window.renderAt(t, 0.88), t); fs.writeFileSync(`kf/k_${String(i).padStart(2, '0')}${j ? '_' + j : ''}.jpg`, Buffer.from(d.split(',')[1], 'base64')); } }
    for (const t of c.ts || []) { const d = await page.evaluate(t => window.renderAt(t, 0.88), t); fs.writeFileSync(`kf/t_${t.toFixed(2)}.jpg`, Buffer.from(d.split(',')[1], 'base64')); }
  } catch (e) { console.log('ERR', e.message.slice(0, 300)); }
  fs.writeFileSync('cmd/' + f.replace('.json', '.ok'), '1');
}
