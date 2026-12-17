// node renf.mjs k  — render do filme: capítulos em sequência, quadros f%2==k, retomável
import { openPage } from './render_srv.mjs'; import fs from 'fs';
const k = +process.argv[2], FPS = 30; const CH = [[1, 'pes', 0, 56.95], [2, 'e', 56.95, 100.1], [3, 'e', 100.1, 143.95], [4, 'ds', 143.95, 219.45], [5, 'dmpqs', 219.45, 285.2], [6, 'emp', 285.2, 333.6], [7, 'deps', 333.6, 409.6], [8, 'mp', 409.6, 473.35], [9, 'deps', 473.35, 523.74]];
let vivo = Date.now(); setInterval(() => { if (Date.now() - vivo > 150000) { console.log('TRAVOU'); process.exit(3); } }, 5000);
const pick = process.argv[3] ? process.argv[3].split(',').map(Number) : CH.map(c => c[0]);
for (const [c, sets, a, b] of CH.filter(c => pick.includes(c[0]))) { const dir = `F/c${c}`; fs.mkdirSync(dir, { recursive: true }); const F = []; for (let f = Math.ceil(a * FPS - 1e-6); f < Math.ceil(b * FPS - 1e-6); f++) if (f % 2 == k && !fs.existsSync(`${dir}/f${String(f).padStart(5, '0')}.jpg`)) F.push(f); if (!F.length) continue;
  for (let i = 0; i < F.length; i += 400) { const { browser, page } = await openPage(`http://app.local/scene.html?w=1920&h=1080&sets=${sets}&caps=${c === 1 ? '' : c}`, 540, 960); await page.waitForFunction('window.READY===true', null, { timeout: 900000 }); const t0 = Date.now(); const bl = F.slice(i, i + 400);
    for (const f of bl) { const p = `${dir}/f${String(f).padStart(5, '0')}.jpg`; const d = await page.evaluate(t => window.renderAt(t, 0.94), f / FPS); fs.writeFileSync(p + '.t', Buffer.from(d.split(',')[1], 'base64')); fs.renameSync(p + '.t', p); vivo = Date.now(); }
    console.log(`c${c} ${bl[0]}-${bl.at(-1)} ${((Date.now() - t0) / bl.length / 1000).toFixed(2)} s/q`); await browser.close(); vivo = Date.now(); } }
console.log('FIM', k); process.exit(0);
