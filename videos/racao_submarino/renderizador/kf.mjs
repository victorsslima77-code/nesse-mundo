// node kf.mjs W H [i0 i1 ...] -> kf/k_<i>.jpg (meio de cada plano; plano 0 = t 0) + kf/info.json
import { openPage } from './render_srv.mjs'; import fs from 'fs';
const [w, h, ...only] = process.argv.slice(2); fs.mkdirSync('kf', { recursive: true });
const { browser, page } = await openPage(`http://app.local/scene.html?w=${w}&h=${h}`, +w, +h);
const t0 = Date.now(); await page.waitForFunction('window.READY===true', null, { timeout: 900000 }); console.log('pronto', ((Date.now() - t0) / 1000).toFixed(0), 's');
const info = await page.evaluate(() => window.shotInfo()); fs.writeFileSync('kf/info.json', JSON.stringify(info, null, 1));
for (const s of info) { if (only.length && !only.includes(String(s.i))) continue; const t = s.i === 0 ? 0 : (s.t0 + s.t1) / 2; const a = Date.now(); const d = await page.evaluate(t => window.renderAt(t, 0.9), t);
  fs.writeFileSync(`kf/k_${String(s.i).padStart(2, '0')}.jpg`, Buffer.from(d.split(',')[1], 'base64')); console.log(s.i, t.toFixed(2), ((Date.now() - a) / 1000).toFixed(1) + 's'); }
await browser.close();
