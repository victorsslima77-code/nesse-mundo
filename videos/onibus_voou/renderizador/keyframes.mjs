// node keyframes.mjs W H -> kf/k_<i>.jpg (quadro do meio de cada plano) + kf/info.json
import { openPage } from './render_srv.mjs'; import fs from 'fs';
const [w, h] = process.argv.slice(2).map(Number); fs.mkdirSync('kf', { recursive: true });
const { browser, page } = await openPage(`http://app.local/scene.html?w=${w}&h=${h}`, w, h);
await page.waitForFunction('window.READY===true', null, { timeout: 900000 });
const info = await page.evaluate(() => window.shotInfo()); fs.writeFileSync('kf/info.json', JSON.stringify(info, null, 1));
const t0 = Date.now();
for (const s of info) { const t = s.i === 0 ? 0 : (s.t0 + s.t1) / 2; const d = await page.evaluate(t => window.renderAt(t, 0.9), t); fs.writeFileSync(`kf/k_${String(s.i).padStart(2, '0')}.jpg`, Buffer.from(d.split(',')[1], 'base64')); }
console.log('planos', info.length, 'em', ((Date.now() - t0) / 1000).toFixed(0), 's'); await browser.close();
